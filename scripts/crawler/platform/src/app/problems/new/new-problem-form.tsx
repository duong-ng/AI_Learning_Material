"use client";

import React, { useState } from "react";
import { MarkdownMath } from "@/components/markdown-math";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Eye,
  Edit3,
  Send,
  CheckCircle2,
  Copy,
  Check,
  Download,
  ExternalLink,
  RotateCcw,
} from "lucide-react";

const GITHUB_ISSUES_NEW_URL =
  "https://github.com/duong-ng/AI_Learning_Material/issues/new";

interface GeneratedSubmission {
  slug: string;
  title: string;
  json: string;
  issueUrl: string;
}

function buildSlug(competition: string, year: number, title: string): string {
  const baseSlug = title
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
  return `${competition.toLowerCase()}-${year}-${baseSlug}`;
}

export function NewProblemForm() {
  const [descPreview, setDescPreview] = useState(false);
  const [editorialPreview, setEditorialPreview] = useState(false);
  const [descContent, setDescContent] = useState(
    `### 1. Mô tả Bài toán
Cho tập dữ liệu ảnh viễn thám độ phân giải cao gồm $N$ mẫu. Thí sinh cần xây dựng mô hình phân đoạn ngữ nghĩa để phát hiện các vùng lũ lụt.

### 2. Định dạng Đầu vào & Đầu ra
- Đầu vào: Ảnh RGB kích thước $512 \\times 512$.
- Đầu ra: Mặt nạ nhị phân (Binary Mask) với pixel $1$ là vùng ngập lụt, $0$ là vùng cạn.

### 3. Tiêu chí Đánh giá
Điểm số được tính theo chỉ số **Dice Coefficient**:
$$\\text{Dice}(A, B) = \\frac{2 |A \\cap B|}{|A| + |B|}$$`
  );

  const [editorialContent, setEditorialContent] = useState(
    `### 1. Phân tích Thuật toán
Sử dụng kiến trúc U-Net kết hợp backbone ResNet-34 tiền huấn luyện trên ImageNet.

### 2. Hàm Mất Mát Tối Ưu
Do diện tích ngập lụt chiếm tỷ lệ nhỏ (< 5% tổng số pixel), ta áp dụng kết hợp **BCE Loss + Dice Loss**:
$$\\mathcal{L} = \\mathcal{L}_{\\text{BCE}} + (1 - \\text{Dice})$$

\`\`\`python
import torch
import torch.nn as nn

class DiceLoss(nn.Module):
    def __init__(self, smooth=1.0):
        super().__init__()
        self.smooth = smooth

    def forward(self, pred, target):
        pred = torch.sigmoid(pred)
        intersection = (pred * target).sum(dim=(2, 3))
        union = pred.sum(dim=(2, 3)) + target.sum(dim=(2, 3))
        dice = (2.0 * intersection + self.smooth) / (union + self.smooth)
        return 1.0 - dice.mean()
\`\`\``
  );

  const [submission, setSubmission] = useState<GeneratedSubmission | null>(null);
  const [copied, setCopied] = useState(false);

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const formData = new FormData(e.currentTarget);

    const title = ((formData.get("title") as string) || "").trim();
    const competition = ((formData.get("competition") as string) || "IOAI").trim();
    const year = parseInt(((formData.get("year") as string) || "2026").trim(), 10) || 2026;
    const stage = ((formData.get("stage") as string) || "Vòng Chung Kết").trim();
    const domain = ((formData.get("domain") as string) || "Thị giác máy tính (CV)").trim();
    const difficulty = ((formData.get("difficulty") as string) || "Nâng cao").trim();
    const evaluationMetric =
      ((formData.get("evaluationMetric") as string) || "Macro F1").trim();
    const tagsRaw = ((formData.get("tags") as string) || "").trim();
    const tags = tagsRaw
      ? tagsRaw
          .split(",")
          .map((t) => t.trim())
          .filter(Boolean)
      : [];
    const description = descContent.trim();
    const editorial = editorialContent.trim();
    const datasetUrl = ((formData.get("datasetUrl") as string) || "").trim();
    const starterCode = ((formData.get("starterCode") as string) || "").trim();
    const officialPdfUrl = ((formData.get("officialPdfUrl") as string) || "").trim();

    if (!title || !description) {
      alert("Tiêu đề và nội dung đề bài không được để trống!");
      return;
    }

    const slug = buildSlug(competition, year, title);

    const payload = {
      id: slug,
      competition,
      year,
      stage,
      title,
      domain,
      difficulty,
      evaluation_metric: evaluationMetric,
      tags,
      description_md: description,
      editorial_md: editorial || null,
      starter_code_url: starterCode || null,
      dataset_links: datasetUrl ? [datasetUrl] : [],
      source_url: officialPdfUrl || null,
    };

    const json = JSON.stringify(payload, null, 2);

    const issueTitle = `[Đề thi đóng góp] ${competition} ${year} - ${title}`;
    const maxBodyJsonLen = 4500;
    const truncated = json.length > maxBodyJsonLen;
    const jsonForIssue = truncated
      ? json.slice(0, maxBodyJsonLen) +
        "\n... (đã rút gọn do giới hạn URL — vui lòng dán toàn bộ file JSON đã sao chép/tải về)"
      : json;

    const issueBody = [
      `## Đóng góp đề thi mới: ${title}`,
      `- **Slug:** \`${slug}\``,
      `- **Kỳ thi:** ${competition} ${year} (${stage})`,
      `- **Lĩnh vực:** ${domain}`,
      `- **Độ khó:** ${difficulty}`,
      "",
      "### Dữ liệu JSON chuẩn",
      "```json",
      jsonForIssue,
      "```",
    ].join("\n");

    const params = new URLSearchParams({
      title: issueTitle,
      body: issueBody,
    });

    setCopied(false);
    setSubmission({
      slug,
      title,
      json,
      issueUrl: `${GITHUB_ISSUES_NEW_URL}?${params.toString()}`,
    });
  };

  const handleCopyJson = async () => {
    if (!submission) return;
    try {
      await navigator.clipboard.writeText(submission.json);
      setCopied(true);
      setTimeout(() => setCopied(false), 2500);
    } catch {
      alert("Không thể tự động sao chép. Vui lòng chọn và sao chép thủ công khung JSON bên dưới.");
    }
  };

  const handleDownloadJson = () => {
    if (!submission) return;
    const blob = new Blob([submission.json], { type: "application/json;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `${submission.slug}.json`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
  };

  if (submission) {
    return (
      <div className="space-y-6 rounded-2xl border border-emerald-500/40 bg-card/80 backdrop-blur-md p-6 sm:p-10 shadow-2xl">
        <div className="flex items-start gap-3">
          <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-emerald-500/15 border border-emerald-500/30 text-emerald-400">
            <CheckCircle2 className="h-5 w-5" />
          </div>
          <div>
            <h2 className="text-xl font-black text-foreground">
              Gói đề thi đã sẵn sàng để đóng góp!
            </h2>
            <p className="text-xs sm:text-sm text-slate-300 mt-1 leading-relaxed">
              Do website được lưu trữ tĩnh miễn phí trên Vercel (không dùng database ghi trực tiếp), đề thi{" "}
              <strong className="text-white">{submission.title}</strong> đã được đóng gói thành JSON chuẩn{" "}
              <code className="rounded bg-muted px-1.5 py-0.5 text-emerald-300 font-mono text-xs">
                {submission.slug}.json
              </code>
              . Bạn có thể gửi trực tiếp qua GitHub Issue để quản trị viên duyệt và đồng bộ lên trang web.
            </p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <a
            href={submission.issueUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-600 px-5 py-3 text-sm font-bold text-white shadow-lg shadow-indigo-500/20 hover:opacity-95 transition-all"
          >
            <ExternalLink className="w-4 h-4" />
            <span>Mở GitHub Issue gửi đề (Miễn phí)</span>
          </a>

          <Button
            type="button"
            variant="outline"
            size="lg"
            onClick={handleDownloadJson}
            className="font-semibold"
          >
            <Download className="w-4 h-4" />
            <span>Tải file {submission.slug}.json</span>
          </Button>

          <Button
            type="button"
            variant="outline"
            size="lg"
            onClick={handleCopyJson}
            className="font-semibold"
          >
            {copied ? (
              <>
                <Check className="w-4 h-4 text-emerald-400" />
                <span className="text-emerald-400">Đã sao chép JSON</span>
              </>
            ) : (
              <>
                <Copy className="w-4 h-4" />
                <span>Sao chép JSON</span>
              </>
            )}
          </Button>

          <Button
            type="button"
            variant="ghost"
            size="lg"
            onClick={() => setSubmission(null)}
            className="text-slate-300"
          >
            <RotateCcw className="w-4 h-4" />
            <span>Chỉnh sửa lại</span>
          </Button>
        </div>

        <div className="space-y-2">
          <div className="text-xs font-bold uppercase tracking-wider text-slate-400">
            Xem trước JSON xuất bản ({submission.slug}.json)
          </div>
          <pre className="max-h-96 overflow-auto rounded-xl border border-border bg-background/90 p-4 font-mono text-xs text-emerald-200 leading-relaxed">
            {submission.json}
          </pre>
        </div>
      </div>
    );
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="space-y-8 rounded-2xl border border-border/80 bg-card/70 backdrop-blur-md p-6 sm:p-10 shadow-2xl"
    >
      {/* Basic Metadata */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="md:col-span-2">
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Tiêu Đề Bài Toán *
          </label>
          <Input
            name="title"
            required
            placeholder="Ví dụ: Phân Đoạn Ảnh Viễn Thám Vùng Ngập Lũ (Radar Flood Segmentation)"
            className="text-sm"
          />
        </div>

        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Kỳ Thi Olympic *
          </label>
          <select
            name="competition"
            className="w-full h-10 rounded-lg border border-input bg-background px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value="IOAI">IOAI (Olympic AI Quốc Tế)</option>
            <option value="IAIO">IAIO (Olympic AI Ứng Dụng & Lý Thuyết)</option>
            <option value="US-NAAO">USA NAAO (Bắc Mỹ)</option>
            <option value="CHINA_NOAI">China NOAI (Trung Quốc)</option>
            <option value="POLISH_OAI">Polish OAI (Ba Lan)</option>
            <option value="ROMANIAN_ROAI">Romania ROAI (Romania)</option>
            <option value="AICC">AICC (AI Community Contest)</option>
            <option value="VIETNAM_AI">Vietnam AI Contest (Trong nước)</option>
          </select>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
              Năm Tổ Chức *
            </label>
            <Input
              name="year"
              type="number"
              defaultValue={2026}
              required
              className="text-sm"
            />
          </div>

          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
              Vòng Thi *
            </label>
            <Input
              name="stage"
              defaultValue="Vòng Chung Kết Quốc Tế"
              required
              className="text-sm"
            />
          </div>
        </div>

        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Lĩnh Vực Chuyên Môn *
          </label>
          <select
            name="domain"
            className="w-full h-10 rounded-lg border border-input bg-background px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value="Thị giác máy tính (CV)">Thị giác máy tính (CV)</option>
            <option value="Xử lý ngôn ngữ tự nhiên (NLP)">Xử lý ngôn ngữ tự nhiên (NLP)</option>
            <option value="Học tăng cường (RL)">Học tăng cường (RL)</option>
            <option value="Đa phương thức (Multimodal)">Đa phương thức (Multimodal)</option>
            <option value="Lý thuyết & Toán học AI">Lý thuyết & Toán học AI</option>
            <option value="Âm thanh & Tiếng nói">Âm thanh & Tiếng nói</option>
          </select>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
              Độ Khó *
            </label>
            <select
              name="difficulty"
              defaultValue="Nâng cao"
              className="w-full h-10 rounded-lg border border-input bg-background px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value="Cơ bản">Cơ bản</option>
              <option value="Trung bình">Trung bình</option>
              <option value="Nâng cao">Nâng cao (Olympic)</option>
              <option value="Cực khó">Cực khó (Chung kết)</option>
            </select>
          </div>

          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
              Chỉ Số Đánh Giá (Metric)
            </label>
            <Input
              name="evaluationMetric"
              defaultValue="Macro F1"
              placeholder="VD: Dice Score, ROC-AUC..."
              className="text-sm"
            />
          </div>
        </div>

        <div className="md:col-span-2">
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Tags (Phân cách bằng dấu phẩy)
          </label>
          <Input
            name="tags"
            defaultValue="computer-vision,segmentation,dice-loss,u-net"
            placeholder="pytorch,cnn,transformer,pac..."
            className="text-sm font-mono"
          />
        </div>
      </div>

      {/* Description with KaTeX Preview */}
      <div className="space-y-3 pt-4 border-t border-border/60">
        <div className="flex items-center justify-between">
          <label className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Nội Dung Đề Bài (Hỗ trợ Markdown & KaTeX: $inline$, $$block$$) *
          </label>
          <button
            type="button"
            onClick={() => setDescPreview(!descPreview)}
            className="inline-flex items-center gap-1 text-xs font-semibold text-indigo-400 hover:text-indigo-300"
          >
            {descPreview ? (
              <>
                <Edit3 className="w-3.5 h-3.5" />
                <span>Chuyển sang Soạn thảo</span>
              </>
            ) : (
              <>
                <Eye className="w-3.5 h-3.5" />
                <span>Xem Trước KaTeX Live</span>
              </>
            )}
          </button>
        </div>

        {descPreview ? (
          <div className="rounded-xl border border-indigo-500/40 bg-background/80 p-5 min-h-[220px]">
            <MarkdownMath content={descContent} />
          </div>
        ) : (
          <textarea
            name="description"
            rows={8}
            required
            value={descContent}
            onChange={(e) => setDescContent(e.target.value)}
            className="w-full rounded-xl border border-border bg-background/80 p-4 font-mono text-xs text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
          />
        )}
      </div>

      {/* Editorial Solution with KaTeX Preview */}
      <div className="space-y-3 pt-4 border-t border-border/60">
        <div className="flex items-center justify-between">
          <label className="text-xs font-bold uppercase tracking-wider text-slate-300">
            Lời Giải & Editorial PyTorch (Toán học & Code)
          </label>
          <button
            type="button"
            onClick={() => setEditorialPreview(!editorialPreview)}
            className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-400 hover:text-emerald-300"
          >
            {editorialPreview ? (
              <>
                <Edit3 className="w-3.5 h-3.5" />
                <span>Chuyển sang Soạn thảo</span>
              </>
            ) : (
              <>
                <Eye className="w-3.5 h-3.5" />
                <span>Xem Trước KaTeX Live</span>
              </>
            )}
          </button>
        </div>

        {editorialPreview ? (
          <div className="rounded-xl border border-emerald-500/40 bg-background/80 p-5 min-h-[220px]">
            <MarkdownMath content={editorialContent} />
          </div>
        ) : (
          <textarea
            name="editorial"
            rows={10}
            value={editorialContent}
            onChange={(e) => setEditorialContent(e.target.value)}
            className="w-full rounded-xl border border-border bg-background/80 p-4 font-mono text-xs text-slate-200 focus:outline-none focus:ring-2 focus:ring-emerald-500/50"
          />
        )}
      </div>

      {/* External Resource Links */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4 border-t border-border/60">
        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Link Tải Dataset
          </label>
          <Input
            name="datasetUrl"
            placeholder="https://..."
            className="text-xs font-mono"
          />
        </div>

        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Link Starter Code (Notebook)
          </label>
          <Input
            name="starterCode"
            placeholder="https://github.com/.../starter.ipynb"
            className="text-xs font-mono"
          />
        </div>

        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-slate-300 mb-2">
            Link Tài Liệu Đề Gốc (PDF)
          </label>
          <Input
            name="officialPdfUrl"
            placeholder="https://ioai-official.org/..."
            className="text-xs font-mono"
          />
        </div>
      </div>

      {/* Submit Button */}
      <div className="pt-6 border-t border-border/60 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <p className="text-xs text-muted-foreground">
          Đề thi sẽ được xuất ra định dạng JSON chuẩn để bạn tải về hoặc gửi qua GitHub Issue (duyệt miễn phí, không cần database).
        </p>
        <Button
          type="submit"
          variant="gradient"
          size="lg"
          className="font-bold shadow-xl px-8 shrink-0"
        >
          <Send className="w-4 h-4" />
          <span>Tạo Gói Đề Đóng Góp</span>
        </Button>
      </div>
    </form>
  );
}
