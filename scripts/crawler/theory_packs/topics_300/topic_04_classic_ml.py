# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_04_classic_ml
Contains 30 verified questions with LaTeX math.
"""

TOPIC_04_QUESTIONS = [
    {
        "slug": "top04-ml-01-logistic-hessian",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Logistic Regression",
            "Convex Optimization",
            "Hessian Matrix"
        ],
        "difficulty": 4,
        "question": "Trong bài toán Logistic Regression nhị phân với hàm mất mát Negative Log-Likelihood $J(w) = -\\sum_{i=1}^n [y_i \\ln(\\sigma(w^T x_i)) + (1-y_i)\\ln(1-\\sigma(w^T x_i))]$, ma trận Hessian $H = \\nabla^2 J(w)$ có dạng nào sau đây và tính chất lồi của $J(w)$ được khẳng định như thế nào?",
        "options": [
            [
                "A",
                "$H = X^T S X$ với $S = \\text{diag}(\\sigma(w^T x_i)(1 - \\sigma(w^T x_i)))$, $H$ là ma trận nửa xác định dương (PSD), do đó $J(w)$ là hàm lồi."
            ],
            [
                "B",
                "$H = -X^T S X$ với $S = \\text{diag}(\\sigma(w^T x_i))$, $H$ là ma trận nửa xác định âm, do đó hàm mất mát không có cực tiểu toàn cục."
            ],
            [
                "C",
                "$H = X^T (y - \\hat{y}) X$, tính xác định của $H$ phụ thuộc vào dấu của sai số dự báo $y_i - \\hat{y}_i$."
            ],
            [
                "D",
                "$H = 2 X^T X + \\lambda I$, ma trận luôn xác định dương với mọi $w$ chỉ khi có L2 regularization."
            ]
        ],
        "correct": "A",
        "explanation": "Đạo hàm bậc nhất của $J(w)$ theo $w$ là $\\nabla J(w) = X^T (\\hat{y} - y)$ với $\\hat{y}_i = \\sigma(w^T x_i)$. Đạo hàm bậc hai cho ra ma trận Hessian: $H = \\nabla^2 J(w) = \\sum_{i=1}^n \\hat{y}_i (1 - \\hat{y}_i) x_i x_i^T = X^T S X$, trong đó $S = \\text{diag}(s_1, \\dots, s_n)$ với $s_i = \\hat{y}_i (1 - \\hat{y}_i) \\in (0, 1/4]$. Với mọi vector $v \\ne 0$, ta có $v^T H v = v^T X^T S X v = (X v)^T S (X v) = \\sum_{i=1}^n s_i (x_i^T v)^2 \\ge 0$. Do đó $H \\succeq 0$ (nửa xác định dương), chứng minh $J(w)$ là hàm lồi lồi trên $\\mathbb{R}^d$, mọi điểm dừng đều là cực tiểu toàn cục."
    },
    {
        "slug": "top04-ml-02-lda-fisher-criterion",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Linear Discriminant Analysis",
            "Fisher Criterion",
            "Dimensionality Reduction"
        ],
        "difficulty": 4,
        "question": "Trong Phân tích Thứ nguyên Tuyến tính Fisher (LDA) cho bài toán phân loại 2 lớp, mục tiêu là tìm vector chiếu $w$ cực đại hóa tỷ số Rayleigh mở rộng $J(w) = \\frac{w^T S_B w}{w^T S_W w}$, trong đó $S_B$ là Between-class Scatter và $S_W$ là Within-class Scatter. Hướng tối ưu của $w^*$ được xác định bằng công thức nào?",
        "options": [
            [
                "A",
                "$w^* \\propto S_W^{-1} (\\mu_1 - \\mu_2)$"
            ],
            [
                "B",
                "$w^* \\propto S_B^{-1} (\\mu_1 + \\mu_2)$"
            ],
            [
                "C",
                "$w^* \\propto (S_W + S_B)^{-1} (\\mu_1 - \\mu_2)$"
            ],
            [
                "D",
                "$w^* \\propto S_W (\\mu_1 - \\mu_2)$"
            ]
        ],
        "correct": "A",
        "explanation": "Ma trận Between-class scatter cho 2 lớp là $S_B = (\\mu_1 - \\mu_2)(\\mu_1 - \\mu_2)^T$. Khi đó $S_B w = (\\mu_1 - \\mu_2) [(\\mu_1 - \\mu_2)^T w]$, nghĩa là $S_B w$ luôn cùng phương với vector $(\\mu_1 - \\mu_2)$. Lấy đạo hàm tỷ số Rayleigh mở rộng và cho bằng 0 dẫn tới phương trình trị riêng suy rộng $S_B w = \\lambda S_W w \\Rightarrow \\lambda S_W w = ((\\mu_1 - \\mu_2)^T w) (\\mu_1 - \\mu_2) \\Rightarrow w^* \\propto S_W^{-1} (\\mu_1 - \\mu_2)$."
    },
    {
        "slug": "top04-ml-03-svm-kkt-complementary-slackness",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "SVM",
            "KKT Conditions",
            "Duality"
        ],
        "difficulty": 4,
        "question": "Trong bài toán Soft-margin Support Vector Machine với hàm mục tiêu gốc $\\min_{w, b, \\xi} \\frac{1}{2}\\|w\\|^2 + C \\sum_{i=1}^n \\xi_i$ thỏa mãn $y_i(w^T x_i + b) \\ge 1 - \\xi_i$ và $\\xi_i \\ge 0$, các nhân tử Lagrange tương ứng là $\\alpha_i$ và $\\beta_i$. Theo điều kiện KKT (Karush-Kuhn-Tucker), một điểm dữ liệu $x_i$ nằm chính xác trên đường lề (margin boundary) khi và chỉ khi:",
        "options": [
            [
                "A",
                "$0 < \\alpha_i < C$ và $\\xi_i = 0$"
            ],
            [
                "B",
                "$\\alpha_i = C$ và $\\xi_i > 0$"
            ],
            [
                "C",
                "$\\alpha_i = 0$ và $\\xi_i = 0$"
            ],
            [
                "D",
                "$\\alpha_i = C$ và $\\xi_i = 1$"
            ]
        ],
        "correct": "A",
        "explanation": "Từ điều kiện KKT: (1) $\\alpha_i [y_i(w^T x_i + b) - 1 + \\xi_i] = 0$; (2) $\\beta_i \\xi_i = 0$; (3) $\\alpha_i + \\beta_i = C$. Nếu điểm nằm trên lề, khoảng cách từ nó tới siêu phẳng phân cách đúng bằng lề, tức là $\\xi_i = 0$. Vì $\\xi_i = 0$, điều kiện KKT cho phép $\\beta_i > 0$. Kết hợp $\\alpha_i + \\beta_i = C$ và $\\beta_i > 0$, ta suy ra $\\alpha_i < C$. Đồng thời vì điểm là vector hỗ trợ kích hoạt ràng buộc lề nên $\\alpha_i > 0$. Vậy $0 < \\alpha_i < C$ tương ứng với các support vector nằm chính xác trên margin boundary."
    },
    {
        "slug": "top04-ml-04-mercer-theorem-kernel",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Kernel Trick",
            "Mercer Theorem",
            "RKHS"
        ],
        "difficulty": 4,
        "question": "Định lý Mercer (Mercer's Theorem) phát biểu điều kiện cần và đủ để một hàm nhân $K(x, z)$ tương đương với một tích vô hướng $\\langle \\phi(x), \\phi(z) \\rangle$ trong không gian Hilbert tái tạo (RKHS) là gì?",
        "options": [
            [
                "A",
                "$K(x, z)$ là hàm liên tục, đối xứng và ma trận Gram $G_{ij} = K(x_i, x_j)$ là nửa xác định dương với mọi tập mẫu hữu hạn $\\{x_1, \\dots, x_n\\}$."
            ],
            [
                "B",
                "$K(x, z)$ có đạo hàm riêng cấp 2 liên tục và thỏa mãn phương trình Laplace $\\nabla^2 K = 0$."
            ],
            [
                "C",
                "Ma trận Gram phải khả nghịch và có định thức $|G| > 0$ với mọi tập mẫu phân biệt."
            ],
            [
                "D",
                "Hàm $K(x, z)$ phải có dạng tích $K(x, z) = f(x) f(z)$ với $f$ là hàm đơn điệu tăng."
            ]
        ],
        "correct": "A",
        "explanation": "Theo định lý Mercer, một hàm nhân liên tục, đối xứng $K: \\mathcal{X} \\times \\mathcal{X} \\to \\mathbb{R}$ xác định một tích vô hướng trong không gian Hilbert khi và chỉ khi toán tử tích phân liên kết với nó là nửa xác định dương, tương đương với điều kiện ma trận Gram $K_{ij} = K(x_i, x_j)$ là ma trận nửa xác định dương (Positive Semi-Definite - PSD) với mọi tập điểm hữu hạn $\\{x_1, \\dots, x_n\\} \\subset \\mathcal{X}$, tức $c^T K c \\ge 0, \\forall c \\in \\mathbb{R}^n$."
    },
    {
        "slug": "top04-ml-05-rbf-kernel-taylor",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "RBF Kernel",
            "Feature Space",
            "Taylor Expansion"
        ],
        "difficulty": 4,
        "question": "Hàm nhân RBF (Gaussian kernel) $K(x, z) = \\exp(-\\gamma \\|x - z\\|^2)$ ánh xạ các vector đầu vào vào không gian đặc trưng có số chiều vô hạn. Bản chất toán học nào giải thích việc không gian đặc trưng của RBF có số chiều vô hạn?",
        "options": [
            [
                "A",
                "Khai triển Taylor của hàm mũ $\\exp(2\\gamma x^T z) = \\sum_{k=0}^{\\infty} \\frac{(2\\gamma)^k}{k!} (x^T z)^k$ chứa vô hạn bậc đa thức của tích vô hướng."
            ],
            [
                "B",
                "Hàm RBF không khả vi tại các điểm biên dẫn tới không gian Sobolov vô hạn chiều."
            ],
            [
                "C",
                "Hàm Gauss có phân phối xác suất liên tục trên toàn bộ không gian $\\mathbb{R}^d$."
            ],
            [
                "D",
                "Ma trận nghịch đảo của ma trận Gram RBF không bao giờ tồn tại trong không gian hữu hạn chiều."
            ]
        ],
        "correct": "A",
        "explanation": "Ta phân tích: $K(x, z) = \\exp(-\\gamma \\|x\\|^2) \\exp(-\\gamma \\|z\\|^2) \\exp(2\\gamma x^T z)$. Sử dụng chuỗi Taylor cho thành phần $\\exp(2\\gamma x^T z) = \\sum_{k=0}^\\infty \\frac{(2\\gamma)^k}{k!} (x^T z)^k$. Mỗi hạng tử $(x^T z)^k$ tương ứng với một không gian đặc trưng đa thức bậc $k$. Vì chuỗi kéo dài đến $\\infty$, vector ánh xạ $\\phi(x)$ chứa tất cả các đơn thức tích của $x$ từ bậc 0 đến vô cùng, do đó không gian đặc trưng Hilbert của RBF có số chiều vô hạn."
    },
    {
        "slug": "top04-ml-06-gini-entropy-bound",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Decision Trees",
            "Gini Impurity",
            "Entropy"
        ],
        "difficulty": 4,
        "question": "Xét một nút trong cây quyết định với phân phối xác suất các lớp là $p = (p_1, \\dots, p_C)$. Gọi $I_G(p) = 1 - \\sum_{k=1}^C p_k^2$ là Gini Impurity và $H(p) = -\\sum_{k=1}^C p_k \\ln(p_k)$ là Shannon Entropy (tính theo nats). Bất đẳng thức nào sau đây mô tả đúng mối quan hệ toán học giữa $I_G(p)$ và $H(p)$?",
        "options": [
            [
                "A",
                "$I_G(p) \\le H(p)$ với đẳng thức xảy ra khi và chỉ khi nút thuần khiết (chỉ chứa 1 lớp)"
            ],
            [
                "B",
                "$I_G(p) \\ge H(p)$ với mọi phân phối xác suất $p$"
            ],
            [
                "C",
                "$I_G(p) = \\frac{1}{2} H(p)^2$"
            ],
            [
                "D",
                "$I_G(p)$ và $H(p)$ không thể so sánh vì phụ thuộc vào cơ số logarit và số lớp $C$"
            ]
        ],
        "correct": "A",
        "explanation": "Sử dụng bất đẳng thức cơ bản $\\ln(x) \\le x - 1$ với $x > 0$ (đẳng thức khi $x=1$). Đặt $x = 1/p_k$, ta có $\\ln(1/p_k) \\ge 1 - p_k \\iff -\\ln(p_k) \\ge 1 - p_k$. Nhân cả hai vế với $p_k \\ge 0$ và lấy tổng theo $k=1,\\dots,C$: $H(p) = -\\sum p_k \\ln(p_k) \\ge \\sum p_k (1 - p_k) = 1 - \\sum p_k^2 = I_G(p)$. Đẳng thức $H(p) = I_G(p) = 0$ đạt được khi và chỉ khi một lớp có $p_k = 1$ và các lớp khác bằng 0 (nút thuần khiết)."
    },
    {
        "slug": "top04-ml-07-c45-gain-ratio",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Decision Trees",
            "Information Gain",
            "C4.5"
        ],
        "difficulty": 3,
        "question": "Thuật toán C4.5 sử dụng Gain Ratio thay vì Information Gain thuần túy của ID3 để khắc phục nhược điểm nào sau đây?",
        "options": [
            [
                "A",
                "Xu hướng thiên lệch (bias) ưu tiên chọn các thuộc tính có số lượng giá trị phân biệt lớn (high-cardinality) như ID hoặc ngày tháng"
            ],
            [
                "B",
                "Hiện tượng cây phát triển quá sâu dẫn tới underfitting trên tập huấn luyện"
            ],
            [
                "C",
                "Không thể xử lý được các đặc trưng liên tục (continuous features)"
            ],
            [
                "D",
                "Độ phức tạp tính toán $O(2^n)$ khi tìm kiếm điểm cắt tối ưu"
            ]
        ],
        "correct": "A",
        "explanation": "Information Gain $IG(T, a) = H(T) - H(T|a)$ có xu hướng ưu tiên các thuộc tính có nhiều giá trị phân biệt (ví dụ số CMND/ID sinh viên), vì việc chia tập dữ liệu thành các nhóm có kích thước 1 làm $H(T|a) = 0$, tạo ra IG cực đại nhưng hoàn toàn không có khả năng tổng quát hóa. C4.5 chuẩn hóa bằng Split Information: $\\text{GainRatio}(T, a) = \\frac{IG(T, a)}{SplitInfo(a)}$, trong đó $SplitInfo(a) = -\\sum \\frac{|T_i|}{|T|} \\log_2 \\frac{|T_i|}{|T|}$, phạt nặng các thuộc tính phân chia thành quá nhiều nhánh nhỏ."
    },
    {
        "slug": "top04-ml-08-random-forest-oob",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Random Forest",
            "Bootstrap",
            "OOB Error"
        ],
        "difficulty": 3,
        "question": "Trong kỹ thuật Bootstrap Aggregating (Bagging) của Random Forest với tập dữ liệu gồm $n$ mẫu, khi $n \\to \\infty$, xác suất để một mẫu bất kỳ KHÔNG được chọn vào tập huấn luyện của một cây cụ thể (trở thành Out-Of-Bag - OOB sample) xấp xỉ bằng bao nhiêu?",
        "options": [
            [
                "A",
                "$\\frac{1}{e} \\approx 36.8\\%$"
            ],
            [
                "B",
                "$1 - \\frac{1}{e} \\approx 63.2\\%$"
            ],
            [
                "C",
                "$50.0\\%$"
            ],
            [
                "D",
                "$\\frac{1}{\\sqrt{2\\pi}} \\approx 39.9\\%$"
            ]
        ],
        "correct": "A",
        "explanation": "Mỗi lần rút có hoàn lại, xác suất một mẫu cụ thể không được chọn là $1 - \\frac{1}{n}$. Sau $n$ lần rút độc lập, xác suất mẫu đó không bao giờ được chọn là $(1 - \\frac{1}{n})^n$. Lấy giới hạn khi kích thước tập dữ liệu $n \\to \\infty$: $\\lim_{n \\to \\infty} \\left(1 - \\frac{1}{n}\\right)^n = e^{-1} = \\frac{1}{e} \\approx 0.367879 \\approx 36.8\\%$. Do đó khoảng 36.8% mẫu đóng vai trò là tập kiểm thử ngoài mẫu (OOB) cho cây đó."
    },
    {
        "slug": "top04-ml-09-adaboost-exponential-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "AdaBoost",
            "Exponential Loss",
            "Ensemble"
        ],
        "difficulty": 4,
        "question": "Trong thuật toán AdaBoost với hàm mất mát hàm mũ $L(y, f(x)) = \\exp(-y f(x))$ với $y \\in \\{-1, +1\\}$, trọng số của mô hình cơ sở thứ $m$ là $\\alpha_m = \\frac{1}{2} \\ln\\left(\\frac{1 - \\epsilon_m}{\\epsilon_m}\\right)$. Giá trị này được suy ra từ điều kiện tối ưu nào?",
        "options": [
            [
                "A",
                "Cực tiểu hóa hàm mất mát hàm mũ tổng thể $\\sum_{i=1}^n \\exp(-y_i (F_{m-1}(x_i) + \\alpha h_m(x_i)))$ theo tham số $\\alpha$"
            ],
            [
                "B",
                "Tối đa hóa khoảng cách biên lề chuẩn hóa giữa các lớp nhị phân"
            ],
            [
                "C",
                "Cân bằng phương sai giữa mô hình cơ sở $h_m$ và bộ phân loại tích lũy $F_{m-1}$"
            ],
            [
                "D",
                "Triệt tiêu đạo hàm bậc nhất của hàm mất mát Cross-Entropy"
            ]
        ],
        "correct": "A",
        "explanation": "Tại bước $m$, ta tìm $\\alpha$ để cực tiểu hóa $E(\\alpha) = \\sum_{i=1}^n w_i^{(m)} \\exp(-y_i \\alpha h_m(x_i))$. Vì $y_i h_m(x_i) = 1$ khi phân loại đúng và $-1$ khi sai: $E(\\alpha) = e^{-\\alpha} \\sum_{y_i = h_m} w_i^{(m)} + e^{\\alpha} \\sum_{y_i \\ne h_m} w_i^{(m)} = e^{-\\alpha}(1 - \\epsilon_m) + e^{\\alpha}\\epsilon_m$. Đạo hàm theo $\\alpha$ và cho bằng 0: $-e^{-\\alpha}(1 - \\epsilon_m) + e^{\\alpha}\\epsilon_m = 0 \\iff e^{2\\alpha} = \\frac{1-\\epsilon_m}{\\epsilon_m} \\iff \\alpha = \\frac{1}{2} \\ln\\left(\\frac{1-\\epsilon_m}{\\epsilon_m}\\right)$."
    },
    {
        "slug": "top04-ml-10-gbm-pseudo-residuals",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Gradient Boosting",
            "Pseudo-residuals",
            "Loss Function"
        ],
        "difficulty": 4,
        "question": "Trong Gradient Boosting Machine (Friedman, 2001), các cây quyết định cơ sở ở vòng lặp thứ $m$ được khớp vào 'phần dư giả' (pseudo-residuals) $r_{im}$. Định nghĩa toán học tổng quát của $r_{im}$ đối với hàm mất mát khả vi tùy ý $L(y, F(x))$ là gì?",
        "options": [
            [
                "A",
                "$r_{im} = -\\left[ \\frac{\\partial L(y_i, F(x_i))}{\\partial F(x_i)} \\right]_{F(x) = F_{m-1}(x)}$"
            ],
            [
                "B",
                "$r_{im} = y_i - F_{m-1}(x_i)$ bất kể hàm mất mát là gì"
            ],
            [
                "C",
                "$r_{im} = \\left[ \\frac{\\partial^2 L(y_i, F(x_i))}{\\partial F(x_i)^2} \\right]_{F(x) = F_{m-1}(x)}$"
            ],
            [
                "D",
                "$r_{im} = \\frac{y_i - F_{m-1}(x_i)}{\\text{Var}(y)}$"
            ]
        ],
        "correct": "A",
        "explanation": "Gradient Boosting xem bài toán tối ưu hóa ensemble như phương pháp Gradient Descent trong không gian hàm (function space). Để làm giảm hàm mục tiêu $\\sum L(y_i, F(x_i))$, hướng suy giảm nhanh nhất tại điểm $F_{m-1}(x_i)$ là gradient âm của hàm mất mát theo giá trị dự báo: $r_{im} = -\\left[ \\frac{\\partial L(y_i, F(x_i))}{\\partial F(x_i)} \\right]_{F=F_{m-1}}$. Khi hàm mất mát là MSE $L(y, F) = \\frac{1}{2}(y - F)^2$, đạo hàm âm trùng với phần dư cổ điển $y_i - F_{m-1}(x_i)$."
    },
    {
        "slug": "top04-ml-11-xgboost-second-order-split",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "XGBoost",
            "Taylor Expansion",
            "Splitting Criterion"
        ],
        "difficulty": 5,
        "question": "Trong XGBoost, sử dụng khai triển Taylor bậc 2 của hàm mất mát với $g_i = \\partial_{\\hat{y}} L(y_i, \\hat{y}^{(t-1)})$ và $h_i = \\partial^2_{\\hat{y}} L(y_i, \\hat{y}^{(t-1)})$, trọng số tối ưu của lá $j$ với tập chỉ số mẫu $I_j$ và hệ số điều chuẩn L2 $\\lambda$ là $w_j^* = -\\frac{\\sum_{i \\in I_j} g_i}{\\sum_{i \\in I_j} h_i + \\lambda}$. Công thức tính độ lợi phân chia (Split Gain) khi tách lá thành lá trái $I_L$ và lá phải $I_R$ là gì?",
        "options": [
            [
                "A",
                "$\\text{Gain} = \\frac{1}{2} \\left[ \\frac{(\\sum_{i \\in I_L} g_i)^2}{\\sum_{i \\in I_L} h_i + \\lambda} + \\frac{(\\sum_{i \\in I_R} g_i)^2}{\\sum_{i \\in I_R} h_i + \\lambda} - \\frac{(\\sum_{i \\in I} g_i)^2}{\\sum_{i \\in I} h_i + \\lambda} \\right] - \\gamma$"
            ],
            [
                "B",
                "$\\text{Gain} = \\frac{(\\sum_{i \\in I_L} g_i)^2}{\\sum_{i \\in I_L} h_i} + \\frac{(\\sum_{i \\in I_R} g_i)^2}{\\sum_{i \\in I_R} h_i} - \\gamma$"
            ],
            [
                "C",
                "$\\text{Gain} = \\sum_{i \\in I_L} (y_i - \\bar{y}_L)^2 + \\sum_{i \\in I_R} (y_i - \\bar{y}_R)^2 - \\lambda$"
            ],
            [
                "D",
                "$\\text{Gain} = \\frac{1}{2} \\left[ \\frac{\\sum_{i \\in I_L} g_i}{\\sum_{i \\in I_L} h_i + \\lambda} + \\frac{\\sum_{i \\in I_R} g_i}{\\sum_{i \\in I_R} h_i + \\lambda} \\right] - \\gamma$"
            ]
        ],
        "correct": "A",
        "explanation": "Hàm mục tiêu tối ưu cho một nút lá là $\\tilde{\\mathcal{L}}^* = -\\frac{1}{2} \\frac{(\\sum_{i \\in I} g_i)^2}{\\sum_{i \\in I} h_i + \\lambda} + \\gamma$. Khi phân chia thành nút trái $I_L$ và nút phải $I_R$, mức giảm mất mát (gain) đạt được bằng độ chênh lệch giữa điểm số trước và sau khi tách trừ đi chi phí phạt thêm một nút lá mới $\\gamma$: $\\text{Gain} = \\frac{1}{2} [ \\frac{G_L^2}{H_L + \\lambda} + \\frac{G_R^2}{H_R + \\lambda} - \\frac{G^2}{H + \\lambda} ] - \\gamma$, trong đó $G = \\sum g_i, H = \\sum h_i$."
    },
    {
        "slug": "top04-ml-12-lightgbm-goss-efb",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "LightGBM",
            "GOSS",
            "Efficiency"
        ],
        "difficulty": 4,
        "question": "Thuật toán GOSS (Gradient-based One-Side Sampling) trong LightGBM tối ưu hóa tốc độ huấn luyện mà vẫn giữ được độ chính xác dựa trên nguyên lý nào?",
        "options": [
            [
                "A",
                "Giữ lại tất cả các mẫu có gradient lớn (chưa được học tốt), lấy mẫu ngẫu nhiên một tỷ lệ nhỏ các mẫu có gradient bé, và nhân trọng số của các mẫu gradient bé này với hệ số bù $\\frac{1-a}{b}$."
            ],
            [
                "B",
                "Loại bỏ hoàn toàn tất cả các mẫu có gradient lớn vì chúng là nhiễu ngoại lai (outliers)."
            ],
            [
                "C",
                "Chia tập dữ liệu ngẫu nhiên thành $K$ phần và chỉ tính gradient trên 1 fold duy nhất ở mỗi cây."
            ],
            [
                "D",
                "Lượng tử hóa gradient thành các số nguyên int8 trước khi tính tổng tại mỗi histogram bin."
            ]
        ],
        "correct": "A",
        "explanation": "Các mẫu có gradient lớn đóng góp nhiều hơn vào thông tin tính độ lợi phân chia vì chúng có sai số huấn luyện cao. GOSS sắp xếp các mẫu theo độ lớn tuyệt đối của gradient, giữ lại top $a \\times 100\\%$ mẫu có gradient lớn nhất, sau đó lấy mẫu ngẫu nhiên $b \\times 100\\%$ từ tập còn lại (gradient nhỏ). Để đảm bảo ước lượng không chệch cho phân phối dữ liệu ban đầu, GOSS nhân trọng số của các mẫu gradient nhỏ với hệ số $\\frac{1-a}{b}$ khi tính gradient tổng."
    },
    {
        "slug": "top04-ml-13-catboost-target-leakage",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "CatBoost",
            "Target Leakage",
            "Ordered Boosting"
        ],
        "difficulty": 4,
        "question": "Cơ chế 'Ordered Boosting' và 'Target Encoding with Prior' trong CatBoost được thiết kế đặc biệt nhằm giải quyết hiện tượng tiêu cực nào trong các thuật toán Gradient Boosting truyền thống?",
        "options": [
            [
                "A",
                "Rò rỉ thông tin mục tiêu (Target Leakage) và dịch chuyển phân phối dự báo (Prediction Shift) khi mã hóa biến phân loại"
            ],
            [
                "B",
                "Hiện tượng bùng nổ gradient khi số lượng đặc trưng liên tục quá lớn"
            ],
            [
                "C",
                "Mất cân bằng dữ liệu giữa các lớp trong bài toán phân loại đa nhãn"
            ],
            [
                "D",
                "Xung đột bộ nhớ VRAM khi tính toán trên nhiều GPU song song"
            ]
        ],
        "correct": "A",
        "explanation": "Trong GBDT truyền thống, target encoding tính trung bình nhãn mục tiêu cho từng giá trị hạng mục trên toàn tập dữ liệu, gây ra data leakage vì nhãn của mẫu thứ $i$ đã được dùng để tính đặc trưng cho chính nó. Hơn nữa, việc tính gradient trên cùng tập dữ liệu dùng để huấn luyện mô hình cơ sở dẫn đến hiện tượng 'Prediction Shift'. CatBoost sử dụng hoán vị ngẫu nhiên của các mẫu (ordered principle), chỉ tính target encoding và gradient cho mẫu $i$ dựa trên các mẫu xuất hiện TRƯỚC nó trong thứ tự hoán vị, triệt tiêu hoàn toàn rò rỉ thông tin mục tiêu."
    },
    {
        "slug": "top04-ml-14-bias-variance-derivation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Bias-Variance",
            "Generalization",
            "Loss Decomposition"
        ],
        "difficulty": 4,
        "question": "Cho mô hình quan sát $y = f(x) + \\epsilon$ với $\\mathbb{E}[\\epsilon] = 0$ và $\\text{Var}(\\epsilon) = \\sigma^2$. Với mô hình ước lượng $\\hat{f}(x)$ huấn luyện trên tập dữ liệu $\\mathcal{D}$, sai số toàn phương trung bình kỳ vọng $\\mathbb{E}_{\\mathcal{D}, \\epsilon}[(y - \\hat{f}(x))^2]$ được phân rã thành 3 thành phần nào?",
        "options": [
            [
                "A",
                "$(\\text{Bias}[\\hat{f}(x)])^2 + \\text{Var}[\\hat{f}(x)] + \\sigma^2$"
            ],
            [
                "B",
                "$\\text{Bias}[\\hat{f}(x)] + \\text{Var}[\\hat{f}(x)] + 2\\sigma^2$"
            ],
            [
                "C",
                "$(\\text{Bias}[\\hat{f}(x)])^2 + 2\\text{Cov}(\\hat{f}(x), \\epsilon) + \\sigma^2$"
            ],
            [
                "D",
                "$\\text{Var}[f(x)] + \\text{Var}[\\hat{f}(x)] - 2\\text{Cov}(f(x), \\hat{f}(x))$"
            ]
        ],
        "correct": "A",
        "explanation": "Ta có $y - \\hat{f} = (f - \\mathbb{E}[\\hat{f}]) + (\\mathbb{E}[\\hat{f}] - \\hat{f}) + \\epsilon$. Bình phương hai vế và lấy kỳ vọng theo $\\mathcal{D}$ và $\\epsilon$: hạng tử chéo giữa $\\epsilon$ và các thành phần khác triệt tiêu vì $\\epsilon$ độc lập với $\\mathcal{D}$ và $\\mathbb{E}[\\epsilon] = 0$; hạng tử chéo $2(f - \\mathbb{E}[\\hat{f}])\\mathbb{E}[\\mathbb{E}[\\hat{f}] - \\hat{f}] = 0$. Kết quả còn lại 3 số hạng: $(f(x) - \\mathbb{E}[\\hat{f}(x)])^2 = \\text{Bias}^2$, $\\mathbb{E}[(\\hat{f}(x) - \\mathbb{E}[\\hat{f}(x)])^2] = \\text{Var}(\\hat{f})$, và $\\mathbb{E}[\\epsilon^2] = \\sigma^2$ (nhiễu bất khả quy - irreducible error)."
    },
    {
        "slug": "top04-ml-15-ridge-svd-shrinkage",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Ridge Regression",
            "SVD",
            "L2 Regularization"
        ],
        "difficulty": 4,
        "question": "Xét nghiệm hồi quy Ridge $w_{\\text{ridge}} = (X^T X + \\lambda I)^{-1} X^T y$. Sử dụng phân tích giá trị suy biến $X = U \\Sigma V^T$ với các giá trị suy biến $\\sigma_i$, dự báo của Ridge trên tập huấn luyện $\\hat{y}_{\\text{ridge}} = X w_{\\text{ridge}}$ thu hẹp (shrink) tọa độ của $y$ trên vector kỳ dị $u_i$ theo hệ số nào?",
        "options": [
            [
                "A",
                "$\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda}$"
            ],
            [
                "B",
                "$\\frac{\\sigma_i}{\\sigma_i + \\lambda}$"
            ],
            [
                "C",
                "$\\frac{\\lambda}{\\sigma_i^2 + \\lambda}$"
            ],
            [
                "D",
                "$1 - \\frac{\\lambda}{\\sigma_i^2}$"
            ]
        ],
        "correct": "A",
        "explanation": "Thay $X = U \\Sigma V^T$ vào biểu thức: $X(X^T X + \\lambda I)^{-1} X^T = U \\Sigma V^T (V \\Sigma^2 V^T + \\lambda I)^{-1} V \\Sigma U^T = U \\Sigma (\\Sigma^2 + \\lambda I)^{-1} \\Sigma U^T = U \\text{diag}\\left(\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda}\\right) U^T$. Do đó, tọa độ của $y$ dọc theo thành phần kỳ dị $u_i$ bị nhân với hệ số co $\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda} < 1$. Khi $\\sigma_i^2 \\ll \\lambda$ (các hướng biến thiên nhỏ), hệ số co tiệm cận 0, giúp dập tắt nhiễu."
    },
    {
        "slug": "top04-ml-16-lasso-soft-thresholding",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Lasso",
            "L1 Regularization",
            "Subgradient"
        ],
        "difficulty": 4,
        "question": "Trong bài toán hồi quy Lasso với ma trận thiết kế trực giao ($X^T X = I$), nghiệm đóng $\\hat{w}_j$ được xác định thông qua toán tử ngưỡng mềm (soft-thresholding operator) $S_{\\lambda}(z) = \\text{sign}(z) \\max(|z| - \\lambda, 0)$ theo công thức nào với nghiệm OLS thông thường $\\hat{w}_j^{\\text{OLS}} = x_j^T y$?",
        "options": [
            [
                "A",
                "$\\hat{w}_j = S_{\\lambda}(\\hat{w}_j^{\\text{OLS}}) = \\text{sign}(\\hat{w}_j^{\\text{OLS}}) \\max(|\\hat{w}_j^{\\text{OLS}}| - \\lambda, 0)$"
            ],
            [
                "B",
                "$\\hat{w}_j = \\frac{\\hat{w}_j^{\\text{OLS}}}{1 + \\lambda}$"
            ],
            [
                "C",
                "$\\hat{w}_j = \\hat{w}_j^{\\text{OLS}} \\cdot \\mathbb{I}(|\\hat{w}_j^{\\text{OLS}}| > \\lambda)$ (ngưỡng cứng)"
            ],
            [
                "D",
                "$\\hat{w}_j = \\hat{w}_j^{\\text{OLS}} - \\lambda$"
            ]
        ],
        "correct": "A",
        "explanation": "Khi $X^T X = I$, bài toán phân rã thành $d$ bài toán một biến độc lập: $\\min_{w_j} \\frac{1}{2} (w_j - \\hat{w}_j^{\\text{OLS}})^2 + \\lambda |w_j|$. Sử dụng điều kiện dưới đạo hàm (subgradient optimality): $0 \\in w_j - \\hat{w}_j^{\\text{OLS}} + \\lambda \\partial |w_j|$. Nếu $w_j > 0 \\Rightarrow w_j = \\hat{w}_j^{\\text{OLS}} - \\lambda$ (chỉ xảy ra khi $\\hat{w}_j^{\\text{OLS}} > \\lambda$). Nếu $w_j < 0 \\Rightarrow w_j = \\hat{w}_j^{\\text{OLS}} + \\lambda$ (khi $\\hat{w}_j^{\\text{OLS}} < -\\lambda$). Nếu $|\\hat{w}_j^{\\text{OLS}}| \\le \\lambda \\Rightarrow w_j = 0$. Tổng hợp lại chính là toán tử soft-thresholding $S_\\lambda(\\hat{w}_j^{\\text{OLS}})$."
    },
    {
        "slug": "top04-ml-17-elastic-net-grouping",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Elastic Net",
            "Collinearity",
            "Regularization"
        ],
        "difficulty": 4,
        "question": "Ưu điểm cốt lõi của Elastic Net (kết hợp phạt $\\lambda_1 \\|w\\|_1 + \\lambda_2 \\|w\\|_2^2$) so với Lasso thuần túy khi xử lý dữ liệu có các đặc trưng tương quan rất cao (collinear features) là gì?",
        "options": [
            [
                "A",
                "Hiệu ứng nhóm (grouping effect): Các biến tương quan cao có xu hướng cùng được chọn hoặc cùng bị loại với trọng số xấp xỉ nhau, thay vì Lasso chọn ngẫu nhiên một biến và triệt tiêu các biến còn lại"
            ],
            [
                "B",
                "Elastic Net luôn tìm được nghiệm giải tích chính xác mà không cần thuật toán lặp"
            ],
            [
                "C",
                "Elastic Net giới hạn số lượng biến được chọn không bao giờ vượt quá số mẫu $n$"
            ],
            [
                "D",
                "Độ phức tạp tính toán giảm từ $O(d^3)$ xuống $O(d)$"
            ]
        ],
        "correct": "A",
        "explanation": "Lasso có hai hạn chế lớn: (1) Nếu $p > n$, Lasso chỉ có thể chọn tối đa $n$ biến; (2) Nếu có một nhóm biến tương quan cao, Lasso có xu hướng chọn ngẫu nhiên một biến trong nhóm và gán trọng số 0 cho các biến khác. Thành phần L2 trong Elastic Net làm hàm mục tiêu trở nên lồi chặt (strictly convex), dẫn đến 'grouping effect': khoảng cách giữa các trọng số $|\\hat{w}_i - \\hat{w}_j|$ tỷ lệ thuận với $\\sqrt{2(1 - r)}$ (trong đó $r$ là tương quan mẫu giữa $x_i$ và $x_j$), do đó các biến tương quan cao sẽ có hệ số gần bằng nhau."
    },
    {
        "slug": "top04-ml-18-pca-equivalence",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "PCA",
            "Eigenvalues",
            "Dimensionality Reduction"
        ],
        "difficulty": 4,
        "question": "Xét tập dữ liệu đã chuẩn hóa tâm $\\sum x_i = 0$. Hai bài toán sau trong PCA: (1) Tìm vector đơn vị $u$ cực đại hóa phương sai hình chiếu $\\frac{1}{n} \\sum (u^T x_i)^2$; (2) Tìm vector đơn vị $u$ cực tiểu hóa sai số tái tạo $\\frac{1}{n} \\sum \\|x_i - (u^T x_i) u\\|^2$. Mối quan hệ giữa hai bài toán này là gì?",
        "options": [
            [
                "A",
                "Hai bài toán hoàn toàn tương đương nhau vì tổng phương sai hình chiếu và sai số tái tạo bằng hằng số $\\frac{1}{n} \\sum \\|x_i\\|^2$ theo định lý Pythagoras"
            ],
            [
                "B",
                "Bài toán (1) tìm vector riêng có trị riêng lớn nhất, bài toán (2) tìm vector riêng có trị riêng nhỏ nhất"
            ],
            [
                "C",
                "Bài toán (1) chỉ áp dụng cho phân phối chuẩn, bài toán (2) áp dụng cho phân phối bất kỳ"
            ],
            [
                "D",
                "Bài toán (2) yêu cầu giả định ma trận hiệp phương sai khả nghịch, còn (1) thì không"
            ]
        ],
        "correct": "A",
        "explanation": "Theo định lý Pythagoras, với mọi điểm $x_i$ và vector đơn vị $u$: $\\|x_i\\|^2 = \\|(u^T x_i) u\\|^2 + \\|x_i - (u^T x_i) u\\|^2 = (u^T x_i)^2 + \\|x_i - (u^T x_i) u\\|^2$. Lấy trung bình cộng trên toàn bộ $n$ mẫu: $\\frac{1}{n} \\sum \\|x_i\\|^2 = \\text{Var}(u^T X) + \\text{Reconstruction Error}$. Vì vế trái là tổng phương sai toàn phần không đổi (hằng số), việc cực tiểu hóa sai số tái tạo tương đương chính xác với việc cực đại hóa phương sai hình chiếu."
    },
    {
        "slug": "top04-ml-19-kernel-pca-centering",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Kernel PCA",
            "Gram Matrix",
            "Centering"
        ],
        "difficulty": 5,
        "question": "Trong Kernel PCA, vì các điểm trong không gian đặc trưng $\\phi(x_i)$ không được chuẩn hóa tâm sẵn ($\\sum \\phi(x_i) \\ne 0$), ma trận Gram $K$ phải được chuẩn hóa tâm thành $\\tilde{K}$. Công thức biến đổi ma trận đúng là:",
        "options": [
            [
                "A",
                "$\\tilde{K} = K - 1_N K - K 1_N + 1_N K 1_N$ với $1_N = \\frac{1}{N} \\mathbf{1}\\mathbf{1}^T$"
            ],
            [
                "B",
                "$\\tilde{K} = K - \\text{diag}(K)$"
            ],
            [
                "C",
                "$\\tilde{K} = K^{-1} (I - 1_N)$"
            ],
            [
                "D",
                "$\\tilde{K} = (I - 1_N) K^{-1} (I - 1_N)$"
            ]
        ],
        "correct": "A",
        "explanation": "Điểm đã chuẩn hóa tâm là $\\tilde{\\phi}(x_i) = \\phi(x_i) - \\frac{1}{N}\\sum_{k=1}^N \\phi(x_k)$. Tích vô hướng mới là $\\tilde{K}_{ij} = \\langle \\tilde{\\phi}(x_i), \\tilde{\\phi}(x_j) \\rangle = K_{ij} - \\frac{1}{N}\\sum_r K_{ir} - \\frac{1}{N}\\sum_s K_{sj} + \\frac{1}{N^2}\\sum_{r, s} K_{rs}$. Dưới dạng ma trận, với ma trận vuông $1_N = \\frac{1}{N} \\mathbf{1}_{N \\times N}$, ta có biểu thức cô đọng: $\\tilde{K} = (I - 1_N) K (I - 1_N) = K - 1_N K - K 1_N + 1_N K 1_N$."
    },
    {
        "slug": "top04-ml-20-tsne-crowding-student-t",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "t-SNE",
            "Crowding Problem",
            "Student-t"
        ],
        "difficulty": 4,
        "question": "Trong thuật toán t-SNE (van der Maaten & Hinton, 2008), tại sao phân phối Student-t với 1 bậc tự do (Cauchy distribution) được sử dụng để mô hình hóa xác suất tương đồng $q_{ij}$ trong không gian chiều thấp thay vì phân phối chuẩn Gauss?",
        "options": [
            [
                "A",
                "Phân phối Student-t có đuôi nặng (heavy-tailed), giúp giải quyết 'vấn đề chen chúc' (crowding problem) bằng cách cho phép các điểm cách xa vừa phải trong không gian cao được đẩy ra xa hơn nữa trong không gian 2D mà không làm bùng nổ hàm phạt"
            ],
            [
                "B",
                "Hàm mật độ Student-t tính toán nhanh hơn vì không cần hàm mũ $\\exp$"
            ],
            [
                "C",
                "Phân phối Gauss không thỏa mãn tính đối xứng $q_{ij} = q_{ji}$"
            ],
            [
                "D",
                "Phân phối Student-t đảm bảo hàm mất mát KL-divergence trở thành hàm lồi tuyệt đối"
            ]
        ],
        "correct": "A",
        "explanation": "Trong không gian cao chiều, thể tích của hình cầu tập trung chủ yếu ở phần vỏ biên. Khoảng cách giữa các cụm xa nhau chiếm phần lớn không gian. Khi chiếu xuống 2D, diện tích không đủ để chứa tất cả các cụm ở khoảng cách tương ứng nếu dùng phân phối Gauss, dẫn đến hiện tượng các cụm bị dồn ép, đè lên nhau ở trung tâm ('crowding problem'). Nhờ tính chất đuôi nặng của phân phối Student-t ($q_{ij} \\propto (1 + \\|y_i - y_j\\|^2)^{-1}$ suy giảm chậm hơn $\\exp(-\\|y_i - y_j\\|^2)$), để tạo ra cùng một xác suất nhỏ $q_{ij} = p_{ij}$, khoảng cách trong không gian 2D $\\|y_i - y_j\\|$ phải lớn hơn rất nhiều, tách biệt rõ ràng các cụm."
    },
    {
        "slug": "top04-ml-21-umap-cross-entropy",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "UMAP",
            "Topology",
            "Fuzzy Simplicial Sets"
        ],
        "difficulty": 4,
        "question": "Hàm mất mát mà UMAP tối ưu hóa giữa tập mờ đơn hình cao chiều (xác suất $p_{ij}$) và không gian thấp chiều (xác suất $q_{ij}$) là gì?",
        "options": [
            [
                "A",
                "Fuzzy Cross-Entropy: $C = \\sum_{i \\ne j} [p_{ij} \\ln\\frac{p_{ij}}{q_{ij}} + (1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}]$"
            ],
            [
                "B",
                "Kullback-Leibler divergence một chiều: $D_{KL}(P \\| Q) = \\sum p_{ij} \\ln\\frac{p_{ij}}{q_{ij}}$"
            ],
            [
                "C",
                "Khoảng cách Wasserstein cấp 1 (Earth Mover's Distance)"
            ],
            [
                "D",
                "Sai số toàn phương Frobenius $\\|P - Q\\|_F^2$"
            ]
        ],
        "correct": "A",
        "explanation": "Khác với t-SNE chỉ tối ưu hóa $D_{KL}(P \\| Q)$ (chỉ phạt khi $p_{ij}$ lớn mà $q_{ij}$ nhỏ - tức tập trung vào bảo toàn cấu trúc cục bộ lân cận), UMAP tối ưu hóa hàm Fuzzy Set Cross-Entropy: $\\sum [p_{ij} \\ln\\frac{p_{ij}}{q_{ij}} + (1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}]$. Thành phần thứ hai $(1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}$ tạo ra lực đẩy toàn cục khi $p_{ij} = 0$ nhưng $q_{ij}$ lớn, giúp UMAP bảo toàn cấu trúc vĩ mô toàn cục (global structure) tốt hơn hẳn t-SNE."
    },
    {
        "slug": "top04-ml-22-kmeans-convergence-wcss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "K-Means",
            "Lloyd Algorithm",
            "WCSS"
        ],
        "difficulty": 3,
        "question": "Khẳng định nào sau đây là ĐÚNG về sự hội tụ của thuật toán K-Means chuẩn (Lloyd's Algorithm) với hàm mục tiêu tổng bình phương khoảng cách trong cụm (WCSS)?",
        "options": [
            [
                "A",
                "Thuật toán luôn hội tụ sau một số hữu hạn bước lặp, nhưng chỉ đảm bảo đạt tới điểm cực tiểu cục bộ (local minimum) hoặc điểm yên ngựa, không đảm bảo cực tiểu toàn cục"
            ],
            [
                "B",
                "Thuật toán luôn hội tụ tới cực tiểu toàn cục nếu số lượng cụm $k \\le 3$"
            ],
            [
                "C",
                "WCSS có thể tăng lên sau một số bước gán nhãn cụm nếu dữ liệu có ngoại lai"
            ],
            [
                "D",
                "Thuật toán có thể lặp vô hạn nếu khởi tạo các tâm cụm trùng nhau"
            ]
        ],
        "correct": "A",
        "explanation": "Ở mỗi bước của Lloyd's algorithm: (1) Bước gán nhãn: mỗi điểm chọn tâm gần nhất, làm giảm hoặc giữ nguyên WCSS; (2) Bước cập nhật tâm: tâm mới là trọng tâm của các điểm trong cụm, cũng làm giảm hoặc giữ nguyên WCSS. Vì số cách phân chia $n$ điểm vào $k$ cụm là hữu hạn ($k^n$ cách) và hàm mục tiêu đơn điệu giảm và bị chặn dưới bởi 0, thuật toán bắt buộc phải hội tụ sau hữu hạn bước. Tuy nhiên vì WCSS không lồi, nghiệm chỉ là cực tiểu cục bộ và phụ thuộc mạnh vào khởi tạo."
    },
    {
        "slug": "top04-ml-23-kmeans-plus-plus-bound",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "K-Means++",
            "Approximation Ratio",
            "Sampling"
        ],
        "difficulty": 4,
        "question": "Thuật toán K-Means++ (Arthur & Vassilvitskii, 2007) khởi tạo các tâm cụm bằng cách lấy mẫu xác suất tỷ lệ với bình phương khoảng cách tới tâm gần nhất $D(x)^2$. Thuật toán này đảm bảo tỷ số xấp xỉ kỳ vọng (approximation ratio) so với nghiệm tối ưu toàn cục là bao nhiêu?",
        "options": [
            [
                "A",
                "$\\mathbb{E}[\\text{WCSS}] \\le 8(\\ln k + 2) \\text{WCSS}_{\\text{OPT}} = O(\\log k) \\text{WCSS}_{\\text{OPT}}$"
            ],
            [
                "B",
                "$\\mathbb{E}[\\text{WCSS}] \\le 2 \\text{WCSS}_{\\text{OPT}}$"
            ],
            [
                "C",
                "$\\mathbb{E}[\\text{WCSS}] \\le (1 + \\epsilon) \\text{WCSS}_{\\text{OPT}}$"
            ],
            [
                "D",
                "$\\mathbb{E}[\\text{WCSS}] = \\text{WCSS}_{\\text{OPT}}$ với xác suất $1 - 1/k$"
            ]
        ],
        "correct": "A",
        "explanation": "Định lý cốt lõi của Arthur & Vassilvitskii (2007) chứng minh rằng phương pháp lấy mẫu $D^2$-sampling đảm bảo giá trị WCSS kỳ vọng của nghiệm K-means++ thỏa mãn $\\mathbb{E}[\\phi] \\le 8(\\ln k + 2) \\phi_{\\text{OPT}}$. Đây là một giới hạn cận trên logarit $O(\\log k)$ cực kỳ chặt chẽ so với khởi tạo ngẫu nhiên thông thường (vốn có thể tệ vô hạn lần trong trường hợp xấu nhất)."
    },
    {
        "slug": "top04-ml-24-gmm-em-derivation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "GMM",
            "EM Algorithm",
            "Posterior"
        ],
        "difficulty": 4,
        "question": "Trong mô hình Gaussian Mixture Model (GMM) giải bằng thuật toán EM, công thức tính ma trận hiệp phương sai cập nhật $\\Sigma_k^{(t+1)}$ ở bước M thông qua trách nhiệm hậu nghiệm (posterior responsibility) $\\gamma_{ik} = P(z_i = k | x_i, \\theta^{(t)})$ là:",
        "options": [
            [
                "A",
                "$\\Sigma_k^{(t+1)} = \\frac{\\sum_{i=1}^n \\gamma_{ik} (x_i - \\mu_k^{(t+1)})(x_i - \\mu_k^{(t+1)})^T}{\\sum_{i=1}^n \\gamma_{ik}}$"
            ],
            [
                "B",
                "$\\Sigma_k^{(t+1)} = \\frac{1}{n} \\sum_{i=1}^n (x_i - \\mu_k^{(t)})(x_i - \\mu_k^{(t)})^T$"
            ],
            [
                "C",
                "$\\Sigma_k^{(t+1)} = \\sum_{i=1}^n \\gamma_{ik} (x_i x_i^T) - \\mu_k \\mu_k^T$"
            ],
            [
                "D",
                "$\\Sigma_k^{(t+1)} = \\text{diag}\\left(\\frac{\\sum \\gamma_{ik} x_i^2}{\\sum \\gamma_{ik}}\\right)$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong bước M của EM, ta tối đa hóa kỳ vọng của hàm log-likelihood đầy đủ (hàm Q) đối với các tham số. Đạo hàm theo ma trận nghịch đảo hiệp phương sai $\\Sigma_k^{-1}$ và cho bằng 0 dẫn tới: $\\Sigma_k = \\frac{\\sum_{i=1}^n \\gamma_{ik} (x_i - \\mu_k)(x_i - \\mu_k)^T}{\\sum_{i=1}^n \\gamma_{ik}}$, trong đó mẫu số $N_k = \\sum_{i=1}^n \\gamma_{ik}$ chính là số lượng mẫu hiệu dụng thuộc về thành phần Gauss thứ $k$."
    },
    {
        "slug": "top04-ml-25-dbscan-density-connected",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "DBSCAN",
            "Clustering",
            "Density"
        ],
        "difficulty": 3,
        "question": "Trong thuật toán phân cụm mật độ DBSCAN với hai siêu tham số $(\\epsilon, \\text{MinPts})$, mối quan hệ giữa hai điểm $p$ và $q$ được định nghĩa là 'kết nối mật độ' (density-connected) khi nào?",
        "options": [
            [
                "A",
                "Tồn tại một điểm $o$ sao cho cả $p$ và $q$ đều có thể đến được theo mật độ (density-reachable) từ $o$"
            ],
            [
                "B",
                "$p$ nằm trong lân cận $\\epsilon$ của $q$ và $q$ nằm trong lân cận $\\epsilon$ của $p$"
            ],
            [
                "C",
                "$p$ và $q$ đều là các điểm lõi (core points) và khoảng cách giữa chúng nhỏ hơn $\\epsilon$"
            ],
            [
                "D",
                "Số lượng điểm trong lân cận giao nhau của $p$ và $q$ lớn hơn MinPts"
            ]
        ],
        "correct": "A",
        "explanation": "Quan hệ 'đến được theo mật độ' (density-reachable) không có tính đối xứng nếu một trong hai điểm là điểm biên (border point). Để xây dựng định nghĩa cụm có tính đối xứng và phản xạ, DBSCAN định nghĩa hai điểm $p$ và $q$ là 'kết nối mật độ' (density-connected) nếu tồn tại điểm lõi $o$ sao cho cả $p$ và $q$ đều density-reachable từ $o$. Khi đó một cụm DBSCAN là một tập hợp cực đại các điểm kết nối mật độ với nhau."
    },
    {
        "slug": "top04-ml-26-hierarchical-lance-williams",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Hierarchical Clustering",
            "Lance-Williams",
            "Linkage"
        ],
        "difficulty": 4,
        "question": "Công thức truy hồi Lance-Williams cập nhật khoảng cách giữa một cụm mới hợp nhất $C_i \\cup C_j$ và một cụm khác $C_k$: $D(C_i \\cup C_j, C_k) = \\alpha_i D(C_i, C_k) + \\alpha_j D(C_j, C_k) + \\beta D(C_i, C_j) + \\gamma |D(C_i, C_k) - D(C_j, C_k)|$. Với phương pháp liên kết đơn (Single Linkage), các hệ số $(\\alpha_i, \\alpha_j, \\beta, \\gamma)$ có giá trị là:",
        "options": [
            [
                "A",
                "$\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = -1/2$"
            ],
            [
                "B",
                "$\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = 1/2$"
            ],
            [
                "C",
                "$\\alpha_i = \\frac{|C_i|}{|C_i|+|C_j|}, \\alpha_j = \\frac{|C_j|}{|C_i|+|C_j|}, \\beta = 0, \\gamma = 0$"
            ],
            [
                "D",
                "$\\alpha_i = 1, \\alpha_j = 1, \\beta = -1, \\gamma = 0$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Single Linkage, khoảng cách giữa $C_i \\cup C_j$ và $C_k$ là $\\min(D(C_i, C_k), D(C_j, C_k))$. Sử dụng đồng nhất thức $\\min(a, b) = \\frac{a + b - |a - b|}{2} = \\frac{1}{2} a + \\frac{1}{2} b - \\frac{1}{2} |a - b|$. So sánh với dạng tổng quát Lance-Williams, ta có ngay $\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = -1/2$. (Lưu ý: Complete Linkage dùng $\\max$ tương ứng với $\\gamma = +1/2$)."
    },
    {
        "slug": "top04-ml-27-curse-of-dimensionality-volume",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Curse of Dimensionality",
            "Geometry",
            "k-NN"
        ],
        "difficulty": 4,
        "question": "Xét hình cầu nội tiếp trong hình lập phương siêu không gian $d$ chiều cạnh $2r$. Tỷ số thể tích giữa hình cầu siêu vi $V_{\\text{sphere}}(d)$ và hình lập phương $V_{\\text{cube}}(d) = (2r)^d$ biến thiên như thế nào khi số chiều $d \\to \\infty$?",
        "options": [
            [
                "A",
                "Tiến về 0 với tốc độ siêu hàm mũ $\\frac{\\pi^{d/2}}{2^d \\Gamma(d/2 + 1)} \\to 0$, chứng minh rằng trong không gian nhiều chiều, thể tích tập trung hầu hết tại các góc ngoài của hình lập phương"
            ],
            [
                "B",
                "Tiến về 1 vì hình cầu tiệm cận lấp đầy hình lập phương"
            ],
            [
                "C",
                "Dao động tuần hoàn theo tính chẵn lẻ của $d$"
            ],
            [
                "D",
                "Tiến về hằng số $1/\\sqrt{2\\pi}$"
            ]
        ],
        "correct": "A",
        "explanation": "Thể tích hình cầu siêu không gian bán kính $r$ là $V(d) = \\frac{\\pi^{d/2}}{\\Gamma(d/2 + 1)} r^d$. Do đó tỷ số thể tích với hình lập phương cạnh $2r$ là: $\\frac{V_{\\text{sphere}}}{V_{\\text{cube}}} = \\frac{\\pi^{d/2}}{2^d \\Gamma(d/2 + 1)}$. Khi $d \\to \\infty$, mẫu số tăng theo hàm Gamma (tương đương $(d/2)!$, tăng nhanh hơn lũy thừa $c^d$), dẫn tới tỷ số tiến về 0 cực nhanh. Điều này chứng tỏ thể tích của siêu lập phương hầu như nằm toàn bộ ở các góc biên, khiến khoảng cách giữa các điểm dữ liệu bất kỳ đều xấp xỉ bằng nhau trong không gian cao chiều."
    },
    {
        "slug": "top04-ml-28-gaussian-naive-bayes-boundary",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "Naive Bayes",
            "Decision Boundary",
            "Gaussian"
        ],
        "difficulty": 4,
        "question": "Trong Gaussian Naive Bayes cho bài toán phân loại 2 lớp với các đặc trưng liên tục $x_j \\sim \\mathcal{N}(\\mu_{cj}, \\sigma_{cj}^2)$, ranh giới quyết định (decision boundary) giữa hai lớp trong không gian đặc trưng là một siêu phẳng tuyến tính khi và chỉ khi điều kiện nào sau đây được thỏa mãn?",
        "options": [
            [
                "A",
                "Phương sai của từng đặc trưng bằng nhau giữa hai lớp ($\\sigma_{1j}^2 = \\sigma_{2j}^2 = \\sigma_j^2, \\forall j$)"
            ],
            [
                "B",
                "Các đặc trưng phải hoàn toàn độc lập tuyến tính với nhau"
            ],
            [
                "C",
                "Xác suất tiên nghiệm của hai lớp phải bằng nhau ($P(y=1) = P(y=2)$)"
            ],
            [
                "D",
                "Số lượng đặc trưng $d$ phải lớn hơn kích thước mẫu $n$"
            ]
        ],
        "correct": "A",
        "explanation": "Tỷ số log-posterior là $\\ln \\frac{P(y=1|x)}{P(y=2|x)} = \\ln \\frac{P(y=1)}{P(y=2)} + \\sum_{j=1}^d \\left[ \\ln\\frac{\\sigma_{2j}}{\\sigma_{1j}} - \\frac{(x_j - \\mu_{1j})^2}{2\\sigma_{1j}^2} + \\frac{(x_j - \\mu_{2j})^2}{2\\sigma_{2j}^2} \\right]$. Khai triển các số hạng bậc hai chứa $x_j^2$: hệ số của $x_j^2$ là $\\frac{1}{2\\sigma_{2j}^2} - \\frac{1}{2\\sigma_{1j}^2}$. Ranh giới là tuyến tính khi và chỉ khi tất cả các số hạng bậc hai này bị triệt tiêu, tức $\\sigma_{1j}^2 = \\sigma_{2j}^2$ với mọi $j$. Nếu phương sai khác nhau, ranh giới quyết định là mặt bậc hai (quadratic boundary)."
    },
    {
        "slug": "top04-ml-29-roc-auc-mann-whitney",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "ROC-AUC",
            "Mann-Whitney U",
            "Evaluation Metrics"
        ],
        "difficulty": 4,
        "question": "Đại lượng diện tích dưới đường cong ROC (ROC-AUC) của một mô hình phân loại nhị phân tương đương chính xác với ý nghĩa xác suất nào sau đây?",
        "options": [
            [
                "A",
                "Xác suất để mô hình gán điểm số dự báo cho một mẫu dương được chọn ngẫu nhiên cao hơn điểm số của một mẫu âm được chọn ngẫu nhiên: $P(\\hat{s}(x^+) > \\hat{s}(x^-))$"
            ],
            [
                "B",
                "Tỷ lệ các mẫu dương được phân loại chính xác khi ngưỡng quyết định đặt tại 0.5"
            ],
            [
                "C",
                "Độ chính xác trung bình (Average Precision) trên toàn bộ các giá trị ngưỡng Recall"
            ],
            [
                "D",
                "Xác suất để một mẫu bất kỳ được phân loại đúng bởi bộ phân loại tối ưu Bayes"
            ]
        ],
        "correct": "A",
        "explanation": "Định lý tương đương giữa AUC và thống kê Wilcoxon-Mann-Whitney U khẳng định rằng: $\\text{AUC} = \\frac{1}{n^+ n^-} \\sum_{i=1}^{n^+} \\sum_{j=1}^{n^-} \\mathbb{I}(\\hat{s}(x_i^+) > \\hat{s}(x_j^-)) = P(\\hat{s}(X^+) > \\hat{s}(X^-))$. Đây là lý do tại sao ROC-AUC là thước đo khả năng xếp hạng (ranking quality) độc lập với ngưỡng phân loại và không phụ thuộc vào tỷ lệ mất cân bằng giữa hai lớp."
    },
    {
        "slug": "top04-ml-30-pr-auc-imbalance-baseline",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển",
        "tags": [
            "PR-AUC",
            "Imbalance",
            "Evaluation Metrics"
        ],
        "difficulty": 3,
        "question": "Trong bài toán mất cân bằng lớp nghiêm trọng (ví dụ mẫu dương chỉ chiếm $0.1\\%$ tổng dữ liệu), tại sao Precision-Recall AUC (PR-AUC) được ưu tiên sử dụng thay vì ROC-AUC, và đường cơ sở ngẫu nhiên (random baseline) của PR-AUC là bao nhiêu?",
        "options": [
            [
                "A",
                "ROC-AUC bị thổi phồng bởi số lượng cực lớn các mẫu True Negative (False Positive Rate luôn rất nhỏ); đường cơ sở ngẫu nhiên của PR-AUC bằng tỷ lệ mẫu dương $\\frac{P}{P+N} = 0.001$."
            ],
            [
                "B",
                "PR-AUC luôn có giá trị lớn hơn ROC-AUC; đường cơ sở của PR-AUC là $0.5$."
            ],
            [
                "C",
                "ROC-AUC không khả vi nên không thể vẽ được đường cong khi dữ liệu mất cân bằng."
            ],
            [
                "D",
                "PR-AUC không bị ảnh hưởng bởi Precision khi ngưỡng thay đổi."
            ]
        ],
        "correct": "A",
        "explanation": "Trong ROC curve, trục hoành là $FPR = \\frac{FP}{TN + FP}$. Khi $TN$ cực lớn (mất cân bằng nặng), một lượng lớn $FP$ vẫn cho ra $FPR \\approx 0$, làm cho đường ROC vọt lên góc trên bên trái tạo ra AUC cao ảo tưởng (> 0.95). Trong khi đó Precision $= \\frac{TP}{TP + FP}$ nhạy cảm trực tiếp với $FP$. Đối với một bộ phân loại ngẫu nhiên đoán xác suất độc lập, Precision kỳ vọng luôn bằng tỷ lệ mẫu dương $\\pi = \\frac{P}{P + N} = 0.001$. Do đó PR-AUC phản ánh trung thực hiệu năng phân loại trên lớp hiếm."
    }
]
