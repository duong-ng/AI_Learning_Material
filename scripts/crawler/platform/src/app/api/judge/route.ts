import { NextRequest, NextResponse } from "next/server";
import { evaluateSubmission } from "@/lib/judge-engine";
import { getJudgeSpecBySlug } from "@/lib/judge-specs";
import { extractSubmissionFromZip } from "@/lib/zip-extract";

export const maxDuration = 30;
const MAX_UPLOAD_BYTES = 4 * 1024 * 1024; // 4 MB

export async function POST(req: NextRequest) {
  try {
    const contentType = req.headers.get("content-type") || "";
    let slug = "";
    let filename: string | undefined;
    let content = "";

    if (contentType.includes("multipart/form-data")) {
      const formData = await req.formData();
      slug = String(formData.get("slug") || "").trim();
      const file = formData.get("file");
      const pasted = formData.get("content");

      if (file && file instanceof File) {
        if (file.size > MAX_UPLOAD_BYTES) {
          return NextResponse.json(
            { error: "File vượt quá giới hạn tối đa 4 MB." },
            { status: 400 }
          );
        }
        filename = file.name;
        const buf = Buffer.from(await file.arrayBuffer());
        if (file.name.toLowerCase().endsWith(".zip")) {
          const extracted = extractSubmissionFromZip(buf);
          filename = `${file.name} → ${extracted.filename}`;
          content = extracted.content;
        } else {
          content = buf.toString("utf-8");
        }
      } else if (typeof pasted === "string") {
        content = pasted;
        filename = String(formData.get("filename") || "pasted_submission");
      }
    } else {
      const body = await req.json();
      slug = String(body?.slug || "").trim();
      filename = body?.filename ? String(body.filename) : undefined;

      if (body?.useSample) {
        const spec = getJudgeSpecBySlug(slug);
        if (!spec) {
          return NextResponse.json(
            { error: `Không tìm thấy Judge cho bài toán "${slug}".` },
            { status: 404 }
          );
        }
        // Fetch sample from public CDN relative to current request origin (works seamlessly on Vercel)
        const sampleUrl = new URL(spec.sampleSubmissionPath, req.url);
        const sampleRes = await fetch(sampleUrl);
        if (!sampleRes.ok) {
          return NextResponse.json(
            { error: `Không tải được file mẫu từ ${spec.sampleSubmissionPath} (HTTP ${sampleRes.status}).` },
            { status: 500 }
          );
        }
        content = await sampleRes.text();
        filename = spec.sampleFilename;
      } else if (typeof body?.content === "string") {
        if (Buffer.byteLength(body.content, "utf-8") > MAX_UPLOAD_BYTES) {
          return NextResponse.json(
            { error: "Nội dung bài nộp vượt quá giới hạn 4 MB." },
            { status: 400 }
          );
        }
        content = body.content;
      }
    }

    if (!slug) {
      return NextResponse.json(
        { error: "Thiếu mã bài toán (slug)." },
        { status: 400 }
      );
    }

    const spec = getJudgeSpecBySlug(slug);
    if (!spec) {
      return NextResponse.json(
        { error: `Bài toán "${slug}" chưa có bộ test & judge tự động.` },
        { status: 404 }
      );
    }

    const result = evaluateSubmission(slug, content, filename);
    return NextResponse.json(result, { status: 200 });
  } catch (err: any) {
    return NextResponse.json(
      { error: err?.message || "Lỗi không xác định khi chấm bài." },
      { status: 400 }
    );
  }
}
