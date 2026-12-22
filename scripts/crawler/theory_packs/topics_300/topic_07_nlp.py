# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_07_nlp
Contains 30 verified questions with LaTeX math.
"""

TOPIC_07_QUESTIONS = [
    {
        "slug": "top07-nlp-01-perplexity-formula",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Language Modeling",
            "Perplexity",
            "Cross-Entropy"
        ],
        "difficulty": 3,
        "question": "Cho một mô hình ngôn ngữ gán xác suất $P(w_1, w_2, \\dots, w_N)$ cho chuỗi văn bản gồm $N$ từ. Độ rối rắm (Perplexity - PPL) của mô hình trên chuỗi này được định nghĩa toán học như thế nào và mối quan hệ của nó với hàm mất mát Cross-Entropy trung bình $H$ là gì?",
        "options": [
            [
                "A",
                "$\\text{PPL} = \\exp(H) = \\left( \\prod_{i=1}^N P(w_i | w_{<i}) \\right)^{-\\frac{1}{N}}$, đại diện cho số lượng từ phân vân tương đương hiệu dụng mà mô hình phải lựa chọn tại mỗi vị trí"
            ],
            [
                "B",
                "$\\text{PPL} = \\frac{1}{N} \\sum_{i=1}^N -\\log_2 P(w_i | w_{<i})$"
            ],
            [
                "C",
                "$\\text{PPL} = 1 - \\prod_{i=1}^N P(w_i | w_{<i})$"
            ],
            [
                "D",
                "$\\text{PPL} = \\sqrt{\\frac{1}{N} \\sum (P(w_i) - 1)^2}$"
            ]
        ],
        "correct": "A",
        "explanation": "Perplexity là hàm mũ cơ số $e$ (hoặc 2 tùy cơ số logarit) của mất mát cross-entropy trung bình trên mỗi token: $H = -\\frac{1}{N} \\sum_{i=1}^N \\ln P(w_i | w_{<i}) \\implies \\text{PPL} = e^H = \\left( \\prod_{i=1}^N P(w_i | w_{<i}) \\right)^{-1/N}$. Về mặt xác suất, perplexity có thể giải thích trực quan là kích thước tương đương của tập từ vựng mà mô hình phải tung xúc xắc đều để đoán từ tiếp theo. PPL càng thấp chứng tỏ mô hình dự đoán càng chính xác và tự tin."
    },
    {
        "slug": "top07-nlp-02-word2vec-negative-sampling-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Word2Vec",
            "Negative Sampling",
            "Skip-gram"
        ],
        "difficulty": 4,
        "question": "Trong mô hình Word2Vec Skip-gram với kỹ thuật Lấy mẫu âm tính (Negative Sampling - Mikolov et al., NeurIPS 2013), hàm mục tiêu tối đa hóa cho một cặp từ trung tâm $w$ và từ ngữ cảnh $c$ với $k$ mẫu âm được rút từ phân phối unigram mũ $3/4$ là gì?",
        "options": [
            [
                "A",
                "$\\log \\sigma(v'_c \\cdot v_w) + \\sum_{i=1}^k \\mathbb{E}_{w_i \\sim P_n(w)} [\\log \\sigma(-v'_{w_i} \\cdot v_w)]$"
            ],
            [
                "B",
                "$\\log \\frac{\\exp(v'_c \\cdot v_w)}{\\sum_{i=1}^k \\exp(v'_{w_i} \\cdot v_w)}$"
            ],
            [
                "C",
                "$\\sigma(v'_c \\cdot v_w) - \\sum_{i=1}^k \\sigma(v'_{w_i} \\cdot v_w)$"
            ],
            [
                "D",
                "$\\log \\sigma(v'_c \\cdot v_w) + k \\log (1 - \\sigma(v'_c \\cdot v_w))$"
            ]
        ],
        "correct": "A",
        "explanation": "Kỹ thuật Negative Sampling xấp xỉ phân phối Softmax trên toàn bộ từ vựng $V$ bằng bài toán phân loại nhị phân logistic. Mục tiêu là phân biệt cặp ngữ cảnh thật $(w, c)$ với $k$ cặp ngữ cảnh giả $(w, w_i)$ rút từ phân phối $P_n(w) \\propto U(w)^{0.75}$. Với nhãn thật $y=1$ cho $(w, c)$ và $y=0$ cho các mẫu âm, hàm log-likelihood là $\\log \\sigma(v'_c \\cdot v_w) + \\sum_{i=1}^k \\log (1 - \\sigma(v'_{w_i} \\cdot v_w))$. Do $1 - \\sigma(z) = \\sigma(-z)$, biểu thức trở thành $\\log \\sigma(v'_c \\cdot v_w) + \\sum_{i=1}^k \\log \\sigma(-v'_{w_i} \\cdot v_w)$."
    },
    {
        "slug": "top07-nlp-03-glove-objective-function",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "GloVe",
            "Co-occurrence Matrix",
            "Word Embeddings"
        ],
        "difficulty": 4,
        "question": "Mô hình GloVe (Pennington et al., EMNLP 2014) tối ưu hóa hàm mất mát bình phương có trọng số $J = \\sum_{i, j=1}^V f(X_{ij}) (w_i^T \\tilde{w}_j + b_i + \\tilde{b}_j - \\log X_{ij})^2$. Hàm trọng số $f(X_{ij}) = \\min(1, (X_{ij} / x_{\\max})^\\alpha)$ với $\\alpha = 0.75$ được thiết kế nhằm thỏa mãn các tiêu chí giải tích nào?",
        "options": [
            [
                "A",
                "$f(0) = 0$ để tránh kỳ dị $\\log(0)$; $f(x)$ không tăng khi $x$ lớn để ngăn chặn các từ đồng xuất hiện quá thường xuyên (như stop words) áp đảo hàm mất mát; và gán trọng số phù hợp cho các cặp từ hiếm"
            ],
            [
                "B",
                "Làm cho ma trận hiệp phương sai của vector từ trở thành ma trận trực giao"
            ],
            [
                "C",
                "Loại bỏ hoàn toàn các cặp từ có số lần xuất hiện nhỏ hơn 100"
            ],
            [
                "D",
                "Ép các vector từ có độ dài chuẩn L2 bằng 1"
            ]
        ],
        "correct": "A",
        "explanation": "Hàm trọng số $f(x)$ trong GloVe phải thỏa mãn 3 nguyên lý: (1) $f(0) = 0$ và $\\lim_{x \\to 0} f(x) \\log^2 x = 0$ để khi $X_{ij} = 0$, số hạng mất mát không bị phân kỳ do $\\log(0)$; (2) $f(x)$ là hàm không giảm để các cặp từ xuất hiện nhiều hơn có trọng số lớn hơn; (3) $f(x)$ tương đối nhỏ đối với các giá trị $x$ cực lớn (bị chặn trên bởi 1 khi $x \\ge x_{\\max} = 100$), giúp các từ phổ biến như 'the', 'is' không chi phối toàn bộ hàm mục tiêu."
    },
    {
        "slug": "top07-nlp-04-fasttext-subword-embeddings",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "FastText",
            "Subword",
            "OOV"
        ],
        "difficulty": 3,
        "question": "Ưu thế kỹ thuật then chốt của FastText (Bojanowski et al., TACL 2017) so với Word2Vec tiêu chuẩn khi xử lý các từ hiếm và từ chưa từng thấy trong từ điển huấn luyện (Out-Of-Vocabulary - OOV) là gì?",
        "options": [
            [
                "A",
                "Biểu diễn mỗi từ bằng tổng vector của chính từ đó và tất cả các n-gram ký tự con (character n-grams) của nó; vector của từ OOV có thể được tổng hợp từ các n-gram con đã biết"
            ],
            [
                "B",
                "Sử dụng mạng LSTM hai chiều để mã hóa từng ký tự"
            ],
            [
                "C",
                "Gán ngẫu nhiên một vector phân phối Gauss cho mọi từ OOV"
            ],
            [
                "D",
                "Loại bỏ tất cả các từ không nằm trong top 50,000 từ phổ biến nhất"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Word2Vec, mỗi từ là một đơn vị nguyên tử độc lập; nếu gặp từ mới trong lúc kiểm thử, mô hình hoàn toàn không thể gán vector có nghĩa. FastText bao bọc từ bằng ký hiệu đặc biệt `<` và `>`, sau đó phân rã từ thành các character n-grams (ví dụ 3-gram đến 6-gram). Vector của từ $w$ là tổng các vector biểu diễn của tập các n-gram ký tự con $\\mathcal{G}_w$: $v_w = \\sum_{g \\in \\mathcal{G}_w} z_g$. Nhờ vậy, ngay cả khi từ chưa từng xuất hiện, các tiếp đầu ngữ/tiếp vĩ ngữ chia sẻ chung vẫn cho phép tạo ra biểu diễn ngữ nghĩa chính xác."
    },
    {
        "slug": "top07-nlp-05-bpe-tokenization-algorithm",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Tokenization",
            "BPE",
            "Subword"
        ],
        "difficulty": 3,
        "question": "Thuật toán mã hóa theo cặp byte (Byte-Pair Encoding - BPE, Sennrich et al., ACL 2016) xây dựng từ điển subword theo quy trình lặp nào?",
        "options": [
            [
                "A",
                "Bắt đầu với từ điển gồm các ký tự đơn lẻ, lặp lại việc tìm cặp ký hiệu liền kề xuất hiện thường xuyên nhất trong kho ngữ liệu và hợp nhất chúng thành một ký hiệu mới cho đến khi đạt kích thước từ điển mong muốn"
            ],
            [
                "B",
                "Cắt từ điển theo tần suất giảm dần của các từ nguyên vẹn"
            ],
            [
                "C",
                "Huấn luyện một mô hình ngôn ngữ n-gram và cắt tỉa theo tiêu chí giảm thiểu độ phức tạp Unigram"
            ],
            [
                "D",
                "Phân tích cú pháp cây ngữ pháp theo thuật toán CYK"
            ]
        ],
        "correct": "A",
        "explanation": "BPE là một thuật toán nén dữ liệu được chuyển biến thành bộ phân tách từ vựng: (1) Khởi tạo từ điển bằng tất cả các ký tự/byte đơn lẻ; (2) Đếm tần suất xuất hiện của mọi cặp ký hiệu liền kề trong toàn bộ ngữ liệu huấn luyện; (3) Hợp nhất cặp có tần suất cao nhất thành một token mới và thêm vào từ điển; (4) Lặp lại bước 2-3 cho đến khi đạt số lần hợp nhất (merge operations) hoặc kích thước từ điển mong muốn. Khi suy luận, BPE duyệt và hợp nhất theo đúng thứ tự các quy tắc đã học."
    },
    {
        "slug": "top07-nlp-06-okapi-bm25-saturation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Information Retrieval",
            "BM25",
            "TF-IDF"
        ],
        "difficulty": 4,
        "question": "Trong công thức xếp hạng tìm kiếm Okapi BM25, thành phần tần suất thuật ngữ có dạng $\\frac{f(q_i, D) (k_1 + 1)}{f(q_i, D) + k_1 (1 - b + b \\frac{|D|}{\\text{avgdl}})}$. Tham số $k_1$ đóng vai trò giải tích gì trong việc kiểm soát hàm trọng số tần suất?",
        "options": [
            [
                "A",
                "Xác định giới hạn bão hòa của tần suất thuật ngữ (Term Frequency Saturation); khi $f(q_i, D) \\to \\infty$, điểm số tiệm cận mức trần $(k_1 + 1)$, ngăn chặn việc nhồi nhét từ khóa làm thổi phồng điểm số"
            ],
            [
                "B",
                "Quy định tỷ lệ phần trăm các tài liệu bị loại bỏ khỏi danh sách tìm kiếm"
            ],
            [
                "C",
                "Khống chế độ dài tối đa của tài liệu được phép tính điểm"
            ],
            [
                "D",
                "Đo lường mức độ tương quan ngữ nghĩa giữa các từ đồng nghĩa"
            ]
        ],
        "correct": "A",
        "explanation": "Trong TF-IDF truyền thống, hàm $\\text{TF}$ tăng tuyến tính hoặc theo $\\log(1 + \\text{TF})$, vẫn có thể tăng vô hạn nếu một từ lặp lại hàng nghìn lần trong văn bản. BM25 giải quyết hiện tượng 'keyword stuffing' bằng cách đưa vào hàm bão hòa phi tuyến: khi tần suất $f \\to \\infty$, tỷ số $\\frac{f (k_1 + 1)}{f + K} \\to k_1 + 1$. Tham số $k_1$ (thường chọn $1.2$ đến $2.0$) quy định tốc độ tiến tới điểm bão hòa; $k_1$ càng nhỏ thì điểm số càng nhanh chạm trần khi tần suất xuất hiện tăng."
    },
    {
        "slug": "top07-nlp-07-crf-label-bias-partition",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "CRF",
            "MEMM",
            "Label Bias"
        ],
        "difficulty": 4,
        "question": "Trường ngẫu nhiên điều kiện tuyến tính (Linear-chain CRF - Lafferty et al., ICML 2001) giải quyết triệt để 'Hiện tượng thiên lệch nhãn' (Label Bias Problem) của mô hình MEMM nhờ vào cơ chế chuẩn hóa xác suất nào?",
        "options": [
            [
                "A",
                "Chuẩn hóa toàn cục trên toàn bộ chuỗi nhãn khả dĩ thông qua hàm phân bổ (Partition Function) $Z(x) = \\sum_{y'} \\exp(\\sum_t \\text{Score}(y'_{t-1}, y'_t, x, t))$ thay vì chuẩn hóa cục bộ tại mỗi bước thời gian"
            ],
            [
                "B",
                "Sử dụng hàm softmax với nhiệt độ cao tại từng vị trí token"
            ],
            [
                "C",
                "Thay đổi thuật toán giải mã từ Viterbi sang thuật toán Beam Search"
            ],
            [
                "D",
                "Bổ sung thêm tầng lan truyền ngược qua thời gian"
            ]
        ],
        "correct": "A",
        "explanation": "Trong MEMM, xác suất chuyển trạng thái được chuẩn hóa cục bộ tại mỗi bước: $\\sum_{y'} P(y' | y_{t-1}, x_t) = 1$. Khi một trạng thái $y_{t-1}$ chỉ có một số ít đường chuyển tiếp ra ngoài, các chuyển tiếp đó sẽ nhận xác suất rất cao bất kể quan sát đầu vào là gì (Label Bias). CRF loại bỏ chuẩn hóa từng bước, gán một điểm số năng lượng không chuẩn hóa cho toàn bộ chuỗi $y$, và chỉ chuẩn hóa toàn cục trên toàn bộ không gian chuỗi nhãn $Y$ bằng $Z(x)$. Điều này cho phép các trạng thái tương lai tác động ngược lại và điều chỉnh xác suất của các bước quá khứ."
    },
    {
        "slug": "top07-nlp-08-bleu-brevity-penalty",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "BLEU",
            "Evaluation Metrics",
            "Machine Translation"
        ],
        "difficulty": 3,
        "question": "Trong thước đo BLEU (Papineni et al., ACL 2002) dùng đánh giá dịch máy, tại sao hệ số phạt câu ngắn (Brevity Penalty - BP) $\\text{BP} = \\exp(1 - r/c)$ khi $c \\le r$ (với $c$ là độ dài câu dự đoán, $r$ là độ dài câu tham chiếu hiệu dụng) lại là thành phần bắt buộc?",
        "options": [
            [
                "A",
                "Vì điểm n-gram precision có thể đạt điểm tối đa $100\\%$ một cách giả tạo nếu mô hình chỉ sinh ra một câu cực ngắn (ví dụ chỉ 1 từ duy nhất có xuất hiện trong câu tham chiếu)"
            ],
            [
                "B",
                "Để khuyến khích mô hình sinh ra các câu dài hơn câu tham chiếu"
            ],
            [
                "C",
                "Để bù trừ sai số tính toán n-gram khi kích thước câu lớn hơn 100 từ"
            ],
            [
                "D",
                "Để đưa điểm số BLEU về phân phối chuẩn chuẩn tắc"
            ]
        ],
        "correct": "A",
        "explanation": "BLEU chỉ đo lường Modified n-gram Precision chứ không đo Recall. Nếu không có Brevity Penalty, một hệ thống dịch chỉ cần xuất ra một từ duy nhất 'the' (nếu trong câu tham chiếu có từ 'the') sẽ đạt Precision = 1.0 (100%). Hệ số phạt $\\text{BP} = \\min(1, \\exp(1 - r/c))$ phạt nặng theo hàm mũ nếu câu sinh ra ngắn hơn câu tham chiếu ($c < r$), ngăn chặn mô hình 'ăn gian' điểm chính xác bằng cách tạo câu cụt."
    },
    {
        "slug": "top07-nlp-09-rouge-metrics-lcs",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "ROUGE",
            "Summarization",
            "LCS"
        ],
        "difficulty": 3,
        "question": "Thước đo ROUGE-L (Lin, 2004) dùng để đánh giá tóm tắt văn bản tự động dựa trên khái niệm giải thuật nào?",
        "options": [
            [
                "A",
                "Dãy con chung dài nhất (Longest Common Subsequence - LCS), không yêu cầu các từ phải liền kề nhau nhưng bắt buộc phải bảo toàn thứ tự xuất hiện tương đối"
            ],
            [
                "B",
                "Chuỗi con chung dài nhất (Longest Common Substring) yêu cầu các từ phải tuyệt đối liền kề"
            ],
            [
                "C",
                "Khoảng cách chỉnh sửa Levenshtein tối thiểu giữa hai văn bản"
            ],
            [
                "D",
                "Số lượng thực thể tên riêng trùng khớp trong bản tóm tắt"
            ]
        ],
        "correct": "A",
        "explanation": "ROUGE-L tính toán độ tương đồng giữa câu tóm tắt của hệ thống và câu chuẩn dựa trên Dãy con chung dài nhất (LCS). Ưu điểm của LCS là nó tự động nắm bắt tính lưu loát về cấu trúc câu ở mức n-gram linh hoạt: các từ trùng khớp không nhất thiết phải nằm liên tiếp nhau (như n-gram cố định của BLEU hay ROUGE-N) nhưng bắt buộc phải xuất hiện cùng thứ tự tuần tự trong câu."
    },
    {
        "slug": "top07-nlp-10-bertscore-greedy-matching",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "BERTScore",
            "Semantic Evaluation",
            "Contextual Embeddings"
        ],
        "difficulty": 4,
        "question": "BERTScore (Zhang et al., ICLR 2020) vượt trội hơn các chỉ số n-gram truyền thống (BLEU, ROUGE) trong việc đánh giá văn bản sinh ra nhờ cơ chế tính toán nào?",
        "options": [
            [
                "A",
                "Sử dụng độ tương đồng cosine giữa các vector ngữ cảnh sâu của BERT cho từng cặp token và thực hiện phép ghép cặp tham lam tối đa (Greedy Matching) để tính Precision, Recall và F1"
            ],
            [
                "B",
                "Đếm số lần xuất hiện của các từ đồng nghĩa trong từ điển WordNet"
            ],
            [
                "C",
                "Huấn luyện một mạng nơ-ron phân loại để dự đoán điểm số con người"
            ],
            [
                "D",
                "Đo lường độ dài vector ẩn của toàn bộ câu qua tầng pooling"
            ]
        ],
        "correct": "A",
        "explanation": "Các chỉ số cũ dựa trên sự trùng khớp mặt chữ (surface matching), thất bại khi gặp từ đồng nghĩa hoặc câu viết lại khác từ. BERTScore trích xuất vector ngữ cảnh cho mỗi token từ mô hình BERT/RoBERTa, sau đó tính ma trận tương đồng cosine giữa các token của câu sinh ra $\\hat{x}$ và câu tham chiếu $x$. Điểm Recall được tính bằng cách ghép mỗi token trong câu tham chiếu với token có độ tương đồng lớn nhất trong câu sinh ra: $R_{\\text{BERT}} = \\frac{1}{|x|} \\sum_{x_i \\in x} \\max_{\\hat{x}_j \\in \\hat{x}} \\cos(\\mathbf{x}_i, \\mathbf{\\hat{x}}_j)$, phản ánh trung thực mức độ trùng khớp ngữ nghĩa sâu."
    },
    {
        "slug": "top07-nlp-11-lda-gibbs-sampling",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "LDA",
            "Topic Modeling",
            "Gibbs Sampling"
        ],
        "difficulty": 4,
        "question": "Trong mô hình Phân bổ Dirichlet Tiềm ẩn (LDA - Blei et al., JMLR 2003), phân phối tiên nghiệm của tỷ lệ chủ đề trong tài liệu $\\theta_d$ và phân phối của từ trong chủ đề $\\phi_k$ đều tuân theo phân phối xác suất nào?",
        "options": [
            [
                "A",
                "Phân phối Dirichlet (Dirichlet Distribution) với các siêu tham số $\\alpha$ và $\\beta$ đóng vai trò là phân phối tiên nghiệm liên hợp (conjugate prior) của phân phối Đa thức (Multinomial)"
            ],
            [
                "B",
                "Phân phối chuẩn nhiều chiều Gauss"
            ],
            [
                "C",
                "Phân phối Poisson"
            ],
            [
                "D",
                "Phân phối Gamma hai tham số"
            ]
        ],
        "correct": "A",
        "explanation": "Trong mô hình sinh LDA: mỗi tài liệu $d$ có một phân phối chủ đề $\\theta_d \\sim \\text{Dirichlet}(\\alpha)$; mỗi chủ đề $k$ có một phân phối từ vựng $\\phi_k \\sim \\text{Dirichlet}(\\beta)$. Vì phân phối Dirichlet là tiên nghiệm liên hợp của phân phối Multinomial, phân phối hậu nghiệm cũng là phân phối Dirichlet. Tính chất liên hợp này cho phép tích phân triệt tiêu các biến tiềm ẩn liên tục $\\theta$ và $\\phi$, dẫn tới thuật toán Collapsed Gibbs Sampling cực kỳ hiệu quả để suy diễn chủ đề $z_{d, n}$ của từng từ."
    },
    {
        "slug": "top07-nlp-12-sbert-bi-encoder-retrieval",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "SBERT",
            "Bi-Encoder",
            "Semantic Search"
        ],
        "difficulty": 4,
        "question": "Tại sao kiến trúc Bi-Encoder trong Sentence-BERT (Reimers & Gurevych, EMNLP 2019) lại là lựa chọn tiêu chuẩn cho các hệ thống tìm kiếm ngữ nghĩa quy mô lớn (hàng triệu văn bản) thay vì kiến trúc Cross-Encoder?",
        "options": [
            [
                "A",
                "Bi-Encoder mã hóa từng câu độc lập thành một vector embedding cố định, cho phép tính toán và lập chỉ mục trước (pre-index) bằng cấu trúc dữ liệu tìm kiếm vector lân cận gần nhất (MIPS/HNSW) với độ phức tạp truy vấn dưới tuyến tính"
            ],
            [
                "B",
                "Bi-Encoder có độ chính xác phân loại câu cao hơn Cross-Encoder"
            ],
            [
                "C",
                "Bi-Encoder có số lượng tham số ít hơn Cross-Encoder 100 lần"
            ],
            [
                "D",
                "Cross-Encoder không hỗ trợ ngôn ngữ tiếng Việt"
            ]
        ],
        "correct": "A",
        "explanation": "Cross-Encoder nhận cặp câu $(A, B)$ cùng lúc qua các tầng self-attention, đòi hỏi chi phí tính toán $O(N)$ lượt forward qua BERT cho mỗi truy vấn khi tìm trong kho $N$ tài liệu (với $N=10^7$, mất hàng giờ cho 1 truy vấn). Bi-Encoder ánh xạ mỗi câu thành một vector độc lập $u$ và $v$. Các vector tài liệu được mã hóa sẵn ngoại tuyến một lần duy nhất. Khi có truy vấn mới, Bi-Encoder chỉ cần mã hóa truy vấn đó thành vector và tính tích vô hướng $\\cos(u, v)$ qua các thư viện tìm kiếm vector cực nhanh (FAISS, HNSW) trong vài mili-giây."
    },
    {
        "slug": "top07-nlp-13-simcse-dropout-augmentation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "SimCSE",
            "Contrastive Learning",
            "Sentence Embeddings"
        ],
        "difficulty": 4,
        "question": "Trong mô hình học biểu diễn câu tự giám sát SimCSE (Gao et al., EMNLP 2021), cặp dữ liệu dương (positive pair) cho một câu đầu vào $x_i$ được tạo ra bằng kỹ thuật tinh tế nào?",
        "options": [
            [
                "A",
                "Đưa cùng một câu $x_i$ qua mô hình Transformer hai lần độc lập với các mặt nạ Dropout ngẫu nhiên khác nhau (Dropout as minimal data augmentation)"
            ],
            [
                "B",
                "Dịch qua lại giữa hai ngôn ngữ (Back-translation qua tiếng Đức)"
            ],
            [
                "C",
                "Xóa ngẫu nhiên $15\\%$ số từ trong câu"
            ],
            [
                "D",
                "Thay thế từ bằng các từ đồng nghĩa trong từ điển WordNet"
            ]
        ],
        "correct": "A",
        "explanation": "Các kỹ thuật tăng cường dữ liệu truyền thống cho văn bản (như hoán đổi từ, xóa từ, dịch vòng) thường làm méo mó ngữ pháp hoặc thay đổi nghĩa của câu. SimCSE phát hiện ra rằng việc sử dụng chính tầng Dropout mặc định trong kiến trúc Transformer tạo ra một phương pháp tăng cường dữ liệu tối thiểu hoàn hảo: cùng một câu $x_i$ khi forward lần thứ nhất và lần thứ hai sẽ đi qua hai cấu hình mặt nạ dropout ngẫu nhiên khác nhau, sinh ra hai biểu diễn $h_i$ và $h_i^+$ có cùng ý nghĩa ngữ nghĩa tuyệt đối nhưng khác biệt nhẹ về tọa độ, tạo thành cặp dương lý tưởng cho hàm mất mát tương phản InfoNCE."
    },
    {
        "slug": "top07-nlp-14-anisotropy-cone-problem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Anisotropy",
            "Representation Collapse",
            "Embeddings"
        ],
        "difficulty": 4,
        "question": "Hiện tượng 'Không đẳng hướng' (Anisotropy / Representation Degeneration Problem - Ethayarajh, EMNLP 2019) trong không gian embedding của các mô hình ngôn ngữ tiền huấn luyện (như BERT, GPT) biểu hiện như thế nào?",
        "options": [
            [
                "A",
                "Các vector biểu diễn từ và câu bị dồn cục vào một hình nón hẹp trong không gian đặc trưng, khiến độ tương đồng cosine giữa hai câu bất kỳ ngẫu nhiên luôn có giá trị dương rất cao (gần bằng 1)"
            ],
            [
                "B",
                "Các vector đặc trưng bị phân tán quá xa nhau dẫn tới độ dài vector tiến tới vô cùng"
            ],
            [
                "C",
                "Ma trận embedding có tất cả các trị riêng bằng nhau"
            ],
            [
                "D",
                "Toàn bộ các từ trong từ điển đều có vector embedding trực giao đôi một"
            ]
        ],
        "correct": "A",
        "explanation": "Trong không gian đẳng hướng (isotropic), các vector biểu diễn phân bố đều theo mọi hướng trên mặt cầu đơn vị. Tuy nhiên trong các mô hình Transformer sâu, hiện tượng Anisotropy xảy ra: hầu hết các vector embedding bị thiên lệch mạnh về một hướng chủ đạo chung, co cụm lại trong một hình nón hẹp (cone-like structure). Hậu quả là khoảng cách cosine giữa hai câu hoàn toàn không liên quan vẫn có thể lên tới 0.8 - 0.9. Các nghiên cứu như BERT-flow và SimCSE giải quyết vấn đề này bằng cách hiệu chuẩn lại ma trận phân phối để khôi phục tính đẳng hướng (isotropy)."
    },
    {
        "slug": "top07-nlp-15-kneser-ney-continuation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Kneser-Ney",
            "Language Modeling",
            "Smoothing"
        ],
        "difficulty": 5,
        "question": "Điểm cải tiến mang tính cách mạng của phương pháp làm mịn Kneser-Ney (Kneser & Ney, 1995) so with làm mịn Good-Turing hay Absolute Discounting là việc thay thế tần suất Unigram đơn thuần bằng đại lượng nào?",
        "options": [
            [
                "A",
                "Xác suất tiếp nối (Continuation Probability) $P_{\\text{continuation}}(w) = \\frac{|\\{w_{i-1} : C(w_{i-1}, w) > 0\\}|}{\\sum_{w'} |\\{w_{i-1} : C(w_{i-1}, w') > 0\\}|}$, đo lường mức độ từ $w$ có thể xuất hiện sau nhiều ngữ cảnh khác nhau"
            ],
            [
                "B",
                "Tần suất xuất hiện nghịch đảo của từ trong tài liệu (IDF)"
            ],
            [
                "C",
                "Số lượng chữ cái của từ đó chia cho độ dài trung bình"
            ],
            [
                "D",
                "Độ phức tạp entropy của các ký tự cấu thành từ"
            ]
        ],
        "correct": "A",
        "explanation": "Xét từ 'San Francisco'. Từ 'Francisco' có tần suất xuất hiện unigram rất cao, nhưng nó hầu như CHỈ xuất hiện ngay sau từ 'San'. Nếu một mô hình unigram thông thường dùng tần suất unigram làm back-off, khi gặp một ngữ cảnh lạ (ví dụ 'glasses ____'), mô hình sẽ đánh giá sai xác suất xuất hiện của 'Francisco' rất cao. Kneser-Ney nhận ra rằng xác suất nền Unigram không nên phụ thuộc vào tần suất tuyệt đối, mà phải phụ thuộc vào số lượng ngữ cảnh tiền đề phân biệt mà từ đó có thể đi theo (Continuation Probability). 'Francisco' chỉ đi sau đúng 1 từ ('San') nên $P_{\\text{continuation}}$ của nó rất nhỏ, phản ánh chính xác bản chất ngôn ngữ."
    },
    {
        "slug": "top07-nlp-16-bert-mlm-masking-strategy",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "BERT",
            "MLM",
            "Pretraining"
        ],
        "difficulty": 3,
        "question": "Trong tiền huấn luyện BERT (Devlin et al., NAACL 2019), đối với $15\\%$ số token được chọn để dự đoán trong tác vụ Masked LM, chiến lược phân bổ là: $80\\%$ thay bằng token `[MASK]`, $10\\%$ thay bằng một token ngẫu nhiên, và $10\\%$ giữ nguyên từ gốc. Mục đích cốt lõi của việc giữ nguyên $10\\%$ và thay ngẫu nhiên $10\\%$ là gì?",
        "options": [
            [
                "A",
                "Giảm thiểu sự lệch pha phân phối giữa giai đoạn tiền huấn luyện và tinh chỉnh (Pretraining-Finetuning Mismatch), vì token `[MASK]` không bao giờ xuất hiện trong dữ liệu thực tế lúc suy luận hay fine-tune"
            ],
            [
                "B",
                "Tăng tốc độ tính toán gradient của các tầng ẩn"
            ],
            [
                "C",
                "Tạo ra tính cân bằng số lượng giữa các token nguyên âm và phụ âm"
            ],
            [
                "D",
                "Ép mô hình phải học thuộc lòng từ điển ngữ pháp"
            ]
        ],
        "correct": "A",
        "explanation": "Nếu luôn thay thế 100% bằng `[MASK]`, mô hình chỉ học cách suy diễn biểu diễn cho riêng token nhân tạo `[MASK]`. Khi đem mô hình đi fine-tune trên các bài toán thực tế (nơi văn bản hoàn toàn không chứa token `[MASK]`), biểu diễn của các từ bình thường sẽ bị sai lệch (mismatch). Bằng cách giữ nguyên 10% và đổi ngẫu nhiên 10%, mô hình không thể biết chắc chắn token đầu vào có phải là từ đúng hay không, buộc Transformer phải duy trì một biểu diễn ngữ cảnh mạnh mẽ cho mọi token thực tế."
    },
    {
        "slug": "top07-nlp-17-dependency-parsing-arc-standard",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Dependency Parsing",
            "Arc-Standard",
            "Transition System"
        ],
        "difficulty": 4,
        "question": "Trong hệ thống phân tích cú pháp phụ thuộc dựa trên chuyển trạng thái (Transition-based Dependency Parsing) thuật toán Arc-Standard với cấu hình gồm Ngăn xếp (Stack), Bộ đệm (Buffer), và Tập cung (Arc set), hành động `LEFT-ARC` thực hiện thao tác nào?",
        "options": [
            [
                "A",
                "Thêm một cung phụ thuộc từ từ thứ hai trên đỉnh stack sang từ trên cùng đỉnh stack ($s_1 \\to s_2$) và xóa $s_2$ khỏi stack"
            ],
            [
                "B",
                "Đưa một từ từ bộ đệm vào ngăn xếp"
            ],
            [
                "C",
                "Xóa từ đầu tiên trong bộ đệm"
            ],
            [
                "D",
                "Đảo ngược thứ tự hai từ trên đỉnh stack"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Arc-Standard: (1) `SHIFT`: chuyển từ đầu buffer vào stack; (2) `LEFT-ARC`: tạo cung $s_1 \\to s_2$ (từ thứ hai trên đỉnh stack phụ thuộc vào từ trên đỉnh stack) và lấy $s_2$ ra khỏi stack; (3) `RIGHT-ARC`: tạo cung $s_2 \\to s_1$ (từ trên đỉnh stack phụ thuộc vào từ thứ hai) và lấy $s_1$ ra khỏi stack. Toàn bộ cây cú pháp của câu có độ dài $n$ từ được xây dựng chính xác sau đúng $2n$ thao tác chuyển trạng thái."
    },
    {
        "slug": "top07-nlp-18-extractive-qa-span-prediction",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Question Answering",
            "Span Prediction",
            "SQuAD"
        ],
        "difficulty": 3,
        "question": "Trong bài toán Trả lời câu hỏi trích xuất (Extractive QA trên tập SQuAD) sử dụng mô hình BERT, vị trí đoạn văn bản câu trả lời $[i, j]$ được dự đoán từ các vector biểu diễn đầu ra $T_k$ như thế nào?",
        "options": [
            [
                "A",
                "Áp dụng hai vector trọng số khả học $S$ và $E$: xác suất vị trí bắt đầu $i$ là $P_{\\text{start}}(i) = \\frac{\\exp(S \\cdot T_i)}{\\sum_k \\exp(S \\cdot T_k)}$ và xác suất vị trí kết thúc $j$ là $P_{\\text{end}}(j) = \\frac{\\exp(E \\cdot T_j)}{\\sum_k \\exp(E \\cdot T_k)}$"
            ],
            [
                "B",
                "Sinh tuần tự từng token của câu trả lời bằng tầng giải mã autoregressive"
            ],
            [
                "C",
                "Phân loại nhị phân độc lập từng từ trong đoạn văn xem có thuộc câu trả lời hay không"
            ],
            [
                "D",
                "Sử dụng thuật toán tìm kiếm A* trên cây ngữ pháp"
            ]
        ],
        "correct": "A",
        "explanation": "Extractive QA mô hình hóa bài toán thành việc xác định chỉ số bắt đầu $i$ và kết thúc $j$ của đoạn văn trả lời (span). BERT chỉ cần học thêm hai vector tham số: vector bắt đầu $S \\in \\mathbb{R}^d$ và vector kết thúc $E \\in \\mathbb{R}^d$. Tích vô hướng $S \\cdot T_i$ đóng vai trò là logit bắt đầu tại vị trí $i$. Hàm Softmax trên toàn bộ các token của đoạn văn bản cho ra phân phối xác suất vị trí bắt đầu và kết thúc. Đoạn trả lời tối ưu là cặp $(i, j)$ cực đại hóa $S \\cdot T_i + E \\cdot T_j$ với ràng buộc $i \\le j$."
    },
    {
        "slug": "top07-nlp-19-topic-coherence-cv",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Topic Modeling",
            "Topic Coherence",
            "Evaluation Metrics"
        ],
        "difficulty": 4,
        "question": "Chỉ số Độ mạch lạc chủ đề (Topic Coherence - Röder et al., WSDM 2015, độ đo $C_V$) đánh giá chất lượng các chủ đề trích xuất được dựa trên nguyên lý xác suất nào?",
        "options": [
            [
                "A",
                "Độ đo thông tin tương hỗ chuẩn hóa điểm (NPMI) giữa các từ hàng đầu (top words) trong cùng một chủ đề dựa trên sự đồng xuất hiện của chúng trong cửa sổ trượt của tập ngữ liệu ngoài"
            ],
            [
                "B",
                "Độ đo khoảng cách Kullback-Leibler giữa phân phối chủ đề và phân phối đều"
            ],
            [
                "C",
                "Số lượng từ có trong từ điển tiếng Anh Oxford"
            ],
            [
                "D",
                "Tỷ lệ tài liệu được gán cho chủ đề lớn nhất"
            ]
        ],
        "correct": "A",
        "explanation": "Độ đo Perplexity truyền thống không tương quan thuận với khả năng đọc hiểu của con người. Röder et al. đề xuất khung đánh giá tổng quát kết hợp các yếu tố: tạo các tập con từ top-$N$ từ của chủ đề, tính xác suất đồng xuất hiện bằng cửa sổ trượt (sliding window kích thước 110), tính độ đo Normalized Pointwise Mutual Information (NPMI), và so sánh độ tương đồng cosine giữa các vector ngữ cảnh NPMI (tạo ra độ đo $C_V$). $C_V$ có tương quan cao nhất với đánh giá chủ quan của con người về độ mạch lạc ngữ nghĩa của chủ đề."
    },
    {
        "slug": "top07-nlp-20-ibm-model-1-alignment",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Machine Translation",
            "IBM Model 1",
            "Word Alignment"
        ],
        "difficulty": 4,
        "question": "Trong bài toán dóng hàng từ của mô hình dịch máy thống kê IBM Model 1 (Brown et al., 1993), giả định đơn giản hóa quan trọng nhất về phân phối dóng hàng $P(a | e, f)$ là gì?",
        "options": [
            [
                "A",
                "Mọi cấu hình dóng hàng từ đều có xác suất tiên nghiệm bằng nhau (phân phối đều $\\frac{1}{(l+1)^m}$), xác suất chỉ phụ thuộc vào xác suất dịch từ-sang-từ $t(f_j | e_{a_j})$"
            ],
            [
                "B",
                "Các từ chỉ được phép dóng hàng theo đường chéo chính"
            ],
            [
                "C",
                "Mỗi từ nguồn bắt buộc phải dóng hàng với đúng 2 từ đích"
            ],
            [
                "D",
                "Khoảng cách giữa các vị trí dóng hàng tuân theo phân phối Poisson"
            ]
        ],
        "correct": "A",
        "explanation": "IBM Model 1 là mô hình đơn giản nhất trong chuỗi mô hình IBM: nó bỏ qua hoàn toàn thông tin vị trí và thứ tự từ (không mô hình hóa distortion). Với câu nguồn độ dài $l$ và câu đích độ dài $m$, mọi phép dóng hàng $a = (a_1, \\dots, a_m)$ đều được giả định có xác suất đồng đều $P(a | e) = \\frac{\\epsilon}{(l+1)^m}$. Hàm mất mát hoàn toàn lồi và có nghiệm duy nhất tìm được thông qua thuật toán EM."
    },
    {
        "slug": "top07-nlp-21-coreference-resolution-e2e",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Coreference Resolution",
            "Span Ranking",
            "End-to-End"
        ],
        "difficulty": 4,
        "question": "Mô hình Phân giải thực thể đồng chỉ định đầu-cuối (End-to-end Coreference Resolution - Lee et al., EMNLP 2017) tránh được sự phụ thuộc vào các công cụ phân tích cú pháp thủ công bằng cách nào?",
        "options": [
            [
                "A",
                "Mô hình hóa bài toán như việc chấm điểm trực tiếp trên tất cả các cặp đoạn văn bản khả dĩ (spans), kết hợp điểm số 'có phải thực thể' ($s_m(i)$) và điểm số 'liên kết tiền đề' ($s_a(i, j)$)"
            ],
            [
                "B",
                "Phân tích câu thành cây cú pháp Constituency trước khi liên kết"
            ],
            [
                "C",
                "Dùng biểu thức chính quy (Regex) để trích xuất đại từ nhân xưng"
            ],
            [
                "D",
                "Chỉ liên kết các từ có cùng gốc từ morphology"
            ]
        ],
        "correct": "A",
        "explanation": "Các hệ thống cũ gồm 2 bước rời rạc: phát hiện mention (mention detection) bằng parser cú pháp, sau đó gom cụm. Nếu bước 1 sai, lỗi sẽ tích lũy sang bước 2. Lee et al. xem xét tất cả các span $i$ khả dĩ (độ dài tối đa $L$), biểu diễn span qua đầu-cuối của BiLSTM/Transformer và cơ chế attention nội bộ. Sau đó tính điểm liên kết giữa hai span $i$ và $j$: $s(i, j) = s_m(i) + s_m(j) + s_a(i, j)$, trong đó $s_m$ đo lường khả năng span là một mention thực sự, và $s_a$ đo lường khả năng $j$ là tiền đề (antecedent) của $i$, tối ưu hóa trọn vẹn toàn bộ pipeline."
    },
    {
        "slug": "top07-nlp-22-xlm-roberta-cross-lingual",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "XLM-RoBERTa",
            "Cross-Lingual",
            "Multilingual"
        ],
        "difficulty": 4,
        "question": "Mô hình đa ngôn ngữ XLM-RoBERTa (Conneau et al., ACL 2020) được huấn luyện trên hơn 100 ngôn ngữ mà KHÔNG CẦN ngữ liệu song ngữ song hành (parallel data). Mục tiêu huấn luyện duy nhất được sử dụng trên kho ngữ liệu Common Crawl khổng lồ là gì?",
        "options": [
            [
                "A",
                "Masked Language Modeling đa ngôn ngữ (Multilingual MLM) trên ngữ liệu đơn ngữ (monolingual corpus) của tất cả các ngôn ngữ được gộp chung vào một bộ từ vựng SentencePiece thống nhất"
            ],
            [
                "B",
                "Dịch máy không giám sát giữa tất cả các cặp ngôn ngữ"
            ],
            [
                "C",
                "Contrastive Representation Learning giữa các câu cùng nghĩa"
            ],
            [
                "D",
                "Dự đoán mã ngôn ngữ (Language Identification) của từng câu"
            ]
        ],
        "correct": "A",
        "explanation": "XLM gốc sử dụng cả MLM đơn ngữ và TLM (Translation Language Modeling - cần câu song hành). Tuy nhiên, việc thu thập dữ liệu song song chất lượng cao cho 100 ngôn ngữ là cực kỳ tốn kém. XLM-RoBERTa chứng minh một phát hiện quan trọng: Chỉ cần tăng quy mô dữ liệu đơn ngữ lên mức khổng lồ (2.5TB dữ liệu lọc từ Common Crawl) và sử dụng duy nhất tác vụ MLM truyền thống với từ điển SentencePiece lớn (250,000 token chung), mạng Transformer sâu có thể tự động học cách căn chỉnh không gian ngữ nghĩa giữa các ngôn ngữ mà không cần bất kỳ cặp câu song ngữ nào."
    },
    {
        "slug": "top07-nlp-23-dialogue-state-tracking",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Dialogue Systems",
            "DST",
            "Joint Goal Accuracy"
        ],
        "difficulty": 3,
        "question": "Trong hệ thống đối thoại hướng nhiệm vụ (Task-Oriented Dialogue Systems), mô-đun Theo dõi Trạng thái Đối thoại (Dialogue State Tracking - DST) có nhiệm vụ chính là gì và chỉ số đánh giá khắt khe nhất của nó là gì?",
        "options": [
            [
                "A",
                "Duy trì và cập nhật giá trị của các cặp (khung rãnh - giá trị) (slot-value pairs) qua từng lượt hội thoại; chỉ số đánh giá là Joint Goal Accuracy (đòi hỏi tất cả các slot trong lượt đối thoại phải chính xác hoàn toàn)"
            ],
            [
                "B",
                "Dự đoán cảm xúc của người dùng qua từng câu; chỉ số F1-Score nhị phân"
            ],
            [
                "C",
                "Tạo trực tiếp phản hồi âm thanh dạng giọng nói"
            ],
            [
                "D",
                "Dịch câu nói của người dùng sang ngôn ngữ truy vấn SQL"
            ]
        ],
        "correct": "A",
        "explanation": "Trạng thái đối thoại tại mỗi lượt đại diện cho mục tiêu của người dùng (ví dụ: `restaurant-pricerange = cheap`, `restaurant-area = centre`). Nhiệm vụ của DST là trích xuất chính xác các thông tin này từ lịch sử trò chuyện. Chỉ số Joint Goal Accuracy (JGA) là thước đo tiêu chuẩn vàng: một lượt chỉ được tính là đúng nếu toàn bộ tập hợp các cặp (slot, value) dự đoán trùng khớp tuyệt đối 100% với nhãn mục tiêu."
    },
    {
        "slug": "top07-nlp-24-causal-language-model-chain-rule",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Autoregressive",
            "Language Modeling",
            "Probability Chain Rule"
        ],
        "difficulty": 3,
        "question": "Mô hình ngôn ngữ tự hồi quy nhân quả (Causal / Autoregressive Language Model như GPT) phân rã xác suất đồng thời của chuỗi token $W = (w_1, w_2, \\dots, w_T)$ theo quy tắc xác suất nào?",
        "options": [
            [
                "A",
                "Quy tắc chuỗi xác suất có điều kiện chính xác: $P(w_1, \\dots, w_T) = \\prod_{t=1}^T P(w_t | w_1, \\dots, w_{t-1})$"
            ],
            [
                "B",
                "Giả định độc lập có điều kiện Naive Bayes: $P(w_1, \\dots, w_T) = \\prod_{t=1}^T P(w_t)$"
            ],
            [
                "C",
                "Quy tắc phân rã hai chiều: $P(w_1, \\dots, w_T) = \\prod_{t=1}^T P(w_t | w_{\\ne t})$"
            ],
            [
                "D",
                "Phân rã theo ma trận hiệp phương sai liên kết"
            ]
        ],
        "correct": "A",
        "explanation": "Theo quy tắc chuỗi xác suất (Chain Rule of Probability), mọi phân phối xác suất đồng thời đều có thể phân rã chính xác thành tích các phân phối có điều kiện theo thứ tự thời gian: $P(w_{1:T}) = P(w_1) P(w_2|w_1) \\cdots P(w_T|w_{1:T-1})$. Các mô hình Autoregressive Language Model (Decoder-only) mô hình hóa trực tiếp sự phân rã này bằng cách sử dụng mặt nạ nhân quả tam giác dưới (causal attention mask), ngăn không cho vị trí $t$ nhìn thấy các token ở tương lai $t+1$."
    },
    {
        "slug": "top07-nlp-25-xlnet-two-stream-attention",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "XLNet",
            "Two-Stream Attention",
            "Permutation LM"
        ],
        "difficulty": 5,
        "question": "Mô hình XLNet (Yang et al., NeurIPS 2019) sử dụng 'Mô hình hóa Ngôn ngữ Hoán vị' (Permutation Language Modeling) để kết hợp ưu điểm của cả AR và AE. Để giải quyết mâu thuẫn: 'cần biết vị trí mục tiêu $z_t$ để dự đoán từ nhưng không được nhìn thấy nội dung từ $x_{z_t}$', XLNet đã thiết kế cơ chế nào?",
        "options": [
            [
                "A",
                "Cơ chế Two-Stream Self-Attention gồm hai luồng biểu diễn song song: Luồng nội dung (Content Stream) mã hóa cả ngữ cảnh và nội dung, và Luồng truy vấn (Query Stream) chỉ mã hóa vị trí mục tiêu mà không chứa nội dung"
            ],
            [
                "B",
                "Sử dụng hai mô hình BERT độc lập luân phiên nhau"
            ],
            [
                "C",
                "Thay thế hàm Softmax bằng hàm Sigmoid"
            ],
            [
                "D",
                "Thực hiện phép dời hình ngẫu nhiên trên ma trận trọng số"
            ]
        ],
        "correct": "A",
        "explanation": "Trong Permutation LM, nếu chỉ dùng một luồng biểu diễn thông thường, việc dự đoán token tại vị trí $z_t$ sẽ gặp nghịch lý: nếu biểu diễn chứa nội dung $x_{z_t}$ thì bài toán trở nên tầm thường; nếu biểu diễn không chứa $x_{z_t}$ thì nó cũng không chứa thông tin vị trí $z_t$, khiến dự đoán cho hai vị trí khác nhau có cùng ngữ cảnh trước đó sẽ cho ra cùng kết quả! XLNet tách thành hai luồng: (1) Content stream $h_t$: mã hóa cả ngữ cảnh và từ tại vị trí đó; (2) Query stream $g_t$: chỉ truy cập ngữ cảnh $x_{z_{<t}}$ và vị trí tọa độ $z_t$ để dự đoán từ."
    },
    {
        "slug": "top07-nlp-26-llm-watermarking-green-red",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Watermarking",
            "AI Safety",
            "Green-Red List"
        ],
        "difficulty": 4,
        "question": "Phương pháp thủy vân văn bản cho mô hình ngôn ngữ lớn của Kirchenbauer et al. (ICML 2023) cấy thủy vân thống kê vào văn bản sinh ra bằng nguyên lý nào?",
        "options": [
            [
                "A",
                "Dùng hàm băm mật mã của token trước đó làm hạt giống ngẫu nhiên để chia từ vựng thành 'danh sách xanh' (green list) và 'danh sách đỏ' (red list), sau đó cộng thêm một lượng bias $\\delta > 0$ vào logit của các token thuộc danh sách xanh"
            ],
            [
                "B",
                "Chèn các ký tự khoảng trắng vô hình (zero-width space) Unicode vào văn bản"
            ],
            [
                "C",
                "Cố định từ thứ 5 trong mỗi câu luôn bắt đầu bằng nguyên âm"
            ],
            [
                "D",
                "Lượng tử hóa các vector kích hoạt ẩn về số nguyên 4-bit"
            ]
        ],
        "correct": "A",
        "explanation": "Kirchenbauer et al. đề xuất thuật toán watermark thống kê không làm suy giảm chất lượng văn bản: Tại mỗi bước sinh token $t$, hàm băm $h(w_{t-1})$ sinh mã giả ngẫu nhiên chia từ điển thành danh sách xanh $G$ (tỷ lệ $\\gamma$) và danh sách đỏ $R$. Thêm hằng số $\\delta > 0$ vào logits của $G$: $l_k \\leftarrow l_k + \\delta, \\forall k \\in G$. Văn bản do AI sinh ra sẽ có tỷ lệ token thuộc danh sách xanh cao bất thường so với phân phối ngẫu nhiên (chứng minh bằng kiểm định z-score thống kê), trong khi con người đọc hoàn toàn không nhận thấy sự can thiệp."
    },
    {
        "slug": "top07-nlp-27-distant-supervision-mintz",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "Information Extraction",
            "Distant Supervision",
            "Relation Extraction"
        ],
        "difficulty": 3,
        "question": "Giả định cơ bản của phương pháp 'Giám sát từ xa' (Distant Supervision - Mintz et al., ACL 2009) để tự động gán nhãn dữ liệu cho bài toán Trích xuất Quan hệ (Relation Extraction) từ cơ sở tri thức (như Freebase/Wikidata) là gì?",
        "options": [
            [
                "A",
                "Nếu hai thực thể $(e_1, e_2)$ có quan hệ $R$ trong cơ sở tri thức, thì BẤT KỲ câu nào trong kho ngữ liệu chứa đồng thời cả $e_1$ và $e_2$ đều được giả định là biểu thị quan hệ $R$"
            ],
            [
                "B",
                "Tất cả các câu trong ngữ liệu đều được chuyên gia gán nhãn thủ công qua mạng"
            ],
            [
                "C",
                "Hai thực thể chỉ có quan hệ nếu chúng đứng cạnh nhau trong câu"
            ],
            [
                "D",
                "Mối quan hệ giữa hai thực thể luôn đối xứng"
            ]
        ],
        "correct": "A",
        "explanation": "Distant Supervision giải quyết nút thắt thiếu dữ liệu gán nhãn cho trích xuất quan hệ: Bằng cách ghép các cặp thực thể đã biết quan hệ trong Knowledge Base (ví dụ: `(Steve Jobs, Apple, Founder)`) với các câu văn bản chứa cả hai từ 'Steve Jobs' và 'Apple', thuật toán tự động gán nhãn quan hệ `Founder` cho các câu đó. Mặc dù tạo ra một lượng nhiễu nhãn (do một câu có thể chỉ đề cập hai người mà không nói về quan hệ đó), các thuật toán Multi-instance Learning hiện đại có thể xử lý nhiễu này rất hiệu quả."
    },
    {
        "slug": "top07-nlp-28-lesk-algorithm-wsd",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "WSD",
            "Lesk Algorithm",
            "WordNet"
        ],
        "difficulty": 3,
        "question": "Thuật toán Lesk đơn giản (Simplified Lesk Algorithm, 1986) giải quyết bài toán Định nghĩa tường minh ngữ nghĩa từ (Word Sense Disambiguation - WSD) dựa trên tiêu chí so khớp nào?",
        "options": [
            [
                "A",
                "Đếm số lượng từ trùng lặp (word overlap) giữa định nghĩa (gloss)/ví dụ của từng nét nghĩa trong từ điển và ngữ cảnh xung quanh của từ cần giải nghĩa trong câu"
            ],
            [
                "B",
                "Tính khoảng cách Levenshtein giữa từ đó và tiêu đề bài viết"
            ],
            [
                "C",
                "Đo lường độ dài của câu văn"
            ],
            [
                "D",
                "Phân tích tần suất nguyên âm trong từ"
            ]
        ],
        "correct": "A",
        "explanation": "Thuật toán Lesk dựa trên giả định ngữ nghĩa: các từ cùng xuất hiện trong một đoạn văn bản có xu hướng chia sẻ một chủ đề chung. Đối với một từ đa nghĩa cần xác định nét nghĩa (sense), thuật toán trích xuất các câu định nghĩa (gloss) và ví dụ của từng sense trong từ điển (như WordNet), sau đó đếm số lượng từ vựng giao thoa giữa gloss của sense đó với các từ trong câu ngữ cảnh. Sense nào có số lượng từ trùng lặp lớn nhất sẽ được chọn."
    },
    {
        "slug": "top07-nlp-29-moverscore-earth-mover",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "MoverScore",
            "Earth Mover Distance",
            "Evaluation"
        ],
        "difficulty": 4,
        "question": "Chỉ số MoverScore (Zhao et al., ACL 2019) mở rộng BERTScore bằng cách sử dụng công cụ toán học nào để giải bài toán gán tương ứng mềm giữa các n-gram của câu sinh ra và câu tham chiếu?",
        "options": [
            [
                "A",
                "Khoảng cách Người vận chuyển Đất (Earth Mover's Distance - EMD / Wasserstein-1 Distance) giải bài toán quy hoạch tối ưu chi phí vận chuyển khối lượng xác suất giữa hai đám mây vector ngữ cảnh"
            ],
            [
                "B",
                "Khoảng cách Mahalanobis với ma trận hiệp phương sai mẫu"
            ],
            [
                "C",
                "Chuẩn Chebyshev trên không gian ma trận"
            ],
            [
                "D",
                "Biến đổi Fourier rời rạc 1 chiều"
            ]
        ],
        "correct": "A",
        "explanation": "BERTScore sử dụng phép ghép cặp tham lam cứng (greedy matching), bỏ qua trường hợp một từ có thể chia sẻ nghĩa với nhiều từ khác hoặc trọng số thông tin không đồng đều. MoverScore giải quyết vấn đề này bằng cách mô hình hóa hai câu như hai phân phối xác suất rời rạc trong không gian vector ngữ cảnh BERT, và sử dụng Khoảng cách Wasserstein cấp 1 (Earth Mover's Distance) để tìm ma trận vận chuyển dòng tối ưu cực tiểu hóa tổng chi phí biến đổi phân phối này thành phân phối kia."
    },
    {
        "slug": "top07-nlp-30-adapter-houlsby-architecture",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Xử lý ngôn ngữ tự nhiên (NLP)",
        "tags": [
            "PEFT",
            "Adapters",
            "Houlsby"
        ],
        "difficulty": 4,
        "question": "Trong kiến trúc Adapter kinh điển cho NLP (Houlsby et al., ICML 2019), mô-đun adapter dạng thắt cổ chai (Bottleneck Adapter) được chèn vào bên trong mỗi tầng Transformer có cấu trúc toán học nào?",
        "options": [
            [
                "A",
                "Phép chiếu giảm số chiều từ $d$ xuống $m \\ll d$ bằng ma trận $W_{\\text{down}}$, áp dụng hàm phi tuyến $\\sigma$, chiếu ngược lên số chiều gốc $d$ bằng ma trận $W_{\\text{up}}$, và cộng với kết nối tắt residual: $h \\leftarrow h + \\sigma(h W_{\\text{down}}) W_{\\text{up}}$"
            ],
            [
                "B",
                "Nhân ma trận với ma trận đường chéo ngẫu nhiên"
            ],
            [
                "C",
                "Áp dụng tầng Max-Pooling giảm kích thước chiều chuỗi"
            ],
            [
                "D",
                "Thay thế hoàn toàn ma trận Multi-Head Attention bằng tích chập 1D"
            ]
        ],
        "correct": "A",
        "explanation": "Để thích ứng mô hình lớn cho nhiều tác vụ con mà không cần nhân bản toàn bộ trọng số gốc, Houlsby Adapter giữ đóng băng hoàn toàn tham số gốc của Transformer. Mỗi block adapter gồm 3 thành phần: (1) Chiếu thắt cổ chai giảm số chiều: $d \\to m$ (với $m \\ll d$, ví dụ 64 so với 1024); (2) Hàm kích hoạt phi tuyến; (3) Chiếu mở rộng phục hồi: $m \\to d$; kết hợp một kết nối tắt (Skip connection) trực tiếp. Cấu trúc này chỉ thêm khoảng $1-3\\%$ số tham số cho mỗi tác vụ mới nhưng đạt hiệu năng tương đương fine-tuning toàn bộ mô hình."
    }
]
