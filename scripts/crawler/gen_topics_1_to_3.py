# -*- coding: utf-8 -*-
"""
Generator for Topics 1, 2, 3 (90 Questions Total):
- Topic 1: Toán học & Ma trận (30 câu)
- Topic 2: Xác suất & Thống kê (30 câu)
- Topic 3: Tối ưu hóa & Đạo đức AI (30 câu)
"""
import sys
import json
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DEST_DIR = Path(__file__).parent / "theory_packs" / "topics_300"
DEST_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# TOPIC 1: TOÁN HỌC & MA TRẬN (30 CÂU)
# =============================================================================
def get_topic_01():
    Q = []
    # 1. Holder inequality
    Q.append({
        "slug": "top01-math-01-holder-minkowski",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Cho $\\mathbf{x}, \\mathbf{y} \\in \\mathbb{R}^n$ và các số thực $p, q > 1$ thỏa mãn $\\frac{1}{p} + \\frac{1}{q} = 1$. Bất đẳng thức Hölder chặn trên tích vô hướng $|\\mathbf{x}^T \\mathbf{y}|$ bởi biểu thức nào?",
        "options": [
            ("A", "$\\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$"),
            ("B", "$\\|\\mathbf{x}\\|_2 \\|\\mathbf{y}\\|_2$"),
            ("C", "$\\frac{1}{p}\\|\\mathbf{x}\\|_p^p + \\frac{1}{q}\\|\\mathbf{y}\\|_q^q$"),
            ("D", "$\\|\\mathbf{x} + \\mathbf{y}\\|_p$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo bất đẳng thức Hölder: $|\\mathbf{x}^T \\mathbf{y}| \\le \\sum |x_i y_i| \\le \\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$. Khi $p = q = 2$, đây là bất đẳng thức Cauchy-Schwarz.",
        "tags": "linear-algebra,vector-norms,holder-inequality"
    })
    # 2. Nuclear Norm
    Q.append({
        "slug": "top01-math-02-nuclear-norm-low-rank",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Chuẩn vết (Nuclear norm) $\\|\\mathbf{A}\\|_* = \\sum \\sigma_i(\\mathbf{A})$ trong bài toán khôi phục ma trận thưa và Matrix Completion đóng vai trò toán học gì?",
        "options": [
            ("A", "Là bao lồi (convex envelope) của hàm hạng $\\text{rank}(\\mathbf{A})$ trên quả cầu đơn vị chuẩn phổ, đóng vai trò như chuẩn $L_1$ thúc đẩy ma trận hạng thấp."),
            ("B", "Tương đương với việc cực tiểu hóa chuẩn Frobenius của ma trận."),
            ("C", "Đảm bảo ma trận luôn là ma trận trực giao."),
            ("D", "Loại bỏ hoàn toàn các phần tử trên đường chéo chính.")
        ],
        "correctAnswer": "A",
        "explanation": "Chuẩn Nuclear là bao lồi chặt nhất của hàm rank(A), biến bài toán tối ưu NP-khó thành bài toán tối ưu lồi giải được qua Singular Value Thresholding.",
        "tags": "linear-algebra,nuclear-norm,low-rank,svd"
    })
    # 3. Sylvester's Criterion
    Q.append({
        "slug": "top01-math-03-sylvester-criterion",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Theo Tiêu chuẩn Sylvester, một ma trận thực đối xứng $\\mathbf{A}$ xác định dương khi và chỉ khi:",
        "options": [
            ("A", "Tất cả các định thức con chính dẫn đầu $\\det(\\mathbf{A}_k) > 0$ với mọi $k = 1, \\dots, n$."),
            ("B", "Chỉ cần $\\det(\\mathbf{A}) > 0$ và $\\text{Tr}(\\mathbf{A}) > 0$."),
            ("C", "Tất cả các phần tử trên đường chéo chính dương."),
            ("D", "$\\det(\\mathbf{A}) \\neq 0$.")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Sylvester phát biểu ma trận đối xứng thực A dương khi và chỉ khi tất cả n định thức con chính góc trên bên trái đều dương nghiêm ngặt.",
        "tags": "linear-algebra,positive-definite,sylvester-criterion"
    })
    # 4. Sherman-Morrison
    Q.append({
        "slug": "top01-math-04-sherman-morrison",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Công thức Sherman-Morrison tính nghịch đảo khi cập nhật hạng 1 $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)^{-1}$ với $1 + \\mathbf{v}^T \\mathbf{A}^{-1} \\mathbf{u} \\neq 0$ là:",
        "options": [
            ("A", "$$\\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"),
            ("B", "$$\\mathbf{A}^{-1} + \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 - \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"),
            ("C", "$$\\mathbf{A}^{-1} - \\mathbf{u}\\mathbf{v}^T$$"),
            ("D", "$$\\frac{\\mathbf{A}^{-1}}{1 + \\mathbf{u}^T\\mathbf{v}}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Nhân kiểm tra trực tiếp cho thấy $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)(\\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}) = \\mathbf{I}$. Giảm độ phức tạp từ O(n^3) về O(n^2).",
        "tags": "linear-algebra,sherman-morrison,matrix-inversion"
    })
    # 5. Rayleigh Quotient
    Q.append({
        "slug": "top01-math-05-rayleigh-quotient",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Cho ma trận đối xứng thực $\\mathbf{A}$ có các giá trị riêng $\\lambda_1 \\ge \\dots \\ge \\lambda_n$. Thương số Rayleigh $R_{\\mathbf{A}}(\\mathbf{x}) = \\frac{\\mathbf{x}^T\\mathbf{A}\\mathbf{x}}{\\mathbf{x}^T\\mathbf{x}}$ đạt giá trị lớn nhất và nhỏ nhất là:",
        "options": [
            ("A", "$\\max = \\lambda_1$ và $\\min = \\lambda_n$"),
            ("B", "$\\max = \\text{Tr}(\\mathbf{A})$ và $\\min = \\det(\\mathbf{A})$"),
            ("C", "$\\max = \\|\\mathbf{A}\\|_F$ và $\\min = 0$"),
            ("D", "$\\max = 1$ và $\\min = -1$")
        ],
        "correctAnswer": "A",
        "explanation": "Phân rã trực giao A = Q Lambda Q^T cho thấy R_A(x) là tổ hợp lồi của các trị riêng, nên bị chặn trong đoạn [lambda_n, lambda_1].",
        "tags": "linear-algebra,rayleigh-quotient,eigenvalues"
    })
    # 6. Kronecker product
    Q.append({
        "slug": "top01-math-06-kronecker-eigenvalues",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Nếu $\\mathbf{A}$ có trị riêng $\\lambda_i$ và $\\mathbf{B}$ có trị riêng $\\mu_j$, thì các trị riêng của tích Kronecker $\\mathbf{A} \\otimes \\mathbf{B}$ là:",
        "options": [
            ("A", "Các tích $\\lambda_i \\mu_j$ với mọi cặp $(i, j)$"),
            ("B", "Các tổng $\\lambda_i + \\mu_j$"),
            ("C", "Tập hợp $\\{\\lambda_i\\} \\cup \\{\\mu_j\\}$"),
            ("D", "Các thương $\\lambda_i / \\mu_j$")
        ],
        "correctAnswer": "A",
        "explanation": "Xét (A otimes B)(u_i otimes v_j) = (A u_i) otimes (B v_j) = (lambda_i u_i) otimes (mu_j v_j) = (lambda_i mu_j)(u_i otimes v_j).",
        "tags": "linear-algebra,kronecker-product,eigenvalues"
    })
    # 7. Gerschgorin circle
    Q.append({
        "slug": "top01-math-07-gerschgorin-circle",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Theo Định lý Vành đai Gerschgorin, mọi trị riêng của $\\mathbf{A}$ đều nằm trong hợp các hình tròn tâm $a_{ii}$ bán kính $R_i$ bằng:",
        "options": [
            ("A", "$$R_i = \\sum_{j \\neq i} |a_{ij}|$$ (tổng độ lớn phần tử ngoài đường chéo trên hàng $i$)"),
            ("B", "$$R_i = \\sum_{j=1}^n |a_{ij}|$$"),
            ("C", "$$R_i = \\max_{j \\neq i} |a_{ij}|$$"),
            ("D", "$$R_i = \\sqrt{\\sum_{j \\neq i} a_{ij}^2}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Phương trình hàng cho vector riêng tại tọa độ cực đại |x_i| chứng minh |lambda - a_{ii}| <= sum_{j != i} |a_{ij}| = R_i.",
        "tags": "linear-algebra,gerschgorin,eigenvalues"
    })
    # 8. Log-det derivative
    Q.append({
        "slug": "top01-math-08-log-det-derivative",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Đạo hàm ma trận $\\nabla_{\\mathbf{X}} \\log\\det(\\mathbf{X})$ với $\\mathbf{X} \\succ 0$ đối xứng bằng:",
        "options": [
            ("A", "$\\mathbf{X}^{-1}$"),
            ("B", "$\\det(\\mathbf{X}) \\mathbf{X}^{-1}$"),
            ("C", "$\\frac{1}{\\det(\\mathbf{X})}\\mathbf{I}$"),
            ("D", "$-\\mathbf{X}^{-2}$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo công thức Jacobi: d det(X) = det(X) Tr(X^-1 dX). Do đó d log det(X) = Tr(X^-1 dX) suy ra grad = X^-T = X^-1 vì X đối xứng.",
        "tags": "matrix-calculus,log-det,jacobi-formula"
    })
    # 9. Gram-Schmidt vs Householder
    Q.append({
        "slug": "top01-math-09-qr-householder-stability",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Tại sao trong phân rã $\\mathbf{A} = \\mathbf{Q}\\mathbf{R}$, các thư viện chuẩn ưu tiên phép biến đổi Householder hơn Gram-Schmidt cổ điển (CGS)?",
        "options": [
            ("A", "Householder ổn định số học vô điều kiện, trong khi CGS bị mất tính trực giao nhanh chóng do sai số làm tròn số học dấu phẩy động."),
            ("B", "Householder có độ phức tạp O(n) còn CGS O(n^3)."),
            ("C", "CGS chỉ áp dụng được cho ma trận đối xứng."),
            ("D", "Householder không cần phép chia.")
        ],
        "correctAnswer": "A",
        "explanation": "CGS mất tính trực giao khi ma trận có điều kiện xấu kappa(A) >> 1, trong khi Householder biểu diễn qua tích ma trận trực giao cơ bản đảm bảo Q luôn trực giao.",
        "tags": "linear-algebra,qr-decomposition,householder"
    })
    # 10. Schur complement
    Q.append({
        "slug": "top01-math-10-schur-complement",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Cho ma trận khối $\\mathbf{M} = \\begin{bmatrix} \\mathbf{A} & \\mathbf{B} \\\\ \\mathbf{C} & \\mathbf{D} \\end{bmatrix}$ với $\\mathbf{A}$ khả nghịch. Định thức của $\\mathbf{M}$ tính qua bổ hàm Schur $\\mathbf{S} = \\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B}$ là:",
        "options": [
            ("A", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) \\det(\\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B})$$"),
            ("B", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A})\\det(\\mathbf{D}) - \\det(\\mathbf{B})\\det(\\mathbf{C})$$"),
            ("C", "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) + \\det(\\mathbf{D})$$"),
            ("D", "$$\\det(\\mathbf{M}) = \\frac{\\det(\\mathbf{A})}{\\det(\\mathbf{D})}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Phân rã tam giác khối M = L diag(A, S) U suy ra det(M) = det(A) det(S).",
        "tags": "linear-algebra,schur-complement,determinant"
    })
    # 11. Condition Number
    Q.append({
        "slug": "top01-math-11-condition-number-stability",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Số điều kiện $\\kappa(\\mathbf{A}) = \\|\\mathbf{A}\\| \\|\\mathbf{A}^{-1}\\| = \\frac{\\sigma_{\\max}}{\\sigma_{\\min}}$ của ma trận đo lường điều gì trong bài toán giải hệ $\\mathbf{A}\\mathbf{x} = \\mathbf{b}$?",
        "options": [
            ("A", "Độ nhạy của nghiệm $\\mathbf{x}$ khi dữ liệu đầu vào $\\mathbf{b}$ hoặc $\\mathbf{A}$ bị nhiễu nhỏ $\\frac{\\|\\Delta \\mathbf{x}\\|}{\\|\\mathbf{x}\\|} \\le \\kappa(\\mathbf{A}) \\frac{\\|\\Delta \\mathbf{b}\\|}{\\|\\mathbf{b}\\|}$."),
            ("B", "Số lượng phần tử khác 0 của ma trận."),
            ("C", "Tốc độ tính toán của thuật toán phân rã LU."),
            ("D", "Số lượng giá trị riêng bằng 0 của ma trận.")
        ],
        "correctAnswer": "A",
        "explanation": "Số điều kiện kappa(A) là hệ số khuếch đại sai số tương đối tối đa. Khi kappa >> 1, bài toán bị bệnh suy biến (ill-conditioned).",
        "tags": "linear-algebra,condition-number,numerical-stability"
    })
    # 12. Projection matrix idempotence
    Q.append({
        "slug": "top01-math-12-orthogonal-projection-idempotent",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Một ma trận $\\mathbf{P} \\in \\mathbb{R}^{n \\times n}$ là ma trận chiếu trực giao (Orthogonal Projection Matrix) khi và chỉ khi thỏa mãn hai tính chất nào?",
        "options": [
            ("A", "$\\mathbf{P}^2 = \\mathbf{P}$ (lũy đẳng) và $\\mathbf{P}^T = \\mathbf{P}$ (đối xứng)"),
            ("B", "$\\mathbf{P}^T\\mathbf{P} = \\mathbf{I}$ và $\\det(\\mathbf{P}) = 1$"),
            ("C", "$\\mathbf{P}^2 = \\mathbf{I}$ và $\\text{Tr}(\\mathbf{P}) = 0$"),
            ("D", "$\\mathbf{P} = -\\mathbf{P}^T$ và $\\mathbf{P}^2 = \\mathbf{0}$")
        ],
        "correctAnswer": "A",
        "explanation": "Phép chiếu đòi hỏi chiếu hai lần tương đương chiếu một lần (P^2 = P). Chiếu TRỰC GIAO đòi hỏi (I - P)x trực giao với P y, dẫn đến P = P^T.",
        "tags": "linear-algebra,projection-matrix,idempotent"
    })
    # 13. SVD Eckart-Young
    Q.append({
        "slug": "top01-math-13-eckart-young-frobenius",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Theo Định lý Eckart-Young-Mirsky, ma trận xấp xỉ hạng $k$ tốt nhất $\\mathbf{A}_k$ của ma trận $\\mathbf{A}$ theo chuẩn phổ $\\|\\mathbf{A} - \\mathbf{A}_k\\|_2$ đạt sai số bằng:",
        "options": [
            ("A", "$\\sigma_{k+1}$"),
            ("B", "$\\sqrt{\\sum_{i=k+1}^r \\sigma_i^2}$"),
            ("C", "$\\sum_{i=k+1}^r \\sigma_i$"),
            ("D", "$\\sigma_1 - \\sigma_k$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo chuẩn phổ L2, sai số xấp xỉ hạng k bằng đúng giá trị kỳ dị lớn nhất bị bỏ lại sigma_{k+1}. Theo chuẩn Frobenius là sqrt(sum_{i=k+1} sigma_i^2).",
        "tags": "linear-algebra,svd,eckart-young,low-rank"
    })
    # 14. Matrix trace cyclic property
    Q.append({
        "slug": "top01-math-14-trace-cyclic-property",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Tính chất hoán vị vòng quanh của toán tử vết (Cyclic Property of Trace) khẳng định:",
        "options": [
            ("A", "$\\text{Tr}(\\mathbf{A}\\mathbf{B}\\mathbf{C}) = \\text{Tr}(\\mathbf{B}\\mathbf{C}\\mathbf{A}) = \\text{Tr}(\\mathbf{C}\\mathbf{A}\\mathbf{B})$"),
            ("B", "$\\text{Tr}(\\mathbf{A}\\mathbf{B}\\mathbf{C}) = \\text{Tr}(\\mathbf{A}\\mathbf{C}\\mathbf{B})$"),
            ("C", "$\\text{Tr}(\\mathbf{A}\\mathbf{B}) = \\text{Tr}(\\mathbf{A})\\text{Tr}(\\mathbf{B})$"),
            ("D", "$\\text{Tr}(\\mathbf{A}^T\\mathbf{B}) = \\text{Tr}(\\mathbf{A}\\mathbf{B})$")
        ],
        "correctAnswer": "A",
        "explanation": "Vết ma trận bất biến dưới phép hoán vị vòng quanh: Tr(ABC) = Tr(BCA) = Tr(CAB). Chú ý: Tr(ABC) != Tr(ACB) nói chung.",
        "tags": "linear-algebra,trace,cyclic-property"
    })
    # 15. Cayley-Hamilton
    Q.append({
        "slug": "top01-math-15-cayley-hamilton-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Định lý Cayley-Hamilton phát biểu rằng mọi ma trận vuông $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ đều:",
        "options": [
            ("A", "Triệt tiêu đa thức đặc trưng của chính nó: $p(\\mathbf{A}) = \\det(\\mathbf{A} - \\lambda \\mathbf{I})\\big|_{\\lambda=\\mathbf{A}} = \\mathbf{0}$"),
            ("B", "Có $n$ giá trị riêng phân biệt đôi một"),
            ("C", "Có thể chéo hóa được qua phép biến đổi trực giao"),
            ("D", "Thỏa mãn $\\mathbf{A}^n = \\mathbf{I}$")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Cayley-Hamilton chứng minh p(A) = 0. Hệ quả: A^n có thể biểu diễn qua tổ hợp tuyến tính của {I, A, ..., A^{n-1}}.",
        "tags": "linear-algebra,cayley-hamilton,characteristic-polynomial"
    })
    # 16. Rank-nullity
    Q.append({
        "slug": "top01-math-16-rank-nullity-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Cho ánh xạ tuyến tính biểu diễn bởi ma trận $\\mathbf{A} \\in \\mathbb{R}^{m \\times n}$. Định lý về hạng và số chiều hạch (Rank-Nullity Theorem) khẳng định:",
        "options": [
            ("A", "$\\text{rank}(\\mathbf{A}) + \\text{nullity}(\\mathbf{A}) = n$ (số cột của ma trận)"),
            ("B", "$\\text{rank}(\\mathbf{A}) + \\text{nullity}(\\mathbf{A}) = m$ (số hàng của ma trận)"),
            ("C", "$\\text{rank}(\\mathbf{A}) = \\text{nullity}(\\mathbf{A})$"),
            ("D", "$\\text{rank}(\\mathbf{A}) \\times \\text{nullity}(\\mathbf{A}) = mn$")
        ],
        "correctAnswer": "A",
        "explanation": "Không gian nguồn R^n phân rã trực giao thành không gian hàng Row(A) và không gian hạch Null(A), do đó dim(Col) + dim(Null) = r + (n - r) = n.",
        "tags": "linear-algebra,rank-nullity,subspaces"
    })
    # 17. SVD pseudo-inverse
    Q.append({
        "slug": "top01-math-17-svd-pseudoinverse-formula",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Cho phân rã $\\mathbf{A} = \\mathbf{U} \\mathbf{\\Sigma} \\mathbf{V}^T$. Ma trận giả nghịch đảo Moore-Penrose $\\mathbf{A}^+$ biểu diễn qua SVD là:",
        "options": [
            ("A", "$$\\mathbf{A}^+ = \\mathbf{V} \\mathbf{\\Sigma}^+ \\mathbf{U}^T$$ với $\\mathbf{\\Sigma}^+$ nghịch đảo các phần tử khác 0 trên đường chéo"),
            ("B", "$$\\mathbf{A}^+ = \\mathbf{U} \\mathbf{\\Sigma}^+ \\mathbf{V}^T$$"),
            ("C", "$$\\mathbf{A}^+ = \\mathbf{V}^T \\mathbf{\\Sigma}^{-1} \\mathbf{U}$$"),
            ("D", "$$\\mathbf{A}^+ = (\\mathbf{A}^T\\mathbf{A})^{-1}$$")
        ],
        "correctAnswer": "A",
        "explanation": "A^+ = V Sigma^+ U^T. Kiểm tra 4 điều kiện Penrose: AA^+A = A, A^+AA^+ = A^+, (AA^+)^T = AA^+, (A^+A)^T = A^+A đều thỏa mãn tuyệt đối.",
        "tags": "linear-algebra,svd,pseudoinverse,moore-penrose"
    })
    # 18. Circulant matrix & DFT
    Q.append({
        "slug": "top01-math-18-circulant-dft-diagonal",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Mọi ma trận xoay vòng (Circulant Matrix) $\\mathbf{C} \\in \\mathbb{R}^{n \\times n}$ đều được chéo hóa bởi ma trận trực giao nào?",
        "options": [
            ("A", "Ma trận biến đổi Fourier rời rạc (DFT Matrix $\\mathbf{F}_n$)"),
            ("B", "Ma trận biến đổi Cosine rời rạc (DCT)"),
            ("C", "Ma trận Hadamard"),
            ("D", "Ma trận Givens")
        ],
        "correctAnswer": "A",
        "explanation": "C = F^* diag(F c) F, trong đó F là ma trận DFT. Đây là lý do phép nhân chập vòng (circular convolution) tương đương nhân từng phần tử trong miền tần số.",
        "tags": "linear-algebra,circulant-matrix,dft,fourier"
    })
    # 19. Spectral norm inequality
    Q.append({
        "slug": "top01-math-19-frobenius-spectral-bound",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Mối quan hệ chính xác giữa chuẩn phổ $\\|\\mathbf{A}\\|_2 = \\sigma_{\\max}$ và chuẩn Frobenius $\\|\\mathbf{A}\\|_F = \\sqrt{\\sum \\sigma_i^2}$ với ma trận hạng $r$ là:",
        "options": [
            ("A", "$$\\frac{1}{\\sqrt{r}} \\|\\mathbf{A}\\|_F \\le \\|\\mathbf{A}\\|_2 \\le \\|\\mathbf{A}\\|_F$$"),
            ("B", "$$\\|\\mathbf{A}\\|_F \\le \\|\\mathbf{A}\\|_2 \\le \\sqrt{r}\\|\\mathbf{A}\\|_F$$"),
            ("C", "$$\\|\\mathbf{A}\\|_2 = \\|\\mathbf{A}\\|_F$$"),
            ("D", "$$\\sigma_{\\max} \\ge \\|\\mathbf{A}\\|_F$$")
        ],
        "correctAnswer": "A",
        "explanation": "Vì sigma_1^2 <= sum_{i=1}^r sigma_i^2 <= r sigma_1^2, khai căn ta được ||A||_2 <= ||A||_F <= sqrt(r) ||A||_2.",
        "tags": "linear-algebra,matrix-norms,frobenius,spectral-norm"
    })
    # 20. Perron-Frobenius
    Q.append({
        "slug": "top01-math-20-perron-frobenius-pagerank",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Định lý Perron-Frobenius đối với ma trận vuông thực có các phần tử dương nghiêm ngặt $\\mathbf{A} > 0$ bảo đảm tính chất cốt lõi nào cho thuật toán PageRank?",
        "options": [
            ("A", "Tồn tại một giá trị riêng thực dương duy nhất $\\lambda_{\\max} = r > 0$ có độ lớn tuyệt đối lớn hơn tất cả các giá trị riêng khác, và vector riêng tương ứng có tất cả các tọa độ dương nghiêm ngặt."),
            ("B", "Tất cả các giá trị riêng của ma trận đều là số phức ảo."),
            ("C", "Ma trận luôn có định thức bằng 1."),
            ("D", "Bán kính phổ của ma trận luôn nhỏ hơn 0.")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Perron-Frobenius bảo đảm trị riêng trội là số thực dương, không suy biến và vector riêng dương duy nhất (sau khi chuẩn hóa thành phân phối xác suất dừng).",
        "tags": "linear-algebra,perron-frobenius,pagerank,markov-chain"
    })
    # 21. Polar Decomposition
    Q.append({
        "slug": "top01-math-21-polar-decomposition",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Phân rã cực (Polar Decomposition) của ma trận vuông $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ phân tích ma trận thành $\\mathbf{A} = \\mathbf{U}\\mathbf{P}$ trong đó:",
        "options": [
            ("A", "$\\mathbf{U}$ là ma trận trực giao (Orthogonal) và $\\mathbf{P}$ là ma trận đối xứng nửa xác định dương (Positive Semi-Definite)"),
            ("B", "$\\mathbf{U}$ là ma trận tam giác và $\\mathbf{P}$ là ma trận đường chéo"),
            ("C", "$\\mathbf{U}$ là ma trận hoán vị và $\\mathbf{P}$ là ma trận đối xứng"),
            ("D", "$\\mathbf{U}$ và $\\mathbf{P}$ đều là ma trận trực giao")
        ],
        "correctAnswer": "A",
        "explanation": "Tương tự như biểu diễn số phức z = e^{i theta} r, phân rã cực phân tích A = U P với U là phép quay/phản xạ trực giao và P = sqrt(A^T A) là phép co giãn theo các trục chính.",
        "tags": "linear-algebra,polar-decomposition,orthogonal"
    })
    # 22. Hessian curvature saddle point
    Q.append({
        "slug": "top01-math-22-hessian-saddle-point",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Tại điểm dừng $\\nabla f(\\mathbf{x}^*) = \\mathbf{0}$, nếu ma trận Hessian $\\mathbf{H} = \\nabla^2 f(\\mathbf{x}^*)$ có cả giá trị riêng dương và giá trị riêng âm, thì $\\mathbf{x}^*$ là:",
        "options": [
            ("A", "Điểm yên ngựa (Saddle point)"),
            ("B", "Điểm cực tiểu địa phương (Local minimum)"),
            ("C", "Điểm cực đại địa phương (Local maximum)"),
            ("D", "Điểm bất định không thể kết luận")
        ],
        "correctAnswer": "A",
        "explanation": "Dạng toàn phương Delta x^T H Delta x nhận cả giá trị dương (uốn cong lên) và giá trị âm (uốn cong xuống) tùy theo hướng di chuyển, đây là định nghĩa điểm yên ngựa.",
        "tags": "optimization,hessian,saddle-point,calculus"
    })
    # 23. Covariance matrix positive semi-definiteness
    Q.append({
        "slug": "top01-math-23-covariance-psd-proof",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Tại sao mọi ma trận hiệp phương sai $\\mathbf{\\Sigma} = \\mathbb{E}[(\\mathbf{X} - \\mathbf{\\mu})(\\mathbf{X} - \\mathbf{\\mu})^T]$ đều là ma trận nửa xác định dương (PSD)?",
        "options": [
            ("A", "Vì với mọi vector $\\mathbf{v}$, $\\mathbf{v}^T \\mathbf{\\Sigma} \\mathbf{v} = \\text{Var}(\\mathbf{v}^T \\mathbf{X}) \\ge 0$ do phương sai của biến ngẫu nhiên không bao giờ âm."),
            ("B", "Vì định thức của ma trận hiệp phương sai luôn bằng 1."),
            ("C", "Vì tất cả các phần tử của ma trận hiệp phương sai đều là số dương."),
            ("D", "Vì ma trận hiệp phương sai luôn có dạng tam giác.")
        ],
        "correctAnswer": "A",
        "explanation": "v^T Sigma v = E[v^T (X - mu)(X - mu)^T v] = E[(v^T (X - mu))^2] >= 0. Phương sai của biến vô hướng v^T X luôn >= 0.",
        "tags": "linear-algebra,covariance-matrix,psd,probability"
    })
    # 24. Sparse matrix CSR complexity
    Q.append({
        "slug": "top01-math-24-sparse-csr-complexity",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Trong định dạng ma trận thưa Compressed Sparse Row (CSR) với $N$ hàng, $M$ cột và $N_{nz}$ phần tử khác 0, phép nhân ma trận - vector (SpMV) $\\mathbf{A}\\mathbf{x}$ có độ phức tạp thời gian là:",
        "options": [
            ("A", "$$O(N_{nz})$$"),
            ("B", "$$O(N \\times M)$$"),
            ("C", "$$O(N^2)$$"),
            ("D", "$$O(N_{nz}^2)$$")
        ],
        "correctAnswer": "A",
        "explanation": "Định dạng CSR duyệt qua chính xác các phần tử khác không theo con trỏ hàng row_ptr và chỉ số cột col_indices, thực hiện đúng N_nz phép nhân và cộng.",
        "tags": "linear-algebra,sparse-matrix,csr,complexity"
    })
    # 25. Johnson-Lindenstrauss
    Q.append({
        "slug": "top01-math-25-johnson-lindenstrauss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Bổ đề Johnson-Lindenstrauss (JL Lemma) phát biểu rằng một tập gồm $N$ điểm trong không gian số chiều cao có thể được chiếu ngẫu nhiên tuyến tính xuống không gian $k$ chiều mà khoảng cách Euclid giữa mọi cặp điểm chỉ bị méo tối đa sai số $\\epsilon \\in (0, 1)$ khi số chiều $k$ thỏa mãn:",
        "options": [
            ("A", "$$k \\ge O\\left( \\frac{\\log N}{\\epsilon^2} \\right)$$"),
            ("B", "$$k \\ge O(N \\log N)$$"),
            ("C", "$$k \\ge O\\left( \\frac{N}{\\epsilon} \\right)$$"),
            ("D", "$$k \\ge O(\\sqrt{N})$$")
        ],
        "correctAnswer": "A",
        "explanation": "Bổ đề JL chứng minh số chiều k chỉ tăng theo log N, hoàn toàn độc lập với số chiều gốc D. Đây là cơ sở của nén dữ liệu ngẫu nhiên (Random Projections).",
        "tags": "linear-algebra,johnson-lindenstrauss,random-projection,dimensionality-reduction"
    })
    # 26. Dual norm
    Q.append({
        "slug": "top01-math-26-dual-norm-l1-linf",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Chuẩn đối ngẫu (Dual Norm) của chuẩn $L_1$ $\\|\\mathbf{x}\\|_1 = \\sum |x_i|$ là:",
        "options": [
            ("A", "Chuẩn cực đại $\\|\\mathbf{x}\\|_\\infty = \\max |x_i|$"),
            ("B", "Chuẩn Euclid $\\|\\mathbf{x}\\|_2$"),
            ("C", "Chuẩn hạt nhân Nuclear"),
            ("D", "Chính là chuẩn $L_1$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo định nghĩa ||z||_* = max_{||x||_1 <= 1} z^T x = max |z_i| = ||z||_infty. Chuẩn L2 tự đối ngẫu với chính nó.",
        "tags": "linear-algebra,dual-norm,convex-optimization"
    })
    # 27. Directional derivative
    Q.append({
        "slug": "top01-math-27-directional-derivative-gradient",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Cơ bản",
        "question": "Đạo hàm theo hướng của hàm khả vi $f(\\mathbf{x})$ theo vector đơn vị $\\mathbf{u}$ (\\|\\mathbf{u}\\|_2 = 1) đạt giá trị lớn nhất khi $\\mathbf{u}$ có hướng nào?",
        "options": [
            ("A", "Cùng hướng với vector gradient $\\nabla f(\\mathbf{x})$"),
            ("B", "Ngược hướng với vector gradient $-\\nabla f(\\mathbf{x})$"),
            ("C", "Trực giao với vector gradient"),
            ("D", "Hướng theo trục tọa độ lớn nhất")
        ],
        "correctAnswer": "A",
        "explanation": "D_u f(x) = u^T grad f(x) = ||grad f|| cos(theta). Cực đại khi cos(theta) = 1, tức u song song cùng hướng với gradient. Ngược lại, ngược hướng đem lại mức giảm nhanh nhất.",
        "tags": "calculus,directional-derivative,gradient-descent"
    })
    # 28. Householder matrix determinant
    Q.append({
        "slug": "top01-math-28-householder-reflector-properties",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Trung bình",
        "question": "Ma trận phản xạ Householder $\\mathbf{H} = \\mathbf{I} - 2\\mathbf{v}\\mathbf{v}^T$ (với $\\|\\mathbf{v}\\|_2 = 1$) có định thức $\\det(\\mathbf{H})$ bằng:",
        "options": [
            ("A", "$$-1$$"),
            ("B", "$$1$$"),
            ("C", "$$0$$"),
            ("D", "$$2$$")
        ],
        "correctAnswer": "A",
        "explanation": "H có n-1 trị riêng bằng 1 (cho các vector trực giao với v) và 1 trị riêng bằng -1 (vì H v = v - 2v = -v). Do đó det(H) = (-1)(1)^{n-1} = -1. Phép phản xạ đổi hướng không gian.",
        "tags": "linear-algebra,householder,determinant,eigenvalues"
    })
    # 29. Matrix exponential
    Q.append({
        "slug": "top01-math-29-matrix-exponential-trace",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Công thức Jacobi liên hệ giữa định thức của ma trận hàm mũ $e^{\\mathbf{A}}$ và vết của ma trận $\\mathbf{A}$ là:",
        "options": [
            ("A", "$$\\det(e^{\\mathbf{A}}) = e^{\\text{Tr}(\\mathbf{A})}$$"),
            ("B", "$$\\det(e^{\\mathbf{A}}) = \\text{Tr}(e^{\\mathbf{A}})$$"),
            ("C", "$$\\det(e^{\\mathbf{A}}) = e^{\\det(\\mathbf{A})}$$"),
            ("D", "$$\\det(e^{\\mathbf{A}}) = 1$$")
        ],
        "correctAnswer": "A",
        "explanation": "Nếu A có các trị riêng lambda_i thì e^A có các trị riêng e^{lambda_i}. Khi đó det(e^A) = prod e^{lambda_i} = e^{sum lambda_i} = e^{Tr(A)}.",
        "tags": "linear-algebra,matrix-exponential,jacobi-formula,trace"
    })
    # 30. Tucker vs CP decomposition
    Q.append({
        "slug": "top01-math-30-tensor-decomposition-cp-tucker",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận", "difficulty": "Nâng cao",
        "question": "Trong đại số tensor, sự khác biệt chính giữa phân rã CP (CANDECOMP/PARAFAC) và phân rã Tucker là gì?",
        "options": [
            ("A", "Phân rã CP biểu diễn tensor thành tổng các tensor hạng 1 (core tensor là đường chéo), trong khi phân rã Tucker có core tensor tổng quát cho phép tương tác chéo giữa các mode."),
            ("B", "CP chỉ áp dụng cho ma trận 2 chiều, Tucker áp dụng cho tensor 3 chiều."),
            ("C", "Tucker luôn có số lượng tham số ít hơn CP."),
            ("D", "CP yêu cầu tensor phải đối xứng.")
        ],
        "correctAnswer": "A",
        "explanation": "CP xấp xỉ tensor qua R thành phần hạng 1 (tương đương SVD mở rộng). Tucker là dạng tổng quát hóa của PCA đa chiều (Higher-Order SVD) với một core tensor đa chiều dày đặc.",
        "tags": "tensor-algebra,cp-decomposition,tucker,multilinear"
    })
    return Q


# =============================================================================
# TOPIC 2: XÁC SUẤT & THỐNG KÊ (30 CÂU)
# =============================================================================
def get_topic_02():
    Q = []
    # 1. Union bound
    Q.append({
        "slug": "top02-prob-01-union-bound-boole",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Bất đẳng thức Boole (Union Bound) cho một tập hợp các biến cố $A_1, A_2, \\dots, A_n$ khẳng định xác suất biến cố hợp $P\\left(\\bigcup_{i=1}^n A_i\\right)$ bị chặn trên bởi:",
        "options": [
            ("A", "$$\\sum_{i=1}^n P(A_i)$$"),
            ("B", "$$\\prod_{i=1}^n P(A_i)$$"),
            ("C", "$$\\max_i P(A_i)$$"),
            ("D", "$$1 - \\prod_{i=1}^n (1 - P(A_i))$$")
        ],
        "correctAnswer": "A",
        "explanation": "Union Bound: P(cup A_i) <= sum P(A_i). Bất đẳng thức luôn đúng không cần điều kiện độc lập, được dùng làm nền tảng chứng minh PAC-learning bound.",
        "tags": "probability,union-bound,boole-inequality"
    })
    # 2. Conjugate prior Beta-Binomial
    Q.append({
        "slug": "top02-prob-02-beta-binomial-conjugate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Cho mô hình tung đồng xu Bernoulli với xác suất ngửa $\\theta$. Nếu ta chọn tiên nghiệm là $\\text{Beta}(\\alpha, \\beta)$ và quan sát thấy $k$ lần ngửa trong $n$ lần tung, phân phối hậu nghiệm $P(\\theta | k, n)$ là:",
        "options": [
            ("A", "$$\\text{Beta}(\\alpha + k, \\beta + n - k)$$"),
            ("B", "$$\\text{Beta}(\\alpha + n, \\beta + k)$$"),
            ("C", "$$\\text{Binomial}(n, \\theta)$$"),
            ("D", "$$\\text{Gaussian}\\left(\\frac{k}{n}, \\frac{1}{n}\\right)$$")
        ],
        "correctAnswer": "A",
        "explanation": "P(theta | data) proportional to theta^{alpha - 1}(1-theta)^{beta - 1} * theta^k (1-theta)^{n - k} = theta^{(alpha + k) - 1} (1-theta)^{(beta + n - k) - 1}, chính là Beta(alpha + k, beta + n - k).",
        "tags": "probability,bayesian,conjugate-prior,beta-binomial"
    })
    # 3. CLT conditions
    Q.append({
        "slug": "top02-prob-03-central-limit-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Định lý Giới hạn Trung tâm (CLT) khẳng định rằng trung bình mẫu $\\bar{X}_n = \\frac{1}{n}\\sum_{i=1}^n X_i$ của $n$ biến ngẫu nhiên i.i.d có kỳ vọng $\\mu$ và phương sai hữu hạn $\\sigma^2$ sẽ hội tụ về phân phối nào khi $n \\to \\infty$?",
        "options": [
            ("A", "$$\\sqrt{n}(\\bar{X}_n - \\mu) \\xrightarrow{d} \\mathcal{N}(0, \\sigma^2)$$"),
            ("B", "$$\\bar{X}_n \\xrightarrow{d} \\text{Uniform}(0, 1)$$"),
            ("C", "$$\\bar{X}_n \\xrightarrow{d} \\text{Poisson}(\\mu)$$"),
            ("D", "$$n(\\bar{X}_n - \\mu) \\xrightarrow{d} \\mathcal{N}(0, \\sigma^2)$$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo CLT, biến chuẩn hóa (bar{X}_n - mu)/(sigma / sqrt{n}) hội tụ theo phân phối về Gauss chuẩn N(0, 1). Tương đương sqrt{n}(bar{X}_n - mu) -> N(0, sigma^2).",
        "tags": "probability,clt,central-limit-theorem,gaussian"
    })
    # 4. Jensen inequality
    Q.append({
        "slug": "top02-prob-04-jensen-inequality-convex",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Cho hàm số $g(x)$ là hàm lồi trên miền xác định. Bất đẳng thức Jensen khẳng định:",
        "options": [
            ("A", "$$g(\\mathbb{E}[X]) \\le \\mathbb{E}[g(X)]$$"),
            ("B", "$$g(\\mathbb{E}[X]) \\ge \\mathbb{E}[g(X)]$$"),
            ("C", "$$\\mathbb{E}[g(X)] = g(\\mathbb{E}[X])$$"),
            ("D", "$$g(\\mathbb{E}[X]) \\le 0$$")
        ],
        "correctAnswer": "A",
        "explanation": "Với hàm lồi g(x), giá trị của hàm tại kỳ vọng luôn nhỏ hơn hoặc bằng kỳ vọng của hàm g(E[X]) <= E[g(X)]. Áp dụng cho -log(x) suy ra chứng minh ELBO trong VAE và KL divergence >= 0.",
        "tags": "probability,jensen-inequality,convexity"
    })
    # 5. Fisher Information
    Q.append({
        "slug": "top02-prob-05-fisher-information-crlb",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Bất đẳng thức Cramér-Rao (CRLB) phát biểu rằng phương sai của mọi ước lượng không chệch $\\hat{\\theta}$ đối với tham số $\\theta$ bị chặn dưới bởi:",
        "options": [
            ("A", "$$\\text{Var}(\\hat{\\theta}) \\ge \\frac{1}{I(\\theta)}$$ với $I(\\theta)$ là Thông tin Fisher"),
            ("B", "$$\\text{Var}(\\hat{\\theta}) \\ge I(\\theta)$$"),
            ("C", "$$\\text{Var}(\\hat{\\theta}) \\le \\frac{1}{I(\\theta)}$$"),
            ("D", "$$\\text{Var}(\\hat{\\theta}) \\ge \\theta^2$$")
        ],
        "correctAnswer": "A",
        "explanation": "CRLB đặt ra giới hạn lý thuyết tối thiểu cho phương sai của ước lượng không chệch: Var(hat{theta}) >= 1 / I(theta). Ước lượng đạt dấu đẳng thức gọi là ước lượng hiệu quả (Efficient estimator).",
        "tags": "statistics,fisher-information,crlb,mle"
    })
    # 6. Bias-Variance decomposition
    Q.append({
        "slug": "top02-prob-06-bias-variance-tradeoff",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Khai triển sai số bình phương trung bình $\\mathbb{E}[(y - \\hat{f}(x))^2]$ của mô hình hồi quy với $y = f(x) + \\epsilon$ ($\\epsilon \\sim \\mathcal{N}(0, \\sigma^2)$) gồm 3 thành phần:",
        "options": [
            ("A", "$$\\text{Bias}(\\hat{f}(x))^2 + \\text{Var}(\\hat{f}(x)) + \\sigma^2$$ (Độ chệch bình phương + Phương sai + Nhiễu không thể khử)"),
            ("B", "$$\\text{Bias}(\\hat{f}(x)) + \\text{Var}(\\hat{f}(x))$$"),
            ("C", "$$\\text{Bias}^2 \\times \\text{Var} + \\sigma^2$$"),
            ("D", "$$\\text{Var}(\\hat{f}(x)) - \\text{Bias}(\\hat{f}(x))^2$$")
        ],
        "correctAnswer": "A",
        "explanation": "E[(y - hat{f})^2] = (f - E[hat{f}])^2 + E[(hat{f} - E[hat{f}])^2] + E[(y - f)^2] = Bias^2 + Variance + Irreducible Error sigma^2.",
        "tags": "machine-learning,bias-variance,generalization"
    })
    # 7. Data processing inequality
    Q.append({
        "slug": "top02-prob-07-data-processing-inequality",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Cho xích Markov $X \\to Y \\to Z$. Bất đẳng thức Xử lý Dữ liệu (Data Processing Inequality) khẳng định điều gì về thông tin tương hỗ?",
        "options": [
            ("A", "$$I(X; Y) \\ge I(X; Z)$$ (Quá trình xử lý qua $Y$ không thể làm tăng thông tin về $X$)"),
            ("B", "$$I(X; Z) \\ge I(X; Y)$$"),
            ("C", "$$I(X; Y) = I(X; Z)$$"),
            ("D", "$$I(X; Z) = I(X; Y) + I(Y; Z)$$")
        ],
        "correctAnswer": "A",
        "explanation": "DPI chứng minh rằng không có thuật toán xử lý nào trên Y có thể tạo thêm thông tin mới về X ngoài thông tin đã có trong Y.",
        "tags": "information-theory,mutual-information,data-processing-inequality"
    })
    # 8. JSD properties
    Q.append({
        "slug": "top02-prob-08-jensen-shannon-properties",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Độ phân kỳ Jensen-Shannon $D_{JS}(P \\parallel Q) = \\frac{1}{2} D_{KL}(P \\parallel M) + \\frac{1}{2} D_{KL}(Q \\parallel M)$ (với $M = \\frac{P + Q}{2}$) có ưu điểm gì vượt trội so với KL-Divergence?",
        "options": [
            ("A", "Có tính đối xứng $D_{JS}(P \\parallel Q) = D_{JS}(Q \\parallel P)$, bị chặn trong đoạn $[0, \\log 2]$, và căn bậc hai $\\sqrt{D_{JS}}$ là một metric khoảng cách chuẩn."),
            ("B", "Luôn bằng 0 với mọi phân phối."),
            ("C", "Không cần điều kiện phân phối xác suất phải chuẩn hóa."),
            ("D", "Có thể nhận giá trị âm.")
        ],
        "correctAnswer": "A",
        "explanation": "JSD khắc phục tính bất đối xứng và giá trị vô hạn của KL khi support không giao nhau. sqrt(JSD) thỏa mãn bất đẳng thức tam giác.",
        "tags": "information-theory,jensen-shannon,kl-divergence,metric"
    })
    # 9. Type I and Type II errors
    Q.append({
        "slug": "top02-prob-09-type-i-type-ii-errors",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Trong kiểm định giả thuyết thống kê giữa $H_0$ và $H_1$, sai lầm loại II (Type II Error, ký hiệu $\\beta$) là:",
        "options": [
            ("A", "Chấp nhận giả thuyết $H_0$ khi thực tế $H_0$ là SAI (Bỏ sót phát hiện)"),
            ("B", "Bác bỏ giả thuyết $H_0$ khi thực tế $H_0$ là ĐÚNG (Dương tính giả)"),
            ("C", "Bác bỏ cả hai giả thuyết"),
            ("D", "Xác suất thống kê kiểm định vượt quá 1")
        ],
        "correctAnswer": "A",
        "explanation": "Type I error (alpha): False Positive (bác bỏ H0 đúng). Type II error (beta): False Negative (chấp nhận H0 sai). Lực lượng kiểm định (Power) = 1 - beta.",
        "tags": "statistics,hypothesis-testing,type-i-error,type-ii-error"
    })
    # 10. p-value definition
    Q.append({
        "slug": "top02-prob-10-p-value-exact-meaning",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Định nghĩa chuẩn xác của giá trị $p$-value trong kiểm định giả thuyết là:",
        "options": [
            ("A", "Xác suất thu được một giá trị thống kê kiểm định cực đoan bằng hoặc hơn giá trị quan sát được, giả sử rằng giả thuyết không $H_0$ là ĐÚNG."),
            ("B", "Xác suất để giả thuyết không $H_0$ là đúng."),
            ("C", "Xác suất để giả thuyết đối $H_1$ là sai."),
            ("D", "Tỷ lệ mẫu quan sát bị nhiễu.")
        ],
        "correctAnswer": "A",
        "explanation": "p-value = P(T >= t_obs | H0). Nó KHÔNG phải là P(H0 | data) - đây là ngụy biện thường gặp của người học thống kê.",
        "tags": "statistics,p-value,hypothesis-testing"
    })
    # 11. FDR Benjamini-Hochberg
    Q.append({
        "slug": "top02-prob-11-fdr-benjamini-hochberg",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Khi kiểm định đồng thời $m$ giả thuyết, quy trình Benjamini-Hochberg kiểm soát tỷ lệ phát hiện sai (False Discovery Rate - FDR) bằng cách so sánh các p-value đã sắp xếp $p_{(1)} \\le p_{(2)} \\le \\dots \\le p_{(m)}$ với ngưỡng nào?",
        "options": [
            ("A", "$$p_{(i)} \\le \\frac{i}{m} \\alpha$$"),
            ("B", "$$p_{(i)} \\le \\frac{\\alpha}{m}$$ (hiệu chỉnh Bonferroni)"),
            ("C", "$$p_{(i)} \\le \\frac{\\alpha}{2^i}$$"),
            ("D", "$$p_{(i)} \\le \\alpha$$")
        ],
        "correctAnswer": "A",
        "explanation": "BH procedure tìm k lớn nhất sao cho p_{(k)} <= (k/m) alpha và bác bỏ k giả thuyết đầu tiên. Phương pháp này ít bảo thủ hơn Bonferroni (alpha / m).",
        "tags": "statistics,fdr,multiple-testing,benjamini-hochberg"
    })
    # 12. MCMC Metropolis-Hastings
    Q.append({
        "slug": "top02-prob-12-mcmc-acceptance-ratio",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Trong thuật toán Metropolis-Hastings để lấy mẫu phân phối $p(x)$ với phân phối đề xuất $q(x'|x)$, xác suất chấp nhận bước nhảy $\\alpha(x, x')$ là:",
        "options": [
            ("A", "$$\\alpha(x, x') = \\min\\left(1, \\frac{p(x') q(x | x')}{p(x) q(x' | x)}\\right)$$"),
            ("B", "$$\\alpha(x, x') = \\frac{p(x')}{p(x)}$$"),
            ("C", "$$\\alpha(x, x') = \\min(1, p(x'))$$"),
            ("D", "$$\\alpha(x, x') = 1 - \\frac{q(x'|x)}{q(x|x')}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Tỷ lệ alpha đảm bảo điều kiện cân bằng chi tiết p(x) T(x -> x') = p(x') T(x' -> x), bảo đảm p(x) là phân phối dừng duy nhất của xích Markov.",
        "tags": "mcmc,metropolis-hastings,sampling,bayesian"
    })
    # 13. EM Algorithm Jensen
    Q.append({
        "slug": "top02-prob-13-em-algorithm-jensen-bound",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Trong thuật toán Expectation-Maximization (EM), bước E (E-step) tối ưu hóa hàm mục tiêu nào bằng cách áp dụng bất đẳng thức Jensen?",
        "options": [
            ("A", "Tính kỳ vọng của log-likelihood đầy đủ theo phân phối hậu nghiệm của biến ẩn $Q(Z) = p(Z | X, \\theta^{(t)})$, làm cho hàm cận dưới $L(q, \\theta)$ chạm đúng log-likelihood $\\log p(X | \\theta^{(t)})$"),
            ("B", "Tối đa hóa trực tiếp hàm log p(X) qua Gradient Descent"),
            ("C", "Loại bỏ biến ẩn Z ra khỏi dữ liệu"),
            ("D", "Gán nhãn cứng cho các biến ẩn")
        ],
        "correctAnswer": "A",
        "explanation": "Bước E thiết lập q(Z) = p(Z|X, theta) làm triệt tiêu số hạng KL(q || p), đưa cận dưới ELBO tiếp xúc hoàn hảo với log-likelihood tại theta hiện tại.",
        "tags": "statistics,em-algorithm,latent-variables,gmm"
    })
    # 14. Markov inequality
    Q.append({
        "slug": "top02-prob-14-markov-chebyshev-inequality",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Bất đẳng thức Chebyshev $P(|X - \\mu| \\ge k\\sigma) \\le \\frac{1}{k^2}$ được suy ra trực tiếp từ bất đẳng thức Markov áp dụng cho biến ngẫu nhiên nào?",
        "options": [
            ("A", "$Y = (X - \\mu)^2$ với hằng số $a = k^2\\sigma^2$"),
            ("B", "$Y = |X - \\mu|$ với hằng số $a = k\\sigma$"),
            ("C", "$Y = e^{X}$"),
            ("D", "$Y = X^2$")
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức Markov P(Y >= a) <= E[Y]/a cho Y = (X - mu)^2 >= 0 và a = k^2 sigma^2 suy ra P((X - mu)^2 >= k^2 sigma^2) <= sigma^2 / (k^2 sigma^2) = 1/k^2.",
        "tags": "probability,chebyshev,markov-inequality"
    })
    # 15. Chi-square degrees of freedom
    Q.append({
        "slug": "top02-prob-15-chi-square-contingency-table",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Trong kiểm định Chi-bình phương về tính độc lập trên bảng ngẫu nhiên Contingency Table có $r$ hàng và $c$ cột, bậc tự do (Degrees of Freedom) bằng:",
        "options": [
            ("A", "$$(r - 1)(c - 1)$$"),
            ("B", "$$r \\times c - 1$$"),
            ("C", "$$r + c - 2$$"),
            ("D", "$$r \\times c$$")
        ],
        "correctAnswer": "A",
        "explanation": "Mỗi hàng có r-1 giá trị tự do (tổng hàng cố định), mỗi cột có c-1 giá trị tự do. Tổng số bậc tự do là (r - 1)(c - 1).",
        "tags": "statistics,chi-square,contingency-table,degrees-of-freedom"
    })
    # 16. Hoeffding inequality
    Q.append({
        "slug": "top02-prob-16-hoeffding-inequality-pac",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Cho $X_1, \\dots, X_n$ là các biến ngẫu nhiên i.i.d bị chặn trong đoạn $[a, b]$ có trung bình mẫu $\\bar{X}_n$. Bất đẳng thức Hoeffding phát biểu rằng $P(\\bar{X}_n - \\mathbb{E}[X] \\ge \\epsilon)$ bị chặn trên bởi:",
        "options": [
            ("A", "$$\\exp\\left(-\\frac{2n\\epsilon^2}{(b - a)^2}\\right)$$"),
            ("B", "$$\\frac{(b - a)^2}{n\\epsilon^2}$$"),
            ("C", "$$\\exp\\left(-\\frac{n\\epsilon}{b - a}\\right)$$"),
            ("D", "$$\\frac{1}{n\\epsilon}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức Hoeffding cung cấp chặn đuôi phân phối hàm mũ (exponential tail bound), là hòn đá tảng trong chứng minh lý thuyết học thống kê (PAC learning).",
        "tags": "probability,hoeffding,concentration-inequality,pac-learning"
    })
    # 17. Poisson distribution limit
    Q.append({
        "slug": "top02-prob-17-poisson-binomial-limit",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Phân phối Poisson $\\text{Pois}(\\lambda)$ là dạng giới hạn của phân phối Nhị thức $\\text{Binomial}(n, p)$ trong điều kiện nào?",
        "options": [
            ("A", "$$n \\to \\infty, p \\to 0$$ sao cho tích $np = \\lambda$ không đổi"),
            ("B", "$$n \\to \\infty, p \\to 1$$"),
            ("C", "$$n \\to 0, p \\to 0.5$$"),
            ("D", "$$n = 1$$")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Poisson (Luật số hiếm): Khi số phép thử n rất lớn và xác suất thành công p rất nhỏ sao cho np = lambda, Binomial(n, p) hội tụ về Poisson(lambda).",
        "tags": "probability,poisson,binomial,limit-theorem"
    })
    # 18. Conditional covariance formula
    Q.append({
        "slug": "top02-prob-18-law-of-total-variance",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Định lý Phương sai Toàn phần (Law of Total Variance) phát biểu quan hệ giữa phương sai và kỳ vọng có điều kiện là:",
        "options": [
            ("A", "$$\\text{Var}(Y) = \\mathbb{E}[\\text{Var}(Y|X)] + \\text{Var}(\\mathbb{E}[Y|X])$$"),
            ("B", "$$\\text{Var}(Y) = \\mathbb{E}[\\text{Var}(Y|X)] - \\text{Var}(\\mathbb{E}[Y|X])$$"),
            ("C", "$$\\text{Var}(Y) = \\text{Var}(\\mathbb{E}[Y|X])$$"),
            ("D", "$$\\text{Var}(Y) = \\mathbb{E}[Y^2] - \\mathbb{E}[X^2]$$")
        ],
        "correctAnswer": "A",
        "explanation": "Var(Y) = E[Var(Y|X)] (phương sai không giải thích được) + Var(E[Y|X]) (phương sai giải thích được bởi X). Đây là cơ sở của chỉ số R^2 trong hồi quy.",
        "tags": "probability,total-variance,conditional-expectation"
    })
    # 19. Multivariate Gaussian conditioning
    Q.append({
        "slug": "top02-prob-19-multivariate-gaussian-conditional",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Cho vector Gauss $\\begin{bmatrix} X_1 \\\\ X_2 \\end{bmatrix} \\sim \\mathcal{N}\\left(\\begin{bmatrix} \\mu_1 \\\\ \\mu_2 \\end{bmatrix}, \\begin{bmatrix} \\Sigma_{11} & \\Sigma_{12} \\\\ \\Sigma_{21} & \\Sigma_{22} \\end{bmatrix}\\right)$. Phân phối có điều kiện $X_1 | X_2 = x_2$ có kỳ vọng là:",
        "options": [
            ("A", "$$\\mu_1 + \\Sigma_{12} \\Sigma_{22}^{-1} (x_2 - \\mu_2)$$"),
            ("B", "$$\\mu_1 + \\Sigma_{21} (x_2 - \\mu_2)$$"),
            ("C", "$$\\mu_1 - \\Sigma_{12} \\Sigma_{11}^{-1} x_2$$"),
            ("D", "$$\\mu_1$$")
        ],
        "correctAnswer": "A",
        "explanation": "Kỳ vọng có điều kiện E[X1|X2=x2] = mu_1 + Sigma_{12} Sigma_{22}^-1 (x2 - mu_2) và phương sai là Schur complement: Sigma_{11} - Sigma_{12} Sigma_{22}^-1 Sigma_{21}. Đây là công thức của Gaussian Process Regression.",
        "tags": "probability,gaussian-process,multivariate-normal,conditioning"
    })
    # 20. Entropy of Gaussian
    Q.append({
        "slug": "top02-prob-20-differential-entropy-gaussian",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Entropy vi phân của biến ngẫu nhiên liên tục 1 chiều $X \\sim \\mathcal{N}(\\mu, \\sigma^2)$ bằng:",
        "options": [
            ("A", "$$\\frac{1}{2} \\ln(2\\pi e \\sigma^2)$$"),
            ("B", "$$\\ln(\\sigma)$$"),
            ("C", "$$\\frac{1}{2} \\ln(2\\pi \\sigma^2)$$"),
            ("D", "$$\\sigma^2$$")
        ],
        "correctAnswer": "A",
        "explanation": "h(X) = -int p(x) ln p(x) dx = 1/2 ln(2 pi sigma^2) + E[(X - mu)^2 / (2 sigma^2)] = 1/2 ln(2 pi sigma^2) + 1/2 = 1/2 ln(2 pi e sigma^2). Phân phối Gauss tối đa hóa entropy trong các phân phối cùng phương sai.",
        "tags": "information-theory,differential-entropy,gaussian"
    })
    # 21. Exponential distribution memoryless
    Q.append({
        "slug": "top02-prob-21-exponential-memoryless",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Tính chất không nhớ (Memoryless Property) của phân phối Mũ $X \\sim \\text{Exp}(\\lambda)$ phát biểu rằng với mọi $s, t > 0$:",
        "options": [
            ("A", "$$P(X > s + t \\mid X > s) = P(X > t)$$"),
            ("B", "$$P(X > s + t) = P(X > s) + P(X > t)$$"),
            ("C", "$$P(X < t \\mid X > s) = P(X < s)$$"),
            ("D", "$$\\mathbb{E}[X \\mid X > s] = s$$")
        ],
        "correctAnswer": "A",
        "explanation": "P(X > s + t | X > s) = e^{-lambda(s + t)} / e^{-lambda s} = e^{-lambda t} = P(X > t). Phân phối mũ là phân phối liên tục duy nhất có tính chất không nhớ.",
        "tags": "probability,exponential-distribution,memoryless"
    })
    # 22. Neyman-Pearson lemma
    Q.append({
        "slug": "top02-prob-22-neyman-pearson-lemma",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Bổ đề Neyman-Pearson khẳng định rằng đối với bài toán kiểm định hai giả thuyết đơn giản $H_0: \\theta = \\theta_0$ vs $H_1: \\theta = \\theta_1$, kiểm định mạnh nhất (Most Powerful Test) ở mức ý nghĩa $\\alpha$ là kiểm định dựa trên:",
        "options": [
            ("A", "Tỷ số hợp lý (Likelihood Ratio $\\Lambda(x) = \\frac{L(\\theta_1; x)}{L(\\theta_0; x)}$) vượt quá ngưỡng hằng số $k$"),
            ("B", "Khoảng cách Euclid giữa mẫu và trung bình"),
            ("C", "Số lượng mẫu lớn hơn 100"),
            ("D", "Độ chệch bình phương cực tiểu")
        ],
        "correctAnswer": "A",
        "explanation": "Bổ đề Neyman-Pearson chứng minh kiểm định tỷ số hợp lý (LRT) đạt lực lượng kiểm định 1 - beta lớn nhất trong mọi kiểm định có cùng mức ý nghĩa alpha.",
        "tags": "statistics,neyman-pearson,hypothesis-testing,likelihood-ratio"
    })
    # 23. Beta distribution mean
    Q.append({
        "slug": "top02-prob-23-beta-distribution-mean-variance",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Kỳ vọng của biến ngẫu nhiên tuân theo phân phối Beta $X \\sim \\text{Beta}(\\alpha, \\beta)$ bằng:",
        "options": [
            ("A", "$$\\frac{\\alpha}{\\alpha + \\beta}$$"),
            ("B", "$$\\frac{\\alpha}{\\beta}$$"),
            ("C", "$$\\frac{\\alpha + \\beta}{2}$$"),
            ("D", "$$\\frac{1}{\\alpha + \\beta}$$")
        ],
        "correctAnswer": "A",
        "explanation": "E[X] = int x p(x) dx = B(alpha + 1, beta) / B(alpha, beta) = alpha / (alpha + beta). Phân phối Beta thường dùng mô hình hóa xác suất thành công.",
        "tags": "probability,beta-distribution,expectation"
    })
    # 24. Law of Iterated Expectations
    Q.append({
        "slug": "top02-prob-24-law-iterated-expectations",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Định lý Kỳ vọng Lặp (Law of Iterated Expectations hay Tower Property) khẳng định:",
        "options": [
            ("A", "$$\\mathbb{E}[\\mathbb{E}[Y \\mid X]] = \\mathbb{E}[Y]$$"),
            ("B", "$$\\mathbb{E}[Y \\mid X] = \\mathbb{E}[Y]$$"),
            ("C", "$$\\mathbb{E}[XY] = \\mathbb{E}[X]\\mathbb{E}[Y]$$"),
            ("D", "$$\\mathbb{E}[Y \\mid X] = \\mathbb{E}[X \\mid Y]$$")
        ],
        "correctAnswer": "A",
        "explanation": "Kỳ vọng toàn phần của kỳ vọng có điều kiện bằng chính kỳ vọng không điều kiện E[E[Y|X]] = E[Y].",
        "tags": "probability,conditional-expectation,tower-property"
    })
    # 25. Dirichlet distribution
    Q.append({
        "slug": "top02-prob-25-dirichlet-multinomial-conjugate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Phân phối Dirichlet $\\text{Dir}(\\mathbf{\\alpha})$ là phân phối tiên nghiệm liên hợp (Conjugate Prior) cho phân phối nào trong mô hình chủ đề LDA (Latent Dirichlet Allocation)?",
        "options": [
            ("A", "Phân phối Đa thức (Multinomial / Categorical distribution)"),
            ("B", "Phân phối Gauss đa chiều"),
            ("C", "Phân phối Poisson"),
            ("D", "Phân phối Nhị thức âm")
        ],
        "correctAnswer": "A",
        "explanation": "Dirichlet là dạng tổng quát hóa của Beta cho K chiều nằm trên simplex sum p_k = 1. Là tiên nghiệm liên hợp tự nhiên cho Categorical / Multinomial.",
        "tags": "probability,dirichlet,multinomial,lda,bayesian"
    })
    # 26. Gamma distribution
    Q.append({
        "slug": "top02-prob-26-gamma-poisson-conjugate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Phân phối tiên nghiệm liên hợp cho tham số tỷ lệ $\\lambda$ của phân phối Poisson là phân phối nào?",
        "options": [
            ("A", "Phân phối Gamma"),
            ("B", "Phân phối Gauss"),
            ("C", "Phân phối Beta"),
            ("D", "Phân phối Cauchy")
        ],
        "correctAnswer": "A",
        "explanation": "Hàm hợp lý của Poisson tỷ lệ với lambda^{sum x} e^{-n lambda}. Tiên nghiệm Gamma(alpha, beta) proportional to lambda^{alpha - 1} e^{-beta lambda}, sinh ra hậu nghiệm Gamma(alpha + sum x, beta + n).",
        "tags": "probability,gamma-distribution,poisson,conjugate-prior"
    })
    # 27. Stationary distribution Markov
    Q.append({
        "slug": "top02-prob-27-markov-chain-stationary-distribution",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Phân phối dừng (Stationary Distribution) $\\mathbf{\\pi}$ của xích Markov với ma trận chuyển trạng thái $\\mathbf{P}$ thỏa mãn hệ phương trình:",
        "options": [
            ("A", "$$\\mathbf{\\pi}^T \\mathbf{P} = \\mathbf{\\pi}^T$$ và $\\sum \\pi_i = 1$"),
            ("B", "$$\\mathbf{P}\\mathbf{\\pi} = \\mathbf{0}$$"),
            ("C", "$$\\mathbf{\\pi}^T \\mathbf{P}^2 = \\mathbf{0}$$"),
            ("D", "$$\\mathbf{\\pi} = \\mathbf{P}\\mathbf{1}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Phân phối dừng không đổi sau bước chuyển: pi^T P = pi^T. Đây chính là vector riêng trái ứng với trị riêng lambda = 1 của ma trận ngẫu nhiên P.",
        "tags": "probability,markov-chain,stationary-distribution"
    })
    # 28. Sklar theorem copula
    Q.append({
        "slug": "top02-prob-28-sklar-copula-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Nâng cao",
        "question": "Định lý Sklar trong lý thuyết Copula khẳng định rằng mọi hàm phân phối tích lũy đồng thời $F(x_1, \\dots, x_d)$ đều có thể phân tích thành:",
        "options": [
            ("A", "$$F(x_1, \\dots, x_d) = C(F_1(x_1), \\dots, F_d(x_d))$$ với $C$ là một Copula duy nhất nối các hàm phân phối biên $F_i$"),
            ("B", "$$F(x_1, \\dots, x_d) = \\prod_{i=1}^d F_i(x_i)$$"),
            ("C", "$$F(x_1, \\dots, x_d) = \\sum_{i=1}^d F_i(x_i)$$"),
            ("D", "$$F(x_1, \\dots, x_d) = \\max_i F_i(x_i)$$")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Sklar cho phép tách cấu trúc phụ thuộc (Copula C) ra khỏi các phân phối biên F_i, mô hình hóa phụ thuộc phi tuyến trong dữ liệu đa chiều.",
        "tags": "probability,copula,sklar-theorem,dependence"
    })
    # 29. Brier score
    Q.append({
        "slug": "top02-prob-29-brier-score-calibration",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Cơ bản",
        "question": "Điểm số Brier (Brier Score) $\\text{BS} = \\frac{1}{N}\\sum_{t=1}^N (f_t - o_t)^2$ đánh giá chất lượng của dự đoán xác suất $f_t \\in [0, 1]$ đối với kết quả thực tế $o_t \\in \\{0, 1\\}$. Mô hình hoàn hảo đạt điểm Brier bằng:",
        "options": [
            ("A", "$$0$$"),
            ("B", "$$1$$"),
            ("C", "$$0.5$$"),
            ("D", "$$-1$$")
        ],
        "correctAnswer": "A",
        "explanation": "Brier Score là MSE giữa xác suất dự báo và nhãn nhị phân. Điểm càng thấp càng tốt, điểm 0 biểu thị độ chuẩn xác tuyệt đối và hiệu chỉnh hoàn hảo.",
        "tags": "statistics,brier-score,calibration,probabilistic-forecast"
    })
    # 30. Bonferroni inequality
    Q.append({
        "slug": "top02-prob-30-bonferroni-fwre",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê", "difficulty": "Trung bình",
        "question": "Hiệu chỉnh Bonferroni kiểm soát sai số loại I trên toàn bộ họ kiểm định (Family-Wise Error Rate - FWER) $\\le \\alpha$ cho $m$ kiểm định độc lập hoặc phụ thuộc bằng cách đặt ngưỡng ý nghĩa cho mỗi kiểm định đơn lẻ là:",
        "options": [
            ("A", "$$\\alpha_{\\text{single}} = \\frac{\\alpha}{m}$$"),
            ("B", "$$\\alpha_{\\text{single}} = \\alpha^m$$"),
            ("C", "$$\\alpha_{\\text{single}} = m \\alpha$$"),
            ("D", "$$\\alpha_{\\text{single}} = 1 - (1 - \\alpha)^m$$")
        ],
        "correctAnswer": "A",
        "explanation": "Theo Union Bound: FWER = P(cup {T_i sai}) <= sum P(T_i sai) = m * (alpha / m) = alpha. Phương pháp đảm bảo FWER <= alpha với mọi cấu trúc tương quan.",
        "tags": "statistics,bonferroni,fwer,multiple-testing"
    })
    return Q


# =============================================================================
# TOPIC 3: TỐI ƯU HÓA & ĐẠO ĐỨC AI (30 CÂU)
# =============================================================================
def get_topic_03():
    Q = []
    # 1. Epigraph
    Q.append({
        "slug": "top03-opt-01-convex-function-epigraph",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Một hàm số $f: \\mathbb{R}^n \\to \\mathbb{R}$ là hàm lồi (Convex Function) khi và chỉ khi epigraph $\\text{epi}(f) = \\{(\\mathbf{x}, t) \\in \\mathbb{R}^{n+1} : f(\\mathbf{x}) \\le t\\}$ là:",
        "options": [
            ("A", "Tập lồi (Convex Set) trong $\\mathbb{R}^{n+1}$"),
            ("B", "Tập mở"),
            ("C", "Tập compact (đóng và bị chặn)"),
            ("D", "Không gian vector con")
        ],
        "correctAnswer": "A",
        "explanation": "Định nghĩa cơ bản trong giải tích lồi: f là hàm lồi khi và chỉ khi miền trên đồ thị epi(f) là một tập lồi trong R^{n+1}.",
        "tags": "convex-optimization,epigraph,convex-set"
    })
    # 2. Strongly convex condition
    Q.append({
        "slug": "top03-opt-02-strongly-convex-quadratic-lower",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Hàm khả vi $f$ là $\\mu$-lồi mạnh ($\\mu$-Strongly Convex, $\\mu > 0$) khi và chỉ khi thỏa mãn bất đẳng thức chặn dưới bậc hai nào với mọi $\\mathbf{x}, \\mathbf{y}$?",
        "options": [
            ("A", "$$f(\\mathbf{y}) \\ge f(\\mathbf{x}) + \\nabla f(\\mathbf{x})^T(\\mathbf{y} - \\mathbf{x}) + \\frac{\\mu}{2}\\|\\mathbf{y} - \\mathbf{x}\\|^2$$"),
            ("B", "$$f(\\mathbf{y}) \\le f(\\mathbf{x}) + \\nabla f(\\mathbf{x})^T(\\mathbf{y} - \\mathbf{x}) + \\frac{\\mu}{2}\\|\\mathbf{y} - \\mathbf{x}\\|^2$$"),
            ("C", "$$\\|\\nabla f(\\mathbf{y}) - \\nabla f(\\mathbf{x})\\| \\le \\mu \\|\\mathbf{y} - \\mathbf{x}\\|$$"),
            ("D", "$$\\nabla^2 f(\\mathbf{x}) \\preceq \\mu \\mathbf{I}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Tính lồi mạnh đảm bảo hàm số uốn cong lên trên ít nhất bằng parabol (mu / 2) ||y - x||^2, đảm bảo cực tiểu duy nhất và Gradient Descent hội tụ tuyến tính.",
        "tags": "convex-optimization,strongly-convex,hessian"
    })
    # 3. Subgradient of L1 norm
    Q.append({
        "slug": "top03-opt-03-subgradient-abs-value",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Tập dưới đạo hàm (Subdifferential $\\partial f(x)$) của hàm giá trị tuyệt đối $f(x) = |x|$ tại điểm $x = 0$ là:",
        "options": [
            ("A", "Đoạn đóng $[-1, 1]$"),
            ("B", "Tập hợp rỗng $\\emptyset$ vì hàm không khả vi"),
            ("C", "Chỉ gồm điểm $0$"),
            ("D", "Điểm $1$")
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức subgradient: |y| >= |0| + g(y - 0) <=> |y| >= g y với mọi y. Điều này đúng khi và chỉ khi g in [-1, 1]. Do đó partial |0| = [-1, 1].",
        "tags": "convex-optimization,subgradient,non-smooth,lasso"
    })
    # 4. Nesterov acceleration rate
    Q.append({
        "slug": "top03-opt-04-nesterov-convergence-rate",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Phương pháp Gradient Tăng tốc Nesterov (NAG) đạt tốc độ hội tụ lý thuyết tối ưu cho hàm lồi trơn $L$-Lipschitz sau $k$ bước lặp là:",
        "options": [
            ("A", "$$O(1/k^2)$$ (vượt trội so với $O(1/k)$ của Gradient Descent thông thường)"),
            ("B", "$$O(1/k)$$"),
            ("C", "$$O(1/\\sqrt{k})$$"),
            ("D", "$$O(e^{-k^2})$$")
        ],
        "correctAnswer": "A",
        "explanation": "Nesterov (1983) chứng minh O(1/k^2) là cận dưới lý thuyết cho mọi thuật toán bậc một đối với hàm lồi trơn. NAG đạt chính xác cận tối ưu này.",
        "tags": "optimization,nesterov,momentum,convergence-rate"
    })
    # 5. AdamW decoupled weight decay
    Q.append({
        "slug": "top03-opt-05-adamw-decoupled-weight-decay",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Thuật toán **AdamW** (Loshchilov & Hutter, 2017) cải tiến Adam chuẩn bằng cách nào?",
        "options": [
            ("A", "Tách rời (Decouple) sự suy giảm trọng số Weight Decay ra khỏi gradient thích nghi, trừ trực tiếp $\\theta_{t+1} = \\theta_t - \\eta_t \\lambda \\theta_t - \\eta_t \\frac{m_t}{\\sqrt{v_t} + \\epsilon}$ thay vì cộng vào gradient $\\nabla f$."),
            ("B", "Thay thế hàm kích hoạt ReLU bằng GeLU."),
            ("C", "Loại bỏ hoàn toàn tham số mô-men bậc hai $v_t$."),
            ("D", "Nhân đôi learning rate sau mỗi epoch.")
        ],
        "correctAnswer": "A",
        "explanation": "Trong Adam chuẩn, L2 regularization làm tăng gradient đưa vào v_t, khiến trọng số có gradient lớn bị suy giảm ít hơn. AdamW tách rời decay trực tiếp giúp khôi phục hiệu quả L2 đúng nghĩa.",
        "tags": "optimization,adamw,weight-decay,regularization"
    })
    # 6. Newton-Raphson quadratic convergence
    Q.append({
        "slug": "top03-opt-06-newton-method-quadratic-convergence",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Phương pháp Newton $\\mathbf{x}_{k+1} = \\mathbf{x}_k - [\\nabla^2 f(\\mathbf{x}_k)]^{-1} \\nabla f(\\mathbf{x}_k)$ đạt tốc độ hội tụ bậc hai (Quadratic Convergence) gần điểm cực tiểu, nghĩa là sai số $e_{k+1}$ thỏa mãn:",
        "options": [
            ("A", "$$e_{k+1} \\le M e_k^2$$ (số chữ số chính xác tăng gấp đôi sau mỗi bước lặp)"),
            ("B", "$$e_{k+1} \\le c e_k$$ với $c < 1$"),
            ("C", "$$e_{k+1} \\le \\frac{e_k}{k}$$"),
            ("D", "$$e_{k+1} = 0$$ sau đúng 1 bước")
        ],
        "correctAnswer": "A",
        "explanation": "Phương pháp Newton sử dụng xấp xỉ Taylor bậc 2 chính xác. Trong lân cận cực tiểu, sai số giảm theo quy luật bình phương e_{k+1} <= M e_k^2.",
        "tags": "optimization,newton-method,quadratic-convergence,hessian"
    })
    # 7. L-BFGS two-loop recursion
    Q.append({
        "slug": "top03-opt-07-lbfgs-memory-complexity",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Thuật toán Quasi-Newton L-BFGS (Limited-memory BFGS) xấp xỉ tích $[\\mathbf{H}_k]^{-1} \\nabla f$ bằng kỹ thuật đệ quy hai vòng (Two-loop recursion) sử dụng bộ nhớ dung lượng bao nhiêu (với $m$ là số bước lặp lưu trữ, $n$ số chiều)?",
        "options": [
            ("A", "$$O(m \\cdot n)$$ (tuyến tính theo số chiều $n$, thay vì $O(n^2)$ của BFGS)"),
            ("B", "$$O(n^2)$$"),
            ("C", "$$O(n^3)$$"),
            ("D", "$$O(m^2)$$")
        ],
        "correctAnswer": "A",
        "explanation": "L-BFGS chỉ lưu trữ m cặp vector {s_k, y_k} gần nhất (m thường từ 5 đến 20), tránh lưu ma trận nghịch đảo Hessian n x n, giảm bộ nhớ về O(mn).",
        "tags": "optimization,lbfgs,quasi-newton,two-loop-recursion"
    })
    # 8. Proximal Operator Lasso
    Q.append({
        "slug": "top03-opt-08-proximal-soft-thresholding",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Toán tử tiệm cận (Proximal Operator) $\\text{prox}_{\\lambda \\|\\cdot\\|_1}(\\mathbf{v}) = \\arg\\min_\\mathbf{x} \\left( \\lambda \\|\\mathbf{x}\\|_1 + \\frac{1}{2}\\|\\mathbf{x} - \\mathbf{v}\\|^2 \\right)$ có dạng giải tích đóng là toán tử nào?",
        "options": [
            ("A", "Toán tử cắt mềm (Soft-Thresholding Operator) $\\text{sign}(v_i) \\max(0, |v_i| - \\lambda)$"),
            ("B", "Toán tử cắt cứng (Hard-Thresholding Operator) $v_i \\cdot \\mathbb{I}(|v_i| > \\lambda)$"),
            ("C", "$\\mathbf{v} / (1 + \\lambda)$"),
            ("D", "$\\text{clip}(\\mathbf{v}, -\\lambda, \\lambda)$")
        ],
        "correctAnswer": "A",
        "explanation": "Nghiệm của hàm mục tiêu tách biến 1/2 (x - v)^2 + lambda |x| cho ra toán tử S_lambda(v) = sign(v) max(0, |v| - lambda). Đây là bước cập nhật cốt lõi của thuật toán ISTA/FISTA.",
        "tags": "convex-optimization,proximal-gradient,soft-thresholding,ista"
    })
    # 9. Slater condition strong duality
    Q.append({
        "slug": "top03-opt-09-slater-condition-strong-duality",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Điều kiện Slater (Slater's Condition) đảm bảo đối ngẫu mạnh (Strong Duality: khoảng cách đối ngẫu bằng 0, $p^* = d^*$) trong quy hoạch lồi đòi hỏi:",
        "options": [
            ("A", "Tồn tại ít nhất một điểm khả thi ngặt $\\mathbf{x}$ thỏa mãn các ràng buộc bất đẳng thức $f_i(\\mathbf{x}) < 0$ với mọi $i = 1, \\dots, m$."),
            ("B", "Tất cả các hàm số phải khả vi vô hạn lần."),
            ("C", "Ma trận Hessian phải xác định âm."),
            ("D", "Số lượng biến phải bằng số lượng ràng buộc.")
        ],
        "correctAnswer": "A",
        "explanation": "Điều kiện Slater yêu cầu miền khả thi có điểm trong tương đối (relint). Khi bài toán lồi và thỏa Slater, strong duality được bảo đảm, giải bài toán đối ngẫu cho đúng nghiệm của bài toán gốc.",
        "tags": "convex-optimization,slater-condition,strong-duality,kkt"
    })
    # 10. ADMM consensus
    Q.append({
        "slug": "top03-opt-10-admm-framework",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Thuật toán **ADMM (Alternating Direction Method of Multipliers)** giải bài toán $\\min f(\\mathbf{x}) + g(\\mathbf{z})$ với ràng buộc $\\mathbf{A}\\mathbf{x} + \\mathbf{B}\\mathbf{z} = \\mathbf{c}$ bằng cách xen kẽ cập nhật:",
        "options": [
            ("A", "1. Cập nhật $\\mathbf{x}$, 2. Cập nhật $\\mathbf{z}$, 3. Cập nhật biến đối ngẫu $\\mathbf{u}$ (Lagrange multiplier)"),
            ("B", "Cập nhật đồng thời cả $\\mathbf{x}$ và $\\mathbf{z}$ bằng Gradient Descent"),
            ("C", "Giải bài toán đối ngẫu trước rồi mới giải bài toán gốc"),
            ("D", "Lượng tử hóa các biến về số nguyên")
        ],
        "correctAnswer": "A",
        "explanation": "ADMM kết hợp tính phân rã của dual ascent với tính ổn định của augmented Lagrangian. Cập nhật x = argmin L_rho(x, z, u), sau đó z = argmin L_rho(x, z, u), rồi cập nhật u += rho(Ax + Bz - c).",
        "tags": "optimization,admm,distributed-optimization,consensus"
    })
    # 11. Wolfe conditions
    Q.append({
        "slug": "top03-opt-11-wolfe-conditions-line-search",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Trong thuật toán dò đường (Line Search), Điều kiện Wolfe bao gồm hai điều kiện nào để bước nhảy $\\alpha$ được coi là hợp lý?",
        "options": [
            ("A", "Điều kiện giảm đủ Armijo ($f(\\mathbf{x} + \\alpha\\mathbf{p}) \\le f(\\mathbf{x}) + c_1 \\alpha \\nabla f^T\\mathbf{p}$) và Điều kiện độ cong Curvature ($\\nabla f(\\mathbf{x} + \\alpha\\mathbf{p})^T\\mathbf{p} \\ge c_2 \\nabla f^T\\mathbf{p}$)"),
            ("B", "Điều kiện bước nhảy phải là số nguyên"),
            ("C", "Điều kiện hàm số phải đạt cực tiểu toàn cục"),
            ("D", "Điều kiện gradient phải bằng 0")
        ],
        "correctAnswer": "A",
        "explanation": "Armijo đảm bảo hàm mục tiêu giảm một lượng tương xứng với bước nhảy. Curvature condition ngăn chặn bước nhảy quá ngắn khi độ dốc còn lớn.",
        "tags": "optimization,line-search,wolfe-conditions,armijo"
    })
    # 12. SVRG variance reduction
    Q.append({
        "slug": "top03-opt-12-svrg-variance-reduction",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Thuật toán **SVRG (Stochastic Variance Reduced Gradient)** khắc phục nhược điểm phương sai không đổi của SGD bằng kỹ thuật cốt lõi nào?",
        "options": [
            ("A", "Định kỳ tính gradient đầy đủ trên toàn bộ dataset $\\tilde{g} = \\frac{1}{n}\\sum \\nabla f_i(\\tilde{w})$ tại điểm snapshot $\\tilde{w}$, sau đó dùng biến đối ngẫu hiệu chỉnh gradient mẫu $v_t = \\nabla f_{i_t}(w_t) - \\nabla f_{i_t}(\\tilde{w}) + \\tilde{g}$"),
            ("B", "Tăng dần batch size theo hàm mũ"),
            ("C", "Giảm learning rate về 0 sau 1 epoch"),
            ("D", "Bỏ qua các mẫu có gradient lớn")
        ],
        "correctAnswer": "A",
        "explanation": "Kỹ thuật biến kiểm soát (Control Variate) triệt tiêu phương sai Var(v_t) -> 0 khi w_t, tilde{w} -> w^*, cho phép SVRG dùng learning rate không đổi và đạt tốc độ hội tụ tuyến tính.",
        "tags": "optimization,svrg,sgd,variance-reduction"
    })
    # 13. Polyak Lojasiewicz
    Q.append({
        "slug": "top03-opt-13-polyak-lojasiewicz-linear",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Chung kết Quốc tế",
        "question": "Điều kiện Polyak-Łojasiewicz (PL condition): $\\frac{1}{2}\\|\\nabla f(\\mathbf{x})\\|^2 \\ge \\mu (f(\\mathbf{x}) - f^*)$ có ý nghĩa quan trọng thế nào đối với các hàm số không lồi (như trong Deep Learning)?",
        "options": [
            ("A", "Bảo đảm Gradient Descent vẫn đạt tốc độ hội tụ tuyến tính (Linear Convergence) về cực tiểu toàn cục mà không đòi hỏi hàm số phải là hàm lồi."),
            ("B", "Bảo đảm hàm số chỉ có đúng một điểm dừng duy nhất."),
            ("C", "Ép hàm số thành hàm bậc hai."),
            ("D", "Đảm bảo ma trận Hessian luôn xác định dương.")
        ],
        "correctAnswer": "A",
        "explanation": "PL condition yếu hơn strong convexity rất nhiều. Mọi điểm dừng đều là điểm cực tiểu toàn cục. Nhiều kiến trúc overparameterized deep networks thỏa mãn PL cục bộ.",
        "tags": "optimization,pl-condition,non-convex,convergence"
    })
    # 14. Cosine Annealing with Warm Restarts
    Q.append({
        "slug": "top03-opt-14-sgdr-cosine-annealing",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Kỹ thuật **SGDR (Stochastic Gradient Descent with Warm Restarts)** định kỳ đặt lại learning rate về giá trị cao nhằm mục đích:",
        "options": [
            ("A", "Cung cấp động năng giúp mô hình thoát khỏi các cực tiểu cục bộ kém chất lượng hoặc các bẫy yên ngựa để tìm tới lòng chảo cực tiểu rộng và phẳng hơn (Flatter Minima)."),
            ("B", "Tăng tốc độ đọc dữ liệu từ ổ đĩa"),
            ("C", "Ngăn chặn hiện tượng tràn số FP16"),
            ("D", "Giảm dung lượng file checkpoint của mô hình")
        ],
        "correctAnswer": "A",
        "explanation": "Warm Restarts đẩy tham số nhảy ra khỏi cực tiểu hẹp (sharp minima) để hội tụ vào cực tiểu phẳng (flat minima) có khả năng tổng quát hóa tốt hơn.",
        "tags": "optimization,sgdr,cosine-annealing,learning-rate-scheduler"
    })
    # 15. Chouldechova impossibility theorem
    Q.append({
        "slug": "top03-opt-15-fairness-impossibility-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Định lý Bất khả thi trong Đạo đức Học máy (Chouldechova, 2017 & Kleinberg et al., 2016) phát biểu rằng nếu tỷ lệ cơ sở (Base Rate) giữa hai nhóm khác nhau ($P(Y=1|A) \\neq P(Y=1|B)$), thì một thuật toán AI không thể đồng thời thỏa mãn ba tiêu chuẩn công bằng nào?",
        "options": [
            ("A", "Sufficiency (Predictive Parity / Cân bằng giá trị dự báo), Separation (Equalized Odds / Cân bằng độ nhạy và đặc hiệu), và Independence (Demographic Parity)"),
            ("B", "Accuracy, Precision, Recall"),
            ("C", "Tốc độ chạy, Bộ nhớ, Độ chính xác"),
            ("D", "Công bằng cá nhân, Công bằng nhóm, Công bằng dữ liệu")
        ],
        "correctAnswer": "A",
        "explanation": "Định lý chứng minh toán học: Trừ khi phân phối nhãn gốc giữa 2 nhóm hoàn toàn bằng nhau, một mô hình phân loại không thể đồng thời vừa có cùng Calibration (Sufficiency) vừa có cùng False Positive/Negative Rates (Separation).",
        "tags": "ai-ethics,fairness,impossibility-theorem,chouldechova"
    })
    # 16. Gaussian Mechanism DP
    Q.append({
        "slug": "top03-opt-16-differential-privacy-gaussian-mechanism",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Cơ chế Gauss (Gaussian Mechanism) trong $(\\epsilon, \\delta)$-Differential Privacy thêm nhiễu $\\mathcal{N}(0, \\sigma^2 \\mathbf{I})$ vào kết quả truy vấn có độ nhạy $L_2$ $\\Delta_2 f$. Độ lệch chuẩn $\\sigma$ phải thỏa mãn điều kiện nào?",
        "options": [
            ("A", "$$\\sigma \\ge \\frac{\\Delta_2 f \\sqrt{2\\ln(1.25/\\delta)}}{\\epsilon}$$"),
            ("B", "$$\\sigma \\ge \\frac{\\Delta_2 f}{\\epsilon}$$"),
            ("C", "$$\\sigma \\ge \\epsilon \\cdot \\delta$$"),
            ("D", "$$\\sigma \\ge \\frac{\\epsilon}{\\sqrt{\\delta}}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Cơ chế Gauss cho phép nới lỏng sang (epsilon, delta)-DP bằng cách thêm nhiễu Gauss tỷ lệ với độ nhạy L2 chia cho epsilon nhân căn bậc hai log(1/delta).",
        "tags": "ai-ethics,differential-privacy,gaussian-mechanism"
    })
    # 17. Federated Learning FedAvg
    Q.append({
        "slug": "top03-opt-17-federated-learning-fedavg-client-drift",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Trong học liên kết (Federated Learning) với thuật toán **FedAvg**, hiện tượng Client Drift (độ lệch thiết bị) xảy ra khi nào và gây hậu quả gì?",
        "options": [
            ("A", "Xảy ra khi dữ liệu giữa các thiết bị không độc lập cùng phân phối (Non-IID data), khiến mô hình cục bộ của mỗi client tối ưu về các cực tiểu khác nhau, làm chậm hội tụ hoặc phân kỳ khi trung bình hóa ở máy chủ."),
            ("B", "Xảy ra khi mạng internet bị ngắt kết nối hoàn toàn"),
            ("C", "Xảy ra khi máy chủ có dung lượng RAM quá nhỏ"),
            ("D", "Xảy ra khi tất cả các client có dữ liệu giống hệt nhau")
        ],
        "correctAnswer": "A",
        "explanation": "Dữ liệu Non-IID khiến gradient của các client hướng về các mục tiêu cục bộ đối nghịch nhau. Khi tổng hợp trung bình, mô hình toàn cục bị lệch (Client Drift). Các thuật toán như FedProx, SCAFFOLD được tạo ra để khắc phục.",
        "tags": "federated-learning,fedavg,non-iid,client-drift"
    })
    # 18. SHAP Shapley efficiency
    Q.append({
        "slug": "top03-opt-18-shapley-values-axioms",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Giá trị Shapley (Shapley Values) trong lý thuyết trò chơi hợp tác và phương pháp SHAP là phương pháp duy nhất thỏa mãn đồng thời 4 tiên đề: Efficiency (Hiệu quả), Symmetry (Đối xứng), Dummy (Bù nhìn) và Additivity (Cộng tính). Tiên đề Efficiency phát biểu:",
        "options": [
            ("A", "Tổng giá trị đóng góp của tất cả các đặc trưng bằng đúng độ chênh lệch giữa dự đoán mô hình và kỳ vọng cơ sở: $\\sum_{i=1}^M \\phi_i = f(\\mathbf{x}) - \\mathbb{E}[f(\\mathbf{X})]$"),
            ("B", "Mọi đặc trưng đều có giá trị đóng góp bằng nhau"),
            ("C", "Giá trị đóng góp luôn nằm trong khoảng $[0, 1]$"),
            ("D", "Thời gian tính toán của thuật toán phải là $O(1)$")
        ],
        "correctAnswer": "A",
        "explanation": "Tiên đề hiệu quả bảo đảm tổng điểm đóng góp của các feature giải thích trọn vẹn 100% độ lệch của output so với baseline trung bình.",
        "tags": "explainable-ai,shap,shapley-values,xai"
    })
    # 19. FGSM adversarial attack
    Q.append({
        "slug": "top03-opt-19-fgsm-adversarial-attack",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Phương pháp tấn công đối kháng một bước **FGSM (Fast Gradient Sign Method)** tạo ảnh đối kháng $\\mathbf{x}_{\\text{adv}}$ từ ảnh gốc $\\mathbf{x}$ bằng công thức nào?",
        "options": [
            ("A", "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} + \\epsilon \\cdot \\text{sign}(\\nabla_\\mathbf{x} \\mathcal{L}(\\theta, \\mathbf{x}, y))$$"),
            ("B", "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} - \\epsilon \\cdot \\nabla_\\mathbf{x} \\mathcal{L}$$"),
            ("C", "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} + \\epsilon \\cdot \\mathbf{x}$$"),
            ("D", "$$\\mathbf{x}_{\\text{adv}} = \\text{sign}(\\mathbf{x})$$")
        ],
        "correctAnswer": "A",
        "explanation": "FGSM lấy bước nhảy theo dấu của gradient hàm mất mát để tối đa hóa hàm mất mát trong quả cầu chuẩn vô cùng ||x_adv - x||_infty <= epsilon.",
        "tags": "ai-safety,adversarial-attack,fgsm,robustness"
    })
    # 20. PGD multi-step attack
    Q.append({
        "slug": "top03-opt-20-pgd-adversarial-training",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Huấn luyện đối kháng bằng **PGD (Projected Gradient Descent)** được coi là tiêu chuẩn vàng về phòng thủ đối kháng vì bài toán tương đương với việc giải trò chơi Minimax nào?",
        "options": [
            ("A", "$$\\min_\\theta \\mathbb{E}_{(\\mathbf{x}, y)} \\left[ \\max_{\\|\\mathbf{\\delta}\\| \\le \\epsilon} \\mathcal{L}(\\theta, \\mathbf{x} + \\mathbf{\\delta}, y) \\right]$$"),
            ("B", "$$\\min_\\theta \\max_y \\mathcal{L}(\\theta, \\mathbf{x}, y)$$"),
            ("C", "$$\\max_\\theta \\min_\\mathbf{\\delta} \\mathcal{L}(\\theta, \\mathbf{x} + \\mathbf{\\delta}, y)$$"),
            ("D", "$$\\min_\\mathbf{\\delta} \\|\\mathbf{\\delta}\\|$$")
        ],
        "correctAnswer": "A",
        "explanation": "Vòng trong tìm nhiễu tối đa hóa mất mát (PGD attack), vòng ngoài cập nhật trọng số theta tối thiểu hóa mất mát xấu nhất đó (Adversarial Training của Madry et al.).",
        "tags": "ai-safety,adversarial-training,pgd,robustness,minimax"
    })
    # 21. LIME perturbation
    Q.append({
        "slug": "top03-opt-21-lime-surrogate-model",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Cơ bản",
        "question": "Phương pháp giải thích mô hình **LIME (Local Interpretable Model-agnostic Explanations)** xấp xỉ hành vi của mô hình hộp đen phức tạp bằng cách nào?",
        "options": [
            ("A", "Tạo các mẫu nhiễu xung quanh điểm dữ liệu cần giải thích, gán nhãn bằng mô hình hộp đen, rồi huấn luyện một mô hình tuyến tính đơn giản có trọng số theo khoảng cách lân cận."),
            ("B", "Dịch ngược toàn bộ mã nguồn của mạng nơ-ron sang cây quyết định toàn cục."),
            ("C", "Vẽ biểu đồ phân bố của tập dữ liệu huấn luyện."),
            ("D", "Đo thời gian chạy suy luận của mô hình.")
        ],
        "correctAnswer": "A",
        "explanation": "LIME xây dựng mô hình giải thích cục bộ g(x) (như hồi quy tuyến tính) xấp xỉ f(x) trong lân cận điểm quan tâm qua hàm khoảng cách nhân pi_x(z).",
        "tags": "explainable-ai,lime,interpretability,xai"
    })
    # 22. OneCycleLR Super-convergence
    Q.append({
        "slug": "top03-opt-22-onecycle-superconvergence",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Lịch trình học **1cycle Policy** (Leslie Smith) kết hợp biến thiên learning rate và momentum như thế nào để đạt hiện tượng Siêu hội tụ (Super-Convergence)?",
        "options": [
            ("A", "Learning rate tăng dần lên cực đại rồi giảm mạnh; trong khi Momentum biến thiên ngược pha (giảm khi LR tăng, tăng khi LR giảm)."),
            ("B", "Cả Learning rate và Momentum đều tăng liên tục từ đầu đến cuối."),
            ("C", "Learning rate giảm đơn điệu theo hàm bậc nhất."),
            ("D", "Learning rate luôn cố định ở giá trị cực đại.")
        ],
        "correctAnswer": "A",
        "explanation": "Khi LR cao, momentum thấp giúp tránh bùng nổ gradient và cho phép mô hình duyệt nhanh qua các vùng phẳng; khi LR giảm ở cuối, momentum cao giúp mô hình ổn định vào đáy cực tiểu.",
        "tags": "optimization,onecycle,learning-rate-scheduler,momentum"
    })
    # 23. Impossibility of Fairness Compass
    Q.append({
        "slug": "top03-opt-23-compas-recidivism-audit",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Vụ việc nổi tiếng về hệ thống AI COMPAS dự đoán nguy cơ tái phạm tội (ProPublica, 2016) bộc lộ sự xung đột đạo đức giữa hai tiêu chuẩn công bằng:",
        "options": [
            ("A", "Mô hình được hiệu chỉnh tốt (Calibration / Predictive Parity giống nhau giữa các chủng tộc), nhưng có tỷ lệ Dương tính giả (False Positive Rate) đối với nhóm da đen cao gần gấp đôi nhóm da trắng."),
            ("B", "Mô hình có độ chính xác 100% trên mọi nhóm chủng tộc."),
            ("C", "Mô hình từ chối đưa ra dự đoán cho nhóm thiểu số."),
            ("D", "Mô hình hoàn toàn ngẫu nhiên.")
        ],
        "correctAnswer": "A",
        "explanation": "COMPAS thỏa mãn Calibration (nếu điểm là 7 thì xác suất tái phạm ở 2 nhóm bằng nhau), nhưng vi phạm Equalized Odds do tỷ lệ FPR nhóm người da đen cao hơn hẳn, minh chứng cho định lý bất khả thi của Chouldechova.",
        "tags": "ai-ethics,compas,fairness,predictive-parity,fpr"
    })
    # 24. DPO vs RLHF
    Q.append({
        "slug": "top03-opt-24-dpo-implicit-reward-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Thuật toán **DPO (Direct Preference Optimization)** (Rafailov et al., 2023) huấn luyện căn chỉnh mô hình ngôn ngữ lớn theo dữ liệu sở thích $(x, y_w, y_l)$ mà không cần huấn luyện mô hình Reward Model riêng biệt nhờ đồng nhất thức:",
        "options": [
            ("A", "Biểu diễn hàm thưởng tối ưu $r^*(x, y) = \\beta \\log \\frac{\\pi_\\theta(y|x)}{\\pi_{\\text{ref}}(y|x)} + \\beta \\log Z(x)$ và thế trực tiếp vào mô hình Bradley-Terry."),
            ("B", "Thay thế hàm mất mát Cross-Entropy bằng MSE."),
            ("C", "Sử dụng mạng nơ-ron đối kháng GAN."),
            ("D", "Đoạn tuyệt hoàn toàn với mô hình tham chiếu.")
        ],
        "correctAnswer": "A",
        "explanation": "DPO chứng minh hàm thưởng tối ưu có thể biểu diễn qua log-ratio của chính sách hiện tại và chính sách tham chiếu, biến bài toán RL thành bài toán phân loại nhị phân đơn giản và ổn định.",
        "tags": "rlhf,dpo,alignment,llm,bradley-terry"
    })
    # 25. Constitutional AI
    Q.append({
        "slug": "top03-opt-25-constitutional-ai-critique-revision",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Phương pháp **Constitutional AI (RLAIF)** của Anthropic thay thế phản hồi của con người (Human Feedback) bằng quy trình tự phản biện hai bước nào dựa trên một tập hợp các nguyên tắc đạo đức (Constitution)?",
        "options": [
            ("A", "Bước Phê bình (Critique) chỉ ra vi phạm nguyên tắc và Bước Chỉnh sửa (Revision) viết lại câu trả lời an toàn hơn."),
            ("B", "Bước Xóa dữ liệu và Bước Huấn luyện lại từ đầu."),
            ("C", "Bước Thêm nhiễu và Bước Khử nhiễu."),
            ("D", "Bước Dịch sang tiếng Anh và Bước Dịch lại.")
        ],
        "correctAnswer": "A",
        "explanation": "Constitutional AI sử dụng chính mô hình AI tự đánh giá (Critique) theo bộ nguyên tắc hiến pháp và sửa chữa (Revision) câu trả lời của mình, tạo dữ liệu căn chỉnh an toàn có thể mở rộng (RLAIF).",
        "tags": "ai-ethics,constitutional-ai,rlaif,ai-safety,alignment"
    })
    # 26. Watermarking LLM
    Q.append({
        "slug": "top03-opt-26-llm-watermarking-green-list",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Phương pháp thủy vân văn bản cho LLM (Kirchenbauer et al., 2023) hoạt động bằng cách:",
        "options": [
            ("A", "Dùng hàm băm bí mật của token trước đó để chia từ vựng thành danh sách Xanh (Green list) và Đỏ (Red list), sau đó cộng độ lệch $\\delta > 0$ vào logit của các token trong danh sách Xanh."),
            ("B", "Chèn các ký tự Unicode vô hình vào cuối mỗi câu."),
            ("C", "Chèn tên tác giả vào văn bản."),
            ("D", "Thay đổi phông chữ khi hiển thị.")
        ],
        "correctAnswer": "A",
        "explanation": "Khi sinh từ, mô hình ưu tiên chọn token trong Green list. Trình phát hiện thủy vân dùng thống kê z-test để kiểm tra xem tỷ lệ token thuộc Green list có cao bất thường so với văn bản con người viết hay không.",
        "tags": "ai-ethics,watermarking,llm-safety,detection"
    })
    # 27. Differential Privacy Composition
    Q.append({
        "slug": "top03-opt-27-dp-composition-theorems",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Theo Định lý Hợp thành Cơ bản (Basic Composition Theorem) của Differential Privacy, nếu ta chạy liên tiếp $k$ thuật toán, mỗi thuật toán đạt $\\epsilon$-DP độc lập, thì hệ thống tổng thể đạt mức bảo mật riêng tư nào?",
        "options": [
            ("A", "$$k \\cdot \\epsilon$$\\text{-DP}"),
            ("B", "$$\\epsilon$$\\text{-DP}"),
            ("C", "$$\\epsilon^k$$\\text{-DP}"),
            ("D", "$$\\frac{\\epsilon}{k}$$\\text{-DP}")
        ],
        "correctAnswer": "A",
        "explanation": "Basic composition cộng tuyến tính ngân sách riêng tư: sum epsilon_i = k epsilon. Định lý Advanced Composition có thể thu hẹp mức suy giảm về O(sqrt{k} epsilon) với thêm một epsilon_0 nhỏ.",
        "tags": "ai-ethics,differential-privacy,composition-theorem"
    })
    # 28. Gradient clipping by norm
    Q.append({
        "slug": "top03-opt-28-gradient-clipping-norm-formula",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Cơ bản",
        "question": "Trong tối ưu hóa mô hình ngôn ngữ và DP-SGD, phép cắt gradient theo chuẩn (Gradient Clipping by Global Norm) với ngưỡng $C$ biến đổi vector gradient $\\mathbf{g}$ theo công thức:",
        "options": [
            ("A", "$$\\mathbf{g} \\leftarrow \\mathbf{g} \\cdot \\min\\left(1, \\frac{C}{\\|\\mathbf{g}\\|_2}\\right)$$"),
            ("B", "$$\\mathbf{g} \\leftarrow \\text{clip}(\\mathbf{g}, -C, C)$$"),
            ("C", "$$\\mathbf{g} \\leftarrow \\mathbf{g} / C$$"),
            ("D", "$$\\mathbf{g} \\leftarrow C \\cdot \\frac{\\mathbf{g}}{\\|\\mathbf{g}\\|_2}$$")
        ],
        "correctAnswer": "A",
        "explanation": "Nếu ||g||_2 <= C, gradient giữ nguyên. Nếu ||g||_2 > C, gradient được co lại theo cùng hướng với độ dài đúng bằng C, bảo toàn góc và hướng đi của gradient.",
        "tags": "optimization,gradient-clipping,dp-sgd,deep-learning"
    })
    # 29. Disparate Impact 80 percent rule
    Q.append({
        "slug": "top03-opt-29-disparate-impact-four-fifths-rule",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Trung bình",
        "question": "Quy tắc Bốn phần năm (Four-Fifths Rule hay 80% Rule) của Ủy ban Cơ hội Việc làm Bình đẳng Mỹ (EEOC) xác định một hệ thống AI tuyển dụng có hành vi Phân biệt Tác động (Disparate Impact) bất hợp pháp khi:",
        "options": [
            ("A", "Tỷ lệ trúng tuyển của nhóm thiểu số nhỏ hơn $80\\%$ (tức $< 4/5$) so với tỷ lệ trúng tuyển của nhóm có tỷ lệ cao nhất."),
            ("B", "Tỷ lệ trúng tuyển của nhóm thiểu số dưới $50\\%$."),
            ("C", "Mô hình sai trên $20\\%$ số mẫu."),
            ("D", "Tập dữ liệu huấn luyện có trên $80\\%$ là nam giới.")
        ],
        "correctAnswer": "A",
        "explanation": "Disparate Impact Ratio = Selection Rate (Nhóm được bảo vệ) / Selection Rate (Nhóm đối chứng). Nếu tỷ lệ này < 0.8 (80%), hệ thống bị coi là có bằng chứng ban đầu về phân biệt đối xử.",
        "tags": "ai-ethics,disparate-impact,four-fifths-rule,legal-compliance"
    })
    # 30. Model collapse in synthetic data
    Q.append({
        "slug": "top03-opt-30-model-collapse-synthetic-training",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI", "difficulty": "Nâng cao",
        "question": "Hiện tượng Sụp đổ Mô hình (Model Collapse, Shumailov et al., 2024) xảy ra khi các thế hệ mô hình ngôn ngữ lớn được huấn luyện lặp đi lặp lại trên dữ liệu do chính AI tạo ra (Synthetic Data) có biểu hiện đặc trưng là:",
        "options": [
            ("A", "Phần đuôi của phân phối dữ liệu (các sự kiện hiếm, kiến thức ít gặp) dần biến mất hoàn toàn, phương sai của mô hình sụp giảm và các thế hệ sau chỉ sinh ra các văn bản lặp lại vô nghĩa."),
            ("B", "Mô hình trở nên thông minh vượt bậc."),
            ("C", "Tốc độ huấn luyện của mô hình tăng gấp 10 lần."),
            ("D", "Mô hình tự động học được mọi ngôn ngữ trên thế giới.")
        ],
        "correctAnswer": "A",
        "explanation": "Dữ liệu sinh ra bởi mô hình mang sai số thống kê. Qua nhiều thế hệ huấn luyện lặp vòng, sai số tích lũy làm suy thoái thông tin, triệt tiêu các mẫu ở đuôi phân phối (Late-stage model collapse).",
        "tags": "ai-ethics,model-collapse,synthetic-data,ai-safety"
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

write_file(Path("topic_01_math.py"), "TOPIC_01_QUESTIONS", get_topic_01())
write_file(Path("topic_02_prob.py"), "TOPIC_02_QUESTIONS", get_topic_02())
write_file(Path("topic_03_opt_ethics.py"), "TOPIC_03_QUESTIONS", get_topic_03())
print("Topics 1 to 3 completed.")
