import zlib from "zlib";

const MAX_UNCOMPRESSED_BYTES = 5 * 1024 * 1024; // 5 MB safety limit
const ALLOWED_EXTS = [".jsonl", ".json", ".csv", ".txt"];

export interface ExtractedZipFile {
  filename: string;
  content: string;
}

/**
 * Zero-dependency ZIP extractor for Node.js using built-in zlib.
 * Parses the End-of-Central-Directory record and Central Directory headers,
 * skips __MACOSX/ entries, and returns the first matching submission file.
 */
export function extractSubmissionFromZip(zipBuffer: Buffer): ExtractedZipFile {
  if (zipBuffer.length < 22) {
    throw new Error("File ZIP không hợp lệ hoặc bị cắt ngắn.");
  }

  // Locate EOCD signature (0x06054b50) scanning backwards from end
  const minPos = Math.max(0, zipBuffer.length - 65557);
  let eocdOffset = -1;
  for (let i = zipBuffer.length - 22; i >= minPos; i--) {
    if (zipBuffer.readUInt32LE(i) === 0x06054b50) {
      eocdOffset = i;
      break;
    }
  }
  if (eocdOffset === -1) {
    throw new Error("Không tìm thấy cấu trúc ZIP hợp lệ (thiếu EOCD).");
  }

  const totalEntries = zipBuffer.readUInt16LE(eocdOffset + 10);
  const cdOffset = zipBuffer.readUInt32LE(eocdOffset + 16);

  if (cdOffset >= zipBuffer.length) {
    throw new Error("Central Directory trong file ZIP không hợp lệ.");
  }

  interface Candidate {
    name: string;
    method: number;
    compSize: number;
    uncompSize: number;
    localOffset: number;
    priority: number;
  }

  const candidates: Candidate[] = [];
  let cursor = cdOffset;

  for (let i = 0; i < totalEntries; i++) {
    if (cursor + 46 > zipBuffer.length || zipBuffer.readUInt32LE(cursor) !== 0x02014b50) {
      break;
    }
    const method = zipBuffer.readUInt16LE(cursor + 10);
    const compSize = zipBuffer.readUInt32LE(cursor + 20);
    const uncompSize = zipBuffer.readUInt32LE(cursor + 24);
    const nameLen = zipBuffer.readUInt16LE(cursor + 28);
    const extraLen = zipBuffer.readUInt16LE(cursor + 30);
    const commentLen = zipBuffer.readUInt16LE(cursor + 32);
    const localOffset = zipBuffer.readUInt32LE(cursor + 42);

    const name = zipBuffer.subarray(cursor + 46, cursor + 46 + nameLen).toString("utf-8");
    cursor += 46 + nameLen + extraLen + commentLen;

    if (
      name.endsWith("/") ||
      name.startsWith("__MACOSX/") ||
      name.includes("/__MACOSX/") ||
      pathBasename(name).startsWith("._")
    ) {
      continue;
    }

    const lower = name.toLowerCase();
    const extIdx = ALLOWED_EXTS.findIndex((ext) => lower.endsWith(ext));
    if (extIdx === -1) continue;

    // Prefer predictions.* or submission.* first
    const base = pathBasename(lower);
    const bonus = base.includes("prediction") || base.includes("submission") ? 0 : 10;
    candidates.push({
      name,
      method,
      compSize,
      uncompSize,
      localOffset,
      priority: bonus + extIdx,
    });
  }

  if (candidates.length === 0) {
    throw new Error(
      "File ZIP không chứa file bài nộp hợp lệ (.jsonl, .json, hoặc .csv)."
    );
  }

  candidates.sort((a, b) => a.priority - b.priority);
  const target = candidates[0];

  if (target.uncompSize > MAX_UNCOMPRESSED_BYTES) {
    throw new Error("File giải nén vượt quá giới hạn 5 MB.");
  }

  if (
    target.localOffset + 30 > zipBuffer.length ||
    zipBuffer.readUInt32LE(target.localOffset) !== 0x04034b50
  ) {
    throw new Error(`Header nội bộ bị lỗi cho tệp "${target.name}".`);
  }

  const localNameLen = zipBuffer.readUInt16LE(target.localOffset + 26);
  const localExtraLen = zipBuffer.readUInt16LE(target.localOffset + 28);
  const dataStart = target.localOffset + 30 + localNameLen + localExtraLen;
  const dataEnd = dataStart + target.compSize;

  if (dataEnd > zipBuffer.length) {
    throw new Error(`Dữ liệu nén bị cắt ngắn cho tệp "${target.name}".`);
  }

  const rawSlice = zipBuffer.subarray(dataStart, dataEnd);
  let output: Buffer;

  if (target.method === 0) {
    output = rawSlice;
  } else if (target.method === 8) {
    output = zlib.inflateRawSync(rawSlice, { maxOutputLength: MAX_UNCOMPRESSED_BYTES });
  } else {
    throw new Error(`Phương thức nén ZIP (${target.method}) không được hỗ trợ.`);
  }

  if (output.length > MAX_UNCOMPRESSED_BYTES) {
    throw new Error("File giải nén vượt quá giới hạn 5 MB.");
  }

  return {
    filename: pathBasename(target.name),
    content: output.toString("utf-8"),
  };
}

function pathBasename(p: string): string {
  const parts = p.split(/[\\/]/);
  return parts[parts.length - 1] || p;
}
