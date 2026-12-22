# -*- coding: utf-8 -*-
"""
Builder Script Part 1:
Generates 30 questions for:
1. Toán học & Ma trận (topic_01_math.py)
2. Xác suất & Thống kê (topic_02_prob.py)
3. Tối ưu hóa & Đạo đức AI (topic_03_opt_ethics.py)
"""
import json
from pathlib import Path

DEST_DIR = Path(__file__).parent / "theory_packs" / "topics_300"
DEST_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. TOÁN HỌC & MA TRẬN (30 câu)
# ---------------------------------------------------------------------------
TOPIC_01_QUESTIONS = [
    {
        "slug": "math-mat-01-holder-minkowski",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Cho hai vector $\\mathbf{x}, \\mathbf{y} \\in \\mathbb{R}^n$ và các số thực $p, q > 1$ thỏa mãn đẳng thức liên hợp $\\frac{1}{p} + \\frac{1}{q} = 1$.

Bất đẳng thức Hölder phát biểu rằng tích vô hướng $|\\mathbf{x}^T \\mathbf{y}|$ bị chặn trên bởi đại lượng nào?""",
        "options": [
            ("A", "$\\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$"),
            ("B", "$\\|\\mathbf{x}\\|_2 \\|\\mathbf{y}\\|_2$"),
            ("C", "$\\frac{1}{p}\\|\\mathbf{x}\\|_p^p + \\frac{1}{q}\\|\\mathbf{y}\\|_q^q$"),
            ("D", "$\\|\\mathbf{x} + \\mathbf{y}\\|_p$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh:**
Bất đẳng thức Hölder phát biểu:
$$|\\mathbf{x}^T \\mathbf{y}| = \\left| \\sum_{i=1}^n x_i y_i \\right| \\le \\sum_{i=1}^n |x_i y_i| \\le \\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$$
trong đó chuẩn $L_p$ là $\\|\\mathbf{x}\\|_p = \\left( \\sum_{i=1}^n |x_i|^p \\right)^{1/p}$.

Khi $p = q = 2$, bất đẳng thức Hölder thu về bất đẳng thức Cauchy-Schwarz kinh điển: $|\\mathbf{x}^T \\mathbf{y}| \\le \\|\\mathbf{x}\\|_2 \\|\\mathbf{y}\\|_2$.
Dấu đẳng thức xảy ra khi và chỉ khi $|x_i|^p = c |y_i|^q$ với mọi $i$.""",
        "tags": "linear-algebra,vector-norms,holder-inequality,cauchy-schwarz"
    },
    {
        "slug": "math-mat-02-matrix-nuclear-norm",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Chuẩn vết (Nuclear Norm hay Trace Norm) của ma trận $\\mathbf{A} \\in \\mathbb{R}^{m \\times n}$ có phân rã SVD với các giá trị kỳ dị $\\sigma_1 \\ge \\sigma_2 \\ge \\dots \\ge \\sigma_r > 0$ được định nghĩa là:
$$\\|\\mathbf{A}\\|_* = \\sum_{i=1}^r \\sigma_i(\\mathbf{A})$$

Trong bài toán khôi phục ma trận thưa và hoàn thiện ma trận (Matrix Completion như bài toán Netflix Prize), chuẩn Nuclear đóng vai trò gì?""",
        "options": [
            ("A", "Là bao lồi lồi chặt nhất (convex envelope) của hàm hạng ma trận $\\text{rank}(\\mathbf{A})$ trên quả cầu đơn vị chuẩn phổ, đóng vai trò như chuẩn $L_1$ cho giá trị kỳ dị để thúc đẩy ma trận hạng thấp (low-rank)."),
            ("B", "Tương đương với việc tối thiểu hóa chuẩn Frobenius của ma trận."),
            ("C", "Tương đương với việc ép tất cả các phần tử ngoài đường chéo chính bằng 0."),
            ("D", "Đảm bảo ma trận luôn là ma trận trực giao.")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Ý nghĩa tối ưu hóa:**
Tương tự như việc chuẩn $L_1$ $\\|\\mathbf{x}\\|_1 = \\sum |x_i|$ là hàm lồi xấp xỉ tốt nhất cho chuẩn $L_0$ (số phần tử khác 0) để tạo ra nghiệm thưa (sparsity) trong Lasso, chuẩn Nuclear $\\|\\mathbf{A}\\|_* = \\sum \\sigma_i$ là bao lồi (convex envelope) của hàm hạng $\\text{rank}(\\mathbf{A})$.

Thay vì giải bài toán NP-khó $\\min \\text{rank}(\\mathbf{A})$ có ràng buộc dữ liệu, ta giải bài toán lồi:
$$\\min \\|\\mathbf{A}\\|_* \\quad \\text{s.t. } \\mathcal{P}_\\Omega(\\mathbf{A}) = \\mathcal{P}_\\Omega(\\mathbf{M})$$
Thuật toán có thể giải hiệu quả bằng phương pháp Proximal Gradient (Singular Value Thresholding).""",
        "tags": "linear-algebra,nuclear-norm,low-rank,matrix-completion,svd"
    },
    {
        "slug": "math-mat-03-sylvester-criterion-spd",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": """Theo Tiêu chuẩn Sylvester (Sylvester's Criterion), một ma trận thực đối xứng $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ là xác định dương (Positive Definite) khi và chỉ khi điều kiện nào sau đây thỏa mãn?""",
        "options": [
            ("A", "Tất cả các định thức con chính dẫn đầu (Leading Principal Minors) $\\det(\\mathbf{A}_k) > 0$ với mọi $k = 1, 2, \\dots, n$."),
            ("B", "Chỉ cần $\\det(\\mathbf{A}) > 0$ và $\\text{Tr}(\\mathbf{A}) > 0$."),
            ("C", "Tất cả các phần tử trên đường chéo chính đều dương $a_{ii} > 0$."),
            ("D", "Định thức $\\det(\\mathbf{A}) \\neq 0$ và $\\mathbf{A} = \\mathbf{A}^T$.")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Định lý Sylvester:**
Cho ma trận đối xứng thực $\\mathbf{A}$. Ma trận $\\mathbf{A} \\succ 0$ (xác định dương) $\\iff$ tất cả $n$ định thức con chính góc trên bên trái:
$$\\Delta_1 = a_{11} > 0, \\quad \\Delta_2 = \\det\\begin{bmatrix} a_{11} & a_{12} \\\\ a_{21} & a_{22} \\end{bmatrix} > 0, \\quad \\dots, \\quad \\Delta_n = \\det(\\mathbf{A}) > 0$$
đều nhận giá trị dương nghiêm ngặt.

*Bẫy tư duy:* Nếu chỉ có $\\det(\\mathbf{A}) > 0$ và $a_{ii} > 0$ thì chưa đủ (ví dụ $\\mathbf{A} = \\begin{bmatrix} 1 & 3 \\\\ 3 & 1 \\end{bmatrix}$ có $a_{11}, a_{22} > 0$ nhưng $\\det = 1 - 9 = -8 < 0$, ma trận không xác định dương).""",
        "tags": "linear-algebra,positive-definite,sylvester-criterion,determinant"
    },
    {
        "slug": "math-mat-04-sherman-morrison-formula",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Công thức Sherman-Morrison cho phép tính toán nghịch đảo của ma trận sau khi cập nhật hạng 1 (Rank-1 update) $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)^{-1}$ với chi phí $O(n^2)$ thay vì $O(n^3)$.

Biểu thức chuẩn xác của $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)^{-1}$ (với giả thiết $\\mathbf{A}$ khả nghịch và $1 + \\mathbf{v}^T \\mathbf{A}^{-1} \\mathbf{u} \\neq 0$) là gì?""",
        "options": [
            ("A", "$$\\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"),
            ("B", "$$\\mathbf{A}^{-1} + \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 - \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"),
            ("C", "$$\\mathbf{A}^{-1} - \\mathbf{u}^T\\mathbf{A}^{-1}\\mathbf{v}$$"),
            ("D", "$$\\frac{\\mathbf{A}^{-1}}{1 + \\mathbf{u}^T\\mathbf{v}}$$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh bằng kiểm tra tích trực tiếp:**
Ta nhân $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)$ với biểu thức vế phải:
$$(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T) \\left( \\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}} \\right)$$
$$= \\mathbf{I} - \\frac{\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}} + \\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1} - \\frac{\\mathbf{u}(\\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u})\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$
$$= \\mathbf{I} + \\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1} \\left( 1 - \\frac{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}} \\right) = \\mathbf{I} + \\mathbf{0} = \\mathbf{I}$$

Công thức này là nền tảng của thuật toán tối ưu Quasi-Newton (BFGS), Recursive Least Squares (RLS) và cập nhật ma trận hiệp phương sai trực tuyến trong Kalman Filter.""",
        "tags": "linear-algebra,sherman-morrison,matrix-inverse,woodbury"
    },
    {
        "slug": "math-mat-05-rayleigh-quotient-eigenvalue",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": """Cho ma trận đối xứng thực $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ có các giá trị kỳ dị sắp xếp $\\lambda_1 \\ge \\lambda_2 \\ge \\dots \\ge \\lambda_n$. Thương số Rayleigh (Rayleigh Quotient) của vector $\\mathbf{x} \\neq \\mathbf{0}$ được định nghĩa:
$$R_{\\mathbf{A}}(\\mathbf{x}) = \\frac{\\mathbf{x}^T \\mathbf{A} \\mathbf{x}}{\\mathbf{x}^T \\mathbf{x}}$$

Giá trị cực đại và cực tiểu của $R_{\\mathbf{A}}(\\mathbf{x})$ trên toàn bộ không gian $\\mathbb{R}^n \\setminus \\{\\mathbf{0}\\}$ lần lượt bằng bao nhiêu?""",
        "options": [
            ("A", "$\\max R_{\\mathbf{A}}(\\mathbf{x}) = \\lambda_1$ và $\\min R_{\\mathbf{A}}(\\mathbf{x}) = \\lambda_n$"),
            ("B", "$\\max R_{\\mathbf{A}}(\\mathbf{x}) = \\text{Tr}(\\mathbf{A})$ và $\\min R_{\\mathbf{A}}(\\mathbf{x}) = \\det(\\mathbf{A})$"),
            ("C", "$\\max R_{\\mathbf{A}}(\\mathbf{x}) = \\|\\mathbf{A}\\|_F$ và $\\min R_{\\mathbf{A}}(\\mathbf{x}) = 0$"),
            ("D", "$\\max R_{\\mathbf{A}}(\\mathbf{x}) = 1$ và $\\min R_{\\mathbf{A}}(\\mathbf{x}) = -1$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh (Định lý Min-Max / Courant-Fischer):**
Vì $\\mathbf{A}$ đối xứng, ta có phân rã trực giao $\\mathbf{A} = \\mathbf{Q}\\mathbf{\\Lambda}\\mathbf{Q}^T$ với $\\mathbf{Q} = [\\mathbf{q}_1, \\dots, \\mathbf{q}_n]$.
Biểu diễn $\\mathbf{x} = \\sum_{i=1}^n c_i \\mathbf{q}_i$:
$$R_{\\mathbf{A}}(\\mathbf{x}) = \\frac{\\sum_{i=1}^n \\lambda_i c_i^2}{\\sum_{i=1}^n c_i^2}$$
Vì $\\lambda_n \\le \\lambda_i \\le \\lambda_1$:
$$\\lambda_n \\frac{\\sum c_i^2}{\\sum c_i^2} \\le R_{\\mathbf{A}}(\\mathbf{x}) \\le \\lambda_1 \\frac{\\sum c_i^2}{\\sum c_i^2} \\implies \\lambda_n \\le R_{\\mathbf{A}}(\\mathbf{x}) \\le \\lambda_1$$
Dấu bằng đạt được khi $\\mathbf{x}$ là vector riêng tương ứng $\\mathbf{q}_1$ (cho max) và $\\mathbf{q}_n$ (cho min). Đây là cơ sở toán học chứng minh PCA tìm kiếm hướng tối đa hóa phương sai.""",
        "tags": "linear-algebra,rayleigh-quotient,eigenvalues,pca"
    },
    {
        "slug": "math-mat-06-kronecker-product-eigenvalues",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Cho hai ma trận vuông $\\mathbf{A} \\in \\mathbb{R}^{m \\times m}$ có các giá trị riêng $\\{\\lambda_i\\}_{i=1}^m$ và $\\mathbf{B} \\in \\mathbb{R}^{n \\times n}$ có các giá trị riêng $\\{\\mu_j\\}_{j=1}^n$.

Tập hợp $mn$ giá trị riêng của tích Kronecker $\\mathbf{A} \\otimes \\mathbf{B} \\in \\mathbb{R}^{mn \\times mn}$ là gì?""",
        "options": [
            ("A", "Các tích $\\{\\lambda_i \\mu_j\\}$ với mọi $1 \\le i \\le m, 1 \\le j \\le n$"),
            ("B", "Các tổng $\\{\\lambda_i + \\mu_j\\}$"),
            ("C", "Tập hợp hợp $\\{\\lambda_i\\} \\cup \\{\\mu_j\\}$"),
            ("D", "Các giá trị riêng $\\{\\lambda_i / \\mu_j\\}$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh:**
Giả sử $\\mathbf{u}_i$ là vector riêng của $\\mathbf{A}$ với giá trị riêng $\\lambda_i$ ($\\mathbf{A}\\mathbf{u}_i = \\lambda_i \\mathbf{u}_i$) và $\\mathbf{v}_j$ là vector riêng của $\\mathbf{B}$ với giá trị riêng $\\mu_j$ ($\\mathbf{B}\\mathbf{v}_j = \\mu_j \\mathbf{v}_j$).

Xét tích Kronecker của hai vector riêng $\\mathbf{u}_i \\otimes \\mathbf{v}_j$:
$$(\\mathbf{A} \\otimes \\mathbf{B})(\\mathbf{u}_i \\otimes \\mathbf{v}_j) = (\\mathbf{A}\\mathbf{u}_i) \\otimes (\\mathbf{B}\\mathbf{v}_j) = (\\lambda_i \\mathbf{u}_i) \\otimes (\\mu_j \\mathbf{v}_j) = (\\lambda_i \\mu_j)(\\mathbf{u}_i \\otimes \\mathbf{v}_j)$$
Do đó $\\mathbf{u}_i \\otimes \\mathbf{v}_j$ là vector riêng của $\\mathbf{A} \\otimes \\mathbf{B}$ với giá trị riêng tương ứng là $\\lambda_i \\mu_j$.
Hệ quả: $\\det(\\mathbf{A} \\otimes \\mathbf{B}) = \\det(\\mathbf{A})^n \\det(\\mathbf{B})^m$ và $\\text{Tr}(\\mathbf{A} \\otimes \\mathbf{B}) = \\text{Tr}(\\mathbf{A})\\text{Tr}(\\mathbf{B})$.""",
        "tags": "linear-algebra,kronecker-product,eigenvalues,tensor"
    },
    {
        "slug": "math-mat-07-gerschgorin-circle-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": """Định lý Vành đai Gerschgorin (Gerschgorin Circle Theorem) phát biểu rằng mọi giá trị riêng $\\lambda$ của ma trận $\\mathbf{A} \\in \\mathbb{C}^{n \\times n}$ đều nằm trong hợp của $n$ hình tròn đóng trên mặt phẳng phức:
$$\\bigcup_{i=1}^n D_i, \\quad D_i = \\{z \\in \\mathbb{C} : |z - a_{ii}| \\le R_i\\}$$
với bán kính $R_i$ bằng bao nhiêu?""",
        "options": [
            ("A", "$$R_i = \\sum_{j \\neq i} |a_{ij}|$$ (tổng độ lớn các phần tử ngoài đường chéo trên cùng hàng $i$)"),
            ("B", "$$R_i = \\sum_{j=1}^n |a_{ij}|$$"),
            ("C", "$$R_i = \\max_{j \\neq i} |a_{ij}|$$"),
            ("D", "$$R_i = \\sqrt{\\sum_{j \\neq i} |a_{ij}|^2}$$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh:**
Giả sử $\\lambda$ là giá trị riêng và $\\mathbf{x} \\neq \\mathbf{0}$ là vector riêng tương ứng: $\\mathbf{A}\\mathbf{x} = \\lambda \\mathbf{x}$.
Chọn tọa độ $i$ sao cho $|x_i| = \\max_k |x_k| > 0$.
Xét phương trình hàng thứ $i$:
$$\\sum_{j=1}^n a_{ij} x_j = \\lambda x_i \\implies (\\lambda - a_{ii}) x_i = \\sum_{j \\neq i} a_{ij} x_j$$
Lấy trị tuyệt đối hai vế và chia cho $|x_i|$:
$$|\\lambda - a_{ii}| = \\left| \\sum_{j \\neq i} a_{ij} \\frac{x_j}{x_i} \\right| \\le \\sum_{j \\neq i} |a_{ij}| \\left| \\frac{x_j}{x_i} \\right| \\le \\sum_{j \\neq i} |a_{ij}| = R_i$$
Hệ quả: Nếu ma trận có tính chất đường chéo trội nghiêm ngặt (Strictly Diagonally Dominant: $|a_{ii}| > R_i, \\forall i$), thì 0 không thuộc bất kỳ vành đai nào $\\implies \\det(\\mathbf{A}) \\neq 0$ (ma trận chắc chắn khả nghịch).""",
        "tags": "linear-algebra,gerschgorin,eigenvalue-bounds,numerical-linear-algebra"
    },
    {
        "slug": "math-mat-08-matrix-log-det-gradient",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Trong phân phối Gauss đa biến và lý thuyết thông tin, hàm $f(\\mathbf{X}) = \\log\\det(\\mathbf{X})$ với ma trận đối xứng xác định dương $\\mathbf{X} \\succ 0$ xuất hiện thường xuyên trong hàm log-likelihood.

Đạo hàm ma trận của $f(\\mathbf{X})$ theo ma trận $\\mathbf{X}$ (tức $\\nabla_{\\mathbf{X}} \\log\\det(\\mathbf{X})$) là biểu thức nào?""",
        "options": [
            ("A", "$$\\mathbf{X}^{-1}$$ (hoặc $\\mathbf{X}^{-T}$ với ma trận tổng quát)"),
            ("B", "$$\\det(\\mathbf{X}) \\mathbf{X}^{-1}$$"),
            ("C", "$$\\frac{1}{\\det(\\mathbf{X})} \\mathbf{I}$$"),
            ("D", "$$-\\mathbf{X}^{-2}$$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh qua công thức Jacobi:**
Công thức Jacobi về vi phân của định thức phát biểu:
$$d\\det(\\mathbf{X}) = \\text{Tr}(\\text{adj}(\\mathbf{X}) d\\mathbf{X}) = \\det(\\mathbf{X}) \\text{Tr}(\\mathbf{X}^{-1} d\\mathbf{X})$$
Lấy vi phân của hàm logarit:
$$d\\log\\det(\\mathbf{X}) = \\frac{d\\det(\\mathbf{X})}{\\det(\\mathbf{X})} = \\text{Tr}(\\mathbf{X}^{-1} d\\mathbf{X})$$
Theo định nghĩa gradient ma trận $df = \\text{Tr}((\\nabla_{\\mathbf{X}} f)^T d\\mathbf{X})$, ta suy ra:
$$\\nabla_{\\mathbf{X}} \\log\\det(\\mathbf{X}) = \\mathbf{X}^{-T}$$
Vì $\\mathbf{X}$ đối xứng, $\\mathbf{X}^{-T} = \\mathbf{X}^{-1}$.

Ngoài ra, hàm $f(\\mathbf{X}) = \\log\\det(\\mathbf{X})$ là hàm lõm nghiêm ngặt trên nón ma trận đối xứng xác định dương, có vai trò là hàm rào cản logarit (Log-barrier) trong tối ưu hóa nón bán xác định (SDP).""",
        "tags": "matrix-calculus,log-det,jacobi-formula,multivariate-gaussian"
    },
    {
        "slug": "math-mat-09-qr-gram-schmidt-instability",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": """Trong phân rã $\\mathbf{A} = \\mathbf{Q}\\mathbf{R}$, tại sao thuật toán Trực giao hóa Gram-Schmidt cổ điển (Classical Gram-Schmidt - CGS) hiếm khi được sử dụng trong các thư viện số học (như LAPACK, PyTorch, NumPy) mà thay vào đó là phép biến đổi Householder (Householder Reflectors)?""",
        "options": [
            ("A", "Vì CGS bị mất tính trực giao nhanh chóng do tích lũy sai số làm tròn số học dấu phẩy động (Floating-point round-off error), khiến $\\mathbf{Q}^T\\mathbf{Q}$ lệch xa ma trận đơn vị $\\mathbf{I}$; trong khi phép biến đổi Householder ổn định số học vô điều kiện."),
            ("B", "Vì Householder có độ phức tạp $O(n)$ trong khi CGS có độ phức tạp $O(n^3)$."),
            ("C", "Vì CGS chỉ áp dụng được cho ma trận $2 \\times 2$."),
            ("D", "Vì CGS không thể lập trình song song trên GPU.")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Phân tích giải thuật số:**
Khi các cột ban đầu của $\\mathbf{A}$ gần phụ thuộc tuyến tính (ma trận có số điều kiện xấu $\\kappa(\\mathbf{A}) \\gg 1$), thuật toán CGS trừ các hình chiếu dựa trên các vector đã bị nhiễm sai số làm tròn, dẫn đến hiện tượng mất tính trực giao nghiêm trọng (loss of orthogonality).

Phương pháp Modified Gram-Schmidt (MGS) cải thiện bằng cách trực giao hóa ngay lập tức các vector còn lại, nhưng vẫn kém hơn phương pháp phản xạ Householder. Phép biến đổi Householder biểu diễn phép trực giao dưới dạng tích các ma trận trực giao cơ bản $\\mathbf{H} = \\mathbf{I} - 2\\mathbf{v}\\mathbf{v}^T$, đảm bảo $\\mathbf{Q}$ luôn là ma trận trực giao hoàn hảo tới độ chính xác máy tính.""",
        "tags": "linear-algebra,qr-decomposition,gram-schmidt,householder,numerical-stability"
    },
    {
        "slug": "math-mat-10-schur-complement-inversion",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": """Cho ma trận khối $\\mathbf{M} = \\begin{bmatrix} \\mathbf{A} & \\mathbf{B} \\\\ \\mathbf{C} & \\mathbf{D} \\end{bmatrix}$ với $\\mathbf{A}$ khả nghịch. Bổ hàm Schur (Schur Complement) của $\\mathbf{A}$ trong $\\mathbf{M}$ là $\\mathbf{S} = \\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B}$.

Khẳng định nào sau đây là **ĐÚNG** về định thức của $\\mathbf{M}$?""",
        "options": [
            ("A", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) \\det(\\mathbf{S}) = \\det(\\mathbf{A}) \\det(\\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B})$$"),
            ("B", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A})\\det(\\mathbf{D}) - \\det(\\mathbf{B})\\det(\\mathbf{C})$$"),
            ("C", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) + \\det(\\mathbf{D})$$"),
            ("D", "$$\\det(\\mathbf{M}) = \\frac{\\det(\\mathbf{A})}{\\det(\\mathbf{D})}$$")
        ],
        "correctAnswer": "A",
        "explanation": """**Đáp án chính xác: A**

**Chứng minh qua phân rã ma trận khối:**
Ta có thể phân tích $\\mathbf{M}$ thành tích của 3 ma trận tam giác khối:
$$\\begin{bmatrix} \\mathbf{A} & \\mathbf{B} \\\\ \\mathbf{C} & \\mathbf{D} \\end{bmatrix} = \\begin{bmatrix} \\mathbf{I} & \\mathbf{0} \\\\ \\mathbf{C}\\mathbf{A}^{-1} & \\mathbf{I} \\end{bmatrix} \\begin{bmatrix} \\mathbf{A} & \\mathbf{0} \\\\ \\mathbf{0} & \\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B} \\end{bmatrix} \\begin{bmatrix} \\mathbf{I} & \\mathbf{A}^{-1}\\mathbf{B} \\\\ \\mathbf{0} & \\mathbf{I} \\end{bmatrix}$$
Lấy định thức hai vế:
Vì định thức của ma trận tam giác có đường chéo là $\\mathbf{I}$ bằng 1:
$$\\det(\\mathbf{M}) = 1 \\cdot \\det\\begin{bmatrix} \\mathbf{A} & \\mathbf{0} \\\\ \\mathbf{0} & \\mathbf{S} \\end{bmatrix} \\cdot 1 = \\det(\\mathbf{A}) \\det(\\mathbf{S})$$

*Cảnh báo bẫy:* Phương án B $\\det(\\mathbf{A})\\det(\\mathbf{D}) - \\det(\\mathbf{B})\\det(\\mathbf{C})$ chỉ đúng khi $\\mathbf{A}, \\mathbf{B}, \\mathbf{C}, \\mathbf{D}$ là các số vô hướng $1 \\times 1$, và hoàn toàn SAI với ma trận tổng quát trừ khi các khối giao hoán nhau.""",
        "tags": "linear-algebra,schur-complement,block-matrix,determinant"
    }
]

# Ghi file topic_01_math.py
def write_pack(filename, var_name, q_list):
    content = f'''# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - {filename.stem}
Contains {len(q_list)} verified questions with LaTeX math.
"""

{var_name} = {json.dumps(q_list, ensure_ascii=False, indent=4)}
'''
    target = DEST_DIR / filename
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✓ Wrote {len(q_list)} questions to {target}")

write_pack(Path("topic_01_math.py"), "TOPIC_01_QUESTIONS", TOPIC_01_QUESTIONS)
print("Part 1: Initialized successfully.")
