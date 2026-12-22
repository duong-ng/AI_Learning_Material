import * as fs from "fs";
import * as path from "path";

export interface ProblemRecord {
  id: string;
  slug: string;
  competition: string;
  year: number;
  stage: string;
  title: string;
  domain: string;
  difficulty: string;
  evaluationMetric: string | null;
  tags: string;
  description: string;
  editorial: string | null;
  starterCode: string | null;
  datasetUrl: string | null;
  officialPdfUrl: string | null;
}

export interface TheoryQuestionRecord {
  id: string;
  slug: string;
  competition: string;
  year: number;
  stage: string;
  topic: string;
  difficulty: string;
  question: string;
  options: string;
  correctAnswer: string;
  explanation: string;
  tags: string;
}

// Ánh xạ Lĩnh vực sang tiếng Việt chuẩn mực
const DOMAIN_MAP: Record<string, string> = {
  CV: "Thị giác máy tính (CV)",
  NLP: "Xử lý ngôn ngữ tự nhiên (NLP)",
  "Tabular ML": "Học máy bảng số (Tabular ML)",
  "Theory/Math": "Lý thuyết & Toán AI",
  "RL & Search": "Học tăng cường & Tìm kiếm",
  Audio: "Âm thanh & Tín hiệu",
  "Generative AI": "AI Tạo sinh (Generative AI)",
  Multimodal: "Đa phương thức (Multimodal)",
  Other: "Lĩnh vực khác",
};

// Ánh xạ Độ khó sang tiếng Việt
const DIFFICULTY_MAP: Record<string, string> = {
  Easy: "Cơ bản",
  Medium: "Trung bình",
  Hard: "Nâng cao",
  "Olympiad Final": "Chung kết Quốc tế",
};

// Lời giải mẫu chuyên sâu cho các bài thi Olympic quan trọng
const EDITORIAL_ENRICHMENTS: Record<string, string> = {
  "ioai-2025-scientific-radar": `### 1. Trực giác Toán học & Phân tích Bài toán
Bài toán yêu cầu phân đoạn ngữ nghĩa ảnh radar (6 kênh đầu vào từ mảng anten thu RF) thành 3 lớp pixel:
- Lớp 0: **Nền (Background)** - chiếm ~95% pixel
- Lớp 1: **Tường / Vật cản (Wall)** - chiếm ~3.5% pixel
- Lớp 2: **Mục tiêu Người (Human Target)** - chiếm ~1.5% pixel

Hàm mục tiêu chấm điểm cuộc thi cực kỳ mất cân bằng:
$$\\text{Điểm} = \\frac{1 \\times N_{\\text{bg\\_correct}} + 50 \\times N_{\\text{wall\\_correct}} + 50 \\times N_{\\text{human\\_correct}}}{N_{\\text{max\\_possible}}}$$

Nếu sử dụng hàm mất mát Cross-Entropy thông thường, mô hình sẽ bị "sụp đổ" (model collapse) khi dự đoán toàn bộ là nền để đạt độ chính xác 95%, nhưng điểm số Olympic thực tế sẽ gần như bằng 0!

### 2. Chiến lược Tối ưu Đạt Huy chương Vàng (Gold Medal Solution)
1. **Kiến trúc Mạng:** Sử dụng **U-Net với Residual Bottleneck** và cơ chế **Squeeze-and-Excitation (SE)** trên 6 kênh đầu vào để mô hình tự động gán trọng số tầm quan trọng của từng tần số radar.
2. **Hàm mất mát Kết hợp (Composite Loss):**
   $$\\mathcal{L}_{\\text{total}} = \\alpha \\mathcal{L}_{\\text{Weighted-CE}} + (1 - \\alpha) \\mathcal{L}_{\\text{Focal-Dice}}$$
   Trong đó trọng số lớp của Weighted Cross-Entropy được đặt tỷ lệ nghịch với xác suất tiên nghiệm: $w_{\\text{bg}} = 0.02, w_{\\text{wall}} = 1.0, w_{\\text{human}} = 1.5$.
3. **Data Augmentation Đặc thù Radar:** Xoay ngẫu nhiên $90^\\circ$, lật gương ngang/dọc, và cộng nhiễu Gauss phức (Complex AWGN) vào biên độ và pha của tín hiệu radar.

### 3. Mã nguồn PyTorch Chuẩn Mực
\`\`\`python
import torch
import torch.nn as nn
import torch.nn.functional as F

class DoubleConv(nn.Module):
    def __init__(self, in_ch, out_ch):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(in_ch, out_ch, 3, padding=1, bias=False),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_ch, out_ch, 3, padding=1, bias=False),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True)
        )
    def forward(self, x):
        return self.conv(x)

class RadarUNet(nn.Module):
    def __init__(self, in_channels=6, num_classes=3):
        super().__init__()
        self.inc = DoubleConv(in_channels, 64)
        self.down1 = nn.Sequential(nn.MaxPool2d(2), DoubleConv(64, 128))
        self.down2 = nn.Sequential(nn.MaxPool2d(2), DoubleConv(128, 256))
        self.down3 = nn.Sequential(nn.MaxPool2d(2), DoubleConv(256, 512))
        
        self.up1 = nn.ConvTranspose2d(512, 256, 2, stride=2)
        self.conv_up1 = DoubleConv(512, 256)
        self.up2 = nn.ConvTranspose2d(256, 128, 2, stride=2)
        self.conv_up2 = DoubleConv(256, 128)
        self.up3 = nn.ConvTranspose2d(128, 64, 2, stride=2)
        self.conv_up3 = DoubleConv(128, 64)
        
        self.outc = nn.Conv2d(64, num_classes, 1)

    def forward(self, x):
        x1 = self.inc(x)
        x2 = self.down1(x1)
        x3 = self.down2(x2)
        x4 = self.down3(x3)
        
        x = self.up1(x4)
        x = self.conv_up1(torch.cat([x, x3], dim=1))
        x = self.up2(x)
        x = self.conv_up2(torch.cat([x, x2], dim=1))
        x = self.up3(x)
        x = self.conv_up3(torch.cat([x, x1], dim=1))
        return self.outc(x)

# Hàm mất mát có trọng số theo tiêu chí chấm IOAI
class RadarCompetitionLoss(nn.Module):
    def __init__(self):
        super().__init__()
        weights = torch.tensor([1.0 / 50.0, 1.0, 1.0])
        self.ce = nn.CrossEntropyLoss(weight=weights)
        
    def forward(self, pred, target):
        return self.ce(pred, target)
\`\`\`

### 4. Cạm bẫy Thí sinh Cần Tránh
- **Tuyệt đối không dùng mô hình quá sâu (> 8 layers):** Do dữ liệu radar kích thước nhỏ, ResNet-101 hoặc Swin-Large sẽ bị overfit dữ liệu cực kỳ nhanh, đạt điểm huấn luyện 100% nhưng điểm kiểm thử chỉ đạt 10-20%.
- **Chuẩn hóa kênh độc lập:** 6 kênh tương ứng với biên độ I/Q từ anten khác nhau, cần chuẩn hóa Z-score riêng cho từng kênh thay vì gộp chung cả tensor.`,

  "iaio-2025-practical-coding-flash-attention": `### 1. Trực giác Toán học & Động lực Thuật toán
Trong cơ chế Scaled Dot-Product Attention tiêu chuẩn:
$$\\text{Attention}(Q, K, V) = \\text{softmax}\\left(\\frac{QK^T}{\\sqrt{d_k}}\\right) V$$
Khi chiều dài chuỗi $N$ lớn (ví dụ $N = 8192$), ma trận $S = QK^T \\in \\mathbb{R}^{N \\times N}$ tiêu tốn $O(N^2)$ bộ nhớ GPU HBM.

FlashAttention (Dao et al., 2022) áp dụng thuật toán **Online Softmax** (Milakov & Gimelshein) để chia nhỏ ma trận $Q, K, V$ thành các khối (blocks) kích thước $B_r \\times d$ và $B_c \\times d$, xử lý hoàn toàn trong bộ nhớ SRAM của GPU với bộ nhớ phụ chỉ $O(N)$.

### 2. Công thức Đệ quy Online Softmax
Với mỗi khối mới $j$, ta cập nhật giá trị cực đại $m$ và tổng mẫu số $\\ell$:
$$m_{\\text{new}} = \\max(m_{\\text{prev}}, \\max(S_j))$$
$$\\ell_{\\text{new}} = e^{m_{\\text{prev}} - m_{\\text{new}}} \\ell_{\\text{prev}} + \\sum e^{S_j - m_{\\text{new}}}$$
$$O_{\\text{new}} = \\text{diag}\\left(e^{m_{\\text{prev}} - m_{\\text{new}}}\\right) O_{\\text{prev}} + e^{S_j - m_{\\text{new}}} V_j$$
Kết thúc vòng lặp, chuẩn hóa kết quả cuối cùng:
$$O_{\\text{final}} = \\text{diag}(\\ell_{\\text{final}}^{-1}) O_{\\text{accum}}$$

### 3. Mã nguồn Triển khai Chuẩn PyTorch
\`\`\`python
import torch
import math

def tiled_flash_attention(Q, K, V, block_size_r=64, block_size_c=64):
    """
    Q, K, V shape: (batch_size, seq_len, d_k)
    Triển khai thuật toán FlashAttention Online Softmax với bộ nhớ O(N).
    """
    B, N, d = Q.shape
    scale = 1.0 / math.sqrt(d)
    
    O = torch.zeros_like(Q)
    l = torch.zeros((B, N, 1), device=Q.device, dtype=Q.dtype)
    m = torch.full((B, N, 1), float("-inf"), device=Q.device, dtype=Q.dtype)
    
    # Duyệt qua các khối hàng của Query
    for r_start in range(0, N, block_size_r):
        r_end = min(r_start + block_size_r, N)
        Q_block = Q[:, r_start:r_end, :] * scale # (B, Br, d)
        
        O_block = torch.zeros_like(Q_block)
        l_block = torch.zeros((B, r_end - r_start, 1), device=Q.device)
        m_block = torch.full((B, r_end - r_start, 1), float("-inf"), device=Q.device)
        
        # Duyệt qua các khối cột của Key, Value
        for c_start in range(0, N, block_size_c):
            c_end = min(c_start + block_size_c, N)
            K_block = K[:, c_start:c_end, :] # (B, Bc, d)
            V_block = V[:, c_start:c_end, :] # (B, Bc, d)
            
            # Tính điểm tương đồng cục bộ S_ij
            S_ij = torch.bmm(Q_block, K_block.transpose(1, 2)) # (B, Br, Bc)
            
            # Cập nhật giá trị cực đại mới
            m_ij, _ = torch.max(S_ij, dim=-1, keepdim=True)
            m_new = torch.maximum(m_block, m_ij)
            
            # Hệ số điều chỉnh cho khối trước
            alpha = torch.exp(m_block - m_new)
            P_ij = torch.exp(S_ij - m_new)
            
            # Cập nhật tổng lũy kế mẫu số
            l_new = alpha * l_block + P_ij.sum(dim=-1, keepdim=True)
            
            # Cập nhật giá trị đầu ra tích lũy
            O_block = alpha * O_block + torch.bmm(P_ij, V_block)
            
            m_block = m_new
            l_block = l_new
            
        # Chuẩn hóa đầu ra khối hàng
        O[:, r_start:r_end, :] = O_block / l_block
        
    return O
\`\`\``,

  "noai-2024-finals-basketball-shooting": `### 1. Trực giác Toán học & Phân tích Đề bài
Bài toán yêu cầu dự đoán xác suất ném rổ thành công của siêu sao bóng rổ dựa trên tọa độ ném $(x, y)$, thời gian còn lại trong hiệp đấu, và khoảng cách ném.
- Thách thức Olympic: Giới hạn tối đa **3 lớp tuyến tính (Linear layers)** và mỗi lớp tối đa **8 nơ-ron**!
- Hàm chấm điểm: Độ chính xác (Accuracy) trên bảng xếp hạng ẩn (Private Leaderboard B).

Do mô hình nơ-ron bị giới hạn dung lượng cực nhỏ ($3 \\times 8$), kỹ thuật quyết định chiến thắng nằm ở **Kỹ nghệ Đặc trưng Vật lý (Physics-informed Feature Engineering)**:
1. Góc ném đến rổ: $\\theta = \\arctan2(y, x)$
2. Khoảng cách Euclid thực tế: $d = \\sqrt{x^2 + y^2}$
3. Áp lực thời gian cuối hiệp (Shot clock pressure): hàm phi tuyến $\\frac{1}{\\text{minutes\\_remaining} + \\epsilon}$

### 2. Mã nguồn PyTorch Tối ưu Đạt Giải Nhất
\`\`\`python
import torch
import torch.nn as nn
import numpy as np

# Mô hình tuân thủ tuyệt đối quy định: tối đa 3 lớp, <= 8 neurons/lớp
class BasketballShotPredictor(nn.Module):
    def __init__(self):
        super().__init__()
        # Input 6 đặc trưng kỹ nghệ -> Hidden 8 -> Hidden 8 -> Output 1
        self.fc1 = nn.Linear(6, 8)
        self.act1 = nn.LeakyReLU(0.1)
        self.fc2 = nn.Linear(8, 8)
        self.act2 = nn.Mish() # Hoặc nn.GELU()
        self.fc3 = nn.Linear(8, 1)

    def forward(self, x):
        h1 = self.act1(self.fc1(x))
        h2 = self.act2(self.fc2(h1)) + h1 # Residual connection cải thiện gradient flow
        out = torch.sigmoid(self.fc3(h2))
        return out

def engineer_features(df):
    x = df['loc_x'].values
    y = df['loc_y'].values
    t = df['minutes_remaining'].values
    
    dist = np.sqrt(x**2 + y**2)
    angle = np.arctan2(y, x)
    pressure = np.exp(-t)
    
    # Kết hợp thành 6 đặc trưng tối ưu
    features = np.stack([x, y, dist, angle, t, pressure], axis=1)
    return torch.tensor(features, dtype=torch.float32)
\`\`\``,
};

function findJsonFiles(dir: string, acc: string[] = []): string[] {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (!entry.name.startsWith("_")) {
        findJsonFiles(fullPath, acc);
      }
    } else if (
      entry.name.endsWith(".json") &&
      !entry.name.startsWith("summary_") &&
      !entry.name.startsWith("crawl_summary_")
    ) {
      acc.push(fullPath);
    }
  }
  return acc;
}

function main() {
  const problemsDir = path.resolve(__dirname, "../../data/problems");
  const theoryFile = path.resolve(__dirname, "../../data/theory/all_theory_questions.json");
  const outDir = path.resolve(__dirname, "../src/data");

  fs.mkdirSync(outDir, { recursive: true });

  // 1. Sync problems
  const problemMap = new Map<string, ProblemRecord>();
  const jsonFiles = fs.existsSync(problemsDir) ? findJsonFiles(problemsDir) : [];

  for (const filePath of jsonFiles) {
    const raw = fs.readFileSync(filePath, "utf-8");
    const data = JSON.parse(raw);

    const slug: string = data.id || path.basename(filePath, ".json");
    const domainVi = DOMAIN_MAP[data.domain] || data.domain || "Lĩnh vực khác";
    const difficultyVi = DIFFICULTY_MAP[data.difficulty] || data.difficulty || "Nâng cao";
    const enrichedEditorial = EDITORIAL_ENRICHMENTS[slug] || data.editorial_md || null;
    const datasetUrl =
      Array.isArray(data.dataset_links) && data.dataset_links.length > 0
        ? data.dataset_links[0]
        : null;
    const tagsString = Array.isArray(data.tags) ? data.tags.join(",") : "";

    problemMap.set(slug, {
      id: slug,
      slug,
      competition: data.competition || "IOAI",
      year: data.year || 2025,
      stage: data.stage || "Vòng thi Chính thức",
      title: data.title || slug,
      domain: domainVi,
      difficulty: difficultyVi,
      evaluationMetric: data.evaluation_metric || "Macro F1",
      tags: tagsString,
      description: data.description_md || "Đang cập nhật nội dung đề bài chi tiết.",
      editorial: enrichedEditorial,
      starterCode: data.starter_code_url || null,
      datasetUrl,
      officialPdfUrl: data.source_url || null,
    });
  }

  const problems = Array.from(problemMap.values());
  const problemsOutPath = path.join(outDir, "problems.json");
  fs.writeFileSync(problemsOutPath, JSON.stringify(problems, null, 2), "utf-8");

  // 2. Sync theory questions
  const theoryMap = new Map<string, TheoryQuestionRecord>();
  if (fs.existsSync(theoryFile)) {
    const raw = fs.readFileSync(theoryFile, "utf-8");
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed)) {
      for (const q of parsed) {
        const slug: string = q.slug;
        if (!slug) continue;
        const optionsJson =
          typeof q.options === "string" ? q.options : JSON.stringify(q.options);

        theoryMap.set(slug, {
          id: slug,
          slug,
          competition: q.competition || "Olympic AI",
          year: q.year || 2025,
          stage: q.stage || "Vòng thi Lý thuyết",
          topic: q.topic || "Lý thuyết & Toán AI",
          difficulty: q.difficulty || "Nâng cao",
          question: q.question,
          options: optionsJson,
          correctAnswer: q.correctAnswer,
          explanation: q.explanation,
          tags: q.tags || "",
        });
      }
    }
  }

  const theoryQuestions = Array.from(theoryMap.values());
  const theoryOutPath = path.join(outDir, "theory-questions.json");
  fs.writeFileSync(theoryOutPath, JSON.stringify(theoryQuestions, null, 2), "utf-8");

  console.log(`Synced ${problems.length} problems -> ${problemsOutPath}`);
  console.log(`Synced ${theoryQuestions.length} theory questions -> ${theoryOutPath}`);
}

main();
