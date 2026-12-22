# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_02_prob
Contains 30 verified questions with LaTeX math.
"""

TOPIC_02_QUESTIONS = [
    {
        "slug": "top02-prob-01-union-bound-boole",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Bất đẳng thức Boole (Union Bound) cho một tập hợp các biến cố $A_1, A_2, \\dots, A_n$ khẳng định xác suất biến cố hợp $P\\left(\\bigcup_{i=1}^n A_i\\right)$ bị chặn trên bởi:",
        "options": [
            [
                "A",
                "$$\\sum_{i=1}^n P(A_i)$$"
            ],
            [
                "B",
                "$$\\prod_{i=1}^n P(A_i)$$"
            ],
            [
                "C",
                "$$\\max_i P(A_i)$$"
            ],
            [
                "D",
                "$$1 - \\prod_{i=1}^n (1 - P(A_i))$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Union Bound: P(cup A_i) <= sum P(A_i). Bất đẳng thức luôn đúng không cần điều kiện độc lập, được dùng làm nền tảng chứng minh PAC-learning bound.",
        "tags": "probability,union-bound,boole-inequality"
    },
    {
        "slug": "top02-prob-02-beta-binomial-conjugate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Cho mô hình tung đồng xu Bernoulli với xác suất ngửa $\\theta$. Nếu ta chọn tiên nghiệm là $\\text{Beta}(\\alpha, \\beta)$ và quan sát thấy $k$ lần ngửa trong $n$ lần tung, phân phối hậu nghiệm $P(\\theta | k, n)$ là:",
        "options": [
            [
                "A",
                "$$\\text{Beta}(\\alpha + k, \\beta + n - k)$$"
            ],
            [
                "B",
                "$$\\text{Beta}(\\alpha + n, \\beta + k)$$"
            ],
            [
                "C",
                "$$\\text{Binomial}(n, \\theta)$$"
            ],
            [
                "D",
                "$$\\text{Gaussian}\\left(\\frac{k}{n}, \\frac{1}{n}\\right)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "P(theta | data) proportional to theta^{alpha - 1}(1-theta)^{beta - 1} * theta^k (1-theta)^{n - k} = theta^{(alpha + k) - 1} (1-theta)^{(beta + n - k) - 1}, chính là Beta(alpha + k, beta + n - k).",
        "tags": "probability,bayesian,conjugate-prior,beta-binomial"
    },
    {
        "slug": "top02-prob-03-central-limit-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Định lý Giới hạn Trung tâm (CLT) khẳng định rằng trung bình mẫu $\\bar{X}_n = \\frac{1}{n}\\sum_{i=1}^n X_i$ của $n$ biến ngẫu nhiên i.i.d có kỳ vọng $\\mu$ và phương sai hữu hạn $\\sigma^2$ sẽ hội tụ về phân phối nào khi $n \\to \\infty$?",
        "options": [
            [
                "A",
                "$$\\sqrt{n}(\\bar{X}_n - \\mu) \\xrightarrow{d} \\mathcal{N}(0, \\sigma^2)$$"
            ],
            [
                "B",
                "$$\\bar{X}_n \\xrightarrow{d} \\text{Uniform}(0, 1)$$"
            ],
            [
                "C",
                "$$\\bar{X}_n \\xrightarrow{d} \\text{Poisson}(\\mu)$$"
            ],
            [
                "D",
                "$$n(\\bar{X}_n - \\mu) \\xrightarrow{d} \\mathcal{N}(0, \\sigma^2)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo CLT, biến chuẩn hóa (bar{X}_n - mu)/(sigma / sqrt{n}) hội tụ theo phân phối về Gauss chuẩn N(0, 1). Tương đương sqrt{n}(bar{X}_n - mu) -> N(0, sigma^2).",
        "tags": "probability,clt,central-limit-theorem,gaussian"
    },
    {
        "slug": "top02-prob-04-jensen-inequality-convex",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Cho hàm số $g(x)$ là hàm lồi trên miền xác định. Bất đẳng thức Jensen khẳng định:",
        "options": [
            [
                "A",
                "$$g(\\mathbb{E}[X]) \\le \\mathbb{E}[g(X)]$$"
            ],
            [
                "B",
                "$$g(\\mathbb{E}[X]) \\ge \\mathbb{E}[g(X)]$$"
            ],
            [
                "C",
                "$$\\mathbb{E}[g(X)] = g(\\mathbb{E}[X])$$"
            ],
            [
                "D",
                "$$g(\\mathbb{E}[X]) \\le 0$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Với hàm lồi g(x), giá trị của hàm tại kỳ vọng luôn nhỏ hơn hoặc bằng kỳ vọng của hàm g(E[X]) <= E[g(X)]. Áp dụng cho -log(x) suy ra chứng minh ELBO trong VAE và KL divergence >= 0.",
        "tags": "probability,jensen-inequality,convexity"
    },
    {
        "slug": "top02-prob-05-fisher-information-crlb",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Bất đẳng thức Cramér-Rao (CRLB) phát biểu rằng phương sai của mọi ước lượng không chệch $\\hat{\\theta}$ đối với tham số $\\theta$ bị chặn dưới bởi:",
        "options": [
            [
                "A",
                "$$\\text{Var}(\\hat{\\theta}) \\ge \\frac{1}{I(\\theta)}$$ với $I(\\theta)$ là Thông tin Fisher"
            ],
            [
                "B",
                "$$\\text{Var}(\\hat{\\theta}) \\ge I(\\theta)$$"
            ],
            [
                "C",
                "$$\\text{Var}(\\hat{\\theta}) \\le \\frac{1}{I(\\theta)}$$"
            ],
            [
                "D",
                "$$\\text{Var}(\\hat{\\theta}) \\ge \\theta^2$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "CRLB đặt ra giới hạn lý thuyết tối thiểu cho phương sai của ước lượng không chệch: Var(hat{theta}) >= 1 / I(theta). Ước lượng đạt dấu đẳng thức gọi là ước lượng hiệu quả (Efficient estimator).",
        "tags": "statistics,fisher-information,crlb,mle"
    },
    {
        "slug": "top02-prob-06-bias-variance-tradeoff",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Khai triển sai số bình phương trung bình $\\mathbb{E}[(y - \\hat{f}(x))^2]$ của mô hình hồi quy với $y = f(x) + \\epsilon$ ($\\epsilon \\sim \\mathcal{N}(0, \\sigma^2)$) gồm 3 thành phần:",
        "options": [
            [
                "A",
                "$$\\text{Bias}(\\hat{f}(x))^2 + \\text{Var}(\\hat{f}(x)) + \\sigma^2$$ (Độ chệch bình phương + Phương sai + Nhiễu không thể khử)"
            ],
            [
                "B",
                "$$\\text{Bias}(\\hat{f}(x)) + \\text{Var}(\\hat{f}(x))$$"
            ],
            [
                "C",
                "$$\\text{Bias}^2 \\times \\text{Var} + \\sigma^2$$"
            ],
            [
                "D",
                "$$\\text{Var}(\\hat{f}(x)) - \\text{Bias}(\\hat{f}(x))^2$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "E[(y - hat{f})^2] = (f - E[hat{f}])^2 + E[(hat{f} - E[hat{f}])^2] + E[(y - f)^2] = Bias^2 + Variance + Irreducible Error sigma^2.",
        "tags": "machine-learning,bias-variance,generalization"
    },
    {
        "slug": "top02-prob-07-data-processing-inequality",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Cho xích Markov $X \\to Y \\to Z$. Bất đẳng thức Xử lý Dữ liệu (Data Processing Inequality) khẳng định điều gì về thông tin tương hỗ?",
        "options": [
            [
                "A",
                "$$I(X; Y) \\ge I(X; Z)$$ (Quá trình xử lý qua $Y$ không thể làm tăng thông tin về $X$)"
            ],
            [
                "B",
                "$$I(X; Z) \\ge I(X; Y)$$"
            ],
            [
                "C",
                "$$I(X; Y) = I(X; Z)$$"
            ],
            [
                "D",
                "$$I(X; Z) = I(X; Y) + I(Y; Z)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "DPI chứng minh rằng không có thuật toán xử lý nào trên Y có thể tạo thêm thông tin mới về X ngoài thông tin đã có trong Y.",
        "tags": "information-theory,mutual-information,data-processing-inequality"
    },
    {
        "slug": "top02-prob-08-jensen-shannon-properties",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Độ phân kỳ Jensen-Shannon $D_{JS}(P \\parallel Q) = \\frac{1}{2} D_{KL}(P \\parallel M) + \\frac{1}{2} D_{KL}(Q \\parallel M)$ (với $M = \\frac{P + Q}{2}$) có ưu điểm gì vượt trội so với KL-Divergence?",
        "options": [
            [
                "A",
                "Có tính đối xứng $D_{JS}(P \\parallel Q) = D_{JS}(Q \\parallel P)$, bị chặn trong đoạn $[0, \\log 2]$, và căn bậc hai $\\sqrt{D_{JS}}$ là một metric khoảng cách chuẩn."
            ],
            [
                "B",
                "Luôn bằng 0 với mọi phân phối."
            ],
            [
                "C",
                "Không cần điều kiện phân phối xác suất phải chuẩn hóa."
            ],
            [
                "D",
                "Có thể nhận giá trị âm."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "JSD khắc phục tính bất đối xứng và giá trị vô hạn của KL khi support không giao nhau. sqrt(JSD) thỏa mãn bất đẳng thức tam giác.",
        "tags": "information-theory,jensen-shannon,kl-divergence,metric"
    },
    {
        "slug": "top02-prob-09-type-i-type-ii-errors",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Trong kiểm định giả thuyết thống kê giữa $H_0$ và $H_1$, sai lầm loại II (Type II Error, ký hiệu $\\beta$) là:",
        "options": [
            [
                "A",
                "Chấp nhận giả thuyết $H_0$ khi thực tế $H_0$ là SAI (Bỏ sót phát hiện)"
            ],
            [
                "B",
                "Bác bỏ giả thuyết $H_0$ khi thực tế $H_0$ là ĐÚNG (Dương tính giả)"
            ],
            [
                "C",
                "Bác bỏ cả hai giả thuyết"
            ],
            [
                "D",
                "Xác suất thống kê kiểm định vượt quá 1"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Type I error (alpha): False Positive (bác bỏ H0 đúng). Type II error (beta): False Negative (chấp nhận H0 sai). Lực lượng kiểm định (Power) = 1 - beta.",
        "tags": "statistics,hypothesis-testing,type-i-error,type-ii-error"
    },
    {
        "slug": "top02-prob-10-p-value-exact-meaning",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Định nghĩa chuẩn xác của giá trị $p$-value trong kiểm định giả thuyết là:",
        "options": [
            [
                "A",
                "Xác suất thu được một giá trị thống kê kiểm định cực đoan bằng hoặc hơn giá trị quan sát được, giả sử rằng giả thuyết không $H_0$ là ĐÚNG."
            ],
            [
                "B",
                "Xác suất để giả thuyết không $H_0$ là đúng."
            ],
            [
                "C",
                "Xác suất để giả thuyết đối $H_1$ là sai."
            ],
            [
                "D",
                "Tỷ lệ mẫu quan sát bị nhiễu."
            ]
        ],
        "correctAnswer": "A",
        "explanation": "p-value = P(T >= t_obs | H0). Nó KHÔNG phải là P(H0 | data) - đây là ngụy biện thường gặp của người học thống kê.",
        "tags": "statistics,p-value,hypothesis-testing"
    },
    {
        "slug": "top02-prob-11-fdr-benjamini-hochberg",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Khi kiểm định đồng thời $m$ giả thuyết, quy trình Benjamini-Hochberg kiểm soát tỷ lệ phát hiện sai (False Discovery Rate - FDR) bằng cách so sánh các p-value đã sắp xếp $p_{(1)} \\le p_{(2)} \\le \\dots \\le p_{(m)}$ với ngưỡng nào?",
        "options": [
            [
                "A",
                "$$p_{(i)} \\le \\frac{i}{m} \\alpha$$"
            ],
            [
                "B",
                "$$p_{(i)} \\le \\frac{\\alpha}{m}$$ (hiệu chỉnh Bonferroni)"
            ],
            [
                "C",
                "$$p_{(i)} \\le \\frac{\\alpha}{2^i}$$"
            ],
            [
                "D",
                "$$p_{(i)} \\le \\alpha$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "BH procedure tìm k lớn nhất sao cho p_{(k)} <= (k/m) alpha và bác bỏ k giả thuyết đầu tiên. Phương pháp này ít bảo thủ hơn Bonferroni (alpha / m).",
        "tags": "statistics,fdr,multiple-testing,benjamini-hochberg"
    },
    {
        "slug": "top02-prob-12-mcmc-acceptance-ratio",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Trong thuật toán Metropolis-Hastings để lấy mẫu phân phối $p(x)$ với phân phối đề xuất $q(x'|x)$, xác suất chấp nhận bước nhảy $\\alpha(x, x')$ là:",
        "options": [
            [
                "A",
                "$$\\alpha(x, x') = \\min\\left(1, \\frac{p(x') q(x | x')}{p(x) q(x' | x)}\\right)$$"
            ],
            [
                "B",
                "$$\\alpha(x, x') = \\frac{p(x')}{p(x)}$$"
            ],
            [
                "C",
                "$$\\alpha(x, x') = \\min(1, p(x'))$$"
            ],
            [
                "D",
                "$$\\alpha(x, x') = 1 - \\frac{q(x'|x)}{q(x|x')}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Tỷ lệ alpha đảm bảo điều kiện cân bằng chi tiết p(x) T(x -> x') = p(x') T(x' -> x), bảo đảm p(x) là phân phối dừng duy nhất của xích Markov.",
        "tags": "mcmc,metropolis-hastings,sampling,bayesian"
    },
    {
        "slug": "top02-prob-13-em-algorithm-jensen-bound",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Trong thuật toán Expectation-Maximization (EM), bước E (E-step) tối ưu hóa hàm mục tiêu nào bằng cách áp dụng bất đẳng thức Jensen?",
        "options": [
            [
                "A",
                "Tính kỳ vọng của log-likelihood đầy đủ theo phân phối hậu nghiệm của biến ẩn $Q(Z) = p(Z | X, \\theta^{(t)})$, làm cho hàm cận dưới $L(q, \\theta)$ chạm đúng log-likelihood $\\log p(X | \\theta^{(t)})$"
            ],
            [
                "B",
                "Tối đa hóa trực tiếp hàm log p(X) qua Gradient Descent"
            ],
            [
                "C",
                "Loại bỏ biến ẩn Z ra khỏi dữ liệu"
            ],
            [
                "D",
                "Gán nhãn cứng cho các biến ẩn"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bước E thiết lập q(Z) = p(Z|X, theta) làm triệt tiêu số hạng KL(q || p), đưa cận dưới ELBO tiếp xúc hoàn hảo với log-likelihood tại theta hiện tại.",
        "tags": "statistics,em-algorithm,latent-variables,gmm"
    },
    {
        "slug": "top02-prob-14-markov-chebyshev-inequality",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Bất đẳng thức Chebyshev $P(|X - \\mu| \\ge k\\sigma) \\le \\frac{1}{k^2}$ được suy ra trực tiếp từ bất đẳng thức Markov áp dụng cho biến ngẫu nhiên nào?",
        "options": [
            [
                "A",
                "$Y = (X - \\mu)^2$ với hằng số $a = k^2\\sigma^2$"
            ],
            [
                "B",
                "$Y = |X - \\mu|$ với hằng số $a = k\\sigma$"
            ],
            [
                "C",
                "$Y = e^{X}$"
            ],
            [
                "D",
                "$Y = X^2$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức Markov P(Y >= a) <= E[Y]/a cho Y = (X - mu)^2 >= 0 và a = k^2 sigma^2 suy ra P((X - mu)^2 >= k^2 sigma^2) <= sigma^2 / (k^2 sigma^2) = 1/k^2.",
        "tags": "probability,chebyshev,markov-inequality"
    },
    {
        "slug": "top02-prob-15-chi-square-contingency-table",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Trong kiểm định Chi-bình phương về tính độc lập trên bảng ngẫu nhiên Contingency Table có $r$ hàng và $c$ cột, bậc tự do (Degrees of Freedom) bằng:",
        "options": [
            [
                "A",
                "$$(r - 1)(c - 1)$$"
            ],
            [
                "B",
                "$$r \\times c - 1$$"
            ],
            [
                "C",
                "$$r + c - 2$$"
            ],
            [
                "D",
                "$$r \\times c$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Mỗi hàng có r-1 giá trị tự do (tổng hàng cố định), mỗi cột có c-1 giá trị tự do. Tổng số bậc tự do là (r - 1)(c - 1).",
        "tags": "statistics,chi-square,contingency-table,degrees-of-freedom"
    },
    {
        "slug": "top02-prob-16-hoeffding-inequality-pac",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Cho $X_1, \\dots, X_n$ là các biến ngẫu nhiên i.i.d bị chặn trong đoạn $[a, b]$ có trung bình mẫu $\\bar{X}_n$. Bất đẳng thức Hoeffding phát biểu rằng $P(\\bar{X}_n - \\mathbb{E}[X] \\ge \\epsilon)$ bị chặn trên bởi:",
        "options": [
            [
                "A",
                "$$\\exp\\left(-\\frac{2n\\epsilon^2}{(b - a)^2}\\right)$$"
            ],
            [
                "B",
                "$$\\frac{(b - a)^2}{n\\epsilon^2}$$"
            ],
            [
                "C",
                "$$\\exp\\left(-\\frac{n\\epsilon}{b - a}\\right)$$"
            ],
            [
                "D",
                "$$\\frac{1}{n\\epsilon}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bất đẳng thức Hoeffding cung cấp chặn đuôi phân phối hàm mũ (exponential tail bound), là hòn đá tảng trong chứng minh lý thuyết học thống kê (PAC learning).",
        "tags": "probability,hoeffding,concentration-inequality,pac-learning"
    },
    {
        "slug": "top02-prob-17-poisson-binomial-limit",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Phân phối Poisson $\\text{Pois}(\\lambda)$ là dạng giới hạn của phân phối Nhị thức $\\text{Binomial}(n, p)$ trong điều kiện nào?",
        "options": [
            [
                "A",
                "$$n \\to \\infty, p \\to 0$$ sao cho tích $np = \\lambda$ không đổi"
            ],
            [
                "B",
                "$$n \\to \\infty, p \\to 1$$"
            ],
            [
                "C",
                "$$n \\to 0, p \\to 0.5$$"
            ],
            [
                "D",
                "$$n = 1$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Poisson (Luật số hiếm): Khi số phép thử n rất lớn và xác suất thành công p rất nhỏ sao cho np = lambda, Binomial(n, p) hội tụ về Poisson(lambda).",
        "tags": "probability,poisson,binomial,limit-theorem"
    },
    {
        "slug": "top02-prob-18-law-of-total-variance",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Định lý Phương sai Toàn phần (Law of Total Variance) phát biểu quan hệ giữa phương sai và kỳ vọng có điều kiện là:",
        "options": [
            [
                "A",
                "$$\\text{Var}(Y) = \\mathbb{E}[\\text{Var}(Y|X)] + \\text{Var}(\\mathbb{E}[Y|X])$$"
            ],
            [
                "B",
                "$$\\text{Var}(Y) = \\mathbb{E}[\\text{Var}(Y|X)] - \\text{Var}(\\mathbb{E}[Y|X])$$"
            ],
            [
                "C",
                "$$\\text{Var}(Y) = \\text{Var}(\\mathbb{E}[Y|X])$$"
            ],
            [
                "D",
                "$$\\text{Var}(Y) = \\mathbb{E}[Y^2] - \\mathbb{E}[X^2]$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Var(Y) = E[Var(Y|X)] (phương sai không giải thích được) + Var(E[Y|X]) (phương sai giải thích được bởi X). Đây là cơ sở của chỉ số R^2 trong hồi quy.",
        "tags": "probability,total-variance,conditional-expectation"
    },
    {
        "slug": "top02-prob-19-multivariate-gaussian-conditional",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Cho vector Gauss $\\begin{bmatrix} X_1 \\\\ X_2 \\end{bmatrix} \\sim \\mathcal{N}\\left(\\begin{bmatrix} \\mu_1 \\\\ \\mu_2 \\end{bmatrix}, \\begin{bmatrix} \\Sigma_{11} & \\Sigma_{12} \\\\ \\Sigma_{21} & \\Sigma_{22} \\end{bmatrix}\\right)$. Phân phối có điều kiện $X_1 | X_2 = x_2$ có kỳ vọng là:",
        "options": [
            [
                "A",
                "$$\\mu_1 + \\Sigma_{12} \\Sigma_{22}^{-1} (x_2 - \\mu_2)$$"
            ],
            [
                "B",
                "$$\\mu_1 + \\Sigma_{21} (x_2 - \\mu_2)$$"
            ],
            [
                "C",
                "$$\\mu_1 - \\Sigma_{12} \\Sigma_{11}^{-1} x_2$$"
            ],
            [
                "D",
                "$$\\mu_1$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Kỳ vọng có điều kiện E[X1|X2=x2] = mu_1 + Sigma_{12} Sigma_{22}^-1 (x2 - mu_2) và phương sai là Schur complement: Sigma_{11} - Sigma_{12} Sigma_{22}^-1 Sigma_{21}. Đây là công thức của Gaussian Process Regression.",
        "tags": "probability,gaussian-process,multivariate-normal,conditioning"
    },
    {
        "slug": "top02-prob-20-differential-entropy-gaussian",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Entropy vi phân của biến ngẫu nhiên liên tục 1 chiều $X \\sim \\mathcal{N}(\\mu, \\sigma^2)$ bằng:",
        "options": [
            [
                "A",
                "$$\\frac{1}{2} \\ln(2\\pi e \\sigma^2)$$"
            ],
            [
                "B",
                "$$\\ln(\\sigma)$$"
            ],
            [
                "C",
                "$$\\frac{1}{2} \\ln(2\\pi \\sigma^2)$$"
            ],
            [
                "D",
                "$$\\sigma^2$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "h(X) = -int p(x) ln p(x) dx = 1/2 ln(2 pi sigma^2) + E[(X - mu)^2 / (2 sigma^2)] = 1/2 ln(2 pi sigma^2) + 1/2 = 1/2 ln(2 pi e sigma^2). Phân phối Gauss tối đa hóa entropy trong các phân phối cùng phương sai.",
        "tags": "information-theory,differential-entropy,gaussian"
    },
    {
        "slug": "top02-prob-21-exponential-memoryless",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Tính chất không nhớ (Memoryless Property) của phân phối Mũ $X \\sim \\text{Exp}(\\lambda)$ phát biểu rằng với mọi $s, t > 0$:",
        "options": [
            [
                "A",
                "$$P(X > s + t \\mid X > s) = P(X > t)$$"
            ],
            [
                "B",
                "$$P(X > s + t) = P(X > s) + P(X > t)$$"
            ],
            [
                "C",
                "$$P(X < t \\mid X > s) = P(X < s)$$"
            ],
            [
                "D",
                "$$\\mathbb{E}[X \\mid X > s] = s$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "P(X > s + t | X > s) = e^{-lambda(s + t)} / e^{-lambda s} = e^{-lambda t} = P(X > t). Phân phối mũ là phân phối liên tục duy nhất có tính chất không nhớ.",
        "tags": "probability,exponential-distribution,memoryless"
    },
    {
        "slug": "top02-prob-22-neyman-pearson-lemma",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Bổ đề Neyman-Pearson khẳng định rằng đối với bài toán kiểm định hai giả thuyết đơn giản $H_0: \\theta = \\theta_0$ vs $H_1: \\theta = \\theta_1$, kiểm định mạnh nhất (Most Powerful Test) ở mức ý nghĩa $\\alpha$ là kiểm định dựa trên:",
        "options": [
            [
                "A",
                "Tỷ số hợp lý (Likelihood Ratio $\\Lambda(x) = \\frac{L(\\theta_1; x)}{L(\\theta_0; x)}$) vượt quá ngưỡng hằng số $k$"
            ],
            [
                "B",
                "Khoảng cách Euclid giữa mẫu và trung bình"
            ],
            [
                "C",
                "Số lượng mẫu lớn hơn 100"
            ],
            [
                "D",
                "Độ chệch bình phương cực tiểu"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Bổ đề Neyman-Pearson chứng minh kiểm định tỷ số hợp lý (LRT) đạt lực lượng kiểm định 1 - beta lớn nhất trong mọi kiểm định có cùng mức ý nghĩa alpha.",
        "tags": "statistics,neyman-pearson,hypothesis-testing,likelihood-ratio"
    },
    {
        "slug": "top02-prob-23-beta-distribution-mean-variance",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Kỳ vọng của biến ngẫu nhiên tuân theo phân phối Beta $X \\sim \\text{Beta}(\\alpha, \\beta)$ bằng:",
        "options": [
            [
                "A",
                "$$\\frac{\\alpha}{\\alpha + \\beta}$$"
            ],
            [
                "B",
                "$$\\frac{\\alpha}{\\beta}$$"
            ],
            [
                "C",
                "$$\\frac{\\alpha + \\beta}{2}$$"
            ],
            [
                "D",
                "$$\\frac{1}{\\alpha + \\beta}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "E[X] = int x p(x) dx = B(alpha + 1, beta) / B(alpha, beta) = alpha / (alpha + beta). Phân phối Beta thường dùng mô hình hóa xác suất thành công.",
        "tags": "probability,beta-distribution,expectation"
    },
    {
        "slug": "top02-prob-24-law-iterated-expectations",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Định lý Kỳ vọng Lặp (Law of Iterated Expectations hay Tower Property) khẳng định:",
        "options": [
            [
                "A",
                "$$\\mathbb{E}[\\mathbb{E}[Y \\mid X]] = \\mathbb{E}[Y]$$"
            ],
            [
                "B",
                "$$\\mathbb{E}[Y \\mid X] = \\mathbb{E}[Y]$$"
            ],
            [
                "C",
                "$$\\mathbb{E}[XY] = \\mathbb{E}[X]\\mathbb{E}[Y]$$"
            ],
            [
                "D",
                "$$\\mathbb{E}[Y \\mid X] = \\mathbb{E}[X \\mid Y]$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Kỳ vọng toàn phần của kỳ vọng có điều kiện bằng chính kỳ vọng không điều kiện E[E[Y|X]] = E[Y].",
        "tags": "probability,conditional-expectation,tower-property"
    },
    {
        "slug": "top02-prob-25-dirichlet-multinomial-conjugate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Phân phối Dirichlet $\\text{Dir}(\\mathbf{\\alpha})$ là phân phối tiên nghiệm liên hợp (Conjugate Prior) cho phân phối nào trong mô hình chủ đề LDA (Latent Dirichlet Allocation)?",
        "options": [
            [
                "A",
                "Phân phối Đa thức (Multinomial / Categorical distribution)"
            ],
            [
                "B",
                "Phân phối Gauss đa chiều"
            ],
            [
                "C",
                "Phân phối Poisson"
            ],
            [
                "D",
                "Phân phối Nhị thức âm"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Dirichlet là dạng tổng quát hóa của Beta cho K chiều nằm trên simplex sum p_k = 1. Là tiên nghiệm liên hợp tự nhiên cho Categorical / Multinomial.",
        "tags": "probability,dirichlet,multinomial,lda,bayesian"
    },
    {
        "slug": "top02-prob-26-gamma-poisson-conjugate",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Phân phối tiên nghiệm liên hợp cho tham số tỷ lệ $\\lambda$ của phân phối Poisson là phân phối nào?",
        "options": [
            [
                "A",
                "Phân phối Gamma"
            ],
            [
                "B",
                "Phân phối Gauss"
            ],
            [
                "C",
                "Phân phối Beta"
            ],
            [
                "D",
                "Phân phối Cauchy"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Hàm hợp lý của Poisson tỷ lệ với lambda^{sum x} e^{-n lambda}. Tiên nghiệm Gamma(alpha, beta) proportional to lambda^{alpha - 1} e^{-beta lambda}, sinh ra hậu nghiệm Gamma(alpha + sum x, beta + n).",
        "tags": "probability,gamma-distribution,poisson,conjugate-prior"
    },
    {
        "slug": "top02-prob-27-markov-chain-stationary-distribution",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Phân phối dừng (Stationary Distribution) $\\mathbf{\\pi}$ của xích Markov với ma trận chuyển trạng thái $\\mathbf{P}$ thỏa mãn hệ phương trình:",
        "options": [
            [
                "A",
                "$$\\mathbf{\\pi}^T \\mathbf{P} = \\mathbf{\\pi}^T$$ và $\\sum \\pi_i = 1$"
            ],
            [
                "B",
                "$$\\mathbf{P}\\mathbf{\\pi} = \\mathbf{0}$$"
            ],
            [
                "C",
                "$$\\mathbf{\\pi}^T \\mathbf{P}^2 = \\mathbf{0}$$"
            ],
            [
                "D",
                "$$\\mathbf{\\pi} = \\mathbf{P}\\mathbf{1}$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Phân phối dừng không đổi sau bước chuyển: pi^T P = pi^T. Đây chính là vector riêng trái ứng với trị riêng lambda = 1 của ma trận ngẫu nhiên P.",
        "tags": "probability,markov-chain,stationary-distribution"
    },
    {
        "slug": "top02-prob-28-sklar-copula-theorem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Nâng cao",
        "question": "Định lý Sklar trong lý thuyết Copula khẳng định rằng mọi hàm phân phối tích lũy đồng thời $F(x_1, \\dots, x_d)$ đều có thể phân tích thành:",
        "options": [
            [
                "A",
                "$$F(x_1, \\dots, x_d) = C(F_1(x_1), \\dots, F_d(x_d))$$ với $C$ là một Copula duy nhất nối các hàm phân phối biên $F_i$"
            ],
            [
                "B",
                "$$F(x_1, \\dots, x_d) = \\prod_{i=1}^d F_i(x_i)$$"
            ],
            [
                "C",
                "$$F(x_1, \\dots, x_d) = \\sum_{i=1}^d F_i(x_i)$$"
            ],
            [
                "D",
                "$$F(x_1, \\dots, x_d) = \\max_i F_i(x_i)$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Định lý Sklar cho phép tách cấu trúc phụ thuộc (Copula C) ra khỏi các phân phối biên F_i, mô hình hóa phụ thuộc phi tuyến trong dữ liệu đa chiều.",
        "tags": "probability,copula,sklar-theorem,dependence"
    },
    {
        "slug": "top02-prob-29-brier-score-calibration",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Cơ bản",
        "question": "Điểm số Brier (Brier Score) $\\text{BS} = \\frac{1}{N}\\sum_{t=1}^N (f_t - o_t)^2$ đánh giá chất lượng của dự đoán xác suất $f_t \\in [0, 1]$ đối với kết quả thực tế $o_t \\in \\{0, 1\\}$. Mô hình hoàn hảo đạt điểm Brier bằng:",
        "options": [
            [
                "A",
                "$$0$$"
            ],
            [
                "B",
                "$$1$$"
            ],
            [
                "C",
                "$$0.5$$"
            ],
            [
                "D",
                "$$-1$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Brier Score là MSE giữa xác suất dự báo và nhãn nhị phân. Điểm càng thấp càng tốt, điểm 0 biểu thị độ chuẩn xác tuyệt đối và hiệu chỉnh hoàn hảo.",
        "tags": "statistics,brier-score,calibration,probabilistic-forecast"
    },
    {
        "slug": "top02-prob-30-bonferroni-fwre",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xác suất & Thống kê",
        "difficulty": "Trung bình",
        "question": "Hiệu chỉnh Bonferroni kiểm soát sai số loại I trên toàn bộ họ kiểm định (Family-Wise Error Rate - FWER) $\\le \\alpha$ cho $m$ kiểm định độc lập hoặc phụ thuộc bằng cách đặt ngưỡng ý nghĩa cho mỗi kiểm định đơn lẻ là:",
        "options": [
            [
                "A",
                "$$\\alpha_{\\text{single}} = \\frac{\\alpha}{m}$$"
            ],
            [
                "B",
                "$$\\alpha_{\\text{single}} = \\alpha^m$$"
            ],
            [
                "C",
                "$$\\alpha_{\\text{single}} = m \\alpha$$"
            ],
            [
                "D",
                "$$\\alpha_{\\text{single}} = 1 - (1 - \\alpha)^m$$"
            ]
        ],
        "correctAnswer": "A",
        "explanation": "Theo Union Bound: FWER = P(cup {T_i sai}) <= sum P(T_i sai) = m * (alpha / m) = alpha. Phương pháp đảm bảo FWER <= alpha với mọi cấu trúc tương quan.",
        "tags": "statistics,bonferroni,fwer,multiple-testing"
    }
]
