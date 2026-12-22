# -*- coding: utf-8 -*-
"""
Generator for Topics 4, 5, 6 (90 Questions Total):
- Topic 4: Học máy Cổ điển (30 câu)
- Topic 5: Mạng nơ-ron & Học sâu (30 câu)
- Topic 6: Thị giác máy tính (CV) (30 câu)
"""
import sys
import json
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DEST_DIR = Path(__file__).parent / "theory_packs" / "topics_300"
DEST_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# TOPIC 4: HỌC MÁY CỔ ĐIỂN (30 CÂU)
# =============================================================================
def get_topic_04():
    Q = []
    # 1. Logistic Regression Hessian
    Q.append({
        "slug": "top04-ml-01-logistic-hessian",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Logistic Regression", "Convex Optimization", "Hessian Matrix"],
        "difficulty": 4,
        "question": "Trong bài toán Logistic Regression nhị phân với hàm mất mát Negative Log-Likelihood $J(w) = -\\sum_{i=1}^n [y_i \\ln(\\sigma(w^T x_i)) + (1-y_i)\\ln(1-\\sigma(w^T x_i))]$, ma trận Hessian $H = \\nabla^2 J(w)$ có dạng nào sau đây và tính chất lồi của $J(w)$ được khẳng định như thế nào?",
        "options": [
            ("A", "$H = X^T S X$ với $S = \\text{diag}(\\sigma(w^T x_i)(1 - \\sigma(w^T x_i)))$, $H$ là ma trận nửa xác định dương (PSD), do đó $J(w)$ là hàm lồi."),
            ("B", "$H = -X^T S X$ với $S = \\text{diag}(\\sigma(w^T x_i))$, $H$ là ma trận nửa xác định âm, do đó hàm mất mát không có cực tiểu toàn cục."),
            ("C", "$H = X^T (y - \\hat{y}) X$, tính xác định của $H$ phụ thuộc vào dấu của sai số dự báo $y_i - \\hat{y}_i$."),
            ("D", "$H = 2 X^T X + \\lambda I$, ma trận luôn xác định dương với mọi $w$ chỉ khi có L2 regularization.")
        ],
        "correct": "A",
        "explanation": "Đạo hàm bậc nhất của $J(w)$ theo $w$ là $\\nabla J(w) = X^T (\\hat{y} - y)$ với $\\hat{y}_i = \\sigma(w^T x_i)$. Đạo hàm bậc hai cho ra ma trận Hessian: $H = \\nabla^2 J(w) = \\sum_{i=1}^n \\hat{y}_i (1 - \\hat{y}_i) x_i x_i^T = X^T S X$, trong đó $S = \\text{diag}(s_1, \\dots, s_n)$ với $s_i = \\hat{y}_i (1 - \\hat{y}_i) \\in (0, 1/4]$. Với mọi vector $v \\ne 0$, ta có $v^T H v = v^T X^T S X v = (X v)^T S (X v) = \\sum_{i=1}^n s_i (x_i^T v)^2 \\ge 0$. Do đó $H \\succeq 0$ (nửa xác định dương), chứng minh $J(w)$ là hàm lồi lồi trên $\\mathbb{R}^d$, mọi điểm dừng đều là cực tiểu toàn cục."
    })

    # 2. LDA Fisher Criterion
    Q.append({
        "slug": "top04-ml-02-lda-fisher-criterion",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Linear Discriminant Analysis", "Fisher Criterion", "Dimensionality Reduction"],
        "difficulty": 4,
        "question": "Trong Phân tích Thứ nguyên Tuyến tính Fisher (LDA) cho bài toán phân loại 2 lớp, mục tiêu là tìm vector chiếu $w$ cực đại hóa tỷ số Rayleigh mở rộng $J(w) = \\frac{w^T S_B w}{w^T S_W w}$, trong đó $S_B$ là Between-class Scatter và $S_W$ là Within-class Scatter. Hướng tối ưu của $w^*$ được xác định bằng công thức nào?",
        "options": [
            ("A", "$w^* \\propto S_W^{-1} (\\mu_1 - \\mu_2)$"),
            ("B", "$w^* \\propto S_B^{-1} (\\mu_1 + \\mu_2)$"),
            ("C", "$w^* \\propto (S_W + S_B)^{-1} (\\mu_1 - \\mu_2)$"),
            ("D", "$w^* \\propto S_W (\\mu_1 - \\mu_2)$")
        ],
        "correct": "A",
        "explanation": "Ma trận Between-class scatter cho 2 lớp là $S_B = (\\mu_1 - \\mu_2)(\\mu_1 - \\mu_2)^T$. Khi đó $S_B w = (\\mu_1 - \\mu_2) [(\\mu_1 - \\mu_2)^T w]$, nghĩa là $S_B w$ luôn cùng phương với vector $(\\mu_1 - \\mu_2)$. Lấy đạo hàm tỷ số Rayleigh mở rộng và cho bằng 0 dẫn tới phương trình trị riêng suy rộng $S_B w = \\lambda S_W w \\Rightarrow \\lambda S_W w = ((\\mu_1 - \\mu_2)^T w) (\\mu_1 - \\mu_2) \\Rightarrow w^* \\propto S_W^{-1} (\\mu_1 - \\mu_2)$."
    })

    # 3. SVM KKT & Complementary Slackness
    Q.append({
        "slug": "top04-ml-03-svm-kkt-complementary-slackness",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["SVM", "KKT Conditions", "Duality"],
        "difficulty": 4,
        "question": "Trong bài toán Soft-margin Support Vector Machine với hàm mục tiêu gốc $\\min_{w, b, \\xi} \\frac{1}{2}\\|w\\|^2 + C \\sum_{i=1}^n \\xi_i$ thỏa mãn $y_i(w^T x_i + b) \\ge 1 - \\xi_i$ và $\\xi_i \\ge 0$, các nhân tử Lagrange tương ứng là $\\alpha_i$ và $\\beta_i$. Theo điều kiện KKT (Karush-Kuhn-Tucker), một điểm dữ liệu $x_i$ nằm chính xác trên đường lề (margin boundary) khi và chỉ khi:",
        "options": [
            ("A", "$0 < \\alpha_i < C$ và $\\xi_i = 0$"),
            ("B", "$\\alpha_i = C$ và $\\xi_i > 0$"),
            ("C", "$\\alpha_i = 0$ và $\\xi_i = 0$"),
            ("D", "$\\alpha_i = C$ và $\\xi_i = 1$")
        ],
        "correct": "A",
        "explanation": "Từ điều kiện KKT: (1) $\\alpha_i [y_i(w^T x_i + b) - 1 + \\xi_i] = 0$; (2) $\\beta_i \\xi_i = 0$; (3) $\\alpha_i + \\beta_i = C$. Nếu điểm nằm trên lề, khoảng cách từ nó tới siêu phẳng phân cách đúng bằng lề, tức là $\\xi_i = 0$. Vì $\\xi_i = 0$, điều kiện KKT cho phép $\\beta_i > 0$. Kết hợp $\\alpha_i + \\beta_i = C$ và $\\beta_i > 0$, ta suy ra $\\alpha_i < C$. Đồng thời vì điểm là vector hỗ trợ kích hoạt ràng buộc lề nên $\\alpha_i > 0$. Vậy $0 < \\alpha_i < C$ tương ứng với các support vector nằm chính xác trên margin boundary."
    })

    # 4. Mercer's Theorem
    Q.append({
        "slug": "top04-ml-04-mercer-theorem-kernel",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Kernel Trick", "Mercer Theorem", "RKHS"],
        "difficulty": 4,
        "question": "Định lý Mercer (Mercer's Theorem) phát biểu điều kiện cần và đủ để một hàm nhân $K(x, z)$ tương đương với một tích vô hướng $\\langle \\phi(x), \\phi(z) \\rangle$ trong không gian Hilbert tái tạo (RKHS) là gì?",
        "options": [
            ("A", "$K(x, z)$ là hàm liên tục, đối xứng và ma trận Gram $G_{ij} = K(x_i, x_j)$ là nửa xác định dương với mọi tập mẫu hữu hạn $\{x_1, \\dots, x_n\}$."),
            ("B", "$K(x, z)$ có đạo hàm riêng cấp 2 liên tục và thỏa mãn phương trình Laplace $\\nabla^2 K = 0$."),
            ("C", "Ma trận Gram phải khả nghịch và có định thức $|G| > 0$ với mọi tập mẫu phân biệt."),
            ("D", "Hàm $K(x, z)$ phải có dạng tích $K(x, z) = f(x) f(z)$ với $f$ là hàm đơn điệu tăng.")
        ],
        "correct": "A",
        "explanation": "Theo định lý Mercer, một hàm nhân liên tục, đối xứng $K: \\mathcal{X} \\times \\mathcal{X} \\to \\mathbb{R}$ xác định một tích vô hướng trong không gian Hilbert khi và chỉ khi toán tử tích phân liên kết với nó là nửa xác định dương, tương đương với điều kiện ma trận Gram $K_{ij} = K(x_i, x_j)$ là ma trận nửa xác định dương (Positive Semi-Definite - PSD) với mọi tập điểm hữu hạn $\{x_1, \\dots, x_n\} \\subset \\mathcal{X}$, tức $c^T K c \\ge 0, \\forall c \\in \\mathbb{R}^n$."
    })

    # 5. RBF Kernel infinite dimensions
    Q.append({
        "slug": "top04-ml-05-rbf-kernel-taylor",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["RBF Kernel", "Feature Space", "Taylor Expansion"],
        "difficulty": 4,
        "question": "Hàm nhân RBF (Gaussian kernel) $K(x, z) = \\exp(-\\gamma \\|x - z\\|^2)$ ánh xạ các vector đầu vào vào không gian đặc trưng có số chiều vô hạn. Bản chất toán học nào giải thích việc không gian đặc trưng của RBF có số chiều vô hạn?",
        "options": [
            ("A", "Khai triển Taylor của hàm mũ $\\exp(2\\gamma x^T z) = \\sum_{k=0}^{\\infty} \\frac{(2\\gamma)^k}{k!} (x^T z)^k$ chứa vô hạn bậc đa thức của tích vô hướng."),
            ("B", "Hàm RBF không khả vi tại các điểm biên dẫn tới không gian Sobolov vô hạn chiều."),
            ("C", "Hàm Gauss có phân phối xác suất liên tục trên toàn bộ không gian $\\mathbb{R}^d$."),
            ("D", "Ma trận nghịch đảo của ma trận Gram RBF không bao giờ tồn tại trong không gian hữu hạn chiều.")
        ],
        "correct": "A",
        "explanation": "Ta phân tích: $K(x, z) = \\exp(-\\gamma \\|x\\|^2) \\exp(-\\gamma \\|z\\|^2) \\exp(2\\gamma x^T z)$. Sử dụng chuỗi Taylor cho thành phần $\\exp(2\\gamma x^T z) = \\sum_{k=0}^\\infty \\frac{(2\\gamma)^k}{k!} (x^T z)^k$. Mỗi hạng tử $(x^T z)^k$ tương ứng với một không gian đặc trưng đa thức bậc $k$. Vì chuỗi kéo dài đến $\\infty$, vector ánh xạ $\\phi(x)$ chứa tất cả các đơn thức tích của $x$ từ bậc 0 đến vô cùng, do đó không gian đặc trưng Hilbert của RBF có số chiều vô hạn."
    })

    # 6. Gini vs Entropy inequality
    Q.append({
        "slug": "top04-ml-06-gini-entropy-bound",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Decision Trees", "Gini Impurity", "Entropy"],
        "difficulty": 4,
        "question": "Xét một nút trong cây quyết định với phân phối xác suất các lớp là $p = (p_1, \\dots, p_C)$. Gọi $I_G(p) = 1 - \\sum_{k=1}^C p_k^2$ là Gini Impurity và $H(p) = -\\sum_{k=1}^C p_k \\ln(p_k)$ là Shannon Entropy (tính theo nats). Bất đẳng thức nào sau đây mô tả đúng mối quan hệ toán học giữa $I_G(p)$ và $H(p)$?",
        "options": [
            ("A", "$I_G(p) \\le H(p)$ với đẳng thức xảy ra khi và chỉ khi nút thuần khiết (chỉ chứa 1 lớp)"),
            ("B", "$I_G(p) \\ge H(p)$ với mọi phân phối xác suất $p$"),
            ("C", "$I_G(p) = \\frac{1}{2} H(p)^2$"),
            ("D", "$I_G(p)$ và $H(p)$ không thể so sánh vì phụ thuộc vào cơ số logarit và số lớp $C$")
        ],
        "correct": "A",
        "explanation": "Sử dụng bất đẳng thức cơ bản $\\ln(x) \\le x - 1$ với $x > 0$ (đẳng thức khi $x=1$). Đặt $x = 1/p_k$, ta có $\\ln(1/p_k) \\ge 1 - p_k \\iff -\\ln(p_k) \\ge 1 - p_k$. Nhân cả hai vế với $p_k \\ge 0$ và lấy tổng theo $k=1,\\dots,C$: $H(p) = -\\sum p_k \\ln(p_k) \\ge \\sum p_k (1 - p_k) = 1 - \\sum p_k^2 = I_G(p)$. Đẳng thức $H(p) = I_G(p) = 0$ đạt được khi và chỉ khi một lớp có $p_k = 1$ và các lớp khác bằng 0 (nút thuần khiết)."
    })

    # 7. C4.5 Gain Ratio
    Q.append({
        "slug": "top04-ml-07-c45-gain-ratio",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Decision Trees", "Information Gain", "C4.5"],
        "difficulty": 3,
        "question": "Thuật toán C4.5 sử dụng Gain Ratio thay vì Information Gain thuần túy của ID3 để khắc phục nhược điểm nào sau đây?",
        "options": [
            ("A", "Xu hướng thiên lệch (bias) ưu tiên chọn các thuộc tính có số lượng giá trị phân biệt lớn (high-cardinality) như ID hoặc ngày tháng"),
            ("B", "Hiện tượng cây phát triển quá sâu dẫn tới underfitting trên tập huấn luyện"),
            ("C", "Không thể xử lý được các đặc trưng liên tục (continuous features)"),
            ("D", "Độ phức tạp tính toán $O(2^n)$ khi tìm kiếm điểm cắt tối ưu")
        ],
        "correct": "A",
        "explanation": "Information Gain $IG(T, a) = H(T) - H(T|a)$ có xu hướng ưu tiên các thuộc tính có nhiều giá trị phân biệt (ví dụ số CMND/ID sinh viên), vì việc chia tập dữ liệu thành các nhóm có kích thước 1 làm $H(T|a) = 0$, tạo ra IG cực đại nhưng hoàn toàn không có khả năng tổng quát hóa. C4.5 chuẩn hóa bằng Split Information: $\\text{GainRatio}(T, a) = \\frac{IG(T, a)}{SplitInfo(a)}$, trong đó $SplitInfo(a) = -\\sum \\frac{|T_i|}{|T|} \\log_2 \\frac{|T_i|}{|T|}$, phạt nặng các thuộc tính phân chia thành quá nhiều nhánh nhỏ."
    })

    # 8. Random Forest OOB Error
    Q.append({
        "slug": "top04-ml-08-random-forest-oob",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Random Forest", "Bootstrap", "OOB Error"],
        "difficulty": 3,
        "question": "Trong kỹ thuật Bootstrap Aggregating (Bagging) của Random Forest với tập dữ liệu gồm $n$ mẫu, khi $n \\to \\infty$, xác suất để một mẫu bất kỳ KHÔNG được chọn vào tập huấn luyện của một cây cụ thể (trở thành Out-Of-Bag - OOB sample) xấp xỉ bằng bao nhiêu?",
        "options": [
            ("A", "$\\frac{1}{e} \\approx 36.8\\%$"),
            ("B", "$1 - \\frac{1}{e} \\approx 63.2\\%$"),
            ("C", "$50.0\\%$"),
            ("D", "$\\frac{1}{\\sqrt{2\\pi}} \\approx 39.9\\%$")
        ],
        "correct": "A",
        "explanation": "Mỗi lần rút có hoàn lại, xác suất một mẫu cụ thể không được chọn là $1 - \\frac{1}{n}$. Sau $n$ lần rút độc lập, xác suất mẫu đó không bao giờ được chọn là $(1 - \\frac{1}{n})^n$. Lấy giới hạn khi kích thước tập dữ liệu $n \\to \\infty$: $\\lim_{n \\to \\infty} \\left(1 - \\frac{1}{n}\\right)^n = e^{-1} = \\frac{1}{e} \\approx 0.367879 \\approx 36.8\\%$. Do đó khoảng 36.8% mẫu đóng vai trò là tập kiểm thử ngoài mẫu (OOB) cho cây đó."
    })

    # 9. AdaBoost Weight Update Derivation
    Q.append({
        "slug": "top04-ml-09-adaboost-exponential-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["AdaBoost", "Exponential Loss", "Ensemble"],
        "difficulty": 4,
        "question": "Trong thuật toán AdaBoost với hàm mất mát hàm mũ $L(y, f(x)) = \\exp(-y f(x))$ với $y \\in \\{-1, +1\\}$, trọng số của mô hình cơ sở thứ $m$ là $\\alpha_m = \\frac{1}{2} \\ln\\left(\\frac{1 - \\epsilon_m}{\\epsilon_m}\\right)$. Giá trị này được suy ra từ điều kiện tối ưu nào?",
        "options": [
            ("A", "Cực tiểu hóa hàm mất mát hàm mũ tổng thể $\\sum_{i=1}^n \\exp(-y_i (F_{m-1}(x_i) + \\alpha h_m(x_i)))$ theo tham số $\\alpha$"),
            ("B", "Tối đa hóa khoảng cách biên lề chuẩn hóa giữa các lớp nhị phân"),
            ("C", "Cân bằng phương sai giữa mô hình cơ sở $h_m$ và bộ phân loại tích lũy $F_{m-1}$"),
            ("D", "Triệt tiêu đạo hàm bậc nhất của hàm mất mát Cross-Entropy")
        ],
        "correct": "A",
        "explanation": "Tại bước $m$, ta tìm $\\alpha$ để cực tiểu hóa $E(\\alpha) = \\sum_{i=1}^n w_i^{(m)} \\exp(-y_i \\alpha h_m(x_i))$. Vì $y_i h_m(x_i) = 1$ khi phân loại đúng và $-1$ khi sai: $E(\\alpha) = e^{-\\alpha} \\sum_{y_i = h_m} w_i^{(m)} + e^{\\alpha} \\sum_{y_i \\ne h_m} w_i^{(m)} = e^{-\\alpha}(1 - \\epsilon_m) + e^{\\alpha}\\epsilon_m$. Đạo hàm theo $\\alpha$ và cho bằng 0: $-e^{-\\alpha}(1 - \\epsilon_m) + e^{\\alpha}\\epsilon_m = 0 \\iff e^{2\\alpha} = \\frac{1-\\epsilon_m}{\\epsilon_m} \\iff \\alpha = \\frac{1}{2} \\ln\\left(\\frac{1-\\epsilon_m}{\\epsilon_m}\\right)$."
    })

    # 10. Gradient Boosting Pseudo-residuals
    Q.append({
        "slug": "top04-ml-10-gbm-pseudo-residuals",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Gradient Boosting", "Pseudo-residuals", "Loss Function"],
        "difficulty": 4,
        "question": "Trong Gradient Boosting Machine (Friedman, 2001), các cây quyết định cơ sở ở vòng lặp thứ $m$ được khớp vào 'phần dư giả' (pseudo-residuals) $r_{im}$. Định nghĩa toán học tổng quát của $r_{im}$ đối với hàm mất mát khả vi tùy ý $L(y, F(x))$ là gì?",
        "options": [
            ("A", "$r_{im} = -\\left[ \\frac{\\partial L(y_i, F(x_i))}{\\partial F(x_i)} \\right]_{F(x) = F_{m-1}(x)}$"),
            ("B", "$r_{im} = y_i - F_{m-1}(x_i)$ bất kể hàm mất mát là gì"),
            ("C", "$r_{im} = \\left[ \\frac{\\partial^2 L(y_i, F(x_i))}{\\partial F(x_i)^2} \\right]_{F(x) = F_{m-1}(x)}$"),
            ("D", "$r_{im} = \\frac{y_i - F_{m-1}(x_i)}{\\text{Var}(y)}$")
        ],
        "correct": "A",
        "explanation": "Gradient Boosting xem bài toán tối ưu hóa ensemble như phương pháp Gradient Descent trong không gian hàm (function space). Để làm giảm hàm mục tiêu $\\sum L(y_i, F(x_i))$, hướng suy giảm nhanh nhất tại điểm $F_{m-1}(x_i)$ là gradient âm của hàm mất mát theo giá trị dự báo: $r_{im} = -\\left[ \\frac{\\partial L(y_i, F(x_i))}{\\partial F(x_i)} \\right]_{F=F_{m-1}}$. Khi hàm mất mát là MSE $L(y, F) = \\frac{1}{2}(y - F)^2$, đạo hàm âm trùng với phần dư cổ điển $y_i - F_{m-1}(x_i)$."
    })

    # 11. XGBoost Second-Order Expansion
    Q.append({
        "slug": "top04-ml-11-xgboost-second-order-split",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["XGBoost", "Taylor Expansion", "Splitting Criterion"],
        "difficulty": 5,
        "question": "Trong XGBoost, sử dụng khai triển Taylor bậc 2 của hàm mất mát với $g_i = \\partial_{\\hat{y}} L(y_i, \\hat{y}^{(t-1)})$ và $h_i = \\partial^2_{\\hat{y}} L(y_i, \\hat{y}^{(t-1)})$, trọng số tối ưu của lá $j$ với tập chỉ số mẫu $I_j$ và hệ số điều chuẩn L2 $\\lambda$ là $w_j^* = -\\frac{\\sum_{i \\in I_j} g_i}{\\sum_{i \\in I_j} h_i + \\lambda}$. Công thức tính độ lợi phân chia (Split Gain) khi tách lá thành lá trái $I_L$ và lá phải $I_R$ là gì?",
        "options": [
            ("A", "$\\text{Gain} = \\frac{1}{2} \\left[ \\frac{(\\sum_{i \\in I_L} g_i)^2}{\\sum_{i \\in I_L} h_i + \\lambda} + \\frac{(\\sum_{i \\in I_R} g_i)^2}{\\sum_{i \\in I_R} h_i + \\lambda} - \\frac{(\\sum_{i \\in I} g_i)^2}{\\sum_{i \\in I} h_i + \\lambda} \\right] - \\gamma$"),
            ("B", "$\\text{Gain} = \\frac{(\\sum_{i \\in I_L} g_i)^2}{\\sum_{i \\in I_L} h_i} + \\frac{(\\sum_{i \\in I_R} g_i)^2}{\\sum_{i \\in I_R} h_i} - \\gamma$"),
            ("C", "$\\text{Gain} = \\sum_{i \\in I_L} (y_i - \\bar{y}_L)^2 + \\sum_{i \\in I_R} (y_i - \\bar{y}_R)^2 - \\lambda$"),
            ("D", "$\\text{Gain} = \\frac{1}{2} \\left[ \\frac{\\sum_{i \\in I_L} g_i}{\\sum_{i \\in I_L} h_i + \\lambda} + \\frac{\\sum_{i \\in I_R} g_i}{\\sum_{i \\in I_R} h_i + \\lambda} \\right] - \\gamma$")
        ],
        "correct": "A",
        "explanation": "Hàm mục tiêu tối ưu cho một nút lá là $\\tilde{\\mathcal{L}}^* = -\\frac{1}{2} \\frac{(\\sum_{i \\in I} g_i)^2}{\\sum_{i \\in I} h_i + \\lambda} + \\gamma$. Khi phân chia thành nút trái $I_L$ và nút phải $I_R$, mức giảm mất mát (gain) đạt được bằng độ chênh lệch giữa điểm số trước và sau khi tách trừ đi chi phí phạt thêm một nút lá mới $\\gamma$: $\\text{Gain} = \\frac{1}{2} [ \\frac{G_L^2}{H_L + \\lambda} + \\frac{G_R^2}{H_R + \\lambda} - \\frac{G^2}{H + \\lambda} ] - \\gamma$, trong đó $G = \\sum g_i, H = \\sum h_i$."
    })

    # 12. LightGBM GOSS
    Q.append({
        "slug": "top04-ml-12-lightgbm-goss-efb",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["LightGBM", "GOSS", "Efficiency"],
        "difficulty": 4,
        "question": "Thuật toán GOSS (Gradient-based One-Side Sampling) trong LightGBM tối ưu hóa tốc độ huấn luyện mà vẫn giữ được độ chính xác dựa trên nguyên lý nào?",
        "options": [
            ("A", "Giữ lại tất cả các mẫu có gradient lớn (chưa được học tốt), lấy mẫu ngẫu nhiên một tỷ lệ nhỏ các mẫu có gradient bé, và nhân trọng số của các mẫu gradient bé này với hệ số bù $\\frac{1-a}{b}$."),
            ("B", "Loại bỏ hoàn toàn tất cả các mẫu có gradient lớn vì chúng là nhiễu ngoại lai (outliers)."),
            ("C", "Chia tập dữ liệu ngẫu nhiên thành $K$ phần và chỉ tính gradient trên 1 fold duy nhất ở mỗi cây."),
            ("D", "Lượng tử hóa gradient thành các số nguyên int8 trước khi tính tổng tại mỗi histogram bin.")
        ],
        "correct": "A",
        "explanation": "Các mẫu có gradient lớn đóng góp nhiều hơn vào thông tin tính độ lợi phân chia vì chúng có sai số huấn luyện cao. GOSS sắp xếp các mẫu theo độ lớn tuyệt đối của gradient, giữ lại top $a \\times 100\\%$ mẫu có gradient lớn nhất, sau đó lấy mẫu ngẫu nhiên $b \\times 100\\%$ từ tập còn lại (gradient nhỏ). Để đảm bảo ước lượng không chệch cho phân phối dữ liệu ban đầu, GOSS nhân trọng số của các mẫu gradient nhỏ với hệ số $\\frac{1-a}{b}$ khi tính gradient tổng."
    })

    # 13. CatBoost Ordered Boosting
    Q.append({
        "slug": "top04-ml-13-catboost-target-leakage",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["CatBoost", "Target Leakage", "Ordered Boosting"],
        "difficulty": 4,
        "question": "Cơ chế 'Ordered Boosting' và 'Target Encoding with Prior' trong CatBoost được thiết kế đặc biệt nhằm giải quyết hiện tượng tiêu cực nào trong các thuật toán Gradient Boosting truyền thống?",
        "options": [
            ("A", "Rò rỉ thông tin mục tiêu (Target Leakage) và dịch chuyển phân phối dự báo (Prediction Shift) khi mã hóa biến phân loại"),
            ("B", "Hiện tượng bùng nổ gradient khi số lượng đặc trưng liên tục quá lớn"),
            ("C", "Mất cân bằng dữ liệu giữa các lớp trong bài toán phân loại đa nhãn"),
            ("D", "Xung đột bộ nhớ VRAM khi tính toán trên nhiều GPU song song")
        ],
        "correct": "A",
        "explanation": "Trong GBDT truyền thống, target encoding tính trung bình nhãn mục tiêu cho từng giá trị hạng mục trên toàn tập dữ liệu, gây ra data leakage vì nhãn của mẫu thứ $i$ đã được dùng để tính đặc trưng cho chính nó. Hơn nữa, việc tính gradient trên cùng tập dữ liệu dùng để huấn luyện mô hình cơ sở dẫn đến hiện tượng 'Prediction Shift'. CatBoost sử dụng hoán vị ngẫu nhiên của các mẫu (ordered principle), chỉ tính target encoding và gradient cho mẫu $i$ dựa trên các mẫu xuất hiện TRƯỚC nó trong thứ tự hoán vị, triệt tiêu hoàn toàn rò rỉ thông tin mục tiêu."
    })

    # 14. Bias-Variance Decomposition
    Q.append({
        "slug": "top04-ml-14-bias-variance-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Bias-Variance", "Generalization", "Loss Decomposition"],
        "difficulty": 4,
        "question": "Cho mô hình quan sát $y = f(x) + \\epsilon$ với $\\mathbb{E}[\\epsilon] = 0$ và $\\text{Var}(\\epsilon) = \\sigma^2$. Với mô hình ước lượng $\\hat{f}(x)$ huấn luyện trên tập dữ liệu $\\mathcal{D}$, sai số toàn phương trung bình kỳ vọng $\\mathbb{E}_{\\mathcal{D}, \\epsilon}[(y - \\hat{f}(x))^2]$ được phân rã thành 3 thành phần nào?",
        "options": [
            ("A", "$(\\text{Bias}[\\hat{f}(x)])^2 + \\text{Var}[\\hat{f}(x)] + \\sigma^2$"),
            ("B", "$\\text{Bias}[\\hat{f}(x)] + \\text{Var}[\\hat{f}(x)] + 2\\sigma^2$"),
            ("C", "$(\\text{Bias}[\\hat{f}(x)])^2 + 2\\text{Cov}(\\hat{f}(x), \\epsilon) + \\sigma^2$"),
            ("D", "$\\text{Var}[f(x)] + \\text{Var}[\\hat{f}(x)] - 2\\text{Cov}(f(x), \\hat{f}(x))$")
        ],
        "correct": "A",
        "explanation": "Ta có $y - \\hat{f} = (f - \\mathbb{E}[\\hat{f}]) + (\\mathbb{E}[\\hat{f}] - \\hat{f}) + \\epsilon$. Bình phương hai vế và lấy kỳ vọng theo $\\mathcal{D}$ và $\\epsilon$: hạng tử chéo giữa $\\epsilon$ và các thành phần khác triệt tiêu vì $\\epsilon$ độc lập với $\\mathcal{D}$ và $\\mathbb{E}[\\epsilon] = 0$; hạng tử chéo $2(f - \\mathbb{E}[\\hat{f}])\\mathbb{E}[\\mathbb{E}[\\hat{f}] - \\hat{f}] = 0$. Kết quả còn lại 3 số hạng: $(f(x) - \\mathbb{E}[\\hat{f}(x)])^2 = \\text{Bias}^2$, $\\mathbb{E}[(\\hat{f}(x) - \\mathbb{E}[\\hat{f}(x)])^2] = \\text{Var}(\\hat{f})$, và $\\mathbb{E}[\\epsilon^2] = \\sigma^2$ (nhiễu bất khả quy - irreducible error)."
    })

    # 15. Ridge vs SVD Shrinkage
    Q.append({
        "slug": "top04-ml-15-ridge-svd-shrinkage",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Ridge Regression", "SVD", "L2 Regularization"],
        "difficulty": 4,
        "question": "Xét nghiệm hồi quy Ridge $w_{\\text{ridge}} = (X^T X + \\lambda I)^{-1} X^T y$. Sử dụng phân tích giá trị suy biến $X = U \\Sigma V^T$ với các giá trị suy biến $\\sigma_i$, dự báo của Ridge trên tập huấn luyện $\\hat{y}_{\\text{ridge}} = X w_{\\text{ridge}}$ thu hẹp (shrink) tọa độ của $y$ trên vector kỳ dị $u_i$ theo hệ số nào?",
        "options": [
            ("A", "$\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda}$"),
            ("B", "$\\frac{\\sigma_i}{\\sigma_i + \\lambda}$"),
            ("C", "$\\frac{\\lambda}{\\sigma_i^2 + \\lambda}$"),
            ("D", "$1 - \\frac{\\lambda}{\\sigma_i^2}$")
        ],
        "correct": "A",
        "explanation": "Thay $X = U \\Sigma V^T$ vào biểu thức: $X(X^T X + \\lambda I)^{-1} X^T = U \\Sigma V^T (V \\Sigma^2 V^T + \\lambda I)^{-1} V \\Sigma U^T = U \\Sigma (\\Sigma^2 + \\lambda I)^{-1} \\Sigma U^T = U \\text{diag}\\left(\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda}\\right) U^T$. Do đó, tọa độ của $y$ dọc theo thành phần kỳ dị $u_i$ bị nhân với hệ số co $\\frac{\\sigma_i^2}{\\sigma_i^2 + \\lambda} < 1$. Khi $\\sigma_i^2 \\ll \\lambda$ (các hướng biến thiên nhỏ), hệ số co tiệm cận 0, giúp dập tắt nhiễu."
    })

    # 16. Lasso Subgradient & Soft-Thresholding
    Q.append({
        "slug": "top04-ml-16-lasso-soft-thresholding",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Lasso", "L1 Regularization", "Subgradient"],
        "difficulty": 4,
        "question": "Trong bài toán hồi quy Lasso với ma trận thiết kế trực giao ($X^T X = I$), nghiệm đóng $\\hat{w}_j$ được xác định thông qua toán tử ngưỡng mềm (soft-thresholding operator) $S_{\\lambda}(z) = \\text{sign}(z) \\max(|z| - \\lambda, 0)$ theo công thức nào với nghiệm OLS thông thường $\\hat{w}_j^{\\text{OLS}} = x_j^T y$?",
        "options": [
            ("A", "$\\hat{w}_j = S_{\\lambda}(\\hat{w}_j^{\\text{OLS}}) = \\text{sign}(\\hat{w}_j^{\\text{OLS}}) \\max(|\\hat{w}_j^{\\text{OLS}}| - \\lambda, 0)$"),
            ("B", "$\\hat{w}_j = \\frac{\\hat{w}_j^{\\text{OLS}}}{1 + \\lambda}$"),
            ("C", "$\\hat{w}_j = \\hat{w}_j^{\\text{OLS}} \\cdot \\mathbb{I}(|\\hat{w}_j^{\\text{OLS}}| > \\lambda)$ (ngưỡng cứng)"),
            ("D", "$\\hat{w}_j = \\hat{w}_j^{\\text{OLS}} - \\lambda$")
        ],
        "correct": "A",
        "explanation": "Khi $X^T X = I$, bài toán phân rã thành $d$ bài toán một biến độc lập: $\\min_{w_j} \\frac{1}{2} (w_j - \\hat{w}_j^{\\text{OLS}})^2 + \\lambda |w_j|$. Sử dụng điều kiện dưới đạo hàm (subgradient optimality): $0 \\in w_j - \\hat{w}_j^{\\text{OLS}} + \\lambda \\partial |w_j|$. Nếu $w_j > 0 \\Rightarrow w_j = \\hat{w}_j^{\\text{OLS}} - \\lambda$ (chỉ xảy ra khi $\\hat{w}_j^{\\text{OLS}} > \\lambda$). Nếu $w_j < 0 \\Rightarrow w_j = \\hat{w}_j^{\\text{OLS}} + \\lambda$ (khi $\\hat{w}_j^{\\text{OLS}} < -\\lambda$). Nếu $|\\hat{w}_j^{\\text{OLS}}| \\le \\lambda \\Rightarrow w_j = 0$. Tổng hợp lại chính là toán tử soft-thresholding $S_\\lambda(\\hat{w}_j^{\\text{OLS}})$."
    })

    # 17. Elastic Net Grouping Effect
    Q.append({
        "slug": "top04-ml-17-elastic-net-grouping",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Elastic Net", "Collinearity", "Regularization"],
        "difficulty": 4,
        "question": "Ưu điểm cốt lõi của Elastic Net (kết hợp phạt $\\lambda_1 \\|w\\|_1 + \\lambda_2 \\|w\\|_2^2$) so với Lasso thuần túy khi xử lý dữ liệu có các đặc trưng tương quan rất cao (collinear features) là gì?",
        "options": [
            ("A", "Hiệu ứng nhóm (grouping effect): Các biến tương quan cao có xu hướng cùng được chọn hoặc cùng bị loại với trọng số xấp xỉ nhau, thay vì Lasso chọn ngẫu nhiên một biến và triệt tiêu các biến còn lại"),
            ("B", "Elastic Net luôn tìm được nghiệm giải tích chính xác mà không cần thuật toán lặp"),
            ("C", "Elastic Net giới hạn số lượng biến được chọn không bao giờ vượt quá số mẫu $n$"),
            ("D", "Độ phức tạp tính toán giảm từ $O(d^3)$ xuống $O(d)$")
        ],
        "correct": "A",
        "explanation": "Lasso có hai hạn chế lớn: (1) Nếu $p > n$, Lasso chỉ có thể chọn tối đa $n$ biến; (2) Nếu có một nhóm biến tương quan cao, Lasso có xu hướng chọn ngẫu nhiên một biến trong nhóm và gán trọng số 0 cho các biến khác. Thành phần L2 trong Elastic Net làm hàm mục tiêu trở nên lồi chặt (strictly convex), dẫn đến 'grouping effect': khoảng cách giữa các trọng số $|\\hat{w}_i - \\hat{w}_j|$ tỷ lệ thuận với $\\sqrt{2(1 - r)}$ (trong đó $r$ là tương quan mẫu giữa $x_i$ và $x_j$), do đó các biến tương quan cao sẽ có hệ số gần bằng nhau."
    })

    # 18. PCA Max Variance vs Min Reconstruction Error
    Q.append({
        "slug": "top04-ml-18-pca-equivalence",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["PCA", "Eigenvalues", "Dimensionality Reduction"],
        "difficulty": 4,
        "question": "Xét tập dữ liệu đã chuẩn hóa tâm $\\sum x_i = 0$. Hai bài toán sau trong PCA: (1) Tìm vector đơn vị $u$ cực đại hóa phương sai hình chiếu $\\frac{1}{n} \\sum (u^T x_i)^2$; (2) Tìm vector đơn vị $u$ cực tiểu hóa sai số tái tạo $\\frac{1}{n} \\sum \\|x_i - (u^T x_i) u\\|^2$. Mối quan hệ giữa hai bài toán này là gì?",
        "options": [
            ("A", "Hai bài toán hoàn toàn tương đương nhau vì tổng phương sai hình chiếu và sai số tái tạo bằng hằng số $\\frac{1}{n} \\sum \\|x_i\\|^2$ theo định lý Pythagoras"),
            ("B", "Bài toán (1) tìm vector riêng có trị riêng lớn nhất, bài toán (2) tìm vector riêng có trị riêng nhỏ nhất"),
            ("C", "Bài toán (1) chỉ áp dụng cho phân phối chuẩn, bài toán (2) áp dụng cho phân phối bất kỳ"),
            ("D", "Bài toán (2) yêu cầu giả định ma trận hiệp phương sai khả nghịch, còn (1) thì không")
        ],
        "correct": "A",
        "explanation": "Theo định lý Pythagoras, với mọi điểm $x_i$ và vector đơn vị $u$: $\\|x_i\\|^2 = \\|(u^T x_i) u\\|^2 + \\|x_i - (u^T x_i) u\\|^2 = (u^T x_i)^2 + \\|x_i - (u^T x_i) u\\|^2$. Lấy trung bình cộng trên toàn bộ $n$ mẫu: $\\frac{1}{n} \\sum \\|x_i\\|^2 = \\text{Var}(u^T X) + \\text{Reconstruction Error}$. Vì vế trái là tổng phương sai toàn phần không đổi (hằng số), việc cực tiểu hóa sai số tái tạo tương đương chính xác với việc cực đại hóa phương sai hình chiếu."
    })

    # 19. Kernel PCA Centering
    Q.append({
        "slug": "top04-ml-19-kernel-pca-centering",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Kernel PCA", "Gram Matrix", "Centering"],
        "difficulty": 5,
        "question": "Trong Kernel PCA, vì các điểm trong không gian đặc trưng $\\phi(x_i)$ không được chuẩn hóa tâm sẵn ($\\sum \\phi(x_i) \\ne 0$), ma trận Gram $K$ phải được chuẩn hóa tâm thành $\\tilde{K}$. Công thức biến đổi ma trận đúng là:",
        "options": [
            ("A", "$\\tilde{K} = K - 1_N K - K 1_N + 1_N K 1_N$ với $1_N = \\frac{1}{N} \\mathbf{1}\\mathbf{1}^T$"),
            ("B", "$\\tilde{K} = K - \\text{diag}(K)$"),
            ("C", "$\\tilde{K} = K^{-1} (I - 1_N)$"),
            ("D", "$\\tilde{K} = (I - 1_N) K^{-1} (I - 1_N)$")
        ],
        "correct": "A",
        "explanation": "Điểm đã chuẩn hóa tâm là $\\tilde{\\phi}(x_i) = \\phi(x_i) - \\frac{1}{N}\\sum_{k=1}^N \\phi(x_k)$. Tích vô hướng mới là $\\tilde{K}_{ij} = \\langle \\tilde{\\phi}(x_i), \\tilde{\\phi}(x_j) \\rangle = K_{ij} - \\frac{1}{N}\\sum_r K_{ir} - \\frac{1}{N}\\sum_s K_{sj} + \\frac{1}{N^2}\\sum_{r, s} K_{rs}$. Dưới dạng ma trận, với ma trận vuông $1_N = \\frac{1}{N} \\mathbf{1}_{N \\times N}$, ta có biểu thức cô đọng: $\\tilde{K} = (I - 1_N) K (I - 1_N) = K - 1_N K - K 1_N + 1_N K 1_N$."
    })

    # 20. t-SNE Crowding Problem
    Q.append({
        "slug": "top04-ml-20-tsne-crowding-student-t",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["t-SNE", "Crowding Problem", "Student-t"],
        "difficulty": 4,
        "question": "Trong thuật toán t-SNE (van der Maaten & Hinton, 2008), tại sao phân phối Student-t với 1 bậc tự do (Cauchy distribution) được sử dụng để mô hình hóa xác suất tương đồng $q_{ij}$ trong không gian chiều thấp thay vì phân phối chuẩn Gauss?",
        "options": [
            ("A", "Phân phối Student-t có đuôi nặng (heavy-tailed), giúp giải quyết 'vấn đề chen chúc' (crowding problem) bằng cách cho phép các điểm cách xa vừa phải trong không gian cao được đẩy ra xa hơn nữa trong không gian 2D mà không làm bùng nổ hàm phạt"),
            ("B", "Hàm mật độ Student-t tính toán nhanh hơn vì không cần hàm mũ $\\exp$"),
            ("C", "Phân phối Gauss không thỏa mãn tính đối xứng $q_{ij} = q_{ji}$"),
            ("D", "Phân phối Student-t đảm bảo hàm mất mát KL-divergence trở thành hàm lồi tuyệt đối")
        ],
        "correct": "A",
        "explanation": "Trong không gian cao chiều, thể tích của hình cầu tập trung chủ yếu ở phần vỏ biên. Khoảng cách giữa các cụm xa nhau chiếm phần lớn không gian. Khi chiếu xuống 2D, diện tích không đủ để chứa tất cả các cụm ở khoảng cách tương ứng nếu dùng phân phối Gauss, dẫn đến hiện tượng các cụm bị dồn ép, đè lên nhau ở trung tâm ('crowding problem'). Nhờ tính chất đuôi nặng của phân phối Student-t ($q_{ij} \\propto (1 + \\|y_i - y_j\\|^2)^{-1}$ suy giảm chậm hơn $\\exp(-\\|y_i - y_j\\|^2)$), để tạo ra cùng một xác suất nhỏ $q_{ij} = p_{ij}$, khoảng cách trong không gian 2D $\\|y_i - y_j\\|$ phải lớn hơn rất nhiều, tách biệt rõ ràng các cụm."
    })

    # 21. UMAP Fuzzy Simplicial Sets
    Q.append({
        "slug": "top04-ml-21-umap-cross-entropy",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["UMAP", "Topology", "Fuzzy Simplicial Sets"],
        "difficulty": 4,
        "question": "Hàm mất mát mà UMAP tối ưu hóa giữa tập mờ đơn hình cao chiều (xác suất $p_{ij}$) và không gian thấp chiều (xác suất $q_{ij}$) là gì?",
        "options": [
            ("A", "Fuzzy Cross-Entropy: $C = \\sum_{i \\ne j} [p_{ij} \\ln\\frac{p_{ij}}{q_{ij}} + (1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}]$"),
            ("B", "Kullback-Leibler divergence một chiều: $D_{KL}(P \\| Q) = \\sum p_{ij} \\ln\\frac{p_{ij}}{q_{ij}}$"),
            ("C", "Khoảng cách Wasserstein cấp 1 (Earth Mover's Distance)"),
            ("D", "Sai số toàn phương Frobenius $\\|P - Q\\|_F^2$")
        ],
        "correct": "A",
        "explanation": "Khác với t-SNE chỉ tối ưu hóa $D_{KL}(P \\| Q)$ (chỉ phạt khi $p_{ij}$ lớn mà $q_{ij}$ nhỏ - tức tập trung vào bảo toàn cấu trúc cục bộ lân cận), UMAP tối ưu hóa hàm Fuzzy Set Cross-Entropy: $\\sum [p_{ij} \\ln\\frac{p_{ij}}{q_{ij}} + (1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}]$. Thành phần thứ hai $(1 - p_{ij}) \\ln\\frac{1 - p_{ij}}{1 - q_{ij}}$ tạo ra lực đẩy toàn cục khi $p_{ij} = 0$ nhưng $q_{ij}$ lớn, giúp UMAP bảo toàn cấu trúc vĩ mô toàn cục (global structure) tốt hơn hẳn t-SNE."
    })

    # 22. K-Means Lloyd Convergence
    Q.append({
        "slug": "top04-ml-22-kmeans-convergence-wcss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["K-Means", "Lloyd Algorithm", "WCSS"],
        "difficulty": 3,
        "question": "Khẳng định nào sau đây là ĐÚNG về sự hội tụ của thuật toán K-Means chuẩn (Lloyd's Algorithm) với hàm mục tiêu tổng bình phương khoảng cách trong cụm (WCSS)?",
        "options": [
            ("A", "Thuật toán luôn hội tụ sau một số hữu hạn bước lặp, nhưng chỉ đảm bảo đạt tới điểm cực tiểu cục bộ (local minimum) hoặc điểm yên ngựa, không đảm bảo cực tiểu toàn cục"),
            ("B", "Thuật toán luôn hội tụ tới cực tiểu toàn cục nếu số lượng cụm $k \\le 3$"),
            ("C", "WCSS có thể tăng lên sau một số bước gán nhãn cụm nếu dữ liệu có ngoại lai"),
            ("D", "Thuật toán có thể lặp vô hạn nếu khởi tạo các tâm cụm trùng nhau")
        ],
        "correct": "A",
        "explanation": "Ở mỗi bước của Lloyd's algorithm: (1) Bước gán nhãn: mỗi điểm chọn tâm gần nhất, làm giảm hoặc giữ nguyên WCSS; (2) Bước cập nhật tâm: tâm mới là trọng tâm của các điểm trong cụm, cũng làm giảm hoặc giữ nguyên WCSS. Vì số cách phân chia $n$ điểm vào $k$ cụm là hữu hạn ($k^n$ cách) và hàm mục tiêu đơn điệu giảm và bị chặn dưới bởi 0, thuật toán bắt buộc phải hội tụ sau hữu hạn bước. Tuy nhiên vì WCSS không lồi, nghiệm chỉ là cực tiểu cục bộ và phụ thuộc mạnh vào khởi tạo."
    })

    # 23. K-Means++ D2 Sampling
    Q.append({
        "slug": "top04-ml-23-kmeans-plus-plus-bound",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["K-Means++", "Approximation Ratio", "Sampling"],
        "difficulty": 4,
        "question": "Thuật toán K-Means++ (Arthur & Vassilvitskii, 2007) khởi tạo các tâm cụm bằng cách lấy mẫu xác suất tỷ lệ với bình phương khoảng cách tới tâm gần nhất $D(x)^2$. Thuật toán này đảm bảo tỷ số xấp xỉ kỳ vọng (approximation ratio) so với nghiệm tối ưu toàn cục là bao nhiêu?",
        "options": [
            ("A", "$\\mathbb{E}[\\text{WCSS}] \\le 8(\\ln k + 2) \\text{WCSS}_{\\text{OPT}} = O(\\log k) \\text{WCSS}_{\\text{OPT}}$"),
            ("B", "$\\mathbb{E}[\\text{WCSS}] \\le 2 \\text{WCSS}_{\\text{OPT}}$"),
            ("C", "$\\mathbb{E}[\\text{WCSS}] \\le (1 + \\epsilon) \\text{WCSS}_{\\text{OPT}}$"),
            ("D", "$\\mathbb{E}[\\text{WCSS}] = \\text{WCSS}_{\\text{OPT}}$ với xác suất $1 - 1/k$")
        ],
        "correct": "A",
        "explanation": "Định lý cốt lõi của Arthur & Vassilvitskii (2007) chứng minh rằng phương pháp lấy mẫu $D^2$-sampling đảm bảo giá trị WCSS kỳ vọng của nghiệm K-means++ thỏa mãn $\\mathbb{E}[\\phi] \\le 8(\\ln k + 2) \\phi_{\\text{OPT}}$. Đây là một giới hạn cận trên logarit $O(\\log k)$ cực kỳ chặt chẽ so với khởi tạo ngẫu nhiên thông thường (vốn có thể tệ vô hạn lần trong trường hợp xấu nhất)."
    })

    # 24. GMM EM Algorithm Responsibilities
    Q.append({
        "slug": "top04-ml-24-gmm-em-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["GMM", "EM Algorithm", "Posterior"],
        "difficulty": 4,
        "question": "Trong mô hình Gaussian Mixture Model (GMM) giải bằng thuật toán EM, công thức tính ma trận hiệp phương sai cập nhật $\\Sigma_k^{(t+1)}$ ở bước M thông qua trách nhiệm hậu nghiệm (posterior responsibility) $\\gamma_{ik} = P(z_i = k | x_i, \\theta^{(t)})$ là:",
        "options": [
            ("A", "$\\Sigma_k^{(t+1)} = \\frac{\\sum_{i=1}^n \\gamma_{ik} (x_i - \\mu_k^{(t+1)})(x_i - \\mu_k^{(t+1)})^T}{\\sum_{i=1}^n \\gamma_{ik}}$"),
            ("B", "$\\Sigma_k^{(t+1)} = \\frac{1}{n} \\sum_{i=1}^n (x_i - \\mu_k^{(t)})(x_i - \\mu_k^{(t)})^T$"),
            ("C", "$\\Sigma_k^{(t+1)} = \\sum_{i=1}^n \\gamma_{ik} (x_i x_i^T) - \\mu_k \\mu_k^T$"),
            ("D", "$\\Sigma_k^{(t+1)} = \\text{diag}\\left(\\frac{\\sum \\gamma_{ik} x_i^2}{\\sum \\gamma_{ik}}\\right)$")
        ],
        "correct": "A",
        "explanation": "Trong bước M của EM, ta tối đa hóa kỳ vọng của hàm log-likelihood đầy đủ (hàm Q) đối với các tham số. Đạo hàm theo ma trận nghịch đảo hiệp phương sai $\\Sigma_k^{-1}$ và cho bằng 0 dẫn tới: $\\Sigma_k = \\frac{\\sum_{i=1}^n \\gamma_{ik} (x_i - \\mu_k)(x_i - \\mu_k)^T}{\\sum_{i=1}^n \\gamma_{ik}}$, trong đó mẫu số $N_k = \\sum_{i=1}^n \\gamma_{ik}$ chính là số lượng mẫu hiệu dụng thuộc về thành phần Gauss thứ $k$."
    })

    # 25. DBSCAN Reachability
    Q.append({
        "slug": "top04-ml-25-dbscan-density-connected",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["DBSCAN", "Clustering", "Density"],
        "difficulty": 3,
        "question": "Trong thuật toán phân cụm mật độ DBSCAN với hai siêu tham số $(\\epsilon, \\text{MinPts})$, mối quan hệ giữa hai điểm $p$ và $q$ được định nghĩa là 'kết nối mật độ' (density-connected) khi nào?",
        "options": [
            ("A", "Tồn tại một điểm $o$ sao cho cả $p$ và $q$ đều có thể đến được theo mật độ (density-reachable) từ $o$"),
            ("B", "$p$ nằm trong lân cận $\\epsilon$ của $q$ và $q$ nằm trong lân cận $\\epsilon$ của $p$"),
            ("C", "$p$ và $q$ đều là các điểm lõi (core points) và khoảng cách giữa chúng nhỏ hơn $\\epsilon$"),
            ("D", "Số lượng điểm trong lân cận giao nhau của $p$ và $q$ lớn hơn MinPts")
        ],
        "correct": "A",
        "explanation": "Quan hệ 'đến được theo mật độ' (density-reachable) không có tính đối xứng nếu một trong hai điểm là điểm biên (border point). Để xây dựng định nghĩa cụm có tính đối xứng và phản xạ, DBSCAN định nghĩa hai điểm $p$ và $q$ là 'kết nối mật độ' (density-connected) nếu tồn tại điểm lõi $o$ sao cho cả $p$ và $q$ đều density-reachable từ $o$. Khi đó một cụm DBSCAN là một tập hợp cực đại các điểm kết nối mật độ với nhau."
    })

    # 26. Lance-Williams Recurrence Formula
    Q.append({
        "slug": "top04-ml-26-hierarchical-lance-williams",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Hierarchical Clustering", "Lance-Williams", "Linkage"],
        "difficulty": 4,
        "question": "Công thức truy hồi Lance-Williams cập nhật khoảng cách giữa một cụm mới hợp nhất $C_i \\cup C_j$ và một cụm khác $C_k$: $D(C_i \\cup C_j, C_k) = \\alpha_i D(C_i, C_k) + \\alpha_j D(C_j, C_k) + \\beta D(C_i, C_j) + \\gamma |D(C_i, C_k) - D(C_j, C_k)|$. Với phương pháp liên kết đơn (Single Linkage), các hệ số $(\\alpha_i, \\alpha_j, \\beta, \\gamma)$ có giá trị là:",
        "options": [
            ("A", "$\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = -1/2$"),
            ("B", "$\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = 1/2$"),
            ("C", "$\\alpha_i = \\frac{|C_i|}{|C_i|+|C_j|}, \\alpha_j = \\frac{|C_j|}{|C_i|+|C_j|}, \\beta = 0, \\gamma = 0$"),
            ("D", "$\\alpha_i = 1, \\alpha_j = 1, \\beta = -1, \\gamma = 0$")
        ],
        "correct": "A",
        "explanation": "Trong Single Linkage, khoảng cách giữa $C_i \\cup C_j$ và $C_k$ là $\\min(D(C_i, C_k), D(C_j, C_k))$. Sử dụng đồng nhất thức $\\min(a, b) = \\frac{a + b - |a - b|}{2} = \\frac{1}{2} a + \\frac{1}{2} b - \\frac{1}{2} |a - b|$. So sánh với dạng tổng quát Lance-Williams, ta có ngay $\\alpha_i = 1/2, \\alpha_j = 1/2, \\beta = 0, \\gamma = -1/2$. (Lưu ý: Complete Linkage dùng $\\max$ tương ứng với $\\gamma = +1/2$)."
    })

    # 27. Curse of Dimensionality Volume Ratio
    Q.append({
        "slug": "top04-ml-27-curse-of-dimensionality-volume",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Curse of Dimensionality", "Geometry", "k-NN"],
        "difficulty": 4,
        "question": "Xét hình cầu nội tiếp trong hình lập phương siêu không gian $d$ chiều cạnh $2r$. Tỷ số thể tích giữa hình cầu siêu vi $V_{\\text{sphere}}(d)$ và hình lập phương $V_{\\text{cube}}(d) = (2r)^d$ biến thiên như thế nào khi số chiều $d \\to \\infty$?",
        "options": [
            ("A", "Tiến về 0 với tốc độ siêu hàm mũ $\\frac{\\pi^{d/2}}{2^d \\Gamma(d/2 + 1)} \\to 0$, chứng minh rằng trong không gian nhiều chiều, thể tích tập trung hầu hết tại các góc ngoài của hình lập phương"),
            ("B", "Tiến về 1 vì hình cầu tiệm cận lấp đầy hình lập phương"),
            ("C", "Dao động tuần hoàn theo tính chẵn lẻ của $d$"),
            ("D", "Tiến về hằng số $1/\\sqrt{2\\pi}$")
        ],
        "correct": "A",
        "explanation": "Thể tích hình cầu siêu không gian bán kính $r$ là $V(d) = \\frac{\\pi^{d/2}}{\\Gamma(d/2 + 1)} r^d$. Do đó tỷ số thể tích với hình lập phương cạnh $2r$ là: $\\frac{V_{\\text{sphere}}}{V_{\\text{cube}}} = \\frac{\\pi^{d/2}}{2^d \\Gamma(d/2 + 1)}$. Khi $d \\to \\infty$, mẫu số tăng theo hàm Gamma (tương đương $(d/2)!$, tăng nhanh hơn lũy thừa $c^d$), dẫn tới tỷ số tiến về 0 cực nhanh. Điều này chứng tỏ thể tích của siêu lập phương hầu như nằm toàn bộ ở các góc biên, khiến khoảng cách giữa các điểm dữ liệu bất kỳ đều xấp xỉ bằng nhau trong không gian cao chiều."
    })

    # 28. Gaussian Naive Bayes Decision Boundary
    Q.append({
        "slug": "top04-ml-28-gaussian-naive-bayes-boundary",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["Naive Bayes", "Decision Boundary", "Gaussian"],
        "difficulty": 4,
        "question": "Trong Gaussian Naive Bayes cho bài toán phân loại 2 lớp với các đặc trưng liên tục $x_j \\sim \\mathcal{N}(\\mu_{cj}, \\sigma_{cj}^2)$, ranh giới quyết định (decision boundary) giữa hai lớp trong không gian đặc trưng là một siêu phẳng tuyến tính khi và chỉ khi điều kiện nào sau đây được thỏa mãn?",
        "options": [
            ("A", "Phương sai của từng đặc trưng bằng nhau giữa hai lớp ($\\sigma_{1j}^2 = \\sigma_{2j}^2 = \\sigma_j^2, \\forall j$)"),
            ("B", "Các đặc trưng phải hoàn toàn độc lập tuyến tính với nhau"),
            ("C", "Xác suất tiên nghiệm của hai lớp phải bằng nhau ($P(y=1) = P(y=2)$)"),
            ("D", "Số lượng đặc trưng $d$ phải lớn hơn kích thước mẫu $n$")
        ],
        "correct": "A",
        "explanation": "Tỷ số log-posterior là $\\ln \\frac{P(y=1|x)}{P(y=2|x)} = \\ln \\frac{P(y=1)}{P(y=2)} + \\sum_{j=1}^d \\left[ \\ln\\frac{\\sigma_{2j}}{\\sigma_{1j}} - \\frac{(x_j - \\mu_{1j})^2}{2\\sigma_{1j}^2} + \\frac{(x_j - \\mu_{2j})^2}{2\\sigma_{2j}^2} \\right]$. Khai triển các số hạng bậc hai chứa $x_j^2$: hệ số của $x_j^2$ là $\\frac{1}{2\\sigma_{2j}^2} - \\frac{1}{2\\sigma_{1j}^2}$. Ranh giới là tuyến tính khi và chỉ khi tất cả các số hạng bậc hai này bị triệt tiêu, tức $\\sigma_{1j}^2 = \\sigma_{2j}^2$ với mọi $j$. Nếu phương sai khác nhau, ranh giới quyết định là mặt bậc hai (quadratic boundary)."
    })

    # 29. ROC-AUC vs Wilcoxon-Mann-Whitney
    Q.append({
        "slug": "top04-ml-29-roc-auc-mann-whitney",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["ROC-AUC", "Mann-Whitney U", "Evaluation Metrics"],
        "difficulty": 4,
        "question": "Đại lượng diện tích dưới đường cong ROC (ROC-AUC) của một mô hình phân loại nhị phân tương đương chính xác với ý nghĩa xác suất nào sau đây?",
        "options": [
            ("A", "Xác suất để mô hình gán điểm số dự báo cho một mẫu dương được chọn ngẫu nhiên cao hơn điểm số của một mẫu âm được chọn ngẫu nhiên: $P(\\hat{s}(x^+) > \\hat{s}(x^-))$"),
            ("B", "Tỷ lệ các mẫu dương được phân loại chính xác khi ngưỡng quyết định đặt tại 0.5"),
            ("C", "Độ chính xác trung bình (Average Precision) trên toàn bộ các giá trị ngưỡng Recall"),
            ("D", "Xác suất để một mẫu bất kỳ được phân loại đúng bởi bộ phân loại tối ưu Bayes")
        ],
        "correct": "A",
        "explanation": "Định lý tương đương giữa AUC và thống kê Wilcoxon-Mann-Whitney U khẳng định rằng: $\\text{AUC} = \\frac{1}{n^+ n^-} \\sum_{i=1}^{n^+} \\sum_{j=1}^{n^-} \\mathbb{I}(\\hat{s}(x_i^+) > \\hat{s}(x_j^-)) = P(\\hat{s}(X^+) > \\hat{s}(X^-))$. Đây là lý do tại sao ROC-AUC là thước đo khả năng xếp hạng (ranking quality) độc lập với ngưỡng phân loại và không phụ thuộc vào tỷ lệ mất cân bằng giữa hai lớp."
    })

    # 30. PR-AUC under Imbalance
    Q.append({
        "slug": "top04-ml-30-pr-auc-imbalance-baseline",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học máy Cổ điển", "tags": ["PR-AUC", "Imbalance", "Evaluation Metrics"],
        "difficulty": 3,
        "question": "Trong bài toán mất cân bằng lớp nghiêm trọng (ví dụ mẫu dương chỉ chiếm $0.1\\%$ tổng dữ liệu), tại sao Precision-Recall AUC (PR-AUC) được ưu tiên sử dụng thay vì ROC-AUC, và đường cơ sở ngẫu nhiên (random baseline) của PR-AUC là bao nhiêu?",
        "options": [
            ("A", "ROC-AUC bị thổi phồng bởi số lượng cực lớn các mẫu True Negative (False Positive Rate luôn rất nhỏ); đường cơ sở ngẫu nhiên của PR-AUC bằng tỷ lệ mẫu dương $\\frac{P}{P+N} = 0.001$."),
            ("B", "PR-AUC luôn có giá trị lớn hơn ROC-AUC; đường cơ sở của PR-AUC là $0.5$."),
            ("C", "ROC-AUC không khả vi nên không thể vẽ được đường cong khi dữ liệu mất cân bằng."),
            ("D", "PR-AUC không bị ảnh hưởng bởi Precision khi ngưỡng thay đổi.")
        ],
        "correct": "A",
        "explanation": "Trong ROC curve, trục hoành là $FPR = \\frac{FP}{TN + FP}$. Khi $TN$ cực lớn (mất cân bằng nặng), một lượng lớn $FP$ vẫn cho ra $FPR \\approx 0$, làm cho đường ROC vọt lên góc trên bên trái tạo ra AUC cao ảo tưởng (> 0.95). Trong khi đó Precision $= \\frac{TP}{TP + FP}$ nhạy cảm trực tiếp với $FP$. Đối với một bộ phân loại ngẫu nhiên đoán xác suất độc lập, Precision kỳ vọng luôn bằng tỷ lệ mẫu dương $\\pi = \\frac{P}{P + N} = 0.001$. Do đó PR-AUC phản ánh trung thực hiệu năng phân loại trên lớp hiếm."
    })

    return Q

# =============================================================================
# TOPIC 5: MẠNG NƠ-RON & HỌC SÂU (30 CÂU)
# =============================================================================
def get_topic_05():
    Q = []
    # 1. Universal Approximation Theorem
    Q.append({
        "slug": "top05-dl-01-universal-approximation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Universal Approximation", "Cybenko", "Expressive Power"],
        "difficulty": 4,
        "question": "Định lý xấp xỉ phổ quát (Universal Approximation Theorem - Cybenko 1989, Hornik 1991) phát biểu rằng một mạng nơ-ron truyền thẳng (feedforward) chỉ cần một tầng ẩn duy nhất với số lượng nơ-ron hữu hạn có thể xấp xỉ hàm liên tục tùy ý trên tập compact của $\\mathbb{R}^n$ với sai số bé tùy ý, với điều kiện tiên quyết nào đối với hàm kích hoạt $\\sigma$?",
        "options": [
            ("A", "$\\sigma$ là hàm liên tục và phi đa thức (non-polynomial)"),
            ("B", "$\\sigma$ phải là hàm sigmoid hoặc tanh có đạo hàm bị chặn"),
            ("C", "$\\sigma$ phải là hàm lồi trên toàn bộ miền xác định"),
            ("D", "$\\sigma$ phải có tính chất chỉnh lưu tuyến tính như ReLU")
        ],
        "correct": "A",
        "explanation": "Theo định lý mở rộng của Leshno et al. (1993), điều kiện cần và đủ để mạng nơ-ron feedforward một tầng ẩn có khả năng xấp xỉ phổ quát mọi hàm liên tục trên không gian compact là hàm kích hoạt $\\sigma$ là hàm liên tục và KHÔNG PHẢI là đa thức (non-polynomial). Nếu $\\sigma$ là đa thức bậc $k$, tổ hợp tuyến tính các nơ-ron chỉ tạo ra đa thức bậc tối đa $k$, không thể xấp xỉ các hàm bậc cao hơn."
    })

    # 2. Reverse-mode AD Vector-Jacobian Product
    Q.append({
        "slug": "top05-dl-02-reverse-mode-vjp",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Automatic Differentiation", "Backpropagation", "VJP"],
        "difficulty": 4,
        "question": "Tại sao thuật toán lan truyền ngược (Backpropagation) tương đương với Tự động vi phân chế độ đảo ngược (Reverse-mode Automatic Differentiation) thay vì chế độ thuận (Forward-mode) lại là lựa chọn tối ưu cho việc huấn luyện mạng nơ-ron sâu?",
        "options": [
            ("A", "Vì hàm mất mát có đầu ra là vô hướng ($m=1$) trong khi số lượng tham số đầu vào rất lớn ($n \\gg 1$), Reverse-mode tính toàn bộ gradient $\\nabla_w L$ chỉ trong 1 lượt lan truyền ngược với độ phức tạp $O(1)$ lượt tính forward"),
            ("B", "Vì Forward-mode không thể tính được đạo hàm của các hàm kích hoạt không khả vi như ReLU"),
            ("C", "Vì Reverse-mode không yêu cầu lưu trữ các giá trị kích hoạt (activations) của lượt forward trong bộ nhớ"),
            ("D", "Vì Reverse-mode triệt tiêu hoàn toàn hiện tượng suy biến gradient")
        ],
        "correct": "A",
        "explanation": "Xét hàm $f: \\mathbb{R}^n \\to \\mathbb{R}^m$. Forward-mode tính tích Jacobian-Vector Product (JVP) với chi phí tỷ lệ với số chiều đầu vào $n$ (cần $n$ lượt duyệt forward). Reverse-mode tính Vector-Jacobian Product (VJP) với chi phí tỷ lệ với số chiều đầu ra $m$. Trong mạng nơ-ron, hàm mất mát là vô hướng ($m = 1$) còn số tham số có thể lên đến hàng triệu/hàng tỷ ($n \\sim 10^9$). Do đó Reverse-mode chỉ cần đúng 1 lượt backward để tính trọn vẹn gradient của tất cả $n$ tham số."
    })

    # 3. GELU Smoothness
    Q.append({
        "slug": "top05-dl-03-gelu-swish-activations",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Activation Functions", "GELU", "Swish"],
        "difficulty": 3,
        "question": "Hàm kích hoạt GELU (Gaussian Error Linear Unit, Hendrycks & Gimpel, 2016) được sử dụng rộng rãi trong BERT và GPT có công thức định nghĩa là $\\text{GELU}(x) = x \\cdot \\Phi(x)$ với $\\Phi(x) = P(X \\le x), X \\sim \\mathcal{N}(0, 1)$. Ưu thế lý thuyết nổi bật của GELU so với ReLU là gì?",
        "options": [
            ("A", "GELU trơn mượt, khả vi vô hạn, có tính phi đơn điệu (non-monotonic) và giữ lại gradient âm nhỏ cho các giá trị âm, loại bỏ hiện tượng 'Dying ReLU'"),
            ("B", "GELU chặn cả hai đầu trong khoảng $(-1, 1)$, giúp ngăn chặn hoàn toàn hiện tượng bùng nổ gradient"),
            ("C", "GELU có thể tính toán nhanh hơn ReLU vì không có phép so sánh logic $\\max(0, x)$"),
            ("D", "GELU là hàm tuyến tính hoàn toàn giúp mạng học nhanh hơn")
        ],
        "correct": "A",
        "explanation": "ReLU có đạo hàm bằng 0 khi $x < 0$, khiến nơ-ron có thể 'chết vĩnh viễn' nếu bị rơi vào vùng âm. Ngược lại, GELU có dạng $x \\cdot \\Phi(x)$, là hàm trơn khả vi mọi nơi. Tại vùng $x < 0$, GELU đạt cực tiểu tại $x \\approx -0.75$ với giá trị $\\approx -0.17$, mang tính phi đơn điệu. Tính chất này tạo ra gradient khác 0 cho các đầu vào âm nhỏ, giúp gradient tiếp tục chảy qua các nơ-ron và cải thiện đáng kể độ mượt của mặt mất mát."
    })

    # 4. Kaiming/He Initialization Derivation
    Q.append({
        "slug": "top05-dl-04-kaiming-he-initialization",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Weight Initialization", "He Initialization", "ReLU"],
        "difficulty": 4,
        "question": "Trong phương pháp khởi tạo Kaiming/He (He et al., 2015) dành cho mạng sử dụng hàm kích hoạt ReLU, phương sai của trọng số tầng thứ $l$ được chọn là $\\text{Var}(W_l) = \\frac{2}{n_{\\text{in}}}$. Hệ số số tử '2' xuất phát từ nguyên do toán học nào?",
        "options": [
            ("A", "Vì ReLU triệt tiêu một nửa phân phối tín hiệu (kỳ vọng $50\\%$ giá trị bị gán bằng 0 khi phân phối đối xứng quanh 0), làm giảm phương sai của tín hiệu sau kích hoạt xuống một nửa: $\\mathbb{E}[\\max(0, x)^2] = \\frac{1}{2} \\text{Var}(x)$"),
            ("B", "Vì mạng cần tính toán cả lượt đi tới (forward) và lượt đi lui (backward)"),
            ("C", "Vì trọng số được lấy từ phân phối chuẩn có 2 đuôi đối xứng"),
            ("D", "Hệ số 2 là hằng số Euler làm tròn để đảm bảo bán kính phổ bằng 1")
        ],
        "correct": "A",
        "explanation": "Xét $y = W x$ với $W$ và $x$ độc lập, kỳ vọng 0. Sau tầng kích hoạt ReLU, $z = \\max(0, y)$. Giả sử phân phối của $y$ đối xứng quanh 0, ta có $\\mathbb{E}[z^2] = \\int_0^\\infty y^2 p(y) dy = \\frac{1}{2} \\mathbb{E}[y^2] = \\frac{1}{2} n_{\\text{in}} \\text{Var}(W) \\text{Var}(x)$. Để phương sai tín hiệu không bị co cụm hay bùng nổ qua các tầng, ta cần $\\text{Var}(z) = \\text{Var}(x)$, tương đương $\\frac{1}{2} n_{\\text{in}} \\text{Var}(W) = 1 \\iff \\text{Var}(W) = \\frac{2}{n_{\\text{in}}}$."
    })

    # 5. Gradient Clipping Threshold
    Q.append({
        "slug": "top05-dl-05-gradient-clipping",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Optimization", "Gradient Clipping", "Exploding Gradients"],
        "difficulty": 3,
        "question": "Kỹ thuật cắt gradient theo chuẩn L2 (L2 Norm Gradient Clipping) cập nhật vector gradient $g$ theo quy tắc $g \\leftarrow g \\cdot \\frac{\\tau}{\\max(\\tau, \\|g\\|_2)}$ với ngưỡng $\\tau > 0$. Ưu điểm hình học quan trọng nhất của phép biến đổi này so với việc cắt từng phần tử (value clipping) là gì?",
        "options": [
            ("A", "Bảo toàn chính xác hướng của vector gradient trong không gian tham số, chỉ thay đổi độ dài bước nhảy khi vượt ngưỡng"),
            ("B", "Đưa chuẩn của gradient về chính xác bằng 0 khi gặp ngoại lai"),
            ("C", "Làm cho ma trận Hessian trở nên đối xứng và xác định dương"),
            ("D", "Tự động tăng tốc độ học khi độ dốc của mặt mất mát quá phẳng")
        ],
        "correct": "A",
        "explanation": "Khi cắt từng phần tử $g_i = \\text{clip}(g_i, -c, c)$, hướng của vector gradient bị bẻ cong lệch khỏi hướng giảm dốc nhất ban đầu. Ngược lại, phép chuẩn hóa theo chuẩn $g \\leftarrow g \\cdot \\frac{\\tau}{\\|g\\|_2}$ (khi $\\|g\\| > \\tau$) chỉ chia vector cho một đại lượng vô hướng dương, do đó hướng $\\frac{g}{\\|g\\|}$ hoàn toàn không đổi, giữ nguyên tính đúng đắn của phương pháp giảm dốc."
    })

    # 6. Batch Normalization Inference Smoothing
    Q.append({
        "slug": "top05-dl-06-batch-norm-loss-landscape",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Batch Normalization", "Loss Landscape", "Optimization"],
        "difficulty": 4,
        "question": "Nghiên cứu của Santurkar et al. (NeurIPS 2018 - 'How Does Batch Normalization Help Optimization?') đã chứng minh bằng thực nghiệm và lý thuyết rằng tác nhân chủ yếu giúp Batch Normalization tăng tốc huấn luyện KHÔNG PHẢI là giảm 'Internal Covariate Shift', mà là cơ chế nào?",
        "options": [
            ("A", "Làm phẳng và mượt mặt mất mát (Loss Landscape Smoothness), giảm hằng số Lipschitz của hàm mất mát và gradient, giúp gradient có tính dự báo cao hơn"),
            ("B", "Tạo ra tính trực giao hoàn hảo giữa các kênh đặc trưng"),
            ("C", "Tự động thay thế vai trò của các hàm kích hoạt phi tuyến"),
            ("D", "Thu nhỏ không gian nghiệm để loại bỏ hoàn toàn các điểm yên ngựa")
        ],
        "correct": "A",
        "explanation": "Santurkar et al. chứng minh rằng ngay cả khi chủ động bổ sung nhiễu phân phối (gây ra Covariate Shift lớn), mạng có BN vẫn hội tụ tốt. Về mặt giải tích, BN làm cho gradient $\\nabla L$ và ma trận Hessian $\\nabla^2 L$ ổn định hơn nhiều: chặn trên hằng số Lipschitz $\\beta$ của hàm mất mát nhỏ hơn đáng kể, triệt tiêu các thung lũng dốc đứng. Điều này cho phép sử dụng tốc độ học (learning rate) lớn hơn mà không lo bị phân kỳ."
    })

    # 7. LayerNorm vs BatchNorm for Sequence
    Q.append({
        "slug": "top05-dl-07-layer-norm-vs-batch-norm",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Layer Normalization", "Batch Normalization", "Transformers"],
        "difficulty": 3,
        "question": "Tại sao Layer Normalization (Ba, Kiros & Hinton, 2016) là chuẩn mực thay thế cho Batch Normalization trong các mô hình Transformer và chuỗi tuần tự?",
        "options": [
            ("A", "LayerNorm tính trung bình và phương sai trên toàn bộ chiều đặc trưng (hidden dimension) của từng mẫu độc lập, hoàn toàn không phụ thuộc vào kích thước batch và không bị ảnh hưởng bởi độ dài câu thay đổi"),
            ("B", "LayerNorm không cần các tham số khả học $\\gamma$ và $\\beta$ như BatchNorm"),
            ("C", "LayerNorm có thể huấn luyện nhanh hơn BatchNorm trên phần cứng GPU 10 lần"),
            ("D", "LayerNorm ép phân phối của mọi token trong batch về cùng một giá trị trung bình")
        ],
        "correct": "A",
        "explanation": "BatchNorm chuẩn hóa dọc theo trục batch ($N$), đòi hỏi kích thước batch đủ lớn và gặp khó khăn khi các câu có độ dài thay đổi (padding tokens làm méo thống kê batch). LayerNorm chuẩn hóa dọc theo trục đặc trưng ($D$) độc lập cho từng vị trí token và từng mẫu riêng biệt: $\\mu = \\frac{1}{D} \\sum_{j=1}^D x_{b, t, j}$. Do đó hành vi trong lúc huấn luyện và kiểm thử là hoàn toàn nhất quán, chạy hoàn hảo ngay cả với batch size = 1 hoặc câu có độ dài động."
    })

    # 8. Spectral Normalization Lipschtiz
    Q.append({
        "slug": "top05-dl-08-spectral-normalization-gan",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Spectral Normalization", "Lipschitz", "GAN"],
        "difficulty": 4,
        "question": "Trong huấn luyện mô hình GAN (Miyato et al., 2018), Spectral Normalization áp dụng phép chuẩn hóa ma trận trọng số $W_{\\text{SN}} = \\frac{W}{\\sigma(W)}$ với $\\sigma(W)$ là giá trị suy biến lớn nhất của $W$. Phép chuẩn hóa này đảm bảo tính chất toán học nào cho mạng Discriminator?",
        "options": [
            ("A", "Khống chế hằng số Lipschitz của toán tử affine không vượt quá 1 (1-Lipschitz continuity), ngăn chặn sự bùng nổ gradient và ổn định huấn luyện theo khoảng cách Wasserstein"),
            ("B", "Làm cho ma trận trọng số $W$ trở thành ma trận trực giao ($W^T W = I$)"),
            ("C", "Đảm bảo tất cả các trị riêng của $W$ đều là số thực dương"),
            ("D", "Triệt tiêu thành phần mode collapse trong Generator")
        ],
        "correct": "A",
        "explanation": "Chuẩn phổ của ma trận trọng số $\\|W\\|_2 = \\sigma_{\\max}(W) = \\sup_{h \\ne 0} \\frac{\\|W h\\|_2}{\\|h\\|_2}$. Khi chia ma trận cho $\\sigma(W)$, ta có $\\|W_{\\text{SN}}\\|_2 = 1$. Kết hợp với các hàm kích hoạt 1-Lipschitz (như ReLU, LeakyReLU), theo quy tắc hàm hợp, toàn bộ mạng nơ-ron sẽ thỏa mãn điều kiện 1-Lipschitz toàn cục $\\|f(x) - f(y)\\| \\le \\|x - y\\|$. Điều kiện này là cốt lõi theo định lý đối ngẫu Kantorovich-Rubinstein để Wasserstein GAN hội tụ ổn định."
    })

    # 9. AdamW vs L2 Regularization
    Q.append({
        "slug": "top05-dl-09-adamw-decoupled-weight-decay",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["AdamW", "Weight Decay", "L2 Regularization"],
        "difficulty": 4,
        "question": "Loshchilov & Hutter (ICLR 2019) chỉ ra rằng việc thêm L2 regularization vào hàm mất mát trong thuật toán Adam thông thường KHÔNG tương đương với Weight Decay chuẩn. Điểm khác biệt mấu chốt của AdamW (Decoupled Weight Decay) là gì?",
        "options": [
            ("A", "AdamW trừ trực tiếp lượng suy giảm trọng số $\\eta \\lambda w_t$ vào trọng số ở bước cập nhật cuối cùng, không cộng $\\lambda w$ vào gradient trước khi chia cho $\\sqrt{v_t} + \\epsilon$"),
            ("B", "AdamW sử dụng chuẩn L1 thay vì L2 để tạo ra trọng số thưa"),
            ("C", "AdamW đặt hệ số decay $\\lambda = 0$ trong suốt giai đoạn warm-up"),
            ("D", "AdamW chỉ áp dụng weight decay lên các tham số bias")
        ],
        "correct": "A",
        "explanation": "Trong Adam chuẩn với L2 penalty, gradient có thêm số hạng $\\lambda w$: $g_t \\leftarrow \\nabla L + \\lambda w$. Khi chia cho $\\sqrt{v_t}$, các trọng số có gradient lịch sử lớn ($v_t$ lớn) sẽ bị phạt ít hơn, trong khi các trọng số ít được cập nhật ($v_t$ nhỏ) lại bị phạt nặng hơn. AdamW tách rời (decouple) weight decay: cập nhật tham số theo công thức $w_{t+1} = (1 - \\eta_t \\lambda) w_t - \\alpha_t \\frac{\\hat{m}_t}{\\sqrt{\\hat{v}_t} + \\epsilon}$, đảm bảo tốc độ suy giảm trọng số độc lập hoàn toàn với độ lớn của gradient thích nghi."
    })

    # 10. Adam Bias Correction
    Q.append({
        "slug": "top05-dl-10-adam-bias-correction",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Adam", "Bias Correction", "Optimization"],
        "difficulty": 4,
        "question": "Trong thuật toán Adam (Kingma & Ba, 2014), các ước lượng moment bậc 1 và bậc 2 được hiệu chỉnh chệch theo công thức $\\hat{m}_t = \\frac{m_t}{1 - \\beta_1^t}$ và $\\hat{v}_t = \\frac{v_t}{1 - \\beta_2^t}$. Tại sao hệ số hiệu chỉnh $1 - \\beta^t$ là cần thiết ở các bước lặp đầu tiên?",
        "options": [
            ("A", "Vì $m_0$ và $v_0$ được khởi tạo bằng 0, ước lượng trung bình động bị chệch nghiêm trọng về phía 0 khi $t$ còn nhỏ; chia cho $(1 - \\beta^t)$ giúp ước lượng trở thành không chệch $\\mathbb{E}[\\hat{m}_t] = \\mathbb{E}[g_t]$"),
            ("B", "Để ngăn chặn tốc độ học bị phân kỳ về vô cùng ở bước khởi đầu"),
            ("C", "Để bù trừ sự sai lệch do làm tròn số học dấu phẩy động FP16"),
            ("D", "Để đảm bảo ma trận hiệp phương sai luôn dương")
        ],
        "correct": "A",
        "explanation": "Khai triển truy hồi: $m_t = (1 - \\beta_1) \\sum_{i=1}^t \\beta_1^{t-i} g_i$. Lấy kỳ vọng hai vế (giả sử gradient xuất phát từ cùng phân phối với kỳ vọng $\\mathbb{E}[g]$): $\\mathbb{E}[m_t] = \\mathbb{E}[g] (1 - \\beta_1) \\sum_{i=1}^t \\beta_1^{t-i} = \\mathbb{E}[g] (1 - \\beta_1) \\frac{1 - \\beta_1^t}{1 - \\beta_1} = \\mathbb{E}[g] (1 - \\beta_1^t)$. Vì $\\beta_1 = 0.9$, ở $t=1$ ta có $1 - \\beta_1^1 = 0.1$, tức $m_1$ chỉ bằng 10% giá trị thực. Chia cho $1 - \\beta_1^t$ đưa kỳ vọng về chính xác $\\mathbb{E}[g_t]$."
    })

    # 11. Monte Carlo Dropout Uncertainty
    Q.append({
        "slug": "top05-dl-11-mc-dropout-uncertainty",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Monte Carlo Dropout", "Bayesian Deep Learning", "Uncertainty"],
        "difficulty": 4,
        "question": "Phương pháp Monte Carlo Dropout (Gal & Ghahramani, ICML 2016) cho phép ước lượng độ bất định nhận thức (epistemic uncertainty) của mạng nơ-ron sâu bằng cách nào trong giai đoạn suy luận (inference)?",
        "options": [
            ("A", "Duy trì kích hoạt Dropout trong lúc suy luận và thực hiện $T$ lượt forward pass độc lập, sau đó tính phương sai của các đầu ra dự báo $\\frac{1}{T}\\sum (\\hat{y}_t - \\bar{y})^2$"),
            ("B", "Tính đạo hàm bậc 2 của hàm mất mát theo trọng số để xấp xỉ ma trận thông tin Fisher"),
            ("C", "Nhân trọng số với xác suất giữ lại $(1-p)$ một lần duy nhất tại inference"),
            ("D", "Huấn luyện đồng thời $K$ mô hình độc lập với các hạt giống ngẫu nhiên khác nhau")
        ],
        "correct": "A",
        "explanation": "Gal & Ghahramani chứng minh rằng một mạng nơ-ron có Dropout ở mọi tầng tương đương về mặt toán học với một phép xấp xỉ biến phân (variational approximation) của một Quá trình Gauss sâu (Deep Gaussian Process). Bằng cách bật Dropout lúc inference và lấy mẫu $T$ lần forward, các đầu ra $\{\\hat{y}^{(1)}, \\dots, \\hat{y}^{(T)}\\}$ là các mẫu rút ra từ phân phối hậu nghiệm của mô hình. Phương sai của tập mẫu này định lượng trực tiếp độ bất định mô hình (Epistemic/Model Uncertainty)."
    })

    # 12. Deep Double Descent
    Q.append({
        "slug": "top05-dl-12-deep-double-descent",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Double Descent", "Overparameterization", "Generalization"],
        "difficulty": 4,
        "question": "Hiện tượng 'Suy giảm kép' (Deep Double Descent - Belkin et al. 2019, Nakkiran et al. 2020) thách thức lý thuyết đánh đổi Bias-Variance cổ điển như thế nào khi độ phức tạp/kích thước mô hình vượt qua ngưỡng nội suy (interpolation threshold)?",
        "options": [
            ("A", "Khi số tham số bằng đúng số mẫu (ngưỡng nội suy), sai số kiểm thử đạt đỉnh cực đại; nhưng khi mô hình siêu tham số hóa ($P \\gg N$), sai số kiểm thử lại tiếp tục giảm xuống mức thấp hơn cả mô hình tối ưu cổ điển"),
            ("B", "Mô hình càng nhiều tham số thì sai số huấn luyện và sai số kiểm thử đều tăng lên gấp đôi"),
            ("C", "Sai số kiểm thử luôn có dạng chữ U với duy nhất một điểm cực tiểu toàn cục"),
            ("D", "Hiện tượng chỉ xảy ra khi sử dụng hàm kích hoạt phi tuyến dạng bậc thang")
        ],
        "correct": "A",
        "explanation": "Theo thống kê cổ điển, khi mô hình quá phức tạp, variance bùng nổ dẫn tới overfitting (đường chữ U). Tuy nhiên trong Deep Learning, tại 'ngưỡng nội suy' (interpolation boundary - nơi mô hình vừa đủ số tham số để đạt 0 training error), nghiệm bị ép buộc gò bó khiến chuẩn của nghiệm $\\|w\\|$ bùng nổ, tạo ra đỉnh sai số kiểm thử. Khi số tham số tiếp tục tăng vượt bậc ($P \\gg N$), không gian nghiệm đạt 0 training error trở nên vô hạn; thuật toán tối ưu (SGD) ngầm định chọn nghiệm có chuẩn nhỏ nhất (minimum-norm interpolator), giúp mặt hàm trơn mượt trở lại và tổng quát hóa tốt hơn (descent thứ hai)."
    })

    # 13. ResNet Identity Shortcut Gradient Highway
    Q.append({
        "slug": "top05-dl-13-resnet-gradient-highway",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["ResNet", "Skip Connections", "Vanishing Gradients"],
        "difficulty": 4,
        "question": "Xét khối Residual $x_{l+1} = x_l + \\mathcal{F}(x_l, W_l)$. Dưới góc độ giải tích lan truyền ngược, tại sao kết nối đồng nhất (Identity Shortcut) giải quyết triệt để vấn đề suy biến gradient khi mạng sâu tới hàng trăm tầng?",
        "options": [
            ("A", "Đạo hàm theo tầng nông có dạng $\\frac{\\partial L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\left( I + \\frac{\\partial}{\\partial x_l} \\sum_{i=l}^{L-1} \\mathcal{F}_i \\right)$, số hạng đơn vị $I$ đảm bảo gradient luôn có một đường truyền trực tiếp không bị triệt tiêu về 0"),
            ("B", "Kết nối tắt biến ma trận trọng số thành ma trận chéo"),
            ("C", "Hàm phần dư $\\mathcal{F}$ luôn có đạo hàm bằng 0 ở mọi điểm"),
            ("D", "Shortcut ép các giá trị kích hoạt nằm trong khoảng $[0, 1]$")
        ],
        "correct": "A",
        "explanation": "Bằng cách khai triển đệ quy: $x_L = x_l + \\sum_{i=l}^{L-1} \\mathcal{F}(x_i, W_i)$. Khi tính đạo hàm theo quy tắc chuỗi: $\\frac{\\partial L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\frac{\\partial x_L}{\\partial x_l} = \\frac{\\partial L}{\\partial x_L} \\left( I + \\frac{\\partial}{\\partial x_l} \\sum_{i=l}^{L-1} \\mathcal{F}_i \\right)$. Ngay cả khi thành phần đạo hàm của các tầng sâu $\\frac{\\partial \\mathcal{F}}{\\partial x}$ tiến về 0, sự hiện diện của ma trận đơn vị $I$ đảm bảo gradient $\\frac{\\partial L}{\\partial x_L}$ từ tầng cao nhất được bảo toàn và truyền thẳng ngược về tầng $l$ mà không bị suy biến dạng tích chuỗi ma trận."
    })

    # 14. DenseNet Concatenation vs Growth Rate
    Q.append({
        "slug": "top05-dl-14-densenet-growth-rate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["DenseNet", "Growth Rate", "Feature Reuse"],
        "difficulty": 3,
        "question": "Trong kiến trúc DenseNet (Huang et al., CVPR 2017), tham số 'Growth Rate' ($k$) đại diện cho đại lượng nào và cơ chế kết nối giữa các tầng khác ResNet như thế nào?",
        "options": [
            ("A", "$k$ là số lượng kênh đặc trưng (feature maps) mà mỗi tầng tạo ra; DenseNet nối ghép (concatenate) đặc trưng của tất cả các tầng trước đó thay vì cộng (addition) như ResNet"),
            ("B", "$k$ là tỷ lệ mở rộng số lượng nơ-ron sau mỗi tầng pooling"),
            ("C", "$k$ là số lượng tầng tối đa trong một khối dense"),
            ("D", "$k$ là hệ số suy giảm tốc độ học trong quá trình huấn luyện")
        ],
        "correct": "A",
        "explanation": "Trong DenseNet, đầu vào của tầng thứ $l$ là phép ghép nối (channel concatenation) toàn bộ đầu ra của các tầng từ $0$ đến $l-1$: $x_l = H_l([x_0, x_1, \\dots, x_{l-1}])$. Mỗi tầng $H_l$ sinh ra đúng $k$ bản đồ đặc trưng mới ($k$ được gọi là growth rate, thường nhỏ như 12 hoặc 32). Điều này thúc đẩy tái sử dụng đặc trưng tối đa (feature reuse) và gradient lan truyền trực tiếp tới tất cả các tầng."
    })

    # 15. LSTM Constant Error Carousel
    Q.append({
        "slug": "top05-dl-15-lstm-cec-additive-state",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["LSTM", "Constant Error Carousel", "Cell State"],
        "difficulty": 4,
        "question": "Cơ chế cốt lõi nào trong kiến trúc Long Short-Term Memory (LSTM - Hochreiter & Schmidhuber, 1997) giải quyết hiện tượng triệt tiêu gradient qua thời gian dài của mạng RNN truyền thống?",
        "options": [
            ("A", "Trục trạng thái ô nhớ (Cell State) cập nhật theo cơ chế cộng tuyến tính $C_t = f_t \\odot C_{t-1} + i_t \\odot \\tilde{C}_t$, đóng vai trò như một vòng chuyền lỗi liên tục (Constant Error Carousel - CEC)"),
            ("B", "Cổng quên (Forget Gate) luôn được cố định bằng 1 trong suốt quá trình huấn luyện"),
            ("C", "Thay thế hoàn toàn phép nhân ma trận trọng số bằng phép tích chập 1D"),
            ("D", "Sử dụng hàm kích hoạt tuyến tính $f(x) = x$ cho cổng đầu ra")
        ],
        "correct": "A",
        "explanation": "Trong RNN chuẩn, $h_t = \\tanh(W h_{t-1})$, đạo hàm lan truyền qua thời gian nhân dồn ma trận trọng số $W^T \\text{diag}(1 - h^2)$, dẫn tới phân rã hàm mũ khi độ dài chuỗi lớn. Trong LSTM, trạng thái ô nhớ cập nhật theo phép cộng: $\\frac{\\partial C_t}{\\partial C_{t-1}} = f_t$. Khi cổng quên $f_t \\approx 1$, đạo hàm $\\frac{\\partial C_t}{\\partial C_{t-1}} = 1$, lỗi có thể truyền ngược vô hạn bước thời gian mà không bị suy giảm theo cấp số nhân (Constant Error Carousel)."
    })

    # 16. GRU vs LSTM Parameter Count
    Q.append({
        "slug": "top05-dl-16-gru-vs-lstm-parameters",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["GRU", "LSTM", "Parameter Count"],
        "difficulty": 3,
        "question": "Cho một tầng RNN có kích thước đầu vào $d$ và kích thước trạng thái ẩn $h$. Bỏ qua tham số bias, tỷ số giữa số lượng tham số của một tầng GRU so với một tầng LSTM là bao nhiêu?",
        "options": [
            ("A", "$\\frac{3(dh + h^2)}{4(dh + h^2)} = \\frac{3}{4}$"),
            ("B", "$\\frac{2}{3}$"),
            ("C", "$\\frac{1}{2}$"),
            ("D", "$\\frac{4}{5}$")
        ],
        "correct": "A",
        "explanation": "LSTM gồm 4 thành phần tuyến tính chính: Cổng quên ($f$), Cổng vào ($i$), Trạng thái ứng viên ($\\tilde{C}$), Cổng ra ($o$). Mỗi thành phần có kích thước ma trận $[h \\times d]$ và $[h \\times h]$, tổng cộng $4(dh + h^2)$. GRU gộp lại chỉ còn 3 thành phần: Cổng cập nhật ($z$), Cổng đặt lại ($r$), và Trạng thái ứng viên ($\\tilde{h}$), tổng cộng $3(dh + h^2)$. Do đó tỷ số tham số chính xác là $3/4$ (ít hơn 25% tham số)."
    })

    # 17. Mixed Precision Loss Scaling
    Q.append({
        "slug": "top05-dl-17-mixed-precision-loss-scaling",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Mixed Precision", "FP16", "Loss Scaling"],
        "difficulty": 4,
        "question": "Trong huấn luyện độ chính xác hỗn hợp (Mixed Precision Training FP16 - Micikevicius et al., ICLR 2018), tại sao kỹ thuật 'Loss Scaling' là bắt buộc đối với định dạng FP16?",
        "options": [
            ("A", "Định dạng FP16 có dải biểu diễn số mũ hẹp (số dương nhỏ nhất có thể biểu diễn khoảng $2^{-24} \\approx 6 \\times 10^{-8}$); nhiều gradient có độ lớn nhỏ hơn ngưỡng này sẽ bị tràn dưới (underflow) về 0 nếu không được nhân phóng đại trước khi backward"),
            ("B", "Để tăng tốc độ nhân ma trận của lõi Tensor Cores trên GPU"),
            ("C", "Để ép các giá trị kích hoạt nằm trong khoảng khả dụng của hàm sigmoid"),
            ("D", "Vì FP16 không hỗ trợ số âm")
        ],
        "correct": "A",
        "explanation": "Trong FP16 (5 bit số mũ, 10 bit phần định trị), số chuẩn nhỏ nhất là $2^{-14} \\approx 6.1 \\times 10^{-5}$ và số dưới chuẩn nhỏ nhất là $2^{-24} \\approx 5.96 \\times 10^{-8}$. Khi huấn luyện mạng sâu, phần lớn các gradient có giá trị rất nhỏ nằm dưới ngưỡng $2^{-24}$, dẫn tới hiện tượng triệt tiêu về 0 (underflow) khiến mạng không học được. Loss scaling nhân giá trị mất mát với một hệ số lớn $S$ (ví dụ $1024$), đẩy toàn bộ phổ gradient vào khoảng biểu diễn được của FP16, sau đó chia lại cho $S$ trước khi cập nhật trọng số FP32."
    })

    # 18. Knowledge Distillation Soft Targets
    Q.append({
        "slug": "top05-dl-18-knowledge-distillation-soft-targets",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Knowledge Distillation", "Dark Knowledge", "Softmax Temperature"],
        "difficulty": 4,
        "question": "Trong kỹ thuật Chưng cất tri thức (Knowledge Distillation - Hinton et al., 2015), hàm softmax với nhiệt độ $T$ được định nghĩa $q_i = \\frac{\\exp(z_i / T)}{\\sum_j \\exp(z_j / T)}$. Khi $T \\to \\infty$, mối quan hệ giữa hàm mất mát chưng cất $D_{KL}(p_{\\text{teacher}} \\| q_{\\text{student}})$ và sai số toàn phương MSE của các logits là gì?",
        "options": [
            ("A", "Gradient của hàm mất mát chưng cất tiệm cận tương đương với gradient của hàm mất mát MSE giữa các logits không chuẩn hóa: $\\nabla_{z_s} L \\approx \\frac{1}{2 T^2} (z_s - z_t)$"),
            ("B", "Hàm mất mát tiệm cận về hàm Cross-Entropy nhãn cứng 0-1"),
            ("C", "Gradient bị triệt tiêu hoàn toàn về 0 với mọi giá trị logits"),
            ("D", "Học sinh hoàn toàn bỏ qua tín hiệu từ giáo viên")
        ],
        "correct": "A",
        "explanation": "Khai triển Taylor của $\\exp(z_i / T)$ khi $T$ rất lớn: $\\exp(z_i / T) \\approx 1 + \\frac{z_i}{T}$. Khi đó phân phối xác suất mềm $q_i \\approx \\frac{1 + z_i / T}{C + \\sum z_j / T} \\approx \\frac{1}{C} (1 + \\frac{z_i - \\bar{z}}{T})$. Đạo hàm của $D_{KL}$ theo logit $z_{s, i}$ khi $T$ lớn trở thành: $\\frac{\\partial L_{KD}}{\\partial z_{s, i}} \\approx \\frac{1}{T} (q_i - p_i) \\approx \\frac{1}{T^2 C} (z_{s, i} - z_{t, i})$, giả sử các logits đã được chuẩn hóa tâm. Do đó ở nhiệt độ cao, Knowledge Distillation phạt tỷ lệ thuận với hiệu số bình phương giữa các logits của giáo viên và học sinh."
    })

    # 19. Lottery Ticket Hypothesis
    Q.append({
        "slug": "top05-dl-19-lottery-ticket-hypothesis",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Pruning", "Lottery Ticket Hypothesis", "Model Compression"],
        "difficulty": 4,
        "question": "Giả thuyết Vé số độc đắc (The Lottery Ticket Hypothesis - Frankle & Carbin, ICLR 2019) phát biểu điều gì về các mạng con thưa (sparse subnetworks) bên trong một mạng nơ-ron ngẫu nhiên dày đặc?",
        "options": [
            ("A", "Một mạng nơ-ron ngẫu nhiên dày đặc luôn chứa một mạng con thưa ('vé trúng thưởng') mà khi được huấn luyện độc lập từ giá trị khởi tạo ban đầu (initialization weights), nó có thể đạt độ chính xác tương đương mạng gốc sau số vòng lặp tương đương"),
            ("B", "Mạng con thưa chỉ có thể học tốt nếu được khởi tạo lại với trọng số ngẫu nhiên mới hoàn toàn"),
            ("C", "Tỷ lệ cắt tỉa trọng số tối đa có thể đạt được luôn nhỏ hơn $50\\%$"),
            ("D", "Mọi mạng nơ-ron bất kỳ đều có thể nén về 1 nơ-ron duy nhất mà không mất thông tin")
        ],
        "correct": "A",
        "explanation": "Nội dung cốt lõi của Lottery Ticket Hypothesis: Một mạng dày đặc khởi tạo ngẫu nhiên chứa một mạng con ('winning ticket') khi được giữ nguyên kiến trúc kết nối thưa và RESET về chính xác bộ trọng số ban đầu $W_0$ (trước khi huấn luyện), nó có thể đạt độ chính xác tương đương mạng dày đặc ban đầu. Nếu ta khởi tạo lại mạng con thưa này bằng một bộ trọng số ngẫu nhiên khác ($W_0'$), nó sẽ không thể học hiệu quả, chứng minh vai trò kết hợp giữa cấu trúc thưa và điểm khởi đầu phù hợp."
    })

    # 20. Straight-Through Estimator Quantization
    Q.append({
        "slug": "top05-dl-20-qat-straight-through-estimator",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Quantization", "QAT", "Straight-Through Estimator"],
        "difficulty": 4,
        "question": "Trong Huấn luyện Nhận thức Lượng tử hóa (Quantization-Aware Training - QAT), toán tử làm tròn số nguyên $q = \\text{round}(w)$ có đạo hàm bằng 0 ở mọi nơi (và không khả vi tại các bước nhảy). Thuật toán Straight-Through Estimator (STE - Bengio et al., 2013) giải quyết vấn đề này trong lượt backward như thế nào?",
        "options": [
            ("A", "Gán xấp xỉ đạo hàm của toán tử làm tròn bằng toán tử đồng nhất: $\\frac{\\partial q}{\\partial w} \\approx 1$ trong khoảng giá trị hợp lệ, cho phép gradient truyền thẳng qua mà không bị triệt tiêu"),
            ("B", "Thay thế hàm round bằng hàm sigmoid trong lượt backward"),
            ("C", "Sử dụng đạo hàm số hữu hạn $\\frac{f(w+\\epsilon) - f(w-\\epsilon)}{2\\epsilon}$ tại mỗi bước lặp"),
            ("D", "Ngừng cập nhật trọng số và chỉ cập nhật ngưỡng lượng tử hóa")
        ],
        "correct": "A",
        "explanation": "Toán tử làm tròn $\\text{round}(x)$ là hàm bậc thang rời rạc, có đạo hàm bằng 0 hầu khắp nơi (hầu như không tạo gradient để cập nhật). STE định nghĩa: Trong lượt forward tính giá trị lượng tử hóa $q = \\text{round}(w)$, nhưng trong lượt backward gán $\\frac{\\partial L}{\\partial w} = \\frac{\\partial L}{\\partial q} \\cdot 1$ (với điều kiện $w$ nằm trong khoảng kẹp $[-c, c]$). Điều này cho phép gradient chảy thẳng về cập nhật trọng số dấu phẩy động cơ bản (latent float weights)."
    })

    # 21. SimCLR NT-Xent Loss
    Q.append({
        "slug": "top05-dl-21-simclr-nt-xent-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Self-Supervised Learning", "SimCLR", "Contrastive Loss"],
        "difficulty": 4,
        "question": "Trong khung học tương phản SimCLR (Chen et al., ICML 2020), hàm mất mát Normalized Temperature-scaled Cross Entropy (NT-Xent) cho một cặp tăng cường dương $(i, j)$ được định nghĩa là $\\ell_{i, j} = -\\log \\frac{\\exp(\\text{sim}(z_i, z_j)/\\tau)}{\\sum_{k=1}^{2N} \\mathbb{I}(k \\ne i) \\exp(\\text{sim}(z_i, z_k)/\\tau)}$. Mục tiêu hình học của hàm mất mát này trên siêu cầu đặc trưng là gì?",
        "options": [
            ("A", "Cực đại hóa độ tương đồng cosine giữa hai góc nhìn tăng cường của cùng một ảnh (alignment) đồng thời đẩy các biểu diễn của tất cả các ảnh khác trong batch ra xa nhau (uniformity)"),
            ("B", "Kéo tất cả các vector đặc trưng trong batch về cùng một tâm cụm duy nhất"),
            ("C", "Ép ma trận hiệp phương sai của các biểu diễn đặc trưng trở thành ma trận đơn vị"),
            ("D", "Cực tiểu hóa khoảng cách Euclidean giữa ảnh và nhãn phân loại một lớp")
        ],
        "correct": "A",
        "explanation": "Theo phân tích lý thuyết của Wang & Isola (ICML 2020), hàm mất mát tương phản tối ưu hai đặc tính hình học trên mặt siêu cầu đơn vị: (1) Tính liên kết (Alignment): kéo các biểu diễn của cùng một ảnh qua các phép tăng cường khác nhau ($z_i$ và $z_j$) lại gần nhau; (2) Tính đồng đều (Uniformity): đẩy các điểm dữ liệu khác nhau ($z_k$) phân bố đều trên mặt cầu để tối đa hóa entropy thông tin và tránh sụp đổ biểu diễn (representation collapse)."
    })

    # 22. BYOL Non-Contrastive Representation Collapse
    Q.append({
        "slug": "top05-dl-22-byol-collapse-prevention",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["BYOL", "Self-Supervised Learning", "Representation Collapse"],
        "difficulty": 5,
        "question": "Khác với SimCLR, mô hình BYOL (Bootstrap Your Own Latent - Grill et al., NeurIPS 2020) học tự giám sát mà KHÔNG CẦN các cặp âm (negative pairs). Cơ chế cốt lõi nào giúp BYOL ngăn chặn hiện tượng sụp đổ biểu diễn (representation collapse - nơi mọi ảnh đều cho ra vector hằng số)?",
        "options": [
            ("A", "Sự bất đối xứng kiến trúc giữa Online Network (có thêm tầng Predictor MLP) và Target Network (trọng số cập nhật bằng Exponential Moving Average - EMA, không lan truyền gradient)"),
            ("B", "Bắt buộc sử dụng hàm mất mát Triplet Loss với biên lề margin lớn hơn 1"),
            ("C", "Chuẩn hóa ma trận Gram bằng phân tích kỳ dị SVD ở mỗi bước lặp"),
            ("D", "Cố định toàn bộ các tầng tích chập chỉ huấn luyện tầng phân loại cuối")
        ],
        "correct": "A",
        "explanation": "Nếu cả hai mạng đối xứng và cùng nhận gradient từ hàm mất mát MSE mà không có cặp âm, mạng sẽ ngay lập tức sụp đổ về hàm hằng số ($z = c$). BYOL tạo ra tính bất đối xứng: (1) Mạng Online có thêm một tầng MLP Predictor $q_\\theta$; (2) Mạng Target có tham số $\\xi$ cập nhật theo trung bình động hàm mũ (EMA): $\\xi \\leftarrow \\tau \\xi + (1-\\tau)\\theta$; (3) Gradient bị chặn (stop-gradient) không chảy qua Target network. Phân tích toán học chỉ ra cấu trúc này hoạt động tương tự như một quá trình tối ưu hóa điểm yên ngựa ngầm, ngăn chặn nghiệm sụp đổ."
    })

    # 23. Nesterov Accelerated Gradient Look-ahead
    Q.append({
        "slug": "top05-dl-23-nag-lookahead-gradient",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["NAG", "Momentum", "Optimization"],
        "difficulty": 4,
        "question": "Điểm cải tiến mấu chốt của Động lượng Nesterov (Nesterov Accelerated Gradient - NAG) so với Động lượng Polyak truyền thống (Classical Momentum) là gì?",
        "options": [
            ("A", "NAG tính toán gradient tại vị trí ước tính phía trước theo quán tính $\\theta_t + \\gamma v_t$ ('look-ahead') thay vì tại vị trí hiện tại $\\theta_t$, giúp tạo ra lực hãm thông minh trước khi lao xuống đáy thung lũng"),
            ("B", "NAG thay đổi giá trị hệ số ma sát $\\gamma$ ngẫu nhiên theo phân phối Gauss"),
            ("C", "NAG chia vector gradient cho độ lệch chuẩn của các bước trước đó"),
            ("D", "NAG chỉ cập nhật tham số sau mỗi 10 bước lặp")
        ],
        "correct": "A",
        "explanation": "Trong Classical Momentum: $v_{t+1} = \\gamma v_t + \\eta \\nabla L(\\theta_t)$ và $\\theta_{t+1} = \\theta_t - v_{t+1}$. Mô hình tính gradient tại vị trí hiện tại $\\theta_t$ rồi mới cộng quán tính, dễ gây vọt lố (overshoot). NAG tính gradient tại điểm dự báo tương lai: $v_{t+1} = \\gamma v_t + \\eta \\nabla L(\\theta_t - \\gamma v_t)$. Nhờ tính gradient tại vị trí 'nhìn trước', nếu đà quán tính đang lao quá nhanh lên dốc bên kia, gradient tại điểm nhìn trước sẽ lập tức báo hiệu dốc ngược và hãm tốc độ lại."
    })

    # 24. SGDR Cosine Annealing Restarts
    Q.append({
        "slug": "top05-dl-24-sgdr-cosine-annealing",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Cosine Annealing", "SGDR", "Learning Rate Schedule"],
        "difficulty": 3,
        "question": "Lịch trình suy giảm tốc độ học Cosine Annealing với khởi động lại ấm (SGDR - Loshchilov & Hutter, ICLR 2017) định kỳ tăng vọt tốc độ học trở lại mức cực đại $\\eta_{\\max}$. Mục đích chính của việc 'khởi động lại' này là gì?",
        "options": [
            ("A", "Giúp mô hình tích lũy động năng lớn để thoát khỏi các cực tiểu cục bộ kém (sharp minima) và các điểm yên ngựa, hướng tới tìm kiếm các cực tiểu phẳng (flat minima) có khả năng tổng quát hóa cao"),
            ("B", "Tái lập lại trọng số ban đầu của mô hình để chống overfitting"),
            ("C", "Làm sạch bộ nhớ đệm cache của GPU sau mỗi chu kỳ"),
            ("D", "Đảm bảo gradient luôn có độ lớn bằng hằng số")
        ],
        "correct": "A",
        "explanation": "Khi tốc độ học giảm dần theo đường cong cosine về gần 0, mô hình hội tụ vào một vùng cực tiểu cục bộ. Bằng cách đột ngột đẩy learning rate vọt lên $\\eta_{\\max}$, mô hình được cung cấp một xung lực lớn để nhảy vọt ra khỏi vùng cực tiểu dốc hẹp (sharp minima - vốn dễ overfit). Nếu một vùng cực tiểu đủ rộng và phẳng (flat minima), mô hình sẽ nhanh chóng ổn định lại trong lòng chảo đó, mang lại khả năng tổng quát hóa vượt trội trên tập dữ liệu kiểm thử."
    })

    # 25. Flat vs Sharp Minima Hessian Eigenvalues
    Q.append({
        "slug": "top05-dl-25-flat-vs-sharp-minima-hessian",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Hessian Matrix", "Generalization", "Flat Minima"],
        "difficulty": 4,
        "question": "Đặc tính toán học nào của ma trận Hessian $\\nabla^2 L(w)$ tại điểm cực tiểu xác định độ 'phẳng' (flatness) của nghiệm và liên hệ như thế nào với khả năng tổng quát hóa (generalization) theo Keskar et al. (ICLR 2017)?",
        "options": [
            ("A", "Nghiệm phẳng có các trị riêng lớn nhất của Hessian $\\lambda_{\\max}$ nhỏ (bán kính phổ nhỏ, độ cong mặt mất mát thấp); nghiệm phẳng có sai số ổn định khi có sự dịch chuyển phân phối giữa tập train và test"),
            ("B", "Nghiệm phẳng có định thức Hessian bằng 0 tuyệt đối"),
            ("C", "Nghiệm dốc có vết ma trận (trace) nhỏ hơn nghiệm phẳng"),
            ("D", "Trị riêng của ma trận Hessian không liên quan đến khả năng tổng quát hóa")
        ],
        "correct": "A",
        "explanation": "Khai triển Taylor quanh cực tiểu $w^*$: $L(w^* + \\Delta w) \\approx L(w^*) + \\frac{1}{2} \\Delta w^T \\nabla^2 L(w^*) \\Delta w$. Khả năng tổng quát hóa phụ thuộc vào mức độ nhạy cảm của sai số khi tham số bị nhiễu dịch chuyển $\\Delta w$. Với nghiệm phẳng, các trị riêng $\\lambda_i$ của Hessian rất nhỏ, nên $\\Delta w^T H \\Delta w \\le \\lambda_{\\max} \\|\\Delta w\\|^2$ tăng rất chậm khi có sự sai lệch phân phối giữa train và test. Ngược lại, tại sharp minima, $\\lambda_{\\max}$ cực lớn, một dịch chuyển nhỏ ở test distribution làm loss bùng nổ."
    })

    # 26. Gradient Accumulation Effective Batch
    Q.append({
        "slug": "top05-dl-26-gradient-accumulation-math",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Gradient Accumulation", "Hardware Optimization", "Mini-batch"],
        "difficulty": 3,
        "question": "Kỹ thuật Tích lũy Gradient (Gradient Accumulation) thực hiện $K$ lượt forward và backward trên các mini-batch kích thước $B$ trước khi gọi `optimizer.step()`. Kỹ thuật này mô phỏng chính xác thuật toán huấn luyện với kích thước batch hiệu dụng là bao nhiêu và thành phần nào trong mạng có thể có hành vi sai lệch nếu không xử lý đúng?",
        "options": [
            ("A", "Kích thước batch hiệu dụng $B_{\\text{eff}} = K \\times B$; các tầng Batch Normalization tính thống kê trung bình/phương sai trên từng batch nhỏ $B$ chứ không phải trên $K \\times B$"),
            ("B", "Kích thước batch hiệu dụng $B_{\\text{eff}} = B / K$; tầng Dropout bị vô hiệu hóa"),
            ("C", "Kích thước batch hiệu dụng $B_{\\text{eff}} = K^2 \\times B$; optimizer Adam bị sai số hiệu chỉnh"),
            ("D", "Kích thước batch hiệu dụng không đổi vẫn là $B$")
        ],
        "correct": "A",
        "explanation": "Vì gradient của tổng các hàm mất mát bằng tổng các gradient: $\\nabla \\sum_{k=1}^K L_k = \\sum_{k=1}^K \\nabla L_k$, tích lũy gradient qua $K$ bước cho ra gradient giống hệt khi chạy 1 batch kích thước lớn $K \\times B$. Tuy nhiên, BatchNorm tính mean và variance cục bộ trên từng mini-batch phần cứng $B$ trong mỗi lượt forward, dẫn tới thống kê phân phối của BN khác với khi dùng 1 batch lớn thực sự $K \\times B$ (đây là lý do các mô hình Transformer dùng LayerNorm hoàn toàn không bị ảnh hưởng bởi vấn đề này)."
    })

    # 27. Swish Non-monotonicity
    Q.append({
        "slug": "top05-dl-27-swish-activation-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Activation Functions", "Swish", "SiLU"],
        "difficulty": 4,
        "question": "Hàm kích hoạt Swish/SiLU (Ramachandran et al., 2017) được định nghĩa là $f(x) = x \\cdot \\sigma(\\beta x)$. Đạo hàm của $f(x)$ theo $x$ có biểu thức nào sau đây và tính chất hình học đặc trưng nào giúp nó vượt trội hơn ReLU?",
        "options": [
            ("A", "$f'(x) = \\beta f(x) + \\sigma(\\beta x)(1 - \\beta f(x))$; hàm có tính phi đơn điệu với một vùng trũng nhỏ âm khi $x < 0$, giúp gradient phục hồi tốt"),
            ("B", "$f'(x) = \\sigma(\\beta x)^2$ và luôn dương ở mọi điểm"),
            ("C", "$f'(x) = 1$ khi $x > 0$ và $0$ khi $x < 0$"),
            ("D", "$f'(x) = \\beta x (1 - \\sigma(\\beta x))$")
        ],
        "correct": "A",
        "explanation": "Sử dụng quy tắc đạo hàm tích: $f'(x) = \\sigma(\\beta x) + x \\cdot \\beta \\sigma(\\beta x)(1 - \\sigma(\\beta x)) = \\sigma(\\beta x) + \\beta x \\sigma(\\beta x) - \\beta x \\sigma(\\beta x)^2 = \\beta f(x) + \\sigma(\\beta x)(1 - \\beta f(x))$. Với $\\beta = 1$, tại $x = 0$, $f'(0) = 0.5$. Tại $x \\approx -1.28$, $f(x)$ đạt cực tiểu toàn cục khoảng $-0.278$. Tính chất phi đơn điệu trơn tru này tạo ra gradient thông suốt và tránh được hiện tượng nơ-ron chết cứng nhắc của ReLU."
    })

    # 28. Polyak Momentum vs Heavy-ball
    Q.append({
        "slug": "top05-dl-28-polyak-heavy-ball-rate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Polyak Momentum", "Condition Number", "Convergence Rate"],
        "difficulty": 4,
        "question": "Đối với hàm toàn phương lồi chặt với số điều kiện ma trận Hessian $\\kappa = \\frac{\\lambda_{\\max}}{\\lambda_{\\min}} > 1$, phương pháp Heavy-ball (Polyak Momentum) cải thiện tốc độ hội tụ tuyến tính từ mức nào của Gradient Descent chuẩn?",
        "options": [
            ("A", "Từ $\\mathcal{O}\\left(\\frac{\\kappa - 1}{\\kappa + 1}\\right)$ của GD được cải thiện lên $\\mathcal{O}\\left(\\frac{\\sqrt{\\kappa} - 1}{\\sqrt{\\kappa} + 1}\\right)$"),
            ("B", "Từ $\\mathcal{O}(1/k)$ lên $\\mathcal{O}(1/k^2)$"),
            ("C", "Từ hội tụ cận tuyến tính lên hội tụ bậc hai (Newton-Raphson)"),
            ("D", "Không cải thiện tốc độ hội tụ lý thuyết mà chỉ giảm dao động")
        ],
        "correct": "A",
        "explanation": "Với Gradient Descent thuần túy trên bài toán tối ưu toàn phương lồi $f(x) = \\frac{1}{2} x^T A x$, hệ số co sai số sau mỗi bước lặp trong trường hợp xấu nhất là $\\frac{\\kappa - 1}{\\kappa + 1} \\approx 1 - \\frac{2}{\\kappa}$. Polyak (1964) chứng minh rằng với tham số bước nhảy và động lượng tối ưu $\\alpha^* = \\frac{4}{(\\sqrt{L} + \\sqrt{\\mu})^2}$ và $\\beta^* = (\\frac{\\sqrt{\\kappa}-1}{\\sqrt{\\kappa}+1})^2$, tốc độ co sai số được cải thiện vượt bậc thành $\\frac{\\sqrt{\\kappa} - 1}{\\sqrt{\\kappa} + 1} \\approx 1 - \\frac{2}{\\sqrt{\\kappa}}$, giảm căn bậc hai số bước lặp cần thiết khi ma trận Hessian có độ điều kiện xấu (ill-conditioned)."
    })

    # 29. Weight Normalization Reparameterization
    Q.append({
        "slug": "top05-dl-29-weight-normalization-salimans",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["Weight Normalization", "Reparameterization", "Optimization"],
        "difficulty": 4,
        "question": "Trong phương pháp Weight Normalization (Salimans & Kingma, NeurIPS 2016), vector trọng số được tái tham số hóa theo công thức $w = g \\frac{v}{\\|v\\|}$. Đạo hàm của hàm mất mát theo tham số hướng $v$ là $\\nabla_v L = \\frac{g}{\\|v\\|} M_w \\nabla_w L$. Ma trận chiếu $M_w$ có dạng nào và ý nghĩa hình học của nó là gì?",
        "options": [
            ("A", "$M_w = I - \\frac{w w^T}{\\|w\\|^2}$; ma trận này chiếu gradient $\\nabla_w L$ lên không gian trực giao với vector trọng số $w$, tự động loại bỏ thành phần làm thay đổi độ dài của $w$"),
            ("B", "$M_w = I + \\frac{w w^T}{\\|w\\|^2}$; khuếch đại gradient theo hướng của $w$"),
            ("C", "$M_w = \\text{diag}(w)$"),
            ("D", "$M_w = w^T w \\cdot I$")
        ],
        "correct": "A",
        "explanation": "Đạo hàm theo $v$: $\\nabla_v L = \\frac{\\partial w}{\\partial v} \\nabla_w L$. Với $w = g \\frac{v}{\\|v\\|}$, ta có $\\frac{\\partial w}{\\partial v} = \\frac{g}{\\|v\\|} (I - \\frac{v v^T}{\\|v\\|^2}) = \\frac{g}{\\|v\\|} (I - \\frac{w w^T}{\\|w\\|^2})$. Toán tử $M_w = I - \\frac{w w^T}{\\|w\\|^2}$ chính là toán tử chiếu trực giao (orthogonal projection) lên siêu phẳng trực giao với vector $w$. Phép chiếu này tách biệt hoàn toàn việc cập nhật độ lớn ($g$) và cập nhật hướng ($v$), giúp ổn định gradient tương tự Batch Normalization mà không tốn chi phí tính thống kê mini-batch."
    })

    # 30. SimSiam Stop-gradient Proof
    Q.append({
        "slug": "top05-dl-30-simsiam-stop-gradient-em",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Mạng nơ-ron & Học sâu", "tags": ["SimSiam", "Stop-Gradient", "Self-Supervised Learning"],
        "difficulty": 5,
        "question": "Trong nghiên cứu 'Exploring Simple Siamese Representation Learning' (SimSiam - Chen & He, CVPR 2021), tác giả chứng minh rằng toán tử chặn gradient (stop-gradient: $\\mathcal{L}(p_1, \\text{stop\\_grad}(z_2))$) có thể được hiểu về mặt toán học như việc thực hiện thuật toán nào?",
        "options": [
            ("A", "Thuật toán Tối đa hóa Kỳ vọng (Expectation-Maximization - EM) giải bài toán tối ưu luân phiên (Alternating Optimization) giữa tham số mạng $\\theta$ và biến biểu diễn tiềm ẩn $\\eta$"),
            ("B", "Phép xấp xỉ bậc một của thuật toán Newton-Raphson"),
            ("C", "Thuật toán khử nhiễu khuếch tán Langevin"),
            ("D", "Phương pháp giải bài toán quy hoạch động Bellman")
        ],
        "correct": "A",
        "explanation": "Chen & He chứng minh rằng việc huấn luyện SimSiam với stop-gradient tương đương với bài toán tối ưu hóa luân phiên $\\min_{\\theta, \\eta} \\mathbb{E}_{x, \\mathcal{T}}[\\mathcal{D}(\\mathcal{F}_\\theta(\\mathcal{T}(x)), \\eta_x)]$. Khi cập nhật $\\eta$ với $\\theta$ cố định, nghiệm tối ưu là trung bình kỳ vọng các biểu diễn; khi cập nhật $\\theta$ với $\\eta$ cố định, gradient chỉ truyền qua $\\mathcal{F}_\\theta$ (chính là cơ chế stop-gradient). Đây là cấu trúc điển hình của thuật toán EM. Nếu bỏ stop-gradient, hai biến bị tối ưu đồng thời và suy biến thành nghiệm hằng số tầm thường."
    })

    return Q

# =============================================================================
# TOPIC 6: THỊ GIÁC MÁY TÍNH (CV) (30 CÂU)
# =============================================================================
def get_topic_06():
    Q = []
    # 1. 2D Convolution Dimension & Receptive Field
    Q.append({
        "slug": "top06-cv-01-conv2d-receptive-field",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["CNN", "Receptive Field", "Convolution Formula"],
        "difficulty": 3,
        "question": "Cho một mạng CNN gồm 3 tầng tích chập liên tiếp với kích thước kernel đều là $3 \\times 3$, stride đều bằng 1 và không có padding. Kích thước trường thụ cảm hiệu dụng (Effective Receptive Field - ERF) của một nơ-ron ở tầng thứ 3 đối với ảnh đầu vào là bao nhiêu?",
        "options": [
            ("A", "$7 \\times 7$"),
            ("B", "$9 \\times 9$"),
            ("C", "$5 \\times 5$"),
            ("D", "$6 \\times 6$")
        ],
        "correct": "A",
        "explanation": "Công thức tính trường thụ cảm truy hồi: $RF_{l} = RF_{l-1} + (k_l - 1) \\times S_{l-1}$, trong đó $S_{l-1} = \\prod_{i=1}^{l-1} s_i$ là tích các bước nhảy trước đó. Với $s_i = 1$ ở mọi tầng: Tầng 1: $RF_1 = 3$; Tầng 2: $RF_2 = 3 + (3 - 1) \\times 1 = 5$; Tầng 3: $RF_3 = 5 + (3 - 1) \\times 1 = 7$. Do đó trường thụ cảm là $7 \\times 7$. (Lưu ý: 3 tầng tích chập $3 \\times 3$ có cùng vùng bao phủ với 1 tầng $7 \\times 7$ nhưng giảm đáng kể số tham số từ $49C^2$ xuống $3 \\times 9C^2 = 27C^2$)."
    })

    # 2. Dilated Convolution
    Q.append({
        "slug": "top06-cv-02-dilated-atrous-convolution",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Dilated Convolution", "Atrous Convolution", "Receptive Field"],
        "difficulty": 4,
        "question": "Tích chập giãn nở (Dilated/Atrous Convolution) với kích thước kernel ban đầu $k$ và hệ số giãn nở (dilation rate) $r$ có kích thước kernel hiệu dụng $k'$ là $k' = k + (k - 1)(r - 1)$. Nếu xếp chồng nhiều tầng tích chập có cùng hệ số giãn nở $r > 1$, hiện tượng tiêu cực nào sẽ xảy ra?",
        "options": [
            ("A", "Hiệu ứng mắt lưới (Gridding Artifact) làm mất thông tin liên tục cục bộ vì các điểm ảnh được lấy mẫu thưa và không bao giờ tương tác với nhau"),
            ("B", "Số lượng tham số mô hình bùng nổ theo cấp số nhân"),
            ("C", "Kích thước bản đồ đặc trưng đầu ra tăng gấp $r$ lần"),
            ("D", "Gradient luôn bị triệt tiêu về 0")
        ],
        "correct": "A",
        "explanation": "Khi sử dụng cùng hệ số giãn nở $r > 1$ liên tiếp, kernel hiệu dụng lấy mẫu các điểm cách nhau $r-1$ khoảng trống 0. Kết quả là bản đồ đặc trưng cuối cùng chỉ được tạo thành từ một lưới thưa thớt các pixel đầu vào, hoàn toàn bỏ qua các pixel lân cận xung quanh (gọi là Gridding Artifact / Lưới hóa). Để khắc phục điều này, các kiến trúc hiện đại (như Hybrid Dilated Convolution - HDC) sử dụng dãy hệ số giãn nở nguyên tố cùng nhau thay đổi tuần hoàn, ví dụ $[1, 2, 5]$."
    })

    # 3. Transposed Convolution Checkerboard
    Q.append({
        "slug": "top06-cv-03-transposed-conv-checkerboard",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Transposed Convolution", "Checkerboard Artifact", "Upsampling"],
        "difficulty": 3,
        "question": "Trong các mô hình sinh ảnh (GANs, Autoencoders), phép Tích chập chuyển vị (Transposed Convolution / Deconvolution) thường tạo ra 'hiệu ứng bàn cờ' (Checkerboard Artifacts). Giải pháp thay thế chuẩn mực được đề xuất bởi Odena et al. (Distill, 2016) là gì?",
        "options": [
            ("A", "Thay thế Transposed Convolution bằng phép nội suy phóng đại kích thước (Nearest-neighbor hoặc Bilinear Upsampling) kèm theo một tầng tích chập thông thường (Standard Convolution)"),
            ("B", "Tăng kích thước kernel lên gấp đôi kích thước bước nhảy stride"),
            ("C", "Sử dụng hàm kích hoạt ReLU thay vì LeakyReLU"),
            ("D", "Thêm tầng Max Pooling ngay sau Transposed Convolution")
        ],
        "correct": "A",
        "explanation": "Transposed Convolution với kích thước kernel không chia hết cho stride tạo ra sự chồng lấn không đồng đều giữa các vùng receptive field: một số pixel nhận được sự đóng góp từ nhiều vị trí kernel hơn các pixel khác, dẫn tới mô hình sọc sáng tối bàn cờ tần số cao. Phép nội suy song tuyến tính (Bilinear Upsampling) làm mịn tọa độ không gian mà không có sự chồng lấn bất đối xứng, sau đó một tầng Conv $3 \\times 3$ thông thường học cách tinh chỉnh đặc trưng, triệt tiêu hoàn toàn hiệu ứng bàn cờ."
    })

    # 4. Depthwise Separable Convolution
    Q.append({
        "slug": "top06-cv-04-depthwise-separable-params",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["MobileNet", "Depthwise Separable", "Computational Complexity"],
        "difficulty": 4,
        "question": "Trong MobileNet (Howard et al., 2017), tích chập tách biệt theo chiều sâu (Depthwise Separable Convolution) phân rã tích chập chuẩn thành Depthwise Conv ($D_K \\times D_K$) và Pointwise Conv ($1 \\times 1$). Cho số kênh đầu vào $M$, số kênh đầu ra $N$ và kích thước kernel $D_K \\times D_K$. Tỷ số giảm khối lượng tính toán so với tích chập tiêu chuẩn là bao nhiêu?",
        "options": [
            ("A", "$\\frac{1}{N} + \\frac{1}{D_K^2}$"),
            ("B", "$\\frac{1}{M} + \\frac{1}{N}$"),
            ("C", "$\\frac{D_K^2}{M \\cdot N}$"),
            ("D", "$\\frac{1}{D_K \\cdot M \\cdot N}$")
        ],
        "correct": "A",
        "explanation": "Chi phí tính toán tích chập chuẩn là $D_K \\cdot D_K \\cdot M \\cdot N \\cdot D_F \\cdot D_F$. Với Depthwise Separable: (1) Depthwise Conv xử lý riêng từng kênh: $D_K \\cdot D_K \\cdot M \\cdot D_F \\cdot D_F$; (2) Pointwise Conv $1 \\times 1$ kết hợp các kênh: $M \\cdot N \\cdot D_F \\cdot D_F$. Tổng chi phí là $(D_K^2 M + M N) D_F^2$. Lấy tỷ số chi phí: $\\frac{D_K^2 M + M N}{D_K^2 M N} = \\frac{1}{N} + \\frac{1}{D_K^2}$. Với kernel $3 \\times 3$ ($D_K = 3$) và $N$ lớn, chi phí giảm xuống xấp xỉ $\\frac{1}{9}$, tức giảm khoảng 8 đến 9 lần mà độ chính xác gần như không suy giảm."
    })

    # 5. Squeeze-and-Excitation Channel Attention
    Q.append({
        "slug": "top06-cv-05-senet-channel-attention",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["SENet", "Channel Attention", "Global Average Pooling"],
        "difficulty": 3,
        "question": "Khối Squeeze-and-Excitation (SENet - Hu et al., CVPR 2018) tái cân chỉnh mối quan hệ tương quan giữa các kênh đặc trưng thông qua hai bước toán học: 'Squeeze' và 'Excitation'. Bước 'Squeeze' thực hiện phép toán nào trên bản đồ đặc trưng kích thước $C \\times H \\times W$?",
        "options": [
            ("A", "Global Average Pooling trên từng kênh để nén thông tin không gian thành một vector đặc trưng kích thước $C \\times 1 \\times 1$: $z_c = \\frac{1}{H \\times W} \\sum_{i=1}^H \\sum_{j=1}^W u_c(i, j)$"),
            ("B", "Max Pooling toàn cục lấy giá trị lớn nhất của từng kênh"),
            ("C", "Chiếu PCA nén số kênh từ $C$ xuống $C/r$"),
            ("D", "Tính chuẩn L2 của toàn bộ ma trận đặc trưng")
        ],
        "correct": "A",
        "explanation": "Để nắm bắt sự phụ thuộc toàn cục giữa các kênh, bước 'Squeeze' nén thông tin không gian $H \\times W$ của mỗi kênh thành một giá trị vô hướng thông qua phép tính Global Average Pooling: $z_c = \\frac{1}{HW} \\sum_{i, j} u_c(i, j)$. Sau đó, bước 'Excitation' sử dụng cơ chế bottleneck gồm hai tầng fully-connected với hàm kích hoạt Sigmoid để sinh ra vector trọng số tỉ lệ $s = \\sigma(W_2 \\text{ReLU}(W_1 z))$ và nhân phần tử (channel-wise multiplication) với bản đồ đặc trưng ban đầu."
    })

    # 6. RoI Align vs RoI Pooling Quantization
    Q.append({
        "slug": "top06-cv-06-roi-align-bilinear-interpolation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Faster R-CNN", "Mask R-CNN", "RoIAlign"],
        "difficulty": 4,
        "question": "Trong Mask R-CNN (He et al., ICCV 2017), kỹ thuật RoIAlign được đề xuất để thay thế RoIPooling trong việc trích xuất đặc trưng vùng quan tâm. Điểm khác biệt cốt lõi giải quyết hiện tượng lệch điểm ảnh (misalignment) là gì?",
        "options": [
            ("A", "RoIAlign loại bỏ hoàn toàn việc lượng tử hóa số nguyên (không dùng phép làm tròn $\\lfloor x/16 \\rfloor$), sử dụng phép nội suy song tuyến tính (bilinear interpolation) tại 4 điểm lấy mẫu trong mỗi ô bin để tính toán giá trị chính xác liên tục"),
            ("B", "RoIAlign tăng kích thước bản đồ đặc trưng đầu ra lên gấp đôi"),
            ("C", "RoIAlign sử dụng Max Pooling thay cho Average Pooling"),
            ("D", "RoIAlign biến đổi tọa độ hộp dự đoán sang hệ tọa độ cực")
        ],
        "correct": "A",
        "explanation": "Trong RoIPooling của Faster R-CNN, có 2 lần lượng tử hóa làm tròn số nguyên: (1) Chia tọa độ hộp trên ảnh gốc cho stride (ví dụ 16) rồi làm tròn $\\lfloor x/16 \\rfloor$; (2) Chia kích thước RoI thành các bin rời rạc. Việc làm tròn này gây ra sự lệch vị trí không gian lên tới 1 pixel trên feature map, tương đương 16 pixel trên ảnh gốc. Đối với bài toán phân đoạn cá thể (Instance Segmentation) cần độ chính xác tới từng pixel, sai lệch này phá hủy đường biên của mặt nạ. RoIAlign giữ nguyên tọa độ số thực và dùng phép nội suy song tuyến tính tại các điểm mẫu, loại bỏ hoàn toàn sai số lượng tử hóa."
    })

    # 7. Focal Loss Class Imbalance RetinaNet
    Q.append({
        "slug": "top06-cv-07-focal-loss-retinanet",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Focal Loss", "RetinaNet", "Class Imbalance"],
        "difficulty": 4,
        "question": "Hàm mất mát Focal Loss (Lin et al., ICCV 2017) cho bài toán phân loại nhị phân trong RetinaNet được định nghĩa là $FL(p_t) = -\\alpha_t (1 - p_t)^\\gamma \\log(p_t)$. Vai trò toán học của hệ số điều biến $(1 - p_t)^\\gamma$ với $\\gamma > 0$ là gì?",
        "options": [
            ("A", "Tự động làm suy giảm mạnh mẽ đóng góp tổn thất từ các mẫu âm tính dễ phân loại ($p_t \\to 1$), tập trung gradient vào các mẫu khó phân loại hoặc bị phân loại sai ($p_t \\to 0$)"),
            ("B", "Tăng trọng số cho các mẫu dễ để mạng đạt độ chính xác tối đa nhanh hơn"),
            ("C", "Ép hàm mất mát Cross-Entropy trở thành hàm mất mát L1"),
            ("D", "Ngăn chặn hiện tượng bùng nổ gradient khi kích thước batch lớn")
        ],
        "correct": "A",
        "explanation": "Trong one-stage detector, số lượng anchor nền (easy negatives) lên tới hàng trăm nghìn mẫu với xác suất đúng cao ($p_t \\ge 0.99$). Dù mỗi mẫu có loss nhỏ, tổng tổn thất của chúng áp đảo hoàn toàn các mẫu dương hiếm hoi, chi phối gradient. Khi dùng Focal Loss với $\\gamma = 2$, nếu $p_t = 0.99$, hệ số điều biến $(1 - 0.99)^2 = 0.0001$, làm giảm tổn thất của mẫu dễ đi $10.000$ lần. Ngược lại nếu mẫu khó ($p_t \\le 0.5$), hệ số điều biến chỉ giảm tối đa 4 lần. Điều này cân bằng hoàn hảo gradient giữa các mẫu dễ và khó."
    })

    # 8. Soft-NMS Continuous Decay
    Q.append({
        "slug": "top06-cv-08-soft-nms-decay",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Soft-NMS", "Object Detection", "IoU"],
        "difficulty": 3,
        "question": "Trong thuật toán Non-Maximum Suppression truyền thống (Greedy NMS), các hộp có độ trùng khớp $\\text{IoU} > N_t$ so với hộp có điểm số cao nhất sẽ bị xóa bỏ hoàn toàn (điểm số gán về 0). Thuật toán Soft-NMS (Bodla et al., ICCV 2017) cải tiến điều này theo hàm suy giảm liên tục Gaussian như thế nào?",
        "options": [
            ("A", "$s_i = s_i \\exp\\left(-\\frac{\\text{IoU}(M, b_i)^2}{\\sigma}\\right)$, điểm số giảm dần mượt mà theo độ trùng lặp thay vì triệt tiêu đột ngột"),
            ("B", "$s_i = s_i (1 - \\text{IoU}(M, b_i))^2$ chỉ khi $\\text{IoU} < 0.5$"),
            ("C", "$s_i = \\frac{s_i}{\\text{IoU}(M, b_i) + 1}$"),
            ("D", "$s_i = \\max(0, s_i - \\sigma)$")
        ],
        "correct": "A",
        "explanation": "Trong các tình huống hai vật thể đứng cạnh nhau hoặc che khuất nhau một phần (occlusion), NMS truyền thống sẽ xóa nhầm vật thể thứ hai vì nó có IoU cao với vật thể thứ nhất, tạo ra False Negative. Soft-NMS không xóa hộp mà chỉ hạ thấp điểm số tin cậy (confidence score) của nó một cách liên tục dựa trên hàm Gauss: $s_i = s_i \\exp(-\\frac{\\text{IoU}^2}{\\sigma})$. Nếu hộp thực sự là một vật thể khác nằm sau, điểm số sau khi hạ vẫn đủ cao để vượt qua ngưỡng phát hiện."
    })

    # 9. Bounding Box Losses: CIoU vs DIoU
    Q.append({
        "slug": "top06-cv-09-ciou-diou-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Bounding Box Loss", "CIoU", "DIoU"],
        "difficulty": 4,
        "question": "Hàm mất mát Complete IoU (CIoU Loss - Zheng et al., AAAI 2020) mở rộng Distance-IoU (DIoU) bằng cách bổ sung thêm ràng buộc hình học nào giữa hộp dự đoán và hộp nhãn thực tế?",
        "options": [
            ("A", "Tính nhất quán của tỷ lệ khung hình (Aspect Ratio Consistency): $v = \\frac{4}{\\pi^2} \\left( \\arctan\\frac{w^{gt}}{h^{gt}} - \\arctan\\frac{w}{h} \\right)^2$"),
            ("B", "Góc xoay của hộp giới hạn quanh tâm"),
            ("C", "Thể tích 3D của hộp bao quanh"),
            ("D", "Độ chênh lệch màu sắc trung bình giữa hai vùng hộp")
        ],
        "correct": "A",
        "explanation": "DIoU Loss xét đến diện tích trùng lặp và khoảng cách chuẩn hóa giữa hai tâm hộp: $\\mathcal{L}_{\\text{DIoU}} = 1 - \\text{IoU} + \\frac{\\rho^2(b, b^{gt})}{c^2}$. Tuy nhiên DIoU chưa xét đến tỷ lệ chiều rộng/chiều cao. CIoU bổ sung thêm số hạng phạt độ chênh lệch tỷ lệ cạnh: $\\mathcal{L}_{\\text{CIoU}} = 1 - \\text{IoU} + \\frac{\\rho^2(b, b^{gt})}{c^2} + \\alpha v$, trong đó $v = \\frac{4}{\\pi^2}(\\arctan\\frac{w^{gt}}{h^{gt}} - \\arctan\\frac{w}{h})^2$ đo lường sự tương đồng về hình dáng hình học, giúp hội tụ nhanh và chính xác hơn đáng kể."
    })

    # 10. U-Net Skip Connections
    Q.append({
        "slug": "top06-cv-10-unet-skip-connections",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["U-Net", "Semantic Segmentation", "Skip Connections"],
        "difficulty": 3,
        "question": "Trong kiến trúc U-Net (Ronneberger et al., MICCAI 2015), vai trò quan trọng nhất của các kết nối tắt (Skip Connections) nối trực tiếp các tầng từ nhánh mã hóa (contracting path) sang nhánh giải mã (expansive path) là gì?",
        "options": [
            ("A", "Khôi phục lại thông tin không gian chi tiết và độ phân giải cao (high-frequency spatial details) đã bị mất mát qua các tầng Pooling"),
            ("B", "Tăng gấp đôi số lượng kênh đặc trưng mà không cần tính toán tích chập"),
            ("C", "Thay thế cho việc huấn luyện có giám sát"),
            ("D", "Giúp mạng phân loại chính xác nhãn toàn ảnh mà không cần mặt nạ")
        ],
        "correct": "A",
        "explanation": "Trong nhánh encoder, các phép pooling liên tiếp làm giảm kích thước không gian để trích xuất ngữ cảnh trừu tượng mức cao (semantic context) nhưng làm mất đi vị trí biên chính xác của các điểm ảnh. Nhánh decoder cần tái tạo lại mặt nạ có độ phân giải gốc. Các skip connections chuyển trực tiếp bản đồ đặc trưng chi tiết từ encoder sang ghép nối (concatenation) với đặc trưng upsampled của decoder, cho phép mạng xác định chính xác ranh giới giải phẫu sắc nét của từng vùng tổn thương."
    })

    # 11. Dice Loss vs Cross-Entropy Gradient
    Q.append({
        "slug": "top06-cv-11-dice-loss-gradient",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Dice Loss", "Segmentation", "Loss Functions"],
        "difficulty": 4,
        "question": "Hàm mất mát Dice Loss được định nghĩa là $DL = 1 - \\frac{2 \\sum_{i} p_i y_i + \\epsilon}{\\sum_i p_i + \\sum_i y_i + \\epsilon}$. Khi phân đoạn các cấu trúc giải phẫu cực nhỏ (ví dụ khối u chỉ chiếm $0.01\\%$ tổng số pixel của ảnh), tại sao Dice Loss vượt trội hơn Cross-Entropy (CE)?",
        "options": [
            ("A", "Dice Loss tối ưu hóa trực tiếp độ trùng khớp tập hợp dựa trên hệ số F1-Score toàn cục ở mẫu số, không bị chi phối bởi số lượng áp đảo của các pixel nền (background)"),
            ("B", "Dice Loss là hàm lồi tuyệt đối với ma trận Hessian khả nghịch"),
            ("C", "Dice Loss không yêu cầu ground truth nhị phân"),
            ("D", "Đạo hàm của Dice Loss luôn bằng hằng số ở mọi điểm")
        ],
        "correct": "A",
        "explanation": "Cross-Entropy tính tổng độc lập trên từng pixel: $\\sum -y_i \\log p_i$. Khi đối tượng chỉ chiếm 0.01% diện tích, 99.99% pixel nền sẽ chi phối hoàn toàn giá trị mất mát; mô hình chỉ cần dự báo mọi pixel là nền cũng đạt độ chính xác 99.99%. Ngược lại, mẫu số của Dice Loss chứa tổng $\\sum p_i + \\sum y_i$, chỉ đo lường trên phần diện tích thực và dự báo của đối tượng. Các pixel nền thực sự ($y_i = 0, p_i = 0$) hoàn toàn không xuất hiện ở cả tử số lẫn mẫu số, loại bỏ triệt để ảnh hưởng của kích thước nền."
    })

    # 12. DeepLab ASPP Context
    Q.append({
        "slug": "top06-cv-12-deeplab-aspp-multiscale",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["DeepLabv3", "ASPP", "Atrous Convolution"],
        "difficulty": 4,
        "question": "Mô-đun Atrous Spatial Pyramid Pooling (ASPP) trong DeepLabv3 (Chen et al., 2017) trích xuất ngữ cảnh đa quy mô (multi-scale context) bằng cách nào?",
        "options": [
            ("A", "Áp dụng song song nhiều nhánh tích chập Atrous với các hệ số giãn nở (dilation rates) khác nhau (ví dụ: $r \\in \\{1, 6, 12, 18\\}$) kết hợp với một nhánh Image-level Pooling, sau đó ghép nối (concatenate) kết quả"),
            ("B", "Thay đổi kích thước ảnh đầu vào thành kim tự tháp ảnh có 4 độ phân giải khác nhau"),
            ("C", "Sử dụng mạng hồi quy RNN để truyền thông tin qua các tỷ lệ"),
            ("D", "Chạy 4 mô hình ResNet độc lập với độ sâu khác nhau")
        ],
        "correct": "A",
        "explanation": "Để nhận diện các vật thể có kích thước biến thiên mạnh trong ảnh mà không làm giảm độ phân giải không gian, ASPP đưa bản đồ đặc trưng qua song song: (1) một nhánh Conv $1 \\times 1$; (2) ba nhánh Conv $3 \\times 3$ với atrous rates khác nhau (ví dụ 6, 12, 18); (3) một nhánh Global Average Pooling để nắm bắt ngữ cảnh toàn cục của toàn ảnh. Đầu ra của tất cả các nhánh được ghép nối theo chiều kênh và chiếu qua Conv $1 \\times 1$ để tổng hợp thông tin đa quy mô."
    })

    # 13. Vision Transformer (ViT) Inductive Bias
    Q.append({
        "slug": "top06-cv-13-vit-inductive-bias",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Vision Transformer", "ViT", "Inductive Bias"],
        "difficulty": 4,
        "question": "Trong bài báo 'An Image is Worth 16x16 Words' (Dosovitskiy et al., ICLR 2021), tác giả chỉ ra rằng Vision Transformer (ViT) có ít 'thiên kiến quy nạp' (Inductive Bias) hơn nhiều so với CNN. Hai thiên kiến quy nạp quan trọng nhất vốn có của CNN mà ViT thiếu là gì?",
        "options": [
            ("A", "Tính bất biến với phép dịch chuyển (Translation Invariance / Equivariance) và tính cục bộ không gian 2D (Locality)"),
            ("B", "Tính bất biến với phép quay và phép co giãn tỷ lệ"),
            ("C", "Khả năng học biểu diễn thưa và tính khả vi liên tục"),
            ("D", "Tính phân cấp tầng bậc và chuẩn hóa trọng số")
        ],
        "correct": "A",
        "explanation": "CNN có hai thiên kiến quy nạp cấu trúc tự nhiên cho dữ liệu ảnh: (1) Locality (Tính cục bộ): các pixel gần nhau có quan hệ chặt chẽ, được mô hình hóa qua kernel nhỏ $3 \\times 3$; (2) Translation Equivariance (Tính tương đương dịch chuyển): trọng số chia sẻ khắp ảnh đảm bảo cùng một đối tượng ở các vị trí khác nhau sinh ra đặc trưng dịch chuyển tương ứng. ViT chia ảnh thành các patch phẳng và dùng Self-Attention toàn cục, xem ảnh như tập hợp các token rời rạc. Do thiếu các giả định hình học này, ViT cần tập dữ liệu cực lớn (như JFT-300M) để tự học lại các mối quan hệ không gian từ đầu."
    })

    # 14. Swin Transformer Shifted Windows
    Q.append({
        "slug": "top06-cv-14-swin-transformer-shifted-window",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Swin Transformer", "Shifted Window", "Complexity"],
        "difficulty": 4,
        "question": "Kiến trúc Swin Transformer (Liu et al., ICCV 2021) đạt được độ phức tạp tính toán tuyến tính $O(M^2 H W)$ theo kích thước ảnh (thay vì bậc hai $O((HW)^2)$ của ViT) và cho phép trao đổi thông tin giữa các cửa sổ thông qua cơ chế nào?",
        "options": [
            ("A", "Tính Self-Attention cục bộ bên trong các cửa sổ không chồng lấn kích thước $M \\times M$, và dịch chuyển vị trí cửa sổ (Shifted Window Partitioning) một đoạn $(\\lfloor M/2 \\rfloor, \\lfloor M/2 \\rfloor)$ ở tầng tiếp theo"),
            ("B", "Sử dụng tích chập $1 \\times 1$ để thay thế Self-Attention"),
            ("C", "Nén số lượng token bằng cách lấy ngẫu nhiên $10\\%$ số pixel"),
            ("D", "Áp dụng biến đổi Fourier nhanh (FFT) trên toàn ảnh")
        ],
        "correct": "A",
        "explanation": "Swin chia ảnh thành các cửa sổ cục bộ kích thước $M \\times M$ (thường $M=7$), tính attention trong từng cửa sổ giúp độ phức tạp giảm xuống tuyến tính $4HW M^2 = O(HW)$. Tuy nhiên, attention cục bộ không cho phép các token ở các cửa sổ khác nhau tương tác. Để giải quyết, Swin dịch chuyển lưới cửa sổ một nửa kích thước $(\\lfloor M/2 \\rfloor, \\lfloor M/2 \\rfloor)$ ở tầng kế tiếp (Shifted Window), kết hợp với kỹ thuật mặt nạ hiệu quả (cyclic shift & masked attention), cho phép thông tin truyền chéo giữa các cửa sổ liền kề mà không làm tăng chi phí tính toán."
    })

    # 15. DETR Bipartite Matching
    Q.append({
        "slug": "top06-cv-15-detr-hungarian-matching",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["DETR", "Hungarian Algorithm", "Bipartite Matching"],
        "difficulty": 4,
        "question": "Mô hình DETR (Carion et al., ECCV 2020) loại bỏ hoàn toàn các thành phần thiết kế thủ công như Anchor boxes và NMS bằng cách biến bài toán phát hiện vật thể thành bài toán 'Dự đoán tập hợp' (Set Prediction). Thuật toán nào được sử dụng để ghép cặp 1-1 tối ưu giữa $N$ dự đoán của mô hình và các nhãn thật?",
        "options": [
            ("A", "Thuật toán Hungary (Hungarian Algorithm) tìm phép hoán vị tối ưu $\\hat{\\sigma} = \\arg\\min_{\\sigma} \\sum_{i=1}^N \\mathcal{L}_{\\text{match}}(y_i, \\hat{y}_{\\sigma(i)})$"),
            ("B", "Thuật toán Viterbi tìm đường đi ngắn nhất"),
            ("C", "Thuật toán Floyd-Warshall trên đồ thị có hướng"),
            ("D", "Thuật toán tham lam Greedy Matching dựa trên IoU")
        ],
        "correct": "A",
        "explanation": "DETR đưa ra cố định $N$ dự đoán (với $N$ lớn hơn số vật thể thực tế trong ảnh, các vị trí không có vật thể mang nhãn $\\varnothing$). Để tính loss, mô hình phải ghép cặp 1-1 giữa tập ground truth và tập dự đoán. Thuật toán Hungary giải bài toán ghép cặp đồ thị hai phía cực tiểu hóa chi phí đối sánh $\\mathcal{L}_{\\text{match}}$, trong đó chi phí xét cả xác suất phân loại lớp và khoảng cách hình học của hộp (L1 + GIoU loss). Nhờ ghép cặp 1-1 duy nhất, mỗi vật thể chỉ có đúng 1 dự đoán tương ứng, loại bỏ nhu cầu dùng NMS để lọc trùng."
    })

    # 16. Optical Flow Horn-Schunck vs Lucas-Kanade
    Q.append({
        "slug": "top06-cv-16-optical-flow-aperture-problem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Optical Flow", "Lucas-Kanade", "Aperture Problem"],
        "difficulty": 4,
        "question": "Phương trình cơ bản của dòng quang (Optical Flow Constraint Equation) $I_x u + I_y v + I_t = 0$ có 1 phương trình nhưng 2 ẩn số $(u, v)$ tại mỗi pixel, dẫn tới 'vấn đề khẩu độ' (Aperture Problem). Thuật toán Lucas-Kanade giải quyết phương trình bất định này dựa trên giả định nào?",
        "options": [
            ("A", "Giả định dòng quang là hằng số không đổi trong một lân cận không gian nhỏ (spatial window $3 \\times 3$ hoặc $5 \\times 5$) bao quanh pixel đó, tạo ra hệ phương trình thừa ẩn giải bằng bình phương cực tiểu OLS"),
            ("B", "Giả định trường vector vận tốc phải biến thiên trơn tru trên toàn bộ bức ảnh thông qua đạo hàm bậc hai"),
            ("C", "Giả định vận tốc $u = 0$ tại mọi thời điểm"),
            ("D", "Giả định độ sáng của điểm ảnh thay đổi theo hàm số mũ")
        ],
        "correct": "A",
        "explanation": "Tại 1 pixel duy nhất, ta chỉ xác định được thành phần vận tốc vuông góc với cạnh (phương trình có vô số nghiệm). Lucas-Kanade giả định chuyển động là cục bộ đồng nhất: tất cả các pixel trong một cửa sổ nhỏ $n \\times n$ có cùng vector vận tốc $(u, v)$. Khi đó ta có $n^2$ phương trình cho 2 ẩn số: $A \\begin{bmatrix} u \\\\ v \\end{bmatrix} = -b$ với $A = [I_x, I_y]$. Nghiệm xấp xỉ OLS là $\\begin{bmatrix} u \\\\ v \\end{bmatrix} = (A^T A)^{-1} A^T (-b)$, trong đó ma trận $A^T A$ chính là ma trận cấu trúc (Harris matrix) phải có 2 trị riêng lớn để nghiệm ổn định."
    })

    # 17. NeRF Volumetric Rendering Equation
    Q.append({
        "slug": "top06-cv-17-nerf-volumetric-rendering",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["NeRF", "Volumetric Rendering", "Novel View Synthesis"],
        "difficulty": 5,
        "question": "Trong Neural Radiance Fields (NeRF - Mildenhall et al., ECCV 2020), màu sắc dự báo $C(r)$ của một tia nhìn $r(t) = o + t d$ được tính thông qua phương trình tích phân dựng hình thể tích liên tục. Khi rời rạc hóa với $N$ điểm lấy mẫu, công thức tính trọng số truyền dẫn tích lũy $T_i$ (transmittance) là:",
        "options": [
            ("A", "$T_i = \\exp\\left( -\\sum_{j=1}^{i-1} \\sigma_j \\delta_j \\right)$, biểu thị xác suất tia sáng truyền từ camera đến điểm lấy mẫu thứ $i$ mà không va chạm vào bất kỳ hạt vật chất nào"),
            ("B", "$T_i = 1 - \\sigma_i \\delta_i$"),
            ("C", "$T_i = \\frac{1}{1 + \\sum_{j=1}^i \\sigma_j}$"),
            ("D", "$T_i = \\prod_{j=1}^{i} \\sigma_j$")
        ],
        "correct": "A",
        "explanation": "Trong mô hình quang học thể tích, độ truyền qua liên tục từ $t_n$ đến $t$ là $T(t) = \\exp(-\\int_{t_n}^t \\sigma(s) ds)$. Khi rời rạc hóa với các đoạn lấy mẫu $\\delta_j = t_{j+1} - t_j$, tích phân chuyển thành tổng: $T_i = \\exp(-\\sum_{j=1}^{i-1} \\sigma_j \\delta_j)$. Màu sắc tổng hợp cuối cùng là $C(r) = \\sum_{i=1}^N T_i (1 - \\exp(-\\sigma_i \\delta_i)) c_i$, trong đó $1 - \\exp(-\\sigma_i \\delta_i)$ là độ mờ đục (alpha) của đoạn mẫu thứ $i$."
    })

    # 18. NeRF Positional Encoding Frequency
    Q.append({
        "slug": "top06-cv-18-nerf-positional-encoding-frequencies",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["NeRF", "Positional Encoding", "Spectral Bias"],
        "difficulty": 4,
        "question": "NeRF sử dụng phép mã hóa vị trí $\\gamma(p) = (\\sin(2^0 \\pi p), \\cos(2^0 \\pi p), \\dots, \\sin(2^{L-1} \\pi p), \\cos(2^{L-1} \\pi p))$ để ánh xạ tọa độ không gian trước khi đưa vào MLP. Tác dụng lý thuyết quan trọng nhất của phép biến đổi này đối với hiện tượng 'Spectral Bias' (Rahaman et al., 2019) là gì?",
        "options": [
            ("A", "Khắc phục xu hướng thiên lệch của mạng nơ-ron chỉ học các hàm tần số thấp (low-frequency bias), cho phép MLP học và biểu diễn các chi tiết hình học và vân bề mặt tần số cao (high-frequency details) sắc nét"),
            ("B", "Giảm số lượng tham số của mạng MLP đi $2L$ lần"),
            ("C", "Đảm bảo tính bất biến xoay của hệ tọa độ"),
            ("D", "Loại bỏ nhu cầu sử dụng hàm kích hoạt ReLU")
        ],
        "correct": "A",
        "explanation": "Theo lý thuyết Neural Tangent Kernel (NTK) và Spectral Bias, mạng nơ-ron truyền thẳng tiêu chuẩn có xu hướng ưu tiên khớp các thành phần tần số thấp rất nhanh, trong khi các hàm tần số cao học cực kỳ chậm hoặc bị làm mờ (oversmoothed). Ánh xạ tọa độ qua hàm sin/cos với các dải tần số tăng theo cấp số nhân $2^k$ tương đương với việc trải phổ giá trị riêng của ma trận hạt nhân NTK, cho phép mạng học các biến thiên hình học tần số cao sắc nét như cạnh biên và texture phản xạ phức tạp."
    })

    # 19. 3D Gaussian Splatting Rasterization
    Q.append({
        "slug": "top06-cv-19-3d-gaussian-splatting",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["3D Gaussian Splatting", "Rasterization", "Real-time Rendering"],
        "difficulty": 4,
        "question": "3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023) đạt được tốc độ hiển thị thời gian thực (> 100 FPS) vượt trội hoàn toàn so với NeRF nhờ vào nguyên lý đại diện và phương pháp dựng hình nào?",
        "options": [
            ("A", "Đại diện cảnh 3D bằng các hạt Gauss 3D tường minh (vị trí $\\mu$, ma trận hiệp phương sai $\\Sigma = R S S^T R^T$, độ mờ đục $\\alpha$, màu sắc qua hàm cầu điều hòa SH) và chiếu xuống 2D bằng thuật toán quét mảnh dạng ngói (tile-based rasterizer) có sắp xếp độ sâu"),
            ("B", "Sử dụng mạng biến đổi Transformer khổng lồ để tạo trực tiếp video"),
            ("C", "Thay thế toàn bộ mô hình 3D bằng các lưới đa giác truyền thống Mesh"),
            ("D", "Chỉ dựng hình các điểm ảnh nằm ở trung tâm tầm nhìn")
        ],
        "correct": "A",
        "explanation": "Khác với NeRF phải gọi MLP hàng trăm lần cho mỗi tia nhìn (ray-marching tốn kém), 3D Gaussian Splatting mô hình hóa cảnh bằng hàng triệu điểm Gauss 3D tường minh. Ma trận hiệp phương sai $\\Sigma$ trong không gian 3D được chiếu xuống 2D thành $\\Sigma' = J W \\Sigma W^T J^T$ (Zwicker et al.). Nhờ cấu trúc tường minh này, quá trình render chuyển thành thuật toán $\\alpha$-blending song song trên GPU theo từng tile $16 \\times 16$ với các hạt Gauss đã được sắp xếp theo độ sâu bằng Radix Sort, đạt tốc độ cực cao mà không cần MLP suy luận lúc render."
    })

    # 20. PointNet Permutation Invariance
    Q.append({
        "slug": "top06-cv-20-pointnet-symmetric-function",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["PointNet", "Point Cloud", "Permutation Invariance"],
        "difficulty": 4,
        "question": "Dữ liệu đám mây điểm 3D (Point Cloud) là một tập hợp không có thứ tự của $N$ điểm trong $\\mathbb{R}^3$. Mạng PointNet (Qi et al., CVPR 2017) đảm bảo tính bất biến với hoán vị thứ tự các điểm (Permutation Invariance) bằng cách sử dụng toán tử đối xứng nào?",
        "options": [
            ("A", "Toán tử Max Pooling toàn cục trên toàn bộ $N$ điểm sau khi từng điểm được ánh xạ độc lập vào không gian đặc trưng nhiều chiều qua các tầng Shared MLP"),
            ("B", "Sắp xếp tọa độ các điểm theo thứ tự từ điển trước khi đưa vào mạng"),
            ("C", "Toán tử tích chập 1D dọc theo danh sách các điểm"),
            ("D", "Nhân ma trận tọa độ với ma trận trực giao ngẫu nhiên")
        ],
        "correct": "A",
        "explanation": "Một hàm $f: \\{x_1, \\dots, x_N\\} \\to \\mathbb{R}$ có tính bất biến với hoán vị khi và chỉ khi $f(x_{\\pi(1)}, \\dots, x_{\\pi(N)}) = f(x_1, \\dots, x_N)$ với mọi phép hoán vị $\\pi$. PointNet xấp xỉ hàm đối xứng tổng quát này thông qua cấu trúc $f(x_1, \\dots, x_N) = \\gamma\\left(\\max_{i=1,\\dots,N} h(x_i)\\right)$, trong đó $h$ là một mạng MLP chia sẻ trọng số ánh xạ từng điểm lên vector đặc trưng chiều cao, và phép $\\max$ lấy giá trị lớn nhất độc lập trên từng chiều kênh, hoàn toàn không phụ thuộc vào thứ tự đưa các điểm vào mạng."
    })

    # 21. CLIP Contrastive Pretraining Zero-shot
    Q.append({
        "slug": "top06-cv-21-clip-contrastive-temperature",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["CLIP", "Zero-shot", "Multimodal"],
        "difficulty": 4,
        "question": "Trong mô hình CLIP (Radford et al., ICML 2021), cho một batch gồm $N$ cặp (ảnh, văn bản). Ma trận độ tương đồng cosine kích thước $N \\times N$ được tính bằng $S_{i, j} = \\frac{I_i \\cdot T_j}{\\|I_i\\| \\|T_j\\|} \\exp(\\tau)$. Hàm mất mát tổng thể của CLIP được tính bằng cách nào?",
        "options": [
            ("A", "Trung bình cộng của hai hàm mất mát Cross-Entropy đối xứng: một theo hàng (Image-to-Text loss) và một theo cột (Text-to-Image loss)"),
            ("B", "Khoảng cách Euclidean trung bình dọc theo đường chéo chính"),
            ("C", "Sai số toàn phương MSE giữa ma trận $S$ và ma trận đơn vị $I_N$"),
            ("D", "Hàm mất mát Hinge loss với biên lề margin cố định")
        ],
        "correct": "A",
        "explanation": "CLIP tối ưu hóa hai bài toán phân loại đối xứng đồng thời trên ma trận tương đồng $N \\times N$: (1) Với mỗi ảnh $i$, tìm văn bản mô tả đúng trong $N$ văn bản (Cross-Entropy theo hàng); (2) Với mỗi văn bản $j$, tìm ảnh tương ứng trong $N$ ảnh (Cross-Entropy theo cột). Hàm mất mát tổng hợp là $\\mathcal{L} = \\frac{1}{2} (\\mathcal{L}_{\\text{image}} + \\mathcal{L}_{\\text{text}})$. Sau khi tiền huấn luyện trên 400 triệu cặp ảnh-chữ, CLIP có thể phân loại zero-shot bằng cách so sánh embedding của ảnh với embedding của các câu prompt văn bản 'A photo of a {class}'."
    })

    # 22. Masked Autoencoders (MAE) Asymmetric Design
    Q.append({
        "slug": "top06-cv-22-mae-high-masking-ratio",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["MAE", "Self-Supervised Learning", "Vision Transformer"],
        "difficulty": 4,
        "question": "Mô hình Masked Autoencoders (MAE - He et al., CVPR 2022) đạt hiệu quả huấn luyện tự giám sát vượt bậc nhờ vào hai đặc điểm kiến trúc cốt lõi nào?",
        "options": [
            ("A", "Tỷ lệ che phủ cực cao (khoảng $75\\%$) và thiết kế bất đối xứng: Encoder ViT kích thước lớn chỉ xử lý $25\\%$ số patch nhìn thấy được, trong khi Decoder rất nhẹ tái tạo lại toàn bộ $100\\%$ pixel"),
            ("B", "Sử dụng mạng CNN ở encoder và mạng Transformer ở decoder"),
            ("C", "Che phủ $15\\%$ số pixel và sử dụng token [MASK] ngay từ đầu vào của Encoder"),
            ("D", "Áp dụng loss tương phản giữa các patch bị che và patch nhìn thấy")
        ],
        "correct": "A",
        "explanation": "Khác với BERT trong NLP (chỉ mask 15% vì ngôn ngữ có mật độ thông tin dày đặc), hình ảnh có tính dư thừa thông tin không gian rất lớn; mask 75% ép mô hình phải hiểu cấu trúc ngữ cảnh trừu tượng thay vì chỉ nội suy các pixel lân cận. Về kiến trúc, nếu đưa cả các token bị mask vào Encoder, chi phí tính toán của Self-Attention sẽ rất lớn. MAE chỉ đưa 25% patch nhìn thấy vào Encoder nặng (tiết kiệm hơn 3 lần chi phí tính toán và bộ nhớ), sau đó ghép các token [MASK] học được vào trước khi qua Decoder nhẹ để khôi phục pixel gốc."
    })

    # 23. Panoptic Quality SQ and RQ
    Q.append({
        "slug": "top06-cv-23-panoptic-quality-metric",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Panoptic Segmentation", "Evaluation Metrics", "Panoptic Quality"],
        "difficulty": 4,
        "question": "Chỉ số Chất lượng Toàn cảnh (Panoptic Quality - PQ, Kirillov et al., CVPR 2019) thống nhất đánh giá cả 'things' (thực thể đếm được) và 'stuff' (vùng vô định hình). PQ được phân tích thành tích của hai thành phần nào sau đây: $\\text{PQ} = \\text{SQ} \\times \\text{RQ}$?",
        "options": [
            ("A", "Segmentation Quality (SQ - chất lượng phân đoạn trung bình IoU của các cặp ghép đúng) và Recognition Quality (RQ - F1-score của việc phát hiện thực thể)"),
            ("B", "Spatial Quality và Regional Quality"),
            ("C", "Semantic Quality và Pixel Accuracy"),
            ("D", "Structural Quality và Reconstruction Quality")
        ],
        "correct": "A",
        "explanation": "Công thức định nghĩa Panoptic Quality là $\\text{PQ} = \\frac{\\sum_{(p, g) \\in TP} \\text{IoU}(p, g)}{|TP| + \\frac{1}{2}|FP| + \\frac{1}{2}|FN|}$. Biểu thức này được phân rã hoàn hảo thành tích của hai yếu tố trực quan: $\\text{SQ} = \\frac{\\sum_{(p, g) \\in TP} \\text{IoU}(p, g)}{|TP|}$ (chất lượng mặt nạ phân đoạn trung bình giữa các cặp ghép thành công, với ngưỡng $\\text{IoU} > 0.5$); và $\\text{RQ} = \\frac{|TP|}{|TP| + \\frac{1}{2}|FP| + \\frac{1}{2}|FN|}$ (chính là F1-Score đánh giá khả năng nhận diện và phân loại đúng thực thể)."
    })

    # 24. Deformable DETR Sampling
    Q.append({
        "slug": "top06-cv-24-deformable-detr-attention",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Deformable DETR", "Sparse Attention", "Convergence"],
        "difficulty": 5,
        "question": "Deformable DETR (Zhu et al., ICLR 2021) giải quyết tốc độ hội tụ chậm và chi phí tính toán bùng nổ của Self-Attention đa tỷ lệ trong DETR gốc bằng cơ chế nào?",
        "options": [
            ("A", "Mỗi điểm truy vấn (query) chỉ chú ý đến một số lượng cố định rất nhỏ các điểm mẫu (sampling points) xung quanh một điểm tham chiếu, với độ lệch vị trí (offsets) và trọng số chú ý được dự báo động từ query"),
            ("B", "Thay thế Transformer bằng mạng CNN Deformable Conv v2"),
            ("C", "Giảm độ phân giải của ảnh đầu vào xuống $64 \\times 64$"),
            ("D", "Chỉ tính attention trên các điểm có gradient lớn")
        ],
        "correct": "A",
        "explanation": "Trong DETR gốc, cơ chế attention tính tích vô hướng giữa mỗi query với toàn bộ $H \\times W$ pixel của feature map, khiến độ phức tạp bậc hai không thể áp dụng cho feature map độ phân giải cao của FPN. Deformable Attention chỉ lấy mẫu một tập hợp nhỏ $K$ điểm (thường $K=4$) trên mỗi mức feature map: $\\text{DeformAttn}(z_q, p_q) = \\sum_{m=1}^M W_m \\sum_{l=1}^L \\sum_{k=1}^K A_{m,l,q,k} W'_m x_l(p_q + \\Delta p_{m,l,q,k})$. Cả độ lệch tọa độ $\\Delta p$ và trọng số $A$ đều do mạng học động. Điều này giúp độ phức tạp giảm xuống tuyến tính theo số lượng pixel và tăng tốc độ hội tụ lên 10 lần."
    })

    # 25. Perceptual Loss vs Pixel-wise MSE in Super-Resolution
    Q.append({
        "slug": "top06-cv-25-perceptual-loss-vgg",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["SRGAN", "Perceptual Loss", "Super-Resolution"],
        "difficulty": 3,
        "question": "Trong bài toán Siêu phân giải ảnh (Image Super-Resolution - SRGAN, Ledig et al., CVPR 2017), việc chỉ tối ưu hóa sai số điểm ảnh Pixel-wise MSE $\\frac{1}{WH}\\|I_{HR} - I_{SR}\\|^2$ dẫn đến ảnh đầu ra bị mờ (blurry). Nguyên nhân thống kê học của hiện tượng này là gì?",
        "options": [
            ("A", "MSE tính kỳ vọng trung bình pixel của tất cả các nghiệm khả dĩ trên phân phối đa mốt (multimodal distribution), tạo ra một bức ảnh trung bình mờ nhòe thiếu chi tiết vân tần số cao"),
            ("B", "Hàm MSE không thể hội tụ khi dùng bộ tối ưu Adam"),
            ("C", "Ảnh siêu phân giải có kích thước quá lớn vượt ngưỡng biểu diễn của FP32"),
            ("D", "Do MSE phạt nặng các giá trị màu đen hơn màu trắng")
        ],
        "correct": "A",
        "explanation": "Một ảnh độ phân giải thấp có thể tương ứng với vô số ảnh độ phân giải cao khả dĩ trong không gian thực tế (phân phối hậu nghiệm mang tính đa mốt - multimodal). Khi cực tiểu hóa MSE trên không gian pixel, nghiệm tối ưu về mặt giải tích chính là trung bình cộng (kỳ vọng) của toàn bộ các cấu hình sắc nét khả dĩ đó: $\\hat{I} = \\mathbb{E}[I_{HR} | I_{LR}]$. Phép lấy trung bình của nhiều chi tiết tần số cao có pha lệch nhau sẽ triệt tiêu các gân sắc nét, tạo ra hình ảnh mờ mịn. Perceptual Loss (tính khoảng cách đặc trưng trong mạng VGG) kết hợp với Adversarial Loss ép nghiệm phải nằm trên đa tạp tự nhiên của ảnh sắc nét."
    })

    # 26. Inception v3 Factorized Convolutions
    Q.append({
        "slug": "top06-cv-26-inception-factorized-convolutions",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Inception v3", "Factorization", "Efficiency"],
        "difficulty": 3,
        "question": "Trong kiến trúc Inception v3 (Szegedy et al., CVPR 2016), một tầng tích chập $n \\times n$ (ví dụ $7 \\times 7$) được phân tích thừa số (factorize) thành hai tầng tích chập không đối xứng liên tiếp $1 \\times n$ và $n \\times 1$. Số lượng tham số và chi phí tính toán giảm được bao nhiêu phần trăm?",
        "options": [
            ("A", "Giảm được $1 - \\frac{2n}{n^2} = 1 - \\frac{2}{n}$; với $n=7$ giảm khoảng $71.4\\%$ chi phí"),
            ("B", "Giảm $50\\%$ với mọi giá trị $n$"),
            ("C", "Giảm $\\frac{1}{n^2}$; với $n=7$ giảm $98\\%$"),
            ("D", "Không giảm chi phí mà chỉ tăng độ sâu của mạng")
        ],
        "correct": "A",
        "explanation": "Một tầng tích chập $n \\times n$ với $C$ kênh có số tham số tỷ lệ với $n^2 C^2$. Khi phân tách thành $1 \\times n$ theo sau bởi $n \\times 1$, trường thụ cảm vẫn bảo toàn chính xác $n \\times n$, nhưng tổng tham số giảm xuống $(1 \\cdot n + n \\cdot 1) C^2 = 2n C^2$. Tỷ số giảm chi phí là $\\frac{2n}{n^2} = \\frac{2}{n}$. Với $n = 7$, chi phí mới bằng $2/7 \\approx 28.6\\%$ chi phí ban đầu, tức tiết kiệm được $71.4\\%$. Hơn nữa, việc thêm hàm kích hoạt phi tuyến giữa hai tầng giúp mạng tăng khả năng biểu đạt."
    })

    # 27. ConvNeXt Modernizing Principles
    Q.append({
        "slug": "top06-cv-27-convnext-modernizing-resnet",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["ConvNeXt", "ResNet", "Vision Transformer"],
        "difficulty": 4,
        "question": "Mô hình ConvNeXt (Liu et al., CVPR 2022) hiện đại hóa mạng tích chập ResNet-50 thuần túy để đạt hiệu năng tương đương Swin Transformer mà không cần bất kỳ khối Self-Attention nào. Thay đổi thiết kế vi mô nào sau đây được áp dụng trong khối ConvNeXt?",
        "options": [
            ("A", "Sử dụng Depthwise Conv $7 \\times 7$, cấu trúc Inverted Bottleneck ($1 \\times 1 \\to$ mở rộng $4\\times \\to 1 \\times 1$), thay BatchNorm bằng duy nhất 1 LayerNorm và thay ReLU bằng GELU"),
            ("B", "Tăng kích thước kernel lên $15 \\times 15$ và loại bỏ toàn bộ các kết nối tắt residual"),
            ("C", "Thay thế toàn bộ các tầng tích chập bằng tích chập 1D"),
            ("D", "Sử dụng hàm kích hoạt Sigmoid và Softmax tại mỗi tầng ẩn")
        ],
        "correct": "A",
        "explanation": "ConvNeXt áp dụng các triết lý thiết kế hiện đại của Vision Transformer vào CNN cổ điển: (1) Macro design: tỷ lệ số block giữa các giai đoạn đổi từ (3:4:6:3) thành (3:3:9:3); patchify stem dùng conv $4 \\times 4$ stride 4; (2) ResNeXt depthwise conv $7 \\times 7$ để tăng receptive field tương đương cửa sổ của Swin; (3) Inverted bottleneck: mở rộng số kênh gấp 4 lần ở giữa tương tự khối MLP của Transformer; (4) Micro design: thay ReLU bằng GELU, giảm số tầng kích hoạt (chỉ giữ 1 GELU giữa 2 conv $1 \\times 1$), thay BatchNorm bằng LayerNorm với số lượng tối thiểu."
    })

    # 28. Video Action Recognition (2+1)D Factorization
    Q.append({
        "slug": "top06-cv-28-r2plus1d-factorized-video",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Video Understanding", "R(2+1)D", "Spatiotemporal Convolution"],
        "difficulty": 4,
        "question": "Trong xử lý video, tích chập không-thời gian 3D tiêu chuẩn có kích thước kernel $t \\times d \\times d$. Kiến trúc R(2+1)D (Tran et al., CVPR 2018) phân tích toán tử này thành tích chập không gian 2D ($1 \\times d \\times d$) theo sau bởi tích chập thời gian 1D ($t \\times 1 \\times 1$). Ưu thế vượt trội của sự phân rã này là gì?",
        "options": [
            ("A", "Nhân đôi số lượng hàm phi tuyến tính giữa hai bước mà không làm tăng số tham số, đồng thời tách biệt việc học đặc trưng không gian trong từng khung hình và đặc trưng động học chuyển động giữa các khung hình"),
            ("B", "Giảm độ trễ khung hình xuống 0 cho phép chạy real-time trên webcam"),
            ("C", "Loại bỏ hoàn toàn sự phụ thuộc vào thứ tự thời gian của các khung hình"),
            ("D", "Chỉ cần 1 frame duy nhất để phân loại toàn bộ video")
        ],
        "correct": "A",
        "explanation": "Tích chập 3D đầy đủ dùng $t \\cdot d^2$ tham số. Phân rã (2+1)D dùng một tầng không gian $1 \\times d \\times d$ chiếu sang số chiều trung gian $M$, sau đó dùng tầng thời gian $t \\times 1 \\times 1$ chiếu về số kênh đích. Với $M$ được chọn phù hợp, số tham số tương đương hoặc nhỏ hơn 3D chuẩn, nhưng mạng có thêm một tầng phi tuyến (ReLU/GELU) và BatchNorm ở giữa. Điều này tăng cường khả năng biểu đạt phi tuyến của mô hình và giúp việc tối ưu hóa dễ dàng hơn nhiều so với tích chập 3D nguyên khối."
    })

    # 29. COCO mAP@[.5:.95] Metric
    Q.append({
        "slug": "top06-cv-29-coco-map-calculation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["COCO Metrics", "mAP", "Object Detection"],
        "difficulty": 3,
        "question": "Chỉ số đánh giá tiêu chuẩn vàng mAP trong bộ chuẩn COCO (thường ký hiệu là mAP@[.5:.95] hoặc đơn giản là AP) được tính toán chính xác bằng quy tắc nào?",
        "options": [
            ("A", "Lấy giá trị trung bình cộng của mAP trên 10 ngưỡng IoU khác nhau trải từ 0.50 đến 0.95 với bước nhảy 0.05 ($IoU \\in \\{0.50, 0.55, 0.60, \\dots, 0.95\\}$), tính trung bình trên toàn bộ các lớp đối tượng"),
            ("B", "Chỉ tính duy nhất tại ngưỡng $\\text{IoU} = 0.5$ sau đó nhân với $0.95$"),
            ("C", "Lấy diện tích hình thang dưới đường cong Precision-Recall tại ngưỡng tin cậy 0.5"),
            ("D", "Tính trung bình nhân của Precision và Recall tại điểm cân bằng")
        ],
        "correct": "A",
        "explanation": "Trong chuẩn đánh giá PASCAL VOC cũ, mAP chỉ tính tại một ngưỡng duy nhất $\\text{IoU} = 0.5$ (mAP@50). Tuy nhiên chỉ số này không phản ánh được độ chính xác vị trí của hộp bao (localization accuracy). Bộ tiêu chuẩn MS COCO sử dụng chỉ số nghiêm ngặt hơn: tính AP tại 10 mức ngưỡng IoU khác nhau: $0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95$, sau đó lấy trung bình cộng. Mô hình chỉ có thể đạt AP cao nếu bounding box dự đoán ôm khít mục tiêu ở các ngưỡng IoU khắt khe như 0.85 hoặc 0.95."
    })

    # 30. Patch Projection in ViT as 2D Convolution
    Q.append({
        "slug": "top06-cv-30-vit-patch-embedding-conv",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)", "tags": ["Vision Transformer", "Patch Embedding", "Conv2d Equivalence"],
        "difficulty": 3,
        "question": "Trong tầng đầu tiên của Vision Transformer (ViT), ảnh đầu vào kích thước $C \\times H \\times W$ được chia thành các patch không chồng lấn kích thước $P \\times P$ và chiếu tuyến tính thành các vector embedding kích thước $D$. Phép toán này tương đương chính xác về mặt toán học và cài đặt với phép toán CNN nào?",
        "options": [
            ("A", "Một tầng tích chập 2D tiêu chuẩn với $D$ bộ lọc kích thước $P \\times P$, bước nhảy $\\text{stride} = P$ và $\\text{padding} = 0$"),
            ("B", "Một tầng Max Pooling kích thước $P \\times P$ bước nhảy 1"),
            ("C", "Một tầng Depthwise Separable Conv kích thước $1 \\times 1$"),
            ("D", "Một phép nội suy Nearest-Neighbor giảm kích thước")
        ],
        "correct": "A",
        "explanation": "Mỗi patch $P \\times P \\times C$ được duỗi phẳng thành vector kích thước $P^2 C$ và nhân với ma trận trọng số $E \\in \\mathbb{R}^{(P^2 C) \\times D}$ để tạo ra vector $D$ chiều. Phép nhân ma trận này với các patch không chồng lấn (khoảng cách giữa các patch là $P$) chính xác là một phép tính tích chập 2D thông thường với số kênh ra là $D$, kích thước kernel $K = P$, bước nhảy stride $S = P$ và padding bằng 0. Trong thực tế (như thư viện `timm` hoặc PyTorch), `nn.Conv2d(in_channels=C, out_channels=D, kernel_size=P, stride=P)` được dùng làm cài đặt chuẩn vì tận dụng tối đa các thư viện phần cứng GPU tối ưu hóa (cuDNN)."
    })

    return Q

# Ghi file
def write_file(filename, var_name, data):
    target = DEST_DIR / filename
    code = f'''# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - {filename.stem}
Contains {len(data)} verified questions with LaTeX math.
"""

{var_name} = {json.dumps(data, ensure_ascii=False, indent=4)}
'''
    with open(target, "w", encoding="utf-8") as f:
        f.write(code)
    print(f"✓ Created {target} with {len(data)} questions.")

write_file(Path("topic_04_classic_ml.py"), "TOPIC_04_QUESTIONS", get_topic_04())
write_file(Path("topic_05_deep_learning.py"), "TOPIC_05_QUESTIONS", get_topic_05())
write_file(Path("topic_06_cv.py"), "TOPIC_06_QUESTIONS", get_topic_06())
print("Topics 4 to 6 completed.")
