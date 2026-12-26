import judgeSpecsJson from "@/data/judge-specs.json";
import judgeGroundTruthJson from "@/data/judge-ground-truth.json";
import type {
  JudgeResult,
  JudgeSpec,
  JudgeSubMetric,
  JudgeValidation,
  JudgeVerdict,
} from "./judge-types";

const specs = judgeSpecsJson as Record<string, JudgeSpec>;
const groundTruths = judgeGroundTruthJson as Record<string, any>;

function clamp(v: number, lo: number, hi: number): number {
  return Math.max(lo, Math.min(hi, v));
}

function round2(v: number): number {
  return Math.round(v * 100) / 100;
}

function round6(v: number): number {
  return Math.round(v * 1e6) / 1e6;
}

function emptyValidation(expected: number): JudgeValidation {
  return {
    rowsSubmitted: 0,
    rowsExpected: expected,
    missingIds: [],
    extraIds: [],
    invalidEntries: [],
  };
}

function formatError(
  spec: JudgeSpec,
  message: string,
  validation?: Partial<JudgeValidation>,
  filename?: string
): JudgeResult {
  return {
    ok: false,
    slug: spec.slug,
    filename,
    verdict: "FORMAT_ERROR",
    score: 0,
    rawMetricName: spec.metricName,
    rawMetricValue: 0,
    baselineScore: spec.baselineScore,
    deltaVsBaseline: round2(-spec.baselineScore),
    message,
    subMetrics: [],
    validation: {
      ...emptyValidation(spec.testCount),
      ...validation,
    },
    evaluatedAt: new Date().toISOString(),
  };
}

function determineVerdict(score: number, baselineScore: number): JudgeVerdict {
  if (score >= 95 || score >= baselineScore + 15) return "ACCEPTED";
  if (score >= Math.max(0, baselineScore - 0.5)) return "BASELINE";
  return "PARTIAL";
}

function makeSuccessResult(
  spec: JudgeSpec,
  score: number,
  rawMetricName: string,
  rawMetricValue: number,
  subMetrics: JudgeSubMetric[],
  validation: JudgeValidation,
  message: string,
  filename?: string
): JudgeResult {
  const s = round2(clamp(score, 0, 100));
  const verdict = determineVerdict(s, spec.baselineScore);
  return {
    ok: true,
    slug: spec.slug,
    filename,
    verdict,
    score: s,
    rawMetricName,
    rawMetricValue: round6(rawMetricValue),
    baselineScore: spec.baselineScore,
    deltaVsBaseline: round2(s - spec.baselineScore),
    message,
    subMetrics,
    validation: {
      ...validation,
      missingIds: validation.missingIds.slice(0, 15),
      extraIds: validation.extraIds.slice(0, 15),
      invalidEntries: validation.invalidEntries.slice(0, 15),
    },
    evaluatedAt: new Date().toISOString(),
  };
}

// ---------------------------------------------------------------------------
// Parsing helpers
// ---------------------------------------------------------------------------
function parseCsv(raw: string): { headers: string[]; rows: Record<string, string>[] } {
  const text = raw.replace(/^\uFEFF/, "").replace(/\r\n/g, "\n").replace(/\r/g, "\n");
  const lines: string[][] = [];
  let row: string[] = [];
  let field = "";
  let inQuotes = false;

  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (inQuotes) {
      if (ch === '"') {
        if (text[i + 1] === '"') {
          field += '"';
          i++;
        } else {
          inQuotes = false;
        }
      } else {
        field += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ",") {
      row.push(field);
      field = "";
    } else if (ch === "\n") {
      row.push(field);
      if (row.some((c) => c.trim() !== "")) {
        lines.push(row);
      }
      row = [];
      field = "";
    } else {
      field += ch;
    }
  }
  row.push(field);
  if (row.some((c) => c.trim() !== "")) {
    lines.push(row);
  }

  if (lines.length === 0) {
    throw new Error("File CSV trống.");
  }

  const headers = lines[0].map((h) => h.trim());
  const rows: Record<string, string>[] = [];
  for (let r = 1; r < lines.length; r++) {
    const obj: Record<string, string> = {};
    for (let c = 0; c < headers.length; c++) {
      obj[headers[c]] = (lines[r][c] ?? "").trim();
    }
    rows.push(obj);
  }
  return { headers, rows };
}

function parseJsonOrJsonl(raw: string): any[] {
  const trimmed = raw.replace(/^\uFEFF/, "").trim();
  if (!trimmed) throw new Error("Nội dung JSON/JSONL trống.");
  if (trimmed.startsWith("[")) {
    const parsed = JSON.parse(trimmed);
    if (!Array.isArray(parsed)) throw new Error("JSON phải là mảng các phần tử.");
    return parsed;
  }
  if (trimmed.startsWith("{")) {
    // Could be single JSON object OR JSONL
    const lines = trimmed.split(/\r?\n/).filter((l) => l.trim().length > 0);
    if (lines.length > 1) {
      try {
        return lines.map((l) => JSON.parse(l));
      } catch {
        // Fall back to parsing as multi-line single JSON object
      }
    }
    const obj = JSON.parse(trimmed);
    if (Array.isArray(obj.predictions)) return obj.predictions;
    return [obj];
  }
  throw new Error("Không nhận dạng được định dạng JSON/JSONL.");
}

function parseFinite(val: string | number | undefined | null): number | null {
  if (val === undefined || val === null) return null;
  const s = typeof val === "string" ? val.trim() : String(val);
  if (!s) return null;
  const n = Number(s);
  return Number.isFinite(n) ? n : null;
}

// ---------------------------------------------------------------------------
// Core mathematical metrics (matches generate_benchmarks.py verbatim)
// ---------------------------------------------------------------------------
function computeMacroF1(yTrue: string[], yPred: string[], classes: string[]): number {
  if (classes.length === 0) return 0;
  let sumF1 = 0;
  for (const c of classes) {
    let tp = 0, fp = 0, fn = 0;
    for (let i = 0; i < yTrue.length; i++) {
      const t = yTrue[i] === c;
      const p = yPred[i] === c;
      if (t && p) tp++;
      else if (!t && p) fp++;
      else if (t && !p) fn++;
    }
    const prec = tp + fp > 0 ? tp / (tp + fp) : 0;
    const rec = tp + fn > 0 ? tp / (tp + fn) : 0;
    const f1 = prec + rec > 0 ? (2 * prec * rec) / (prec + rec) : 0;
    sumF1 += f1;
  }
  return sumF1 / classes.length;
}

function computeBalancedAccuracy(yTrue: string[], yPred: string[], classes: string[]): number {
  let sumRec = 0;
  let count = 0;
  for (const c of classes) {
    let pos = 0, tp = 0;
    for (let i = 0; i < yTrue.length; i++) {
      if (yTrue[i] === c) {
        pos++;
        if (yPred[i] === c) tp++;
      }
    }
    if (pos > 0) {
      sumRec += tp / pos;
      count++;
    }
  }
  return count > 0 ? sumRec / count : 0;
}

function computeRocAuc(yTrue: number[], yScore: number[]): number {
  const nPos = yTrue.reduce((a, b) => a + b, 0);
  const nNeg = yTrue.length - nPos;
  if (nPos === 0 || nNeg === 0) return 0.5;
  const pairs = yScore
    .map((s, i) => ({ s, y: yTrue[i] }))
    .sort((a, b) => a.s - b.s);
  const ranks = new Array<number>(pairs.length);
  let i = 0;
  while (i < pairs.length) {
    let j = i;
    while (j + 1 < pairs.length && pairs[j + 1].s === pairs[i].s) j++;
    const avgRank = (i + j) / 2 + 1;
    for (let k = i; k <= j; k++) ranks[k] = avgRank;
    i = j + 1;
  }
  let sumPosRanks = 0;
  for (let k = 0; k < pairs.length; k++) {
    if (pairs[k].y === 1) sumPosRanks += ranks[k];
  }
  return (sumPosRanks - (nPos * (nPos + 1)) / 2) / (nPos * nNeg);
}

function computeLogLoss(yTrue: number[], yProb: number[]): number {
  const eps = 1e-15;
  let total = 0;
  for (let i = 0; i < yTrue.length; i++) {
    const p = clamp(yProb[i], eps, 1 - eps);
    total += -(yTrue[i] * Math.log(p) + (1 - yTrue[i]) * Math.log(1 - p));
  }
  return total / yTrue.length;
}

function boxIoU(a: number[], b: number[]): number {
  const ix1 = Math.max(a[0], b[0]);
  const iy1 = Math.max(a[1], b[1]);
  const ix2 = Math.min(a[2], b[2]);
  const iy2 = Math.min(a[3], b[3]);
  const inter = Math.max(0, ix2 - ix1) * Math.max(0, iy2 - iy1);
  const areaA = Math.max(0, a[2] - a[0]) * Math.max(0, a[3] - a[1]);
  const areaB = Math.max(0, b[2] - b[0]) * Math.max(0, b[3] - b[1]);
  const union = areaA + areaB - inter;
  return union > 0 ? inter / union : 0;
}

function computeMap50(
  gtByImg: Record<string, number[][]>,
  predByImg: Record<string, number[][]>,
  numClasses: number,
  iouThreshold = 0.5
): number {
  const aps: number[] = [];
  for (let cls = 0; cls < numClasses; cls++) {
    let totalGt = 0;
    const gtCls: Record<string, Array<{ box: number[]; used: boolean }>> = {};
    for (const [imgId, boxes] of Object.entries(gtByImg)) {
      const cboxes = boxes
        .filter((b) => Math.round(b[4]) === cls)
        .map((b) => ({ box: [b[0], b[1], b[2], b[3]], used: false }));
      if (cboxes.length > 0) {
        gtCls[imgId] = cboxes;
        totalGt += cboxes.length;
      }
    }
    if (totalGt === 0) continue;
    const preds: Array<{ score: number; imgId: string; box: number[] }> = [];
    for (const [imgId, boxes] of Object.entries(predByImg)) {
      for (const b of boxes) {
        if (Math.round(b[4]) === cls) {
          preds.push({ score: Number(b[5] ?? 1), imgId, box: [b[0], b[1], b[2], b[3]] });
        }
      }
    }
    preds.sort((a, b) => b.score - a.score);
    const tps: number[] = [];
    const fps: number[] = [];
    for (const p of preds) {
      let bestIoU = 0;
      let bestIdx = -1;
      const list = gtCls[p.imgId];
      if (list) {
        for (let idx = 0; idx < list.length; idx++) {
          if (list[idx].used) continue;
          const iou = boxIoU(p.box, list[idx].box);
          if (iou > bestIoU) {
            bestIoU = iou;
            bestIdx = idx;
          }
        }
      }
      if (bestIoU >= iouThreshold && bestIdx >= 0) {
        list[bestIdx].used = true;
        tps.push(1);
        fps.push(0);
      } else {
        tps.push(0);
        fps.push(1);
      }
    }
    let cumTp = 0;
    let cumFp = 0;
    const mrec = [0];
    const mpre = [0];
    for (let i = 0; i < tps.length; i++) {
      cumTp += tps[i];
      cumFp += fps[i];
      mrec.push(cumTp / totalGt);
      mpre.push(cumTp / (cumTp + cumFp));
    }
    mrec.push(1);
    mpre.push(0);
    for (let i = mpre.length - 2; i >= 0; i--) {
      mpre[i] = Math.max(mpre[i], mpre[i + 1]);
    }
    let ap = 0;
    for (let i = 1; i < mrec.length; i++) {
      if (mrec[i] !== mrec[i - 1]) {
        ap += (mrec[i] - mrec[i - 1]) * mpre[i];
      }
    }
    aps.push(ap);
  }
  return aps.length > 0 ? aps.reduce((a, b) => a + b, 0) / aps.length : 0;
}

function replayRobotDelivery(scenario: any, actions: number[]): { ok: boolean; reason: string } {
  const size: number = scenario.grid_size ?? 8;
  const wallSet = new Set<string>((scenario.walls as number[][]).map((w) => `${w[0]},${w[1]}`));
  let r: number = scenario.start[0];
  let c: number = scenario.start[1];
  const pkgR: number = scenario.package[0];
  const pkgC: number = scenario.package[1];
  const dstR: number = scenario.destination[0];
  const dstC: number = scenario.destination[1];
  const stepLimit: number = scenario.step_limit ?? 64;

  let carrying = false;
  if (!Array.isArray(actions)) return { ok: false, reason: "actions không phải mảng" };
  const limit = Math.min(actions.length, stepLimit);

  for (let i = 0; i < limit; i++) {
    const a = actions[i];
    if (!Number.isInteger(a) || a < 0 || a > 5) {
      return { ok: false, reason: `Hành động không hợp lệ: ${a}` };
    }
    if (a === 0 && r + 1 < size && !wallSet.has(`${r + 1},${c}`)) r += 1; // south
    else if (a === 1 && r - 1 >= 0 && !wallSet.has(`${r - 1},${c}`)) r -= 1; // north
    else if (a === 2 && c + 1 < size && !wallSet.has(`${r},${c + 1}`)) c += 1; // east
    else if (a === 3 && c - 1 >= 0 && !wallSet.has(`${r},${c - 1}`)) c -= 1; // west
    else if (a === 4 && !carrying && r === pkgR && c === pkgC) carrying = true; // pickup
    else if (a === 5 && carrying && r === dstR && c === dstC) {
      return { ok: true, reason: `Giao thành công sau ${i + 1} bước` };
    }
  }
  return { ok: false, reason: carrying ? "Chưa tới điểm giao" : "Chưa nhặt hàng" };
}

// ---------------------------------------------------------------------------
// Main entry point
// ---------------------------------------------------------------------------
export function evaluateSubmission(
  slug: string,
  rawContent: string,
  filename?: string
): JudgeResult {
  const spec = specs[slug];
  const gt = groundTruths[slug];

  if (!spec || !gt) {
    return {
      ok: false,
      slug,
      filename,
      verdict: "FORMAT_ERROR",
      score: 0,
      rawMetricName: "N/A",
      rawMetricValue: 0,
      baselineScore: 0,
      deltaVsBaseline: 0,
      message: `Bài toán "${slug}" chưa có bộ test & judge tự động (có thể là bài chứng minh lý thuyết).`,
      subMetrics: [],
      validation: emptyValidation(0),
      evaluatedAt: new Date().toISOString(),
    };
  }

  if (!rawContent || !rawContent.trim()) {
    return formatError(spec, "Nội dung file bài nộp đang trống.", undefined, filename);
  }

  try {
    switch (gt.family) {
      case "accuracy":
      case "macro_f1":
      case "old_new_accuracy":
      case "scaled_balanced_accuracy": {
        const { headers, rows } = parseCsv(rawContent);
        const idCol: string = gt.idCol;
        const targetCol: string = gt.targetCol;
        if (!headers.includes(idCol) || !headers.includes(targetCol)) {
          return formatError(
            spec,
            `Thiếu cột bắt buộc. Yêu cầu: ${idCol},${targetCol}. Nhận được: ${headers.join(",")}.`,
            undefined,
            filename
          );
        }
        const labels = gt.labels as Record<string, string>;
        const expectedIds = Object.keys(labels);
        const predMap = new Map<string, string>();
        const extraIds: string[] = [];
        for (const r of rows) {
          const id = r[idCol];
          if (!id) continue;
          if (!(id in labels)) extraIds.push(id);
          predMap.set(id, r[targetCol]);
        }
        const missingIds = expectedIds.filter((id) => !predMap.has(id));
        if (rows.length === 0 || missingIds.length === expectedIds.length) {
          return formatError(
            spec,
            `Không tìm thấy ID nào khớp với bộ test (mong đợi ${expectedIds.length} dòng).`,
            { rowsSubmitted: rows.length, missingIds },
            filename
          );
        }
        const yTrue = expectedIds.map((id) => String(labels[id]));
        const yPred = expectedIds.map((id) => predMap.get(id) ?? "__MISSING__");
        const correct = yTrue.filter((t, i) => t === yPred[i]).length;
        const acc = correct / expectedIds.length;
        const validation: JudgeValidation = {
          rowsSubmitted: rows.length,
          rowsExpected: expectedIds.length,
          missingIds,
          extraIds,
          invalidEntries: [],
        };

        if (gt.family === "accuracy") {
          return makeSuccessResult(
            spec,
            acc * 100,
            "Accuracy",
            acc,
            [
              { label: "Đúng / Tổng", value: `${correct} / ${expectedIds.length}` },
              { label: "Accuracy", value: `${(acc * 100).toFixed(2)}%` },
            ],
            validation,
            `Chấm hoàn tất: ${correct}/${expectedIds.length} mẫu chính xác (${(acc * 100).toFixed(2)}%).`,
            filename
          );
        }

        if (gt.family === "macro_f1") {
          const classes = gt.classes as string[];
          const mf1 = computeMacroF1(yTrue, yPred, classes);
          const subs: JudgeSubMetric[] = [
            { label: "Macro F1", value: mf1.toFixed(4) },
            { label: "Accuracy", value: `${(acc * 100).toFixed(2)}%` },
          ];
          if (Array.isArray(gt.oldClasses) && Array.isArray(gt.newClasses)) {
            const oldF1 = computeMacroF1(yTrue, yPred, gt.oldClasses);
            const newF1 = computeMacroF1(yTrue, yPred, gt.newClasses);
            subs.push({ label: "Old Classes F1 (0–4)", value: oldF1.toFixed(4) });
            subs.push({ label: "New Classes F1 (5–6)", value: newF1.toFixed(4) });
          }
          return makeSuccessResult(
            spec,
            mf1 * 100,
            "Macro F1",
            mf1,
            subs,
            validation,
            `Chấm hoàn tất: Macro F1 = ${mf1.toFixed(4)} (${(mf1 * 100).toFixed(2)} điểm).`,
            filename
          );
        }

        if (gt.family === "old_new_accuracy") {
          const oldSet = new Set<string>(gt.oldClasses);
          const newSet = new Set<string>(gt.newClasses);
          let oldOk = 0, oldTot = 0, newOk = 0, newTot = 0;
          for (let i = 0; i < yTrue.length; i++) {
            if (oldSet.has(yTrue[i])) {
              oldTot++;
              if (yTrue[i] === yPred[i]) oldOk++;
            } else if (newSet.has(yTrue[i])) {
              newTot++;
              if (yTrue[i] === yPred[i]) newOk++;
            }
          }
          const oldAcc = oldTot > 0 ? oldOk / oldTot : 0;
          const newAcc = newTot > 0 ? newOk / newTot : 0;
          const comb = 0.5 * oldAcc + 0.5 * newAcc;
          return makeSuccessResult(
            spec,
            comb * 100,
            "50/50 Old-New Accuracy",
            comb,
            [
              { label: "Acc_old (16 lớp cũ)", value: `${(oldAcc * 100).toFixed(2)}% (${oldOk}/${oldTot})` },
              { label: "Acc_new (13 lớp mới)", value: `${(newAcc * 100).toFixed(2)}% (${newOk}/${newTot})` },
              { label: "Overall Acc", value: `${(acc * 100).toFixed(2)}%` },
            ],
            validation,
            `Điểm IOAI 2026 Task 1 = 0.5×${(oldAcc * 100).toFixed(1)}% + 0.5×${(newAcc * 100).toFixed(1)}% = ${(comb * 100).toFixed(2)}%.`,
            filename
          );
        }

        // scaled_balanced_accuracy
        const classes = gt.classes as string[];
        const ba = computeBalancedAccuracy(yTrue, yPred, classes);
        const scaled = ba <= 0.75 ? 0 : ba >= 0.98 ? 100 : (100 * (ba - 0.75)) / 0.23;
        return makeSuccessResult(
          spec,
          scaled,
          "Balanced Accuracy",
          ba,
          [
            { label: "Balanced Accuracy", value: `${(ba * 100).toFixed(2)}%` },
            { label: "Polish OAI Score", value: `${scaled.toFixed(2)} / 100` },
            { label: "Raw Accuracy", value: `${(acc * 100).toFixed(2)}%` },
          ],
          validation,
          `Balanced Accuracy = ${(ba * 100).toFixed(2)}% → Điểm Polish OAI = ${scaled.toFixed(2)}/100.`,
          filename
        );
      }

      case "roc_auc":
      case "log_loss": {
        const { headers, rows } = parseCsv(rawContent);
        const idCol: string = gt.idCol;
        const targetCol: string = gt.targetCol;
        if (!headers.includes(idCol) || !headers.includes(targetCol)) {
          return formatError(
            spec,
            `Thiếu cột bắt buộc. Yêu cầu: ${idCol},${targetCol}.`,
            undefined,
            filename
          );
        }
        const labels = gt.labels as Record<string, number>;
        const expectedIds = Object.keys(labels);
        const predMap = new Map<string, number>();
        const invalidEntries: string[] = [];
        const extraIds: string[] = [];
        for (const r of rows) {
          const id = r[idCol];
          if (!id) continue;
          if (!(id in labels)) extraIds.push(id);
          const v = parseFinite(r[targetCol]);
          if (v === null) {
            invalidEntries.push(`${id}: "${r[targetCol]}" không phải số`);
          } else {
            predMap.set(id, v);
          }
        }
        const missingIds = expectedIds.filter((id) => !predMap.has(id));
        if (missingIds.length > expectedIds.length * 0.5) {
          return formatError(
            spec,
            `Quá nhiều ID bị thiếu hoặc không hợp lệ (${missingIds.length}/${expectedIds.length}).`,
            { rowsSubmitted: rows.length, missingIds, invalidEntries },
            filename
          );
        }
        const yTrue = expectedIds.map((id) => Number(labels[id]));
        const yScore = expectedIds.map((id) => predMap.get(id) ?? 0.5);
        const validation: JudgeValidation = {
          rowsSubmitted: rows.length,
          rowsExpected: expectedIds.length,
          missingIds,
          extraIds,
          invalidEntries,
        };
        if (gt.family === "roc_auc") {
          const auc = computeRocAuc(yTrue, yScore);
          const binOk = yTrue.filter((t, i) => (yScore[i] >= 0.5 ? 1 : 0) === t).length;
          const acc = binOk / yTrue.length;
          return makeSuccessResult(
            spec,
            auc * 100,
            "ROC-AUC",
            auc,
            [
              { label: "ROC-AUC", value: auc.toFixed(4) },
              { label: "Accuracy (@0.5)", value: `${(acc * 100).toFixed(2)}%` },
            ],
            validation,
            `Chấm hoàn tất: ROC-AUC = ${auc.toFixed(4)} (${(auc * 100).toFixed(2)} điểm).`,
            filename
          );
        } else {
          const ll = computeLogLoss(yTrue, yScore);
          const norm = clamp(100 * (1 - ll / Math.log(2)), 0, 100);
          return makeSuccessResult(
            spec,
            norm,
            "Log Loss",
            ll,
            [
              { label: "Log Loss (càng nhỏ càng tốt)", value: ll.toFixed(5) },
              { label: "Điểm quy đổi (vs 0.693)", value: `${norm.toFixed(2)} / 100` },
            ],
            validation,
            `Log Loss = ${ll.toFixed(5)} (điểm quy đổi: ${norm.toFixed(2)}/100).`,
            filename
          );
        }
      }

      case "cer": {
        const { headers, rows } = parseCsv(rawContent);
        const idCol: string = gt.idCol;
        const targetCol: string = gt.targetCol;
        if (!headers.includes(idCol) || !headers.includes(targetCol)) {
          return formatError(spec, `Thiếu cột bắt buộc: ${idCol},${targetCol}.`, undefined, filename);
        }
        const labels = gt.labels as Record<string, string>;
        const expectedIds = Object.keys(labels);
        const predMap = new Map<string, string>();
        for (const r of rows) {
          if (r[idCol]) predMap.set(r[idCol], r[targetCol] ?? "");
        }
        const missingIds = expectedIds.filter((id) => !predMap.has(id));
        if (missingIds.length === expectedIds.length) {
          return formatError(spec, "Không có ID nào khớp.", { rowsSubmitted: rows.length, missingIds }, filename);
        }
        let totalChars = 0;
        let errs = 0;
        let exact = 0;
        for (const id of expectedIds) {
          const t = labels[id];
          const p = predMap.get(id) ?? "";
          totalChars += t.length;
          if (p === t) exact++;
          const m = Math.min(t.length, p.length);
          for (let i = 0; i < m; i++) {
            if (t[i] !== p[i]) errs++;
          }
          errs += Math.abs(t.length - p.length);
        }
        const cer = totalChars > 0 ? errs / totalChars : 1;
        const norm = clamp(100 * (1 - cer / 0.15), 0, 100);
        return makeSuccessResult(
          spec,
          norm,
          "CER",
          cer,
          [
            { label: "CER (càng nhỏ càng tốt)", value: cer.toFixed(5) },
            { label: "Exact Match Sentences", value: `${exact} / ${expectedIds.length}` },
            { label: "Mismatched Characters", value: `${errs} / ${totalChars}` },
          ],
          { rowsSubmitted: rows.length, rowsExpected: expectedIds.length, missingIds, extraIds: [], invalidEntries: [] },
          `CER = ${cer.toFixed(5)} (${errs}/${totalChars} ký tự sai, khớp hoàn toàn ${exact}/${expectedIds.length} câu).`,
          filename
        );
      }

      case "regression": {
        const { headers, rows } = parseCsv(rawContent);
        const idCol: string = gt.idCol;
        const targetCols: string[] = gt.targetCols;
        const missingCols = [idCol, ...targetCols].filter((c) => !headers.includes(c));
        if (missingCols.length > 0) {
          return formatError(spec, `Thiếu cột bắt buộc: ${missingCols.join(", ")}.`, undefined, filename);
        }
        const labels = gt.labels as Record<string, number[]>;
        const expectedIds = Object.keys(labels);
        const predMap = new Map<string, number[]>();
        const invalidEntries: string[] = [];
        for (const r of rows) {
          const id = r[idCol];
          if (!id) continue;
          const vals: number[] = [];
          let bad = false;
          for (const tc of targetCols) {
            const v = parseFinite(r[tc]);
            if (v === null) {
              invalidEntries.push(`${id}.${tc}: "${r[tc]}" không hợp lệ`);
              bad = true;
            } else {
              vals.push(v);
            }
          }
          if (!bad) predMap.set(id, vals);
        }
        const missingIds = expectedIds.filter((id) => !predMap.has(id));
        if (missingIds.length > 0 && missingIds.length === expectedIds.length) {
          return formatError(spec, "Không có dòng dự đoán số hợp lệ nào.", { rowsSubmitted: rows.length, missingIds, invalidEntries }, filename);
        }
        let sqErr = 0, absErr = 0, maxAbs = 0, n = 0;
        for (const id of expectedIds) {
          const tArr = labels[id];
          const pArr = predMap.get(id);
          if (!pArr) {
            for (const tv of tArr) {
              const penalty = Math.max(Math.abs(tv), Number(gt.scaleRef));
              sqErr += penalty * penalty;
              absErr += penalty;
              maxAbs = Math.max(maxAbs, penalty);
              n++;
            }
            continue;
          }
          for (let j = 0; j < tArr.length; j++) {
            const d = Math.abs(pArr[j] - tArr[j]);
            sqErr += d * d;
            absErr += d;
            if (d > maxAbs) maxAbs = d;
            n++;
          }
        }
        const mse = sqErr / n;
        const rmse = Math.sqrt(mse);
        const mae = absErr / n;
        const kind: string = gt.metricKind;
        const raw = kind === "mse" ? mse : kind === "rmse" ? rmse : mae;
        const scaleRef = Number(gt.scaleRef);
        const norm = clamp(100 * (1 - raw / scaleRef), 0, 100);
        const subs: JudgeSubMetric[] = [
          { label: kind.toUpperCase(), value: raw < 1e-3 ? raw.toExponential(3) : raw.toFixed(5) },
          { label: "RMSE", value: rmse < 1e-3 ? rmse.toExponential(3) : rmse.toFixed(5) },
          { label: "MAE", value: mae < 1e-3 ? mae.toExponential(3) : mae.toFixed(5) },
          { label: "Max Abs Error", value: maxAbs < 1e-3 ? maxAbs.toExponential(3) : maxAbs.toFixed(5) },
        ];
        if (typeof gt.tolerance === "number") {
          subs.push({
            label: `Tolerance (${gt.tolerance})`,
            value: maxAbs <= gt.tolerance ? "PASS ✓" : "EXCEEDED",
          });
        }
        return makeSuccessResult(
          spec,
          norm,
          kind.toUpperCase(),
          raw,
          subs,
          { rowsSubmitted: rows.length, rowsExpected: expectedIds.length, missingIds, extraIds: [], invalidEntries },
          `Chấm hoàn tất: ${kind.toUpperCase()} = ${raw < 1e-3 ? raw.toExponential(3) : raw.toFixed(5)} (điểm quy đổi: ${norm.toFixed(2)}/100).`,
          filename
        );
      }

      case "pendulum_exp_score": {
        const { headers, rows } = parseCsv(rawContent);
        const cols: string[] = gt.columns;
        const missingCols = cols.filter((c) => !headers.includes(c));
        if (missingCols.length > 0 || rows.length === 0) {
          return formatError(spec, `Cần 1 dòng CSV với 5 cột: ${cols.join(",")}.`, undefined, filename);
        }
        const r = rows[0];
        const truth = gt.truth as Record<string, number>;
        const pred: Record<string, number> = {};
        for (const c of cols) {
          const v = parseFinite(r[c]);
          if (v === null) {
            return formatError(spec, `Giá trị cột "${c}" không phải số thực hợp lệ.`, { invalidEntries: [`${c}=${r[c]}`] }, filename);
          }
          pred[c] = v;
        }
        const s1 = Math.exp(-10 * Math.abs(pred.l - truth.l));
        const s2 = Math.exp(-10 * Math.abs(pred.miu - truth.miu));
        const s3 = Math.exp(-1 * Math.abs(pred.F - truth.F));
        const s4 = Math.exp(-10 * Math.abs(pred.t_nextzerotheta - truth.t_nextzerotheta));
        const s5 = Math.exp(-10 * Math.abs(pred.t_Fput - truth.t_Fput));
        const total = (s1 + s2 + s3 + s4 + s5) / 5;
        return makeSuccessResult(
          spec,
          total * 100,
          "NOAI Exp Score",
          total,
          [
            { label: "S1 (l)", value: s1.toFixed(4) },
            { label: "S2 (μ / miu)", value: s2.toFixed(4) },
            { label: "S3 (F)", value: s3.toFixed(4) },
            { label: "S4 (t_nextzerotheta)", value: s4.toFixed(4) },
            { label: "S5 (t_Fput)", value: s5.toFixed(4) },
          ],
          { rowsSubmitted: rows.length, rowsExpected: 1, missingIds: [], extraIds: [], invalidEntries: [] },
          `Điểm tổng NOAI 2024 Pendulum = ${total.toFixed(4)} (${(total * 100).toFixed(2)}/100).`,
          filename
        );
      }

      case "segmentation": {
        let items: Array<{ id: string; mask: number[] }> = [];
        const trimmed = rawContent.trim();
        if (trimmed.startsWith("{") || trimmed.startsWith("[")) {
          const arr = parseJsonOrJsonl(rawContent);
          items = arr.map((it) => ({ id: String(it.id ?? ""), mask: Array.isArray(it.mask) ? it.mask.map(Number) : [] }));
        } else {
          const { headers, rows } = parseCsv(rawContent);
          if (!headers.includes("id") || !headers.includes("mask")) {
            return formatError(spec, "Chấp nhận JSON `{predictions:[{id,mask}]}` hoặc CSV `id,mask`.", undefined, filename);
          }
          items = rows.map((r) => ({ id: r.id, mask: (r.mask || "").split(/\s+/).filter(Boolean).map(Number) }));
        }
        const masks = gt.masks as Record<string, number[]>;
        const maskLen: number = gt.maskLength;
        const expectedIds = Object.keys(masks);
        const predMap = new Map<string, number[]>();
        const invalidEntries: string[] = [];
        for (const it of items) {
          if (!it.id) continue;
          if (it.mask.length !== maskLen || it.mask.some((x) => !Number.isFinite(x))) {
            invalidEntries.push(`${it.id}: độ dài mask ${it.mask.length} ≠ ${maskLen}`);
          } else {
            predMap.set(it.id, it.mask.map((x) => Math.round(x)));
          }
        }
        const missingIds = expectedIds.filter((id) => !predMap.has(id));
        if (missingIds.length === expectedIds.length) {
          return formatError(spec, "Không có mask hợp lệ nào khớp kích thước yêu cầu.", { rowsSubmitted: items.length, missingIds, invalidEntries }, filename);
        }
        const validation: JudgeValidation = {
          rowsSubmitted: items.length,
          rowsExpected: expectedIds.length,
          missingIds,
          extraIds: [],
          invalidEntries,
        };

        if (gt.mode === "mean_iou") {
          const numClasses: number = gt.numClasses;
          const ious: number[] = [];
          for (let c = 0; c < numClasses; c++) {
            let inter = 0, union = 0;
            for (const id of expectedIds) {
              const gArr = masks[id];
              const pArr = predMap.get(id) ?? new Array(maskLen).fill(-1);
              for (let i = 0; i < maskLen; i++) {
                const tg = gArr[i] === c;
                const tp = pArr[i] === c;
                if (tg && tp) inter++;
                if (tg || tp) union++;
              }
            }
            if (union > 0) ious.push(inter / union);
          }
          const miou = ious.reduce((a, b) => a + b, 0) / Math.max(1, ious.length);
          return makeSuccessResult(
            spec,
            miou * 100,
            "Mean IoU",
            miou,
            ious.map((v, idx) => ({ label: `IoU class ${idx}`, value: v.toFixed(4) })),
            validation,
            `Mean IoU (${numClasses} lớp) = ${miou.toFixed(4)} (${(miou * 100).toFixed(2)}%).`,
            filename
          );
        }

        if (gt.mode === "weighted_acc") {
          const weights = gt.weights as Record<string, number>;
          let totScore = 0, totMax = 0;
          for (const id of expectedIds) {
            const gArr = masks[id];
            const pArr = predMap.get(id) ?? new Array(maskLen).fill(-1);
            for (let i = 0; i < maskLen; i++) {
              const w = Number(weights[String(gArr[i])] ?? 1);
              totMax += w;
              if (gArr[i] === pArr[i]) totScore += w;
            }
          }
          const wacc = totMax > 0 ? totScore / totMax : 0;
          return makeSuccessResult(
            spec,
            wacc * 100,
            "Weighted Accuracy",
            wacc,
            [
              { label: "Weighted Points", value: `${totScore.toLocaleString()} / ${totMax.toLocaleString()}` },
              { label: "Normalized Score", value: wacc.toFixed(4) },
            ],
            validation,
            `Điểm trọng số IOAI Radar = ${wacc.toFixed(4)} (${(wacc * 100).toFixed(2)}%).`,
            filename
          );
        }

        // weather_dice_rain
        let diceSum = 0, rainOk = 0;
        for (const id of expectedIds) {
          const gArr = masks[id];
          const pArr = predMap.get(id) ?? new Array(maskLen).fill(0);
          let inter = 0, gSum = 0, pSum = 0;
          for (let i = 0; i < maskLen; i++) {
            const g = gArr[i] > 0 ? 1 : 0;
            const p = pArr[i] > 0 ? 1 : 0;
            if (g && p) inter++;
            gSum += g;
            pSum += p;
          }
          const denom = gSum + pSum;
          diceSum += denom === 0 ? 1 : (2 * inter) / denom;
          if ((gSum > 0) === (pSum > 0)) rainOk++;
        }
        const meanDice = diceSum / expectedIds.length;
        const rainAcc = rainOk / expectedIds.length;
        const score = 0.5 * meanDice + 0.5 * rainAcc;
        return makeSuccessResult(
          spec,
          score * 100,
          "Composite (Dice + Rain Acc)",
          score,
          [
            { label: "Mean Dice Score", value: meanDice.toFixed(4) },
            { label: "Image-level Rain Acc", value: `${(rainAcc * 100).toFixed(2)}% (${rainOk}/${expectedIds.length})` },
          ],
          validation,
          `IOAI Weather = 0.5×${meanDice.toFixed(4)} + 0.5×${rainAcc.toFixed(4)} = ${score.toFixed(4)}.`,
          filename
        );
      }

      case "detection_map": {
        const arr = parseJsonOrJsonl(rawContent);
        const gtBoxes = gt.boxes as Record<string, number[][]>;
        const predBoxes: Record<string, number[][]> = {};
        for (const it of arr) {
          if (it.image_id && Array.isArray(it.boxes)) {
            predBoxes[String(it.image_id)] = it.boxes.map((b: any) => [
              Number(b[0]), Number(b[1]), Number(b[2]), Number(b[3]), Number(b[4]), Number(b[5] ?? 1),
            ]);
          }
        }
        if (Object.keys(predBoxes).length === 0) {
          return formatError(spec, "Không tìm thấy danh sách `boxes` hợp lệ theo `image_id`.", undefined, filename);
        }
        const expectedIds = Object.keys(gtBoxes);
        const missingIds = expectedIds.filter((id) => !(id in predBoxes));
        const map50 = computeMap50(gtBoxes, predBoxes, gt.numClasses, gt.iouThreshold ?? 0.5);
        return makeSuccessResult(
          spec,
          map50 * 100,
          "mAP@0.5",
          map50,
          [
            { label: "mAP@IoU=0.5", value: map50.toFixed(4) },
            { label: "Images submitted", value: `${Object.keys(predBoxes).length} / ${expectedIds.length}` },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds, extraIds: [], invalidEntries: [] },
          `mAP@0.5 (9 mệnh giá xu) = ${map50.toFixed(4)} (${(map50 * 100).toFixed(2)}/100).`,
          filename
        );
      }

      case "pixel_crop": {
        const arr = parseJsonOrJsonl(rawContent);
        const items = gt.items as Record<string, { box: number[]; label: string }>;
        const maxFrac = Number(gt.maxAreaFraction ?? 0.0625);
        const imgArea = Number(gt.imageWidth ?? 224) * Number(gt.imageHeight ?? 224);
        const predMap = new Map<string, any>();
        for (const it of arr) {
          if (it.image_id) predMap.set(String(it.image_id), it);
        }
        const expectedIds = Object.keys(items);
        if (predMap.size === 0) {
          return formatError(spec, "Không tìm thấy trường `image_id` trong JSON.", undefined, filename);
        }
        let okCount = 0, areaViol = 0, labelOk = 0;
        for (const id of expectedIds) {
          const p = predMap.get(id);
          if (!p) continue;
          const x1 = Number(p.x1), y1 = Number(p.y1), x2 = Number(p.x2), y2 = Number(p.y2);
          const lbl = String(p.label ?? "").toLowerCase().trim();
          const gtIt = items[id];
          const w = Math.max(0, x2 - x1);
          const h = Math.max(0, y2 - y1);
          const areaFrac = (w * h) / imgArea;
          const areaValid = areaFrac > 0 && areaFrac <= maxFrac + 1e-9;
          if (!areaValid) areaViol++;
          const lblValid = lbl === gtIt.label.toLowerCase();
          if (lblValid) labelOk++;
          const [gx1, gy1, gx2, gy2] = gtIt.box;
          const inter = Math.max(0, Math.min(x2, gx2) - Math.max(x1, gx1)) * Math.max(0, Math.min(y2, gy2) - Math.max(y1, gy1));
          const minArea = Math.min(w * h, Math.max(0, gx2 - gx1) * Math.max(0, gy2 - gy1));
          const overlapOk = minArea > 0 && inter / minArea >= 0.5;
          if (areaValid && lblValid && overlapOk) okCount++;
        }
        const score = okCount / expectedIds.length;
        return makeSuccessResult(
          spec,
          score * 100,
          "Constrained Crop Accuracy",
          score,
          [
            { label: "Đạt đủ 3 điều kiện", value: `${okCount} / ${expectedIds.length}` },
            { label: "Đúng nhãn loài", value: `${labelOk} / ${expectedIds.length}` },
            { label: "Vi phạm diện tích > 6.25%", value: String(areaViol) },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `Đạt ${okCount}/${expectedIds.length} ảnh hợp lệ (${(score * 100).toFixed(2)}%).`,
          filename
        );
      }

      case "hits_ndcg_10": {
        const arr = parseJsonOrJsonl(rawContent);
        const goldMap = gt.gold as Record<string, string>;
        const expectedIds = Object.keys(goldMap);
        const predMap = new Map<string, string[]>();
        for (const it of arr) {
          if (it.id && Array.isArray(it.guesses)) {
            predMap.set(String(it.id), it.guesses.slice(0, 10).map((g: any) => String(g).toLowerCase().trim()));
          }
        }
        if (predMap.size === 0) {
          return formatError(spec, "Cần định dạng JSONL với các trường `id` và `guesses` (mảng ≤10 từ).", undefined, filename);
        }
        let hits = 0, ndcg = 0;
        for (const id of expectedIds) {
          const gold = goldMap[id].toLowerCase().trim();
          const guesses = predMap.get(id) ?? [];
          const idx = guesses.indexOf(gold);
          if (idx !== -1) {
            hits += 1;
            ndcg += 1 / Math.log2(idx + 2);
          }
        }
        const h10 = hits / expectedIds.length;
        const n10 = ndcg / expectedIds.length;
        const comb = 0.9 * h10 + 0.1 * n10;
        return makeSuccessResult(
          spec,
          comb * 100,
          "0.9×Hits@10 + 0.1×NDCG@10",
          comb,
          [
            { label: "Hits@10", value: `${(h10 * 100).toFixed(2)}% (${hits}/${expectedIds.length})` },
            { label: "NDCG@10", value: n10.toFixed(4) },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `Final Score = 0.9×${h10.toFixed(4)} + 0.1×${n10.toFixed(4)} = ${comb.toFixed(4)}.`,
          filename
        );
      }

      case "scifact_retrieval": {
        const arr = parseJsonOrJsonl(rawContent);
        const claims = gt.claims as Record<string, { gold_doc: string; verdict: string }>;
        const verdicts: string[] = gt.verdicts;
        const expectedIds = Object.keys(claims);
        const predMap = new Map<string, { doc_ids: string[]; verdict: string }>();
        for (const it of arr) {
          if (it.claim_id) {
            predMap.set(String(it.claim_id), {
              doc_ids: Array.isArray(it.doc_ids) ? it.doc_ids.slice(0, 5).map(String) : [],
              verdict: String(it.verdict ?? "").toUpperCase().trim(),
            });
          }
        }
        if (predMap.size === 0) {
          return formatError(spec, "Cần định dạng JSONL gồm `claim_id`, `doc_ids`, `verdict`.", undefined, filename);
        }
        let mrrSum = 0;
        const vTrue: string[] = [];
        const vPred: string[] = [];
        for (const id of expectedIds) {
          const g = claims[id];
          const p = predMap.get(id);
          vTrue.push(g.verdict);
          vPred.push(p?.verdict ?? "__MISSING__");
          if (p) {
            const idx = p.doc_ids.indexOf(g.gold_doc);
            if (idx !== -1) mrrSum += 1 / (idx + 1);
          }
        }
        const mrr = mrrSum / expectedIds.length;
        const mf1 = computeMacroF1(vTrue, vPred, verdicts);
        const comb = 0.5 * mrr + 0.5 * mf1;
        return makeSuccessResult(
          spec,
          comb * 100,
          "0.5×MRR@5 + 0.5×MacroF1",
          comb,
          [
            { label: "MRR@5", value: mrr.toFixed(4) },
            { label: "Verdict Macro F1", value: mf1.toFixed(4) },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `SciFact Score = 0.5×${mrr.toFixed(4)} + 0.5×${mf1.toFixed(4)} = ${comb.toFixed(4)}.`,
          filename
        );
      }

      case "animal_deduction": {
        const arr = parseJsonOrJsonl(rawContent);
        const answers = gt.answers as Record<string, string>;
        const maxQ = Number(gt.maxQueries ?? 15);
        const penalty = Number(gt.penalty ?? 0.02);
        const expectedIds = Object.keys(answers);
        const predMap = new Map<string, { animal: string; queries: number }>();
        for (const it of arr) {
          if (it.row_id) {
            predMap.set(String(it.row_id), {
              animal: String(it.predicted_animal ?? "").toLowerCase().trim(),
              queries: Number(it.queries_used ?? maxQ),
            });
          }
        }
        if (predMap.size === 0) {
          return formatError(spec, "Cần định dạng JSONL gồm `row_id`, `predicted_animal`, `queries_used`.", undefined, filename);
        }
        let sumScore = 0, solved = 0, qSum = 0;
        for (const id of expectedIds) {
          const p = predMap.get(id);
          if (!p) continue;
          const q = Number.isFinite(p.queries) ? Math.max(0, p.queries) : maxQ;
          qSum += q;
          if (q <= maxQ && p.animal === answers[id].toLowerCase()) {
            solved++;
            sumScore += Math.max(0, 1 - penalty * q);
          }
        }
        const mean = sumScore / expectedIds.length;
        return makeSuccessResult(
          spec,
          mean * 100,
          "Deduction Score",
          mean,
          [
            { label: "Solved (≤15 queries)", value: `${solved} / ${expectedIds.length}` },
            { label: "Avg Queries Used", value: (qSum / expectedIds.length).toFixed(2) },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `IOAI 2026 Task 3 Score = ${mean.toFixed(4)} (${solved}/${expectedIds.length} đúng).`,
          filename
        );
      }

      case "robot_delivery_sim": {
        const arr = parseJsonOrJsonl(rawContent);
        const scenarios = gt.scenarios as Record<string, any>;
        const expectedIds = Object.keys(scenarios);
        const predMap = new Map<string, number[]>();
        for (const it of arr) {
          if (it.layout_id && Array.isArray(it.actions)) {
            predMap.set(String(it.layout_id), it.actions.map(Number));
          }
        }
        if (predMap.size === 0) {
          return formatError(spec, "Cần `predictions.jsonl` (hoặc `.zip`) với `layout_id`, `episode_seed`, `actions`.", undefined, filename);
        }
        let ok = 0;
        const failedSample: string[] = [];
        for (const id of expectedIds) {
          const acts = predMap.get(id);
          if (!acts) {
            failedSample.push(`${id}: thiếu dữ liệu`);
            continue;
          }
          const sim = replayRobotDelivery(scenarios[id], acts);
          if (sim.ok) ok++;
          else if (failedSample.length < 5) failedSample.push(`${id}: ${sim.reason}`);
        }
        const sr = ok / expectedIds.length;
        return makeSuccessResult(
          spec,
          sr * 100,
          "Success Rate (SR)",
          sr,
          [
            { label: "Successful Episodes", value: `${ok} / ${expectedIds.length}` },
            { label: "Success Rate", value: `${(sr * 100).toFixed(2)}%` },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: failedSample },
          `Mô phỏng hoàn tất: ${ok}/${expectedIds.length} bản đồ giao hàng thành công (SR = ${(sr * 100).toFixed(2)}%).`,
          filename
        );
      }

      case "dqn_returns": {
        const { headers, rows } = parseCsv(rawContent);
        if (!headers.includes("episode_id") || !headers.includes("return_score")) {
          return formatError(spec, "Thiếu cột bắt buộc: `episode_id,return_score`.", undefined, filename);
        }
        const vals: number[] = [];
        for (const r of rows) {
          const v = parseFinite(r.return_score);
          if (v !== null) vals.push(v);
        }
        if (vals.length === 0) {
          return formatError(spec, "Không tìm thấy giá trị `return_score` hợp lệ.", undefined, filename);
        }
        const meanR = vals.reduce((a, b) => a + b, 0) / vals.length;
        const target = Number(gt.targetReturn ?? 200);
        const norm = clamp((meanR / target) * 100, 0, 100);
        return makeSuccessResult(
          spec,
          norm,
          "Mean Return",
          meanR,
          [
            { label: "Mean Return", value: meanR.toFixed(2) },
            { label: "Target Threshold", value: `≥ ${target}` },
            { label: "Episodes Evaluated", value: String(vals.length) },
          ],
          { rowsSubmitted: rows.length, rowsExpected: gt.episodeIds.length, missingIds: [], extraIds: [], invalidEntries: [] },
          `Điểm trung bình = ${meanR.toFixed(2)} (mục tiêu ≥ ${target}) → ${norm.toFixed(2)}/100.`,
          filename
        );
      }

      case "concept_steering": {
        const arr = parseJsonOrJsonl(rawContent);
        const prompts = gt.prompts as Record<string, string>;
        const expectedIds = Object.keys(prompts);
        const predMap = new Map<string, any>();
        for (const it of arr) {
          if (it.id) predMap.set(String(it.id), it);
        }
        if (predMap.size === 0) {
          return formatError(spec, "Thiếu trường `id` trong `predictions`.", undefined, filename);
        }
        let cowH = 0, cowTot = 0, othC = 0, othTot = 0, pres = 0;
        for (const id of expectedIds) {
          const cls = prompts[id];
          const p = predMap.get(id);
          if (cls === "cow") {
            cowTot++;
            if (p && Number(p.has_hydrant) === 1) cowH++;
          } else {
            othTot++;
            if (p && Number(p.has_hydrant) === 0) othC++;
          }
          if (p && Number(p.class_preserved) === 1) pres++;
        }
        const rCow = cowTot ? cowH / cowTot : 0;
        const rOth = othTot ? othC / othTot : 0;
        const rPres = pres / expectedIds.length;
        const score = (rCow + rOth + rPres) / 3;
        return makeSuccessResult(
          spec,
          score * 100,
          "Concept Steering Score",
          score,
          [
            { label: "Cow + Hydrant Rate", value: `${(rCow * 100).toFixed(1)}% (${cowH}/${cowTot})` },
            { label: "Non-Cow Clean Rate", value: `${(rOth * 100).toFixed(1)}% (${othC}/${othTot})` },
            { label: "Class Preserved Rate", value: `${(rPres * 100).toFixed(1)}% (${pres}/${expectedIds.length})` },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `Concept Steering Score = ${(score * 100).toFixed(2)}/100.`,
          filename
        );
      }

      case "multimedia_rubric": {
        const obj = JSON.parse(rawContent);
        const segs = Array.isArray(obj.segments) ? obj.segments : [];
        if (segs.length === 0) {
          return formatError(spec, "Cần mảng `segments` trong file JSON.", undefined, filename);
        }
        const targetClip = Number(gt.clipTarget ?? 0.35);
        let sum = 0;
        for (const s of segs) {
          const c = clamp(Number(s.clip_score ?? 0) / targetClip, 0, 1);
          const t = clamp(Number(s.temporal_consistency ?? 0), 0, 1);
          const a = clamp(Number(s.prompt_adherence ?? 0), 0, 1);
          sum += (c + t + a) / 3;
        }
        const mean = sum / segs.length;
        return makeSuccessResult(
          spec,
          mean * 100,
          "Composite Rubric",
          mean,
          [
            { label: "Segments Scored", value: `${segs.length} / ${gt.segmentIds.length}` },
            { label: "Album Prompt", value: obj.album_cover_prompt ? "Có ✓" : "Thiếu" },
          ],
          { rowsSubmitted: segs.length, rowsExpected: gt.segmentIds.length, missingIds: [], extraIds: [], invalidEntries: [] },
          `Điểm Rubric đa phương tiện = ${(mean * 100).toFixed(2)}/100.`,
          filename
        );
      }

      case "counterfactual_credit": {
        const { headers, rows } = parseCsv(rawContent);
        if (!headers.includes("id") || !headers.includes("x1") || !headers.includes("x2")) {
          return formatError(spec, "Thiếu cột bắt buộc: `id,x1,x2`.", undefined, filename);
        }
        const [w1, w2, b] = gt.weights as number[];
        const [mx, my] = gt.posCenter as number[];
        const originals = gt.originals as Record<string, number[]>;
        const expectedIds = Object.keys(originals);
        const predMap = new Map<string, number[]>();
        for (const r of rows) {
          const x1 = parseFinite(r.x1);
          const x2 = parseFinite(r.x2);
          if (r.id && x1 !== null && x2 !== null) predMap.set(r.id, [x1, x2]);
        }
        if (predMap.size === 0) {
          return formatError(spec, "Không có điểm counterfactual hợp lệ nào.", undefined, filename);
        }
        let valid = 0, plaus = 0, prox = 0;
        for (const id of expectedIds) {
          const p = predMap.get(id);
          if (!p) continue;
          const [ox, oy] = originals[id];
          const [px, py] = p;
          if (w1 * px + w2 * py + b > 0) valid++;
          const dm = Math.hypot(px - mx, py - my);
          plaus += Math.exp(-0.35 * dm * dm);
          const dist = Math.hypot(px - ox, py - oy);
          prox += Math.exp(-0.5 * dist);
        }
        const rv = valid / expectedIds.length;
        const rpl = plaus / expectedIds.length;
        const rpr = prox / expectedIds.length;
        const score = (rv + rpl + rpr) / 3;
        return makeSuccessResult(
          spec,
          score * 100,
          "Counterfactual Score",
          score,
          [
            { label: "Validity (đổi sang Duyệt)", value: `${(rv * 100).toFixed(1)}% (${valid}/${expectedIds.length})` },
            { label: "Plausibility (mật độ)", value: rpl.toFixed(4) },
            { label: "L2 Proximity", value: rpr.toFixed(4) },
          ],
          { rowsSubmitted: rows.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `Counterfactual Score = ${(score * 100).toFixed(2)}/100.`,
          filename
        );
      }

      case "denoise_multitask": {
        const arr = parseJsonOrJsonl(rawContent);
        const items = gt.items as Record<string, { noise_type: string; param: number; clean: number[] }>;
        const expectedIds = Object.keys(items);
        const predMap = new Map<string, any>();
        for (const it of arr) {
          if (it.id) predMap.set(String(it.id), it);
        }
        if (predMap.size === 0) {
          return formatError(spec, "Cần JSON `{predictions: [{id, noise_type, param, denoised}]}`.", undefined, filename);
        }
        let accOk = 0, mseSum = 0, pmaeSum = 0;
        for (const id of expectedIds) {
          const g = items[id];
          const p = predMap.get(id);
          if (!p) {
            mseSum += 0.1;
            pmaeSum += 0.3;
            continue;
          }
          if (String(p.noise_type).toLowerCase() === g.noise_type) accOk++;
          const pp = parseFinite(p.param);
          pmaeSum += pp === null ? 0.3 : Math.abs(pp - g.param);
          if (Array.isArray(p.denoised) && p.denoised.length === g.clean.length) {
            let sq = 0;
            for (let j = 0; j < g.clean.length; j++) {
              sq += (Number(p.denoised[j]) - g.clean[j]) ** 2;
            }
            mseSum += sq / g.clean.length;
          } else {
            mseSum += 0.1;
          }
        }
        const acc = accOk / expectedIds.length;
        const accSc = clamp((acc - 0.5) / 0.45, 0, 1);
        const denSc = clamp(1 - mseSum / expectedIds.length / 0.05, 0, 1);
        const parSc = clamp(1 - pmaeSum / expectedIds.length / 0.2, 0, 1);
        const tot = (accSc + denSc + parSc) / 3;
        return makeSuccessResult(
          spec,
          tot * 100,
          "Multi-task Score",
          tot,
          [
            { label: "Noise Acc (scaled)", value: `${(acc * 100).toFixed(1)}% → ${(accSc * 100).toFixed(1)}` },
            { label: "Denoise MSE Score", value: `${(mseSum / expectedIds.length).toFixed(5)} → ${(denSc * 100).toFixed(1)}` },
            { label: "Param MAE Score", value: `${(pmaeSum / expectedIds.length).toFixed(4)} → ${(parSc * 100).toFixed(1)}` },
          ],
          { rowsSubmitted: arr.length, rowsExpected: expectedIds.length, missingIds: expectedIds.filter((i) => !predMap.has(i)), extraIds: [], invalidEntries: [] },
          `Multi-task Score = ${(tot * 100).toFixed(2)}/100.`,
          filename
        );
      }

      case "mla_verification": {
        const obj = JSON.parse(rawContent);
        const W_DKV: number[][] = obj.W_DKV_MLA;
        const W_UM: number[][] = obj.W_UM_MLA;
        const kvDim = Number(obj.mla_kv_cache_dim);
        const r = Number(gt.r);
        const D = Number(gt.D);
        const W_tilde: number[][] = gt.W_tilde;
        if (
          !Array.isArray(W_DKV) || W_DKV.length !== r ||
          !Array.isArray(W_UM) || W_UM.length !== D
        ) {
          return formatError(spec, `Sai kích thước ma trận. Cần W_DKV_MLA (${r}×${D}) và W_UM_MLA (${D}×${r}).`, undefined, filename);
        }
        let sq = 0;
        for (let i = 0; i < D; i++) {
          for (let j = 0; j < D; j++) {
            let prod = 0;
            for (let k = 0; k < r; k++) prod += Number(W_UM[i][k]) * Number(W_DKV[k][j]);
            sq += (prod - W_tilde[i][j]) ** 2;
          }
        }
        const mse = sq / (D * D);
        const kvOk = kvDim === Number(gt.expectedKvDim);
        const score = 0.8 * clamp(100 * (1 - mse / 0.05), 0, 100) + (kvOk ? 20 : 0);
        return makeSuccessResult(
          spec,
          score,
          "Factorization MSE",
          mse,
          [
            { label: "Factorization MSE", value: mse < 1e-4 ? mse.toExponential(3) : mse.toFixed(6) },
            { label: "KV-Cache Dim Check", value: kvOk ? `PASS (${kvDim} = r)` : `FAIL (${kvDim} ≠ ${r})` },
          ],
          { rowsSubmitted: 1, rowsExpected: 1, missingIds: [], extraIds: [], invalidEntries: [] },
          `MSE = ${mse < 1e-4 ? mse.toExponential(3) : mse.toFixed(6)}, KV-cache check: ${kvOk ? "PASS" : "FAIL"}.`,
          filename
        );
      }

      case "clip_retrieval": {
        const obj = JSON.parse(rawContent);
        const I: number[][] = obj.image_embeddings;
        const T: number[][] = obj.text_embeddings;
        const N = Number(gt.numSamples);
        const D = Number(gt.dim);
        if (!Array.isArray(I) || !Array.isArray(T) || I.length !== N || T.length !== N) {
          return formatError(spec, `Cần image_embeddings và text_embeddings kích thước ${N}×${D}.`, undefined, filename);
        }
        const norm = (v: number[]) => Math.sqrt(v.reduce((a, b) => a + b * b, 0)) || 1e-12;
        let top1 = 0, diagSimSum = 0;
        for (let i = 0; i < N; i++) {
          let bestJ = 0, bestS = -Infinity;
          const ni = norm(I[i]);
          for (let j = 0; j < N; j++) {
            const nj = norm(T[j]);
            let dot = 0;
            for (let m = 0; m < D; m++) dot += Number(I[i][m]) * Number(T[j][m]);
            const sim = dot / (ni * nj);
            if (j === i) diagSimSum += sim;
            if (sim > bestS) {
              bestS = sim;
              bestJ = j;
            }
          }
          if (bestJ === i) top1++;
        }
        const acc = top1 / N;
        return makeSuccessResult(
          spec,
          acc * 100,
          "Top-1 Retrieval Acc",
          acc,
          [
            { label: "Top-1 Image→Text", value: `${top1} / ${N} (${(acc * 100).toFixed(2)}%)` },
            { label: "Mean Matched Cosine", value: (diagSimSum / N).toFixed(4) },
          ],
          { rowsSubmitted: N, rowsExpected: N, missingIds: [], extraIds: [], invalidEntries: [] },
          `CLIP Top-1 Retrieval = ${top1}/${N} (${(acc * 100).toFixed(2)}%).`,
          filename
        );
      }

      default:
        return formatError(spec, `Loại metric "${gt.family}" chưa được hỗ trợ.`, undefined, filename);
    }
  } catch (err: any) {
    return formatError(
      spec,
      `Lỗi phân tích định dạng file: ${err?.message || String(err)}`,
      undefined,
      filename
    );
  }
}
