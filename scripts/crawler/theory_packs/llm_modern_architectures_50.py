# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - LLM & Modern Architectures (50 Questions)
Chuyên đề: Các Mô hình Ngôn ngữ Lớn (LLMs) & Kiến trúc Hiện đại
Tập trung sâu vào lý thuyết, nguyên lý thiết kế hệ thống, cơ chế tối ưu hóa, và trade-offs kiến trúc.
Được biên soạn chuẩn hóa phục vụ ôn tập Olympic Trí tuệ Nhân tạo.
"""

LLM_MODERN_ARCH_50_QUESTIONS = [
    {
        "slug": "llm-arch-01-gqa-kv-cache-tradeoff",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Trong kiến trúc mô hình ngôn ngữ lớn (ví dụ Llama-2-70B, Llama-3, Mistral), cơ chế Grouped-Query Attention (GQA) được sử dụng để thay thế Multi-Head Attention (MHA) truyền thống. Ưu điểm kiến trúc cốt lõi nhất của GQA trong quá trình suy luận (inference) là gì?",
        "options": [
            [
                "A",
                "Giảm đáng kể dung lượng bộ nhớ VRAM và băng thông bộ nhớ (memory bandwidth) cần thiết để lưu trữ và tải KV Cache trong giai đoạn sinh tự hồi quy (autoregressive decoding), trong khi vẫn duy trì chất lượng mô hình gần tương đương MHA."
            ],
            [
                "B",
                "Loại bỏ hoàn toàn tính toán tích vô hướng $QK^T$, chuyển độ phức tạp tính toán thời gian từ bậc hai $O(N^2)$ xuống tuyến tính $O(N)$."
            ],
            [
                "C",
                "Tăng số lượng tham số học được của ma trận Query lên gấp 8 lần giúp mô hình học được nhiều biểu diễn ngữ cảnh trừu tượng hơn."
            ],
            [
                "D",
                "Đảm bảo ma trận Attention luôn là ma trận đối xứng, giúp thuật toán đạo hàm ngược hội tụ nhanh hơn gấp đôi."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Phân tích chi tiết:**\n- Trong **Multi-Head Attention (MHA)**, mỗi Query Head sở hữu một cặp Key và Value Head riêng biệt ($H_Q = H_{KV}$). Khi chuỗi sinh dài hoặc batch size lớn, kích thước của KV Cache tăng vọt, biến giai đoạn decoding thành bài toán bị thắt nút cổ chai bởi **băng thông bộ nhớ (Memory Bandwidth bound)** chứ không phải năng lực tính toán FLOPs.\n- **Multi-Query Attention (MQA)** giải quyết triệt để vấn đề này bằng cách chỉ dùng 1 Key Head và 1 Value Head duy nhất cho toàn bộ Query Heads ($H_{KV} = 1$). Tuy nhiên, MQA có thể làm suy giảm năng lực học các quan hệ phức tạp và khó ổn định trong quá trình tiền huấn luyện quy mô lớn.\n- **Grouped-Query Attention (GQA)** (Ainslie et al., 2023) là giải pháp cân bằng tối ưu: chia $H_Q$ Query Heads thành $G$ nhóm, mỗi nhóm chia sẻ chung 1 Key Head và 1 Value Head ($1 < H_{KV} < H_Q$, thường là $H_Q / H_{KV} = 8$). Nhờ đó, kích thước KV Cache giảm đi đúng 8 lần (tương ứng giảm 8 lần lượng dữ liệu cần nạp từ HBM vào SRAM mỗi token), giải phóng băng thông bộ nhớ và tăng thông lượng (throughput) suy luận đột phá mà không làm giảm năng lực biểu diễn.",
        "tags": "transformers,gqa,mqa,mha,kv-cache,inference-optimization"
    },
    {
        "slug": "llm-arch-02-flashattention-memory-hierarchy",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "Thuật toán FlashAttention (Dao et al.) giúp tăng tốc độ tính toán cơ chế Attention lên 2-4 lần và giảm mạnh mức chiếm dụng bộ nhớ mà không xấp xỉ (exact attention). Nguyên lý phần cứng cốt lõi nào giúp FlashAttention đạt được điều này?",
        "options": [
            [
                "A",
                "Khai thác triệt để cấu trúc phân tầng bộ nhớ GPU (GPU Memory Hierarchy) bằng kỹ thuật chia khối (tiling) để tính toán Attention trực tiếp trên bộ nhớ SRAM nhanh trên chip, tránh việc phải ghi và đọc lại ma trận trung gian $N \\times N$ từ bộ nhớ chính HBM."
            ],
            [
                "B",
                "Thay thế hàm phi tuyến Softmax bằng phép xấp xỉ chuỗi Taylor bậc một tuyến tính."
            ],
            [
                "C",
                "Lượng tử hóa động các ma trận Query, Key, Value về định dạng số nguyên INT4 trước khi nhân ma trận."
            ],
            [
                "D",
                "Bỏ qua các vị trí token có điểm Attention Score nhỏ hơn ngưỡng $\\epsilon = 10^{-4}$ (hard thresholding)."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nguyên lý phân tầng bộ nhớ trong GPU:**\n- Trong GPU hiện đại (A100, H100), bộ nhớ **HBM (High Bandwidth Memory)** có dung lượng lớn (40-80GB) nhưng băng thông chậm hơn nhiều (~1.5-3 TB/s) so với **SRAM (Static RAM / Shared Memory)** nằm trực tiếp trên chip xử lý (~19 TB/s) với dung lượng rất nhỏ (~100-228 KB mỗi SM).\n- Thuật toán Attention chuẩn thực hiện: nạp $Q, K$ từ HBM $\\to$ tính $S = QK^T$ $\\to$ **ghi ma trận $S$ kích thước $N \\times N$ ra HBM** $\\to$ đọc lại $S$ tính $\\text{Softmax}(S)$ $\\to$ **ghi ma trận $P$ ra HBM** $\\to$ nạp $P, V$ tính $O = PV$ $\\to$ ghi $O$ ra HBM. Việc đọc/ghi ma trận $N \\times N$ ra HBM chiếm phần lớn thời gian và đòi hỏi bộ nhớ $O(N^2)$.\n- **FlashAttention** sử dụng kỹ thuật **Tiling** (chia ma trận $Q, K, V$ thành các khối nhỏ vừa vặn trong SRAM) kết hợp với thuật toán **Online Softmax** (Milakov & Gimelshein). Nhờ đó, mô hình tính toán tích lũy kết quả cục bộ ngay trong SRAM mà **không bao giờ phải lưu ma trận Attention $N \\times N$ ra HBM**. Độ phức tạp bộ nhớ giảm từ $O(N^2)$ xuống $O(N)$, và số lượt truy cập HBM giảm mạnh, đưa thuật toán từ Memory-bound thành Compute-bound.",
        "tags": "transformers,flashattention,gpu-architecture,sram,hbm,tiling,online-softmax"
    },
    {
        "slug": "llm-arch-03-sliding-window-attention-receptive-field",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Kiến trúc Mistral-7B sử dụng cơ chế Sliding Window Attention (SWA) với kích thước cửa sổ $W$. Mặc dù mỗi tầng Transformer chỉ chú ý trực tiếp tới $W$ token liền trước, tại sao các tầng trên cùng của mạng vẫn có khả năng tiếp nhận thông tin từ các token cách xa hơn $W$?",
        "options": [
            [
                "A",
                "Nhờ sự xếp chồng của nhiều tầng Transformer (multi-layer stacking), trường tiếp nhận thông tin hiệu dụng (effective receptive field) của mạng tăng tuyến tính theo số tầng: ở tầng thứ $L$, một token có thể gián tiếp tiếp nhận thông tin từ khoảng cách $L \\times W$."
            ],
            [
                "B",
                "Do mô hình tự động kích hoạt một tầng nén vector toàn cục (Global Pooling) sau mỗi 2 khối Transformer."
            ],
            [
                "C",
                "Do cơ chế Rotary Position Embedding (RoPE) tự động bù đắp thông tin ngoài cửa sổ bằng phép nội suy sóng sin."
            ],
            [
                "D",
                "Do mô hình sử dụng hàm kích hoạt SwiGLU có khả năng ghi nhớ không giới hạn trạng thái ẩn."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Giải thích hiện tượng trường tiếp nhận trong SWA:**\n- Cơ chế Sliding Window Attention (SWA) giới hạn mỗi token ở tầng $l$ chỉ tính Attention với $W$ token nằm trong cửa sổ $[i - W, i]$.\n- Tuy nhiên, tương tự như các lớp tích chập (Convolutional Layers) trong mạng CNN, khi các tầng Transformer được xếp chồng lên nhau:\n  - Token tại tầng 1 nhìn thấy $W$ token của tầng 0.\n  - Token tại tầng 2 nhìn thấy $W$ token của tầng 1, mà mỗi token tầng 1 lại nhìn thấy $W$ token tầng 0 $\\to$ token tầng 2 gián tiếp thu thập thông tin từ $2W$ token.\n  - Sau $L$ tầng Transformer, **trường tiếp nhận hiệu dụng (Receptive Field)** đạt tới $L \\times W$ token.\n- Với Mistral-7B ($L = 32$ tầng, $W = 4096$), trường tiếp nhận lý thuyết lên tới $32 \\times 4096 \\approx 131K$ token, trong khi bộ nhớ KV Cache cho mỗi tầng chỉ cần lưu cố định $W$ vector Key-Value theo cơ chế hàng đợi vòng tròn (rolling buffer cache), tiết kiệm bộ nhớ vượt trội.",
        "tags": "transformers,sliding-window-attention,mistral,receptive-field,kv-cache"
    },
    {
        "slug": "llm-arch-04-decoder-only-dominance",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Cơ bản",
        "question": "Tại sao hầu hết các mô hình ngôn ngữ lớn hiện đại (GPT-4, Llama, Claude, Mistral, Qwen) đều sử dụng kiến trúc Causal Decoder-only thay vì Encoder-Decoder (như T5) hoặc Masked Encoder-only (như BERT)?",
        "options": [
            [
                "A",
                "Kiến trúc Causal Decoder-only thống nhất mục tiêu tự hồi quy (Next-token prediction) cho phép mở rộng quy mô (scaling) trơn tru, chia sẻ toàn bộ KV Cache cho việc sinh chuỗi, và tận dụng tối đa hiện tượng In-context Learning và Zero-shot generalization khi tăng kích thước dữ liệu."
            ],
            [
                "B",
                "Encoder-Decoder không thể huấn luyện song song trong quá trình tiền huấn luyện vì cơ chế Cross-Attention bắt buộc phải chạy tuần tự từng bước."
            ],
            [
                "C",
                "Mô hình Decoder-only hoàn toàn không bị hiện tượng ảo giác (hallucination) so với Encoder-Decoder."
            ],
            [
                "D",
                "Decoder-only có chi phí tính toán huấn luyện cho mỗi token thấp hơn 10 lần so với kiến trúc Encoder-only."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Lý do Decoder-only chiếm ưu thế tuyệt đối trong kỷ nguyên LLM:**\n1. **Tính tổng quát của bài toán:** Dự đoán token kế tiếp ($P(w_t | w_{<t})$) là bài toán tự nhiên và không làm mất thông tin. Mọi tác vụ NLP (tóm tắt, dịch thuật, lập trình, lý luận) đều có thể quy về dạng text-to-text tự hồi quy.\n2. **Hiệu quả mở rộng quy mô (Scaling efficiency):** Nghiên cứu thực nghiệm chỉ ra với cùng một ngân sách tính toán (FLOPs), kiến trúc Causal Decoder-only đạt năng lực suy luận và học theo ngữ cảnh (In-context learning) vượt trội so với Masked LM hay Prefix LM.\n3. **Tối ưu hóa phần cứng và KV Cache:** Trong Encoder-Decoder, việc duy trì hai mạng riêng biệt (Encoder biểu diễn hai chiều + Decoder tự hồi quy kèm Cross-Attention) làm phức tạp hóa hệ thống phục vụ (serving pipeline), nhân đôi số lượng trạng thái KV Cache cần lưu và quản lý bộ nhớ phân mảnh.",
        "tags": "llm,decoder-only,encoder-decoder,transformer-architecture,in-context-learning"
    },
    {
        "slug": "llm-arch-05-flashattention-3-fp8-warp-specialization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "FlashAttention-3 được thiết kế chuyên biệt cho kiến trúc phần cứng NVIDIA Hopper (H100/H200). Điểm cải tiến kỹ thuật kiến trúc phần mềm cốt lõi nào giúp FlashAttention-3 khai thác tối đa Tensor Core của Hopper so với FlashAttention-2?",
        "options": [
            [
                "A",
                "Áp dụng kỹ thuật Chuyên môn hóa Warp (Warp Specialization) để tách biệt hoàn toàn luồng nạp dữ liệu và luồng tính toán nhân ma trận, kết hợp xử lý chồng lấn không đồng bộ (asynchronous overlap) qua Tensor Memory Accelerator (TMA)."
            ],
            [
                "B",
                "Loại bỏ hoàn toàn cơ chế Attention, thay bằng phép nhân ma trận chéo trong miền tần số Fourier."
            ],
            [
                "C",
                "Chuyển toàn bộ trọng số Attention sang bộ nhớ CPU thông qua chuẩn kết nối PCIe Gen 5."
            ],
            [
                "D",
                "Thực hiện Attention ngẫu nhiên (Stochastic Attention) bằng cách chỉ chọn ngẫu nhiên 50% số lượng token."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Kiến trúc FlashAttention-3 trên NVIDIA Hopper:**\n- Trên GPU Hopper, NVIDIA giới thiệu bộ tăng tốc phần cứng **TMA (Tensor Memory Accelerator)** cho phép chuyển các khối tensor nhiều chiều trực tiếp giữa HBM và Shared Memory (SRAM) mà không cần sự can thiệp của các nhân CUDA Core.\n- FlashAttention-3 sử dụng **Warp Specialization**: phân công các Warp (nhóm 32 luồng) thành các vai trò chuyên biệt:\n  - **Producer Warps:** Chỉ tập trung phát lệnh cho TMA nạp dữ liệu không đồng bộ từ HBM vào SRAM.\n  - **Consumer Warps:** Chỉ tập trung thực hiện phép tính nhân ma trận qua Tensor Cores (WGMMA - Warp Group Matrix Multiply and Accumulate).\n- Kỹ thuật này che giấu hoàn toàn độ trễ nạp dữ liệu (latency hiding), cho phép FlashAttention-3 đạt tới 75-80% hiệu suất tính toán lý thuyết FP16/FP8 của chip H100.",
        "tags": "flashattention-3,hopper,h100,warp-specialization,tma,gpu-optimization"
    },
    {
        "slug": "llm-arch-06-rope-relative-position-geometry",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Cơ chế Rotary Position Embedding (RoPE - Su et al., 2021) được hầu hết các LLM hiện đại (Llama, Qwen, Mistral, Gemma) áp dụng. Về mặt bản chất hình học và đại số, RoPE mã hóa thông tin vị trí tương đối giữa hai token $m$ và $n$ như thế nào?",
        "options": [
            [
                "A",
                "Chia không gian vector biểu diễn $d$ chiều thành các cặp mặt phẳng 2D và xoay từng cặp tọa độ của Query tại vị trí $m$ và Key tại vị trí $n$ một góc tỷ lệ thuận với vị trí; khi tính tích vô hướng $q_m^T k_n$, kết quả chỉ phụ thuộc vào góc chênh lệch tương đối $(m - n)$."
            ],
            [
                "B",
                "Cộng trực tiếp một ma trận hằng số dạng sóng sin/cos vào ma trận trọng số Attention Score $QK^T$."
            ],
            [
                "C",
                "Nhân vector nhúng từ (Word Embedding) với ma trận tam giác dưới ngẫu nhiên trước khi đưa vào khối Transformer đầu tiên."
            ],
            [
                "D",
                "Gán cho mỗi vị trí một giá trị vô hướng (scalar) và cộng vào giá trị độ chệch (bias) của hàm Softmax."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất hình học của RoPE:**\n- RoPE xuất phát từ bài toán tìm kiếm hàm mã hóa $f(x, m)$ sao cho tích vô hướng của hai vector sau khi mã hóa vị trí tuyệt đối $m$ và $n$ thỏa mãn:\n  $$\\langle f(q, m), f(k, n) \\rangle = g(q, k, m - n)$$\n  nghĩa là giá trị Attention chỉ phụ thuộc vào khoảng cách tương đối $(m - n)$.\n- Nghiệm giải tích của phương trình này trên không gian số phức hai chiều chính là phép nhân với số phức đơn vị $e^{i m \\theta}$, tương đương với phép **xoay vector trong mặt phẳng 2D** bằng ma trận xoay trực giao:\n  $$R_{\\Theta, m}^d = \\text{diag}(R_{\\theta_1, m}, R_{\\theta_2, m}, \\dots, R_{\\theta_{d/2}, m})$$\n- Khi nhân ma trận xoay của Query tại vị trí $m$ với ma trận xoay của Key tại vị trí $n$:\n  $$(R_m q)^T (R_n k) = q^T R_m^T R_n k = q^T R_{n - m} k$$\n  Phép biến đổi này bảo toàn chuẩn Euclid của vector và tự nhiên suy giảm độ lớn khi khoảng cách $|m - n|$ tăng lên (tính chất decay).",
        "tags": "rope,rotary-position-embedding,positional-encoding,transformers,geometry"
    },
    {
        "slug": "llm-arch-07-alibi-linear-biases-extrapolation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Cơ chế ALiBi (Attention with Linear Biases - Press et al., 2021) được sử dụng trong các mô hình như MPT hay BLOOM. Điểm đặc trưng giúp ALiBi có khả năng ngoại suy độ dài ngữ cảnh (length extrapolation) cực tốt khi suy luận là gì?",
        "options": [
            [
                "A",
                "ALiBi không cộng bất kỳ vector vị trí nào vào đầu vào, mà trừ trực tiếp một giá trị phạt tuyến tính tỷ lệ thuận với khoảng cách $|i - j|$ vào ma trận Attention Score trước khi qua hàm Softmax: $\\text{Softmax}(q_i k_j^T - m \\cdot |i - j|)$."
            ],
            [
                "B",
                "ALiBi sử dụng hàm kích hoạt ReLU thay vì Softmax để các token ở xa tự động có trọng số bằng 0."
            ],
            [
                "C",
                "ALiBi lưu trữ toàn bộ chuỗi huấn luyện trong một bộ nhớ đồ thị tri thức bên ngoài."
            ],
            [
                "D",
                "ALiBi nội suy tần số góc bằng thuật toán Fast Fourier Transform để co dãn ngữ cảnh theo hàm logarit."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nguyên lý hoạt động của ALiBi:**\n- Các cơ chế nhúng vị trí truyền thống (Learned Positional Embedding, Sinusoidal) thường thất bại nặng nề khi độ dài chuỗi lúc suy luận vượt quá độ dài tối đa trong tập huấn luyện (ví dụ huấn luyện ở 2048 token, suy luận ở 4096 token thì perplexity tăng vọt).\n- ALiBi loại bỏ hoàn toàn positional embedding ở tầng input. Thay vào đó, ALiBi đưa một **thiên kiến quy nạp (inductive bias)** tĩnh vào thẳng cơ chế Attention:\n  $$\\text{Attention} = \\text{Softmax}\\left( q_i k_j^T - m \\cdot (i - j) \\right)$$\n  với $m$ là hệ số dốc không đổi cố định theo từng Head (ví dụ cấp số nhân $2^{-8/H}$).\n- Vì khoảng cách $(i - j)$ là đại lượng tuyến tính đơn thuần, khi độ dài ngữ cảnh mở rộng ra ngoài phạm vi huấn luyện, mô hình chỉ đơn giản tiếp tục áp dụng mức phạt tuyến tính này cho các token xa hơn mà không gặp bất kỳ vector tọa độ lạ nào chưa từng thấy, giúp mô hình suy luận tốt ở độ dài gấp nhiều lần độ dài huấn luyện.",
        "tags": "alibi,positional-encoding,extrapolation,long-context,transformers"
    },
    {
        "slug": "llm-arch-08-rope-ntk-yarn-scaling",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "Khi mở rộng cửa sổ ngữ cảnh của một LLM đã tiền huấn luyện bằng RoPE (ví dụ từ 4K lên 128K token), phương pháp YaRN (Yet another RoPE extensioN - Peng et al., 2023) vượt trội hơn phương pháp Nội suy Vị trí tuyến tính (Linear Position Interpolation - PI) nhờ giải pháp nào?",
        "options": [
            [
                "A",
                "YaRN phân tách các chiều tần số của RoPE thành 3 vùng: không nội suy ở các tần số cao (bảo toàn thông tin cục bộ), nội suy hoàn toàn ở các tần số thấp (mở rộng ngữ cảnh dài), và áp dụng hệ số nhiệt độ làm mịn entropy của Softmax."
            ],
            [
                "B",
                "YaRN tăng gấp 4 lần số lượng tham số của các tầng Feed-Forward Network để chứa đủ thông tin ngữ cảnh mới."
            ],
            [
                "C",
                "YaRN huấn luyện lại toàn bộ mô hình từ đầu với learning rate cực đại trên tập dữ liệu ngữ cảnh dài."
            ],
            [
                "D",
                "YaRN cắt bỏ các token ở giữa ngữ cảnh để giữ nguyên độ dài cửa sổ bằng 4K."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hạn chế của Linear Interpolation và bước đột phá của YaRN:**\n- **Linear Position Interpolation (PI):** Co dãn toàn bộ vị trí $m' = m / s$ (với $s$ là hệ số mở rộng). Nhược điểm là việc co dãn đều làm biến dạng các chiều có **tần số quay cao** (ứng với các chiều mã hóa quan hệ ngữ pháp liền kề, khoảng cách ngắn), làm suy giảm khả năng phân biệt thứ tự từ ở cự ly gần.\n- **NTK-aware Scaling & YaRN:** Nhận định rằng theo lý thuyết Neural Tangent Kernel (NTK), mạng nơ-ron học các tần số khác nhau với tốc độ khác nhau:\n  1. **Tần số cao (High-frequency):** Bước sóng ngắn hơn nhiều so với ngữ cảnh $\\to$ Không cần nội suy (hệ số scale = 1) để bảo toàn tuyệt đối trật tự từ cục bộ.\n  2. **Tần số thấp (Low-frequency):** Bước sóng lớn $\\to$ Cần nội suy hoàn toàn theo tỷ lệ $s$ để mô hình nhận diện được khoảng cách toàn cục cực xa.\n  3. **Vùng chuyển tiếp:** Dùng hàm làm mịn (ramp function) kết nối giữa hai vùng.\n  4. **Nhiệt độ Softmax (Temperature scaling):** Khi ngữ cảnh dài ra, entropy của phân phối Attention tăng lên (chú ý phân tán). YaRN nhân thêm hệ số $\\sqrt{t}$ vào hàm Softmax để giữ nguyên độ nhọn của phân phối Attention ban đầu.",
        "tags": "rope,yarn,ntk-scaling,positional-interpolation,long-context"
    },
    {
        "slug": "llm-arch-09-nope-deep-reasoning-inductive-bias",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "Gần đây, một số nghiên cứu về kiến trúc LLM (Kazemnejad et al.) chỉ ra rằng việc loại bỏ hoàn toàn nhúng vị trí (NoPE - No Positional Embedding) trong Causal Decoder-only Transformer vẫn cho phép mô hình học được thứ tự từ. Hiện tượng này xảy ra do cơ chế nào?",
        "options": [
            [
                "A",
                "Mặt nạ nhân quả (Causal Attention Mask) ép mỗi token chỉ được nhìn thấy các token trước nó, tạo ra một cấu trúc tam giác dưới bất đối xứng tự nhiên; số lượng token mà một vị trí có thể chú ý đến chính là một tín hiệu vị trí tuyệt đối ngầm định."
            ],
            [
                "B",
                "Do hàm kích hoạt GELU có tính chất bất đối xứng quanh điểm 0."
            ],
            [
                "C",
                "Do thuật toán tối ưu hóa AdamW tự động lưu lại chỉ số bước thời gian $t$ trong ma trận trạng thái mô-men."
            ],
            [
                "D",
                "Do thuật toán Tokenizer BPE đã gắn sẵn mã vị trí nhị phân vào từng token."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Cơ chế mã hóa vị trí ngầm định của Causal Mask (NoPE):**\n- Trong mô hình Causal Decoder-only, ma trận Attention Mask là một ma trận tam giác dưới:\n  - Token thứ 1 chỉ chú ý tới 1 token (chính nó).\n  - Token thứ 2 chú ý tới 2 token (token 1 và chính nó).\n  - Token thứ $k$ chú ý tới đúng $k$ token trước đó.\n- Cấu trúc bậc thang này phá vỡ tính đối xứng hoán vị (permutation equivariance) của phép toán Self-Attention thông thường. Mạng nơ-ron hoàn toàn có thể đếm số lượng phần tử mà nó được phép chú ý để suy luận ra vị trí tuyệt đối của chính nó trong chuỗi.\n- Hơn nữa, các nghiên cứu cho thấy NoPE có khả năng ngoại suy độ dài (length generalization) đối với một số tác vụ logic và thuật toán tốt hơn so với các phương pháp mã hóa vị trí tường minh vốn dễ bị overfit vào phạm vi vị trí trong tập huấn luyện.",
        "tags": "nope,causal-mask,positional-encoding,inductive-bias,length-generalization"
    },
    {
        "slug": "llm-arch-10-long-context-lost-in-the-middle",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Cơ bản",
        "question": "Hiện tượng 'Lost in the Middle' (Liu et al., 2023) trong các mô hình ngôn ngữ lớn xử lý ngữ cảnh dài (Long-context LLMs) mô tả vấn đề gì?",
        "options": [
            [
                "A",
                "Mô hình có xu hướng truy xuất và sử dụng thông tin chính xác nhất khi thông tin đó nằm ở phần đầu (Primacy bias) hoặc phần cuối (Recency bias) của đoạn văn bản dài, nhưng độ chính xác giảm sút nghiêm trọng khi thông tin quan trọng nằm ở khoảng giữa."
            ],
            [
                "B",
                "Mô hình bị tràn bộ nhớ GPU và tự động xóa bỏ 50% số token nằm ở giữa đoạn văn bản."
            ],
            [
                "C",
                "Tốc độ sinh token ở giữa văn bản bị chậm đi một nửa so với lúc bắt đầu và lúc kết thúc."
            ],
            [
                "D",
                "Mô hình dịch nhầm danh từ riêng thành đại từ nhân xưng khi câu văn vượt quá 500 từ."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hiện tượng 'Lost in the Middle' và nguyên nhân:**\n- Khi đưa vào prompt một ngữ cảnh rất dài (ví dụ 16K, 32K hay 128K token) chứa tài liệu tham khảo và đặt một mẩu thông tin cần tìm (kim trong đống rơm - needle in a haystack):\n  - Nếu thông tin nằm ở **đầu prompt**: Mô hình nhớ rất tốt do đây là điểm neo khởi đầu của Attention.\n  - Nếu thông tin nằm ở **cuối prompt**: Mô hình nhớ tốt nhất do khoảng cách tự hồi quy rất gần câu hỏi (Recency effect).\n  - Nếu thông tin nằm ở **khoảng giữa (40% - 60% chiều dài context)**: Hiệu năng truy xuất và trả lời chính xác giảm xuống đáy hình chữ U (U-shaped performance curve).\n- Hiện tượng này cho thấy việc mở rộng cửa sổ ngữ cảnh phần cứng (context window) không đồng nghĩa với việc mô hình có thể khai thác đồng đều thông tin ở mọi vị trí, đòi hỏi các kỹ thuật tinh chỉnh như Needle-In-A-Haystack training và Reranking trong hệ thống RAG.",
        "tags": "lost-in-the-middle,long-context,needle-in-a-haystack,rag,attention-bias"
    },
    {
        "slug": "llm-arch-11-sparse-moe-computational-principle",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Cơ bản",
        "question": "Kiến trúc Thưa Chuyên gia (Sparse Mixture of Experts - MoE) như trong Mixtral 8x7B hay DeepSeek-V3 mang lại lợi thế cốt lõi nào so với một mô hình Dày (Dense model) có cùng tổng số lượng tham số?",
        "options": [
            [
                "A",
                "Tách tầng Feed-Forward Network (FFN) thành nhiều chuyên gia độc lập và chỉ kích hoạt một tập con nhỏ (Top-k) chuyên gia cho mỗi token, giúp dung lượng tri thức tham số rất lớn nhưng chi phí tính toán FLOPs và thời gian suy luận trên mỗi token chỉ tương đương một mô hình nhỏ."
            ],
            [
                "B",
                "Giảm 8 lần dung lượng bộ nhớ VRAM cần thiết để chứa trọng số mô hình khi chạy suy luận."
            ],
            [
                "C",
                "Không cần sử dụng cơ chế Attention mà vẫn hiểu được ngữ nghĩa câu văn."
            ],
            [
                "D",
                "Tự động phân loại câu hỏi của người dùng theo từng lĩnh vực khoa học để gọi API tương ứng."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nguyên lý hoạt động của Sparse MoE:**\n- Trong mô hình Dense chuẩn, mỗi token đi qua toàn bộ các tham số của mọi tầng. Nếu muốn tăng dung lượng mô hình lên 70B hay 100B tham số, chi phí tính toán FLOPs trên mỗi token sẽ tăng tương ứng, làm chậm tốc độ suy luận và tốn kém tài nguyên huấn luyện.\n- **Sparse MoE** giữ nguyên các khối Attention, nhưng thay thế khối FFN bằng $E$ chuyên gia (ví dụ $E = 8$). Một mạng định tuyến (Gating / Router network) tính điểm tương đồng giữa biểu diễn của token và từng chuyên gia, rồi chỉ chọn ra **Top-$k$** chuyên gia có điểm số cao nhất (thường $k = 2$).\n- **Hệ quả kiến trúc:**\n  - Tổng số tham số (dung lượng chứa kiến thức): có thể lên tới 47B (như Mixtral 8x7B) hoặc 671B (như DeepSeek-V3).\n  - Số tham số kích hoạt trên mỗi token (Active Parameters): chỉ khoảng 13B (Mixtral) hoặc 37B (DeepSeek-V3).\n  - Tốc độ sinh token nhanh và chi phí FLOPs thấp tương đương mô hình nhỏ, nhưng năng lực ngôn ngữ đạt mức mô hình khổng lồ.\n- *Lưu ý quan trọng:* MoE tiết kiệm FLOPs nhưng **không tiết kiệm VRAM**; VRAM vẫn phải đủ lớn để chứa toàn bộ trọng số của tất cả các chuyên gia.",
        "tags": "moe,mixture-of-experts,mixtral,deepseek,sparse-models,computational-efficiency"
    },
    {
        "slug": "llm-arch-12-moe-router-collapse-auxiliary-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Trong quá trình huấn luyện mô hình Sparse MoE, hiện tượng 'Sụp đổ định tuyến' (Router Collapse) là gì và các kỹ sư ngăn chặn hiện tượng này bằng phương pháp nào?",
        "options": [
            [
                "A",
                "Router rơi vào trạng thái mất cân bằng nghiêm trọng khi chỉ liên tục gửi hầu hết các token đến một vài chuyên gia được ưa chuộng ban đầu trong khi các chuyên gia khác bị 'bỏ đói' (chết); giải quyết bằng cách thêm hàm mất mát phụ trợ cân bằng tải (Load Balancing Auxiliary Loss)."
            ],
            [
                "B",
                "Mạng Router bị chia cho 0 khi tính hàm Softmax; giải quyết bằng cách cộng thêm $\\epsilon = 10^{-8}$."
            ],
            [
                "C",
                "Các chuyên gia quên hoàn toàn trọng số sau mỗi chu kỳ epoch; giải quyết bằng kỹ thuật Dropout 50%."
            ],
            [
                "D",
                "Mô hình sinh ra các token lặp vô hạn; giải quyết bằng kỹ thuật Repetition Penalty."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hiện tượng Router Collapse và Cơ chế Cân bằng Tải:**\n- **Nguyên nhân:** Ban đầu, do khởi tạo ngẫu nhiên, một số chuyên gia có thể tình cờ xử lý tốt hơn một chút. Mạng Router sẽ có xu hướng ưu tiên gửi nhiều token hơn đến các chuyên gia này. Nhận được nhiều token, các chuyên gia này học nhanh hơn và nhận gradient thường xuyên hơn, khiến Router lại càng tin tưởng và gửi nhiều token hơn. Vòng lặp phản hồi tiêu cực này dẫn tới việc chỉ có 1-2 chuyên gia hoạt động (chịu tải 90%+ token), trong khi các chuyên gia còn lại không được cập nhật trọng số (hiện tượng Dead Experts / Router Collapse).\n- **Giải pháp - Load Balancing Auxiliary Loss (Fedus et al., 2022):**\n  Thêm vào tổng hàm mất mát một thành phần phạt phụ trợ:\n  $$\\mathcal{L}_{\\text{aux}} = \\alpha \\cdot E \\sum_{i=1}^E f_i \\cdot P_i$$\n  trong đó $f_i$ là tỷ lệ token thực tế được gán cho chuyên gia $i$, $P_i$ là xác suất trung bình mà router dự đoán cho chuyên gia $i$, và $E$ là tổng số chuyên gia. Hàm mất mát này đạt giá trị cực tiểu khi tải được phân phối hoàn toàn đồng đều giữa tất cả các chuyên gia.",
        "tags": "moe,routing-collapse,load-balancing,auxiliary-loss,switch-transformer"
    },
    {
        "slug": "llm-arch-13-deepseekmoe-shared-routed-experts",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Kiến trúc DeepSeekMoE (sử dụng trong DeepSeek-V2 và V3) giới thiệu khái niệm 'Chuyên gia chia sẻ' (Shared Experts) kết hợp 'Chuyên gia định tuyến hạt mịn' (Fine-Grained Routed Experts). Ý nghĩa cốt lõi của việc tách riêng Shared Experts là gì?",
        "options": [
            [
                "A",
                "Các Shared Experts luôn luôn được kích hoạt cho mọi token nhằm lưu trữ tri thức nền tảng dùng chung cho toàn bộ ngôn ngữ, giải phóng cho các Routed Experts tập trung chuyên môn hóa sâu vào các miền kiến thức đặc thù mà không bị phân mảnh tri thức cốt lõi."
            ],
            [
                "B",
                "Shared Experts được chạy trên CPU để tiết kiệm bộ nhớ GPU cho các tác vụ khác."
            ],
            [
                "C",
                "Shared Experts đóng vai trò làm trọng tài chấm điểm tính đúng sai cho các Routed Experts."
            ],
            [
                "D",
                "Shared Experts chỉ xử lý các dấu câu và khoảng trắng trong văn bản."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Kiến trúc đột phá của DeepSeekMoE:**\n1. **Chia nhỏ hạt mịn (Fine-grained Expert Segmentation):** Thay vì dùng ít chuyên gia lớn (như Mixtral dùng 8 chuyên gia chọn 2), DeepSeek chia nhỏ thành rất nhiều chuyên gia nhỏ (ví dụ 64 hoặc 256 chuyên gia nhỏ và chọn kích hoạt 6-8 chuyên gia). Điều này giúp sự kết hợp giữa các chuyên gia linh hoạt và đa dạng hơn rất nhiều.\n2. **Chuyên gia dùng chung cố định (Shared Experts):**\n   - Trong MoE truyền thống, các tri thức ngữ pháp cơ bản và sự thật phổ quát (common knowledge) thường bị học trùng lặp ở nhiều chuyên gia khác nhau (redundancy).\n   - DeepSeekMoE cố định $K_s$ chuyên gia luôn luôn được kích hoạt cho mọi token (không qua router). Toàn bộ tri thức nền tảng chung được cô đọng vào đây.\n   - Các chuyên gia còn lại (Routed Experts) hoàn toàn rảnh tay để học các miền tri thức chuyên biệt (toán học, lập trình, y tế, văn học...) mà không bị lãng phí dung lượng vào tri thức cơ sở.",
        "tags": "deepseek,deepseekmoe,shared-experts,fine-grained-routing,moe-architecture"
    },
    {
        "slug": "llm-arch-14-moe-inference-vram-memory-bandwidth",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Khi triển khai một mô hình MoE (ví dụ Mixtral 8x7B có tổng 47B tham số, kích hoạt 13B mỗi token) trên môi trường thực tế với batch size nhỏ (batch size = 1, sinh từng token), yếu tố nào là rào cản lớn nhất đối với tốc độ sinh token?",
        "options": [
            [
                "A",
                "Băng thông bộ nhớ (Memory Bandwidth) nạp trọng số: Dù chỉ tính toán 13B tham số cho mỗi token, nhưng do mỗi token liên tục kích hoạt các chuyên gia khác nhau một cách ngẫu nhiên, hệ thống vẫn phải nạp toàn bộ 47B tham số từ VRAM sang chip tính toán."
            ],
            [
                "B",
                "Năng lực tính toán dấu phẩy động (TFLOPs) của các nhân Tensor Core bị quá tải."
            ],
            [
                "C",
                "Bộ nhớ KV Cache của mô hình MoE lớn gấp 8 lần so với mô hình Dense tương đương."
            ],
            [
                "D",
                "Độ trễ tính toán của mạng Router Softmax chiếm tới 90% tổng thời gian suy luận."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất thắt nút cổ chai của MoE khi Batch size nhỏ:**\n- Ở mức batch size = 1 (hoặc rất nhỏ), thời gian xử lý một token phụ thuộc vào **Arithmetic Intensity** (số phép tính FLOPs thực hiện trên mỗi byte dữ liệu nạp từ bộ nhớ).\n- Trong mô hình MoE, vì token thứ nhất có thể cần Chuyên gia 1 & 3, token thứ hai cần Chuyên gia 2 & 7, token thứ ba cần Chuyên gia 4 & 8... Qua từng bước sinh, hầu như **toàn bộ 47B tham số** đều phải được đọc tuần tự từ chip VRAM (HBM) đưa vào bộ nhớ đệm tính toán.\n- Do đó, ở batch size = 1, tốc độ sinh token của Mixtral 8x7B bị giới hạn bởi thời gian đọc 47B tham số từ VRAM (tương đương tốc độ đọc của một mô hình 47B Dense), chứ không đạt được tốc độ nhanh như một mô hình 13B thuần túy.\n- *Lưu ý:* Khi tăng **Batch size lớn** (hàng chục đến hàng trăm người dùng đồng thời), MoE mới phát huy tối đa sức mạnh vì nhiều token cùng chia sẻ lượt nạp trọng số của các chuyên gia, đẩy hiệu suất tính toán lên cực đại.",
        "tags": "moe,inference,memory-bandwidth,vram,batch-size,arithmetic-intensity"
    },
    {
        "slug": "llm-arch-15-deepseek-v3-multi-token-prediction",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Kiến trúc DeepSeek-V3 áp dụng kỹ thuật Dự đoán Đa token (Multi-Token Prediction - MTP) trong quá trình huấn luyện. Mục tiêu kiến trúc và lợi ích chính của MTP là gì?",
        "options": [
            [
                "A",
                "Tại mỗi vị trí token, thay vì chỉ dự đoán 1 token kế tiếp duy nhất, mô hình sử dụng các module giải mã tuần tự để dự đoán song song $k$ token tương lai; giúp mô hình học cách lập kế hoạch biểu diễn tốt hơn và có thể dùng trực tiếp các đầu MTP cho việc suy luận suy đoán (Speculative Decoding) tăng tốc sinh từ."
            ],
            [
                "B",
                "Ghép nhiều từ đơn thành một token dài để giảm độ dài chuỗi đầu vào đi $k$ lần."
            ],
            [
                "C",
                "Tự động dịch văn bản sang $k$ ngôn ngữ khác nhau trong cùng một bước Forward pass."
            ],
            [
                "D",
                "Loại bỏ hoàn toàn giai đoạn căn chỉnh Reinforcement Learning (RLHF)."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Cơ chế Multi-Token Prediction (MTP) trong DeepSeek-V3:**\n- Huấn luyện Next-token prediction truyền thống có tính chất cận thị (myopic): mô hình chỉ tối ưu cho việc chọn đúng 1 từ ngay tiếp theo mà không cần phải xây dựng tầm nhìn xa (planning) cho các từ tiếp theo sau đó.\n- **Nguyên lý MTP:**\n  - Mô hình duy trì thân chính (Main Model) dự đoán token $t+1$.\n  - Thêm vào đó các khối MTP nhẹ tuần tự (MTP Modules) nhận biểu diễn ẩn của bước trước để đồng thời dự đoán thêm các token tương lai $t+2, t+3, \\dots, t+k$.\n- **Lợi ích kép vượt trội:**\n  1. **Hiệu quả biểu diễn:** Ép không gian biểu diễn ẩn ở các tầng dưới phải chứa đựng thông tin mang tính cấu trúc và logic trừu tượng cao hơn để thỏa mãn đồng thời dự đoán nhiều bước tương lai.\n  2. **Tăng tốc suy luận miễn phí:** Khi triển khai suy luận, các đầu MTP có thể hoạt động như một mô hình Draft Model tích hợp sẵn cho thuật toán **Speculative Decoding**, cho phép sinh từ 2-3 token trong mỗi bước Forward mà không cần thêm mô hình phụ trợ bên ngoài.",
        "tags": "deepseek-v3,multi-token-prediction,mtp,speculative-decoding,pretraining"
    },
    {
        "slug": "llm-arch-16-mamba-selective-state-space",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "Mô hình Mamba (Gu & Dao, 2023) dựa trên kiến trúc Không gian Trạng thái Chọn lọc (Selective State Space Models - S6). Yếu tố cải tiến cốt lõi nào giúp Mamba vượt qua hạn chế 'Time-invariance' của các mô hình SSM tuyến tính trước đó (như S4) để xử lý ngôn ngữ xuất sắc?",
        "options": [
            [
                "A",
                "Biến đổi các ma trận hệ thống ($B, C$) và bước nhảy thời gian discretization $(\\Delta)$ thành các hàm phụ thuộc trực tiếp vào dữ liệu đầu vào tại thời điểm hiện tại $x_t$, cho phép mô hình linh hoạt chọn lọc ghi nhớ thông tin quan trọng và xóa bỏ thông tin nhiễu."
            ],
            [
                "B",
                "Tăng kích thước trạng thái ẩn liên tục lên vô hạn bằng toán tử tích phân Fourier."
            ],
            [
                "C",
                "Bổ sung một ma trận Attention hai chiều vào giữa mỗi khối SSM."
            ],
            [
                "D",
                "Chuyển toàn bộ dữ liệu văn bản thành chuỗi xung nhịp nơ-ron sinh học (Spiking Neural Network)."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nguyên lý Selective State Space Model (S6) trong Mamba:**\n- Các mô hình SSM kinh điển (như S4) tuân theo hệ phương trình vi phân tuyến tính bất biến theo thời gian (Linear Time-Invariant - LTI):\n  $$h'(t) = A h(t) + B x(t), \\quad y(t) = C h(t)$$\n  với các tham số $A, B, C$ cố định không đổi với mọi token. Tính chất LTI cho phép tính toán cực nhanh qua phép tích chập toàn cục (Convolution) nhưng lại khiến mô hình **không thể lọc ngữ cảnh**: nó ghi nhớ mọi token như nhau và không thể xóa bỏ thông tin dư thừa.\n- **Đột phá của Mamba (Selection Mechanism):**\n  Cho phép các tham số $B, C$ và đặc biệt là bước rời rạc hóa $\\Delta$ trở thành **hàm số của đầu vào $x_t$** ($B = \\text{Linear}(x_t), C = \\text{Linear}(x_t), \\Delta = \\text{Softplus}(\\text{Linear}(x_t))$).\n  - Khi token hiện tại là từ đệm không quan trọng (ví dụ dấu cách, từ nối), mô hình chọn $\\Delta$ nhỏ để bỏ qua việc cập nhật trạng thái $h_t$.\n  - Khi gặp thông tin then chốt, $\\Delta$ lớn giúp nạp thông tin sâu vào trạng thái ẩn $h_t$.\n- Do mất tính chất LTI, không thể dùng phép tích chập để huấn luyện song song; Mamba giải quyết bài toán tính toán bằng thuật toán **Hardware-aware Parallel Scan** tối ưu trên SRAM của GPU.",
        "tags": "mamba,ssm,state-space-models,selective-mechanism,linear-attention"
    },
    {
        "slug": "llm-arch-17-mamba-vs-transformer-inference-complexity",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Cơ bản",
        "question": "Xét về độ phức tạp tính toán và bộ nhớ trong giai đoạn sinh tự hồi quy (Autoregressive Generation), kiến trúc Mamba (SSM) có ưu thế tuyệt đối nào so với kiến trúc Transformer tiêu chuẩn?",
        "options": [
            [
                "A",
                "Mamba duy trì một trạng thái ẩn có kích thước cố định $O(1)$ qua các bước thời gian, do đó chi phí tính toán và bộ nhớ cho mỗi token sinh ra là hằng số $O(1)$ không phụ thuộc vào độ dài ngữ cảnh trước đó, hoàn toàn không cần lưu trữ KV Cache mở rộng."
            ],
            [
                "B",
                "Mamba chỉ sinh được tối đa 100 token trước khi phải khởi động lại toàn bộ mạng."
            ],
            [
                "C",
                "Mamba có độ phức tạp bộ nhớ là $O(N^2)$ nhưng độ phức tạp thời gian là $O(\\log N)$."
            ],
            [
                "D",
                "Mamba bắt buộc phải nạp lại toàn bộ văn bản từ đầu vào tại mỗi bước sinh token."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**So sánh độ phức tạp Transformer vs Mamba khi sinh từ (Decoding):**\n- **Transformer:**\n  - Để tính điểm tương tác với toàn bộ quá khứ, Transformer phải lưu lại vector Key và Value của tất cả các token trước đó vào **KV Cache**.\n  - Bộ nhớ KV Cache tăng tuyến tính $O(N)$ theo độ dài văn bản.\n  - Chi phí tính toán để sinh token thứ $N$ tăng tuyến tính $O(N)$.\n  - Khi ngữ cảnh dài hàng chục nghìn token, KV Cache chiếm hàng chục GB bộ nhớ và làm chậm tốc độ sinh từ nghiêm trọng.\n- **Mamba (SSM):**\n  - Trong giai đoạn suy luận, Mamba chuyển sang dạng biểu diễn truy hồi (Recurrent mode):\n    $$h_t = \\bar{A}_t h_{t-1} + \\bar{B}_t x_t, \\quad y_t = C_t h_t$$\n  - Trạng thái $h_t$ có kích thước cố định (ví dụ $d_{\\text{state}} \\times d_{\\text{model}}$).\n  - Để sinh token mới, mô hình chỉ cần cập nhật trạng thái cố định này. Độ phức tạp tính toán là **$O(1)$** và bộ nhớ lưu trữ là **$O(1)$**, không bị phình to theo độ dài chuỗi, cho phép thông lượng sinh từ cực cao ngay cả ở độ dài hàng triệu token.",
        "tags": "mamba,transformer-comparison,kv-cache,complexity,inference-speed"
    },
    {
        "slug": "llm-arch-18-hybrid-architectures-jamba-zamba",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Các kiến trúc lai hiện đại như Jamba (AI21 Labs) hay Zamba kết hợp các khối Mamba (SSM), Transformer Attention và MoE. Động lực kiến trúc chính của việc lai ghép này là gì?",
        "options": [
            [
                "A",
                "Tận dụng ưu thế suy luận nhanh $O(1)$ và tiết kiệm bộ nhớ KV Cache của Mamba cho đa số các tầng, đồng thời duy trì một số tầng Attention then chốt để giải quyết triệt để điểm yếu của SSM thuần túy trong các tác vụ sao chép chính xác (In-context recall / Copying) và truy xuất thông tin chi tiết."
            ],
            [
                "B",
                "Tăng gấp đôi số lượng siêu tham số để ngăn chặn việc bị tấn công Prompt Injection."
            ],
            [
                "C",
                "Cho phép mô hình vừa chạy được trên GPU vừa chạy được trên chip vi điều khiển nhúng 8-bit."
            ],
            [
                "D",
                "Loại bỏ hoàn toàn giai đoạn Pre-training, chỉ cần huấn luyện Fine-tuning trong vài giờ."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Tại sao cần kiến trúc lai (Hybrid Mamba-Attention-MoE):**\n- **Hạn chế của SSM thuần túy:** Do nén toàn bộ lịch sử ngữ cảnh vào một trạng thái ẩn có dung lượng cố định $O(1)$, các mô hình SSM thuần túy (Mamba-1) thường gặp khó khăn trong các tác vụ đòi hỏi khả năng truy xuất chính xác từng ký tự từ khoảng cách xa (như bài toán 'Kim trong đống rơm' - Needle in a haystack, hoặc tác vụ sao chép nguyên văn Associative Recall).\n- **Ưu thế của Attention:** Attention duy trì kết nối trực tiếp không nén giữa mọi cặp token, do đó năng lực truy xuất dữ liệu chi tiết là hoàn hảo.\n- **Giải pháp lai ghép (ví dụ Jamba):**\n  - Thiết kế cấu trúc tỉ lệ (ví dụ: cứ 7 khối Mamba thì có 1 khối Transformer Attention).\n  - Kết hợp thêm các tầng MoE để tăng dung lượng tham số.\n  - **Kết quả:** Dung lượng KV Cache giảm tới 80-85% so với Transformer thuần túy, tốc độ xử lý ngữ cảnh dài cực nhanh, trong khi điểm số ở các benchmark truy xuất thông tin chính xác vẫn tương đương hoặc vượt trội Transformer.",
        "tags": "jamba,hybrid-architecture,mamba,attention,moe,in-context-recall"
    },
    {
        "slug": "llm-arch-19-mamba-2-state-space-duality",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Nâng cao",
        "question": "Công trình Mamba-2 (Dao & Gu, 2024) giới thiệu khuôn khổ Tính đối ngẫu Không gian Trạng thái (State Space Duality - SSD). Đóng góp lý thuyết quan trọng nhất của SSD là gì?",
        "options": [
            [
                "A",
                "Chứng minh toán học rằng các mô hình Không gian Trạng thái Chọn lọc (SSM) và cơ chế Attention Tuyến tính (Linear Attention) với mặt nạ bán tách rời thực chất là hai cách nhìn tương đương của cùng một cấu trúc toán học phép nhân ma trận có cấu trúc (structured masked matrix multiplication)."
            ],
            [
                "B",
                "Chứng minh rằng mô hình Transformer không thể giải được các bài toán thuộc lớp NP-đầy đủ."
            ],
            [
                "C",
                "Phát minh ra một dạng số thực dấu phẩy động mới thay thế cho chuẩn IEEE 754."
            ],
            [
                "D",
                "Chứng minh rằng mạng nơ-ron hồi quy RNN hoàn toàn tương đương với cây quyết định ngẫu nhiên (Random Forest)."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất lý thuyết của State Space Duality (SSD) trong Mamba-2:**\n- Trước Mamba-2, hai trường phái mô hình xử lý chuỗi nhanh là **Linear Attention** (tích vô hướng dùng kernel feature map) và **State Space Models (SSM)** được nghiên cứu độc lập với các công cụ toán học hoàn toàn khác nhau (đại số ma trận vs phương trình vi phân điều khiển học).\n- **SSD Framework:** Albert Gu và Tri Dao chứng minh rằng một lớp mô hình SSM có cấu trúc ma trận $A$ dạng scalar-times-identity thực chất tương đương 100% với một dạng biến thể của Linear Attention với ma trận quan hệ nhân quả bán tách rời (1-semiseparable matrix).\n- **Hệ quả thực tiễn mang tính cách mạng:**\n  - Cho phép biểu diễn thuật toán SSM dưới dạng các phép nhân ma trận khối (Matrix Multiplication).\n  - Nhờ đó, Mamba-2 có thể tận dụng trực tiếp các khối phần cứng **Tensor Core** siêu tốc trên GPU (vốn được tối ưu riêng cho phép nhân ma trận GEMM), giúp tốc độ huấn luyện của Mamba-2 nhanh hơn từ 2-8 lần so với thuật toán Scan chuyên dụng của Mamba-1.",
        "tags": "mamba-2,state-space-duality,ssd,linear-attention,structured-matrices"
    },
    {
        "slug": "llm-arch-20-rwkv-linear-attention-recurrent",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Kiến trúc RWKV (Receptance Weighted Key Value - Peng et al.) kết hợp ưu điểm của cả Transformer và RNN theo cơ chế nào?",
        "options": [
            [
                "A",
                "Huấn luyện song song như Transformer (nhờ công thức tương đương dạng tích chập thời gian với trọng số suy giảm hàm mũ theo thời gian), nhưng khi suy luận hoạt động như RNN với bộ nhớ trạng thái ẩn cố định không cần KV Cache."
            ],
            [
                "B",
                "Tự động chuyển đổi giữa ngôn ngữ tự nhiên và mã nhị phân sau mỗi tầng ẩn."
            ],
            [
                "C",
                "Sử dụng mạng nơ-ron tích chập 3D để quét văn bản theo không gian ba chiều."
            ],
            [
                "D",
                "Chỉ sử dụng 1 bit duy nhất để lưu trữ toàn bộ trạng thái ngữ cảnh."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Đặc trưng kiến trúc của RWKV:**\n- Tên gọi **RWKV** đại diện cho 4 vector chính:\n  - $R$ (Receptance): Đóng vai trò như cổng nhận thông tin (tương tự Gate trong LSTM).\n  - $W$ (Weight): Trọng số phân rã vị trí theo thời gian (Time-decay vector).\n  - $K$ (Key) & $V$ (Value): Tương tự Key và Value trong Attention.\n- **Tính hai mặt (Dual Mode):**\n  1. **Khi Huấn luyện (Time-parallel mode):** Do trọng số thời gian phân rã theo hàm mũ cố định $W$, phép tính Attention tuyến tính được biểu diễn thành phép tích chập 1D hoặc phân rã song song, cho phép tận dụng trọn vẹn sức mạnh xử lý song song của GPU như Transformer.\n  2. **Khi Suy luận (Time-sequential mode):** Mô hình tính toán bằng công thức truy hồi bậc một $O(1)$:\n     $$a_t = e^{-w} a_{t-1} + e^{k_t} v_t, \\quad b_t = e^{-w} b_{t-1} + e^{k_t}$$\n     Chỉ cần lưu hai vector trạng thái tích lũy $a_t$ và $b_t$, hoàn toàn không cần lưu lại lịch sử các token trước đó vào KV Cache.",
        "tags": "rwkv,linear-attention,rnn,recurrent-models,kv-cache-free"
    },
    {
        "slug": "llm-arch-21-prefill-vs-decoding-phase-bottleneck",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Trong vòng đời phục vụ (serving) một yêu cầu suy luận của mô hình ngôn ngữ lớn, hai giai đoạn Prefill (Prompt Processing) và Decoding (Token Generation) bị giới hạn bởi hai loại tài nguyên phần cứng hoàn toàn khác nhau như thế nào?",
        "options": [
            [
                "A",
                "Prefill bị giới hạn bởi Năng lực Tính toán (Compute-bound / FLOPs), trong khi Decoding bị giới hạn bởi Băng thông Bộ nhớ (Memory Bandwidth-bound / Memory IO)."
            ],
            [
                "B",
                "Prefill bị giới hạn bởi Băng thông Mạng Internet, còn Decoding bị giới hạn bởi Tốc độ Đĩa cứng SSD."
            ],
            [
                "C",
                "Prefill bị giới hạn bởi Bộ nhớ VRAM, còn Decoding hoàn toàn không tiêu tốn tài nguyên GPU."
            ],
            [
                "D",
                "Cả hai giai đoạn đều bị giới hạn duy nhất bởi số lượng lõi xử lý của CPU máy chủ."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất phân kỳ giữa Prefill và Decoding:**\n1. **Giai đoạn Prefill (Xử lý toàn bộ Prompt đầu vào):**\n   - Mô hình nhận vào toàn bộ chuỗi prompt gồm $N$ token cùng một lúc.\n   - Các phép nhân ma trận có kích thước lớn ($B \\times N \\times D$).\n   - Dữ liệu trọng số được nạp một lần vào GPU có thể tái sử dụng để tính toán cho toàn bộ $N$ token $\\to$ Tỷ lệ Arithmetic Intensity rất cao.\n   - Phần cứng hoạt động ở công suất tối đa của Tensor Cores $\\to$ **Compute-bound**.\n2. **Giai đoạn Decoding (Sinh từng token kế tiếp tự hồi quy):**\n   - Mỗi bước chỉ xử lý đúng $1$ token mới cho mỗi chuỗi trong batch.\n   - Kích thước vector kích hoạt là $1 \\times D$.\n   - Mô hình phải đọc **toàn bộ hàng chục tỷ tham số trọng số** và **toàn bộ KV Cache** từ bộ nhớ HBM vào chip chỉ để thực hiện một số lượng rất nhỏ phép tính cho 1 token $\\to$ Tỷ lệ Arithmetic Intensity cực kỳ thấp.\n   - Tensor Core phải liên tục chờ đợi dữ liệu nạp từ VRAM $\\to$ **Memory Bandwidth-bound**.",
        "tags": "llm-serving,prefill,decoding,compute-bound,memory-bandwidth,roofline-model"
    },
    {
        "slug": "llm-arch-22-pagedattention-vllm-memory-fragmentation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Thuật toán PagedAttention trong thư viện vLLM (Kwon et al., 2023) giải quyết vấn đề lãng phí bộ nhớ KV Cache trong các hệ thống phục vụ LLM bằng cách lấy cảm hứng từ nguyên lý nào của Hệ điều hành?",
        "options": [
            [
                "A",
                "Phân trang bộ nhớ ảo (Virtual Memory Paging): chia KV Cache thành các khối (blocks) có kích thước cố định và cho phép lưu trữ chúng ở các vùng nhớ vật lý không liên tục thông qua một bảng ánh xạ trang (block table)."
            ],
            [
                "B",
                "Hệ thống tập tin phân tán HDFS: lưu trữ KV Cache trên các máy chủ đám mây từ xa."
            ],
            [
                "C",
                "Thuật toán điều độ tiến trình Round-Robin: luân chuyển token giữa các lõi CPU."
            ],
            [
                "D",
                "Cơ chế dọn rác bộ nhớ tự động (Garbage Collection) dựa trên số lượng tham chiếu."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Vấn đề bộ nhớ KV Cache truyền thống và Giải pháp PagedAttention:**\n- **Vấn đề phân mảnh (Memory Fragmentation):** Trước vLLM, các hệ sinh thái serving (như HuggingFace) buộc phải cấp phát các mảng bộ nhớ vật lý liên tục (contiguous memory) cho KV Cache dựa trên độ dài tối đa mà một yêu cầu có thể đạt tới (ví dụ dự trù 2048 token).\n  - **Internal Fragmentation:** Yêu cầu chỉ sinh ra 200 token nhưng đã chiếm chỗ của 2048 token.\n  - **Reservation & Over-allocation:** Bộ nhớ bị chiếm giữ trước cho các token tương lai chưa sinh ra.\n  - Hậu quả: Lãng phí từ **60% đến 80% dung lượng VRAM**, hạn chế nghiêm trọng kích thước batch size có thể phục vụ đồng thời.\n- **Giải pháp PagedAttention (vLLM):**\n  - Lấy cảm hứng từ cơ chế Phân trang (Paging) và Bộ nhớ ảo (Virtual Memory) trong OS.\n  - KV Cache của mỗi chuỗi được chia thành các khối logic (KV Blocks, ví dụ 16 token/khối).\n  - Các khối này được ánh xạ vào các khối vật lý nằm rải rác bất kỳ đâu trong VRAM thông qua **Block Table**.\n  - Khi cần thêm token mới, hệ thống chỉ cấp phát đúng 1 block mới khi block cũ đầy.\n  - Lãng phí bộ nhớ giảm xuống **dưới 4%**, cho phép tăng kích thước batch size lên gấp 2-4 lần và tăng throughput phục vụ tương ứng.",
        "tags": "vllm,pagedattention,kv-cache,memory-paging,serving-optimization"
    },
    {
        "slug": "llm-arch-23-speculative-decoding-mathematical-guarantee",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Thuật toán Suy đoán Giải mã (Speculative Decoding - Leviathan et al., Chen et al.) sử dụng một mô hình nhỏ (Draft Model) để sinh trước $\\gamma$ token và dùng mô hình lớn (Target Model) để kiểm tra song song. Điều kiện toán học nào đảm bảo rằng phân phối đầu ra cuối cùng hoàn toàn KHÔNG bị suy giảm chất lượng so với việc chỉ dùng Target Model?",
        "options": [
            [
                "A",
                "Áp dụng cơ chế Lấy mẫu Chấp nhận/Bác bỏ có hiệu chỉnh (Modified Speculative Rejection Sampling): nếu token thứ $i$ bị bác bỏ với xác suất $1 - \\min(1, \\frac{P(x)}{Q(x)})$, mô hình sẽ lấy mẫu lại từ phân phối chuẩn hóa chênh lệch $\\max(0, P(x) - Q(x))$."
            ],
            [
                "B",
                "Chỉ chấp nhận các token mà Draft Model có độ tự tin xác suất lớn hơn 99.9%."
            ],
            [
                "C",
                "Bắt buộc Draft Model phải được huấn luyện bằng phương pháp chưng cất tri thức (Knowledge Distillation) từ Target Model."
            ],
            [
                "D",
                "Luôn luôn làm tròn xác suất của Target Model về 0 hoặc 1 bằng giải thuật tham lam Greedy Search."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bảo chứng phân phối toán học của Speculative Decoding:**\n- Mục tiêu của Speculative Decoding là tăng tốc sinh từ (sinh được $2-3$ token trên mỗi bước forward của Target Model) nhưng **tuyệt đối không làm thay đổi phân phối xác suất đầu ra** của Target Model (lossless speedup).\n- Gọi $Q(x)$ là phân phối xác suất sinh ra bởi Draft Model, $P(x)$ là phân phối xác suất tính toán bởi Target Model:\n  1. Với mỗi token dự đoán $x$ do Draft sinh ra, ta chấp nhận $x$ với xác suất:\n     $$\\alpha = \\min\\left(1, \\frac{P(x)}{Q(x)}\\right)$$\n  2. Nếu token $x$ bị bác bỏ (Reject), thuật toán lập tức dừng việc kiểm tra các token suy đoán tiếp theo trong batch, đồng thời lấy mẫu một token thay thế từ phân phối số dư chuẩn hóa:\n     $$P'(x) = \\frac{\\max(0, P(x) - Q(x))}{\\sum_x \\max(0, P(x) - Q(x))}$$\n- **Chứng minh lý thuyết:** Xác suất tổng hợp của token cuối cùng được sinh ra chính xác bằng $P(x)$ của Target Model. Do đó, Speculative Decoding hoàn toàn không làm biến dạng chất lượng văn bản, không làm tăng perplexity, và tương đương 100% với việc chạy riêng Target Model.",
        "tags": "speculative-decoding,draft-model,rejection-sampling,inference-acceleration,lossless"
    },
    {
        "slug": "llm-arch-24-continuous-batching-iteration-level",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Cơ bản",
        "question": "Kỹ thuật 'Continuous Batching' (hay Iteration-level Batching - Yu et al., 2022 trong Orca, TensorRT-LLM, vLLM) vượt trội hơn phương pháp Static Batching truyền thống ở điểm nào?",
        "options": [
            [
                "A",
                "Thay vì chờ toàn bộ các chuỗi trong một batch hoàn thành xong mới nhận batch mới, Continuous Batching điều độ ở cấp độ từng bước lặp (iteration): ngay khi một yêu cầu sinh xong token kết thúc (EOS), yêu cầu mới có thể lập tức thế chỗ vào batch ngay tại bước tính toán tiếp theo."
            ],
            [
                "B",
                "Tự động gộp tất cả các câu hỏi của người dùng thành một câu duy nhất để xử lý một lần."
            ],
            [
                "C",
                "Bỏ qua các bước tính toán Attention đối với các yêu cầu có độ dài ngắn hơn."
            ],
            [
                "D",
                "Bắt buộc mọi người dùng phải gửi câu hỏi có đúng cùng một số lượng ký tự."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Static Batching vs Continuous Batching:**\n- **Static Batching:** Khi gộp 4 yêu cầu vào 1 batch:\n  - Nếu Yêu cầu 1 chỉ cần sinh 10 token, nhưng Yêu cầu 4 cần sinh 500 token.\n  - Yêu cầu 1 hoàn thành sau 10 bước nhưng tài nguyên GPU vẫn bị giữ chỗ và chạy padding vô nghĩa suốt 490 bước tiếp theo để chờ Yêu cầu 4 kết thúc. Lãng phí tài nguyên tính toán GPU rất lớn.\n- **Continuous Batching (Iteration-level Scheduling):**\n  - Hệ thống không quản lý batch theo từng yêu cầu hoàn chỉnh mà quản lý theo từng bước lặp (iteration / step).\n  - Sau mỗi bước forward:\n    - Bất kỳ yêu cầu nào gặp token `[EOS]` sẽ được giải phóng ngay lập tức và trả kết quả về cho client.\n    - Một yêu cầu mới từ hàng đợi (queue) đang ở trạng thái prefill hoặc decoding sẽ được lập tức đưa vào thế chỗ trống trong batch.\n  - GPU luôn luôn hoạt động ở trạng thái đầy tải hữu ích, tăng thông lượng (throughput) của hệ thống lên từ 10x đến 20x.",
        "tags": "continuous-batching,iteration-level,llm-serving,throughput,vllm"
    },
    {
        "slug": "llm-arch-25-kv-cache-quantization-fp8-int4",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "difficulty": "Trung bình",
        "question": "Trong các hệ thống phục vụ ngữ cảnh siêu dài (ví dụ Llama-3 128K context), kỹ thuật Lượng tử hóa KV Cache (KV Cache Quantization từ FP16 xuống FP8 hoặc INT4) đóng vai trò quyết định vì lý do nào?",
        "options": [
            [
                "A",
                "Ở ngữ cảnh 128K, dung lượng bộ nhớ KV Cache của một phiên đơn lẻ có thể vượt quá dung lượng toàn bộ trọng số mô hình; lượng tử hóa KV Cache giảm 2-4 lần dung lượng bộ nhớ động này và tăng tốc độ đọc từ VRAM trong giai đoạn decoding."
            ],
            [
                "B",
                "Lượng tử hóa KV Cache giúp mô hình không cần dùng đến hàm Softmax."
            ],
            [
                "C",
                "Lượng tử hóa KV Cache làm giảm số lượng phép tính FLOPs của tầng nhúng từ vựng."
            ],
            [
                "D",
                "Lượng tử hóa KV Cache giúp chuyển đổi văn bản sang định dạng âm thanh tự động."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Áp lực bộ nhớ của KV Cache ở ngữ cảnh dài:**\n- Công thức tính dung lượng KV Cache cho 1 token:\n  $$\\text{Size} = 2 \\times L \\times H_{KV} \\times D_{head} \\times \\text{bytes\\_per\\_elem}$$\n- Với một mô hình 70B (ví dụ Llama-3-70B với 80 tầng, GQA $H_{KV} = 8$, $D_{head} = 128$):\n  - Định dạng FP16 (2 bytes): Mỗi token tốn $\\approx 320$ KB.\n  - Với 1 chuỗi dài **128,000 token**: Dung lượng KV Cache cho **chỉ một người dùng** là:\n    $$128,000 \\times 320 \\text{ KB} \\approx 41 \\text{ GB VRAM}!$$\n- Một chiếc GPU H100 80GB chỉ đủ chứa trọng số mô hình đã lượng tử hóa và đúng **MỘT** phiên hội thoại 128K nếu dùng FP16.\n- Bằng cách lượng tử hóa KV Cache sang **FP8 (1 byte)** hoặc **INT4 (0.5 byte)**:\n  - Dung lượng KV Cache giảm từ 41 GB xuống còn 20 GB (FP8) hoặc 10 GB (INT4).\n  - Tăng số lượng người dùng có thể phục vụ đồng thời lên gấp 2-4 lần.\n  - Giảm áp lực đọc dữ liệu từ HBM mỗi bước sinh, giúp tăng tốc độ tạo token (tokens/second) đáng kể.",
        "tags": "kv-cache,quantization,fp8,int4,long-context,vram-bottleneck"
    },
    {
        "slug": "llm-arch-26-dpo-vs-ppo-implicit-reward",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Phương pháp Căn chỉnh Trực tiếp theo Sở thích (Direct Preference Optimization - DPO, Rafailov et al., 2023) đã thay thế phần lớn quy trình RLHF-PPO truyền thống nhờ nền tảng toán học đột phá nào?",
        "options": [
            [
                "A",
                "DPO chứng minh rằng bài toán tối ưu hóa chính sách có phạt KL trong RLHF có nghiệm đóng giải tích (closed-form solution) liên kết hàm Reward với tỷ lệ log-likelihood của chính sách; từ đó biểu diễn trực tiếp hàm mất mát phân loại nhị phân trên cặp phản hồi (thích / không thích) mà không cần huấn luyện Reward Model tường minh hay thuật toán RL phức tạp."
            ],
            [
                "B",
                "DPO sử dụng mạng nơ-ron tích chập để phân loại cảm xúc văn bản trước khi đưa vào mô hình ngôn ngữ."
            ],
            [
                "C",
                "DPO loại bỏ hoàn toàn tập dữ liệu sở thích của con người và tự sinh ngẫu nhiên nhãn đúng sai."
            ],
            [
                "D",
                "DPO chuyển đổi mô hình ngôn ngữ thành bài toán hồi quy tuyến tính OLS thông thường."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nền tảng toán học của Direct Preference Optimization (DPO):**\n- Trong **RLHF-PPO truyền thống**, quy trình bao gồm 3 bước phức tạp và không ổn định:\n  1. Thu thập dữ liệu sở thích $(x, y_w, y_l)$ để huấn luyện một **Reward Model** $r_\\psi(x, y)$.\n  2. Sử dụng thuật toán học tăng cường PPO để tối ưu hóa chính sách $\\pi_\\theta$ sao cho cực đại hóa điểm thưởng, đồng thời chịu ràng buộc khoảng cách Kullback-Leibler (KL) so với mô hình gốc $\\pi_{\\text{ref}}$:\n     $$\\max_{\\pi_\\theta} \\mathbb{E}[r(x, y)] - \\beta D_{KL}(\\pi_\\theta \\parallel \\pi_{\\text{ref}})$$\n  3. Quá trình huấn luyện đòi hỏi duy trì cùng lúc 4 mô hình trong VRAM: Actor (Policy), Critic (Value), Reference Model, và Reward Model.\n- **Bước đột phá của DPO:**\n  - Bằng biến đổi toán học đại số trên bài toán tối ưu có ràng buộc, hàm thưởng tối ưu $r^*(x, y)$ có thể được biểu diễn chính xác qua tỷ lệ xác suất của chính sách:\n    $$r^*(x, y) = \\beta \\log \\frac{\\pi_\\theta(y|x)}{\\pi_{\\text{ref}}(y|x)} + \\beta \\log Z(x)$$\n  - Thay biểu thức này vào mô hình xác suất lựa chọn Bradley-Terry, hằng số phân vùng $Z(x)$ bị triệt tiêu hoàn toàn!\n  - Ta thu được một hàm mất mát dạng cross-entropy trực tiếp:\n    $$\\mathcal{L}_{\\text{DPO}}(\\pi_\\theta; \\pi_{\\text{ref}}) = -\\mathbb{E}_{(x, y_w, y_l)} \\left[ \\log \\sigma \\left( \\beta \\log \\frac{\\pi_\\theta(y_w|x)}{\\pi_{\\text{ref}}(y_w|x)} - \\beta \\log \\frac{\\pi_\\theta(y_l|x)}{\\pi_{\\text{ref}}(y_l|x)} \\right) \\right]$$\n  - **Kết quả:** Huấn luyện cực kỳ ổn định, nhanh chóng, chỉ cần dùng 2 mô hình (Policy và Reference), hoàn toàn không cần Reward Model hay vòng lặp tương tác RL.",
        "tags": "alignment,dpo,rlhf,ppo,bradley-terry,implicit-reward"
    },
    {
        "slug": "llm-arch-27-rlhf-kl-divergence-penalty-purpose",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Trong quy trình căn chỉnh RLHF (cả PPO lẫn DPO), tại sao việc duy trì số hạng phạt độ phân kỳ KL ($D_{KL}(\\pi_\\theta \\parallel \\pi_{\\text{ref}})$) giữa mô hình đang huấn luyện và mô hình tham chiếu gốc lại có ý nghĩa sống còn?",
        "options": [
            [
                "A",
                "Ngăn chặn hiện tượng 'Hack phần thưởng' (Reward Hacking / Reward Over-optimization), trong đó mô hình lợi dụng các lỗ hổng hoặc điểm yếu chưa hoàn hảo của Reward Model để sinh ra các chuỗi văn bản vô nghĩa hoặc lặp từ nhưng vẫn đạt điểm thưởng cao."
            ],
            [
                "B",
                "Ép mô hình phải sinh ra văn bản ngắn hơn để tiết kiệm số lượng token."
            ],
            [
                "C",
                "Đảm bảo ma trận trọng số của mô hình luôn có định thức bằng 1."
            ],
            [
                "D",
                "Ngăn cản mô hình trả lời bằng các ngôn ngữ khác ngoài tiếng Anh."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hiện tượng Reward Hacking và vai trò của KL Penalty:**\n- **Reward Model (RM)** chỉ là một hàm xấp xỉ thống kê hữu hạn được huấn luyện trên tập dữ liệu đánh giá của con người. RM chắc chắn chứa các vùng mù (blind spots) và không hoàn hảo.\n- Nếu không có số hạng phạt KL ($-\\beta D_{KL}$):\n  - Thuật toán tối ưu hóa (như PPO) sẽ tìm cách tối đa hóa điểm thưởng bằng mọi giá.\n  - Mô hình sẽ phát hiện ra các quy luật bề mặt mà RM cho điểm cao một cách bất hợp lý (ví dụ: lặp lại liên tục các từ cảm xúc tích cực, kéo dài câu văn bất tận, chèn các ký tự đặc biệt vô nghĩa).\n  - Mô hình bị 'trôi dạt' (policy drift) xa khỏi phân bố ngôn ngữ tự nhiên đã học trong giai đoạn SFT, dẫn tới việc văn bản mất đi tính mạch lạc và độ trôi chảy (hiện tượng Reward Hacking).\n- **KL Penalty** đóng vai trò như một chiếc dây neo (anchor), ép mô hình chỉ được phép tối ưu hóa phong cách và mức độ an toàn trong vùng lân cận của phân phối ngôn ngữ gốc $\\pi_{\\text{ref}}$.",
        "tags": "rlhf,reward-hacking,kl-penalty,alignment,policy-drift"
    },
    {
        "slug": "llm-arch-28-rlvr-verifiable-rewards-reasoning",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Các mô hình suy luận sâu thế hệ mới (như OpenAI o1, DeepSeek-R1) áp dụng kỹ thuật Reinforcement Learning with Verifiable Rewards (RLVR / Rule-based RL). Điểm khác biệt mấu chốt giữa RLVR và RLHF thông thường là gì?",
        "options": [
            [
                "A",
                "RLVR sử dụng các quy tắc kiểm tra tính đúng sai tuyệt đối có thể xác minh được (ví dụ: kết quả chạy mã code của trình thông dịch Python, đáp số số học của bài toán) làm tín hiệu thưởng nhị phân $0/1$, thay vì sử dụng một mạng nơ-ron Reward Model học theo cảm tính của con người."
            ],
            [
                "B",
                "RLVR không sử dụng bất kỳ thuật toán học tăng cường nào mà chỉ dùng Supervised Fine-Tuning thông thường."
            ],
            [
                "C",
                "RLVR chỉ áp dụng cho các tác vụ viết thơ và sáng tạo nghệ thuật tự do."
            ],
            [
                "D",
                "RLVR yêu cầu phải có một chuyên gia con người ngồi chấm điểm trực tiếp theo thời gian thực cho từng câu trả lời."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất của RLVR (Reinforcement Learning with Verifiable Rewards):**\n- Trong **RLHF truyền thống** cho các tác vụ trò chuyện (Chat/Assistance): Khái niệm 'tốt' hay 'hữu ích' mang tính chủ quan. Ta phải dùng Reward Model mô phỏng sở thích con người. Do RM có thể bị đánh lừa (Reward Hacking), việc áp dụng RL quy mô lớn cho lý luận logic thường bị giới hạn.\n- Trong **RLVR cho Reasoning (Toán học, Lập trình, Logic hình thức)**:\n  - Tính đúng sai là **khách quan và tuyệt đối** (Ground Truth Verifiable).\n  - Ví dụ trong lập trình: Viết code $\\to$ Chạy trên Sandbox Unit Tests $\\to$ Pass toàn bộ tests thì thưởng $R = 1$, Compile Error hoặc sai test thì thưởng $R = 0$.\n  - Trong giải toán: Trích xuất đáp số cuối cùng $\\to$ So sánh với đáp án chuẩn bằng công cụ đại số ký hiệu SymPy.\n- **Hiệu quả:**\n  - Không tồn tại hiện tượng Reward Hacking vì môi trường xác minh là bất khả xâm phạm.\n  - Cho phép mô hình chạy thuật toán RL thuần túy (như GRPO trong DeepSeek-R1) qua hàng trăm nghìn bước, tự động khám phá ra các chiến lược suy nghĩ sâu: tự sửa lỗi (self-correction), kiểm tra lại kết quả (reflection), và kéo dài chuỗi suy nghĩ (CoT) một cách tự nhiên.",
        "tags": "rlvr,deepseek-r1,o1,reasoning,verifiable-rewards,rule-based-rl"
    },
    {
        "slug": "llm-arch-29-kto-kahneman-tversky-optimization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Phương pháp Kahneman-Tversky Optimization (KTO - Ethayarajh et al., 2024) mang lại sự đơn giản hóa vượt bậc trong việc thu thập dữ liệu căn chỉnh so với DPO nhờ đặc điểm nào?",
        "options": [
            [
                "A",
                "KTO không đòi hỏi dữ liệu phải ở dạng cặp so sánh $(x, y_w, y_l)$ từ cùng một prompt, mà có thể học trực tiếp từ các mẫu dữ liệu đơn lẻ được gán nhãn nhị phân độc lập (chỉ cần biết câu trả lời này là 'tốt' hay 'xấu')."
            ],
            [
                "B",
                "KTO không cần dữ liệu văn bản mà chỉ học từ phản ứng ánh mắt của người dùng qua webcam."
            ],
            [
                "C",
                "KTO tự động dịch toàn bộ dữ liệu huấn luyện sang ngôn ngữ máy."
            ],
            [
                "D",
                "KTO chỉ áp dụng được khi mô hình có dưới 1 tỷ tham số."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Ưu thế đột phá của KTO trong thực tiễn:**\n- **Rào cản của DPO/RLHF:** Bắt buộc phải có dữ liệu dạng cặp (Paired Preferences): cùng một câu hỏi $x$, hệ thống phải sinh ra hai câu trả lời $y_1$ và $y_2$, sau đó con người (hoặc AI rater) phải so sánh xem câu nào tốt hơn ($y_w \\succ y_l$). Việc tạo và gán nhãn dữ liệu dạng cặp này rất đắt đỏ, phức tạp và bỏ phí nhiều dữ liệu thực tế.\n- **Nguyên lý KTO (Dựa trên Lý thuyết Triển vọng - Prospect Theory của Daniel Kahneman & Amos Tversky):**\n  - Con người không ra quyết định dựa trên hàm hữu dụng tuyệt đối mà dựa trên hàm giá trị so với một điểm tham chiếu (Reference Point), với đặc trưng 'Ác cảm mất mát' (Loss Aversion - nỗi đau mất mát lớn hơn niềm vui nhận được).\n  - KTO mô hình hóa trực tiếp hàm mất mát trên **từng câu trả lời đơn lẻ**: $(x, y)$ đi kèm nhãn nhị phân $\\text{is\\_desirable} \\in \\{\\text{True}, \\text{False}\\}$.\n  - Nhờ đó, bất kỳ tín hiệu người dùng thực tế nào (Upvote/Downvote trên web, câu trả lời bị hủy, phản hồi của khách hàng) đều có thể đưa thẳng vào huấn luyện căn chỉnh mà không cần ghép cặp.",
        "tags": "kto,alignment,prospect-theory,unpaired-data,dpo-alternative"
    },
    {
        "slug": "llm-arch-30-sft-vs-alignment-generalization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Cơ bản",
        "question": "Trong quy trình huấn luyện LLM tiêu chuẩn (Pre-training $\\to$ Supervised Fine-Tuning (SFT) $\\to$ Reinforcement Learning Alignment (RLHF/DPO)), giai đoạn SFT đóng vai trò bản chất gì?",
        "options": [
            [
                "A",
                "Dạy cho mô hình phong cách hội thoại (Format & Style) và cấu trúc phản hồi mong muốn (ví dụ nhập vai trợ lý, phân tích theo gạch đầu dòng), trong khi phần lớn tri thức thực tế đã được tích lũy từ giai đoạn Pre-training ('Học thuyết hời hợt' - Superficial Alignment Hypothesis)."
            ],
            [
                "B",
                "Cung cấp 95% lượng tri thức khoa học và toán học mới cho mô hình."
            ],
            [
                "C",
                "Nén kích thước tham số của mô hình xuống một nửa."
            ],
            [
                "D",
                "Loại bỏ hoàn toàn khả năng mô hình tự sinh code."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất của SFT và 'Superficial Alignment Hypothesis' (LIMA, Zhou et al., 2023):**\n- Nghiên cứu từ bài báo LIMA (Less Is More for Alignment) chứng minh rằng:\n  - Hầu như toàn bộ tri thức, kỹ năng ngôn ngữ, lý luận logic và thông tin sự thật đã được mô hình tiếp thu trong giai đoạn **Pre-training** trên hàng nghìn tỷ token.\n  - Giai đoạn **SFT (Supervised Fine-Tuning)** chỉ đóng vai trò là một lớp 'mặt nạ bề mặt' (superficial layer): dạy cho mô hình cách kích hoạt tri thức đó theo phong cách một trợ lý ảo lịch thiệp, tuân thủ định dạng câu hỏi-đáp (Question-Answer format), và biết cách từ chối các yêu cầu độc hại.\n- Chỉ cần một tập dữ liệu SFT chất lượng cực cao gồm 1,000 đến 10,000 mẫu chuẩn (thay vì hàng triệu mẫu kém chất lượng) là đủ để biến một mô hình nền tảng thành một trợ lý đàm thoại xuất sắc.",
        "tags": "sft,alignment,lima,superficial-alignment,post-training"
    },
    {
        "slug": "llm-arch-31-lora-intrinsic-rank-hypothesis",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "difficulty": "Trung bình",
        "question": "Kỹ thuật Thích ứng Hạng Thấp (Low-Rank Adaptation - LoRA, Hu et al., 2021) dựa trên giả thuyết lý thuyết nền tảng nào về sự biến thiên trọng số của mô hình trong quá trình thích ứng tác vụ chuyên biệt?",
        "options": [
            [
                "A",
                "Giả thuyết Hạng Nội tại (Intrinsic Rank Hypothesis): Ma trận biến thiên trọng số $\\Delta W$ trong quá trình thích ứng tác vụ có một 'chiều nội tại' (intrinsic dimension) rất thấp, do đó có thể phân rã chính xác thành tích của hai ma trận hạng thấp $\\Delta W = B \\times A$ với rank $r \\ll d$."
            ],
            [
                "B",
                "Giả thuyết cho rằng toàn bộ các trọng số của Transformer đều đối xứng qua đường chéo chính."
            ],
            [
                "C",
                "Giả thuyết rằng chỉ cần cập nhật các vector bias của tầng Softmax cuối cùng là đủ để mô hình học mọi tác vụ mới."
            ],
            [
                "D",
                "Giả thuyết cho rằng hàm mất mát luôn là một hàm lồi bậc hai trong không gian Euclidean."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Cơ sở lý thuyết của LoRA:**\n- Khi tinh chỉnh (fine-tuning) một mô hình khổng lồ (ví dụ ma trận $W_0 \\in \\mathbb{R}^{d \\times k}$ với $d, k = 4096$), việc cập nhật toàn bộ tham số đòi hỏi lưu trữ gradient và trạng thái tối ưu (optimizer states của AdamW tốn gấp 2 lần dung lượng mô hình) $\\to$ tốn hàng trăm GB VRAM.\n- Nghiên cứu của Aghajanyan et al. (2020) chỉ ra rằng: các mô hình ngôn ngữ lớn đã được tiền huấn luyện kỹ lưỡng có **chiều nội tại (intrinsic dimension)** cực kỳ nhỏ khi học tác vụ mới.\n- **LoRA** đóng băng hoàn toàn ma trận gốc $W_0$ và mô hình hóa phần biến thiên trọng số dưới dạng phân rã hạng thấp:\n  $$W = W_0 + \\Delta W = W_0 + \\frac{\\alpha}{r} (B \\times A)$$\n  với $A \\in \\mathbb{R}^{r \\times k}$ (khởi tạo Gauss ngẫu nhiên) và $B \\in \\mathbb{R}^{d \\times r}$ (khởi tạo bằng 0).\n- Với $r$ rất nhỏ (ví dụ $r = 8$ hoặc $16$), số lượng tham số cần học chỉ chiếm khoảng $0.01\\% - 0.1\\%$ tổng số tham số mô hình, giảm tới 75% dung lượng VRAM khi huấn luyện mà hiệu năng thực nghiệm vẫn tiệm cận Full Fine-Tuning.",
        "tags": "peft,lora,low-rank-adaptation,intrinsic-rank,fine-tuning"
    },
    {
        "slug": "llm-arch-32-qlora-nf4-double-quantization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "difficulty": "Nâng cao",
        "question": "Phương pháp QLoRA (Dettmers et al., 2023) cho phép tinh chỉnh một mô hình 70B trên chỉ một chiếc GPU phổ thông 48GB mà không làm giảm độ chính xác. Hai sáng kiến kỹ thuật cốt lõi tạo nên kỳ tích này của QLoRA là gì?",
        "options": [
            [
                "A",
                "Kiểu dữ liệu 4-bit NormalFloat (NF4) tối ưu về mặt lý thuyết thông tin cho trọng số có phân phối chuẩn, kết hợp kỹ thuật Lượng tử hóa Kép (Double Quantization) để nén chính các hằng số lượng tử hóa."
            ],
            [
                "B",
                "Loại bỏ hoàn toàn việc tính toán đạo hàm ngược bằng thuật toán di truyền ngẫu nhiên."
            ],
            [
                "C",
                "Chuyển toàn bộ dữ liệu huấn luyện sang dạng ảnh và dùng ResNet để huấn luyện."
            ],
            [
                "D",
                "Chỉ huấn luyện trên 10 token đầu tiên của mỗi đoạn văn bản."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hai kỹ thuật đột phá của QLoRA:**\n1. **Kiểu dữ liệu 4-bit NormalFloat (NF4):**\n   - Các trọng số của mô hình tiền huấn luyện luôn tuân theo phân phối chuẩn (Zero-mean Normal Distribution $\\mathcal{N}(0, \\sigma^2)$).\n   - Các kiểu lượng tử hóa số nguyên 4-bit thông thường (INT4) chia các khoảng giá trị đều nhau (Uniform quantization), dẫn đến việc mất mát thông tin rất lớn ở vùng mật độ xác suất cao gần 0.\n   - **NF4** xây dựng các mốc lượng tử hóa (quantiles) sao cho mỗi khoảng chứa số lượng điểm dữ liệu chính xác bằng nhau dựa trên hàm phân phối tích lũy của phân phối chuẩn. Đây là kiểu biểu diễn tối ưu thông tin lý thuyết (information-theoretically optimal) cho trọng số chuẩn.\n2. **Double Quantization (DQ):**\n   - Lượng tử hóa theo khối (block size = 64) đòi hỏi lưu một hằng số tỷ lệ (quantization constant FP32) cho mỗi khối, tốn khoảng 0.5 bit/tham số.\n   - QLoRA lượng tử hóa tiếp chính các hằng số tỷ lệ này sang 8-bit dạng FP8, tiết kiệm thêm 0.37 bit/tham số, tương đương tiết kiệm tới 3GB VRAM trên một mô hình 65B.",
        "tags": "qlora,peft,nf4,double-quantization,4bit,memory-optimization"
    },
    {
        "slug": "llm-arch-33-awq-activation-aware-quantization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "difficulty": "Nâng cao",
        "question": "Trong kỹ thuật Lượng tử hóa Hậu huấn luyện (Post-Training Quantization - PTQ), phương pháp AWQ (Activation-aware Weight Quantization - Lin et al., 2023) bảo vệ độ chính xác của mô hình ở mức 4-bit dựa trên quan sát quan trọng nào?",
        "options": [
            [
                "A",
                "Trọng số không quan trọng như nhau: chỉ có khoảng 1% kênh trọng số tương ứng với các giá trị kích hoạt (Activation) lớn là mang thông tin sống còn; AWQ bảo vệ 1% trọng số nổi bật này bằng cách tìm hệ số co dãn tối ưu cho từng kênh mà không cần lưu trữ trọng số ở độ chính xác hỗn hợp."
            ],
            [
                "B",
                "Toàn bộ các trọng số của mô hình đều có thể đưa về giá trị nhị phân 0 và 1 mà không làm thay đổi câu trả lời."
            ],
            [
                "C",
                "Hàm kích hoạt của mô hình luôn có thể xấp xỉ bằng hàm bước nhảy Heaviside."
            ],
            [
                "D",
                "Chỉ cần lượng tử hóa các tầng ở cuối mô hình, giữ nguyên các tầng ở đầu."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nguyên lý cốt lõi của AWQ (Activation-aware Weight Quantization):**\n- **Quan sát thực nghiệm:** Khi nén mô hình xuống 4-bit (W4A16), nếu lượng tử hóa đồng loạt tất cả các trọng số, perplexity của mô hình sẽ tăng vọt (mất trí nhớ). Tuy nhiên, các nhà nghiên cứu phát hiện ra rằng **không phải trọng số có độ lớn tuyệt đối cao là quan trọng**, mà chính là **các trọng số tương tác với các kênh kích hoạt có độ lớn cao (Salient Activation Channels)**. Các kênh này chỉ chiếm khoảng 0.5% - 1% tổng số kênh nhưng chi phối hoàn toàn đầu ra.\n- **Giải pháp của AWQ:**\n  - Thay vì giữ 1% trọng số đó ở định dạng FP16 (vì việc tính toán ma trận hỗn hợp mixed-precision trên phần cứng rất chậm và không tối ưu layout bộ nhớ).\n  - AWQ áp dụng một phép biến đổi co dãn toán học tương đương: nhân kênh kích hoạt với hệ số $s$ và chia cột ma trận trọng số tương ứng cho $s$:\n    $$Y = X W = (X \\cdot \\text{diag}(s)^{-1}) \\cdot (\\text{diag}(s) \\cdot W)$$\n  - Thuật toán tối ưu hóa tự động tìm vector $s$ sao cho sai số lượng tử hóa của các kênh nổi bật là nhỏ nhất, giúp mô hình W4A16 chạy nhanh trên Tensor Core nguyên khối mà chất lượng văn bản gần như không suy giảm so với bản gốc FP16.",
        "tags": "awq,quantization,ptq,4bit,tensor-core,salient-weights"
    },
    {
        "slug": "llm-arch-34-w8a8-smoothquant-outliers",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "difficulty": "Trung bình",
        "question": "Trong khi lượng tử hóa chỉ trọng số (Weight-only W4A16) chỉ tăng tốc suy luận khi bị nghẽn băng thông bộ nhớ ở batch size nhỏ, việc lượng tử hóa cả Trọng số lẫn Kích hoạt (W8A8) giúp tăng tốc tính toán Tensor Core cả ở batch size lớn. Trở ngại kỹ thuật lớn nhất khi lượng tử hóa Kích hoạt (Activation) là gì?",
        "options": [
            [
                "A",
                "Sự xuất hiện của các giá trị ngoại lai có độ lớn đột biến (Systematic Activation Outliers) ở một vài kênh ẩn cố định, khiến thang đo lượng tử hóa bị kéo dãn quá mức và phá hủy độ phân giải của 99% các giá trị kích hoạt bình thường còn lại."
            ],
            [
                "B",
                "Kích hoạt của mô hình luôn luôn nhận giá trị âm."
            ],
            [
                "C",
                "Bộ nhớ GPU không hỗ trợ kiểu số INT8."
            ],
            [
                "D",
                "Kích hoạt bị thay đổi ngẫu nhiên bởi thuật toán mã hóa bảo mật SSL."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hiện tượng Activation Outliers và Giải pháp SmoothQuant:**\n- Khi kích thước mô hình ngôn ngữ vượt qua ngưỡng 6.7B tham số, một hiện tượng toán học kỳ lạ xuất hiện: trong ma trận kích hoạt $X$, có một số chiều (features) xuất hiện các giá trị ngoại lai cực lớn (gấp 100 lần so với các giá trị trung bình).\n- Nếu lượng tử hóa $X$ sang INT8 bằng thang đo thông thường:\n  - Giá trị max bị chi phối bởi outlier $\\to$ bước nhảy lượng tử $\\Delta = X_{\\max} / 127$ trở nên quá lớn.\n  - Toàn bộ các giá trị kích hoạt bình thường khác (vốn nằm trong khoảng $[-1, 1]$) bị làm tròn về cùng một giá trị 0 hoặc 1, dẫn đến việc mô hình mất hoàn toàn năng lực xử lý.\n- **SmoothQuant (Xiao et al., 2023):** Giải quyết bằng cách nhận thấy trọng số $W$ lại rất 'mịn' và dễ lượng tử hóa. SmoothQuant 'chuyển độ khó' từ kích hoạt sang trọng số bằng cách chia kích hoạt cho một hệ số di chuyển $\\mathbf{s}$ và nhân bù vào trọng số $W$, làm phẳng các outlier của kích hoạt để cả $X$ và $W$ đều có thể lượng tử hóa INT8 an toàn.",
        "tags": "quantization,w8a8,smoothquant,activation-outliers,int8,inference"
    },
    {
        "slug": "llm-arch-35-gptq-second-order-taylor-optimal-brain-surgeon",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "difficulty": "Nâng cao",
        "question": "Thuật toán lượng tử hóa GPTQ (Frantar et al., 2022) có khả năng nén các mô hình hàng trăm tỷ tham số xuống 3-bit/4-bit chỉ trong vài giờ. Nguyên lý toán học bậc hai mà GPTQ sử dụng để bù trừ sai số khi làm tròn từng trọng số là gì?",
        "options": [
            [
                "A",
                "Dựa trên khai triển Taylor bậc hai của hàm mục tiêu bình phương tối thiểu và nghịch đảo ma trận Hessian (nguyên lý Optimal Brain Surgeon): khi một trọng số bị làm tròn sang mức lượng tử, sai số làm tròn lập tức được bù trừ vào các trọng số còn lại chưa lượng tử hóa nằm cùng hàng."
            ],
            [
                "B",
                "Chạy thuật toán Gradient Descent với 100 epoch trên toàn bộ tập dữ liệu ImageNet."
            ],
            [
                "C",
                "Áp dụng phương pháp phân rã kỳ dị SVD và cắt bỏ toàn bộ các giá trị riêng âm."
            ],
            [
                "D",
                "Lấy đạo hàm bậc ba của hàm mất mát để dự đoán hướng dịch chuyển của vector trọng số."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Cơ sở toán học của GPTQ (Generalized Post-Training Quantization):**\n- Bài toán đặt ra: Tìm ma trận lượng tử $\\hat{W}$ sao cho sai số đầu ra trên tập dữ liệu hiệu chuẩn $X$ là nhỏ nhất:\n  $$\\min_{\\hat{W}} \\| W X - \\hat{W} X \\|_F^2$$\n- Bằng khai triển Taylor bậc hai, ma trận Hessian của bài toán này chính là $H = 2 X X^T$.\n- Kế thừa tư tưởng **Optimal Brain Surgeon (OBS)**: Khi ta buộc phải làm tròn trọng số $w_q$ sang giá trị lượng tử $\\hat{w}_q$, nó tạo ra một sai số $(w_q - \\hat{w}_q)$. Để giảm thiểu tác động của sai số này lên đầu ra tổng thể, vector biến thiên bù trừ tối ưu cần cộng vào các trọng số chưa làm tròn còn lại trong hàng là:\n  $$\\Delta w = - \\frac{w_q - \\hat{w}_q}{[H^{-1}]_{qq}} \\cdot H^{-1}_{:, q}$$\n- **Đột phá của GPTQ:** Cải tiến công thức OBS bằng thuật toán nghịch đảo ma trận Cholesky theo khối (Block-based update) và kỹ thuật Lazy Batch Updates, cho phép xử lý ma trận kích thước khổng lồ với độ ổn định số học cao, nén mô hình 175B tham số chỉ trong 4 giờ GPU.",
        "tags": "gptq,ptq,optimal-brain-surgeon,hessian,quantization,second-order"
    },
    {
        "slug": "llm-arch-36-test-time-compute-scaling-laws",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Sự xuất hiện của các mô hình lý luận suy luận thế hệ mới (Reasoning Models như OpenAI o1, DeepSeek-R1) đánh dấu sự dịch chuyển từ định luật mở rộng quy mô huấn luyện (Pre-training Scaling Laws) sang định luật mở rộng tính toán lúc suy luận (Test-time Compute Scaling Laws). Bản chất của định luật mới này là gì?",
        "options": [
            [
                "A",
                "Độ chính xác và năng lực giải quyết các bài toán phức tạp tỷ lệ thuận theo hàm mũ với lượng tài nguyên tính toán (số lượng token suy nghĩ CoT, số nhánh tìm kiếm, số lần thử lại) được mô hình sử dụng trong lúc suy luận, cho phép một mô hình kích thước vừa phải vượt qua các mô hình khổng lồ nếu được cấp đủ thời gian suy nghĩ."
            ],
            [
                "B",
                "Mô hình càng suy nghĩ lâu thì câu trả lời càng ngắn đi."
            ],
            [
                "C",
                "Chi phí tính toán khi suy luận hoàn toàn bằng 0 nhờ các thuật toán nén đồ thị tri thức."
            ],
            [
                "D",
                "Chỉ cần tăng kích thước batch size lúc suy luận là mô hình sẽ tự động giải được các bài toán Olympic."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Định luật mở rộng tính toán lúc suy luận (Test-time Compute Scaling):**\n- **Giới hạn của kỷ nguyên Pre-training Scaling:** Trong nhiều năm, cách duy nhất để tăng thông minh của AI là nạp thêm dữ liệu và tăng số tham số mô hình (Pre-training compute). Tuy nhiên, nhân loại đang đối mặt với nguy cơ cạn kiệt dữ liệu văn bản chất lượng cao và chi phí cụm máy chủ huấn luyện tăng theo cấp số nhân.\n- **Kỷ nguyên mới - Test-time Compute (System 2 Thinking):**\n  - Tương tự như con người: khi gặp một câu hỏi chào hỏi đơn giản, ta trả lời ngay (System 1); nhưng khi gặp bài toán chứng minh IMO, ta phải nháp, thử sai, lùi lại và suy nghĩ trong nhiều giờ (System 2).\n  - Các công trình nghiên cứu (Snell et al., 2024; OpenAI o1; DeepSeek-R1) chứng minh rằng: **Hiệu năng giải quyết bài toán phức tạp tăng một cách mượt mà theo lượng compute được cấp trong quá trình suy luận** (thông qua chuỗi suy nghĩ dài dặc Long CoT, tìm kiếm Beam Search, lấy mẫu đa dạng Best-of-N, hoặc MCTS).\n  - Một mô hình 7B hoặc 8B nếu được cấp quyền sinh 10,000 token suy nghĩ có thể đánh bại một mô hình 70B hoặc 405B chỉ được phép sinh trực tiếp câu trả lời.",
        "tags": "test-time-compute,scaling-laws,reasoning-models,system-2,o1,deepseek-r1"
    },
    {
        "slug": "llm-arch-37-process-vs-outcome-reward-models",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Trong việc huấn luyện các mô hình giải toán và lý luận logic, mô hình Process Reward Model (PRM - Lightman et al., 2023) ưu việt hơn mô hình Outcome Reward Model (ORM) truyền thống ở điểm nào?",
        "options": [
            [
                "A",
                "PRM chấm điểm và cung cấp phản hồi đánh giá tính đúng đắn cho TỪNG BƯỚC SUY LUẬN riêng biệt trong chuỗi lời giải, trong khi ORM chỉ chấm điểm duy nhất kết quả cuối cùng; giúp loại bỏ hiện tượng lập luận sai nhưng vô tình ra đáp số đúng và hỗ trợ tìm kiếm theo cây giải thuật (MCTS)."
            ],
            [
                "B",
                "PRM không cần bất kỳ nhãn dữ liệu nào từ con người."
            ],
            [
                "C",
                "PRM có kích thước nhỏ hơn ORM 1000 lần."
            ],
            [
                "D",
                "PRM tự động chuyển đổi bài toán số học thành bài toán hình học không gian."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**So sánh PRM (Process Supervision) vs ORM (Outcome Supervision):**\n- **Outcome Reward Model (ORM):** Chỉ nhận vào toàn bộ câu trả lời và đưa ra một điểm số tổng kết xem kết quả cuối cùng đúng hay sai.\n  - *Nhược điểm nghiêm trọng:* Mô hình ngôn ngữ có thể đưa ra một chuỗi lập luận chứa đầy lỗi logic ngớ ngẩn (hallucination) nhưng ở bước cuối cùng lại đoán mò ra đúng đáp án. ORM sẽ thưởng cho hành vi sai trái này (false positive reward), củng cố thói quen ngụy biện của mô hình.\n- **Process Reward Model (PRM):**\n  - Đánh giá từng bước lập luận: $Step_1 \\to \\text{Đúng (+1)}$, $Step_2 \\to \\text{Đúng (+1)}$, $Step_3 \\to \\text{Sai (-1)}$.\n  - Cho phép xác định chính xác vị trí bước ngoặt mà mô hình bắt đầu mắc sai lầm.\n  - Là thành phần tối quan trọng để tích hợp với các thuật toán tìm kiếm không gian lời giải như **Monte Carlo Tree Search (MCTS)** hay **Tree of Thoughts**: hệ thống có thể lập tức tỉa bỏ (prune) các nhánh suy nghĩ có bước sai lầm mà không cần chờ chạy đến cuối lời giải.",
        "tags": "prm,orm,process-supervision,reasoning,mcts,math-olympiad"
    },
    {
        "slug": "llm-arch-38-mcts-tree-of-thoughts-reasoning",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Khi áp dụng thuật toán Tìm kiếm Cây Monte Carlo (Monte Carlo Tree Search - MCTS) kết hợp với LLM để giải quyết các bài toán Olympic, một 'trạng thái' (state) và một 'hành động' (action) trong không gian tìm kiếm cây thường được định nghĩa như thế nào?",
        "options": [
            [
                "A",
                "Mỗi nút trạng thái là một chuỗi các bước suy luận đã tạo ra tính đến thời điểm hiện tại; mỗi hành động là việc sinh ra một bước suy luận tiếp theo (thought/step) khả dĩ được đề xuất bởi LLM."
            ],
            [
                "B",
                "Mỗi nút trạng thái là một từ đơn; mỗi hành động là việc tra từ điển đồng nghĩa."
            ],
            [
                "C",
                "Mỗi nút trạng thái là một ma trận trọng số của GPU; mỗi hành động là việc đổi GPU khác."
            ],
            [
                "D",
                "Mỗi nút trạng thái là địa chỉ IP của máy chủ; mỗi hành động là một gói tin HTTP."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Mô hình hóa MCTS trên không gian suy luận ngôn ngữ (Tree of Thoughts):**\n- Trong cờ vây (AlphaGo), trạng thái là cấu hình bàn cờ, hành động là đặt một quân cờ.\n- Khi áp dụng cho bài toán lý luận của LLM:\n  - **Trạng thái $s_t$ (State):** Đề bài kết hợp với chuỗi các bước suy nghĩ đã hoàn thành: $[q, \\text{step}_1, \\text{step}_2, \\dots, \\text{step}_t]$.\n  - **Hành động $a_t$ (Action):** Việc mô hình ngôn ngữ đề xuất ra một bước lập luận tiếp theo $\\text{step}_{t+1}$. Từ một trạng thái, LLM có thể sinh ra $k$ ứng viên hành động khác nhau (phân nhánh).\n  - **Đánh giá giá trị (Value / Rollout):** Sử dụng Process Reward Model (PRM) hoặc mô phỏng sinh tự hồi quy đến khi kết thúc để đánh giá tiềm năng dẫn tới lời giải đúng của nhánh cây đó.\n  - **Cơ chế Backpropagation & Selection (UCB):** Thuật toán tự động cân bằng giữa việc khai thác (Exploitation) nhánh có điểm số cao và khám phá (Exploration) các nhánh suy luận tiềm năng mới, cho phép mô hình tự động 'quay lui' (backtrack) khi phát hiện ngõ cụt.",
        "tags": "mcts,tree-of-thoughts,reasoning,alphago-for-reasoning,search"
    },
    {
        "slug": "llm-arch-39-chain-of-thought-working-memory-token",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Cơ bản",
        "question": "Về mặt nguyên lý tính toán của mạng nơ-ron Transformer, tại sao kỹ thuật kích thích tư duy từng bước (Chain-of-Thought - CoT, Wei et al., 2022) lại giúp mô hình giải được các bài toán mà việc hỏi đáp trực tiếp (Direct Answering) hoàn toàn thất bại?",
        "options": [
            [
                "A",
                "Mỗi token sinh ra trong chuỗi CoT đóng vai trò như một ô nhớ nháp trung gian (working memory / scratchpad) và cung cấp thêm các lượt tính toán Forward pass mới; việc giải bài toán phức tạp được phân rã thành một chuỗi các phép biến đổi tuyến tính cục bộ đơn giản hơn."
            ],
            [
                "B",
                "Việc viết CoT kích hoạt các tầng ẩn vốn bị tắt trong chế độ trả lời trực tiếp."
            ],
            [
                "C",
                "CoT làm giảm nhiệt độ Temperature của hàm Softmax về 0 tuyệt đối."
            ],
            [
                "D",
                "CoT giúp mô hình truy cập trực tiếp vào cơ sở dữ liệu Wikipedia trong thời gian thực."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất tính toán của Chain-of-Thought (CoT):**\n- Một mô hình Transformer có độ sâu cố định (ví dụ $L = 32$ tầng). Nếu ép mô hình trả lời trực tiếp từ câu hỏi sang đáp số trong 1 token duy nhất ($Q \\to A$), toàn bộ khối lượng tính toán của bài toán bị giới hạn trong đúng $L$ lần nhân ma trận của duy nhất 1 lượt Forward pass. Với các bài toán đòi hỏi $K$ bước suy diễn tuần tự, số lượng phép tính của 1 lượt forward không đủ sức chứa về mặt lý thuyết mạch tính toán (circuit complexity).\n- Khi sử dụng **Chain-of-Thought**:\n  - Mỗi khi mô hình sinh ra một token trung gian (ví dụ: 'Bước 1: Ta có $x = 5$...'), token này được ghi vào ngữ cảnh và thực hiện một lượt Forward pass mới.\n  - Các token trung gian này hoạt động như **vở nháp (working memory / external tape của máy Turing)**.\n  - Bài toán phức tạp được phân rã thành hàng chục bước suy luận nhỏ, mỗi bước chỉ cần một lượng tính toán vừa phải trong phạm vi năng lực của $L$ tầng mạng.",
        "tags": "cot,chain-of-thought,computational-depth,working-memory,transformer-capacity"
    },
    {
        "slug": "llm-arch-40-deepseek-r1-zero-pure-rl-emergence",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Công trình DeepSeek-R1-Zero tạo nên chấn động giới khoa học khi chứng minh điều gì về sự xuất hiện của năng lực suy luận sâu (Reasoning capability) mà KHÔNG cần dữ liệu Supervised Fine-Tuning (SFT) của con người?",
        "options": [
            [
                "A",
                "Chỉ cần áp dụng thuật toán Học tăng cường quy mô lớn (Large-scale RL) dựa trên phần thưởng quy tắc xác minh trực tiếp trên mô hình nền tảng gốc, các hành vi suy luận tinh vi của con người (như tự kiểm tra, tự sửa lỗi, tự độc thoại kiểm chứng 'Aha moment') tự động tự phát xuất hiện (emerge) một cách tự nhiên."
            ],
            [
                "B",
                "Chứng minh rằng mạng nơ-ron không cần học từ dữ liệu mà có thể tự nạp kiến thức từ từ trường Trái Đất."
            ],
            [
                "C",
                "Chứng minh rằng mô hình 1B tham số có thể ghi nhớ toàn bộ Internet mà không cần bộ nhớ."
            ],
            [
                "D",
                "Chứng minh rằng thuật toán Backpropagation hoàn toàn sai về mặt toán học."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Ý nghĩa mang tính bước ngoặt của DeepSeek-R1-Zero:**\n- Trước đây, quan niệm phổ biến cho rằng để một AI biết suy nghĩ từng bước (CoT), con người bắt buộc phải tự tay viết hàng trăm nghìn mẫu dữ liệu giải thích tỉ mỉ từng bước để huấn luyện SFT (human demonstration).\n- **Thử nghiệm DeepSeek-R1-Zero:**\n  - Nhóm nghiên cứu lấy mô hình Base nguyên bản (chưa qua bất kỳ bước SFT hội thoại hay reasoning nào).\n  - Áp dụng thuật toán học tăng cường trực tiếp (dùng thuật toán Group Relative Policy Optimization - GRPO) với tín hiệu thưởng duy nhất là tính đúng sai của đáp án toán và compiler code.\n- **Hiện tượng bộc phát (Emergence):**\n  - Sau hàng chục nghìn bước lặp, độ dài chuỗi suy nghĩ tự động tăng vọt từ vài chục token lên hàng nghìn token.\n  - Mô hình tự động học được cách phân bổ thời gian suy nghĩ, tự đặt câu hỏi nghi vấn, tự phát hiện lỗi sai ở bước trước và quay đầu làm lại (khoảnh khắc 'Aha moment').\n  - Đây là bằng chứng thực nghiệm thép khẳng định rằng: **Khả năng tư duy logic sâu sắc có thể tự nảy sinh từ các quy luật khuyến khích đúng đắn thông qua học tăng cường thuần túy.**",
        "tags": "deepseek-r1,deepseek-r1-zero,reinforcement-learning,emergence,reasoning"
    },
    {
        "slug": "llm-arch-41-chinchilla-scaling-law-optimal-ratio",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Định luật Mở rộng Quy mô Chinchilla (Chinchilla Scaling Laws - Hoffmann et al., DeepMind 2022) đã sửa đổi nhận định sai lầm của Kaplan et al. (2020) về tỷ lệ tối ưu hóa tài nguyên tính toán giữa số tham số mô hình ($N$) và số lượng token huấn luyện ($D$) như thế nào?",
        "options": [
            [
                "A",
                "Với một ngân sách tính toán (FLOPs) cố định, số lượng tham số $N$ và số lượng token dữ liệu $D$ cần được mở rộng theo tỷ lệ đồng đều 1:1 ($N$ và $D$ cùng tăng gấp đôi); dẫn tới tỷ lệ tối ưu là khoảng 20 token trên mỗi tham số ($D \\approx 20N$)."
            ],
            [
                "B",
                "Cần tăng số lượng tham số $N$ nhanh gấp 10 lần so với số lượng token dữ liệu $D$."
            ],
            [
                "C",
                "Số lượng token dữ liệu chỉ cần cố định ở mức 10 tỷ token, phần còn lại dành toàn bộ cho việc tăng kích thước mô hình."
            ],
            [
                "D",
                "Không cần quan tâm tới kích thước dữ liệu vì chỉ cần huấn luyện lặp đi lặp lại 1 cuốn sách duy nhất."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Nội dung Định luật Chinchilla Scaling Law:**\n- **Sai lầm của Kaplan et al. (2020):** Nghiên cứu ban đầu của OpenAI cho rằng kích thước mô hình ($N$) đóng vai trò quan trọng hơn nhiều so với kích thước dữ liệu ($D$). Điều này dẫn tới việc ra đời của các mô hình khổng lồ nhưng bị 'bỏ đói' dữ liệu (severely undertrained), ví dụ như GPT-3 (175B tham số chỉ được huấn luyện trên 300B token, tỷ lệ chỉ đạt $\\approx 1.7$ token/tham số) hay Gopher (280B tham số trên 300B token).\n- **Phát hiện của DeepMind (Hoffmann et al., 2022):**\n  - Bằng việc huấn luyện hơn 400 mô hình với các ngân sách tính toán khác nhau, nhóm chứng minh rằng hàm mất mát tối ưu đạt được khi $N$ và $D$ được tăng **đồng bậc**:\n    $$N \\propto C^{a}, \\quad D \\propto C^{b} \\quad \\text{với } a \\approx 0.5, b \\approx 0.5$$\n  - Tỷ lệ tối ưu xấp xỉ là **$D \\approx 20 \\times N$** (20 token cho mỗi tham số).\n  - Để minh chứng, DeepMind tạo ra mô hình **Chinchilla-70B** huấn luyện trên 1.4T token (đúng tỷ lệ $20\\times$). Chinchilla-70B đánh bại hoàn toàn Gopher-280B và GPT-3-175B trên mọi phương diện, dù kích thước chỉ bằng 1/4 và chi phí suy luận rẻ hơn gấp 4 lần.",
        "tags": "chinchilla,scaling-laws,pretraining,compute-optimal,kaplan,flops"
    },
    {
        "slug": "llm-arch-42-inference-optimal-over-training",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Tại sao các mô hình hiện đại như Llama-3-8B (huấn luyện trên 15 nghìn tỷ token $\\approx 1875$ token/tham số) lại vi phạm hoàn toàn tỷ lệ Chinchilla tối ưu ($20N$) bằng cách huấn luyện vượt ngưỡng (Over-training) hàng trăm lần?",
        "options": [
            [
                "A",
                "Mục tiêu chuyển từ 'Tối ưu hóa chi phí huấn luyện' (Compute-optimal Training) sang 'Tối ưu hóa chi phí suy luận lâu dài' (Inference-optimal): chấp nhận chi phí huấn luyện đắt đỏ ban đầu để thu được một mô hình nhỏ gọn có trí thông minh vượt trội, giúp phục vụ hàng triệu người dùng với chi phí VRAM và độ trễ cực thấp."
            ],
            [
                "B",
                "Do các kỹ sư quên tắt cụm máy tính GPU nên quá trình huấn luyện bị chạy thừa thời gian."
            ],
            [
                "C",
                "Do mô hình bị hiện tượng Underfitting nên bắt buộc phải nạp thêm dữ liệu để đạt điểm dừng."
            ],
            [
                "D",
                "Do thuật toán tối ưu hóa AdamW bắt buộc phải chạy đủ 15 nghìn tỷ bước thì mới hội tụ."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Chiến lược Inference-optimal Over-training:**\n- Định luật Chinchilla chỉ trả lời câu hỏi: *'Nếu tôi chỉ có một ngân sách $C$ FLOPs duy nhất cho vòng đời huấn luyện, làm sao để tạo ra mô hình có loss thấp nhất?'*\n- Tuy nhiên, trong mô hình kinh doanh thực tế của thế giới AI:\n  - Chi phí huấn luyện chỉ trả **MỘT LẦN** (ví dụ vài triệu USD).\n  - Chi phí suy luận (Inference Serving) phải trả **LIÊN TỤC HÀNG NGÀY** khi hàng triệu người dùng gửi câu hỏi.\n- Nếu tạo ra một mô hình 70B theo đúng chuẩn Chinchilla, mỗi lần người dùng hỏi đều phải chạy một mô hình 70B đắt đỏ.\n- Ngược lại, nếu nén tối đa kiến thức của 15 nghìn tỷ token vào một mô hình **8B** (bằng cách Over-training vượt xa điểm bão hòa Chinchilla):\n  - Mô hình 8B đạt năng lực tương đương một mô hình 70B cũ.\n  - Triển khai được trên 1 chiếc GPU đơn lẻ hoặc điện thoại di động.\n  - Chi phí phục vụ suy luận toàn cầu giảm đi hàng chục lần.",
        "tags": "llama-3,over-training,inference-optimal,chinchilla,serving-economics"
    },
    {
        "slug": "llm-arch-43-synthetic-data-model-collapse-curriculum",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "Việc sử dụng Dữ liệu Tổng hợp (Synthetic Data do chính AI sinh ra) để huấn luyện các thế hệ mô hình ngôn ngữ tiếp theo đối mặt với rủi ro lý thuyết nghiêm trọng nào được gọi là 'Sụp đổ Mô hình' (Model Collapse - Shumailov et al., Nature 2024)?",
        "options": [
            [
                "A",
                "Hiện tượng thoái hóa phân phối: khi mô hình thế hệ sau liên tục học từ dữ liệu của thế hệ trước, các thông tin hiếm ở phần đuôi phân phối (unlikely/tail events) dần dần biến mất, khiến không gian xác suất bị co cụm lại, mất đi tính đa dạng và cuối cùng mô hình chỉ phát sinh ra các chuỗi vô nghĩa."
            ],
            [
                "B",
                "Các file dữ liệu tổng hợp tự động xóa các file dữ liệu thật trên ổ cứng máy chủ."
            ],
            [
                "C",
                "Mô hình bị quá nhiệt GPU do dữ liệu tổng hợp có mật độ bit cao hơn dữ liệu thật."
            ],
            [
                "D",
                "Hàm kích hoạt của mô hình tự động chuyển sang số phức khi đọc dữ liệu tổng hợp."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Hiện tượng Model Collapse và cách phòng tránh:**\n- **Bản chất của Model Collapse (Nature 2024):**\n  - Mô hình ngôn ngữ sinh văn bản bằng cách lấy mẫu từ phân phối $P_\\theta(x)$. Các thông tin kỳ dị, hiếm gặp, các góc nhìn thiểu số ở vùng đuôi phân phối (tails of the distribution) có xác suất rất thấp nên hiếm khi được AI sinh ra.\n  - Khi thế hệ AI thứ $n+1$ huấn luyện trên dữ liệu của thế hệ $n$, vùng đuôi này bị cắt bỏ.\n  - Qua nhiều thế hệ đệ quy (Recursive Training on Synthetic Data), phương sai của phân phối thu hẹp dần (variance collapse), thông tin suy giảm nghiêm trọng, dẫn đến việc mô hình biến chất hoàn toàn (Late Model Collapse).\n- **Cách khắc phục trong các mô hình đỉnh cao (Cosmopedia, Phi-3, Llama-3):**\n  1. Luôn giữ một tỷ lệ dữ liệu gốc của con người (Anchor Human Data) để bảo toàn phần đuôi phân phối.\n  2. Sử dụng bộ lọc chất lượng cực kỳ khắt khe (Quality Filtering, Deduplication, Verifiable Verification như chạy code Python) thay vì thu thập dữ liệu tổng hợp bừa bãi.",
        "tags": "synthetic-data,model-collapse,data-quality,pretraining,nature-paper"
    },
    {
        "slug": "llm-arch-44-data-deduplication-memorization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Trong quy trình tiền xử lý dữ liệu tiền huấn luyện hàng chục nghìn tỷ token (Pre-training Data Curation), kỹ thuật Lọc trùng lặp dữ liệu (Deduplication - ví dụ MinHash LSH, Exact Substring Deduplication) mang lại lợi ích quan trọng nhất nào?",
        "options": [
            [
                "A",
                "Giảm đáng kể hiện tượng học vẹt ghi nhớ nguyên văn (Verbatim Memorization / Copyright Infringement), ngăn ngừa rò rỉ dữ liệu cá nhân (PII), đồng thời tăng tốc độ hội tụ của mô hình và tránh lãng phí FLOPs vào việc học lặp lại các đoạn văn bản rác trên web."
            ],
            [
                "B",
                "Tăng gấp đôi kích thước từ vựng của Tokenizer."
            ],
            [
                "C",
                "Tự động dịch toàn bộ các trang web bị trùng sang tiếng Latin."
            ],
            [
                "D",
                "Đảm bảo mọi văn bản đều có đúng độ dài 2048 ký tự."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Tầm quan trọng của Data Deduplication (Lee et al., 2021):**\n- Trên mạng Internet (Common Crawl), có vô số văn bản bị copy-paste hàng triệu lần (thông báo bản quyền, điều khoản dịch vụ, spam SEO, menu điều hướng web...).\n- Nếu không lọc trùng lặp:\n  1. **Học vẹt (Memorization):** Các nghiên cứu chỉ ra rằng một chuỗi văn bản nếu xuất hiện trên 10-50 lần trong tập huấn luyện sẽ bị mô hình ghi nhớ nguyên văn từng từ, dẫn tới nguy cơ vi phạm bản quyền dữ liệu và rò rỉ thông tin riêng tư (PII leakage).\n  2. **Lãng phí tài nguyên tính toán:** Dành hàng triệu GPU hours chỉ để nạp đi nạp lại một nội dung rác không giúp ích gì cho năng lực suy luận trừu tượng của mô hình.\n  3. **Tổn hại hiệu năng:** Loại bỏ trùng lặp triệt để (bằng MinHash Locality-Sensitive Hashing hoặc Suffix Array) giúp mô hình đạt cùng mức loss với số lượng token ít hơn và nâng cao tính khái quát hóa (generalization) trên dữ liệu mới.",
        "tags": "data-curation,deduplication,minhash,memorization,pretraining-pipeline"
    },
    {
        "slug": "llm-arch-45-tokenizer-fertility-byte-level-bpe",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "difficulty": "Cơ bản",
        "question": "Khái niệm 'Fertility Rate' (Tỷ lệ phân mảnh token) của một bộ mã hóa từ vựng (Tokenizer - như Byte-Pair Encoding BPE) ảnh hưởng trực tiếp đến hiệu năng và chi phí của mô hình ngôn ngữ như thế nào?",
        "options": [
            [
                "A",
                "Fertility Rate đo số lượng token trung bình cần dùng để biểu diễn một từ; tỷ lệ này càng cao (thường gặp ở các ngôn ngữ ít tài nguyên hoặc tiếng Việt khi dùng tokenizer tiếng Anh) thì mô hình xử lý văn bản càng chậm, chi phí API càng đắt đỏ và độ dài ngữ cảnh hiệu dụng của cửa sổ Context Window càng bị thu hẹp."
            ],
            [
                "B",
                "Fertility Rate là tỷ lệ mô hình sinh ra các câu văn có nội dung về sinh học."
            ],
            [
                "C",
                "Fertility Rate càng cao thì mô hình càng tiêu tốn ít bộ nhớ VRAM."
            ],
            [
                "D",
                "Fertility Rate chỉ áp dụng cho các mô hình xử lý hình ảnh."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Khái niệm Tokenizer Fertility và sự bất bình đẳng ngôn ngữ:**\n- **Định nghĩa:** Fertility Rate là số lượng subword tokens trung bình được tạo ra cho mỗi từ (hoặc mỗi ký tự) của một ngôn ngữ nhất định.\n- **Tác động thực tiễn:**\n  - Ví dụ: Với từ tiếng Anh 'intelligence', một bộ tokenizer tốt mã hóa thành đúng 1 token $\\to$ Fertility = 1.0.\n  - Nhưng với từ tiếng Việt 'thông minh', nếu bộ tokenizer chỉ có 32K từ vựng tối ưu cho tiếng Anh (như Llama-1), nó có thể xé nhỏ thành: `th`, `ông`, `m`, `inh` (4 tokens) $\\to$ Fertility = 2.0 - 4.0.\n- **Hệ lụy nghiêm trọng:**\n  1. **Chi phí kinh tế:** Người dùng tiếng Việt phải trả tiền API gấp 2-4 lần cho cùng một khối lượng thông tin ngữ nghĩa.\n  2. **Suy giảm độ dài ngữ cảnh:** Cửa sổ ngữ cảnh 8K token của tiếng Anh chứa được 6,000 từ, nhưng với tiếng Việt chỉ chứa được 2,000 từ.\n  3. **Tốc độ sinh từ chậm:** Mô hình phải chạy nhiều bước forward tự hồi quy hơn để sinh ra cùng một câu văn.\n- Do đó, các mô hình hiện đại như **Llama-3 (128K từ vựng)** hay **Qwen (152K từ vựng)** mở rộng mạnh mẽ bảng từ vựng đa ngôn ngữ để nén Fertility của tiếng Việt và các ngôn ngữ phi Latinh xuống mức tối ưu tiệm cận tiếng Anh.",
        "tags": "tokenizer,bpe,fertility-rate,multilingual,byte-level-bpe,nlp"
    },
    {
        "slug": "llm-arch-46-hallucination-taxonomy-intrinsic-extrinsic",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Trung bình",
        "question": "Trong nghiên cứu về độ tin cậy của mô hình ngôn ngữ lớn, hai dạng Ảo giác (Hallucination) là 'Intrinsic Hallucination' và 'Extrinsic Hallucination' được phân biệt như thế nào?",
        "options": [
            [
                "A",
                "Intrinsic Hallucination là thông tin do mô hình sinh ra mâu thuẫn trực tiếp với ngữ cảnh nguồn được cung cấp; Extrinsic Hallucination là thông tin hoàn toàn không thể xác minh được tính đúng sai dựa trên ngữ cảnh được cung cấp (thêm thắt chi tiết ngoài lề không có căn cứ)."
            ],
            [
                "B",
                "Intrinsic Hallucination xảy ra ở phần cứng GPU; Extrinsic Hallucination xảy ra do cáp mạng Internet."
            ],
            [
                "C",
                "Intrinsic Hallucination chỉ xảy ra với tiếng Anh; Extrinsic Hallucination chỉ xảy ra với tiếng Việt."
            ],
            [
                "D",
                "Intrinsic Hallucination là lỗi chính tả; Extrinsic Hallucination là lỗi ngữ pháp."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Phân loại Ảo giác (Hallucination Taxonomy) trong LLM (Ji et al., ACM Computing Surveys 2023):**\n1. **Intrinsic Hallucination (Ảo giác nội tại / Mâu thuẫn trực tiếp):**\n   - Nội dung do mô hình tạo ra mâu thuẫn hoặc phủ định trực tiếp các sự thật đã được nêu rõ ràng trong văn bản ngữ cảnh đầu vào (Input Context).\n   - Ví dụ: Tài liệu ghi *'Doanh thu quý 3 đạt 10 tỷ đồng'* nhưng mô hình tóm tắt thành *'Doanh thu quý 3 bị lỗ 10 tỷ đồng'*.\n2. **Extrinsic Hallucination (Ảo giác ngoại lai / Không thể kiểm chứng):**\n   - Nội dung do mô hình tạo ra không mâu thuẫn trực tiếp nhưng hoàn toàn không xuất hiện hoặc không thể suy ra từ ngữ cảnh được cung cấp (mô hình tự ý 'bịa' thêm chi tiết từ trí nhớ mơ hồ của nó).\n   - Ví dụ: Tài liệu chỉ nói *'Bệnh nhân có triệu chứng sốt'* nhưng mô hình viết thêm *'Bệnh nhân đã được tiêm 2 liều vaccine AstraZeneca'* mà không có cơ sở nào trong bệnh án.\n- Việc phân biệt này là tối quan trọng để thiết kế các độ đo đánh giá tự động (như Faithfulness vs Factuality) trong các hệ thống RAG.",
        "tags": "hallucination,intrinsic-hallucination,extrinsic-hallucination,factuality,rag-evaluation"
    },
    {
        "slug": "llm-arch-47-advanced-rag-hybrid-search-reranking",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "difficulty": "Cơ bản",
        "question": "Trong kiến trúc hệ thống RAG Hiện đại (Advanced RAG Pipeline), tại sao việc kết hợp 'Tìm kiếm Lai' (Hybrid Search: Dense Vector + Sparse BM25) cùng một tầng 'Xếp hạng lại' (Cross-Encoder Re-ranking) lại đem lại độ chính xác vượt trội so với tìm kiếm vector thuần túy?",
        "options": [
            [
                "A",
                "Dense Search giỏi nắm bắt ngữ nghĩa tương đồng tổng quát nhưng hay bỏ sót các từ khóa chính xác (mã sản phẩm, tên riêng, số hiệu); BM25 bù đắp bằng tìm kiếm từ khóa chính xác; sau đó Cross-Encoder Re-ranker tính tương tác Attention đầy đủ giữa câu hỏi và đoạn trích để lọc ra các tài liệu chuẩn xác nhất ở đầu ngữ cảnh."
            ],
            [
                "B",
                "Hybrid Search giúp biến toàn bộ hệ thống RAG thành một mô hình chạy ngoại tuyến không cần cơ sở dữ liệu."
            ],
            [
                "C",
                "Cross-Encoder làm giảm dung lượng của cơ sở dữ liệu đi 10 lần."
            ],
            [
                "D",
                "BM25 là một thuật toán AI học sâu đa phương thức xử lý được cả video và âm thanh."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Kiến trúc Advanced RAG: Hybrid Search + Re-ranking:**\n- **Điểm yếu của Bi-Encoder Dense Vector Search thuần túy:**\n  - Mô hình Embedding mã hóa câu hỏi và tài liệu độc lập thành 2 vector riêng biệt và so sánh bằng Cosine Similarity.\n  - Rất giỏi hiểu ngữ nghĩa trừu tượng (ví dụ: 'ô tô' gần với 'xe hơi').\n  - Rất kém với các từ khóa cụ thể, thuật ngữ chuyên ngành hiếm, mã lỗi phần mềm (ví dụ 'Error 0x80070005'), tên riêng người dùng hoặc số chứng minh thư.\n- **Sức mạnh cộng hưởng của Hybrid Search:**\n  - **BM25 (Sparse Keyword Search):** Đảm bảo không bao giờ bỏ sót tài liệu chứa đúng từ khóa hiếm.\n  - **Dense Retrieval:** Đảm bảo bao quát được các cách diễn đạt đồng nghĩa khác nhau.\n  - Sử dụng thuật toán **Reciprocal Rank Fusion (RRF)** để hợp nhất hai danh sách kết quả.\n- **Tầng Cross-Encoder Re-ranking:**\n  - Nạp thẳng cặp `(Query, Document)` vào một mô hình Transformer chung để các token của câu hỏi tương tác Attention sâu sắc trực tiếp với từng từ trong văn bản, chấm điểm liên quan chính xác vượt trội trước khi đưa vào context của LLM.",
        "tags": "rag,hybrid-search,bm25,cross-encoder,reranking,information-retrieval"
    },
    {
        "slug": "llm-arch-48-self-rag-reflection-tokens",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "difficulty": "Nâng cao",
        "question": "Khung kiến trúc Self-RAG (Asai et al., 2023) nâng cao khả năng tự phản biện của mô hình ngôn ngữ bằng cách huấn luyện mô hình xuất ra các loại 'Token Tự ngẫm' (Reflection Tokens). Bốn loại quyết định then chốt mà các token này kiểm soát là gì?",
        "options": [
            [
                "A",
                "Quyết định có cần truy xuất hay không (Retrieve), đánh giá tài liệu truy xuất có liên quan hay không (ISREL), đánh giá câu trả lời có bám sát tài liệu hay không (ISSUP), và đánh giá câu trả lời có hữu ích hay không (ISUSE)."
            ],
            [
                "B",
                "Quyết định tăng tốc độ xung nhịp CPU, giảm độ sáng màn hình, tắt quạt tản nhiệt và đổi mật khẩu máy tính."
            ],
            [
                "C",
                "Quyết định dịch văn bản sang tiếng Pháp, tiếng Đức, tiếng Ý hay tiếng Tây Ban Nha."
            ],
            [
                "D",
                "Quyết định chuyển đổi mô hình sang dạng bảng tính Excel hay tài liệu Word."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Cơ chế hoạt động của Self-RAG:**\n- Trong RAG truyền thống (Passive RAG): Với bất kỳ câu hỏi nào, hệ thống cũng mù quáng đi tìm kiếm tài liệu và nhồi vào prompt, ngay cả với những câu hỏi thông thường không cần tra cứu hoặc khi tài liệu tìm về hoàn toàn không liên quan (gây nhiễu và làm sai lệch câu trả lời).\n- **Self-RAG huấn luyện mô hình tích hợp các Reflection Tokens đặc biệt:**\n  1. `[Retrieve]`: Mô hình tự đánh giá câu hỏi: nếu là kiến thức phổ thông sẵn có $\\to$ Không tìm kiếm; nếu là sự kiện cần kiểm chứng $\\to$ Kích hoạt bộ tìm kiếm.\n  2. `[IsREL]`: Mô hình đọc các tài liệu tìm được và tự chấm điểm xem tài liệu nào thực sự liên quan, chủ động loại bỏ tài liệu rác.\n  3. `[IsSUP]`: Mô hình kiểm tra từng câu do chính nó sinh ra xem có được hỗ trợ (grounded) bởi tài liệu hay không (ngăn chặn ảo giác tức thì).\n  4. `[IsUSE]`: Đánh giá mức độ hữu ích toàn diện của câu trả lời đối với yêu cầu của người dùng.",
        "tags": "self-rag,reflection-tokens,adaptive-rag,fact-checking,active-retrieval"
    },
    {
        "slug": "llm-arch-49-multimodal-llm-vision-projector-architecture",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "difficulty": "Trung bình",
        "question": "Trong các mô hình Đa phương thức Thị giác - Ngôn ngữ lớn hiện đại (Vision-Language LLMs như LLaVA, Qwen-VL), module Chiếu thị giác (Vision Projector / Cross-modal Connector) đóng vai trò kiến trúc cốt lõi gì?",
        "options": [
            [
                "A",
                "Chuyển đổi không gian vector đặc trưng hình ảnh được trích xuất từ Vision Encoder (như CLIP ViT) sang không gian không gian biểu diễn từ nhúng (Text Embedding Space) của LLM, biến các vùng ảnh thành các 'Visual Tokens' mà LLM có thể đọc hiểu như các token văn bản bình thường."
            ],
            [
                "B",
                "Chuyển ảnh màu thành ảnh đen trắng để giảm dung lượng file."
            ],
            [
                "C",
                "Vẽ các đường viền bao quanh vật thể (bounding box) trước khi xóa ảnh khỏi bộ nhớ."
            ],
            [
                "D",
                "Chuyển đổi văn bản thành tín hiệu âm thanh để loa phát ra."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Kiến trúc kinh điển của Vision-Language Models (VLM):**\n1. **Vision Encoder:** Thường là một mô hình Vision Transformer đã được tiền huấn luyện đối sánh (như CLIP ViT, SigLIP) để trích xuất một lưới các vector biểu diễn đặc trưng hình ảnh (ví dụ $24 \\times 24 = 576$ patch tokens, mỗi vector $D_V = 1024$ chiều).\n2. **LLM Backbone:** Mô hình ngôn ngữ lớn (như Llama, Qwen) hoạt động trên không gian nhúng văn bản có số chiều $D_L = 4096$.\n3. **Vision Projector (Cầu nối đa phương thức):**\n   - Không gian vector của Vision Encoder và LLM hoàn toàn lệch nhau về cả số chiều lẫn phân bố ngữ nghĩa.\n   - Projector có thể là một mạng MLP 2 tầng (như LLaVA-1.5), hoặc một cơ chế Attention nén như Perceiver Resampler / Q-Former.\n   - Nhiệm vụ: Ánh xạ tuyến tính/phi tuyến các vector hình ảnh sang đúng kích thước $D_L$ của LLM.\n   - Khi đó, các patch ảnh trở thành các **'Visual Tokens'** thông thường, được xếp nối tiếp vào sau chuỗi văn bản và cho phép LLM tính Self-Attention tự nhiên giữa câu hỏi và các vùng ảnh.",
        "tags": "vlm,llava,multimodal,vision-encoder,projector,clip,visual-tokens"
    },
    {
        "slug": "llm-arch-50-kv-cache-cross-attention-diffusion-vs-autoregressive",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)",
        "difficulty": "Nâng cao",
        "question": "So sánh giữa mô hình tạo sinh tự hồi quy (Autoregressive LLM) và mô hình khuếch tán hình ảnh (Diffusion Models / Diffusion Transformers DiT), tại sao kỹ thuật KV Cache là tối quan trọng đối với LLM nhưng lại hoàn toàn KHÔNG được áp dụng cho trục thời gian khử nhiễu (Denoising Steps) của mô hình khuếch tán?",
        "options": [
            [
                "A",
                "Vì trong LLM, các token quá khứ là cố định và không thay đổi giá trị biểu diễn khi sinh token mới; trong khi ở Diffusion Model, toàn bộ không gian ảnh biến đổi liên tục ở mọi pixel sau mỗi bước khử nhiễu $t \\to t-1$, khiến biểu diễn của tất cả các vị trí đều thay đổi và không thể tái sử dụng trạng thái Key/Value cũ."
            ],
            [
                "B",
                "Do Diffusion Transformer không sử dụng ma trận Query và Key."
            ],
            [
                "C",
                "Do mô hình khuếch tán không chạy trên phần cứng GPU."
            ],
            [
                "D",
                "Do hình ảnh chỉ có 3 kênh màu RGB nên không cần bộ nhớ đệm."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "**Đáp án chính xác: A**\n\n**Bản chất toán học khiến KV Cache chỉ tồn tại trên mô hình Tự hồi quy:**\n- **Trong Autoregressive LLM (Causal Attention):**\n  - Khi sinh token thứ $N+1$, các token từ $1$ đến $N$ **đã hoàn toàn cố định** và đóng băng.\n  - Biểu diễn của token thứ $i$ ($i \\le N$) không bị ảnh hưởng bởi token thứ $N+1$ (nhờ Causal Mask).\n  - Do đó, vector $K_i$ và $V_i$ được tính ở các bước trước là **bất biến tuyệt đối**. Ta chỉ việc lưu chúng vào KV Cache và tái sử dụng mãi mãi.\n- **Trong Diffusion Models / DiT (Denoising Diffusion):**\n  - Quá trình tạo ảnh diễn ra qua $T$ bước khử nhiễu (ví dụ từ $t = 50$ lùi về $t = 0$).\n  - Tại mỗi bước thời gian $t$, toàn bộ bức ảnh $x_t$ được đưa qua mạng nơ-ron để dự đoán nhiễu $\\epsilon_\\theta(x_t, t)$.\n  - Bức ảnh $x_{t-1}$ ở bước tiếp theo có giá trị pixel mới trên toàn bộ bề mặt.\n  - Khi đưa $x_{t-1}$ vào mạng ở bước tiếp theo, tất cả các vị trí patch ảnh đều có giá trị đầu vào mới $\\to$ toàn bộ các ma trận Key và Value đều thay đổi hoàn toàn, **không thể tái sử dụng bất kỳ vector KV nào từ bước $t$**.\n- Đây là sự khác biệt nền tảng giữa *Tự hồi quy không gian/thời gian* (Autoregressive sequence) và *Quá trình ngẫu nhiên khuếch tán* (Iterative stochastic refinement).",
        "tags": "diffusion-models,dit,transformers,kv-cache,autoregressive,generative-ai"
    }
]
