# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_08_transformers
Contains 30 verified questions with LaTeX math.
"""

TOPIC_08_QUESTIONS = [
    {
        "slug": "top08-trans-01-scaled-dot-product-variance",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Scaled Dot-Product",
            "Attention",
            "Vanishing Gradient"
        ],
        "difficulty": 4,
        "question": "Trong cơ chế Scaled Dot-Product Attention (Vaswani et al., 2017) $\\text{Attention}(Q, K, V) = \\text{Softmax}\\left(\\frac{Q K^T}{\\sqrt{d_k}}\\right) V$, giả sử các phần tử của $q$ và $k$ là các biến ngẫu nhiên độc lập có kỳ vọng 0 và phương sai 1. Tại sao việc chia cho hệ số $\\sqrt{d_k}$ lại mang tính sống còn đối với gradient của hàm Softmax?",
        "options": [
            [
                "A",
                "Tích vô hướng $q \\cdot k = \\sum_{i=1}^{d_k} q_i k_i$ có phương sai bằng $d_k$; nếu không chia cho $\\sqrt{d_k}$, khi $d_k$ lớn độ lớn của tích vô hướng sẽ tăng vọt, đẩy hàm Softmax vào vùng bão hòa cực đoan nơi đạo hàm tiệm cận về 0 (triệt tiêu gradient)"
            ],
            [
                "B",
                "Để đảm bảo ma trận trọng số Attention là ma trận trực giao"
            ],
            [
                "C",
                "Để giảm độ phức tạp tính toán từ bậc hai xuống bậc một"
            ],
            [
                "D",
                "Để đưa tổng các phần tử của ma trận $Q K^T$ về đúng bằng 1"
            ]
        ],
        "correct": "A",
        "explanation": "Với $q_i, k_i \\sim \\text{i.i.d.}(0, 1)$, biến ngẫu nhiên $z = \\sum_{i=1}^{d_k} q_i k_i$ có kỳ vọng $\\mathbb{E}[z] = 0$ và phương sai $\\text{Var}(z) = \\sum_{i=1}^{d_k} \\text{Var}(q_i k_i) = d_k$. Độ lệch chuẩn của $z$ là $\\sqrt{d_k}$. Khi $d_k = 64$ hoặc $128$, các giá trị tích vô hướng có độ lớn tuyệt đối lên tới hàng chục. Khi đưa các giá trị quá lớn vào Softmax, xác suất tập trung gần như 100% vào giá trị lớn nhất ($p_i \\to 1$) và các vị trí khác $p_j \\to 0$. Đạo hàm của Softmax là $\\frac{\\partial p_i}{\\partial z_j} = p_i (\\delta_{ij} - p_j) \\to 0$, làm gradient bị triệt tiêu hoàn toàn, khiến mô hình ngừng học."
    },
    {
        "slug": "top08-trans-02-multi-head-subspace",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Multi-Head Attention",
            "Subspace",
            "Representation"
        ],
        "difficulty": 4,
        "question": "Tại sao việc sử dụng Multi-Head Attention với $h$ đầu chiếu kích thước $d_k = d_{\\text{model}} / h$ lại có khả năng biểu đạt vượt trội hơn so với việc sử dụng một đầu Attention duy nhất có kích thước đầy đủ $d_{\\text{model}}$?",
        "options": [
            [
                "A",
                "Multi-Head Attention cho phép mô hình cùng lúc chú ý đến thông tin từ các không gian con biểu diễn khác nhau (representation subspaces) tại các vị trí khác nhau, ngăn chặn việc phép lấy trung bình của một đầu duy nhất làm triệt tiêu các mẫu tương tác đa dạng"
            ],
            [
                "B",
                "Multi-Head Attention làm giảm khối lượng tính toán FLOPs đi $h$ lần"
            ],
            [
                "C",
                "Multi-Head Attention biến đổi ma trận chú ý thành ma trận đường chéo"
            ],
            [
                "D",
                "Multi-Head Attention loại bỏ hoàn toàn nhu cầu sử dụng hàm kích hoạt phi tuyến"
            ]
        ],
        "correct": "A",
        "explanation": "Nếu chỉ dùng một đầu attention lớn kích thước $d_{\\text{model}}$, ma trận trọng số Softmax là duy nhất: nó buộc phải lấy trung bình của tất cả các mối quan hệ (ví dụ: quan hệ cú pháp chủ-vị, quan hệ đồng chỉ định, quan hệ ngữ nghĩa từ vựng), làm loãng các tín hiệu đặc thù. Multi-Head Attention chia nhỏ không gian thành $h$ không gian con độc lập: mỗi đầu $i$ có bộ chiếu riêng $(W_i^Q, W_i^K, W_i^V)$, cho phép đầu 1 chuyên theo dõi vị trí ngữ pháp, đầu 2 chuyên theo dõi đại từ thay thế, v.v., đồng thời tổng chi phí tính toán vẫn giữ nguyên ở mức $O(N^2 d)$."
    },
    {
        "slug": "top08-trans-03-kv-cache-memory-calculation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "KV Cache",
            "Inference Memory",
            "LLM Deployment"
        ],
        "difficulty": 4,
        "question": "Cho một mô hình LLM kiến trúc Transformer gồm $L$ tầng, kích thước ẩn $d$, số đầu Query $H_Q$, số đầu Key/Value $H_{KV}$, chiều dài mỗi đầu $d_k = d / H_Q$. Với kích thước batch $b$ và độ dài ngữ cảnh hiện tại $s$ token ở định dạng FP16 (2 bytes/phần tử), dung lượng bộ nhớ VRAM cần thiết để lưu trữ bộ đệm KV Cache là bao nhiêu?",
        "options": [
            [
                "A",
                "$2 \\times 2 \\times b \\times s \\times L \\times (H_{KV} \\cdot d_k)$ bytes $= 4 b s L H_{KV} d_k$ bytes"
            ],
            [
                "B",
                "$b \\times s \\times d \\times L$ bytes"
            ],
            [
                "C",
                "$2 \\times b \\times s^2 \\times L$ bytes"
            ],
            [
                "D",
                "$4 b s L d^2$ bytes"
            ]
        ],
        "correct": "A",
        "explanation": "Mỗi token sinh ra cần lưu lại hai tensor: Key và Value cho tất cả $L$ tầng. Kích thước của mỗi tensor tại một tầng là $[b, H_{KV}, s, d_k]$. Do có 2 tensor (K và V), mỗi phần tử chiếm 2 bytes (FP16), tổng dung lượng bộ nhớ cho KV Cache là: $2 \\text{ (tensors)} \\times 2 \\text{ (bytes)} \\times b \\times s \\times L \\times (H_{KV} \\cdot d_k) = 4 b s L H_{KV} d_k$ bytes. Khi chiều dài ngữ cảnh $s$ lên tới $32K$ hoặc $128K$ token, dung lượng KV Cache thường vượt xa dung lượng trọng số tĩnh của mô hình."
    },
    {
        "slug": "top08-trans-04-gqa-mqa-tradeoffs",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "GQA",
            "MQA",
            "KV Cache Optimization"
        ],
        "difficulty": 4,
        "question": "So sánh giữa Multi-Head Attention (MHA), Multi-Query Attention (MQA - Shazeer, 2019) và Grouped-Query Attention (GQA - Ainslie et al., 2023), cấu trúc của GQA được định nghĩa như thế nào?",
        "options": [
            [
                "A",
                "GQA chia các đầu Query thành $G$ nhóm (với $1 < G < H$), và các đầu Query trong cùng một nhóm dùng chung một đầu Key và một đầu Value duy nhất, dung hòa giữa tốc độ suy luận của MQA và chất lượng mô hình của MHA"
            ],
            [
                "B",
                "GQA chỉ dùng đúng 1 đầu Query cho tất cả các đầu Key/Value"
            ],
            [
                "C",
                "GQA loại bỏ hoàn toàn ma trận Key và chỉ tính tích vô hướng giữa Query và Value"
            ],
            [
                "D",
                "GQA nhóm các token lại theo cụm k-means trước khi tính Attention"
            ]
        ],
        "correct": "A",
        "explanation": "Trong MHA, mỗi đầu Query có riêng 1 đầu Key và 1 đầu Value ($H_{KV} = H_Q$), dung lượng KV Cache rất lớn làm nghẽn băng thông bộ nhớ lúc suy luận. MQA cực đoan hóa bằng cách chỉ dùng duy nhất 1 đầu Key và 1 đầu Value cho tất cả các đầu Query ($H_{KV} = 1$), giảm KV Cache đi $H$ lần nhưng có thể làm suy giảm độ chính xác trên một số tác vụ phức tạp. GQA là giải pháp trung gian tối ưu: gom $H_Q$ đầu Query thành $G$ nhóm, mỗi nhóm có 1 cặp (Key, Value) riêng ($H_{KV} = G$). Ví dụ trong LLaMA-2 70B: 64 đầu Query chia thành 8 nhóm ($H_{KV} = 8$), giảm dung lượng KV Cache đi 8 lần mà hiệu năng tương đương MHA."
    },
    {
        "slug": "top08-trans-05-flashattention-online-softmax",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "FlashAttention",
            "Online Softmax",
            "SRAM Memory"
        ],
        "difficulty": 5,
        "question": "Thuật toán FlashAttention (Dao et al., NeurIPS 2022) đạt được tốc độ đột phá và giảm độ phức tạp bộ nhớ phụ thuộc vào chuỗi từ $O(N^2)$ xuống $O(N)$ bằng cách nào?",
        "options": [
            [
                "A",
                "Chia ma trận $Q, K, V$ thành các khối nhỏ (Tiling) vừa vặn với bộ nhớ SRAM cực nhanh trên GPU, kết hợp kỹ thuật Online Softmax để tính toán chuẩn xác kết quả Attention mà không bao giờ ghi ma trận trung gian kích thước $N \\times N$ xuống bộ nhớ HBM"
            ],
            [
                "B",
                "Xấp xỉ ma trận Attention bằng phương pháp nhân ma trận thưa hoặc phân tích SVD"
            ],
            [
                "C",
                "Bỏ qua các token có trọng số chú ý nhỏ hơn ngưỡng $\\epsilon$"
            ],
            [
                "D",
                "Chuyển toàn bộ phép tính sang định dạng int4 trên Tensor Cores"
            ]
        ],
        "correct": "A",
        "explanation": "Nút thắt cổ chai của Attention chuẩn không phải là số phép tính FLOPs mà là băng thông truy xuất bộ nhớ (Memory Bandwidth IO). Attention chuẩn tính $S = Q K^T \\in \\mathbb{R}^{N \\times N}$, ghi xuống HBM, đọc lại để tính Softmax $P$, ghi xuống HBM, rồi đọc lại để nhân với $V$. FlashAttention chia dữ liệu thành các block nạp vào SRAM (bộ nhớ cache trên chip cực nhanh nhưng nhỏ), sử dụng thuật toán Online Softmax (Milakov & Gimelshein, 2018) để cập nhật giá trị tích lũy từng bước kèm theo hệ số tái chuẩn hóa. Ma trận $N \\times N$ hoàn toàn không bao giờ bị vật chất hóa (materialize) trên HBM, giúp tiết kiệm bộ nhớ và tăng tốc độ từ 2 đến 4 lần."
    },
    {
        "slug": "top08-trans-06-rope-relative-inner-product",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "RoPE",
            "Position Embedding",
            "Complex Rotation"
        ],
        "difficulty": 4,
        "question": "Mã hóa vị trí quay (Rotary Position Embedding - RoPE, Su et al., 2021) áp dụng phép biến đổi quay trên từng cặp tọa độ của vector truy vấn $q_m$ và khóa $k_n$. Tính chất đại số nào đảm bảo RoPE mã hóa chính xác khoảng cách vị trí tương đối giữa hai token?",
        "options": [
            [
                "A",
                "Tích vô hướng sau phép quay chỉ phụ thuộc vào hiệu số vị trí: $\\langle R_{\\Theta, m}^d q, R_{\\Theta, n}^d k \\rangle = q^T R_{\\Theta, n - m}^d k$ nhờ tính chất của ma trận trực giao $R_m^T R_n = R_{n - m}$"
            ],
            [
                "B",
                "Khoảng cách Euclidean giữa các vector không đổi sau phép quay"
            ],
            [
                "C",
                "Ma trận quay $R$ có tất cả các phần tử trên đường chéo bằng 1"
            ],
            [
                "D",
                "Phép quay triệt tiêu hoàn toàn các số hạng tần số cao"
            ]
        ],
        "correct": "A",
        "explanation": "RoPE biểu diễn vector 2D như số phức $q_m = q \\cdot e^{i m \\theta}$. Khi đó tích vô hướng thực của hai vector số phức tương ứng với phần thực của tích liên hợp: $\\text{Re}(\\bar{q}_m k_n) = \\text{Re}((q e^{i m \\theta})^* (k e^{i n \\theta})) = \\text{Re}(q^* k e^{i (n - m) \\theta})$. Dưới dạng ma trận thực, ma trận quay $R_m$ là ma trận trực giao ($R_m^T = R_{-m}$), do đó: $(R_m q)^T (R_n k) = q^T R_m^T R_n k = q^T R_{n - m} k$. Tích vô hướng này chỉ phụ thuộc vào khoảng cách tương đối $n - m$ giữa hai token, kết hợp hoàn hảo ưu điểm của mã hóa vị trí tuyệt đối (tính toán độc lập cho từng token) và mã hóa vị trí tương đối."
    },
    {
        "slug": "top08-trans-07-alibi-linear-biases",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "ALiBi",
            "Context Extrapolation",
            "Positional Bias"
        ],
        "difficulty": 4,
        "question": "Phương pháp ALiBi (Attention with Linear Biases - Press et al., ICLR 2022) loại bỏ hoàn toàn position embedding và bổ sung một độ chệch tuyến tính vào điểm số chú ý: $\\text{Softmax}(q_i k_j^T - m \\cdot |i - j|)$. Khả năng ngoại suy chiều dài ngữ cảnh (length extrapolation) vượt trội của ALiBi đến từ nguyên lý nào?",
        "options": [
            [
                "A",
                "Hệ số phạt dốc tĩnh $-m \\cdot |i - j|$ phạt đơn điệu theo khoảng cách với các độ dốc $m$ khác nhau theo cấp số nhân ($m = 2^{-8 i / H}$) trên từng đầu chú ý, đảm bảo mô hình giữ được độ ổn định số học khi chuỗi kiểm thử dài hơn chuỗi huấn luyện gấp nhiều lần"
            ],
            [
                "B",
                "ALiBi làm cho ma trận Attention có định thức bằng 1"
            ],
            [
                "C",
                "ALiBi học các tham số dốc $m$ bằng thuật toán gradient descent"
            ],
            [
                "D",
                "ALiBi giới hạn tầm nhìn chú ý trong cửa sổ cục bộ 512 token"
            ]
        ],
        "correct": "A",
        "explanation": "Các phương pháp mã hóa vị trí học được hoặc hình sin thường thất bại nặng nề khi độ dài chuỗi kiểm thử dài hơn chuỗi huấn luyện (PPL bùng nổ vì mô hình chưa từng thấy các giá trị vị trí lớn). ALiBi không học bất kỳ tham số vị trí nào mà áp đặt một thiên kiến quy nạp hình học cố định: trừ đi một lượng tỷ lệ thuận với khoảng cách $|i - j|$. Độ dốc $m$ của các đầu được cố định theo một cấp số nhân: $2^{-8/H}, 2^{-16/H}, \\dots, 2^{-8}$. Các đầu có $m$ lớn tập trung vào lân cận rất gần, trong khi các đầu có $m$ nhỏ nắm bắt ngữ cảnh xa hơn. Nhờ đó mô hình huấn luyện trên độ dài 512 có thể ngoại suy mượt mà tới 2048 token."
    },
    {
        "slug": "top08-trans-08-pre-ln-vs-post-ln",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Pre-LN",
            "Post-LN",
            "Gradient Stability"
        ],
        "difficulty": 4,
        "question": "Trong kiến trúc Transformer, sự khác biệt căn bản giữa Post-LN ($x_{l+1} = \\text{LN}(x_l + \\text{Sublayer}(x_l))$) và Pre-LN ($x_{l+1} = x_l + \\text{Sublayer}(\\text{LN}(x_l))$) được phân tích bởi Xiong et al. (ICML 2020) là gì?",
        "options": [
            [
                "A",
                "Post-LN có gradient ở các tầng gần đầu vào bị suy giảm theo cấp số nhân bởi hệ số chuẩn hóa của các tầng sau, đòi hỏi giai đoạn warm-up tốc độ học khắt khe; Pre-LN bảo toàn đường cao tốc gradient đồng nhất qua kết nối tắt, cho phép huấn luyện ổn định không cần warm-up"
            ],
            [
                "B",
                "Pre-LN có số lượng tham số nhiều gấp đôi Post-LN"
            ],
            [
                "C",
                "Post-LN chỉ áp dụng được cho mô hình Transformer phân loại"
            ],
            [
                "D",
                "Pre-LN làm cho hàm mất mát không khả vi tại điểm gốc tọa độ"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Post-LN ban đầu của Vaswani et al., đầu ra của mỗi sublayer được cộng rồi chuẩn hóa: $x_{l} = \\text{LN}(x_{l-1} + F(x_{l-1}))$. Chuỗi các toán tử LN liên tiếp làm chuẩn của gradient lan truyền ngược bị thu hẹp đáng kể khi đi từ tầng $L$ về tầng 1 (tỷ lệ với $1/\\sqrt{L}$). Do đó nếu không có warm-up với tốc độ học cực nhỏ ở đầu giai đoạn huấn luyện, gradient ở các tầng nông sẽ bùng nổ hoặc mất cân bằng làm mô hình phân kỳ. Trong Pre-LN, biểu thức là $x_{l} = x_{l-1} + F(\\text{LN}(x_{l-1}))$, gradient chảy trực tiếp qua trục cộng $x_L = x_0 + \\sum F_l$, bảo toàn độ lớn gradient ở mọi tầng."
    },
    {
        "slug": "top08-trans-09-rmsnorm-efficiency",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "RMSNorm",
            "LayerNorm",
            "Efficiency"
        ],
        "difficulty": 3,
        "question": "Chuẩn hóa Căn bậc hai trung bình bình phương (RMSNorm - Zhang & Sennrich, NeurIPS 2019) được sử dụng trong LLaMA và Gemma thay thế LayerNorm bằng cách loại bỏ thao tác nào?",
        "options": [
            [
                "A",
                "Loại bỏ thao tác dịch chuyển tâm theo giá trị trung bình (Mean Centering $\\mu$), chỉ chuẩn hóa tỷ lệ theo căn bậc hai trung bình bình phương: $\\bar{a}_i = \\frac{a_i}{\\text{RMS}(a)} g_i$ với $\\text{RMS}(a) = \\sqrt{\\frac{1}{d}\\sum_{i=1}^d a_i^2 + \\epsilon}$"
            ],
            [
                "B",
                "Loại bỏ vector trọng số tỷ lệ khả học $g$"
            ],
            [
                "C",
                "Thay thế phép chia cho độ lệch chuẩn bằng phép trừ tuyệt đối"
            ],
            [
                "D",
                "Chỉ tính chuẩn hóa trên 50% số nơ-ron ngẫu nhiên"
            ]
        ],
        "correct": "A",
        "explanation": "LayerNorm thực hiện hai bước: trừ giá trị trung bình $\\mu$ (chuyển tâm) và chia cho độ lệch chuẩn $\\sigma$ (chuẩn hóa tỷ lệ). Zhang & Sennrich chứng minh rằng đặc tính giúp mạng học ổn định là khả năng bất biến với việc nhân vô hướng (scaling invariance) chứ không phải dịch chuyển tâm. RMSNorm loại bỏ hoàn toàn việc tính $\\mu$ và các phép trừ tương ứng, giảm đáng kể số lượng phép tính số học và lưu lượng bộ nhớ trên GPU (tiết kiệm khoảng $10-50\\%$ thời gian tính tầng Norm) mà không làm suy giảm độ chính xác."
    },
    {
        "slug": "top08-trans-10-swiglu-gated-linear-unit",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "SwiGLU",
            "Feed-Forward Network",
            "Activation Functions"
        ],
        "difficulty": 4,
        "question": "Tầng Feed-Forward Network (FFN) sử dụng hàm kích hoạt SwiGLU (Shazeer, 2020) trong kiến trúc PaLM và LLaMA có công thức định nghĩa là gì?",
        "options": [
            [
                "A",
                "$\\text{FFN}_{\\text{SwiGLU}}(x) = (\\text{Swish}(x W_1) \\odot x W_3) W_2$ với 3 ma trận trọng số khả học thay vì 2 ma trận như FFN chuẩn"
            ],
            [
                "B",
                "$\\text{FFN}(x) = \\text{Swish}(x W_1) W_2$"
            ],
            [
                "C",
                "$\\text{FFN}(x) = (x W_1 + \\text{GELU}(x W_3)) W_2$"
            ],
            [
                "D",
                "$\\text{FFN}(x) = \\text{Softmax}(x W_1) \\odot (x W_2)$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Transformer chuẩn, khối FFN gồm hai tầng tuyến tính: $\\text{FFN}(x) = \\text{ReLU}(x W_1 + b_1) W_2 + b_2$. Cơ chế Gated Linear Unit (GLU) nhân phần tử tín hiệu tuyến tính với một cổng kích hoạt. SwiGLU kết hợp hàm Swish làm hàm cổng: $\\text{SwiGLU}(x, W, V) = \\text{Swish}(x W) \\odot (x V)$. Khối FFN hoàn chỉnh trở thành $(\\text{Swish}(x W_1) \\odot x W_3) W_2$. Để giữ nguyên số lượng tham số và FLOPs so với FFN chuẩn (vốn có chiều ẩn $4d$), chiều ẩn trung gian của SwiGLU thường được thu hẹp về $\\frac{2}{3} \\times 4d = \\frac{8}{3} d$."
    },
    {
        "slug": "top08-trans-11-moe-routing-load-balancing",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "MoE",
            "Mixture of Experts",
            "Load Balancing"
        ],
        "difficulty": 4,
        "question": "Trong kiến trúc Mixture of Experts thưa (Sparse MoE - Shazeer et al., ICLR 2017, Mixtral 8x7B), hàm mất mát phụ cân bằng tải (Auxiliary Load-Balancing Loss) $\\mathcal{L}_{\\text{balance}} = \\alpha \\cdot E \\sum_{i=1}^E f_i P_i$ là bắt buộc vì lý do gì?",
        "options": [
            [
                "A",
                "Ngăn chặn hiện tượng 'sụp đổ định tuyến' (Routing Collapse), nơi mạng cổng (Router) chỉ gửi tất cả các token đến một số ít chuyên gia phổ biến, khiến các chuyên gia còn lại không bao giờ được học và gây quá tải phần cứng"
            ],
            [
                "B",
                "Ép tất cả các chuyên gia phải có cùng một bộ trọng số"
            ],
            [
                "C",
                "Tối đa hóa khoảng cách cosine giữa các vector trọng số của các chuyên gia"
            ],
            [
                "D",
                "Đảm bảo mỗi câu văn bản chỉ được xử lý bởi đúng 1 chuyên gia duy nhất"
            ]
        ],
        "correct": "A",
        "explanation": "Nếu chỉ tối ưu hàm mất mát chính của bài toán, mạng định tuyến (Router) thường nhanh chóng rơi vào vòng lặp phản hồi tiêu cực: một vài chuyên gia ngẫu nhiên học tốt hơn ở giai đoạn đầu sẽ tiếp tục nhận được nhiều token hơn, dẫn đến họ càng được huấn luyện nhiều hơn và router càng gửi thêm token cho họ, trong khi các chuyên gia khác bị 'bỏ đói' (starvation). Auxiliary loss phạt tích vô hướng giữa tỷ lệ token thực tế được gán $f_i$ và xác suất mềm trung bình $P_i$ của mỗi chuyên gia, ép phân phối token phải chia đều cho tất cả $E$ chuyên gia."
    },
    {
        "slug": "top08-trans-12-chinchilla-scaling-laws",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Scaling Laws",
            "Chinchilla",
            "Compute-Optimal"
        ],
        "difficulty": 4,
        "question": "Định luật tỷ lệ Chinchilla (Hoffmann et al., DeepMind 2022) sửa đổi phát hiện trước đó của Kaplan et al. (OpenAI 2020) về việc phân bổ ngân sách tính toán tối ưu $C \\approx 6 N D$. Khi ngân sách tính toán $C$ tăng lên, số lượng tham số mô hình $N$ và số lượng token huấn luyện $D$ nên được mở rộng theo tỷ lệ nào?",
        "options": [
            [
                "A",
                "$N$ và $D$ nên được mở rộng theo tỷ lệ ngang nhau: $N \\propto C^{0.5}$ và $D \\propto C^{0.5}$ (tăng gấp đôi kích thước mô hình thì cũng phải tăng gấp đôi số lượng dữ liệu huấn luyện)"
            ],
            [
                "B",
                "Nên tăng mạnh kích thước tham số $N \\propto C^{0.73}$ và tăng chậm dữ liệu $D \\propto C^{0.27}$"
            ],
            [
                "C",
                "Giữ nguyên số lượng tham số $N$ và tăng toàn bộ vào dữ liệu $D \\propto C$"
            ],
            [
                "D",
                "Giữ nguyên dữ liệu $D$ và chỉ tăng tham số $N$"
            ]
        ],
        "correct": "A",
        "explanation": "Kaplan et al. (2020) cho rằng nên tăng kích thước tham số nhanh hơn nhiều so với dữ liệu ($N \\propto C^{0.73}, D \\propto C^{0.27}$), dẫn tới việc các mô hình như GPT-3 (175B tham số) chỉ được huấn luyện trên 300B token (bị thiếu dữ liệu nghiêm trọng - undertrained). Hoffmann et al. (2022) tối ưu hóa lại với lịch trình learning rate phù hợp và chỉ ra rằng số mũ tối ưu của cả hai là xấp xỉ bằng nhau: $a \\approx 0.5, b \\approx 0.5$. Một mô hình tối ưu tính toán (compute-optimal) cần khoảng 20 token cho mỗi 1 tham số (ví dụ mô hình 7B tham số cần tối thiểu 140B token, và thực tế hiện đại huấn luyện tới 2T token để tối ưu chi phí suy luận)."
    },
    {
        "slug": "top08-trans-13-speculative-decoding-proof",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Speculative Decoding",
            "Inference Acceleration",
            "Rejection Sampling"
        ],
        "difficulty": 5,
        "question": "Trong thuật toán Giải mã suy đoán (Speculative Decoding - Leviathan et al. 2023, Chen et al. 2023), mô hình nháp nhỏ (Draft model $M_q$) sinh ra $K$ token ứng viên, sau đó mô hình đích lớn ($M_p$) kiểm định song song tất cả các token này trong đúng 1 lượt forward. Cơ chế chấp nhận/loại bỏ dựa trên lấy mẫu loại trừ (rejection sampling) với xác suất chấp nhận nào đảm bảo phân phối đầu ra cuối cùng HOÀN TOÀN TRÙNG KHỚP với phân phối gốc của mô hình lớn $M_p$?",
        "options": [
            [
                "A",
                "Chấp nhận token $x$ với xác suất $\\min\\left(1, \\frac{p(x)}{q(x)}\\right)$; nếu bị loại bỏ, lấy mẫu lại từ phân phối hiệu chỉnh $p'(x) = \\frac{\\max(0, p(x) - q(x))}{\\sum \\max(0, p(x') - q(x'))}$"
            ],
            [
                "B",
                "Chấp nhận nếu $p(x) > 0.5$"
            ],
            [
                "C",
                "Chấp nhận nếu độ tương đồng cosine giữa hai mô hình lớn hơn 0.9"
            ],
            [
                "D",
                "Chấp nhận với xác suất cố định $0.8$"
            ]
        ],
        "correct": "A",
        "explanation": "Để đảm bảo tính đúng đắn toán học (lossless acceleration), phân phối xác suất cuối cùng của token phải bằng chính xác $p(x)$. Xác suất một token $x$ được sinh bởi $M_q$ và được chấp nhận là $q(x) \\times \\min(1, \\frac{p(x)}{q(x)}) = \\min(q(x), p(x))$. Xác suất bị từ chối là $1 - \\sum_x \\min(q(x), p(x)) = \\sum_x \\max(0, p(x) - q(x))$. Khi bị từ chối, ta lấy mẫu từ $p'(x) = \\frac{\\max(0, p(x) - q(x))}{\\beta}$. Khi đó tổng xác suất sinh ra token $x$ là $\\min(q(x), p(x)) + \\beta \\frac{\\max(0, p(x) - q(x))}{\\beta} = p(x)$. Phép chứng minh này khẳng định Speculative Decoding không làm thay đổi bất kỳ đặc tính chất lượng nào của mô hình lớn."
    },
    {
        "slug": "top08-trans-14-lora-low-rank-adaptation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "LoRA",
            "PEFT",
            "Intrinsic Rank"
        ],
        "difficulty": 4,
        "question": "Trong phương pháp Tinh chỉnh Thích ứng Hạng thấp (LoRA - Hu et al., ICLR 2022), ma trận cập nhật trọng số được phân rã thành $\\Delta W = \\frac{\\alpha}{r} B A$ với $B \\in \\mathbb{R}^{d \\times r}, A \\in \\mathbb{R}^{r \\times k}$ và $r \\ll \\min(d, k)$. Tại sao ma trận $A$ được khởi tạo từ phân phối chuẩn Gauss ngẫu nhiên còn ma trận $B$ được khởi tạo bằng 0?",
        "options": [
            [
                "A",
                "Để đảm bảo $\\Delta W = 0$ tại bước bắt đầu huấn luyện, giúp hành vi ban đầu của mô hình hoàn toàn trùng khớp với mô hình tiền huấn luyện gốc trước khi cập nhật gradient"
            ],
            [
                "B",
                "Để ma trận $B$ đóng vai trò như kết nối tắt residual"
            ],
            [
                "C",
                "Vì ma trận $B$ không tham gia vào quá trình lan truyền ngược"
            ],
            [
                "D",
                "Để ngăn chặn hiện tượng chia cho 0 khi chia cho hệ số tỷ lệ $\\alpha$"
            ]
        ],
        "correct": "A",
        "explanation": "Nếu khởi tạo cả $A$ và $B$ ngẫu nhiên, tích $B A \\ne 0$ sẽ tạo ra một nhiễu ngẫu nhiên đột ngột tác động lên trọng số gốc $W_0$, phá hủy các biểu diễn tiền huấn luyện ngay tại bước lặp đầu tiên. Khởi tạo $A \\sim \\mathcal{N}(0, \\sigma^2)$ và $B = 0$ đảm bảo $\\Delta W = B A = 0$ lúc xuất phát: mô hình bắt đầu chính xác từ nghiệm tiền huấn luyện $W_0$. Đồng thời, vì $A \\ne 0$, gradient $\\frac{\\partial L}{\\partial B} = \\frac{\\partial L}{\\partial (BA)} A^T$ ngay lập tức khác 0, cho phép cả hai ma trận bắt đầu học đồng thời."
    },
    {
        "slug": "top08-trans-15-dpo-loss-derivation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "DPO",
            "Alignment",
            "RLHF"
        ],
        "difficulty": 5,
        "question": "Phương pháp Căn chỉnh Trực tiếp theo Sở thích (Direct Preference Optimization - DPO, Rafailov et al., NeurIPS 2023) loại bỏ nhu cầu huấn luyện mô hình phần thưởng độc lập và thuật toán RL PPO bằng cách biểu diễn phần thưởng ngầm định thông qua tỷ số log-likelihood nào?",
        "options": [
            [
                "A",
                "$r(x, y) = \\beta \\log \\frac{\\pi_\\theta(y | x)}{\\pi_{\\text{ref}}(y | x)}$ thay vào mô hình sở thích Bradley-Terry, tạo ra hàm mất mát: $\\mathcal{L}_{\\text{DPO}} = -\\mathbb{E}_{(x, y_w, y_l)} \\left[ \\log \\sigma \\left( \\beta \\log \\frac{\\pi_\\theta(y_w|x)}{\\pi_{\\text{ref}}(y_w|x)} - \\beta \\log \\frac{\\pi_\\theta(y_l|x)}{\\pi_{\\text{ref}}(y_l|x)} \\right) \\right]$"
            ],
            [
                "B",
                "$\\mathcal{L}_{\\text{DPO}} = \\mathbb{E}[\\log \\pi_\\theta(y_w | x) - \\log \\pi_\\theta(y_l | x)]$"
            ],
            [
                "C",
                "$\\mathcal{L}_{\\text{DPO}} = \\|\\pi_\\theta(y | x) - \\pi_{\\text{ref}}(y | x)\\|^2$"
            ],
            [
                "D",
                "$\\mathcal{L}_{\\text{DPO}} = -\\mathbb{E}[r_\\psi(x, y_w) - r_\\psi(x, y_l)]$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong RLHF truyền thống, bài toán tối ưu với ràng buộc KL là $\\max_\\pi \\mathbb{E}[r(x, y)] - \\beta D_{KL}(\\pi \\| \\pi_{\\text{ref}})$. Nghiệm tối ưu giải tích dạng đóng của bài toán này là $\\pi^*(y|x) = \\frac{1}{Z(x)} \\pi_{\\text{ref}}(y|x) \\exp(\\frac{1}{\\beta} r(x, y))$. Đảo ngược công thức này, hàm phần thưởng ngầm định được rút ra chính xác: $r(x, y) = \\beta \\log \\frac{\\pi^*(y|x)}{\\pi_{\\text{ref}}(y|x)} + \\beta \\log Z(x)$. Thay $r(x, y)$ này vào mô hình xác suất lựa chọn Bradley-Terry $P(y_w \\succ y_l) = \\sigma(r(x, y_w) - r(x, y_l))$, thành phần phân bổ chuẩn hóa $Z(x)$ bị triệt tiêu hoàn toàn, cho phép tối ưu hóa trực tiếp mô hình chính $\\pi_\\theta$ bằng phân loại nhị phân nhãn ưu tiên mà không cần RL."
    },
    {
        "slug": "top08-trans-16-mamba-s6-selection",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Mamba",
            "State Space Models",
            "Linear Time"
        ],
        "difficulty": 5,
        "question": "Điểm cải tiến cốt lõi của kiến trúc Mamba (Gu & Dao, 2023) so với các mô hình State Space Model tuyến tính bất biến theo thời gian (Linear Time-Invariant - LTI như S4) là cơ chế 'Chọn lọc' (Selective SSM - S6). Biến đổi toán học nào biến Mamba thành mô hình biến thiên theo thời gian?",
        "options": [
            [
                "A",
                "Làm cho các ma trận tham số $B, C$ và kích thước bước thời gian $\\Delta$ trở thành các hàm phụ thuộc động vào dữ liệu đầu vào hiện tại $x_t$ (Data-dependent parameters: $B_t = W_B x_t, C_t = W_C x_t, \\Delta_t = \\text{softplus}(W_\\Delta x_t)$)"
            ],
            [
                "B",
                "Thay thế ma trận chuyển trạng thái $A$ bằng ma trận ngẫu nhiên Gauss"
            ],
            [
                "C",
                "Chuyển phép tính tích chập thời gian sang miền tần số bằng FFT"
            ],
            [
                "D",
                "Bổ sung cơ chế Attention toàn cục sau mỗi 4 tầng SSM"
            ]
        ],
        "correct": "A",
        "explanation": "Trong các mô hình SSM LTI cũ, các ma trận $(A, B, C, \\Delta)$ là hằng số cố định với mọi bước thời gian, cho phép tính toán dạng tích chập nhanh nhưng mô hình không có khả năng lọc thông tin có chọn lọc dựa trên nội dung (không thể quyết định ghi nhớ token quan trọng hay xóa bỏ thông tin rác). Mamba làm cho $B, C, \\Delta$ phụ thuộc trực tiếp vào đầu vào $x_t$. Mặc dù điều này làm mất tính chất tích chập LTI (không thể dùng FFT), Gu & Dao thiết kế một thuật toán quét song song có liên kết phần cứng (Hardware-aware Parallel Associative Scan) trên SRAM của GPU, duy trì độ phức tạp thời gian tuyến tính $O(N)$ và tốc độ suy luận cực nhanh."
    },
    {
        "slug": "top08-trans-17-nucleus-top-p-sampling",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Decoding",
            "Top-p Sampling",
            "Nucleus"
        ],
        "difficulty": 3,
        "question": "Thuật toán lấy mẫu nhân (Nucleus / Top-p Sampling - Holtzman et al., ICLR 2020) xác định tập hợp các token ứng viên $V^{(p)}$ tại mỗi bước giải mã theo điều kiện toán học nào?",
        "options": [
            [
                "A",
                "Tập hợp nhỏ nhất các token có xác suất cao nhất sao cho tổng xác suất tích lũy của chúng vừa vượt qua ngưỡng $p$: $\\sum_{v \\in V^{(p)}} P(v | w_{<t}) \\ge p$, sau đó phân phối xác suất được chuẩn hóa lại trên tập này"
            ],
            [
                "B",
                "Lấy cố định $k$ token có xác suất cao nhất bất kể phân phối phẳng hay dốc"
            ],
            [
                "C",
                "Loại bỏ tất cả các token có xác suất nhỏ hơn giá trị trung bình $1/|V|$"
            ],
            [
                "D",
                "Lấy mẫu ngẫu nhiên không hoàn lại từ toàn bộ từ điển"
            ]
        ],
        "correct": "A",
        "explanation": "Nhược điểm của Top-k sampling là nó dùng số lượng cố định $k$: khi mô hình tự tin (phân phối tập trung cao), $k$ có thể chứa cả các token vô nghĩa ở đuôi; khi mô hình phân vân (phân phối phẳng), $k$ lại có thể cắt tỉa quá sớm các từ hợp lý. Top-p sampling điều chỉnh kích thước tập ứng viên một cách linh hoạt theo độ bất định của mô hình: nếu phân phối nhọn, chỉ cần 1 hoặc 2 token đã đủ đạt tổng xác suất $p=0.9$; nếu phân phối phẳng, tập $V^{(p)}$ sẽ tự động mở rộng để bao gồm hàng trăm token khả dĩ, ngăn chặn hoàn toàn việc sinh ra các từ lạ vô nghĩa từ đuôi phân phối."
    },
    {
        "slug": "top08-trans-18-yarn-rope-interpolation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "YaRN",
            "RoPE",
            "Long Context"
        ],
        "difficulty": 5,
        "question": "Kỹ thuật YaRN (Yet another RoPE extensioN - Peng et al., ICLR 2024) mở rộng độ dài ngữ cảnh của mô hình RoPE (ví dụ từ 4k lên 128k token) mà vẫn bảo toàn độ mạch lạc nhờ vào cơ chế chia phổ tần số nào?",
        "options": [
            [
                "A",
                "Phân chia phổ tần số thành 3 vùng: Vùng tần số cao không nén (giữ nguyên độ xoay cục bộ), vùng tần số thấp nén hoàn toàn theo tỷ lệ co giãn $s$ (Position Interpolation), và vùng tần số trung gian được hòa trộn trơn mượt bằng hàm dốc mịn"
            ],
            [
                "B",
                "Nhân tất cả các tần số với hệ số cố định $\\sqrt{s}$"
            ],
            [
                "C",
                "Cắt tỉa các chiều vector có tần số nhỏ hơn ngưỡng"
            ],
            [
                "D",
                "Tăng kích thước ma trận trọng số Query lên $s$ lần"
            ]
        ],
        "correct": "A",
        "explanation": "Phương pháp Position Interpolation đơn giản chia tất cả các tần số cho hệ số $s = L_{\\text{new}} / L_{\\text{old}}$, nhưng điều này làm giảm độ phân giải góc ở các tần số cao (vốn quy định trật tự vị trí lân cận gần), khiến mô hình mất khả năng phân biệt từ đứng cạnh nhau. NTK-aware RoPE phân bổ lại tần số nhưng làm méo tỷ lệ. YaRN phân vùng thông minh dựa trên tỷ số bước sóng $\\lambda$: (1) Khi bước sóng nhỏ hơn chiều dài ngữ cảnh ban đầu, không nội suy; (2) Khi bước sóng quá lớn, nội suy hoàn toàn theo $s$; (3) Ở khoảng giữa, dùng hàm nội suy trơn. Kết hợp với việc nhân hệ số nhiệt độ làm tăng độ nhọn của Softmax, YaRN cho phép mở rộng ngữ cảnh gấp hàng chục lần chỉ sau vài trăm bước fine-tune."
    },
    {
        "slug": "top08-trans-19-gptq-hessian-quantization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "GPTQ",
            "Quantization",
            "Hessian"
        ],
        "difficulty": 4,
        "question": "Phương pháp lượng tử hóa sau huấn luyện GPTQ (Frantar et al., ICLR 2023) nén các mô hình LLM lớn xuống 4-bit và 3-bit mà hầu như không mất độ chính xác dựa trên công thức cập nhật sai số bậc hai nào đối với các trọng số chưa lượng tử hóa?",
        "options": [
            [
                "A",
                "Cập nhật phần dư trọng số theo công thức Optimal Brain Surgeon: $w_{\\text{remain}} \\leftarrow w_{\\text{remain}} - \\frac{w_q - \\text{quant}(w_q)}{[H^{-1}]_{qq}} \\cdot (H^{-1})_{:, q}$, trong đó ma trận Hessian được xấp xỉ bởi $H = 2 X X^T$"
            ],
            [
                "B",
                "Làm tròn ngẫu nhiên từng trọng số độc lập theo phân phối Bernoulli"
            ],
            [
                "C",
                "Lượng tử hóa theo cụm K-means trên toàn bộ ma trận trọng số"
            ],
            [
                "D",
                "Trừ đi giá trị trung bình của từng hàng trong ma trận trọng số"
            ]
        ],
        "correct": "A",
        "explanation": "Khi lượng tử hóa một trọng số $w_q$ thành giá trị số nguyên rời rạc $\\text{quant}(w_q)$, một sai số $\\Delta w_q = \\text{quant}(w_q) - w_q$ xuất hiện. Khác với phương pháp làm tròn độc lập (Round-to-Nearest gây tích lũy sai số lớn), GPTQ sử dụng ma trận nghịch đảo Hessian $H^{-1} = (2 X X^T + \\lambda I)^{-1}$ từ dữ liệu hiệu chuẩn để ngay lập tức điều chỉnh bù trừ cho tất cả các trọng số còn lại chưa lượng tử hóa trong hàng. Kết hợp với kỹ thuật xử lý theo khối đệ quy Cholesky, GPTQ có thể lượng tử hóa mô hình 175B tham số chỉ trong khoảng 4 giờ trên một GPU đơn lẻ."
    },
    {
        "slug": "top08-trans-20-awq-salient-weights",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "AWQ",
            "Activation-Aware",
            "Quantization"
        ],
        "difficulty": 4,
        "question": "Phát hiện cốt lõi của nghiên cứu AWQ (Activation-aware Weight Quantization - Lin et al., MLSys 2024) về tầm quan trọng của các trọng số trong LLM là gì?",
        "options": [
            [
                "A",
                "Không phải tất cả các trọng số đều quan trọng như nhau: chỉ có khoảng $0.1\\% - 1\\%$ trọng số là 'nổi bật' (salient weights) tương ứng với các kênh kích hoạt đầu vào có biên độ lớn; bảo vệ các trọng số nổi bật này bằng phép co giãn kênh (per-channel scaling) giúp lượng tử hóa 4-bit đạt độ chính xác gần như FP16"
            ],
            [
                "B",
                "Tất cả các trọng số có giá trị tuyệt đối nhỏ hơn 0.01 đều có thể xóa bỏ hoàn toàn mà không ảnh hưởng"
            ],
            [
                "C",
                "Chỉ cần lượng tử hóa các tầng Attention, giữ nguyên toàn bộ các tầng FFN"
            ],
            [
                "D",
                "Các trọng số ở tầng đầu tiên của mô hình luôn có độ quan trọng tuyệt đối"
            ]
        ],
        "correct": "A",
        "explanation": "AWQ chỉ ra rằng việc xác định trọng số quan trọng dựa trên độ lớn của chính trọng số đó ($|W|$) là sai lầm; tầm quan trọng thực sự phụ thuộc vào độ lớn của kích hoạt đầu vào ($|X|$). Một trọng số nhỏ nhưng nhân với một kênh kích hoạt có giá trị ngoại lai khổng lồ sẽ tạo ra tác động quyết định đến đầu ra. Thay vì giữ các trọng số này ở định dạng FP16 (gây phân mảnh bộ nhớ phần cứng), AWQ nhân phóng đại các kênh trọng số quan trọng với hệ số $s > 1$ và chia kích hoạt tương ứng cho $s$: $W' = W \\cdot \\text{diag}(s), X' = \\text{diag}(s)^{-1} X$. Phép co giãn này tự động giảm sai số lượng tử hóa tương đối trên các kênh sống còn mà không làm thay đổi hàm toán học."
    },
    {
        "slug": "top08-trans-21-medusa-speculative-heads",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Medusa",
            "Speculative Decoding",
            "Multi-Head"
        ],
        "difficulty": 4,
        "question": "Khác với Speculative Decoding truyền thống đòi hỏi phải duy trì một mô hình nháp riêng biệt (Draft Model), kiến trúc Medusa (Cai et al., 2024) sinh ra nhiều token ứng viên cùng lúc bằng cách nào?",
        "options": [
            [
                "A",
                "Gắn thêm nhiều đầu giải mã độc lập (Medusa Heads) trực tiếp lên trên tầng ẩn cuối cùng của chính mô hình lớn, mỗi đầu học cách dự đoán token ở các bước tương lai tiếp theo ($t+1, t+2, \\dots, t+K$)"
            ],
            [
                "B",
                "Gọi hàm sinh ngẫu nhiên song song trên nhiều luồng CPU"
            ],
            [
                "C",
                "Dự đoán trước dựa trên cây trie các n-gram phổ biến"
            ],
            [
                "D",
                "Chạy mô hình theo chiều ngược từ phải sang trái"
            ]
        ],
        "correct": "A",
        "explanation": "Việc sử dụng một mô hình draft riêng gặp các trở ngại: tốn thêm bộ nhớ GPU, khó tích hợp hệ thống và overhead khi chuyển đổi dữ liệu. Medusa giải quyết bằng cách đóng băng mô hình gốc và gắn thêm $K$ đầu phân loại MLP nhẹ (Medusa heads) trên đỉnh biểu diễn ẩn cuối cùng $h_t$. Đầu 1 dự đoán token $t+1$, đầu 2 dự đoán token $t+2$, v.v. Các ứng viên được tổ hợp thành một cây ứng viên (tree-based attention) và được chính mô hình gốc thẩm định trong một lượt forward duy nhất, tăng tốc độ suy luận từ 2 đến 3 lần mà không cần mô hình phụ."
    },
    {
        "slug": "top08-trans-22-icl-implicit-gradient-descent",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "In-Context Learning",
            "Implicit Optimization",
            "Meta-Learning"
        ],
        "difficulty": 5,
        "question": "Các nghiên cứu giải thích cơ chế Học trong Ngữ cảnh (In-Context Learning - von Oswald et al. ICML 2023, Dai et al. ACL 2023) đã chứng minh mối liên hệ toán học bất ngờ nào giữa quá trình forward pass của Self-Attention và thuật toán tối ưu hóa?",
        "options": [
            [
                "A",
                "Các tầng Self-Attention trong Transformer ngầm thực hiện các bước cập nhật Giảm dốc Gradient (Implicit Gradient Descent) trên một mô hình tuyến tính nội tại, tối ưu hóa các mẫu ví dụ trong prompt ngay trong lượt tính toán forward"
            ],
            [
                "B",
                "Transformer học thuộc lòng vị trí các token thông qua băm không gian"
            ],
            [
                "C",
                "In-Context Learning hoàn toàn là sự trùng hợp ngẫu nhiên về mặt thống kê xác suất"
            ],
            [
                "D",
                "Transformer tự động cập nhật lại các trọng số bằng lan truyền ngược ngầm"
            ]
        ],
        "correct": "A",
        "explanation": "von Oswald et al. và Dai et al. chứng minh rằng phép toán chiếu của Self-Attention $\\Delta V = (W_V X) (W_K X)^T (W_Q x_{\\text{test}})$ có cấu trúc tương đương chính xác với công thức cập nhật tham số của hồi quy tuyến tính qua một bước Gradient Descent: $\\Delta W = -\\eta \\nabla L(W) = \\eta \\sum (y_i - W x_i) x_i^T$. Các tầng Transformer liên tiếp đóng vai trò như các bước lặp tối ưu hóa kế tiếp nhau. Nói cách khác, khi nhận vào các ví dụ few-shot trong ngữ cảnh, mô hình không chỉ tra cứu thông tin mà thực sự 'huấn luyện' một bộ phân loại nội tại ngay trong dòng kích hoạt forward."
    },
    {
        "slug": "top08-trans-23-self-consistency-chain-of-thought",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Self-Consistency",
            "Chain-of-Thought",
            "Reasoning"
        ],
        "difficulty": 3,
        "question": "Phương pháp Tính nhất quán tự thân (Self-Consistency - Wang et al., ICLR 2023) cải thiện đáng kể độ chính xác suy luận Chain-of-Thought (CoT) trên các bài toán số học và logic phức tạp bằng cách thay thế chiến lược giải mã tham lam (greedy decoding) bằng quy trình nào?",
        "options": [
            [
                "A",
                "Lấy mẫu ngẫu nhiên (sampling) nhiều chuỗi suy luận CoT độc lập khác nhau từ mô hình (ví dụ 40 chuỗi), sau đó chọn câu trả lời cuối cùng xuất hiện nhiều nhất (Majority Voting)"
            ],
            [
                "B",
                "Tăng chiều dài chuỗi suy luận lên gấp đôi bằng cách thêm các từ đệm"
            ],
            [
                "C",
                "Chỉ chọn chuỗi suy luận có độ phức tạp Perplexity thấp nhất"
            ],
            [
                "D",
                "Yêu cầu mô hình tự chấm điểm độ tin cậy từ 1 đến 10"
            ]
        ],
        "correct": "A",
        "explanation": "Trong các bài toán tư duy phức tạp, giải mã tham lam (greedy/temperature=0) chỉ tìm một con đường suy luận duy nhất, rất dễ bị sai lệch nếu một bước trung gian tính toán sai. Wang et al. dựa trên trực giác trực quan: Một bài toán tư duy phức tạp thường có nhiều con đường suy luận độc lập khác nhau cùng dẫn tới một đáp án chính xác duy nhất. Bằng cách bật nhiệt độ $T > 0$ lấy mẫu nhiều chuỗi lập luận đa dạng và thực hiện biểu quyết đa số (majority vote) trên câu trả lời kết luận cuối cùng, các con đường suy luận đúng sẽ hội tụ về cùng một kết quả và áp đảo các sai số ngẫu nhiên."
    },
    {
        "slug": "top08-trans-24-bigbird-sparse-attention",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "BigBird",
            "Sparse Attention",
            "Graph Theory"
        ],
        "difficulty": 4,
        "question": "Kiến trúc BigBird (Zaheer et al., NeurIPS 2020) chứng minh rằng cơ chế Sparse Attention có thể bảo toàn đầy đủ khả năng xấp xỉ phổ quát của Transformer chuẩn bằng cách kết hợp 3 mẫu liên kết đồ thị nào với độ phức tạp $O(N)$?",
        "options": [
            [
                "A",
                "Một tập hợp các token toàn cục (Global tokens), các kết nối lân cận cục bộ (Sliding Window tokens), và các kết nối ngẫu nhiên (Random tokens) dựa trên lý thuyết đồ thị mở rộng (Expander Graphs)"
            ],
            [
                "B",
                "Các kết nối chẵn lẻ, kết nối số nguyên tố, và kết nối nhị phân"
            ],
            [
                "C",
                "Chỉ sử dụng duy nhất các kết nối ngẫu nhiên phân phối đều"
            ],
            [
                "D",
                "Các kết nối hình sao và cây nhị phân cân bằng"
            ]
        ],
        "correct": "A",
        "explanation": "BigBird mô hình hóa ma trận Attention như một đồ thị có hướng giữa các token: (1) Cửa sổ trượt kích thước $w$ nắm bắt tính cục bộ không gian; (2) $r$ kết nối ngẫu nhiên đóng vai trò như đồ thị mở rộng ngẫu nhiên (Erdős–Rényi style expander graph), giúp rút ngắn đường đi ngắn nhất giữa hai nút bất kỳ trong đồ thị xuống bậc logarit $O(\\log N)$; (3) $g$ token toàn cục (như [CLS]) giao tiếp với mọi token khác. Zaheer et al. chứng minh về mặt toán học rằng đồ thị thưa này vừa thỏa mãn định lý xấp xỉ phổ quát Turing-complete vừa bảo toàn tính liên tục Lipschitz của Attention đầy đủ."
    },
    {
        "slug": "top08-trans-25-performer-favor-plus-kernel",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Performer",
            "Linear Attention",
            "Random Features"
        ],
        "difficulty": 5,
        "question": "Mô hình Performer (Choromanski et al., ICLR 2021) xấp xỉ cơ chế Softmax Attention chuẩn với độ phức tạp tuyến tính $O(N)$ bằng phương pháp FAVOR+ (Fast Attention Via Positive Orthogonal Random Features). Điểm mấu chốt để phương pháp này không bị mất ổn định số học (variance bùng nổ) là gì?",
        "options": [
            [
                "A",
                "Sử dụng các đặc trưng ngẫu nhiên trực giao DƯƠNG (Positive Random Features: $\\phi(x) > 0$), loại bỏ hoàn toàn các giá trị âm trong hàm xấp xỉ nhân để ngăn chặn mẫu số của phép chuẩn hóa Softmax bị âm hoặc bằng 0"
            ],
            [
                "B",
                "Thay thế hàm mũ bằng khai triển Taylor bậc 4"
            ],
            [
                "C",
                "Ép ma trận trực giao có định thức bằng 0"
            ],
            [
                "D",
                "Chỉ xấp xỉ nửa ma trận tam giác dưới"
            ]
        ],
        "correct": "A",
        "explanation": "Các phương pháp Random Fourier Features truyền thống (như Rahimi & Recht) dùng hàm sin/cos có thể nhận giá trị âm. Khi áp dụng cho Attention $D = \\sum \\phi(q) \\phi(k)^T$, việc xuất hiện các số âm có thể làm mẫu số của Softmax tiến tới 0 hoặc âm, gây ra sai số khổng lồ và mất ổn định lan truyền ngược. FAVOR+ phát minh ra hàm đặc trưng ngẫu nhiên dương: $\\phi(x) = \\frac{h(x)}{\\sqrt{M}} \\exp(\\omega^T x - \\frac{\\|x\\|^2}{2})$ với các vector $\\omega$ trực giao đôi một. Nhờ $\\phi(x) > 0$ ở mọi điểm, phép tính luôn bảo toàn tính chất xác suất dương của Softmax và xấp xỉ không chệch với phương sai cực thấp."
    },
    {
        "slug": "top08-trans-26-encoder-decoder-vs-decoder-only",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Model Architecture",
            "Decoder-Only",
            "Inductive Bias"
        ],
        "difficulty": 4,
        "question": "Tại sao kiến trúc Decoder-Only (như GPT, LLaMA) lại trở thành kiến trúc thống trị tuyệt đối trong kỷ nguyên Mô hình Ngôn ngữ Lớn (LLMs), vượt qua kiến trúc Encoder-Decoder (như T5) và Encoder-Only (như BERT)?",
        "options": [
            [
                "A",
                "Decoder-only áp dụng hàm mất mát nhân quả tự hồi quy đồng nhất trên mọi token (Next-token prediction), tối đa hóa khả năng tái sử dụng tính toán qua KV Cache, tự nhiên nhất cho học trong ngữ cảnh (In-Context Learning) và mở rộng quy mô (scaling laws) trơn tru nhất"
            ],
            [
                "B",
                "Decoder-only có số lượng phép tính FLOPs ít hơn Encoder 50% cho cùng một kích thước"
            ],
            [
                "C",
                "Decoder-only không cần ma trận nhúng từ vựng"
            ],
            [
                "D",
                "Kiến trúc Encoder-Decoder không thể chạy trên GPU song song"
            ]
        ],
        "correct": "A",
        "explanation": "Trong nghiên cứu 'What Language Model to Train at Scale?' (Wang et al., 2022), Decoder-only chứng minh sự vượt trội khi mở rộng: (1) Tính đồng nhất tuyệt đối: cả tiền huấn luyện, fine-tune và inference đều là một bài toán duy nhất $P(w_t | w_{<t})$; (2) Hiệu quả suy luận: không cần cross-attention phức tạp giữa hai khối mạng riêng biệt, tối ưu hóa tối đa cho cấu trúc bộ nhớ KV Cache; (3) Khả năng zero-shot và In-Context Learning: mô hình tự nhiên xem prompt và câu trả lời như một chuỗi liên tục duy nhất, dễ dàng thích ứng với mọi tác vụ mà không cần thiết kế lại đầu ra chuyên biệt."
    },
    {
        "slug": "top08-trans-27-ntk-aware-rope-scaling",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "NTK-Aware",
            "RoPE",
            "Context Extension"
        ],
        "difficulty": 5,
        "question": "Phương pháp NTK-aware Scaled RoPE giải quyết hiện tượng mất mát thông tin tần số cao của phép nội suy vị trí tuyến tính (Linear PI) bằng cách thay đổi cơ số góc $\\theta_i = b^{-2i/d}$ với cơ số mới $b'$ được tính như thế nào theo hệ số mở rộng ngữ cảnh $\\alpha$?",
        "options": [
            [
                "A",
                "$b' = b \\cdot \\alpha^{\\frac{d}{d - 2}}$, làm cho các chiều tần số thấp bị co giãn nhiều hơn trong khi các chiều tần số cao hầu như được giữ nguyên"
            ],
            [
                "B",
                "$b' = b / \\alpha$"
            ],
            [
                "C",
                "$b' = b^{\\alpha}$"
            ],
            [
                "D",
                "$b' = \\sqrt{\\alpha} \\cdot b$"
            ]
        ],
        "correct": "A",
        "explanation": "Dựa trên lý thuyết Neural Tangent Kernel (NTK), việc co giãn đồng đều tất cả các chiều (Linear PI: chia vị trí cho $\\alpha$) tương đương với việc nén dải tần số cao, làm mô hình không thể phân biệt trật tự của các từ liền kề. NTK-aware RoPE điều chỉnh cơ số $b$ (thường là $10000$) thành $b' = b \\cdot \\alpha^{d/(d-2)}$. Khi đó ở chiều thấp nhất ($i=0$), tỷ lệ thay đổi là $\\alpha^0 = 1$ (tần số cao nhất được giữ nguyên hoàn toàn); ở chiều cao nhất ($i=d/2-1$), tỷ lệ thay đổi đạt mức tối đa $\\alpha$. Nhờ vậy mô hình mở rộng ngữ cảnh mà không cần fine-tune hoặc chỉ cần vài bước hiệu chỉnh tối thiểu."
    },
    {
        "slug": "top08-trans-28-qlora-nf4-information-theoretic",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "QLoRA",
            "NF4",
            "Quantization"
        ],
        "difficulty": 5,
        "question": "Trong phương pháp QLoRA (Dettmers et al., NeurIPS 2023), kiểu dữ liệu 4-bit NormalFloat (NF4) được chứng minh là tối ưu về mặt lý thuyết thông tin (information-theoretically optimal) cho các trọng số mạng nơ-ron dựa trên nguyên lý nào?",
        "options": [
            [
                "A",
                "Các điểm lượng tử hóa được chọn sao cho mỗi khoảng chứa một lượng xác suất tích lũy bằng nhau ($1/16$) theo phân phối chuẩn tắc $\\mathcal{N}(0, 1)$, đảm bảo mỗi bit thông tin mang lượng entropy tối đa"
            ],
            [
                "B",
                "NF4 sử dụng 1 bit dấu, 2 bit số mũ và 1 bit định trị"
            ],
            [
                "C",
                "NF4 loại bỏ hoàn toàn các giá trị âm để tăng độ chính xác của số dương"
            ],
            [
                "D",
                "NF4 làm tròn trọng số theo các lũy thừa của 2"
            ]
        ],
        "correct": "A",
        "explanation": "Theo lý thuyết lượng tử hóa tối ưu (Sloane 1981), một kiểu dữ liệu đạt entropy cực đại khi tất cả các bin lượng tử hóa có xác suất rơi vào như nhau (Quantile Quantization). Vì các trọng số tiền huấn luyện của mạng nơ-ron luôn tuân theo phân phối chuẩn $\\mathcal{N}(0, \\sigma^2)$, NF4 tính toán chính xác 16 phân vị của phân phối chuẩn chuẩn tắc sao cho diện tích dưới đường cong hàm mật độ Gauss trong mỗi khoảng đúng bằng $1/16 = 0.0625$. Điều này đảm bảo không có bit nào bị lãng phí thông tin, vượt trội hơn kiểu dữ liệu số nguyên 4-bit (Int4) hay FP4 đồng khoảng cách."
    },
    {
        "slug": "top08-trans-29-length-generalization-relative-bias",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "Positional Encoding",
            "Length Generalization",
            "RPE"
        ],
        "difficulty": 4,
        "question": "Nghiên cứu về Khả năng tổng quát hóa theo độ dài (Length Generalization) chỉ ra rằng các mô hình sử dụng Mã hóa vị trí tuyệt đối (Absolute Positional Embedding - APE như BERT, GPT-2) thất bại hoàn toàn khi ngoại suy độ dài chuỗi, trong khi Mã hóa vị trí tương đối (Relative Positional Encodings như T5 bias, ALiBi) duy trì hiệu năng tốt. Nguyên nhân cốt lõi là gì?",
        "options": [
            [
                "A",
                "APE học các vector nhúng độc lập cho từng chỉ số vị trí tuyệt đối $0, 1, \\dots, L_{\\max}$; khi gặp vị trí $t > L_{\\max}$, vector nhúng chưa từng được cập nhật gradient trong quá trình huấn luyện, dẫn tới biểu diễn ngẫu nhiên phá hủy cơ chế Attention"
            ],
            [
                "B",
                "APE làm cho ma trận Attention trở thành ma trận suy biến"
            ],
            [
                "C",
                "APE có số lượng tham số lớn hơn RPE 100 lần"
            ],
            [
                "D",
                "RPE biến đổi toàn bộ câu văn thành vector hằng số"
            ]
        ],
        "correct": "A",
        "explanation": "Trong APE, mỗi chỉ số vị trí $i$ tương ứng với một hàng trong bảng tra cứu ma trận $W_{\\text{pos}} \\in \\mathbb{R}^{L_{\\max} \\times d}$. Các vị trí ngoài giới hạn huấn luyện $t > L_{\\max}$ hoặc không tồn tại trong từ điển vị trí (gây lỗi index error), hoặc là các vector khởi tạo ngẫu nhiên chưa từng được huấn luyện. Ngược lại, Relative Positional Encodings không gán nhãn vị trí tuyệt đối của token trong câu mà chỉ quan tâm đến khoảng cách tương đối $i - j$. Mối quan hệ giữa hai token cách nhau 2 từ ở vị trí 1000 cũng giống hệt như ở vị trí số 5, cho phép mô hình suy luận ổn định ở bất kỳ độ dài nào."
    },
    {
        "slug": "top08-trans-30-attention-sink-phenomenon",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Transformers & Attention",
        "tags": [
            "StreamingLLM",
            "Attention Sink",
            "Inference"
        ],
        "difficulty": 4,
        "question": "Hiện tượng 'Bồn hút chú ý' (Attention Sink Phenomenon - Xiao et al., ICLR 2024 / StreamingLLM) phát hiện điều gì về hành vi của mô hình Auto-regressive LLM đối với các token đầu tiên trong chuỗi?",
        "options": [
            [
                "A",
                "Mô hình luôn gán trọng số chú ý cực lớn cho các token đầu tiên của chuỗi (như token số 0) bất kể ý nghĩa ngữ nghĩa của chúng, đóng vai trò như một 'bồn xả' điểm số Softmax dư thừa; nếu xóa các token đầu này khỏi KV Cache, PPL của mô hình sẽ sụp đổ hoàn toàn"
            ],
            [
                "B",
                "Mô hình luôn bỏ qua các token đầu tiên và chỉ chú ý đến 5 token gần nhất"
            ],
            [
                "C",
                "Các token đầu tiên luôn có giá trị kích hoạt bằng 0"
            ],
            [
                "D",
                "Token đầu tiên chứa toàn bộ thông tin tóm tắt của toàn bộ văn bản"
            ]
        ],
        "correct": "A",
        "explanation": "Do tính chất của hàm Softmax (tổng các trọng số chú ý bắt buộc phải bằng 1), ngay cả khi tại một bước sinh token mô hình không cần chú ý đến bất kỳ ngữ cảnh nào trong quá khứ, nó vẫn bắt buộc phải dồn tổng điểm số 1.0 vào đâu đó. Vì token đầu tiên xuất hiện trong mọi bước tính attention của tất cả các token sau, mô hình tự động chọn các token ban đầu này làm 'bồn chứa chú ý' (Attention Sink) để đổ điểm số không cần thiết vào. Xiao et al. chỉ ra rằng trong việc tạo bộ nhớ đệm streaming vô hạn (StreamingLLM), chỉ cần giữ lại 4 token đầu tiên (sink tokens) kết hợp với cửa sổ trượt token gần nhất, LLM có thể sinh văn bản mượt mà tới hàng triệu token mà không bị sụp đổ."
    }
]
