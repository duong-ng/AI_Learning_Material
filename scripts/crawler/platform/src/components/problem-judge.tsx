"use client";

import React, { useState, useEffect, useRef } from "react";
import {
  FlaskConical,
  Download,
  Upload,
  Play,
  CheckCircle2,
  AlertTriangle,
  XCircle,
  Loader2,
  History,
  FileCode2,
  ChevronDown,
  ChevronUp,
  Trash2,
} from "lucide-react";
import { MarkdownMath } from "./markdown-math";
import { Button } from "./ui/button";
import type { JudgeResult, JudgeSpec, JudgeVerdict } from "@/lib/judge-types";

interface ProblemJudgeProps {
  slug: string;
  spec: JudgeSpec | null;
}

interface HistoryEntry {
  id: string;
  timestamp: string;
  filename: string;
  verdict: JudgeVerdict;
  score: number;
  rawMetricName: string;
  rawMetricValue: number;
}

const VERDICT_META: Record<
  JudgeVerdict,
  { label: string; badgeClass: string; icon: React.ComponentType<{ className?: string }> }
> = {
  ACCEPTED: {
    label: "ACCEPTED · Xuất sắc",
    badgeClass: "bg-emerald-500/20 text-emerald-300 border-emerald-500/40",
    icon: CheckCircle2,
  },
  BASELINE: {
    label: "BASELINE · Đạt chuẩn mẫu",
    badgeClass: "bg-blue-500/20 text-blue-300 border-blue-500/40",
    icon: CheckCircle2,
  },
  PARTIAL: {
    label: "PARTIAL · Dưới chuẩn mẫu",
    badgeClass: "bg-amber-500/20 text-amber-300 border-amber-500/40",
    icon: AlertTriangle,
  },
  FORMAT_ERROR: {
    label: "FORMAT ERROR · Lỗi định dạng",
    badgeClass: "bg-rose-500/20 text-rose-300 border-rose-500/40",
    icon: XCircle,
  },
};

export function ProblemJudge({ slug, spec }: ProblemJudgeProps) {
  const [inputMode, setInputMode] = useState<"file" | "paste">("file");
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [pastedContent, setPastedContent] = useState<string>("");
  const [showSamplePreview, setShowSamplePreview] = useState<boolean>(false);
  const [isJudging, setIsJudging] = useState<boolean>(false);
  const [result, setResult] = useState<JudgeResult | null>(null);
  const [apiError, setApiError] = useState<string | null>(null);
  const [history, setHistory] = useState<HistoryEntry[]>([]);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const historyKey = `judge_history_${slug}`;

  useEffect(() => {
    try {
      const saved = localStorage.getItem(historyKey);
      if (saved) setHistory(JSON.parse(saved));
    } catch {
      // ignore storage errors
    }
  }, [historyKey]);

  const recordHistory = (res: JudgeResult) => {
    const entry: HistoryEntry = {
      id: `${Date.now()}`,
      timestamp: new Date().toLocaleString("vi-VN"),
      filename: res.filename || "submission",
      verdict: res.verdict,
      score: res.score,
      rawMetricName: res.rawMetricName,
      rawMetricValue: res.rawMetricValue,
    };
    setHistory((prev) => {
      const next = [entry, ...prev].slice(0, 10);
      try {
        localStorage.setItem(historyKey, JSON.stringify(next));
      } catch {
        // ignore
      }
      return next;
    });
  };

  const clearHistory = () => {
    setHistory([]);
    try {
      localStorage.removeItem(historyKey);
    } catch {
      // ignore
    }
  };

  const submitForJudging = async (opts: { useSample?: boolean }) => {
    if (!spec) return;
    setIsJudging(true);
    setApiError(null);

    try {
      let res: Response;
      if (opts.useSample) {
        // Fetch sample from public CDN and send content directly (100% Vercel-safe)
        const sRes = await fetch(spec.sampleSubmissionPath);
        if (!sRes.ok) {
          throw new Error(`Không tải được file mẫu (${spec.sampleSubmissionPath}).`);
        }
        const sampleText = await sRes.text();
        res = await fetch("/api/judge", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            slug,
            filename: spec.sampleFilename,
            content: sampleText,
          }),
        });
      } else if (inputMode === "file") {
        if (!selectedFile) {
          throw new Error("Vui lòng chọn file bài nộp (.csv, .json, .jsonl, hoặc .zip).");
        }
        const fd = new FormData();
        fd.append("slug", slug);
        fd.append("file", selectedFile);
        res = await fetch("/api/judge", { method: "POST", body: fd });
      } else {
        if (!pastedContent.trim()) {
          throw new Error("Vui lòng dán nội dung bài nộp trước khi chấm.");
        }
        res = await fetch("/api/judge", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            slug,
            filename: `pasted.${spec.submissionFormat}`,
            content: pastedContent,
          }),
        });
      }

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data?.error || `Lỗi máy chủ (HTTP ${res.status}).`);
      }

      setResult(data as JudgeResult);
      recordHistory(data as JudgeResult);
    } catch (err: any) {
      setApiError(err?.message || "Đã xảy ra lỗi khi gửi bài chấm.");
    } finally {
      setIsJudging(false);
    }
  };

  if (!spec) {
    return (
      <div className="rounded-2xl border border-border/80 bg-card/60 backdrop-blur-md p-10 text-center space-y-3">
        <FlaskConical className="w-10 h-10 text-muted-foreground mx-auto opacity-50" />
        <h3 className="text-lg font-bold text-foreground">
          Bài toán lý thuyết / chứng minh tự luận
        </h3>
        <p className="text-xs text-slate-300 max-w-lg mx-auto leading-relaxed">
          Bài toán này thuộc dạng chứng minh toán học lý thuyết (không yêu cầu xuất file dự đoán thực hành). Vui lòng tham khảo lời giải chứng minh chi tiết ở tab{" "}
          <strong>2. Lời Giải &amp; Editorial PyTorch</strong>.
        </p>
      </div>
    );
  }

  const verdictInfo = result ? VERDICT_META[result.verdict] : null;
  const VerdictIcon = verdictInfo?.icon;

  return (
    <div className="space-y-6">
      {/* Specification & Downloads Card */}
      <div className="rounded-2xl border border-emerald-500/30 bg-card/70 backdrop-blur-md p-6 sm:p-8 shadow-xl space-y-5">
        <div className="flex flex-col sm:flex-row sm:items-start justify-between gap-4 border-b border-border/60 pb-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2 text-emerald-400 font-bold text-sm">
              <FlaskConical className="w-4 h-4" />
              <span>Hệ Thống Test &amp; Chấm Điểm Tự Động (Online Judge)</span>
            </div>
            <h3 className="text-lg font-black text-foreground">
              Tiêu chí chấm: <span className="text-emerald-300">{spec.metricName}</span>
            </h3>
            <p className="text-xs text-slate-400 leading-relaxed">{spec.sourceNote}</p>
          </div>
          <div className="flex flex-wrap gap-2 shrink-0">
            <span className="rounded-lg border border-border bg-background/80 px-3 py-1.5 text-[11px] font-mono text-slate-200">
              {spec.testCount} mẫu test
            </span>
            <span className="rounded-lg border border-blue-500/30 bg-blue-500/10 px-3 py-1.5 text-[11px] font-mono text-blue-300">
              Baseline: {spec.baselineScore.toFixed(1)}/100
            </span>
          </div>
        </div>

        {/* Formula */}
        <div className="rounded-xl border border-border/60 bg-background/60 px-4 py-3 overflow-x-auto">
          <MarkdownMath content={spec.formulaLatex} className="text-sm" />
        </div>

        {/* Format Schema */}
        <div className="space-y-2">
          <div className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Định dạng file nộp bài ({spec.submissionFormat.toUpperCase()} · chấp nhận{" "}
            {spec.acceptedExtensions.join(", ")})
          </div>
          <div className="text-xs text-slate-300 leading-relaxed">
            <MarkdownMath content={spec.schemaDescription} />
          </div>
          <div className="flex flex-wrap gap-1.5 pt-1">
            {spec.requiredColumns.map((col) => (
              <span
                key={col}
                className="rounded bg-indigo-500/15 border border-indigo-500/30 px-2 py-0.5 font-mono text-[11px] text-indigo-300"
              >
                {col}
              </span>
            ))}
          </div>
        </div>

        {/* Download Buttons */}
        <div className="flex flex-wrap items-center gap-3 pt-2">
          <a
            href={spec.testInputPath}
            download={spec.testFilename}
            className="inline-flex items-center gap-2 rounded-lg bg-blue-600/20 hover:bg-blue-600/30 border border-blue-500/40 px-4 py-2 text-xs font-bold text-blue-300 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Tải Test Input ({spec.testFilename})</span>
          </a>

          <a
            href={spec.sampleSubmissionPath}
            download={spec.sampleFilename}
            className="inline-flex items-center gap-2 rounded-lg bg-purple-600/20 hover:bg-purple-600/30 border border-purple-500/40 px-4 py-2 text-xs font-bold text-purple-300 transition-colors"
          >
            <FileCode2 className="w-3.5 h-3.5" />
            <span>Tải Sample Submission ({spec.sampleFilename})</span>
          </a>

          <button
            type="button"
            onClick={() => setShowSamplePreview((v) => !v)}
            className="inline-flex items-center gap-1 rounded-lg border border-border px-3 py-2 text-xs font-semibold text-slate-300 hover:text-white hover:bg-muted/50 transition-colors"
          >
            {showSamplePreview ? (
              <ChevronUp className="w-3.5 h-3.5" />
            ) : (
              <ChevronDown className="w-3.5 h-3.5" />
            )}
            <span>Xem trước mẫu</span>
          </button>
        </div>

        {showSamplePreview && (
          <pre className="rounded-xl border border-border bg-black/50 p-4 font-mono text-[11px] text-emerald-200 overflow-x-auto leading-relaxed">
            {spec.samplePreview}
          </pre>
        )}
      </div>

      {/* Submission Card */}
      <div className="rounded-2xl border border-border/80 bg-card/60 backdrop-blur-md p-6 sm:p-8 shadow-xl space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="text-base font-bold text-foreground flex items-center gap-2">
            <Upload className="w-4 h-4 text-indigo-400" />
            <span>Nộp Bài &amp; Chấm Tự Động</span>
          </h3>
          <div className="flex rounded-lg border border-border bg-background/60 p-0.5 text-xs">
            <button
              type="button"
              onClick={() => setInputMode("file")}
              className={`px-3 py-1 rounded-md font-semibold transition-colors ${
                inputMode === "file"
                  ? "bg-indigo-600 text-white"
                  : "text-slate-400 hover:text-white"
              }`}
            >
              Upload File
            </button>
            <button
              type="button"
              onClick={() => setInputMode("paste")}
              className={`px-3 py-1 rounded-md font-semibold transition-colors ${
                inputMode === "paste"
                  ? "bg-indigo-600 text-white"
                  : "text-slate-400 hover:text-white"
              }`}
            >
              Dán Trực Tiếp
            </button>
          </div>
        </div>

        {inputMode === "file" ? (
          <div
            onClick={() => fileInputRef.current?.click()}
            className="cursor-pointer rounded-xl border-2 border-dashed border-border/80 hover:border-indigo-500/60 bg-background/50 p-8 text-center transition-colors"
          >
            <input
              ref={fileInputRef}
              type="file"
              accept={spec.acceptedExtensions.join(",")}
              className="hidden"
              onChange={(e) => setSelectedFile(e.target.files?.[0] || null)}
            />
            <Upload className="w-8 h-8 text-indigo-400 mx-auto mb-2" />
            {selectedFile ? (
              <div className="text-sm font-semibold text-emerald-300">
                Đã chọn: {selectedFile.name}{" "}
                <span className="text-xs font-normal text-slate-400">
                  ({(selectedFile.size / 1024).toFixed(1)} KB)
                </span>
              </div>
            ) : (
              <>
                <div className="text-sm font-semibold text-foreground">
                  Nhấn để chọn file bài nộp ({spec.acceptedExtensions.join(", ")})
                </div>
                <div className="text-xs text-muted-foreground mt-1">
                  Hỗ trợ tối đa 4 MB · Tự động giải nén file <code>.zip</code>
                </div>
              </>
            )}
          </div>
        ) : (
          <textarea
            value={pastedContent}
            onChange={(e) => setPastedContent(e.target.value)}
            rows={8}
            placeholder={spec.samplePreview}
            className="w-full rounded-xl border border-border bg-background/80 p-4 font-mono text-xs text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 resize-y"
          />
        )}

        {apiError && (
          <div className="rounded-xl border border-rose-500/40 bg-rose-950/30 px-4 py-3 text-xs text-rose-300 flex items-center gap-2">
            <XCircle className="w-4 h-4 shrink-0" />
            <span>{apiError}</span>
          </div>
        )}

        <div className="flex flex-wrap items-center gap-3">
          <Button
            type="button"
            variant="gradient"
            size="lg"
            disabled={isJudging}
            onClick={() => submitForJudging({ useSample: false })}
            className="font-bold px-6"
          >
            {isJudging ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                <span>Đang chấm bài...</span>
              </>
            ) : (
              <>
                <Play className="w-4 h-4" />
                <span>Chấm Bài Ngay (Run Judge)</span>
              </>
            )}
          </Button>

          <Button
            type="button"
            variant="outline"
            size="lg"
            disabled={isJudging}
            onClick={() => submitForJudging({ useSample: true })}
            className="font-semibold"
          >
            <FlaskConical className="w-4 h-4 text-emerald-400" />
            <span>Chấm Thử Baseline Mẫu</span>
          </Button>
        </div>

        {/* Result Panel */}
        {result && verdictInfo && VerdictIcon && (
          <div className="mt-4 rounded-2xl border border-border bg-background/80 p-5 sm:p-6 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-2.5">
                <span
                  className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-bold ${verdictInfo.badgeClass}`}
                >
                  <VerdictIcon className="w-3.5 h-3.5" />
                  <span>{verdictInfo.label}</span>
                </span>
                {result.filename && (
                  <span className="text-xs font-mono text-slate-400">
                    {result.filename}
                  </span>
                )}
              </div>

              <div className="text-right">
                <div className="text-2xl font-black font-mono text-foreground">
                  {result.score.toFixed(2)}
                  <span className="text-sm font-semibold text-muted-foreground"> / 100</span>
                </div>
                <div className="text-[11px] font-mono text-slate-400">
                  vs Baseline:{" "}
                  <span
                    className={
                      result.deltaVsBaseline >= 0 ? "text-emerald-400" : "text-amber-400"
                    }
                  >
                    {result.deltaVsBaseline >= 0 ? "+" : ""}
                    {result.deltaVsBaseline.toFixed(2)}
                  </span>
                </div>
              </div>
            </div>

            {/* Score progress bar */}
            <div className="w-full h-2.5 rounded-full bg-muted overflow-hidden">
              <div
                className={`h-full rounded-full transition-all duration-500 ${
                  result.verdict === "ACCEPTED"
                    ? "bg-emerald-500"
                    : result.verdict === "BASELINE"
                    ? "bg-blue-500"
                    : result.verdict === "PARTIAL"
                    ? "bg-amber-500"
                    : "bg-rose-500"
                }`}
                style={{ width: `${Math.max(0, Math.min(100, result.score))}%` }}
              />
            </div>

            <p className="text-xs text-slate-200 leading-relaxed">{result.message}</p>

            {result.subMetrics.length > 0 && (
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
                {result.subMetrics.map((m, idx) => (
                  <div
                    key={idx}
                    className="rounded-xl border border-border/60 bg-card/60 px-3 py-2.5"
                  >
                    <div className="text-[10px] uppercase tracking-wider text-muted-foreground">
                      {m.label}
                    </div>
                    <div className="text-sm font-bold font-mono text-foreground mt-0.5">
                      {m.value}
                    </div>
                  </div>
                ))}
              </div>
            )}

            <div className="text-[11px] text-slate-400 border-t border-border/50 pt-3 flex flex-wrap gap-4">
              <span>
                Số dòng: <strong className="text-slate-200">{result.validation.rowsSubmitted}</strong> /{" "}
                {result.validation.rowsExpected}
              </span>
              {result.validation.missingIds.length > 0 && (
                <span className="text-amber-300">
                  Thiếu ID: {result.validation.missingIds.slice(0, 5).join(", ")}
                </span>
              )}
              {result.validation.invalidEntries.length > 0 && (
                <span className="text-rose-300">
                  Lưu ý: {result.validation.invalidEntries.slice(0, 3).join(" · ")}
                </span>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Submission History */}
      {history.length > 0 && (
        <div className="rounded-2xl border border-border/80 bg-card/50 p-5 space-y-3">
          <div className="flex items-center justify-between">
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-300 flex items-center gap-1.5">
              <History className="w-3.5 h-3.5 text-indigo-400" />
              <span>Lịch Sử Chấm Gần Đây (Lưu trên trình duyệt)</span>
            </h4>
            <button
              type="button"
              onClick={clearHistory}
              className="text-[11px] text-slate-400 hover:text-rose-300 inline-flex items-center gap-1"
            >
              <Trash2 className="w-3 h-3" />
              <span>Xóa</span>
            </button>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead>
                <tr className="text-left text-muted-foreground border-b border-border/50">
                  <th className="py-1.5 pr-3">Thời gian</th>
                  <th className="py-1.5 pr-3">File</th>
                  <th className="py-1.5 pr-3">Trạng thái</th>
                  <th className="py-1.5 pr-3 text-right">Điểm</th>
                </tr>
              </thead>
              <tbody>
                {history.map((h) => (
                  <tr key={h.id} className="border-b border-border/30 last:border-0">
                    <td className="py-1.5 pr-3 text-slate-400">{h.timestamp}</td>
                    <td className="py-1.5 pr-3 font-mono text-slate-200">{h.filename}</td>
                    <td className="py-1.5 pr-3 font-semibold text-slate-300">{h.verdict}</td>
                    <td className="py-1.5 text-right font-mono font-bold text-emerald-300">
                      {h.score.toFixed(2)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
