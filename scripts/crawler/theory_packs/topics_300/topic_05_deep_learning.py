# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_05_deep_learning
Contains 30 verified questions with LaTeX math.
"""

TOPIC_05_QUESTIONS = [
    {
        "slug": "top05-dl-01-universal-approximation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Universal Approximation",
            "Cybenko",
            "Expressive Power"
        ],
        "difficulty": 4,
        "question": "Định lý xấp xỉ phổ quát (Universal Approximation Theorem - Cybenko 1989, Hornik 1991) phát biểu rằng một mạng nơ-ron truyền thẳng (feedforward) chỉ cần một tầng ẩn duy nhất với số lượng nơ-ron hữu hạn có thể xấp xỉ hàm liên tục tùy ý trên tập compact của $\\mathbb{R}^n$ với sai số bé tùy ý, với điều kiện tiên quyết nào đối với hàm kích hoạt $\\sigma$?",
        "options": [
            [
                "A",
                "$\\sigma$ là hàm liên tục và phi đa thức (non-polynomial)"
            ],
            [
                "B",
                "$\\sigma$ phải là hàm sigmoid hoặc tanh có đạo hàm bị chặn"
            ],
            [
                "C",
                "$\\sigma$ phải là hàm lồi trên toàn bộ miền xác định"
            ],
            [
                "D",
                "$\\sigma$ phải có tính chất chỉnh lưu tuyến tính như ReLU"
            ]
        ],
        "correct": "A",
        "explanation": "Theo định lý mở rộng của Leshno et al. (1993), điều kiện cần và đủ để mạng nơ-ron feedforward một tầng ẩn có khả năng xấp xỉ phổ quát mọi hàm liên tục trên không gian compact là hàm kích hoạt $\\sigma$ là hàm liên tục và KHÔNG PHẢI là đa thức (non-polynomial). Nếu $\\sigma$ là đa thức bậc $k$, tổ hợp tuyến tính các nơ-ron chỉ tạo ra đa thức bậc tối đa $k$, không thể xấp xỉ các hàm bậc cao hơn."
    },
    {
        "slug": "top05-dl-02-reverse-mode-vjp",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Automatic Differentiation",
            "Backpropagation",
            "VJP"
        ],
        "difficulty": 4,
        "question": "Tại sao thuật toán lan truyền ngược (Backpropagation) tương đương với Tự động vi phân chế độ đảo ngược (Reverse-mode Automatic Differentiation) thay vì chế độ thuận (Forward-mode) lại là lựa chọn tối ưu cho việc huấn luyện mạng nơ-ron sâu?",
        "options": [
            [
                "A",
                "Vì hàm mất mát có đầu ra là vô hướng ($m=1$) trong khi số lượng tham số đầu vào rất lớn ($n \\gg 1$), Reverse-mode tính toàn bộ gradient $\\nabla_w L$ chỉ trong 1 lượt lan truyền ngược với độ phức tạp $O(1)$ lượt tính forward"
            ],
            [
                "B",
                "Vì Forward-mode không thể tính được đạo hàm của các hàm kích hoạt không khả vi như ReLU"
            ],
            [
                "C",
                "Vì Reverse-mode không yêu cầu lưu trữ các giá trị kích hoạt (activations) của lượt forward trong bộ nhớ"
            ],
            [
                "D",
                "Vì Reverse-mode triệt tiêu hoàn toàn hiện tượng suy biến gradient"
            ]
        ],
        "correct": "A",
        "explanation": "Xét hàm $f: \\mathbb{R}^n \\to \\mathbb{R}^m$. Forward-mode tính tích Jacobian-Vector Product (JVP) với chi phí tỷ lệ với số chiều đầu vào $n$ (cần $n$ lượt duyệt forward). Reverse-mode tính Vector-Jacobian Product (VJP) với chi phí tỷ lệ với số chiều đầu ra $m$. Trong mạng nơ-ron, hàm mất mát là vô hướng ($m = 1$) còn số tham số có thể lên đến hàng triệu/hàng tỷ ($n \\sim 10^9$). Do đó Reverse-mode chỉ cần đúng 1 lượt backward để tính trọn vẹn gradient của tất cả $n$ tham số."
    },
    {
        "slug": "top05-dl-03-gelu-swish-activations",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Activation Functions",
            "GELU",
            "Swish"
        ],
        "difficulty": 3,
        "question": "Hàm kích hoạt GELU (Gaussian Error Linear Unit, Hendrycks & Gimpel, 2016) được sử dụng rộng rãi trong BERT và GPT có công thức định nghĩa là $\\text{GELU}(x) = x \\cdot \\Phi(x)$ với $\\Phi(x) = P(X \\le x), X \\sim \\mathcal{N}(0, 1)$. Ưu thế lý thuyết nổi bật của GELU so với ReLU là gì?",
        "options": [
            [
                "A",
                "GELU trơn mượt, khả vi vô hạn, có tính phi đơn điệu (non-monotonic) và giữ lại gradient âm nhỏ cho các giá trị âm, loại bỏ hiện tượng 'Dying ReLU'"
            ],
            [
                "B",
                "GELU chặn cả hai đầu trong khoảng $(-1, 1)$, giúp ngăn chặn hoàn toàn hiện tượng bùng nổ gradient"
            ],
            [
                "C",
                "GELU có thể tính toán nhanh hơn ReLU vì không có phép so sánh logic $\\max(0, x)$"
            ],
            [
                "D",
                "GELU là hàm tuyến tính hoàn toàn giúp mạng học nhanh hơn"
            ]
        ],
        "correct": "A",
        "explanation": "ReLU có đạo hàm bằng 0 khi $x < 0$, khiến nơ-ron có thể 'chết vĩnh viễn' nếu bị rơi vào vùng âm. Ngược lại, GELU có dạng $x \\cdot \\Phi(x)$, là hàm trơn khả vi mọi nơi. Tại vùng $x < 0$, GELU đạt cực tiểu tại $x \\approx -0.75$ với giá trị $\\approx -0.17$, mang tính phi đơn điệu. Tính chất này tạo ra gradient khác 0 cho các đầu vào âm nhỏ, giúp gradient tiếp tục chảy qua các nơ-ron và cải thiện đáng kể độ mượt của mặt mất mát."
    },
    {
        "slug": "top05-dl-04-kaiming-he-initialization",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Weight Initialization",
            "He Initialization",
            "ReLU"
        ],
        "difficulty": 4,
        "question": "Trong phương pháp khởi tạo Kaiming/He (He et al., 2015) dành cho mạng sử dụng hàm kích hoạt ReLU, phương sai của trọng số tầng thứ $l$ được chọn là $\\text{Var}(W_l) = \\frac{2}{n_{\\text{in}}}$. Hệ số số tử '2' xuất phát từ nguyên do toán học nào?",
        "options": [
            [
                "A",
                "Vì ReLU triệt tiêu một nửa phân phối tín hiệu (kỳ vọng $50\\%$ giá trị bị gán bằng 0 khi phân phối đối xứng quanh 0), làm giảm phương sai của tín hiệu sau kích hoạt xuống một nửa: $\\mathbb{E}[\\max(0, x)^2] = \\frac{1}{2} \\text{Var}(x)$"
            ],
            [
                "B",
                "Vì mạng cần tính toán cả lượt đi tới (forward) và lượt đi lui (backward)"
            ],
            [
                "C",
                "Vì trọng số được lấy từ phân phối chuẩn có 2 đuôi đối xứng"
            ],
            [
                "D",
                "Hệ số 2 là hằng số Euler làm tròn để đảm bảo bán kính phổ bằng 1"
            ]
        ],
        "correct": "A",
        "explanation": "Xét $y = W x$ với $W$ và $x$ độc lập, kỳ vọng 0. Sau tầng kích hoạt ReLU, $z = \\max(0, y)$. Giả sử phân phối của $y$ đối xứng quanh 0, ta có $\\mathbb{E}[z^2] = \\int_0^\\infty y^2 p(y) dy = \\frac{1}{2} \\mathbb{E}[y^2] = \\frac{1}{2} n_{\\text{in}} \\text{Var}(W) \\text{Var}(x)$. Để phương sai tín hiệu không bị co cụm hay bùng nổ qua các tầng, ta cần $\\text{Var}(z) = \\text{Var}(x)$, tương đương $\\frac{1}{2} n_{\\text{in}} \\text{Var}(W) = 1 \\iff \\text{Var}(W) = \\frac{2}{n_{\\text{in}}}$."
    },
    {
        "slug": "top05-dl-05-gradient-clipping",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Optimization",
            "Gradient Clipping",
            "Exploding Gradients"
        ],
        "difficulty": 3,
        "question": "Kỹ thuật cắt gradient theo chuẩn L2 (L2 Norm Gradient Clipping) cập nhật vector gradient $g$ theo quy tắc $g \\leftarrow g \\cdot \\frac{\\tau}{\\max(\\tau, \\|g\\|_2)}$ với ngưỡng $\\tau > 0$. Ưu điểm hình học quan trọng nhất của phép biến đổi này so với việc cắt từng phần tử (value clipping) là gì?",
        "options": [
            [
                "A",
                "Bảo toàn chính xác hướng của vector gradient trong không gian tham số, chỉ thay đổi độ dài bước nhảy khi vượt ngưỡng"
            ],
            [
                "B",
                "Đưa chuẩn của gradient về chính xác bằng 0 khi gặp ngoại lai"
            ],
            [
                "C",
                "Làm cho ma trận Hessian trở nên đối xứng và xác định dương"
            ],
            [
                "D",
                "Tự động tăng tốc độ học khi độ dốc của mặt mất mát quá phẳng"
            ]
        ],
        "correct": "A",
        "explanation": "Khi cắt từng phần tử $g_i = \\text{clip}(g_i, -c, c)$, hướng của vector gradient bị bẻ cong lệch khỏi hướng giảm dốc nhất ban đầu. Ngược lại, phép chuẩn hóa theo chuẩn $g \\leftarrow g \\cdot \\frac{\\tau}{\\|g\\|_2}$ (khi $\\|g\\| > \\tau$) chỉ chia vector cho một đại lượng vô hướng dương, do đó hướng $\\frac{g}{\\|g\\|}$ hoàn toàn không đổi, giữ nguyên tính đúng đắn của phương pháp giảm dốc."
    },
    {
        "slug": "top05-dl-06-batch-norm-loss-landscape",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Batch Normalization",
            "Loss Landscape",
            "Optimization"
        ],
        "difficulty": 4,
        "question": "Nghiên cứu của Santurkar et al. (NeurIPS 2018 - 'How Does Batch Normalization Help Optimization?') đã chứng minh bằng thực nghiệm và lý thuyết rằng tác nhân chủ yếu giúp Batch Normalization tăng tốc huấn luyện KHÔNG PHẢI là giảm 'Internal Covariate Shift', mà là cơ chế nào?",
        "options": [
            [
                "A",
                "Làm phẳng và mượt mặt mất mát (Loss Landscape Smoothness), giảm hằng số Lipschitz của hàm mất mát và gradient, giúp gradient có tính dự báo cao hơn"
            ],
            [
                "B",
                "Tạo ra tính trực giao hoàn hảo giữa các kênh đặc trưng"
            ],
            [
                "C",
                "Tự động thay thế vai trò của các hàm kích hoạt phi tuyến"
            ],
            [
                "D",
                "Thu nhỏ không gian nghiệm để loại bỏ hoàn toàn các điểm yên ngựa"
            ]
        ],
        "correct": "A",
        "explanation": "Santurkar et al. chứng minh rằng ngay cả khi chủ động bổ sung nhiễu phân phối (gây ra Covariate Shift lớn), mạng có BN vẫn hội tụ tốt. Về mặt giải tích, BN làm cho gradient $\\nabla L$ và ma trận Hessian $\\nabla^2 L$ ổn định hơn nhiều: chặn trên hằng số Lipschitz $\\beta$ của hàm mất mát nhỏ hơn đáng kể, triệt tiêu các thung lũng dốc đứng. Điều này cho phép sử dụng tốc độ học (learning rate) lớn hơn mà không lo bị phân kỳ."
    },
    {
        "slug": "top05-dl-07-layer-norm-vs-batch-norm",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Layer Normalization",
            "Batch Normalization",
            "Transformers"
        ],
        "difficulty": 3,
        "question": "Tại sao Layer Normalization (Ba, Kiros & Hinton, 2016) là chuẩn mực thay thế cho Batch Normalization trong các mô hình Transformer và chuỗi tuần tự?",
        "options": [
            [
                "A",
                "LayerNorm tính trung bình và phương sai trên toàn bộ chiều đặc trưng (hidden dimension) của từng mẫu độc lập, hoàn toàn không phụ thuộc vào kích thước batch và không bị ảnh hưởng bởi độ dài câu thay đổi"
            ],
            [
                "B",
                "LayerNorm không cần các tham số khả học $\\gamma$ và $\\beta$ như BatchNorm"
            ],
            [
                "C",
                "LayerNorm có thể huấn luyện nhanh hơn BatchNorm trên phần cứng GPU 10 lần"
            ],
            [
                "D",
                "LayerNorm ép phân phối của mọi token trong batch về cùng một giá trị trung bình"
            ]
        ],
        "correct": "A",
        "explanation": "BatchNorm chuẩn hóa dọc theo trục batch ($N$), đòi hỏi kích thước batch đủ lớn và gặp khó khăn khi các câu có độ dài thay đổi (padding tokens làm méo thống kê batch). LayerNorm chuẩn hóa dọc theo trục đặc trưng ($D$) độc lập cho từng vị trí token và từng mẫu riêng biệt: $\\mu = \\frac{1}{D} \\sum_{j=1}^D x_{b, t, j}$. Do đó hành vi trong lúc huấn luyện và kiểm thử là hoàn toàn nhất quán, chạy hoàn hảo ngay cả với batch size = 1 hoặc câu có độ dài động."
    },
    {
        "slug": "top05-dl-08-spectral-normalization-gan",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Spectral Normalization",
            "Lipschitz",
            "GAN"
        ],
        "difficulty": 4,
        "question": "Trong huấn luyện mô hình GAN (Miyato et al., 2018), Spectral Normalization áp dụng phép chuẩn hóa ma trận trọng số $W_{\\text{SN}} = \\frac{W}{\\sigma(W)}$ với $\\sigma(W)$ là giá trị suy biến lớn nhất của $W$. Phép chuẩn hóa này đảm bảo tính chất toán học nào cho mạng Discriminator?",
        "options": [
            [
                "A",
                "Khống chế hằng số Lipschitz của toán tử affine không vượt quá 1 (1-Lipschitz continuity), ngăn chặn sự bùng nổ gradient và ổn định huấn luyện theo khoảng cách Wasserstein"
            ],
            [
                "B",
                "Làm cho ma trận trọng số $W$ trở thành ma trận trực giao ($W^T W = I$)"
            ],
            [
                "C",
                "Đảm bảo tất cả các trị riêng của $W$ đều là số thực dương"
            ],
            [
                "D",
                "Triệt tiêu thành phần mode collapse trong Generator"
            ]
        ],
        "correct": "A",
        "explanation": "Chuẩn phổ của ma trận trọng số $\\|W\\|_2 = \\sigma_{\\max}(W) = \\sup_{h \\ne 0} \\frac{\\|W h\\|_2}{\\|h\\|_2}$. Khi chia ma trận cho $\\sigma(W)$, ta có $\\|W_{\\text{SN}}\\|_2 = 1$. Kết hợp với các hàm kích hoạt 1-Lipschitz (như ReLU, LeakyReLU), theo quy tắc hàm hợp, toàn bộ mạng nơ-ron sẽ thỏa mãn điều kiện 1-Lipschitz toàn cục $\\|f(x) - f(y)\\| \\le \\|x - y\\|$. Điều kiện này là cốt lõi theo định lý đối ngẫu Kantorovich-Rubinstein để Wasserstein GAN hội tụ ổn định."
    },
    {
        "slug": "top05-dl-09-adamw-decoupled-weight-decay",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "AdamW",
            "Weight Decay",
            "L2 Regularization"
        ],
        "difficulty": 4,
        "question": "Loshchilov & Hutter (ICLR 2019) chỉ ra rằng việc thêm L2 regularization vào hàm mất mát trong thuật toán Adam thông thường KHÔNG tương đương với Weight Decay chuẩn. Điểm khác biệt mấu chốt của AdamW (Decoupled Weight Decay) là gì?",
        "options": [
            [
                "A",
                "AdamW trừ trực tiếp lượng suy giảm trọng số $\\eta \\lambda w_t$ vào trọng số ở bước cập nhật cuối cùng, không cộng $\\lambda w$ vào gradient trước khi chia cho $\\sqrt{v_t} + \\epsilon$"
            ],
            [
                "B",
                "AdamW sử dụng chuẩn L1 thay vì L2 để tạo ra trọng số thưa"
            ],
            [
                "C",
                "AdamW đặt hệ số decay $\\lambda = 0$ trong suốt giai đoạn warm-up"
            ],
            [
                "D",
                "AdamW chỉ áp dụng weight decay lên các tham số bias"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Adam chuẩn với L2 penalty, gradient có thêm số hạng $\\lambda w$: $g_t \\leftarrow \\nabla L + \\lambda w$. Khi chia cho $\\sqrt{v_t}$, các trọng số có gradient lịch sử lớn ($v_t$ lớn) sẽ bị phạt ít hơn, trong khi các trọng số ít được cập nhật ($v_t$ nhỏ) lại bị phạt nặng hơn. AdamW tách rời (decouple) weight decay: cập nhật tham số theo công thức $w_{t+1} = (1 - \\eta_t \\lambda) w_t - \\alpha_t \\frac{\\hat{m}_t}{\\sqrt{\\hat{v}_t} + \\epsilon}$, đảm bảo tốc độ suy giảm trọng số độc lập hoàn toàn với độ lớn của gradient thích nghi."
    },
    {
        "slug": "top05-dl-10-adam-bias-correction",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Adam",
            "Bias Correction",
            "Optimization"
        ],
        "difficulty": 4,
        "question": "Trong thuật toán Adam (Kingma & Ba, 2014), các ước lượng moment bậc 1 và bậc 2 được hiệu chỉnh chệch theo công thức $\\hat{m}_t = \\frac{m_t}{1 - \\beta_1^t}$ và $\\hat{v}_t = \\frac{v_t}{1 - \\beta_2^t}$. Tại sao hệ số hiệu chỉnh $1 - \\beta^t$ là cần thiết ở các bước lặp đầu tiên?",
        "options": [
            [
                "A",
                "Vì $m_0$ và $v_0$ được khởi tạo bằng 0, ước lượng trung bình động bị chệch nghiêm trọng về phía 0 khi $t$ còn nhỏ; chia cho $(1 - \\beta^t)$ giúp ước lượng trở thành không chệch $\\mathbb{E}[\\hat{m}_t] = \\mathbb{E}[g_t]$"
            ],
            [
                "B",
                "Để ngăn chặn tốc độ học bị phân kỳ về vô cùng ở bước khởi đầu"
            ],
            [
                "C",
                "Để bù trừ sự sai lệch do làm tròn số học dấu phẩy động FP16"
            ],
            [
                "D",
                "Để đảm bảo ma trận hiệp phương sai luôn dương"
            ]
        ],
        "correct": "A",
        "explanation": "Khai triển truy hồi: $m_t = (1 - \\beta_1) \\sum_{i=1}^t \\beta_1^{t-i} g_i$. Lấy kỳ vọng hai vế (giả sử gradient xuất phát từ cùng phân phối với kỳ vọng $\\mathbb{E}[g]$): $\\mathbb{E}[m_t] = \\mathbb{E}[g] (1 - \\beta_1) \\sum_{i=1}^t \\beta_1^{t-i} = \\mathbb{E}[g] (1 - \\beta_1) \\frac{1 - \\beta_1^t}{1 - \\beta_1} = \\mathbb{E}[g] (1 - \\beta_1^t)$. Vì $\\beta_1 = 0.9$, ở $t=1$ ta có $1 - \\beta_1^1 = 0.1$, tức $m_1$ chỉ bằng 10% giá trị thực. Chia cho $1 - \\beta_1^t$ đưa kỳ vọng về chính xác $\\mathbb{E}[g_t]$."
    },
    {
        "slug": "top05-dl-11-mc-dropout-uncertainty",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Monte Carlo Dropout",
            "Bayesian Deep Learning",
            "Uncertainty"
        ],
        "difficulty": 4,
        "question": "Phương pháp Monte Carlo Dropout (Gal & Ghahramani, ICML 2016) cho phép ước lượng độ bất định nhận thức (epistemic uncertainty) của mạng nơ-ron sâu bằng cách nào trong giai đoạn suy luận (inference)?",
        "options": [
            [
                "A",
                "Duy trì kích hoạt Dropout trong lúc suy luận và thực hiện $T$ lượt forward pass độc lập, sau đó tính phương sai của các đầu ra dự báo $\\frac{1}{T}\\sum (\\hat{y}_t - \\bar{y})^2$"
            ],
            [
                "B",
                "Tính đạo hàm bậc 2 của hàm mất mát theo trọng số để xấp xỉ ma trận thông tin Fisher"
            ],
            [
                "C",
                "Nhân trọng số với xác suất giữ lại $(1-p)$ một lần duy nhất tại inference"
            ],
            [
                "D",
                "Huấn luyện đồng thời $K$ mô hình độc lập với các hạt giống ngẫu nhiên khác nhau"
            ]
        ],
        "correct": "A",
        "explanation": "Gal & Ghahramani chứng minh rằng một mạng nơ-ron có Dropout ở mọi tầng tương đương về mặt toán học với một phép xấp xỉ biến phân (variational approximation) của một Quá trình Gauss sâu (Deep Gaussian Process). Bằng cách bật Dropout lúc inference và lấy mẫu $T$ lần forward, các đầu ra $\\{\\hat{y}^{(1)}, \\dots, \\hat{y}^{(T)}\\}$ là các mẫu rút ra từ phân phối hậu nghiệm của mô hình. Phương sai của tập mẫu này định lượng trực tiếp độ bất định mô hình (Epistemic/Model Uncertainty)."
    },
    {
        "slug": "top05-dl-12-deep-double-descent",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Double Descent",
            "Overparameterization",
            "Generalization"
        ],
        "difficulty": 4,
        "question": "Hiện tượng 'Suy giảm kép' (Deep Double Descent - Belkin et al. 2019, Nakkiran et al. 2020) thách thức lý thuyết đánh đổi Bias-Variance cổ điển như thế nào khi độ phức tạp/kích thước mô hình vượt qua ngưỡng nội suy (interpolation threshold)?",
        "options": [
            [
                "A",
                "Khi số tham số bằng đúng số mẫu (ngưỡng nội suy), sai số kiểm thử đạt đỉnh cực đại; nhưng khi mô hình siêu tham số hóa ($P \\gg N$), sai số kiểm thử lại tiếp tục giảm xuống mức thấp hơn cả mô hình tối ưu cổ điển"
            ],
            [
                "B",
                "Mô hình càng nhiều tham số thì sai số huấn luyện và sai số kiểm thử đều tăng lên gấp đôi"
            ],
            [
                "C",
                "Sai số kiểm thử luôn có dạng chữ U với duy nhất một điểm cực tiểu toàn cục"
            ],
            [
                "D",
                "Hiện tượng chỉ xảy ra khi sử dụng hàm kích hoạt phi tuyến dạng bậc thang"
            ]
        ],
        "correct": "A",
        "explanation": "Theo thống kê cổ điển, khi mô hình quá phức tạp, variance bùng nổ dẫn tới overfitting (đường chữ U). Tuy nhiên trong Deep Learning, tại 'ngưỡng nội suy' (interpolation boundary - nơi mô hình vừa đủ số tham số để đạt 0 training error), nghiệm bị ép buộc gò bó khiến chuẩn của nghiệm $\\|w\\|$ bùng nổ, tạo ra đỉnh sai số kiểm thử. Khi số tham số tiếp tục tăng vượt bậc ($P \\gg N$), không gian nghiệm đạt 0 training error trở nên vô hạn; thuật toán tối ưu (SGD) ngầm định chọn nghiệm có chuẩn nhỏ nhất (minimum-norm interpolator), giúp mặt hàm trơn mượt trở lại và tổng quát hóa tốt hơn (descent thứ hai)."
    },
    {
        "slug": "top05-dl-13-resnet-gradient-highway",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "ResNet",
            "Skip Connections",
            "Vanishing Gradients"
        ],
        "difficulty": 4,
        "question": "Xét khối Residual $x_{l+1} = x_l + \\mathcal{F}(x_l, W_l)$. Dưới góc độ giải tích lan truyền ngược, tại sao kết nối đồng nhất (Identity Shortcut) giải quyết triệt để vấn đề suy biến gradient khi mạng sâu tới hàng trăm tầng?",
        "options": [
            [
                "A",
                "Đạo hàm theo tầng nông có dạng $\\frac{\\partial L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\left( I + \\frac{\\partial}{\\partial x_l} \\sum_{i=l}^{L-1} \\mathcal{F}_i \\right)$, số hạng đơn vị $I$ đảm bảo gradient luôn có một đường truyền trực tiếp không bị triệt tiêu về 0"
            ],
            [
                "B",
                "Kết nối tắt biến ma trận trọng số thành ma trận chéo"
            ],
            [
                "C",
                "Hàm phần dư $\\mathcal{F}$ luôn có đạo hàm bằng 0 ở mọi điểm"
            ],
            [
                "D",
                "Shortcut ép các giá trị kích hoạt nằm trong khoảng $[0, 1]$"
            ]
        ],
        "correct": "A",
        "explanation": "Bằng cách khai triển đệ quy: $x_L = x_l + \\sum_{i=l}^{L-1} \\mathcal{F}(x_i, W_i)$. Khi tính đạo hàm theo quy tắc chuỗi: $\\frac{\\partial L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\frac{\\partial x_L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\left( I + \\frac{\\partial}{\\partial x_l} \\sum_{i=l}^{L-1} \\mathcal{F}_i \\right)$. Ngay cả khi thành phần đạo hàm của các tầng sâu $\\frac{\\partial \\mathcal{F}}{\\partial x}$ tiến về 0, sự hiện diện của ma trận đơn vị $I$ đảm bảo gradient $\\frac{\\partial L}{\\partial x_L}$ từ tầng cao nhất được bảo toàn và truyền thẳng ngược về tầng $l$ mà không bị suy biến dạng tích chuỗi ma trận."
    },
    {
        "slug": "top05-dl-14-densenet-growth-rate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "DenseNet",
            "Growth Rate",
            "Feature Reuse"
        ],
        "difficulty": 3,
        "question": "Trong kiến trúc DenseNet (Huang et al., CVPR 2017), tham số 'Growth Rate' ($k$) đại diện cho đại lượng nào và cơ chế kết nối giữa các tầng khác ResNet như thế nào?",
        "options": [
            [
                "A",
                "$k$ là số lượng kênh đặc trưng (feature maps) mà mỗi tầng tạo ra; DenseNet nối ghép (concatenate) đặc trưng của tất cả các tầng trước đó thay vì cộng (addition) như ResNet"
            ],
            [
                "B",
                "$k$ là tỷ lệ mở rộng số lượng nơ-ron sau mỗi tầng pooling"
            ],
            [
                "C",
                "$k$ là số lượng tầng tối đa trong một khối dense"
            ],
            [
                "D",
                "$k$ là hệ số suy giảm tốc độ học trong quá trình huấn luyện"
            ]
        ],
        "correct": "A",
        "explanation": "Trong DenseNet, đầu vào của tầng thứ $l$ là phép ghép nối (channel concatenation) toàn bộ đầu ra của các tầng từ $0$ đến $l-1$: $x_l = H_l([x_0, x_1, \\dots, x_{l-1}])$. Mỗi tầng $H_l$ sinh ra đúng $k$ bản đồ đặc trưng mới ($k$ được gọi là growth rate, thường nhỏ như 12 hoặc 32). Điều này thúc đẩy tái sử dụng đặc trưng tối đa (feature reuse) và gradient lan truyền trực tiếp tới tất cả các tầng."
    },
    {
        "slug": "top05-dl-15-lstm-cec-additive-state",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "LSTM",
            "Constant Error Carousel",
            "Cell State"
        ],
        "difficulty": 4,
        "question": "Cơ chế cốt lõi nào trong kiến trúc Long Short-Term Memory (LSTM - Hochreiter & Schmidhuber, 1997) giải quyết hiện tượng triệt tiêu gradient qua thời gian dài của mạng RNN truyền thống?",
        "options": [
            [
                "A",
                "Trục trạng thái ô nhớ (Cell State) cập nhật theo cơ chế cộng tuyến tính $C_t = f_t \\odot C_{t-1} + i_t \\odot \\tilde{C}_t$, đóng vai trò như một vòng chuyền lỗi liên tục (Constant Error Carousel - CEC)"
            ],
            [
                "B",
                "Cổng quên (Forget Gate) luôn được cố định bằng 1 trong suốt quá trình huấn luyện"
            ],
            [
                "C",
                "Thay thế hoàn toàn phép nhân ma trận trọng số bằng phép tích chập 1D"
            ],
            [
                "D",
                "Sử dụng hàm kích hoạt tuyến tính $f(x) = x$ cho cổng đầu ra"
            ]
        ],
        "correct": "A",
        "explanation": "Trong RNN chuẩn, $h_t = \\tanh(W h_{t-1})$, đạo hàm lan truyền qua thời gian nhân dồn ma trận trọng số $W^T \\text{diag}(1 - h^2)$, dẫn tới phân rã hàm mũ khi độ dài chuỗi lớn. Trong LSTM, trạng thái ô nhớ cập nhật theo phép cộng: $\\frac{\\partial C_t}{\\partial C_{t-1}} = f_t$. Khi cổng quên $f_t \\approx 1$, đạo hàm $\\frac{\\partial C_t}{\\partial C_{t-1}} = 1$, lỗi có thể truyền ngược vô hạn bước thời gian mà không bị suy giảm theo cấp số nhân (Constant Error Carousel)."
    },
    {
        "slug": "top05-dl-16-gru-vs-lstm-parameters",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "GRU",
            "LSTM",
            "Parameter Count"
        ],
        "difficulty": 3,
        "question": "Cho một tầng RNN có kích thước đầu vào $d$ và kích thước trạng thái ẩn $h$. Bỏ qua tham số bias, tỷ số giữa số lượng tham số của một tầng GRU so với một tầng LSTM là bao nhiêu?",
        "options": [
            [
                "A",
                "$\\frac{3(dh + h^2)}{4(dh + h^2)} = \\frac{3}{4}$"
            ],
            [
                "B",
                "$\\frac{2}{3}$"
            ],
            [
                "C",
                "$\\frac{1}{2}$"
            ],
            [
                "D",
                "$\\frac{4}{5}$"
            ]
        ],
        "correct": "A",
        "explanation": "LSTM gồm 4 thành phần tuyến tính chính: Cổng quên ($f$), Cổng vào ($i$), Trạng thái ứng viên ($\\tilde{C}$), Cổng ra ($o$). Mỗi thành phần có kích thước ma trận $[h \\times d]$ và $[h \\times h]$, tổng cộng $4(dh + h^2)$. GRU gộp lại chỉ còn 3 thành phần: Cổng cập nhật ($z$), Cổng đặt lại ($r$), và Trạng thái ứng viên ($\\tilde{h}$), tổng cộng $3(dh + h^2)$. Do đó tỷ số tham số chính xác là $3/4$ (ít hơn 25% tham số)."
    },
    {
        "slug": "top05-dl-17-mixed-precision-loss-scaling",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Mixed Precision",
            "FP16",
            "Loss Scaling"
        ],
        "difficulty": 4,
        "question": "Trong huấn luyện độ chính xác hỗn hợp (Mixed Precision Training FP16 - Micikevicius et al., ICLR 2018), tại sao kỹ thuật 'Loss Scaling' là bắt buộc đối với định dạng FP16?",
        "options": [
            [
                "A",
                "Định dạng FP16 có dải biểu diễn số mũ hẹp (số dương nhỏ nhất có thể biểu diễn khoảng $2^{-24} \\approx 6 \\times 10^{-8}$); nhiều gradient có độ lớn nhỏ hơn ngưỡng này sẽ bị tràn dưới (underflow) về 0 nếu không được nhân phóng đại trước khi backward"
            ],
            [
                "B",
                "Để tăng tốc độ nhân ma trận của lõi Tensor Cores trên GPU"
            ],
            [
                "C",
                "Để ép các giá trị kích hoạt nằm trong khoảng khả dụng của hàm sigmoid"
            ],
            [
                "D",
                "Vì FP16 không hỗ trợ số âm"
            ]
        ],
        "correct": "A",
        "explanation": "Trong FP16 (5 bit số mũ, 10 bit phần định trị), số chuẩn nhỏ nhất là $2^{-14} \\approx 6.1 \\times 10^{-5}$ và số dưới chuẩn nhỏ nhất là $2^{-24} \\approx 5.96 \\times 10^{-8}$. Khi huấn luyện mạng sâu, phần lớn các gradient có giá trị rất nhỏ nằm dưới ngưỡng $2^{-24}$, dẫn tới hiện tượng triệt tiêu về 0 (underflow) khiến mạng không học được. Loss scaling nhân giá trị mất mát với một hệ số lớn $S$ (ví dụ $1024$), đẩy toàn bộ phổ gradient vào khoảng biểu diễn được của FP16, sau đó chia lại cho $S$ trước khi cập nhật trọng số FP32."
    },
    {
        "slug": "top05-dl-18-knowledge-distillation-soft-targets",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Knowledge Distillation",
            "Dark Knowledge",
            "Softmax Temperature"
        ],
        "difficulty": 4,
        "question": "Trong kỹ thuật Chưng cất tri thức (Knowledge Distillation - Hinton et al., 2015), hàm softmax với nhiệt độ $T$ được định nghĩa $q_i = \\frac{\\exp(z_i / T)}{\\sum_j \\exp(z_j / T)}$. Khi $T \\to \\infty$, mối quan hệ giữa hàm mất mát chưng cất $D_{KL}(p_{\\text{teacher}} \\| q_{\\text{student}})$ và sai số toàn phương MSE của các logits là gì?",
        "options": [
            [
                "A",
                "Gradient của hàm mất mát chưng cất tiệm cận tương đương với gradient của hàm mất mát MSE giữa các logits không chuẩn hóa: $\\nabla_{z_s} L \\approx \\frac{1}{2 T^2} (z_s - z_t)$"
            ],
            [
                "B",
                "Hàm mất mát tiệm cận về hàm Cross-Entropy nhãn cứng 0-1"
            ],
            [
                "C",
                "Gradient bị triệt tiêu hoàn toàn về 0 với mọi giá trị logits"
            ],
            [
                "D",
                "Học sinh hoàn toàn bỏ qua tín hiệu từ giáo viên"
            ]
        ],
        "correct": "A",
        "explanation": "Khai triển Taylor của $\\exp(z_i / T)$ khi $T$ rất lớn: $\\exp(z_i / T) \\approx 1 + \\frac{z_i}{T}$. Khi đó phân phối xác suất mềm $q_i \\approx \\frac{1 + z_i / T}{C + \\sum z_j / T} \\approx \\frac{1}{C} (1 + \\frac{z_i - \\bar{z}}{T})$. Đạo hàm của $D_{KL}$ theo logit $z_{s, i}$ khi $T$ lớn trở thành: $\\frac{\\partial L_{KD}}{\\partial z_{s, i}} \\approx \\frac{1}{T} (q_i - p_i) \\approx \\frac{1}{T^2 C} (z_{s, i} - z_{t, i})$, giả sử các logits đã được chuẩn hóa tâm. Do đó ở nhiệt độ cao, Knowledge Distillation phạt tỷ lệ thuận với hiệu số bình phương giữa các logits của giáo viên và học sinh."
    },
    {
        "slug": "top05-dl-19-lottery-ticket-hypothesis",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Pruning",
            "Lottery Ticket Hypothesis",
            "Model Compression"
        ],
        "difficulty": 4,
        "question": "Giả thuyết Vé số độc đắc (The Lottery Ticket Hypothesis - Frankle & Carbin, ICLR 2019) phát biểu điều gì về các mạng con thưa (sparse subnetworks) bên trong một mạng nơ-ron ngẫu nhiên dày đặc?",
        "options": [
            [
                "A",
                "Một mạng nơ-ron ngẫu nhiên dày đặc luôn chứa một mạng con thưa ('vé trúng thưởng') mà khi được huấn luyện độc lập từ giá trị khởi tạo ban đầu (initialization weights), nó có thể đạt độ chính xác tương đương mạng gốc sau số vòng lặp tương đương"
            ],
            [
                "B",
                "Mạng con thưa chỉ có thể học tốt nếu được khởi tạo lại với trọng số ngẫu nhiên mới hoàn toàn"
            ],
            [
                "C",
                "Tỷ lệ cắt tỉa trọng số tối đa có thể đạt được luôn nhỏ hơn $50\\%$"
            ],
            [
                "D",
                "Mọi mạng nơ-ron bất kỳ đều có thể nén về 1 nơ-ron duy nhất mà không mất thông tin"
            ]
        ],
        "correct": "A",
        "explanation": "Nội dung cốt lõi của Lottery Ticket Hypothesis: Một mạng dày đặc khởi tạo ngẫu nhiên chứa một mạng con ('winning ticket') khi được giữ nguyên kiến trúc kết nối thưa và RESET về chính xác bộ trọng số ban đầu $W_0$ (trước khi huấn luyện), nó có thể đạt độ chính xác tương đương mạng dày đặc ban đầu. Nếu ta khởi tạo lại mạng con thưa này bằng một bộ trọng số ngẫu nhiên khác ($W_0'$), nó sẽ không thể học hiệu quả, chứng minh vai trò kết hợp giữa cấu trúc thưa và điểm khởi đầu phù hợp."
    },
    {
        "slug": "top05-dl-20-qat-straight-through-estimator",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Quantization",
            "QAT",
            "Straight-Through Estimator"
        ],
        "difficulty": 4,
        "question": "Trong Huấn luyện Nhận thức Lượng tử hóa (Quantization-Aware Training - QAT), toán tử làm tròn số nguyên $q = \\text{round}(w)$ có đạo hàm bằng 0 ở mọi nơi (và không khả vi tại các bước nhảy). Thuật toán Straight-Through Estimator (STE - Bengio et al., 2013) giải quyết vấn đề này trong lượt backward như thế nào?",
        "options": [
            [
                "A",
                "Gán xấp xỉ đạo hàm của toán tử làm tròn bằng toán tử đồng nhất: $\\frac{\\partial q}{\\partial w} \\approx 1$ trong khoảng giá trị hợp lệ, cho phép gradient truyền thẳng qua mà không bị triệt tiêu"
            ],
            [
                "B",
                "Thay thế hàm round bằng hàm sigmoid trong lượt backward"
            ],
            [
                "C",
                "Sử dụng đạo hàm số hữu hạn $\\frac{f(w+\\epsilon) - f(w-\\epsilon)}{2\\epsilon}$ tại mỗi bước lặp"
            ],
            [
                "D",
                "Ngừng cập nhật trọng số và chỉ cập nhật ngưỡng lượng tử hóa"
            ]
        ],
        "correct": "A",
        "explanation": "Toán tử làm tròn $\\text{round}(x)$ là hàm bậc thang rời rạc, có đạo hàm bằng 0 hầu khắp nơi (hầu như không tạo gradient để cập nhật). STE định nghĩa: Trong lượt forward tính giá trị lượng tử hóa $q = \\text{round}(w)$, nhưng trong lượt backward gán $\\frac{\\partial L}{\\partial w} = \\frac{\\partial L}{\\partial q} \\cdot 1$ (với điều kiện $w$ nằm trong khoảng kẹp $[-c, c]$). Điều này cho phép gradient chảy thẳng về cập nhật trọng số dấu phẩy động cơ bản (latent float weights)."
    },
    {
        "slug": "top05-dl-21-simclr-nt-xent-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Self-Supervised Learning",
            "SimCLR",
            "Contrastive Loss"
        ],
        "difficulty": 4,
        "question": "Trong khung học tương phản SimCLR (Chen et al., ICML 2020), hàm mất mát Normalized Temperature-scaled Cross Entropy (NT-Xent) cho một cặp tăng cường dương $(i, j)$ được định nghĩa là $\\ell_{i, j} = -\\log \\frac{\\exp(\\text{sim}(z_i, z_j)/\\tau)}{\\sum_{k=1}^{2N} \\mathbb{I}(k \\ne i) \\exp(\\text{sim}(z_i, z_k)/\\tau)}$. Mục tiêu hình học của hàm mất mát này trên siêu cầu đặc trưng là gì?",
        "options": [
            [
                "A",
                "Cực đại hóa độ tương đồng cosine giữa hai góc nhìn tăng cường của cùng một ảnh (alignment) đồng thời đẩy các biểu diễn của tất cả các ảnh khác trong batch ra xa nhau (uniformity)"
            ],
            [
                "B",
                "Kéo tất cả các vector đặc trưng trong batch về cùng một tâm cụm duy nhất"
            ],
            [
                "C",
                "Ép ma trận hiệp phương sai của các biểu diễn đặc trưng trở thành ma trận đơn vị"
            ],
            [
                "D",
                "Cực tiểu hóa khoảng cách Euclidean giữa ảnh và nhãn phân loại một lớp"
            ]
        ],
        "correct": "A",
        "explanation": "Theo phân tích lý thuyết của Wang & Isola (ICML 2020), hàm mất mát tương phản tối ưu hai đặc tính hình học trên mặt siêu cầu đơn vị: (1) Tính liên kết (Alignment): kéo các biểu diễn của cùng một ảnh qua các phép tăng cường khác nhau ($z_i$ và $z_j$) lại gần nhau; (2) Tính đồng đều (Uniformity): đẩy các điểm dữ liệu khác nhau ($z_k$) phân bố đều trên mặt cầu để tối đa hóa entropy thông tin và tránh sụp đổ biểu diễn (representation collapse)."
    },
    {
        "slug": "top05-dl-22-byol-collapse-prevention",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "BYOL",
            "Self-Supervised Learning",
            "Representation Collapse"
        ],
        "difficulty": 5,
        "question": "Khác với SimCLR, mô hình BYOL (Bootstrap Your Own Latent - Grill et al., NeurIPS 2020) học tự giám sát mà KHÔNG CẦN các cặp âm (negative pairs). Cơ chế cốt lõi nào giúp BYOL ngăn chặn hiện tượng sụp đổ biểu diễn (representation collapse - nơi mọi ảnh đều cho ra vector hằng số)?",
        "options": [
            [
                "A",
                "Sự bất đối xứng kiến trúc giữa Online Network (có thêm tầng Predictor MLP) và Target Network (trọng số cập nhật bằng Exponential Moving Average - EMA, không lan truyền gradient)"
            ],
            [
                "B",
                "Bắt buộc sử dụng hàm mất mát Triplet Loss với biên lề margin lớn hơn 1"
            ],
            [
                "C",
                "Chuẩn hóa ma trận Gram bằng phân tích kỳ dị SVD ở mỗi bước lặp"
            ],
            [
                "D",
                "Cố định toàn bộ các tầng tích chập chỉ huấn luyện tầng phân loại cuối"
            ]
        ],
        "correct": "A",
        "explanation": "Nếu cả hai mạng đối xứng và cùng nhận gradient từ hàm mất mát MSE mà không có cặp âm, mạng sẽ ngay lập tức sụp đổ về hàm hằng số ($z = c$). BYOL tạo ra tính bất đối xứng: (1) Mạng Online có thêm một tầng MLP Predictor $q_\\theta$; (2) Mạng Target có tham số $\\xi$ cập nhật theo trung bình động hàm mũ (EMA): $\\xi \\leftarrow \\tau \\xi + (1-\\tau)\\theta$; (3) Gradient bị chặn (stop-gradient) không chảy qua Target network. Phân tích toán học chỉ ra cấu trúc này hoạt động tương tự như một quá trình tối ưu hóa điểm yên ngựa ngầm, ngăn chặn nghiệm sụp đổ."
    },
    {
        "slug": "top05-dl-23-nag-lookahead-gradient",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "NAG",
            "Momentum",
            "Optimization"
        ],
        "difficulty": 4,
        "question": "Điểm cải tiến mấu chốt của Động lượng Nesterov (Nesterov Accelerated Gradient - NAG) so với Động lượng Polyak truyền thống (Classical Momentum) là gì?",
        "options": [
            [
                "A",
                "NAG tính toán gradient tại vị trí ước tính phía trước theo quán tính $\\theta_t + \\gamma v_t$ ('look-ahead') thay vì tại vị trí hiện tại $\\theta_t$, giúp tạo ra lực hãm thông minh trước khi lao xuống đáy thung lũng"
            ],
            [
                "B",
                "NAG thay đổi giá trị hệ số ma sát $\\gamma$ ngẫu nhiên theo phân phối Gauss"
            ],
            [
                "C",
                "NAG chia vector gradient cho độ lệch chuẩn của các bước trước đó"
            ],
            [
                "D",
                "NAG chỉ cập nhật tham số sau mỗi 10 bước lặp"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Classical Momentum: $v_{t+1} = \\gamma v_t + \\eta \\nabla L(\\theta_t)$ và $\\theta_{t+1} = \\theta_t - v_{t+1}$. Mô hình tính gradient tại vị trí hiện tại $\\theta_t$ rồi mới cộng quán tính, dễ gây vọt lố (overshoot). NAG tính gradient tại điểm dự báo tương lai: $v_{t+1} = \\gamma v_t + \\eta \\nabla L(\\theta_t - \\gamma v_t)$. Nhờ tính gradient tại vị trí 'nhìn trước', nếu đà quán tính đang lao quá nhanh lên dốc bên kia, gradient tại điểm nhìn trước sẽ lập tức báo hiệu dốc ngược và hãm tốc độ lại."
    },
    {
        "slug": "top05-dl-24-sgdr-cosine-annealing",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Cosine Annealing",
            "SGDR",
            "Learning Rate Schedule"
        ],
        "difficulty": 3,
        "question": "Lịch trình suy giảm tốc độ học Cosine Annealing với khởi động lại ấm (SGDR - Loshchilov & Hutter, ICLR 2017) định kỳ tăng vọt tốc độ học trở lại mức cực đại $\\eta_{\\max}$. Mục đích chính của việc 'khởi động lại' này là gì?",
        "options": [
            [
                "A",
                "Giúp mô hình tích lũy động năng lớn để thoát khỏi các cực tiểu cục bộ kém (sharp minima) và các điểm yên ngựa, hướng tới tìm kiếm các cực tiểu phẳng (flat minima) có khả năng tổng quát hóa cao"
            ],
            [
                "B",
                "Tái lập lại trọng số ban đầu của mô hình để chống overfitting"
            ],
            [
                "C",
                "Làm sạch bộ nhớ đệm cache của GPU sau mỗi chu kỳ"
            ],
            [
                "D",
                "Đảm bảo gradient luôn có độ lớn bằng hằng số"
            ]
        ],
        "correct": "A",
        "explanation": "Khi tốc độ học giảm dần theo đường cong cosine về gần 0, mô hình hội tụ vào một vùng cực tiểu cục bộ. Bằng cách đột ngột đẩy learning rate vọt lên $\\eta_{\\max}$, mô hình được cung cấp một xung lực lớn để nhảy vọt ra khỏi vùng cực tiểu dốc hẹp (sharp minima - vốn dễ overfit). Nếu một vùng cực tiểu đủ rộng và phẳng (flat minima), mô hình sẽ nhanh chóng ổn định lại trong lòng chảo đó, mang lại khả năng tổng quát hóa vượt trội trên tập dữ liệu kiểm thử."
    },
    {
        "slug": "top05-dl-25-flat-vs-sharp-minima-hessian",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Hessian Matrix",
            "Generalization",
            "Flat Minima"
        ],
        "difficulty": 4,
        "question": "Đặc tính toán học nào của ma trận Hessian $\\nabla^2 L(w)$ tại điểm cực tiểu xác định độ 'phẳng' (flatness) của nghiệm và liên hệ như thế nào với khả năng tổng quát hóa (generalization) theo Keskar et al. (ICLR 2017)?",
        "options": [
            [
                "A",
                "Nghiệm phẳng có các trị riêng lớn nhất của Hessian $\\lambda_{\\max}$ nhỏ (bán kính phổ nhỏ, độ cong mặt mất mát thấp); nghiệm phẳng có sai số ổn định khi có sự dịch chuyển phân phối giữa tập train và test"
            ],
            [
                "B",
                "Nghiệm phẳng có định thức Hessian bằng 0 tuyệt đối"
            ],
            [
                "C",
                "Nghiệm dốc có vết ma trận (trace) nhỏ hơn nghiệm phẳng"
            ],
            [
                "D",
                "Trị riêng của ma trận Hessian không liên quan đến khả năng tổng quát hóa"
            ]
        ],
        "correct": "A",
        "explanation": "Khai triển Taylor quanh cực tiểu $w^*$: $L(w^* + \\Delta w) \\approx L(w^*) + \\frac{1}{2} \\Delta w^T \\nabla^2 L(w^*) \\Delta w$. Khả năng tổng quát hóa phụ thuộc vào mức độ nhạy cảm của sai số khi tham số bị nhiễu dịch chuyển $\\Delta w$. Với nghiệm phẳng, các trị riêng $\\lambda_i$ của Hessian rất nhỏ, nên $\\Delta w^T H \\Delta w \\le \\lambda_{\\max} \\|\\Delta w\\|^2$ tăng rất chậm khi có sự sai lệch phân phối giữa train và test. Ngược lại, tại sharp minima, $\\lambda_{\\max}$ cực lớn, một dịch chuyển nhỏ ở test distribution làm loss bùng nổ."
    },
    {
        "slug": "top05-dl-26-gradient-accumulation-math",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Gradient Accumulation",
            "Hardware Optimization",
            "Mini-batch"
        ],
        "difficulty": 3,
        "question": "Kỹ thuật Tích lũy Gradient (Gradient Accumulation) thực hiện $K$ lượt forward và backward trên các mini-batch kích thước $B$ trước khi gọi `optimizer.step()`. Kỹ thuật này mô phỏng chính xác thuật toán huấn luyện với kích thước batch hiệu dụng là bao nhiêu và thành phần nào trong mạng có thể có hành vi sai lệch nếu không xử lý đúng?",
        "options": [
            [
                "A",
                "Kích thước batch hiệu dụng $B_{\\text{eff}} = K \\times B$; các tầng Batch Normalization tính thống kê trung bình/phương sai trên từng batch nhỏ $B$ chứ không phải trên $K \\times B$"
            ],
            [
                "B",
                "Kích thước batch hiệu dụng $B_{\\text{eff}} = B / K$; tầng Dropout bị vô hiệu hóa"
            ],
            [
                "C",
                "Kích thước batch hiệu dụng $B_{\\text{eff}} = K^2 \\times B$; optimizer Adam bị sai số hiệu chỉnh"
            ],
            [
                "D",
                "Kích thước batch hiệu dụng không đổi vẫn là $B$"
            ]
        ],
        "correct": "A",
        "explanation": "Vì gradient của tổng các hàm mất mát bằng tổng các gradient: $\\nabla \\sum_{k=1}^K L_k = \\sum_{k=1}^K \\nabla L_k$, tích lũy gradient qua $K$ bước cho ra gradient giống hệt khi chạy 1 batch kích thước lớn $K \\times B$. Tuy nhiên, BatchNorm tính mean và variance cục bộ trên từng mini-batch phần cứng $B$ trong mỗi lượt forward, dẫn tới thống kê phân phối của BN khác với khi dùng 1 batch lớn thực sự $K \\times B$ (đây là lý do các mô hình Transformer dùng LayerNorm hoàn toàn không bị ảnh hưởng bởi vấn đề này)."
    },
    {
        "slug": "top05-dl-27-swish-activation-derivation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Activation Functions",
            "Swish",
            "SiLU"
        ],
        "difficulty": 4,
        "question": "Hàm kích hoạt Swish/SiLU (Ramachandran et al., 2017) được định nghĩa là $f(x) = x \\cdot \\sigma(\\beta x)$. Đạo hàm của $f(x)$ theo $x$ có biểu thức nào sau đây và tính chất hình học đặc trưng nào giúp nó vượt trội hơn ReLU?",
        "options": [
            [
                "A",
                "$f'(x) = \\beta f(x) + \\sigma(\\beta x)(1 - \\beta f(x))$; hàm có tính phi đơn điệu với một vùng trũng nhỏ âm khi $x < 0$, giúp gradient phục hồi tốt"
            ],
            [
                "B",
                "$f'(x) = \\sigma(\\beta x)^2$ và luôn dương ở mọi điểm"
            ],
            [
                "C",
                "$f'(x) = 1$ khi $x > 0$ và $0$ khi $x < 0$"
            ],
            [
                "D",
                "$f'(x) = \\beta x (1 - \\sigma(\\beta x))$"
            ]
        ],
        "correct": "A",
        "explanation": "Sử dụng quy tắc đạo hàm tích: $f'(x) = \\sigma(\\beta x) + x \\cdot \\beta \\sigma(\\beta x)(1 - \\sigma(\\beta x)) = \\sigma(\\beta x) + \\beta x \\sigma(\\beta x) - \\beta x \\sigma(\\beta x)^2 = \\beta f(x) + \\sigma(\\beta x)(1 - \\beta f(x))$. Với $\\beta = 1$, tại $x = 0$, $f'(0) = 0.5$. Tại $x \\approx -1.28$, $f(x)$ đạt cực tiểu toàn cục khoảng $-0.278$. Tính chất phi đơn điệu trơn tru này tạo ra gradient thông suốt và tránh được hiện tượng nơ-ron chết cứng nhắc của ReLU."
    },
    {
        "slug": "top05-dl-28-polyak-heavy-ball-rate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Polyak Momentum",
            "Condition Number",
            "Convergence Rate"
        ],
        "difficulty": 4,
        "question": "Đối với hàm toàn phương lồi chặt với số điều kiện ma trận Hessian $\\kappa = \\frac{\\lambda_{\\max}}{\\lambda_{\\min}} > 1$, phương pháp Heavy-ball (Polyak Momentum) cải thiện tốc độ hội tụ tuyến tính từ mức nào của Gradient Descent chuẩn?",
        "options": [
            [
                "A",
                "Từ $\\mathcal{O}\\left(\\frac{\\kappa - 1}{\\kappa + 1}\\right)$ của GD được cải thiện lên $\\mathcal{O}\\left(\\frac{\\sqrt{\\kappa} - 1}{\\sqrt{\\kappa} + 1}\\right)$"
            ],
            [
                "B",
                "Từ $\\mathcal{O}(1/k)$ lên $\\mathcal{O}(1/k^2)$"
            ],
            [
                "C",
                "Từ hội tụ cận tuyến tính lên hội tụ bậc hai (Newton-Raphson)"
            ],
            [
                "D",
                "Không cải thiện tốc độ hội tụ lý thuyết mà chỉ giảm dao động"
            ]
        ],
        "correct": "A",
        "explanation": "Với Gradient Descent thuần túy trên bài toán tối ưu toàn phương lồi $f(x) = \\frac{1}{2} x^T A x$, hệ số co sai số sau mỗi bước lặp trong trường hợp xấu nhất là $\\frac{\\kappa - 1}{\\kappa + 1} \\approx 1 - \\frac{2}{\\kappa}$. Polyak (1964) chứng minh rằng với tham số bước nhảy và động lượng tối ưu $\\alpha^* = \\frac{4}{(\\sqrt{L} + \\sqrt{\\mu})^2}$ và $\\beta^* = (\\frac{\\sqrt{\\kappa}-1}{\\sqrt{\\kappa}+1})^2$, tốc độ co sai số được cải thiện vượt bậc thành $\\frac{\\sqrt{\\kappa} - 1}{\\sqrt{\\kappa} + 1} \\approx 1 - \\frac{2}{\\sqrt{\\kappa}}$, giảm căn bậc hai số bước lặp cần thiết khi ma trận Hessian có độ điều kiện xấu (ill-conditioned)."
    },
    {
        "slug": "top05-dl-29-weight-normalization-salimans",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "Weight Normalization",
            "Reparameterization",
            "Optimization"
        ],
        "difficulty": 4,
        "question": "Trong phương pháp Weight Normalization (Salimans & Kingma, NeurIPS 2016), vector trọng số được tái tham số hóa theo công thức $w = g \\frac{v}{\\|v\\|}$. Đạo hàm của hàm mất mát theo tham số hướng $v$ là $\\nabla_v L = \\frac{g}{\\|v\\|} M_w \\nabla_w L$. Ma trận chiếu $M_w$ có dạng nào và ý nghĩa hình học của nó là gì?",
        "options": [
            [
                "A",
                "$M_w = I - \\frac{w w^T}{\\|w\\|^2}$; ma trận này chiếu gradient $\\nabla_w L$ lên không gian trực giao với vector trọng số $w$, tự động loại bỏ thành phần làm thay đổi độ dài của $w$"
            ],
            [
                "B",
                "$M_w = I + \\frac{w w^T}{\\|w\\|^2}$; khuếch đại gradient theo hướng của $w$"
            ],
            [
                "C",
                "$M_w = \\text{diag}(w)$"
            ],
            [
                "D",
                "$M_w = w^T w \\cdot I$"
            ]
        ],
        "correct": "A",
        "explanation": "Đạo hàm theo $v$: $\\nabla_v L = \\frac{\\partial w}{\\partial v} \\nabla_w L$. Với $w = g \\frac{v}{\\|v\\|}$, ta có $\\frac{\\partial w}{\\partial v} = \\frac{g}{\\|v\\|} (I - \\frac{v v^T}{\\|v\\|^2}) = \\frac{g}{\\|v\\|} (I - \\frac{w w^T}{\\|w\\|^2})$. Toán tử $M_w = I - \\frac{w w^T}{\\|w\\|^2}$ chính là toán tử chiếu trực giao (orthogonal projection) lên siêu phẳng trực giao với vector $w$. Phép chiếu này tách biệt hoàn toàn việc cập nhật độ lớn ($g$) và cập nhật hướng ($v$), giúp ổn định gradient tương tự Batch Normalization mà không tốn chi phí tính thống kê mini-batch."
    },
    {
        "slug": "top05-dl-30-simsiam-stop-gradient-em",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu",
        "tags": [
            "SimSiam",
            "Stop-Gradient",
            "Self-Supervised Learning"
        ],
        "difficulty": 5,
        "question": "Trong nghiên cứu 'Exploring Simple Siamese Representation Learning' (SimSiam - Chen & He, CVPR 2021), tác giả chứng minh rằng toán tử chặn gradient (stop-gradient: $\\mathcal{L}(p_1, \\text{stop\\_grad}(z_2))$) có thể được hiểu về mặt toán học như việc thực hiện thuật toán nào?",
        "options": [
            [
                "A",
                "Thuật toán Tối đa hóa Kỳ vọng (Expectation-Maximization - EM) giải bài toán tối ưu luân phiên (Alternating Optimization) giữa tham số mạng $\\theta$ và biến biểu diễn tiềm ẩn $\\eta$"
            ],
            [
                "B",
                "Phép xấp xỉ bậc một của thuật toán Newton-Raphson"
            ],
            [
                "C",
                "Thuật toán khử nhiễu khuếch tán Langevin"
            ],
            [
                "D",
                "Phương pháp giải bài toán quy hoạch động Bellman"
            ]
        ],
        "correct": "A",
        "explanation": "Chen & He chứng minh rằng việc huấn luyện SimSiam với stop-gradient tương đương với bài toán tối ưu hóa luân phiên $\\min_{\\theta, \\eta} \\mathbb{E}_{x, \\mathcal{T}}[\\mathcal{D}(\\mathcal{F}_\\theta(\\mathcal{T}(x)), \\eta_x)]$. Khi cập nhật $\\eta$ với $\\theta$ cố định, nghiệm tối ưu là trung bình kỳ vọng các biểu diễn; khi cập nhật $\\theta$ với $\\eta$ cố định, gradient chỉ truyền qua $\\mathcal{F}_\\theta$ (chính là cơ chế stop-gradient). Đây là cấu trúc điển hình của thuật toán EM. Nếu bỏ stop-gradient, hai biến bị tối ưu đồng thời và suy biến thành nghiệm hằng số tầm thường."
    }
]
