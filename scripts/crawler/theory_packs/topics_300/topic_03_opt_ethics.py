# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_03_opt_ethics
Contains 30 verified questions with LaTeX math.
"""

TOPIC_03_QUESTIONS = [
    {
        "slug": "top03-opt-01-convex-function-epigraph",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Một hàm số $f: \\mathbb{R}^n \\to \\mathbb{R}$ là hàm lồi (Convex Function) khi và chỉ khi epigraph $\\text{epi}(f) = \\{(\\mathbf{x}, t) \\in \\mathbb{R}^{n+1} : f(\\mathbf{x}) \\le t\\}$ là:",
        "options": [
            [
                "A",
                "Tập lồi (Convex Set) trong $\\mathbb{R}^{n+1}$"
            ],
            [
                "B",
                "Tập mở"
            ],
            [
                "C",
                "Tập compact (đóng và bị chặn)"
            ],
            [
                "D",
                "Không gian vector con"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định nghĩa cơ bản trong giải tích lồi: f là hàm lồi khi và chỉ khi miền trên đồ thị epi(f) là một tập lồi trong R^{n+1}.",
        "tags": "convex-optimization,epigraph,convex-set"
    },
    {
        "slug": "top03-opt-02-strongly-convex-quadratic-lower",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Hàm khả vi $f$ là $\\mu$-lồi mạnh ($\\mu$-Strongly Convex, $\\mu > 0$) khi và chỉ khi thỏa mãn bất đẳng thức chặn dưới bậc hai nào với mọi $\\mathbf{x}, \\mathbf{y}$?",
        "options": [
            [
                "A",
                "$$f(\\mathbf{y}) \\ge f(\\mathbf{x}) + \\nabla f(\\mathbf{x})^T(\\mathbf{y} - \\mathbf{x}) + \\frac{\\mu}{2}\\|\\mathbf{y} - \\mathbf{x}\\|^2$$"
            ],
            [
                "B",
                "$$f(\\mathbf{y}) \\le f(\\mathbf{x}) + \\nabla f(\\mathbf{x})^T(\\mathbf{y} - \\mathbf{x}) + \\frac{\\mu}{2}\\|\\mathbf{y} - \\mathbf{x}\\|^2$$"
            ],
            [
                "C",
                "$$\\|\\nabla f(\\mathbf{y}) - \\nabla f(\\mathbf{x})\\| \\le \\mu \\|\\mathbf{y} - \\mathbf{x}\\|$$"
            ],
            [
                "D",
                "$$\\nabla^2 f(\\mathbf{x}) \\preceq \\mu \\mathbf{I}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Tính lồi mạnh đảm bảo hàm số uốn cong lên trên ít nhất bằng parabol (mu / 2) ||y - x||^2, đảm bảo cực tiểu duy nhất và Gradient Descent hội tụ tuyến tính.",
        "tags": "convex-optimization,strongly-convex,hessian"
    },
    {
        "slug": "top03-opt-03-subgradient-abs-value",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Tập dưới đạo hàm (Subdifferential $\\partial f(x)$) của hàm giá trị tuyệt đối $f(x) = |x|$ tại điểm $x = 0$ là:",
        "options": [
            [
                "A",
                "Đoạn đóng $[-1, 1]$"
            ],
            [
                "B",
                "Tập hợp rỗng $\\emptyset$ vì hàm không khả vi"
            ],
            [
                "C",
                "Chỉ gồm điểm $0$"
            ],
            [
                "D",
                "Điểm $1$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức subgradient: |y| >= |0| + g(y - 0) <=> |y| >= g y với mọi y. Điều này đúng khi và chỉ khi g in [-1, 1]. Do đó partial |0| = [-1, 1].",
        "tags": "convex-optimization,subgradient,non-smooth,lasso"
    },
    {
        "slug": "top03-opt-04-nesterov-convergence-rate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Phương pháp Gradient Tăng tốc Nesterov (NAG) đạt tốc độ hội tụ lý thuyết tối ưu cho hàm lồi trơn $L$-Lipschitz sau $k$ bước lặp là:",
        "options": [
            [
                "A",
                "$$O(1/k^2)$$ (vượt trội so với $O(1/k)$ của Gradient Descent thông thường)"
            ],
            [
                "B",
                "$$O(1/k)$$"
            ],
            [
                "C",
                "$$O(1/\\sqrt{k})$$"
            ],
            [
                "D",
                "$$O(e^{-k^2})$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Nesterov (1983) chứng minh O(1/k^2) là cận dưới lý thuyết cho mọi thuật toán bậc một đối với hàm lồi trơn. NAG đạt chính xác cận tối ưu này.",
        "tags": "optimization,nesterov,momentum,convergence-rate"
    },
    {
        "slug": "top03-opt-05-adamw-decoupled-weight-decay",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Thuật toán **AdamW** (Loshchilov & Hutter, 2017) cải tiến Adam chuẩn bằng cách nào?",
        "options": [
            [
                "A",
                "Tách rời (Decouple) sự suy giảm trọng số Weight Decay ra khỏi gradient thích nghi, trừ trực tiếp $\\theta_{t+1} = \\theta_t - \\eta_t \\lambda \\theta_t - \\eta_t \\frac{m_t}{\\sqrt{v_t} + \\epsilon}$ thay vì cộng vào gradient $\\nabla f$."
            ],
            [
                "B",
                "Thay thế hàm kích hoạt ReLU bằng GeLU."
            ],
            [
                "C",
                "Loại bỏ hoàn toàn tham số mô-men bậc hai $v_t$."
            ],
            [
                "D",
                "Nhân đôi learning rate sau mỗi epoch."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Trong Adam chuẩn, L2 regularization làm tăng gradient đưa vào v_t, khiến trọng số có gradient lớn bị suy giảm ít hơn. AdamW tách rời decay trực tiếp giúp khôi phục hiệu quả L2 đúng nghĩa.",
        "tags": "optimization,adamw,weight-decay,regularization"
    },
    {
        "slug": "top03-opt-06-newton-method-quadratic-convergence",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Phương pháp Newton $\\mathbf{x}_{k+1} = \\mathbf{x}_k - [\\nabla^2 f(\\mathbf{x}_k)]^{-1} \\nabla f(\\mathbf{x}_k)$ đạt tốc độ hội tụ bậc hai (Quadratic Convergence) gần điểm cực tiểu, nghĩa là sai số $e_{k+1}$ thỏa mãn:",
        "options": [
            [
                "A",
                "$$e_{k+1} \\le M e_k^2$$ (số chữ số chính xác tăng gấp đôi sau mỗi bước lặp)"
            ],
            [
                "B",
                "$$e_{k+1} \\le c e_k$$ với $c < 1$"
            ],
            [
                "C",
                "$$e_{k+1} \\le \\frac{e_k}{k}$$"
            ],
            [
                "D",
                "$$e_{k+1} = 0$$ sau đúng 1 bước"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phương pháp Newton sử dụng xấp xỉ Taylor bậc 2 chính xác. Trong lân cận cực tiểu, sai số giảm theo quy luật bình phương e_{k+1} <= M e_k^2.",
        "tags": "optimization,newton-method,quadratic-convergence,hessian"
    },
    {
        "slug": "top03-opt-07-lbfgs-memory-complexity",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Thuật toán Quasi-Newton L-BFGS (Limited-memory BFGS) xấp xỉ tích $[\\mathbf{H}_k]^{-1} \\nabla f$ bằng kỹ thuật đệ quy hai vòng (Two-loop recursion) sử dụng bộ nhớ dung lượng bao nhiêu (với $m$ là số bước lặp lưu trữ, $n$ số chiều)?",
        "options": [
            [
                "A",
                "$$O(m \\cdot n)$$ (tuyến tính theo số chiều $n$, thay vì $O(n^2)$ của BFGS)"
            ],
            [
                "B",
                "$$O(n^2)$$"
            ],
            [
                "C",
                "$$O(n^3)$$"
            ],
            [
                "D",
                "$$O(m^2)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "L-BFGS chỉ lưu trữ m cặp vector {s_k, y_k} gần nhất (m thường từ 5 đến 20), tránh lưu ma trận nghịch đảo Hessian n x n, giảm bộ nhớ về O(mn).",
        "tags": "optimization,lbfgs,quasi-newton,two-loop-recursion"
    },
    {
        "slug": "top03-opt-08-proximal-soft-thresholding",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Toán tử tiệm cận (Proximal Operator) $\\text{prox}_{\\lambda \\|\\cdot\\|_1}(\\mathbf{v}) = \\arg\\min_\\mathbf{x} \\left( \\lambda \\|\\mathbf{x}\\|_1 + \\frac{1}{2}\\|\\mathbf{x} - \\mathbf{v}\\|^2 \\right)$ có dạng giải tích đóng là toán tử nào?",
        "options": [
            [
                "A",
                "Toán tử cắt mềm (Soft-Thresholding Operator) $\\text{sign}(v_i) \\max(0, |v_i| - \\lambda)$"
            ],
            [
                "B",
                "Toán tử cắt cứng (Hard-Thresholding Operator) $v_i \\cdot \\mathbb{I}(|v_i| > \\lambda)$"
            ],
            [
                "C",
                "$\\mathbf{v} / (1 + \\lambda)$"
            ],
            [
                "D",
                "$\\text{clip}(\\mathbf{v}, -\\lambda, \\lambda)$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Nghiệm của hàm mục tiêu tách biến 1/2 (x - v)^2 + lambda |x| cho ra toán tử S_lambda(v) = sign(v) max(0, |v| - lambda). Đây là bước cập nhật cốt lõi của thuật toán ISTA/FISTA.",
        "tags": "convex-optimization,proximal-gradient,soft-thresholding,ista"
    },
    {
        "slug": "top03-opt-09-slater-condition-strong-duality",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Điều kiện Slater (Slater's Condition) đảm bảo đối ngẫu mạnh (Strong Duality: khoảng cách đối ngẫu bằng 0, $p^* = d^*$) trong quy hoạch lồi đòi hỏi:",
        "options": [
            [
                "A",
                "Tồn tại ít nhất một điểm khả thi ngặt $\\mathbf{x}$ thỏa mãn các ràng buộc bất đẳng thức $f_i(\\mathbf{x}) < 0$ với mọi $i = 1, \\dots, m$."
            ],
            [
                "B",
                "Tất cả các hàm số phải khả vi vô hạn lần."
            ],
            [
                "C",
                "Ma trận Hessian phải xác định âm."
            ],
            [
                "D",
                "Số lượng biến phải bằng số lượng ràng buộc."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Điều kiện Slater yêu cầu miền khả thi có điểm trong tương đối (relint). Khi bài toán lồi và thỏa Slater, strong duality được bảo đảm, giải bài toán đối ngẫu cho đúng nghiệm của bài toán gốc.",
        "tags": "convex-optimization,slater-condition,strong-duality,kkt"
    },
    {
        "slug": "top03-opt-10-admm-framework",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Thuật toán **ADMM (Alternating Direction Method of Multipliers)** giải bài toán $\\min f(\\mathbf{x}) + g(\\mathbf{z})$ với ràng buộc $\\mathbf{A}\\mathbf{x} + \\mathbf{B}\\mathbf{z} = \\mathbf{c}$ bằng cách xen kẽ cập nhật:",
        "options": [
            [
                "A",
                "1. Cập nhật $\\mathbf{x}$, 2. Cập nhật $\\mathbf{z}$, 3. Cập nhật biến đối ngẫu $\\mathbf{u}$ (Lagrange multiplier)"
            ],
            [
                "B",
                "Cập nhật đồng thời cả $\\mathbf{x}$ và $\\mathbf{z}$ bằng Gradient Descent"
            ],
            [
                "C",
                "Giải bài toán đối ngẫu trước rồi mới giải bài toán gốc"
            ],
            [
                "D",
                "Lượng tử hóa các biến về số nguyên"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "ADMM kết hợp tính phân rã của dual ascent với tính ổn định của augmented Lagrangian. Cập nhật x = argmin L_rho(x, z, u), sau đó z = argmin L_rho(x, z, u), rồi cập nhật u += rho(Ax + Bz - c).",
        "tags": "optimization,admm,distributed-optimization,consensus"
    },
    {
        "slug": "top03-opt-11-wolfe-conditions-line-search",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Trong thuật toán dò đường (Line Search), Điều kiện Wolfe bao gồm hai điều kiện nào để bước nhảy $\\alpha$ được coi là hợp lý?",
        "options": [
            [
                "A",
                "Điều kiện giảm đủ Armijo ($f(\\mathbf{x} + \\alpha\\mathbf{p}) \\le f(\\mathbf{x}) + c_1 \\alpha \\nabla f^T\\mathbf{p}$) và Điều kiện độ cong Curvature ($\\nabla f(\\mathbf{x} + \\alpha\\mathbf{p})^T\\mathbf{p} \\ge c_2 \\nabla f^T\\mathbf{p}$)"
            ],
            [
                "B",
                "Điều kiện bước nhảy phải là số nguyên"
            ],
            [
                "C",
                "Điều kiện hàm số phải đạt cực tiểu toàn cục"
            ],
            [
                "D",
                "Điều kiện gradient phải bằng 0"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Armijo đảm bảo hàm mục tiêu giảm một lượng tương xứng với bước nhảy. Curvature condition ngăn chặn bước nhảy quá ngắn khi độ dốc còn lớn.",
        "tags": "optimization,line-search,wolfe-conditions,armijo"
    },
    {
        "slug": "top03-opt-12-svrg-variance-reduction",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Thuật toán **SVRG (Stochastic Variance Reduced Gradient)** khắc phục nhược điểm phương sai không đổi của SGD bằng kỹ thuật cốt lõi nào?",
        "options": [
            [
                "A",
                "Định kỳ tính gradient đầy đủ trên toàn bộ dataset $\\tilde{g} = \\frac{1}{n}\\sum \\nabla f_i(\\tilde{w})$ tại điểm snapshot $\\tilde{w}$, sau đó dùng biến đối ngẫu hiệu chỉnh gradient mẫu $v_t = \\nabla f_{i_t}(w_t) - \\nabla f_{i_t}(\\tilde{w}) + \\tilde{g}$"
            ],
            [
                "B",
                "Tăng dần batch size theo hàm mũ"
            ],
            [
                "C",
                "Giảm learning rate về 0 sau 1 epoch"
            ],
            [
                "D",
                "Bỏ qua các mẫu có gradient lớn"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Kỹ thuật biến kiểm soát (Control Variate) triệt tiêu phương sai Var(v_t) -> 0 khi w_t, tilde{w} -> w^*, cho phép SVRG dùng learning rate không đổi và đạt tốc độ hội tụ tuyến tính.",
        "tags": "optimization,svrg,sgd,variance-reduction"
    },
    {
        "slug": "top03-opt-13-polyak-lojasiewicz-linear",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Chung kết Quốc tế",
        "question": "Điều kiện Polyak-Łojasiewicz (PL condition): $\\frac{1}{2}\\|\\nabla f(\\mathbf{x})\\|^2 \\ge \\mu (f(\\mathbf{x}) - f^*)$ có ý nghĩa quan trọng thế nào đối với các hàm số không lồi (như trong Deep Learning)?",
        "options": [
            [
                "A",
                "Bảo đảm Gradient Descent vẫn đạt tốc độ hội tụ tuyến tính (Linear Convergence) về cực tiểu toàn cục mà không đòi hỏi hàm số phải là hàm lồi."
            ],
            [
                "B",
                "Bảo đảm hàm số chỉ có đúng một điểm dừng duy nhất."
            ],
            [
                "C",
                "Ép hàm số thành hàm bậc hai."
            ],
            [
                "D",
                "Đảm bảo ma trận Hessian luôn xác định dương."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "PL condition yếu hơn strong convexity rất nhiều. Mọi điểm dừng đều là điểm cực tiểu toàn cục. Nhiều kiến trúc overparameterized deep networks thỏa mãn PL cục bộ.",
        "tags": "optimization,pl-condition,non-convex,convergence"
    },
    {
        "slug": "top03-opt-14-sgdr-cosine-annealing",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Kỹ thuật **SGDR (Stochastic Gradient Descent with Warm Restarts)** định kỳ đặt lại learning rate về giá trị cao nhằm mục đích:",
        "options": [
            [
                "A",
                "Cung cấp động năng giúp mô hình thoát khỏi các cực tiểu cục bộ kém chất lượng hoặc các bẫy yên ngựa để tìm tới lòng chảo cực tiểu rộng và phẳng hơn (Flatter Minima)."
            ],
            [
                "B",
                "Tăng tốc độ đọc dữ liệu từ ổ đĩa"
            ],
            [
                "C",
                "Ngăn chặn hiện tượng tràn số FP16"
            ],
            [
                "D",
                "Giảm dung lượng file checkpoint của mô hình"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Warm Restarts đẩy tham số nhảy ra khỏi cực tiểu hẹp (sharp minima) để hội tụ vào cực tiểu phẳng (flat minima) có khả năng tổng quát hóa tốt hơn.",
        "tags": "optimization,sgdr,cosine-annealing,learning-rate-scheduler"
    },
    {
        "slug": "top03-opt-15-fairness-impossibility-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Định lý Bất khả thi trong Đạo đức Học máy (Chouldechova, 2017 & Kleinberg et al., 2016) phát biểu rằng nếu tỷ lệ cơ sở (Base Rate) giữa hai nhóm khác nhau ($P(Y=1|A) \\neq P(Y=1|B)$), thì một thuật toán AI không thể đồng thời thỏa mãn ba tiêu chuẩn công bằng nào?",
        "options": [
            [
                "A",
                "Sufficiency (Predictive Parity / Cân bằng giá trị dự báo), Separation (Equalized Odds / Cân bằng độ nhạy và đặc hiệu), và Independence (Demographic Parity)"
            ],
            [
                "B",
                "Accuracy, Precision, Recall"
            ],
            [
                "C",
                "Tốc độ chạy, Bộ nhớ, Độ chính xác"
            ],
            [
                "D",
                "Công bằng cá nhân, Công bằng nhóm, Công bằng dữ liệu"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý chứng minh toán học: Trừ khi phân phối nhãn gốc giữa 2 nhóm hoàn toàn bằng nhau, một mô hình phân loại không thể đồng thời vừa có cùng Calibration (Sufficiency) vừa có cùng False Positive/Negative Rates (Separation).",
        "tags": "ai-ethics,fairness,impossibility-theorem,chouldechova"
    },
    {
        "slug": "top03-opt-16-differential-privacy-gaussian-mechanism",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Cơ chế Gauss (Gaussian Mechanism) trong $(\\epsilon, \\delta)$-Differential Privacy thêm nhiễu $\\mathcal{N}(0, \\sigma^2 \\mathbf{I})$ vào kết quả truy vấn có độ nhạy $L_2$ $\\Delta_2 f$. Độ lệch chuẩn $\\sigma$ phải thỏa mãn điều kiện nào?",
        "options": [
            [
                "A",
                "$$\\sigma \\ge \\frac{\\Delta_2 f \\sqrt{2\\ln(1.25/\\delta)}}{\\epsilon}$$"
            ],
            [
                "B",
                "$$\\sigma \\ge \\frac{\\Delta_2 f}{\\epsilon}$$"
            ],
            [
                "C",
                "$$\\sigma \\ge \\epsilon \\cdot \\delta$$"
            ],
            [
                "D",
                "$$\\sigma \\ge \\frac{\\epsilon}{\\sqrt{\\delta}}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Cơ chế Gauss cho phép nới lỏng sang (epsilon, delta)-DP bằng cách thêm nhiễu Gauss tỷ lệ với độ nhạy L2 chia cho epsilon nhân căn bậc hai log(1/delta).",
        "tags": "ai-ethics,differential-privacy,gaussian-mechanism"
    },
    {
        "slug": "top03-opt-17-federated-learning-fedavg-client-drift",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Trong học liên kết (Federated Learning) với thuật toán **FedAvg**, hiện tượng Client Drift (độ lệch thiết bị) xảy ra khi nào và gây hậu quả gì?",
        "options": [
            [
                "A",
                "Xảy ra khi dữ liệu giữa các thiết bị không độc lập cùng phân phối (Non-IID data), khiến mô hình cục bộ của mỗi client tối ưu về các cực tiểu khác nhau, làm chậm hội tụ hoặc phân kỳ khi trung bình hóa ở máy chủ."
            ],
            [
                "B",
                "Xảy ra khi mạng internet bị ngắt kết nối hoàn toàn"
            ],
            [
                "C",
                "Xảy ra khi máy chủ có dung lượng RAM quá nhỏ"
            ],
            [
                "D",
                "Xảy ra khi tất cả các client có dữ liệu giống hệt nhau"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Dữ liệu Non-IID khiến gradient của các client hướng về các mục tiêu cục bộ đối nghịch nhau. Khi tổng hợp trung bình, mô hình toàn cục bị lệch (Client Drift). Các thuật toán như FedProx, SCAFFOLD được tạo ra để khắc phục.",
        "tags": "federated-learning,fedavg,non-iid,client-drift"
    },
    {
        "slug": "top03-opt-18-shapley-values-axioms",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Giá trị Shapley (Shapley Values) trong lý thuyết trò chơi hợp tác và phương pháp SHAP là phương pháp duy nhất thỏa mãn đồng thời 4 tiên đề: Efficiency (Hiệu quả), Symmetry (Đối xứng), Dummy (Bù nhìn) và Additivity (Cộng tính). Tiên đề Efficiency phát biểu:",
        "options": [
            [
                "A",
                "Tổng giá trị đóng góp của tất cả các đặc trưng bằng đúng độ chênh lệch giữa dự đoán mô hình và kỳ vọng cơ sở: $\\sum_{i=1}^M \\phi_i = f(\\mathbf{x}) - \\mathbb{E}[f(\\mathbf{X})]$"
            ],
            [
                "B",
                "Mọi đặc trưng đều có giá trị đóng góp bằng nhau"
            ],
            [
                "C",
                "Giá trị đóng góp luôn nằm trong khoảng $[0, 1]$"
            ],
            [
                "D",
                "Thời gian tính toán của thuật toán phải là $O(1)$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Tiên đề hiệu quả bảo đảm tổng điểm đóng góp của các feature giải thích trọn vẹn 100% độ lệch của output so với baseline trung bình.",
        "tags": "explainable-ai,shap,shapley-values,xai"
    },
    {
        "slug": "top03-opt-19-fgsm-adversarial-attack",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Phương pháp tấn công đối kháng một bước **FGSM (Fast Gradient Sign Method)** tạo ảnh đối kháng $\\mathbf{x}_{\\text{adv}}$ từ ảnh gốc $\\mathbf{x}$ bằng công thức nào?",
        "options": [
            [
                "A",
                "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} + \\epsilon \\cdot \\text{sign}(\\nabla_\\mathbf{x} \\mathcal{L}(\\theta, \\mathbf{x}, y))$$"
            ],
            [
                "B",
                "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} - \\epsilon \\cdot \\nabla_\\mathbf{x} \\mathcal{L}$$"
            ],
            [
                "C",
                "$$\\mathbf{x}_{\\text{adv}} = \\mathbf{x} + \\epsilon \\cdot \\mathbf{x}$$"
            ],
            [
                "D",
                "$$\\mathbf{x}_{\\text{adv}} = \\text{sign}(\\mathbf{x})$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "FGSM lấy bước nhảy theo dấu của gradient hàm mất mát để tối đa hóa hàm mất mát trong quả cầu chuẩn vô cùng ||x_adv - x||_infty <= epsilon.",
        "tags": "ai-safety,adversarial-attack,fgsm,robustness"
    },
    {
        "slug": "top03-opt-20-pgd-adversarial-training",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Huấn luyện đối kháng bằng **PGD (Projected Gradient Descent)** được coi là tiêu chuẩn vàng về phòng thủ đối kháng vì bài toán tương đương với việc giải trò chơi Minimax nào?",
        "options": [
            [
                "A",
                "$$\\min_\\theta \\mathbb{E}_{(\\mathbf{x}, y)} \\left[ \\max_{\\|\\mathbf{\\delta}\\| \\le \\epsilon} \\mathcal{L}(\\theta, \\mathbf{x} + \\mathbf{\\delta}, y) \\right]$$"
            ],
            [
                "B",
                "$$\\min_\\theta \\max_y \\mathcal{L}(\\theta, \\mathbf{x}, y)$$"
            ],
            [
                "C",
                "$$\\max_\\theta \\min_\\mathbf{\\delta} \\mathcal{L}(\\theta, \\mathbf{x} + \\mathbf{\\delta}, y)$$"
            ],
            [
                "D",
                "$$\\min_\\mathbf{\\delta} \\|\\mathbf{\\delta}\\|$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Vòng trong tìm nhiễu tối đa hóa mất mát (PGD attack), vòng ngoài cập nhật trọng số theta tối thiểu hóa mất mát xấu nhất đó (Adversarial Training của Madry et al.).",
        "tags": "ai-safety,adversarial-training,pgd,robustness,minimax"
    },
    {
        "slug": "top03-opt-21-lime-surrogate-model",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Cơ bản",
        "question": "Phương pháp giải thích mô hình **LIME (Local Interpretable Model-agnostic Explanations)** xấp xỉ hành vi của mô hình hộp đen phức tạp bằng cách nào?",
        "options": [
            [
                "A",
                "Tạo các mẫu nhiễu xung quanh điểm dữ liệu cần giải thích, gán nhãn bằng mô hình hộp đen, rồi huấn luyện một mô hình tuyến tính đơn giản có trọng số theo khoảng cách lân cận."
            ],
            [
                "B",
                "Dịch ngược toàn bộ mã nguồn của mạng nơ-ron sang cây quyết định toàn cục."
            ],
            [
                "C",
                "Vẽ biểu đồ phân bố của tập dữ liệu huấn luyện."
            ],
            [
                "D",
                "Đo thời gian chạy suy luận của mô hình."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "LIME xây dựng mô hình giải thích cục bộ g(x) (như hồi quy tuyến tính) xấp xỉ f(x) trong lân cận điểm quan tâm qua hàm khoảng cách nhân pi_x(z).",
        "tags": "explainable-ai,lime,interpretability,xai"
    },
    {
        "slug": "top03-opt-22-onecycle-superconvergence",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Lịch trình học **1cycle Policy** (Leslie Smith) kết hợp biến thiên learning rate và momentum như thế nào để đạt hiện tượng Siêu hội tụ (Super-Convergence)?",
        "options": [
            [
                "A",
                "Learning rate tăng dần lên cực đại rồi giảm mạnh; trong khi Momentum biến thiên ngược pha (giảm khi LR tăng, tăng khi LR giảm)."
            ],
            [
                "B",
                "Cả Learning rate và Momentum đều tăng liên tục từ đầu đến cuối."
            ],
            [
                "C",
                "Learning rate giảm đơn điệu theo hàm bậc nhất."
            ],
            [
                "D",
                "Learning rate luôn cố định ở giá trị cực đại."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Khi LR cao, momentum thấp giúp tránh bùng nổ gradient và cho phép mô hình duyệt nhanh qua các vùng phẳng; khi LR giảm ở cuối, momentum cao giúp mô hình ổn định vào đáy cực tiểu.",
        "tags": "optimization,onecycle,learning-rate-scheduler,momentum"
    },
    {
        "slug": "top03-opt-23-compas-recidivism-audit",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Vụ việc nổi tiếng về hệ thống AI COMPAS dự đoán nguy cơ tái phạm tội (ProPublica, 2016) bộc lộ sự xung đột đạo đức giữa hai tiêu chuẩn công bằng:",
        "options": [
            [
                "A",
                "Mô hình được hiệu chỉnh tốt (Calibration / Predictive Parity giống nhau giữa các chủng tộc), nhưng có tỷ lệ Dương tính giả (False Positive Rate) đối với nhóm da đen cao gần gấp đôi nhóm da trắng."
            ],
            [
                "B",
                "Mô hình có độ chính xác 100% trên mọi nhóm chủng tộc."
            ],
            [
                "C",
                "Mô hình từ chối đưa ra dự đoán cho nhóm thiểu số."
            ],
            [
                "D",
                "Mô hình hoàn toàn ngẫu nhiên."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "COMPAS thỏa mãn Calibration (nếu điểm là 7 thì xác suất tái phạm ở 2 nhóm bằng nhau), nhưng vi phạm Equalized Odds do tỷ lệ FPR nhóm người da đen cao hơn hẳn, minh chứng cho định lý bất khả thi của Chouldechova.",
        "tags": "ai-ethics,compas,fairness,predictive-parity,fpr"
    },
    {
        "slug": "top03-opt-24-dpo-implicit-reward-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Thuật toán **DPO (Direct Preference Optimization)** (Rafailov et al., 2023) huấn luyện căn chỉnh mô hình ngôn ngữ lớn theo dữ liệu sở thích $(x, y_w, y_l)$ mà không cần huấn luyện mô hình Reward Model riêng biệt nhờ đồng nhất thức:",
        "options": [
            [
                "A",
                "Biểu diễn hàm thưởng tối ưu $r^*(x, y) = \\beta \\log \\frac{\\pi_\\theta(y|x)}{\\pi_{\\text{ref}}(y|x)} + \\beta \\log Z(x)$ và thế trực tiếp vào mô hình Bradley-Terry."
            ],
            [
                "B",
                "Thay thế hàm mất mát Cross-Entropy bằng MSE."
            ],
            [
                "C",
                "Sử dụng mạng nơ-ron đối kháng GAN."
            ],
            [
                "D",
                "Đoạn tuyệt hoàn toàn với mô hình tham chiếu."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "DPO chứng minh hàm thưởng tối ưu có thể biểu diễn qua log-ratio của chính sách hiện tại và chính sách tham chiếu, biến bài toán RL thành bài toán phân loại nhị phân đơn giản và ổn định.",
        "tags": "rlhf,dpo,alignment,llm,bradley-terry"
    },
    {
        "slug": "top03-opt-25-constitutional-ai-critique-revision",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Phương pháp **Constitutional AI (RLAIF)** của Anthropic thay thế phản hồi của con người (Human Feedback) bằng quy trình tự phản biện hai bước nào dựa trên một tập hợp các nguyên tắc đạo đức (Constitution)?",
        "options": [
            [
                "A",
                "Bước Phê bình (Critique) chỉ ra vi phạm nguyên tắc và Bước Chỉnh sửa (Revision) viết lại câu trả lời an toàn hơn."
            ],
            [
                "B",
                "Bước Xóa dữ liệu và Bước Huấn luyện lại từ đầu."
            ],
            [
                "C",
                "Bước Thêm nhiễu và Bước Khử nhiễu."
            ],
            [
                "D",
                "Bước Dịch sang tiếng Anh và Bước Dịch lại."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Constitutional AI sử dụng chính mô hình AI tự đánh giá (Critique) theo bộ nguyên tắc hiến pháp và sửa chữa (Revision) câu trả lời của mình, tạo dữ liệu căn chỉnh an toàn có thể mở rộng (RLAIF).",
        "tags": "ai-ethics,constitutional-ai,rlaif,ai-safety,alignment"
    },
    {
        "slug": "top03-opt-26-llm-watermarking-green-list",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Phương pháp thủy vân văn bản cho LLM (Kirchenbauer et al., 2023) hoạt động bằng cách:",
        "options": [
            [
                "A",
                "Dùng hàm băm bí mật của token trước đó để chia từ vựng thành danh sách Xanh (Green list) và Đỏ (Red list), sau đó cộng độ lệch $\\delta > 0$ vào logit của các token trong danh sách Xanh."
            ],
            [
                "B",
                "Chèn các ký tự Unicode vô hình vào cuối mỗi câu."
            ],
            [
                "C",
                "Chèn tên tác giả vào văn bản."
            ],
            [
                "D",
                "Thay đổi phông chữ khi hiển thị."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Khi sinh từ, mô hình ưu tiên chọn token trong Green list. Trình phát hiện thủy vân dùng thống kê z-test để kiểm tra xem tỷ lệ token thuộc Green list có cao bất thường so với văn bản con người viết hay không.",
        "tags": "ai-ethics,watermarking,llm-safety,detection"
    },
    {
        "slug": "top03-opt-27-dp-composition-theorems",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Theo Định lý Hợp thành Cơ bản (Basic Composition Theorem) của Differential Privacy, nếu ta chạy liên tiếp $k$ thuật toán, mỗi thuật toán đạt $\\epsilon$-DP độc lập, thì hệ thống tổng thể đạt mức bảo mật riêng tư nào?",
        "options": [
            [
                "A",
                "$$k \\cdot \\epsilon$$\\text{-DP}"
            ],
            [
                "B",
                "$$\\epsilon$$\\text{-DP}"
            ],
            [
                "C",
                "$$\\epsilon^k$$\\text{-DP}"
            ],
            [
                "D",
                "$$\\frac{\\epsilon}{k}$$\\text{-DP}"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Basic composition cộng tuyến tính ngân sách riêng tư: sum epsilon_i = k epsilon. Định lý Advanced Composition có thể thu hẹp mức suy giảm về O(sqrt{k} epsilon) với thêm một epsilon_0 nhỏ.",
        "tags": "ai-ethics,differential-privacy,composition-theorem"
    },
    {
        "slug": "top03-opt-28-gradient-clipping-norm-formula",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Cơ bản",
        "question": "Trong tối ưu hóa mô hình ngôn ngữ và DP-SGD, phép cắt gradient theo chuẩn (Gradient Clipping by Global Norm) với ngưỡng $C$ biến đổi vector gradient $\\mathbf{g}$ theo công thức:",
        "options": [
            [
                "A",
                "$$\\mathbf{g} \\leftarrow \\mathbf{g} \\cdot \\min\\left(1, \\frac{C}{\\|\\mathbf{g}\\|_2}\\right)$$"
            ],
            [
                "B",
                "$$\\mathbf{g} \\leftarrow \\text{clip}(\\mathbf{g}, -C, C)$$"
            ],
            [
                "C",
                "$$\\mathbf{g} \\leftarrow \\mathbf{g} / C$$"
            ],
            [
                "D",
                "$$\\mathbf{g} \\leftarrow C \\cdot \\frac{\\mathbf{g}}{\\|\\mathbf{g}\\|_2}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Nếu ||g||_2 <= C, gradient giữ nguyên. Nếu ||g||_2 > C, gradient được co lại theo cùng hướng với độ dài đúng bằng C, bảo toàn góc và hướng đi của gradient.",
        "tags": "optimization,gradient-clipping,dp-sgd,deep-learning"
    },
    {
        "slug": "top03-opt-29-disparate-impact-four-fifths-rule",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Trung bình",
        "question": "Quy tắc Bốn phần năm (Four-Fifths Rule hay 80% Rule) của Ủy ban Cơ hội Việc làm Bình đẳng Mỹ (EEOC) xác định một hệ thống AI tuyển dụng có hành vi Phân biệt Tác động (Disparate Impact) bất hợp pháp khi:",
        "options": [
            [
                "A",
                "Tỷ lệ trúng tuyển của nhóm thiểu số nhỏ hơn $80\\%$ (tức $< 4/5$) so với tỷ lệ trúng tuyển của nhóm có tỷ lệ cao nhất."
            ],
            [
                "B",
                "Tỷ lệ trúng tuyển của nhóm thiểu số dưới $50\\%$."
            ],
            [
                "C",
                "Mô hình sai trên $20\\%$ số mẫu."
            ],
            [
                "D",
                "Tập dữ liệu huấn luyện có trên $80\\%$ là nam giới."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Disparate Impact Ratio = Selection Rate (Nhóm được bảo vệ) / Selection Rate (Nhóm đối chứng). Nếu tỷ lệ này < 0.8 (80%), hệ thống bị coi là có bằng chứng ban đầu về phân biệt đối xử.",
        "tags": "ai-ethics,disparate-impact,four-fifths-rule,legal-compliance"
    },
    {
        "slug": "top03-opt-30-model-collapse-synthetic-training",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Tối ưu hóa & Đạo đức AI",
        "difficulty": "Nâng cao",
        "question": "Hiện tượng Sụp đổ Mô hình (Model Collapse, Shumailov et al., 2024) xảy ra khi các thế hệ mô hình ngôn ngữ lớn được huấn luyện lặp đi lặp lại trên dữ liệu do chính AI tạo ra (Synthetic Data) có biểu hiện đặc trưng là:",
        "options": [
            [
                "A",
                "Phần đuôi của phân phối dữ liệu (các sự kiện hiếm, kiến thức ít gặp) dần biến mất hoàn toàn, phương sai của mô hình sụp giảm và các thế hệ sau chỉ sinh ra các văn bản lặp lại vô nghĩa."
            ],
            [
                "B",
                "Mô hình trở nên thông minh vượt bậc."
            ],
            [
                "C",
                "Tốc độ huấn luyện của mô hình tăng gấp 10 lần."
            ],
            [
                "D",
                "Mô hình tự động học được mọi ngôn ngữ trên thế giới."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Dữ liệu sinh ra bởi mô hình mang sai số thống kê. Qua nhiều thế hệ huấn luyện lặp vòng, sai số tích lũy làm suy thoái thông tin, triệt tiêu các mẫu ở đuôi phân phối (Late-stage model collapse).",
        "tags": "ai-ethics,model-collapse,synthetic-data,ai-safety"
    }
]
