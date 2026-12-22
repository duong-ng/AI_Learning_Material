# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_01_math
Contains 30 verified questions with LaTeX math.
"""

TOPIC_01_QUESTIONS = [
    {
        "slug": "top01-math-01-holder-minkowski",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Cho $\\mathbf{x}, \\mathbf{y} \\in \\mathbb{R}^n$ và các số thực $p, q > 1$ thỏa mãn $\\frac{1}{p} + \\frac{1}{q} = 1$. Bất đẳng thức Hölder chặn trên tích vô hướng $|\\mathbf{x}^T \\mathbf{y}|$ bởi biểu thức nào?",
        "options": [
            [
                "A",
                "$\\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$"
            ],
            [
                "B",
                "$\\|\\mathbf{x}\\|_2 \\|\\mathbf{y}\\|_2$"
            ],
            [
                "C",
                "$\\frac{1}{p}\\|\\mathbf{x}\\|_p^p + \\frac{1}{q}\\|\\mathbf{y}\\|_q^q$"
            ],
            [
                "D",
                "$\\|\\mathbf{x} + \\mathbf{y}\\|_p$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo bất đẳng thức Hölder: $|\\mathbf{x}^T \\mathbf{y}| \\le \\sum |x_i y_i| \\le \\|\\mathbf{x}\\|_p \\|\\mathbf{y}\\|_q$. Khi $p = q = 2$, đây là bất đẳng thức Cauchy-Schwarz.",
        "tags": "linear-algebra,vector-norms,holder-inequality"
    },
    {
        "slug": "top01-math-02-nuclear-norm-low-rank",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Chuẩn vết (Nuclear norm) $\\|\\mathbf{A}\\|_* = \\sum \\sigma_i(\\mathbf{A})$ trong bài toán khôi phục ma trận thưa và Matrix Completion đóng vai trò toán học gì?",
        "options": [
            [
                "A",
                "Là bao lồi (convex envelope) của hàm hạng $\\text{rank}(\\mathbf{A})$ trên quả cầu đơn vị chuẩn phổ, đóng vai trò như chuẩn $L_1$ thúc đẩy ma trận hạng thấp."
            ],
            [
                "B",
                "Tương đương với việc cực tiểu hóa chuẩn Frobenius của ma trận."
            ],
            [
                "C",
                "Đảm bảo ma trận luôn là ma trận trực giao."
            ],
            [
                "D",
                "Loại bỏ hoàn toàn các phần tử trên đường chéo chính."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Chuẩn Nuclear là bao lồi chặt nhất của hàm rank(A), biến bài toán tối ưu NP-khó thành bài toán tối ưu lồi giải được qua Singular Value Thresholding.",
        "tags": "linear-algebra,nuclear-norm,low-rank,svd"
    },
    {
        "slug": "top01-math-03-sylvester-criterion",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Theo Tiêu chuẩn Sylvester, một ma trận thực đối xứng $\\mathbf{A}$ xác định dương khi và chỉ khi:",
        "options": [
            [
                "A",
                "Tất cả các định thức con chính dẫn đầu $\\det(\\mathbf{A}_k) > 0$ với mọi $k = 1, \\dots, n$."
            ],
            [
                "B",
                "Chỉ cần $\\det(\\mathbf{A}) > 0$ và $\\text{Tr}(\\mathbf{A}) > 0$."
            ],
            [
                "C",
                "Tất cả các phần tử trên đường chéo chính dương."
            ],
            [
                "D",
                "$\\det(\\mathbf{A}) \\neq 0$."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Sylvester phát biểu ma trận đối xứng thực A dương khi và chỉ khi tất cả n định thức con chính góc trên bên trái đều dương nghiêm ngặt.",
        "tags": "linear-algebra,positive-definite,sylvester-criterion"
    },
    {
        "slug": "top01-math-04-sherman-morrison",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Công thức Sherman-Morrison tính nghịch đảo khi cập nhật hạng 1 $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)^{-1}$ với $1 + \\mathbf{v}^T \\mathbf{A}^{-1} \\mathbf{u} \\neq 0$ là:",
        "options": [
            [
                "A",
                "$$\\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"
            ],
            [
                "B",
                "$$\\mathbf{A}^{-1} + \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 - \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}$$"
            ],
            [
                "C",
                "$$\\mathbf{A}^{-1} - \\mathbf{u}\\mathbf{v}^T$$"
            ],
            [
                "D",
                "$$\\frac{\\mathbf{A}^{-1}}{1 + \\mathbf{u}^T\\mathbf{v}}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Nhân kiểm tra trực tiếp cho thấy $(\\mathbf{A} + \\mathbf{u}\\mathbf{v}^T)(\\mathbf{A}^{-1} - \\frac{\\mathbf{A}^{-1}\\mathbf{u}\\mathbf{v}^T\\mathbf{A}^{-1}}{1 + \\mathbf{v}^T\\mathbf{A}^{-1}\\mathbf{u}}) = \\mathbf{I}$. Giảm độ phức tạp từ O(n^3) về O(n^2).",
        "tags": "linear-algebra,sherman-morrison,matrix-inversion"
    },
    {
        "slug": "top01-math-05-rayleigh-quotient",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Cho ma trận đối xứng thực $\\mathbf{A}$ có các giá trị riêng $\\lambda_1 \\ge \\dots \\ge \\lambda_n$. Thương số Rayleigh $R_{\\mathbf{A}}(\\mathbf{x}) = \\frac{\\mathbf{x}^T\\mathbf{A}\\mathbf{x}}{\\mathbf{x}^T\\mathbf{x}}$ đạt giá trị lớn nhất và nhỏ nhất là:",
        "options": [
            [
                "A",
                "$\\max = \\lambda_1$ và $\\min = \\lambda_n$"
            ],
            [
                "B",
                "$\\max = \\text{Tr}(\\mathbf{A})$ và $\\min = \\det(\\mathbf{A})$"
            ],
            [
                "C",
                "$\\max = \\|\\mathbf{A}\\|_F$ và $\\min = 0$"
            ],
            [
                "D",
                "$\\max = 1$ và $\\min = -1$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phân rã trực giao A = Q Lambda Q^T cho thấy R_A(x) là tổ hợp lồi của các trị riêng, nên bị chặn trong đoạn [lambda_n, lambda_1].",
        "tags": "linear-algebra,rayleigh-quotient,eigenvalues"
    },
    {
        "slug": "top01-math-06-kronecker-eigenvalues",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Nếu $\\mathbf{A}$ có trị riêng $\\lambda_i$ và $\\mathbf{B}$ có trị riêng $\\mu_j$, thì các trị riêng của tích Kronecker $\\mathbf{A} \\otimes \\mathbf{B}$ là:",
        "options": [
            [
                "A",
                "Các tích $\\lambda_i \\mu_j$ với mọi cặp $(i, j)$"
            ],
            [
                "B",
                "Các tổng $\\lambda_i + \\mu_j$"
            ],
            [
                "C",
                "Tập hợp $\\{\\lambda_i\\} \\cup \\{\\mu_j\\}$"
            ],
            [
                "D",
                "Các thương $\\lambda_i / \\mu_j$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Xét (A otimes B)(u_i otimes v_j) = (A u_i) otimes (B v_j) = (lambda_i u_i) otimes (mu_j v_j) = (lambda_i mu_j)(u_i otimes v_j).",
        "tags": "linear-algebra,kronecker-product,eigenvalues"
    },
    {
        "slug": "top01-math-07-gerschgorin-circle",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Theo Định lý Vành đai Gerschgorin, mọi trị riêng của $\\mathbf{A}$ đều nằm trong hợp các hình tròn tâm $a_{ii}$ bán kính $R_i$ bằng:",
        "options": [
            [
                "A",
                "$$R_i = \\sum_{j \\neq i} |a_{ij}|$$ (tổng độ lớn phần tử ngoài đường chéo trên hàng $i$)"
            ],
            [
                "B",
                "$$R_i = \\sum_{j=1}^n |a_{ij}|$$"
            ],
            [
                "C",
                "$$R_i = \\max_{j \\neq i} |a_{ij}|$$"
            ],
            [
                "D",
                "$$R_i = \\sqrt{\\sum_{j \\neq i} a_{ij}^2}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phương trình hàng cho vector riêng tại tọa độ cực đại |x_i| chứng minh |lambda - a_{ii}| <= sum_{j != i} |a_{ij}| = R_i.",
        "tags": "linear-algebra,gerschgorin,eigenvalues"
    },
    {
        "slug": "top01-math-08-log-det-derivative",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Đạo hàm ma trận $\\nabla_{\\mathbf{X}} \\log\\det(\\mathbf{X})$ với $\\mathbf{X} \\succ 0$ đối xứng bằng:",
        "options": [
            [
                "A",
                "$\\mathbf{X}^{-1}$"
            ],
            [
                "B",
                "$\\det(\\mathbf{X}) \\mathbf{X}^{-1}$"
            ],
            [
                "C",
                "$\\frac{1}{\\det(\\mathbf{X})}\\mathbf{I}$"
            ],
            [
                "D",
                "$-\\mathbf{X}^{-2}$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo công thức Jacobi: d det(X) = det(X) Tr(X^-1 dX). Do đó d log det(X) = Tr(X^-1 dX) suy ra grad = X^-T = X^-1 vì X đối xứng.",
        "tags": "matrix-calculus,log-det,jacobi-formula"
    },
    {
        "slug": "top01-math-09-qr-householder-stability",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Tại sao trong phân rã $\\mathbf{A} = \\mathbf{Q}\\mathbf{R}$, các thư viện chuẩn ưu tiên phép biến đổi Householder hơn Gram-Schmidt cổ điển (CGS)?",
        "options": [
            [
                "A",
                "Householder ổn định số học vô điều kiện, trong khi CGS bị mất tính trực giao nhanh chóng do sai số làm tròn số học dấu phẩy động."
            ],
            [
                "B",
                "Householder có độ phức tạp O(n) còn CGS O(n^3)."
            ],
            [
                "C",
                "CGS chỉ áp dụng được cho ma trận đối xứng."
            ],
            [
                "D",
                "Householder không cần phép chia."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "CGS mất tính trực giao khi ma trận có điều kiện xấu kappa(A) >> 1, trong khi Householder biểu diễn qua tích ma trận trực giao cơ bản đảm bảo Q luôn trực giao.",
        "tags": "linear-algebra,qr-decomposition,householder"
    },
    {
        "slug": "top01-math-10-schur-complement",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Cho ma trận khối $\\mathbf{M} = \\begin{bmatrix} \\mathbf{A} & \\mathbf{B} \\\\ \\mathbf{C} & \\mathbf{D} \\end{bmatrix}$ với $\\mathbf{A}$ khả nghịch. Định thức của $\\mathbf{M}$ tính qua bổ hàm Schur $\\mathbf{S} = \\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B}$ là:",
        "options": [
            [
                "A",
                "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) \\det(\\mathbf{D} - \\mathbf{C}\\mathbf{A}^{-1}\\mathbf{B})$$"
            ],
            [
                "B",
                "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A})\\det(\\mathbf{D}) - \\det(\\mathbf{B})\\det(\\mathbf{C})$$"
            ],
            [
                "C",
                "$$\\det(\\mathbf{M}) = \\det(\\mathbf{A}) + \\det(\\mathbf{D})$$"
            ],
            [
                "D",
                "$$\\det(\\mathbf{M}) = \\frac{\\det(\\mathbf{A})}{\\det(\\mathbf{D})}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phân rã tam giác khối M = L diag(A, S) U suy ra det(M) = det(A) det(S).",
        "tags": "linear-algebra,schur-complement,determinant"
    },
    {
        "slug": "top01-math-11-condition-number-stability",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Số điều kiện $\\kappa(\\mathbf{A}) = \\|\\mathbf{A}\\| \\|\\mathbf{A}^{-1}\\| = \\frac{\\sigma_{\\max}}{\\sigma_{\\min}}$ của ma trận đo lường điều gì trong bài toán giải hệ $\\mathbf{A}\\mathbf{x} = \\mathbf{b}$?",
        "options": [
            [
                "A",
                "Độ nhạy của nghiệm $\\mathbf{x}$ khi dữ liệu đầu vào $\\mathbf{b}$ hoặc $\\mathbf{A}$ bị nhiễu nhỏ $\\frac{\\|\\Delta \\mathbf{x}\\|}{\\|\\mathbf{x}\\|} \\le \\kappa(\\mathbf{A}) \\frac{\\|\\Delta \\mathbf{b}\\|}{\\|\\mathbf{b}\\|}$."
            ],
            [
                "B",
                "Số lượng phần tử khác 0 của ma trận."
            ],
            [
                "C",
                "Tốc độ tính toán của thuật toán phân rã LU."
            ],
            [
                "D",
                "Số lượng giá trị riêng bằng 0 của ma trận."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Số điều kiện kappa(A) là hệ số khuếch đại sai số tương đối tối đa. Khi kappa >> 1, bài toán bị bệnh suy biến (ill-conditioned).",
        "tags": "linear-algebra,condition-number,numerical-stability"
    },
    {
        "slug": "top01-math-12-orthogonal-projection-idempotent",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Một ma trận $\\mathbf{P} \\in \\mathbb{R}^{n \\times n}$ là ma trận chiếu trực giao (Orthogonal Projection Matrix) khi và chỉ khi thỏa mãn hai tính chất nào?",
        "options": [
            [
                "A",
                "$\\mathbf{P}^2 = \\mathbf{P}$ (lũy đẳng) và $\\mathbf{P}^T = \\mathbf{P}$ (đối xứng)"
            ],
            [
                "B",
                "$\\mathbf{P}^T\\mathbf{P} = \\mathbf{I}$ và $\\det(\\mathbf{P}) = 1$"
            ],
            [
                "C",
                "$\\mathbf{P}^2 = \\mathbf{I}$ và $\\text{Tr}(\\mathbf{P}) = 0$"
            ],
            [
                "D",
                "$\\mathbf{P} = -\\mathbf{P}^T$ và $\\mathbf{P}^2 = \\mathbf{0}$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phép chiếu đòi hỏi chiếu hai lần tương đương chiếu một lần (P^2 = P). Chiếu TRỰC GIAO đòi hỏi (I - P)x trực giao với P y, dẫn đến P = P^T.",
        "tags": "linear-algebra,projection-matrix,idempotent"
    },
    {
        "slug": "top01-math-13-eckart-young-frobenius",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Theo Định lý Eckart-Young-Mirsky, ma trận xấp xỉ hạng $k$ tốt nhất $\\mathbf{A}_k$ của ma trận $\\mathbf{A}$ theo chuẩn phổ $\\|\\mathbf{A} - \\mathbf{A}_k\\|_2$ đạt sai số bằng:",
        "options": [
            [
                "A",
                "$\\sigma_{k+1}$"
            ],
            [
                "B",
                "$\\sqrt{\\sum_{i=k+1}^r \\sigma_i^2}$"
            ],
            [
                "C",
                "$\\sum_{i=k+1}^r \\sigma_i$"
            ],
            [
                "D",
                "$\\sigma_1 - \\sigma_k$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo chuẩn phổ L2, sai số xấp xỉ hạng k bằng đúng giá trị kỳ dị lớn nhất bị bỏ lại sigma_{k+1}. Theo chuẩn Frobenius là sqrt(sum_{i=k+1} sigma_i^2).",
        "tags": "linear-algebra,svd,eckart-young,low-rank"
    },
    {
        "slug": "top01-math-14-trace-cyclic-property",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Tính chất hoán vị vòng quanh của toán tử vết (Cyclic Property of Trace) khẳng định:",
        "options": [
            [
                "A",
                "$\\text{Tr}(\\mathbf{A}\\mathbf{B}\\mathbf{C}) = \\text{Tr}(\\mathbf{B}\\mathbf{C}\\mathbf{A}) = \\text{Tr}(\\mathbf{C}\\mathbf{A}\\mathbf{B})$"
            ],
            [
                "B",
                "$\\text{Tr}(\\mathbf{A}\\mathbf{B}\\mathbf{C}) = \\text{Tr}(\\mathbf{A}\\mathbf{C}\\mathbf{B})$"
            ],
            [
                "C",
                "$\\text{Tr}(\\mathbf{A}\\mathbf{B}) = \\text{Tr}(\\mathbf{A})\\text{Tr}(\\mathbf{B})$"
            ],
            [
                "D",
                "$\\text{Tr}(\\mathbf{A}^T\\mathbf{B}) = \\text{Tr}(\\mathbf{A}\\mathbf{B})$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Vết ma trận bất biến dưới phép hoán vị vòng quanh: Tr(ABC) = Tr(BCA) = Tr(CAB). Chú ý: Tr(ABC) != Tr(ACB) nói chung.",
        "tags": "linear-algebra,trace,cyclic-property"
    },
    {
        "slug": "top01-math-15-cayley-hamilton-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Định lý Cayley-Hamilton phát biểu rằng mọi ma trận vuông $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ đều:",
        "options": [
            [
                "A",
                "Triệt tiêu đa thức đặc trưng của chính nó: $p(\\mathbf{A}) = \\det(\\mathbf{A} - \\lambda \\mathbf{I})\\big|_{\\lambda=\\mathbf{A}} = \\mathbf{0}$"
            ],
            [
                "B",
                "Có $n$ giá trị riêng phân biệt đôi một"
            ],
            [
                "C",
                "Có thể chéo hóa được qua phép biến đổi trực giao"
            ],
            [
                "D",
                "Thỏa mãn $\\mathbf{A}^n = \\mathbf{I}$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Cayley-Hamilton chứng minh p(A) = 0. Hệ quả: A^n có thể biểu diễn qua tổ hợp tuyến tính của {I, A, ..., A^{n-1}}.",
        "tags": "linear-algebra,cayley-hamilton,characteristic-polynomial"
    },
    {
        "slug": "top01-math-16-rank-nullity-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Cho ánh xạ tuyến tính biểu diễn bởi ma trận $\\mathbf{A} \\in \\mathbb{R}^{m \\times n}$. Định lý về hạng và số chiều hạch (Rank-Nullity Theorem) khẳng định:",
        "options": [
            [
                "A",
                "$\\text{rank}(\\mathbf{A}) + \\text{nullity}(\\mathbf{A}) = n$ (số cột của ma trận)"
            ],
            [
                "B",
                "$\\text{rank}(\\mathbf{A}) + \\text{nullity}(\\mathbf{A}) = m$ (số hàng của ma trận)"
            ],
            [
                "C",
                "$\\text{rank}(\\mathbf{A}) = \\text{nullity}(\\mathbf{A})$"
            ],
            [
                "D",
                "$\\text{rank}(\\mathbf{A}) \\times \\text{nullity}(\\mathbf{A}) = mn$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Không gian nguồn R^n phân rã trực giao thành không gian hàng Row(A) và không gian hạch Null(A), do đó dim(Col) + dim(Null) = r + (n - r) = n.",
        "tags": "linear-algebra,rank-nullity,subspaces"
    },
    {
        "slug": "top01-math-17-svd-pseudoinverse-formula",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Cho phân rã $\\mathbf{A} = \\mathbf{U} \\mathbf{\\Sigma} \\mathbf{V}^T$. Ma trận giả nghịch đảo Moore-Penrose $\\mathbf{A}^+$ biểu diễn qua SVD là:",
        "options": [
            [
                "A",
                "$$\\mathbf{A}^+ = \\mathbf{V} \\mathbf{\\Sigma}^+ \\mathbf{U}^T$$ với $\\mathbf{\\Sigma}^+$ nghịch đảo các phần tử khác 0 trên đường chéo"
            ],
            [
                "B",
                "$$\\mathbf{A}^+ = \\mathbf{U} \\mathbf{\\Sigma}^+ \\mathbf{V}^T$$"
            ],
            [
                "C",
                "$$\\mathbf{A}^+ = \\mathbf{V}^T \\mathbf{\\Sigma}^{-1} \\mathbf{U}$$"
            ],
            [
                "D",
                "$$\\mathbf{A}^+ = (\\mathbf{A}^T\\mathbf{A})^{-1}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "A^+ = V Sigma^+ U^T. Kiểm tra 4 điều kiện Penrose: AA^+A = A, A^+AA^+ = A^+, (AA^+)^T = AA^+, (A^+A)^T = A^+A đều thỏa mãn tuyệt đối.",
        "tags": "linear-algebra,svd,pseudoinverse,moore-penrose"
    },
    {
        "slug": "top01-math-18-circulant-dft-diagonal",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Mọi ma trận xoay vòng (Circulant Matrix) $\\mathbf{C} \\in \\mathbb{R}^{n \\times n}$ đều được chéo hóa bởi ma trận trực giao nào?",
        "options": [
            [
                "A",
                "Ma trận biến đổi Fourier rời rạc (DFT Matrix $\\mathbf{F}_n$)"
            ],
            [
                "B",
                "Ma trận biến đổi Cosine rời rạc (DCT)"
            ],
            [
                "C",
                "Ma trận Hadamard"
            ],
            [
                "D",
                "Ma trận Givens"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "C = F^* diag(F c) F, trong đó F là ma trận DFT. Đây là lý do phép nhân chập vòng (circular convolution) tương đương nhân từng phần tử trong miền tần số.",
        "tags": "linear-algebra,circulant-matrix,dft,fourier"
    },
    {
        "slug": "top01-math-19-frobenius-spectral-bound",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Mối quan hệ chính xác giữa chuẩn phổ $\\|\\mathbf{A}\\|_2 = \\sigma_{\\max}$ và chuẩn Frobenius $\\|\\mathbf{A}\\|_F = \\sqrt{\\sum \\sigma_i^2}$ với ma trận hạng $r$ là:",
        "options": [
            [
                "A",
                "$$\\frac{1}{\\sqrt{r}} \\|\\mathbf{A}\\|_F \\le \\|\\mathbf{A}\\|_2 \\le \\|\\mathbf{A}\\|_F$$"
            ],
            [
                "B",
                "$$\\|\\mathbf{A}\\|_F \\le \\|\\mathbf{A}\\|_2 \\le \\sqrt{r}\\|\\mathbf{A}\\|_F$$"
            ],
            [
                "C",
                "$$\\|\\mathbf{A}\\|_2 = \\|\\mathbf{A}\\|_F$$"
            ],
            [
                "D",
                "$$\\sigma_{\\max} \\ge \\|\\mathbf{A}\\|_F$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Vì sigma_1^2 <= sum_{i=1}^r sigma_i^2 <= r sigma_1^2, khai căn ta được ||A||_2 <= ||A||_F <= sqrt(r) ||A||_2.",
        "tags": "linear-algebra,matrix-norms,frobenius,spectral-norm"
    },
    {
        "slug": "top01-math-20-perron-frobenius-pagerank",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Định lý Perron-Frobenius đối với ma trận vuông thực có các phần tử dương nghiêm ngặt $\\mathbf{A} > 0$ bảo đảm tính chất cốt lõi nào cho thuật toán PageRank?",
        "options": [
            [
                "A",
                "Tồn tại một giá trị riêng thực dương duy nhất $\\lambda_{\\max} = r > 0$ có độ lớn tuyệt đối lớn hơn tất cả các giá trị riêng khác, và vector riêng tương ứng có tất cả các tọa độ dương nghiêm ngặt."
            ],
            [
                "B",
                "Tất cả các giá trị riêng của ma trận đều là số phức ảo."
            ],
            [
                "C",
                "Ma trận luôn có định thức bằng 1."
            ],
            [
                "D",
                "Bán kính phổ của ma trận luôn nhỏ hơn 0."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Perron-Frobenius bảo đảm trị riêng trội là số thực dương, không suy biến và vector riêng dương duy nhất (sau khi chuẩn hóa thành phân phối xác suất dừng).",
        "tags": "linear-algebra,perron-frobenius,pagerank,markov-chain"
    },
    {
        "slug": "top01-math-21-polar-decomposition",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Phân rã cực (Polar Decomposition) của ma trận vuông $\\mathbf{A} \\in \\mathbb{R}^{n \\times n}$ phân tích ma trận thành $\\mathbf{A} = \\mathbf{U}\\mathbf{P}$ trong đó:",
        "options": [
            [
                "A",
                "$\\mathbf{U}$ là ma trận trực giao (Orthogonal) và $\\mathbf{P}$ là ma trận đối xứng nửa xác định dương (Positive Semi-Definite)"
            ],
            [
                "B",
                "$\\mathbf{U}$ là ma trận tam giác và $\\mathbf{P}$ là ma trận đường chéo"
            ],
            [
                "C",
                "$\\mathbf{U}$ là ma trận hoán vị và $\\mathbf{P}$ là ma trận đối xứng"
            ],
            [
                "D",
                "$\\mathbf{U}$ và $\\mathbf{P}$ đều là ma trận trực giao"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Tương tự như biểu diễn số phức z = e^{i theta} r, phân rã cực phân tích A = U P với U là phép quay/phản xạ trực giao và P = sqrt(A^T A) là phép co giãn theo các trục chính.",
        "tags": "linear-algebra,polar-decomposition,orthogonal"
    },
    {
        "slug": "top01-math-22-hessian-saddle-point",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Tại điểm dừng $\\nabla f(\\mathbf{x}^*) = \\mathbf{0}$, nếu ma trận Hessian $\\mathbf{H} = \\nabla^2 f(\\mathbf{x}^*)$ có cả giá trị riêng dương và giá trị riêng âm, thì $\\mathbf{x}^*$ là:",
        "options": [
            [
                "A",
                "Điểm yên ngựa (Saddle point)"
            ],
            [
                "B",
                "Điểm cực tiểu địa phương (Local minimum)"
            ],
            [
                "C",
                "Điểm cực đại địa phương (Local maximum)"
            ],
            [
                "D",
                "Điểm bất định không thể kết luận"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Dạng toàn phương Delta x^T H Delta x nhận cả giá trị dương (uốn cong lên) và giá trị âm (uốn cong xuống) tùy theo hướng di chuyển, đây là định nghĩa điểm yên ngựa.",
        "tags": "optimization,hessian,saddle-point,calculus"
    },
    {
        "slug": "top01-math-23-covariance-psd-proof",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Tại sao mọi ma trận hiệp phương sai $\\mathbf{\\Sigma} = \\mathbb{E}[(\\mathbf{X} - \\mathbf{\\mu})(\\mathbf{X} - \\mathbf{\\mu})^T]$ đều là ma trận nửa xác định dương (PSD)?",
        "options": [
            [
                "A",
                "Vì với mọi vector $\\mathbf{v}$, $\\mathbf{v}^T \\mathbf{\\Sigma} \\mathbf{v} = \\text{Var}(\\mathbf{v}^T \\mathbf{X}) \\ge 0$ do phương sai của biến ngẫu nhiên không bao giờ âm."
            ],
            [
                "B",
                "Vì định thức của ma trận hiệp phương sai luôn bằng 1."
            ],
            [
                "C",
                "Vì tất cả các phần tử của ma trận hiệp phương sai đều là số dương."
            ],
            [
                "D",
                "Vì ma trận hiệp phương sai luôn có dạng tam giác."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "v^T Sigma v = E[v^T (X - mu)(X - mu)^T v] = E[(v^T (X - mu))^2] >= 0. Phương sai của biến vô hướng v^T X luôn >= 0.",
        "tags": "linear-algebra,covariance-matrix,psd,probability"
    },
    {
        "slug": "top01-math-24-sparse-csr-complexity",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Trong định dạng ma trận thưa Compressed Sparse Row (CSR) với $N$ hàng, $M$ cột và $N_{nz}$ phần tử khác 0, phép nhân ma trận - vector (SpMV) $\\mathbf{A}\\mathbf{x}$ có độ phức tạp thời gian là:",
        "options": [
            [
                "A",
                "$$O(N_{nz})$$"
            ],
            [
                "B",
                "$$O(N \\times M)$$"
            ],
            [
                "C",
                "$$O(N^2)$$"
            ],
            [
                "D",
                "$$O(N_{nz}^2)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định dạng CSR duyệt qua chính xác các phần tử khác không theo con trỏ hàng row_ptr và chỉ số cột col_indices, thực hiện đúng N_nz phép nhân và cộng.",
        "tags": "linear-algebra,sparse-matrix,csr,complexity"
    },
    {
        "slug": "top01-math-25-johnson-lindenstrauss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Bổ đề Johnson-Lindenstrauss (JL Lemma) phát biểu rằng một tập gồm $N$ điểm trong không gian số chiều cao có thể được chiếu ngẫu nhiên tuyến tính xuống không gian $k$ chiều mà khoảng cách Euclid giữa mọi cặp điểm chỉ bị méo tối đa sai số $\\epsilon \\in (0, 1)$ khi số chiều $k$ thỏa mãn:",
        "options": [
            [
                "A",
                "$$k \\ge O\\left( \\frac{\\log N}{\\epsilon^2} \\right)$$"
            ],
            [
                "B",
                "$$k \\ge O(N \\log N)$$"
            ],
            [
                "C",
                "$$k \\ge O\\left( \\frac{N}{\\epsilon} \\right)$$"
            ],
            [
                "D",
                "$$k \\ge O(\\sqrt{N})$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bổ đề JL chứng minh số chiều k chỉ tăng theo log N, hoàn toàn độc lập với số chiều gốc D. Đây là cơ sở của nén dữ liệu ngẫu nhiên (Random Projections).",
        "tags": "linear-algebra,johnson-lindenstrauss,random-projection,dimensionality-reduction"
    },
    {
        "slug": "top01-math-26-dual-norm-l1-linf",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Chuẩn đối ngẫu (Dual Norm) của chuẩn $L_1$ $\\|\\mathbf{x}\\|_1 = \\sum |x_i|$ là:",
        "options": [
            [
                "A",
                "Chuẩn cực đại $\\|\\mathbf{x}\\|_\\infty = \\max |x_i|$"
            ],
            [
                "B",
                "Chuẩn Euclid $\\|\\mathbf{x}\\|_2$"
            ],
            [
                "C",
                "Chuẩn hạt nhân Nuclear"
            ],
            [
                "D",
                "Chính là chuẩn $L_1$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo định nghĩa ||z||_* = max_{||x||_1 <= 1} z^T x = max |z_i| = ||z||_infty. Chuẩn L2 tự đối ngẫu với chính nó.",
        "tags": "linear-algebra,dual-norm,convex-optimization"
    },
    {
        "slug": "top01-math-27-directional-derivative-gradient",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Cơ bản",
        "question": "Đạo hàm theo hướng của hàm khả vi $f(\\mathbf{x})$ theo vector đơn vị $\\mathbf{u}$ (\\|\\mathbf{u}\\|_2 = 1) đạt giá trị lớn nhất khi $\\mathbf{u}$ có hướng nào?",
        "options": [
            [
                "A",
                "Cùng hướng với vector gradient $\\nabla f(\\mathbf{x})$"
            ],
            [
                "B",
                "Ngược hướng với vector gradient $-\\nabla f(\\mathbf{x})$"
            ],
            [
                "C",
                "Trực giao với vector gradient"
            ],
            [
                "D",
                "Hướng theo trục tọa độ lớn nhất"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "D_u f(x) = u^T grad f(x) = ||grad f|| cos(theta). Cực đại khi cos(theta) = 1, tức u song song cùng hướng với gradient. Ngược lại, ngược hướng đem lại mức giảm nhanh nhất.",
        "tags": "calculus,directional-derivative,gradient-descent"
    },
    {
        "slug": "top01-math-28-householder-reflector-properties",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Trung bình",
        "question": "Ma trận phản xạ Householder $\\mathbf{H} = \\mathbf{I} - 2\\mathbf{v}\\mathbf{v}^T$ (với $\\|\\mathbf{v}\\|_2 = 1$) có định thức $\\det(\\mathbf{H})$ bằng:",
        "options": [
            [
                "A",
                "$$-1$$"
            ],
            [
                "B",
                "$$1$$"
            ],
            [
                "C",
                "$$0$$"
            ],
            [
                "D",
                "$$2$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "H có n-1 trị riêng bằng 1 (cho các vector trực giao với v) và 1 trị riêng bằng -1 (vì H v = v - 2v = -v). Do đó det(H) = (-1)(1)^{n-1} = -1. Phép phản xạ đổi hướng không gian.",
        "tags": "linear-algebra,householder,determinant,eigenvalues"
    },
    {
        "slug": "top01-math-29-matrix-exponential-trace",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Công thức Jacobi liên hệ giữa định thức của ma trận hàm mũ $e^{\\mathbf{A}}$ và vết của ma trận $\\mathbf{A}$ là:",
        "options": [
            [
                "A",
                "$$\\det(e^{\\mathbf{A}}) = e^{\\text{Tr}(\\mathbf{A})}$$"
            ],
            [
                "B",
                "$$\\det(e^{\\mathbf{A}}) = \\text{Tr}(e^{\\mathbf{A}})$$"
            ],
            [
                "C",
                "$$\\det(e^{\\mathbf{A}}) = e^{\\det(\\mathbf{A})}$$"
            ],
            [
                "D",
                "$$\\det(e^{\\mathbf{A}}) = 1$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Nếu A có các trị riêng lambda_i thì e^A có các trị riêng e^{lambda_i}. Khi đó det(e^A) = prod e^{lambda_i} = e^{sum lambda_i} = e^{Tr(A)}.",
        "tags": "linear-algebra,matrix-exponential,jacobi-formula,trace"
    },
    {
        "slug": "top01-math-30-tensor-decomposition-cp-tucker",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Toán học & Ma trận",
        "difficulty": "Nâng cao",
        "question": "Trong đại số tensor, sự khác biệt chính giữa phân rã CP (CANDECOMP/PARAFAC) và phân rã Tucker là gì?",
        "options": [
            [
                "A",
                "Phân rã CP biểu diễn tensor thành tổng các tensor hạng 1 (core tensor là đường chéo), trong khi phân rã Tucker có core tensor tổng quát cho phép tương tác chéo giữa các mode."
            ],
            [
                "B",
                "CP chỉ áp dụng cho ma trận 2 chiều, Tucker áp dụng cho tensor 3 chiều."
            ],
            [
                "C",
                "Tucker luôn có số lượng tham số ít hơn CP."
            ],
            [
                "D",
                "CP yêu cầu tensor phải đối xứng."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "CP xấp xỉ tensor qua R thành phần hạng 1 (tương đương SVD mở rộng). Tucker là dạng tổng quát hóa của PCA đa chiều (Higher-Order SVD) với một core tensor đa chiều dày đặc.",
        "tags": "tensor-algebra,cp-decomposition,tucker,multilinear"
    }
]
