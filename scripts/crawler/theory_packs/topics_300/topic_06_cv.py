# -*- coding: utf-8 -*-
"""
AI Olympiad Theory Pack - topic_06_cv
Contains 30 verified questions with LaTeX math.
"""

TOPIC_06_QUESTIONS = [
    {
        "slug": "top06-cv-01-conv2d-receptive-field",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "CNN",
            "Receptive Field",
            "Convolution Formula"
        ],
        "difficulty": 3,
        "question": "Cho một mạng CNN gồm 3 tầng tích chập liên tiếp với kích thước kernel đều là $3 \\times 3$, stride đều bằng 1 và không có padding. Kích thước trường thụ cảm hiệu dụng (Effective Receptive Field - ERF) của một nơ-ron ở tầng thứ 3 đối với ảnh đầu vào là bao nhiêu?",
        "options": [
            [
                "A",
                "$7 \\times 7$"
            ],
            [
                "B",
                "$9 \\times 9$"
            ],
            [
                "C",
                "$5 \\times 5$"
            ],
            [
                "D",
                "$6 \\times 6$"
            ]
        ],
        "correct": "A",
        "explanation": "Công thức tính trường thụ cảm truy hồi: $RF_{l} = RF_{l-1} + (k_l - 1) \\times S_{l-1}$, trong đó $S_{l-1} = \\prod_{i=1}^{l-1} s_i$ là tích các bước nhảy trước đó. Với $s_i = 1$ ở mọi tầng: Tầng 1: $RF_1 = 3$; Tầng 2: $RF_2 = 3 + (3 - 1) \\times 1 = 5$; Tầng 3: $RF_3 = 5 + (3 - 1) \\times 1 = 7$. Do đó trường thụ cảm là $7 \\times 7$. (Lưu ý: 3 tầng tích chập $3 \\times 3$ có cùng vùng bao phủ với 1 tầng $7 \\times 7$ nhưng giảm đáng kể số tham số từ $49C^2$ xuống $3 \\times 9C^2 = 27C^2$)."
    },
    {
        "slug": "top06-cv-02-dilated-atrous-convolution",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Dilated Convolution",
            "Atrous Convolution",
            "Receptive Field"
        ],
        "difficulty": 4,
        "question": "Tích chập giãn nở (Dilated/Atrous Convolution) với kích thước kernel ban đầu $k$ và hệ số giãn nở (dilation rate) $r$ có kích thước kernel hiệu dụng $k'$ là $k' = k + (k - 1)(r - 1)$. Nếu xếp chồng nhiều tầng tích chập có cùng hệ số giãn nở $r > 1$, hiện tượng tiêu cực nào sẽ xảy ra?",
        "options": [
            [
                "A",
                "Hiệu ứng mắt lưới (Gridding Artifact) làm mất thông tin liên tục cục bộ vì các điểm ảnh được lấy mẫu thưa và không bao giờ tương tác với nhau"
            ],
            [
                "B",
                "Số lượng tham số mô hình bùng nổ theo cấp số nhân"
            ],
            [
                "C",
                "Kích thước bản đồ đặc trưng đầu ra tăng gấp $r$ lần"
            ],
            [
                "D",
                "Gradient luôn bị triệt tiêu về 0"
            ]
        ],
        "correct": "A",
        "explanation": "Khi sử dụng cùng hệ số giãn nở $r > 1$ liên tiếp, kernel hiệu dụng lấy mẫu các điểm cách nhau $r-1$ khoảng trống 0. Kết quả là bản đồ đặc trưng cuối cùng chỉ được tạo thành từ một lưới thưa thớt các pixel đầu vào, hoàn toàn bỏ qua các pixel lân cận xung quanh (gọi là Gridding Artifact / Lưới hóa). Để khắc phục điều này, các kiến trúc hiện đại (như Hybrid Dilated Convolution - HDC) sử dụng dãy hệ số giãn nở nguyên tố cùng nhau thay đổi tuần hoàn, ví dụ $[1, 2, 5]$."
    },
    {
        "slug": "top06-cv-03-transposed-conv-checkerboard",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Transposed Convolution",
            "Checkerboard Artifact",
            "Upsampling"
        ],
        "difficulty": 3,
        "question": "Trong các mô hình sinh ảnh (GANs, Autoencoders), phép Tích chập chuyển vị (Transposed Convolution / Deconvolution) thường tạo ra 'hiệu ứng bàn cờ' (Checkerboard Artifacts). Giải pháp thay thế chuẩn mực được đề xuất bởi Odena et al. (Distill, 2016) là gì?",
        "options": [
            [
                "A",
                "Thay thế Transposed Convolution bằng phép nội suy phóng đại kích thước (Nearest-neighbor hoặc Bilinear Upsampling) kèm theo một tầng tích chập thông thường (Standard Convolution)"
            ],
            [
                "B",
                "Tăng kích thước kernel lên gấp đôi kích thước bước nhảy stride"
            ],
            [
                "C",
                "Sử dụng hàm kích hoạt ReLU thay vì LeakyReLU"
            ],
            [
                "D",
                "Thêm tầng Max Pooling ngay sau Transposed Convolution"
            ]
        ],
        "correct": "A",
        "explanation": "Transposed Convolution với kích thước kernel không chia hết cho stride tạo ra sự chồng lấn không đồng đều giữa các vùng receptive field: một số pixel nhận được sự đóng góp từ nhiều vị trí kernel hơn các pixel khác, dẫn tới mô hình sọc sáng tối bàn cờ tần số cao. Phép nội suy song tuyến tính (Bilinear Upsampling) làm mịn tọa độ không gian mà không có sự chồng lấn bất đối xứng, sau đó một tầng Conv $3 \\times 3$ thông thường học cách tinh chỉnh đặc trưng, triệt tiêu hoàn toàn hiệu ứng bàn cờ."
    },
    {
        "slug": "top06-cv-04-depthwise-separable-params",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "MobileNet",
            "Depthwise Separable",
            "Computational Complexity"
        ],
        "difficulty": 4,
        "question": "Trong MobileNet (Howard et al., 2017), tích chập tách biệt theo chiều sâu (Depthwise Separable Convolution) phân rã tích chập chuẩn thành Depthwise Conv ($D_K \\times D_K$) và Pointwise Conv ($1 \\times 1$). Cho số kênh đầu vào $M$, số kênh đầu ra $N$ và kích thước kernel $D_K \\times D_K$. Tỷ số giảm khối lượng tính toán so với tích chập tiêu chuẩn là bao nhiêu?",
        "options": [
            [
                "A",
                "$\\frac{1}{N} + \\frac{1}{D_K^2}$"
            ],
            [
                "B",
                "$\\frac{1}{M} + \\frac{1}{N}$"
            ],
            [
                "C",
                "$\\frac{D_K^2}{M \\cdot N}$"
            ],
            [
                "D",
                "$\\frac{1}{D_K \\cdot M \\cdot N}$"
            ]
        ],
        "correct": "A",
        "explanation": "Chi phí tính toán tích chập chuẩn là $D_K \\cdot D_K \\cdot M \\cdot N \\cdot D_F \\cdot D_F$. Với Depthwise Separable: (1) Depthwise Conv xử lý riêng từng kênh: $D_K \\cdot D_K \\cdot M \\cdot D_F \\cdot D_F$; (2) Pointwise Conv $1 \\times 1$ kết hợp các kênh: $M \\cdot N \\cdot D_F \\cdot D_F$. Tổng chi phí là $(D_K^2 M + M N) D_F^2$. Lấy tỷ số chi phí: $\\frac{D_K^2 M + M N}{D_K^2 M N} = \\frac{1}{N} + \\frac{1}{D_K^2}$. Với kernel $3 \\times 3$ ($D_K = 3$) và $N$ lớn, chi phí giảm xuống xấp xỉ $\\frac{1}{9}$, tức giảm khoảng 8 đến 9 lần mà độ chính xác gần như không suy giảm."
    },
    {
        "slug": "top06-cv-05-senet-channel-attention",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "SENet",
            "Channel Attention",
            "Global Average Pooling"
        ],
        "difficulty": 3,
        "question": "Khối Squeeze-and-Excitation (SENet - Hu et al., CVPR 2018) tái cân chỉnh mối quan hệ tương quan giữa các kênh đặc trưng thông qua hai bước toán học: 'Squeeze' và 'Excitation'. Bước 'Squeeze' thực hiện phép toán nào trên bản đồ đặc trưng kích thước $C \\times H \\times W$?",
        "options": [
            [
                "A",
                "Global Average Pooling trên từng kênh để nén thông tin không gian thành một vector đặc trưng kích thước $C \\times 1 \\times 1$: $z_c = \\frac{1}{H \\times W} \\sum_{i=1}^H \\sum_{j=1}^W u_c(i, j)$"
            ],
            [
                "B",
                "Max Pooling toàn cục lấy giá trị lớn nhất của từng kênh"
            ],
            [
                "C",
                "Chiếu PCA nén số kênh từ $C$ xuống $C/r$"
            ],
            [
                "D",
                "Tính chuẩn L2 của toàn bộ ma trận đặc trưng"
            ]
        ],
        "correct": "A",
        "explanation": "Để nắm bắt sự phụ thuộc toàn cục giữa các kênh, bước 'Squeeze' nén thông tin không gian $H \\times W$ của mỗi kênh thành một giá trị vô hướng thông qua phép tính Global Average Pooling: $z_c = \\frac{1}{HW} \\sum_{i, j} u_c(i, j)$. Sau đó, bước 'Excitation' sử dụng cơ chế bottleneck gồm hai tầng fully-connected với hàm kích hoạt Sigmoid để sinh ra vector trọng số tỉ lệ $s = \\sigma(W_2 \\text{ReLU}(W_1 z))$ và nhân phần tử (channel-wise multiplication) với bản đồ đặc trưng ban đầu."
    },
    {
        "slug": "top06-cv-06-roi-align-bilinear-interpolation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Faster R-CNN",
            "Mask R-CNN",
            "RoIAlign"
        ],
        "difficulty": 4,
        "question": "Trong Mask R-CNN (He et al., ICCV 2017), kỹ thuật RoIAlign được đề xuất để thay thế RoIPooling trong việc trích xuất đặc trưng vùng quan tâm. Điểm khác biệt cốt lõi giải quyết hiện tượng lệch điểm ảnh (misalignment) là gì?",
        "options": [
            [
                "A",
                "RoIAlign loại bỏ hoàn toàn việc lượng tử hóa số nguyên (không dùng phép làm tròn $\\lfloor x/16 \\rfloor$), sử dụng phép nội suy song tuyến tính (bilinear interpolation) tại 4 điểm lấy mẫu trong mỗi ô bin để tính toán giá trị chính xác liên tục"
            ],
            [
                "B",
                "RoIAlign tăng kích thước bản đồ đặc trưng đầu ra lên gấp đôi"
            ],
            [
                "C",
                "RoIAlign sử dụng Max Pooling thay cho Average Pooling"
            ],
            [
                "D",
                "RoIAlign biến đổi tọa độ hộp dự đoán sang hệ tọa độ cực"
            ]
        ],
        "correct": "A",
        "explanation": "Trong RoIPooling của Faster R-CNN, có 2 lần lượng tử hóa làm tròn số nguyên: (1) Chia tọa độ hộp trên ảnh gốc cho stride (ví dụ 16) rồi làm tròn $\\lfloor x/16 \\rfloor$; (2) Chia kích thước RoI thành các bin rời rạc. Việc làm tròn này gây ra sự lệch vị trí không gian lên tới 1 pixel trên feature map, tương đương 16 pixel trên ảnh gốc. Đối với bài toán phân đoạn cá thể (Instance Segmentation) cần độ chính xác tới từng pixel, sai lệch này phá hủy đường biên của mặt nạ. RoIAlign giữ nguyên tọa độ số thực và dùng phép nội suy song tuyến tính tại các điểm mẫu, loại bỏ hoàn toàn sai số lượng tử hóa."
    },
    {
        "slug": "top06-cv-07-focal-loss-retinanet",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Focal Loss",
            "RetinaNet",
            "Class Imbalance"
        ],
        "difficulty": 4,
        "question": "Hàm mất mát Focal Loss (Lin et al., ICCV 2017) cho bài toán phân loại nhị phân trong RetinaNet được định nghĩa là $FL(p_t) = -\\alpha_t (1 - p_t)^\\gamma \\log(p_t)$. Vai trò toán học của hệ số điều biến $(1 - p_t)^\\gamma$ với $\\gamma > 0$ là gì?",
        "options": [
            [
                "A",
                "Tự động làm suy giảm mạnh mẽ đóng góp tổn thất từ các mẫu âm tính dễ phân loại ($p_t \\to 1$), tập trung gradient vào các mẫu khó phân loại hoặc bị phân loại sai ($p_t \\to 0$)"
            ],
            [
                "B",
                "Tăng trọng số cho các mẫu dễ để mạng đạt độ chính xác tối đa nhanh hơn"
            ],
            [
                "C",
                "Ép hàm mất mát Cross-Entropy trở thành hàm mất mát L1"
            ],
            [
                "D",
                "Ngăn chặn hiện tượng bùng nổ gradient khi kích thước batch lớn"
            ]
        ],
        "correct": "A",
        "explanation": "Trong one-stage detector, số lượng anchor nền (easy negatives) lên tới hàng trăm nghìn mẫu với xác suất đúng cao ($p_t \\ge 0.99$). Dù mỗi mẫu có loss nhỏ, tổng tổn thất của chúng áp đảo hoàn toàn các mẫu dương hiếm hoi, chi phối gradient. Khi dùng Focal Loss với $\\gamma = 2$, nếu $p_t = 0.99$, hệ số điều biến $(1 - 0.99)^2 = 0.0001$, làm giảm tổn thất của mẫu dễ đi $10.000$ lần. Ngược lại nếu mẫu khó ($p_t \\le 0.5$), hệ số điều biến chỉ giảm tối đa 4 lần. Điều này cân bằng hoàn hảo gradient giữa các mẫu dễ và khó."
    },
    {
        "slug": "top06-cv-08-soft-nms-decay",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Soft-NMS",
            "Object Detection",
            "IoU"
        ],
        "difficulty": 3,
        "question": "Trong thuật toán Non-Maximum Suppression truyền thống (Greedy NMS), các hộp có độ trùng khớp $\\text{IoU} > N_t$ so với hộp có điểm số cao nhất sẽ bị xóa bỏ hoàn toàn (điểm số gán về 0). Thuật toán Soft-NMS (Bodla et al., ICCV 2017) cải tiến điều này theo hàm suy giảm liên tục Gaussian như thế nào?",
        "options": [
            [
                "A",
                "$s_i = s_i \\exp\\left(-\\frac{\\text{IoU}(M, b_i)^2}{\\sigma}\\right)$, điểm số giảm dần mượt mà theo độ trùng lặp thay vì triệt tiêu đột ngột"
            ],
            [
                "B",
                "$s_i = s_i (1 - \\text{IoU}(M, b_i))^2$ chỉ khi $\\text{IoU} < 0.5$"
            ],
            [
                "C",
                "$s_i = \\frac{s_i}{\\text{IoU}(M, b_i) + 1}$"
            ],
            [
                "D",
                "$s_i = \\max(0, s_i - \\sigma)$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong các tình huống hai vật thể đứng cạnh nhau hoặc che khuất nhau một phần (occlusion), NMS truyền thống sẽ xóa nhầm vật thể thứ hai vì nó có IoU cao với vật thể thứ nhất, tạo ra False Negative. Soft-NMS không xóa hộp mà chỉ hạ thấp điểm số tin cậy (confidence score) của nó một cách liên tục dựa trên hàm Gauss: $s_i = s_i \\exp(-\\frac{\\text{IoU}^2}{\\sigma})$. Nếu hộp thực sự là một vật thể khác nằm sau, điểm số sau khi hạ vẫn đủ cao để vượt qua ngưỡng phát hiện."
    },
    {
        "slug": "top06-cv-09-ciou-diou-loss",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Bounding Box Loss",
            "CIoU",
            "DIoU"
        ],
        "difficulty": 4,
        "question": "Hàm mất mát Complete IoU (CIoU Loss - Zheng et al., AAAI 2020) mở rộng Distance-IoU (DIoU) bằng cách bổ sung thêm ràng buộc hình học nào giữa hộp dự đoán và hộp nhãn thực tế?",
        "options": [
            [
                "A",
                "Tính nhất quán của tỷ lệ khung hình (Aspect Ratio Consistency): $v = \\frac{4}{\\pi^2} \\left( \\arctan\\frac{w^{gt}}{h^{gt}} - \\arctan\\frac{w}{h} \\right)^2$"
            ],
            [
                "B",
                "Góc xoay của hộp giới hạn quanh tâm"
            ],
            [
                "C",
                "Thể tích 3D của hộp bao quanh"
            ],
            [
                "D",
                "Độ chênh lệch màu sắc trung bình giữa hai vùng hộp"
            ]
        ],
        "correct": "A",
        "explanation": "DIoU Loss xét đến diện tích trùng lặp và khoảng cách chuẩn hóa giữa hai tâm hộp: $\\mathcal{L}_{\\text{DIoU}} = 1 - \\text{IoU} + \\frac{\\rho^2(b, b^{gt})}{c^2}$. Tuy nhiên DIoU chưa xét đến tỷ lệ chiều rộng/chiều cao. CIoU bổ sung thêm số hạng phạt độ chênh lệch tỷ lệ cạnh: $\\mathcal{L}_{\\text{CIoU}} = 1 - \\text{IoU} + \\frac{\\rho^2(b, b^{gt})}{c^2} + \\alpha v$, trong đó $v = \\frac{4}{\\pi^2}(\\arctan\\frac{w^{gt}}{h^{gt}} - \\arctan\\frac{w}{h})^2$ đo lường sự tương đồng về hình dáng hình học, giúp hội tụ nhanh và chính xác hơn đáng kể."
    },
    {
        "slug": "top06-cv-10-unet-skip-connections",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "U-Net",
            "Semantic Segmentation",
            "Skip Connections"
        ],
        "difficulty": 3,
        "question": "Trong kiến trúc U-Net (Ronneberger et al., MICCAI 2015), vai trò quan trọng nhất của các kết nối tắt (Skip Connections) nối trực tiếp các tầng từ nhánh mã hóa (contracting path) sang nhánh giải mã (expansive path) là gì?",
        "options": [
            [
                "A",
                "Khôi phục lại thông tin không gian chi tiết và độ phân giải cao (high-frequency spatial details) đã bị mất mát qua các tầng Pooling"
            ],
            [
                "B",
                "Tăng gấp đôi số lượng kênh đặc trưng mà không cần tính toán tích chập"
            ],
            [
                "C",
                "Thay thế cho việc huấn luyện có giám sát"
            ],
            [
                "D",
                "Giúp mạng phân loại chính xác nhãn toàn ảnh mà không cần mặt nạ"
            ]
        ],
        "correct": "A",
        "explanation": "Trong nhánh encoder, các phép pooling liên tiếp làm giảm kích thước không gian để trích xuất ngữ cảnh trừu tượng mức cao (semantic context) nhưng làm mất đi vị trí biên chính xác của các điểm ảnh. Nhánh decoder cần tái tạo lại mặt nạ có độ phân giải gốc. Các skip connections chuyển trực tiếp bản đồ đặc trưng chi tiết từ encoder sang ghép nối (concatenation) với đặc trưng upsampled của decoder, cho phép mạng xác định chính xác ranh giới giải phẫu sắc nét của từng vùng tổn thương."
    },
    {
        "slug": "top06-cv-11-dice-loss-gradient",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Dice Loss",
            "Segmentation",
            "Loss Functions"
        ],
        "difficulty": 4,
        "question": "Hàm mất mát Dice Loss được định nghĩa là $DL = 1 - \\frac{2 \\sum_{i} p_i y_i + \\epsilon}{\\sum_i p_i + \\sum_i y_i + \\epsilon}$. Khi phân đoạn các cấu trúc giải phẫu cực nhỏ (ví dụ khối u chỉ chiếm $0.01\\%$ tổng số pixel của ảnh), tại sao Dice Loss vượt trội hơn Cross-Entropy (CE)?",
        "options": [
            [
                "A",
                "Dice Loss tối ưu hóa trực tiếp độ trùng khớp tập hợp dựa trên hệ số F1-Score toàn cục ở mẫu số, không bị chi phối bởi số lượng áp đảo của các pixel nền (background)"
            ],
            [
                "B",
                "Dice Loss là hàm lồi tuyệt đối với ma trận Hessian khả nghịch"
            ],
            [
                "C",
                "Dice Loss không yêu cầu ground truth nhị phân"
            ],
            [
                "D",
                "Đạo hàm của Dice Loss luôn bằng hằng số ở mọi điểm"
            ]
        ],
        "correct": "A",
        "explanation": "Cross-Entropy tính tổng độc lập trên từng pixel: $\\sum -y_i \\log p_i$. Khi đối tượng chỉ chiếm 0.01% diện tích, 99.99% pixel nền sẽ chi phối hoàn toàn giá trị mất mát; mô hình chỉ cần dự báo mọi pixel là nền cũng đạt độ chính xác 99.99%. Ngược lại, mẫu số của Dice Loss chứa tổng $\\sum p_i + \\sum y_i$, chỉ đo lường trên phần diện tích thực và dự báo của đối tượng. Các pixel nền thực sự ($y_i = 0, p_i = 0$) hoàn toàn không xuất hiện ở cả tử số lẫn mẫu số, loại bỏ triệt để ảnh hưởng của kích thước nền."
    },
    {
        "slug": "top06-cv-12-deeplab-aspp-multiscale",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "DeepLabv3",
            "ASPP",
            "Atrous Convolution"
        ],
        "difficulty": 4,
        "question": "Mô-đun Atrous Spatial Pyramid Pooling (ASPP) trong DeepLabv3 (Chen et al., 2017) trích xuất ngữ cảnh đa quy mô (multi-scale context) bằng cách nào?",
        "options": [
            [
                "A",
                "Áp dụng song song nhiều nhánh tích chập Atrous với các hệ số giãn nở (dilation rates) khác nhau (ví dụ: $r \\in \\{1, 6, 12, 18\\}$) kết hợp với một nhánh Image-level Pooling, sau đó ghép nối (concatenate) kết quả"
            ],
            [
                "B",
                "Thay đổi kích thước ảnh đầu vào thành kim tự tháp ảnh có 4 độ phân giải khác nhau"
            ],
            [
                "C",
                "Sử dụng mạng hồi quy RNN để truyền thông tin qua các tỷ lệ"
            ],
            [
                "D",
                "Chạy 4 mô hình ResNet độc lập với độ sâu khác nhau"
            ]
        ],
        "correct": "A",
        "explanation": "Để nhận diện các vật thể có kích thước biến thiên mạnh trong ảnh mà không làm giảm độ phân giải không gian, ASPP đưa bản đồ đặc trưng qua song song: (1) một nhánh Conv $1 \\times 1$; (2) ba nhánh Conv $3 \\times 3$ với atrous rates khác nhau (ví dụ 6, 12, 18); (3) một nhánh Global Average Pooling để nắm bắt ngữ cảnh toàn cục của toàn ảnh. Đầu ra của tất cả các nhánh được ghép nối theo chiều kênh và chiếu qua Conv $1 \\times 1$ để tổng hợp thông tin đa quy mô."
    },
    {
        "slug": "top06-cv-13-vit-inductive-bias",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Vision Transformer",
            "ViT",
            "Inductive Bias"
        ],
        "difficulty": 4,
        "question": "Trong bài báo 'An Image is Worth 16x16 Words' (Dosovitskiy et al., ICLR 2021), tác giả chỉ ra rằng Vision Transformer (ViT) có ít 'thiên kiến quy nạp' (Inductive Bias) hơn nhiều so với CNN. Hai thiên kiến quy nạp quan trọng nhất vốn có của CNN mà ViT thiếu là gì?",
        "options": [
            [
                "A",
                "Tính bất biến với phép dịch chuyển (Translation Invariance / Equivariance) và tính cục bộ không gian 2D (Locality)"
            ],
            [
                "B",
                "Tính bất biến với phép quay và phép co giãn tỷ lệ"
            ],
            [
                "C",
                "Khả năng học biểu diễn thưa và tính khả vi liên tục"
            ],
            [
                "D",
                "Tính phân cấp tầng bậc và chuẩn hóa trọng số"
            ]
        ],
        "correct": "A",
        "explanation": "CNN có hai thiên kiến quy nạp cấu trúc tự nhiên cho dữ liệu ảnh: (1) Locality (Tính cục bộ): các pixel gần nhau có quan hệ chặt chẽ, được mô hình hóa qua kernel nhỏ $3 \\times 3$; (2) Translation Equivariance (Tính tương đương dịch chuyển): trọng số chia sẻ khắp ảnh đảm bảo cùng một đối tượng ở các vị trí khác nhau sinh ra đặc trưng dịch chuyển tương ứng. ViT chia ảnh thành các patch phẳng và dùng Self-Attention toàn cục, xem ảnh như tập hợp các token rời rạc. Do thiếu các giả định hình học này, ViT cần tập dữ liệu cực lớn (như JFT-300M) để tự học lại các mối quan hệ không gian từ đầu."
    },
    {
        "slug": "top06-cv-14-swin-transformer-shifted-window",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Swin Transformer",
            "Shifted Window",
            "Complexity"
        ],
        "difficulty": 4,
        "question": "Kiến trúc Swin Transformer (Liu et al., ICCV 2021) đạt được độ phức tạp tính toán tuyến tính $O(M^2 H W)$ theo kích thước ảnh (thay vì bậc hai $O((HW)^2)$ của ViT) và cho phép trao đổi thông tin giữa các cửa sổ thông qua cơ chế nào?",
        "options": [
            [
                "A",
                "Tính Self-Attention cục bộ bên trong các cửa sổ không chồng lấn kích thước $M \\times M$, và dịch chuyển vị trí cửa sổ (Shifted Window Partitioning) một đoạn $(\\lfloor M/2 \\rfloor, \\lfloor M/2 \\rfloor)$ ở tầng tiếp theo"
            ],
            [
                "B",
                "Sử dụng tích chập $1 \\times 1$ để thay thế Self-Attention"
            ],
            [
                "C",
                "Nén số lượng token bằng cách lấy ngẫu nhiên $10\\%$ số pixel"
            ],
            [
                "D",
                "Áp dụng biến đổi Fourier nhanh (FFT) trên toàn ảnh"
            ]
        ],
        "correct": "A",
        "explanation": "Swin chia ảnh thành các cửa sổ cục bộ kích thước $M \\times M$ (thường $M=7$), tính attention trong từng cửa sổ giúp độ phức tạp giảm xuống tuyến tính $4HW M^2 = O(HW)$. Tuy nhiên, attention cục bộ không cho phép các token ở các cửa sổ khác nhau tương tác. Để giải quyết, Swin dịch chuyển lưới cửa sổ một nửa kích thước $(\\lfloor M/2 \\rfloor, \\lfloor M/2 \\rfloor)$ ở tầng kế tiếp (Shifted Window), kết hợp với kỹ thuật mặt nạ hiệu quả (cyclic shift & masked attention), cho phép thông tin truyền chéo giữa các cửa sổ liền kề mà không làm tăng chi phí tính toán."
    },
    {
        "slug": "top06-cv-15-detr-hungarian-matching",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "DETR",
            "Hungarian Algorithm",
            "Bipartite Matching"
        ],
        "difficulty": 4,
        "question": "Mô hình DETR (Carion et al., ECCV 2020) loại bỏ hoàn toàn các thành phần thiết kế thủ công như Anchor boxes và NMS bằng cách biến bài toán phát hiện vật thể thành bài toán 'Dự đoán tập hợp' (Set Prediction). Thuật toán nào được sử dụng để ghép cặp 1-1 tối ưu giữa $N$ dự đoán của mô hình và các nhãn thật?",
        "options": [
            [
                "A",
                "Thuật toán Hungary (Hungarian Algorithm) tìm phép hoán vị tối ưu $\\hat{\\sigma} = \\arg\\min_{\\sigma} \\sum_{i=1}^N \\mathcal{L}_{\\text{match}}(y_i, \\hat{y}_{\\sigma(i)})$"
            ],
            [
                "B",
                "Thuật toán Viterbi tìm đường đi ngắn nhất"
            ],
            [
                "C",
                "Thuật toán Floyd-Warshall trên đồ thị có hướng"
            ],
            [
                "D",
                "Thuật toán tham lam Greedy Matching dựa trên IoU"
            ]
        ],
        "correct": "A",
        "explanation": "DETR đưa ra cố định $N$ dự đoán (với $N$ lớn hơn số vật thể thực tế trong ảnh, các vị trí không có vật thể mang nhãn $\\varnothing$). Để tính loss, mô hình phải ghép cặp 1-1 giữa tập ground truth và tập dự đoán. Thuật toán Hungary giải bài toán ghép cặp đồ thị hai phía cực tiểu hóa chi phí đối sánh $\\mathcal{L}_{\\text{match}}$, trong đó chi phí xét cả xác suất phân loại lớp và khoảng cách hình học của hộp (L1 + GIoU loss). Nhờ ghép cặp 1-1 duy nhất, mỗi vật thể chỉ có đúng 1 dự đoán tương ứng, loại bỏ nhu cầu dùng NMS để lọc trùng."
    },
    {
        "slug": "top06-cv-16-optical-flow-aperture-problem",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Optical Flow",
            "Lucas-Kanade",
            "Aperture Problem"
        ],
        "difficulty": 4,
        "question": "Phương trình cơ bản của dòng quang (Optical Flow Constraint Equation) $I_x u + I_y v + I_t = 0$ có 1 phương trình nhưng 2 ẩn số $(u, v)$ tại mỗi pixel, dẫn tới 'vấn đề khẩu độ' (Aperture Problem). Thuật toán Lucas-Kanade giải quyết phương trình bất định này dựa trên giả định nào?",
        "options": [
            [
                "A",
                "Giả định dòng quang là hằng số không đổi trong một lân cận không gian nhỏ (spatial window $3 \\times 3$ hoặc $5 \\times 5$) bao quanh pixel đó, tạo ra hệ phương trình thừa ẩn giải bằng bình phương cực tiểu OLS"
            ],
            [
                "B",
                "Giả định trường vector vận tốc phải biến thiên trơn tru trên toàn bộ bức ảnh thông qua đạo hàm bậc hai"
            ],
            [
                "C",
                "Giả định vận tốc $u = 0$ tại mọi thời điểm"
            ],
            [
                "D",
                "Giả định độ sáng của điểm ảnh thay đổi theo hàm số mũ"
            ]
        ],
        "correct": "A",
        "explanation": "Tại 1 pixel duy nhất, ta chỉ xác định được thành phần vận tốc vuông góc với cạnh (phương trình có vô số nghiệm). Lucas-Kanade giả định chuyển động là cục bộ đồng nhất: tất cả các pixel trong một cửa sổ nhỏ $n \\times n$ có cùng vector vận tốc $(u, v)$. Khi đó ta có $n^2$ phương trình cho 2 ẩn số: $A \\begin{bmatrix} u \\\\ v \\end{bmatrix} = -b$ với $A = [I_x, I_y]$. Nghiệm xấp xỉ OLS là $\\begin{bmatrix} u \\\\ v \\end{bmatrix} = (A^T A)^{-1} A^T (-b)$, trong đó ma trận $A^T A$ chính là ma trận cấu trúc (Harris matrix) phải có 2 trị riêng lớn để nghiệm ổn định."
    },
    {
        "slug": "top06-cv-17-nerf-volumetric-rendering",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "NeRF",
            "Volumetric Rendering",
            "Novel View Synthesis"
        ],
        "difficulty": 5,
        "question": "Trong Neural Radiance Fields (NeRF - Mildenhall et al., ECCV 2020), màu sắc dự báo $C(r)$ của một tia nhìn $r(t) = o + t d$ được tính thông qua phương trình tích phân dựng hình thể tích liên tục. Khi rời rạc hóa với $N$ điểm lấy mẫu, công thức tính trọng số truyền dẫn tích lũy $T_i$ (transmittance) là:",
        "options": [
            [
                "A",
                "$T_i = \\exp\\left( -\\sum_{j=1}^{i-1} \\sigma_j \\delta_j \\right)$, biểu thị xác suất tia sáng truyền từ camera đến điểm lấy mẫu thứ $i$ mà không va chạm vào bất kỳ hạt vật chất nào"
            ],
            [
                "B",
                "$T_i = 1 - \\sigma_i \\delta_i$"
            ],
            [
                "C",
                "$T_i = \\frac{1}{1 + \\sum_{j=1}^i \\sigma_j}$"
            ],
            [
                "D",
                "$T_i = \\prod_{j=1}^{i} \\sigma_j$"
            ]
        ],
        "correct": "A",
        "explanation": "Trong mô hình quang học thể tích, độ truyền qua liên tục từ $t_n$ đến $t$ là $T(t) = \\exp(-\\int_{t_n}^t \\sigma(s) ds)$. Khi rời rạc hóa với các đoạn lấy mẫu $\\delta_j = t_{j+1} - t_j$, tích phân chuyển thành tổng: $T_i = \\exp(-\\sum_{j=1}^{i-1} \\sigma_j \\delta_j)$. Màu sắc tổng hợp cuối cùng là $C(r) = \\sum_{i=1}^N T_i (1 - \\exp(-\\sigma_i \\delta_i)) c_i$, trong đó $1 - \\exp(-\\sigma_i \\delta_i)$ là độ mờ đục (alpha) của đoạn mẫu thứ $i$."
    },
    {
        "slug": "top06-cv-18-nerf-positional-encoding-frequencies",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "NeRF",
            "Positional Encoding",
            "Spectral Bias"
        ],
        "difficulty": 4,
        "question": "NeRF sử dụng phép mã hóa vị trí $\\gamma(p) = (\\sin(2^0 \\pi p), \\cos(2^0 \\pi p), \\dots, \\sin(2^{L-1} \\pi p), \\cos(2^{L-1} \\pi p))$ để ánh xạ tọa độ không gian trước khi đưa vào MLP. Tác dụng lý thuyết quan trọng nhất của phép biến đổi này đối với hiện tượng 'Spectral Bias' (Rahaman et al., 2019) là gì?",
        "options": [
            [
                "A",
                "Khắc phục xu hướng thiên lệch của mạng nơ-ron chỉ học các hàm tần số thấp (low-frequency bias), cho phép MLP học và biểu diễn các chi tiết hình học và vân bề mặt tần số cao (high-frequency details) sắc nét"
            ],
            [
                "B",
                "Giảm số lượng tham số của mạng MLP đi $2L$ lần"
            ],
            [
                "C",
                "Đảm bảo tính bất biến xoay của hệ tọa độ"
            ],
            [
                "D",
                "Loại bỏ nhu cầu sử dụng hàm kích hoạt ReLU"
            ]
        ],
        "correct": "A",
        "explanation": "Theo lý thuyết Neural Tangent Kernel (NTK) và Spectral Bias, mạng nơ-ron truyền thẳng tiêu chuẩn có xu hướng ưu tiên khớp các thành phần tần số thấp rất nhanh, trong khi các hàm tần số cao học cực kỳ chậm hoặc bị làm mờ (oversmoothed). Ánh xạ tọa độ qua hàm sin/cos với các dải tần số tăng theo cấp số nhân $2^k$ tương đương với việc trải phổ giá trị riêng của ma trận hạt nhân NTK, cho phép mạng học các biến thiên hình học tần số cao sắc nét như cạnh biên và texture phản xạ phức tạp."
    },
    {
        "slug": "top06-cv-19-3d-gaussian-splatting",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "3D Gaussian Splatting",
            "Rasterization",
            "Real-time Rendering"
        ],
        "difficulty": 4,
        "question": "3D Gaussian Splatting (Kerbl et al., SIGGRAPH 2023) đạt được tốc độ hiển thị thời gian thực (> 100 FPS) vượt trội hoàn toàn so với NeRF nhờ vào nguyên lý đại diện và phương pháp dựng hình nào?",
        "options": [
            [
                "A",
                "Đại diện cảnh 3D bằng các hạt Gauss 3D tường minh (vị trí $\\mu$, ma trận hiệp phương sai $\\Sigma = R S S^T R^T$, độ mờ đục $\\alpha$, màu sắc qua hàm cầu điều hòa SH) và chiếu xuống 2D bằng thuật toán quét mảnh dạng ngói (tile-based rasterizer) có sắp xếp độ sâu"
            ],
            [
                "B",
                "Sử dụng mạng biến đổi Transformer khổng lồ để tạo trực tiếp video"
            ],
            [
                "C",
                "Thay thế toàn bộ mô hình 3D bằng các lưới đa giác truyền thống Mesh"
            ],
            [
                "D",
                "Chỉ dựng hình các điểm ảnh nằm ở trung tâm tầm nhìn"
            ]
        ],
        "correct": "A",
        "explanation": "Khác với NeRF phải gọi MLP hàng trăm lần cho mỗi tia nhìn (ray-marching tốn kém), 3D Gaussian Splatting mô hình hóa cảnh bằng hàng triệu điểm Gauss 3D tường minh. Ma trận hiệp phương sai $\\Sigma$ trong không gian 3D được chiếu xuống 2D thành $\\Sigma' = J W \\Sigma W^T J^T$ (Zwicker et al.). Nhờ cấu trúc tường minh này, quá trình render chuyển thành thuật toán $\\alpha$-blending song song trên GPU theo từng tile $16 \\times 16$ với các hạt Gauss đã được sắp xếp theo độ sâu bằng Radix Sort, đạt tốc độ cực cao mà không cần MLP suy luận lúc render."
    },
    {
        "slug": "top06-cv-20-pointnet-symmetric-function",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "PointNet",
            "Point Cloud",
            "Permutation Invariance"
        ],
        "difficulty": 4,
        "question": "Dữ liệu đám mây điểm 3D (Point Cloud) là một tập hợp không có thứ tự của $N$ điểm trong $\\mathbb{R}^3$. Mạng PointNet (Qi et al., CVPR 2017) đảm bảo tính bất biến với hoán vị thứ tự các điểm (Permutation Invariance) bằng cách sử dụng toán tử đối xứng nào?",
        "options": [
            [
                "A",
                "Toán tử Max Pooling toàn cục trên toàn bộ $N$ điểm sau khi từng điểm được ánh xạ độc lập vào không gian đặc trưng nhiều chiều qua các tầng Shared MLP"
            ],
            [
                "B",
                "Sắp xếp tọa độ các điểm theo thứ tự từ điển trước khi đưa vào mạng"
            ],
            [
                "C",
                "Toán tử tích chập 1D dọc theo danh sách các điểm"
            ],
            [
                "D",
                "Nhân ma trận tọa độ với ma trận trực giao ngẫu nhiên"
            ]
        ],
        "correct": "A",
        "explanation": "Một hàm $f: \\{x_1, \\dots, x_N\\} \\to \\mathbb{R}$ có tính bất biến với hoán vị khi và chỉ khi $f(x_{\\pi(1)}, \\dots, x_{\\pi(N)}) = f(x_1, \\dots, x_N)$ với mọi phép hoán vị $\\pi$. PointNet xấp xỉ hàm đối xứng tổng quát này thông qua cấu trúc $f(x_1, \\dots, x_N) = \\gamma\\left(\\max_{i=1,\\dots,N} h(x_i)\\right)$, trong đó $h$ là một mạng MLP chia sẻ trọng số ánh xạ từng điểm lên vector đặc trưng chiều cao, và phép $\\max$ lấy giá trị lớn nhất độc lập trên từng chiều kênh, hoàn toàn không phụ thuộc vào thứ tự đưa các điểm vào mạng."
    },
    {
        "slug": "top06-cv-21-clip-contrastive-temperature",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "CLIP",
            "Zero-shot",
            "Multimodal"
        ],
        "difficulty": 4,
        "question": "Trong mô hình CLIP (Radford et al., ICML 2021), cho một batch gồm $N$ cặp (ảnh, văn bản). Ma trận độ tương đồng cosine kích thước $N \\times N$ được tính bằng $S_{i, j} = \\frac{I_i \\cdot T_j}{\\|I_i\\| \\|T_j\\|} \\exp(\\tau)$. Hàm mất mát tổng thể của CLIP được tính bằng cách nào?",
        "options": [
            [
                "A",
                "Trung bình cộng của hai hàm mất mát Cross-Entropy đối xứng: một theo hàng (Image-to-Text loss) và một theo cột (Text-to-Image loss)"
            ],
            [
                "B",
                "Khoảng cách Euclidean trung bình dọc theo đường chéo chính"
            ],
            [
                "C",
                "Sai số toàn phương MSE giữa ma trận $S$ và ma trận đơn vị $I_N$"
            ],
            [
                "D",
                "Hàm mất mát Hinge loss với biên lề margin cố định"
            ]
        ],
        "correct": "A",
        "explanation": "CLIP tối ưu hóa hai bài toán phân loại đối xứng đồng thời trên ma trận tương đồng $N \\times N$: (1) Với mỗi ảnh $i$, tìm văn bản mô tả đúng trong $N$ văn bản (Cross-Entropy theo hàng); (2) Với mỗi văn bản $j$, tìm ảnh tương ứng trong $N$ ảnh (Cross-Entropy theo cột). Hàm mất mát tổng hợp là $\\mathcal{L} = \\frac{1}{2} (\\mathcal{L}_{\\text{image}} + \\mathcal{L}_{\\text{text}})$. Sau khi tiền huấn luyện trên 400 triệu cặp ảnh-chữ, CLIP có thể phân loại zero-shot bằng cách so sánh embedding của ảnh với embedding của các câu prompt văn bản 'A photo of a {class}'."
    },
    {
        "slug": "top06-cv-22-mae-high-masking-ratio",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "MAE",
            "Self-Supervised Learning",
            "Vision Transformer"
        ],
        "difficulty": 4,
        "question": "Mô hình Masked Autoencoders (MAE - He et al., CVPR 2022) đạt hiệu quả huấn luyện tự giám sát vượt bậc nhờ vào hai đặc điểm kiến trúc cốt lõi nào?",
        "options": [
            [
                "A",
                "Tỷ lệ che phủ cực cao (khoảng $75\\%$) và thiết kế bất đối xứng: Encoder ViT kích thước lớn chỉ xử lý $25\\%$ số patch nhìn thấy được, trong khi Decoder rất nhẹ tái tạo lại toàn bộ $100\\%$ pixel"
            ],
            [
                "B",
                "Sử dụng mạng CNN ở encoder và mạng Transformer ở decoder"
            ],
            [
                "C",
                "Che phủ $15\\%$ số pixel và sử dụng token [MASK] ngay từ đầu vào của Encoder"
            ],
            [
                "D",
                "Áp dụng loss tương phản giữa các patch bị che và patch nhìn thấy"
            ]
        ],
        "correct": "A",
        "explanation": "Khác với BERT trong NLP (chỉ mask 15% vì ngôn ngữ có mật độ thông tin dày đặc), hình ảnh có tính dư thừa thông tin không gian rất lớn; mask 75% ép mô hình phải hiểu cấu trúc ngữ cảnh trừu tượng thay vì chỉ nội suy các pixel lân cận. Về kiến trúc, nếu đưa cả các token bị mask vào Encoder, chi phí tính toán của Self-Attention sẽ rất lớn. MAE chỉ đưa 25% patch nhìn thấy vào Encoder nặng (tiết kiệm hơn 3 lần chi phí tính toán và bộ nhớ), sau đó ghép các token [MASK] học được vào trước khi qua Decoder nhẹ để khôi phục pixel gốc."
    },
    {
        "slug": "top06-cv-23-panoptic-quality-metric",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Panoptic Segmentation",
            "Evaluation Metrics",
            "Panoptic Quality"
        ],
        "difficulty": 4,
        "question": "Chỉ số Chất lượng Toàn cảnh (Panoptic Quality - PQ, Kirillov et al., CVPR 2019) thống nhất đánh giá cả 'things' (thực thể đếm được) và 'stuff' (vùng vô định hình). PQ được phân tích thành tích của hai thành phần nào sau đây: $\\text{PQ} = \\text{SQ} \\times \\text{RQ}$?",
        "options": [
            [
                "A",
                "Segmentation Quality (SQ - chất lượng phân đoạn trung bình IoU của các cặp ghép đúng) và Recognition Quality (RQ - F1-score của việc phát hiện thực thể)"
            ],
            [
                "B",
                "Spatial Quality và Regional Quality"
            ],
            [
                "C",
                "Semantic Quality và Pixel Accuracy"
            ],
            [
                "D",
                "Structural Quality và Reconstruction Quality"
            ]
        ],
        "correct": "A",
        "explanation": "Công thức định nghĩa Panoptic Quality là $\\text{PQ} = \\frac{\\sum_{(p, g) \\in TP} \\text{IoU}(p, g)}{|TP| + \\frac{1}{2}|FP| + \\frac{1}{2}|FN|}$. Biểu thức này được phân rã hoàn hảo thành tích của hai yếu tố trực quan: $\\text{SQ} = \\frac{\\sum_{(p, g) \\in TP} \\text{IoU}(p, g)}{|TP|}$ (chất lượng mặt nạ phân đoạn trung bình giữa các cặp ghép thành công, với ngưỡng $\\text{IoU} > 0.5$); và $\\text{RQ} = \\frac{|TP|}{|TP| + \\frac{1}{2}|FP| + \\frac{1}{2}|FN|}$ (chính là F1-Score đánh giá khả năng nhận diện và phân loại đúng thực thể)."
    },
    {
        "slug": "top06-cv-24-deformable-detr-attention",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Deformable DETR",
            "Sparse Attention",
            "Convergence"
        ],
        "difficulty": 5,
        "question": "Deformable DETR (Zhu et al., ICLR 2021) giải quyết tốc độ hội tụ chậm và chi phí tính toán bùng nổ của Self-Attention đa tỷ lệ trong DETR gốc bằng cơ chế nào?",
        "options": [
            [
                "A",
                "Mỗi điểm truy vấn (query) chỉ chú ý đến một số lượng cố định rất nhỏ các điểm mẫu (sampling points) xung quanh một điểm tham chiếu, với độ lệch vị trí (offsets) và trọng số chú ý được dự báo động từ query"
            ],
            [
                "B",
                "Thay thế Transformer bằng mạng CNN Deformable Conv v2"
            ],
            [
                "C",
                "Giảm độ phân giải của ảnh đầu vào xuống $64 \\times 64$"
            ],
            [
                "D",
                "Chỉ tính attention trên các điểm có gradient lớn"
            ]
        ],
        "correct": "A",
        "explanation": "Trong DETR gốc, cơ chế attention tính tích vô hướng giữa mỗi query với toàn bộ $H \\times W$ pixel của feature map, khiến độ phức tạp bậc hai không thể áp dụng cho feature map độ phân giải cao của FPN. Deformable Attention chỉ lấy mẫu một tập hợp nhỏ $K$ điểm (thường $K=4$) trên mỗi mức feature map: $\\text{DeformAttn}(z_q, p_q) = \\sum_{m=1}^M W_m \\sum_{l=1}^L \\sum_{k=1}^K A_{m,l,q,k} W'_m x_l(p_q + \\Delta p_{m,l,q,k})$. Cả độ lệch tọa độ $\\Delta p$ và trọng số $A$ đều do mạng học động. Điều này giúp độ phức tạp giảm xuống tuyến tính theo số lượng pixel và tăng tốc độ hội tụ lên 10 lần."
    },
    {
        "slug": "top06-cv-25-perceptual-loss-vgg",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "SRGAN",
            "Perceptual Loss",
            "Super-Resolution"
        ],
        "difficulty": 3,
        "question": "Trong bài toán Siêu phân giải ảnh (Image Super-Resolution - SRGAN, Ledig et al., CVPR 2017), việc chỉ tối ưu hóa sai số điểm ảnh Pixel-wise MSE $\\frac{1}{WH}\\|I_{HR} - I_{SR}\\|^2$ dẫn đến ảnh đầu ra bị mờ (blurry). Nguyên nhân thống kê học của hiện tượng này là gì?",
        "options": [
            [
                "A",
                "MSE tính kỳ vọng trung bình pixel của tất cả các nghiệm khả dĩ trên phân phối đa mốt (multimodal distribution), tạo ra một bức ảnh trung bình mờ nhòe thiếu chi tiết vân tần số cao"
            ],
            [
                "B",
                "Hàm MSE không thể hội tụ khi dùng bộ tối ưu Adam"
            ],
            [
                "C",
                "Ảnh siêu phân giải có kích thước quá lớn vượt ngưỡng biểu diễn của FP32"
            ],
            [
                "D",
                "Do MSE phạt nặng các giá trị màu đen hơn màu trắng"
            ]
        ],
        "correct": "A",
        "explanation": "Một ảnh độ phân giải thấp có thể tương ứng với vô số ảnh độ phân giải cao khả dĩ trong không gian thực tế (phân phối hậu nghiệm mang tính đa mốt - multimodal). Khi cực tiểu hóa MSE trên không gian pixel, nghiệm tối ưu về mặt giải tích chính là trung bình cộng (kỳ vọng) của toàn bộ các cấu hình sắc nét khả dĩ đó: $\\hat{I} = \\mathbb{E}[I_{HR} | I_{LR}]$. Phép lấy trung bình của nhiều chi tiết tần số cao có pha lệch nhau sẽ triệt tiêu các gân sắc nét, tạo ra hình ảnh mờ mịn. Perceptual Loss (tính khoảng cách đặc trưng trong mạng VGG) kết hợp với Adversarial Loss ép nghiệm phải nằm trên đa tạp tự nhiên của ảnh sắc nét."
    },
    {
        "slug": "top06-cv-26-inception-factorized-convolutions",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Inception v3",
            "Factorization",
            "Efficiency"
        ],
        "difficulty": 3,
        "question": "Trong kiến trúc Inception v3 (Szegedy et al., CVPR 2016), một tầng tích chập $n \\times n$ (ví dụ $7 \\times 7$) được phân tích thừa số (factorize) thành hai tầng tích chập không đối xứng liên tiếp $1 \\times n$ và $n \\times 1$. Số lượng tham số và chi phí tính toán giảm được bao nhiêu phần trăm?",
        "options": [
            [
                "A",
                "Giảm được $1 - \\frac{2n}{n^2} = 1 - \\frac{2}{n}$; với $n=7$ giảm khoảng $71.4\\%$ chi phí"
            ],
            [
                "B",
                "Giảm $50\\%$ với mọi giá trị $n$"
            ],
            [
                "C",
                "Giảm $\\frac{1}{n^2}$; với $n=7$ giảm $98\\%$"
            ],
            [
                "D",
                "Không giảm chi phí mà chỉ tăng độ sâu của mạng"
            ]
        ],
        "correct": "A",
        "explanation": "Một tầng tích chập $n \\times n$ với $C$ kênh có số tham số tỷ lệ với $n^2 C^2$. Khi phân tách thành $1 \\times n$ theo sau bởi $n \\times 1$, trường thụ cảm vẫn bảo toàn chính xác $n \\times n$, nhưng tổng tham số giảm xuống $(1 \\cdot n + n \\cdot 1) C^2 = 2n C^2$. Tỷ số giảm chi phí là $\\frac{2n}{n^2} = \\frac{2}{n}$. Với $n = 7$, chi phí mới bằng $2/7 \\approx 28.6\\%$ chi phí ban đầu, tức tiết kiệm được $71.4\\%$. Hơn nữa, việc thêm hàm kích hoạt phi tuyến giữa hai tầng giúp mạng tăng khả năng biểu đạt."
    },
    {
        "slug": "top06-cv-27-convnext-modernizing-resnet",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "ConvNeXt",
            "ResNet",
            "Vision Transformer"
        ],
        "difficulty": 4,
        "question": "Mô hình ConvNeXt (Liu et al., CVPR 2022) hiện đại hóa mạng tích chập ResNet-50 thuần túy để đạt hiệu năng tương đương Swin Transformer mà không cần bất kỳ khối Self-Attention nào. Thay đổi thiết kế vi mô nào sau đây được áp dụng trong khối ConvNeXt?",
        "options": [
            [
                "A",
                "Sử dụng Depthwise Conv $7 \\times 7$, cấu trúc Inverted Bottleneck ($1 \\times 1 \\to$ mở rộng $4\\times \\to 1 \\times 1$), thay BatchNorm bằng duy nhất 1 LayerNorm và thay ReLU bằng GELU"
            ],
            [
                "B",
                "Tăng kích thước kernel lên $15 \\times 15$ và loại bỏ toàn bộ các kết nối tắt residual"
            ],
            [
                "C",
                "Thay thế toàn bộ các tầng tích chập bằng tích chập 1D"
            ],
            [
                "D",
                "Sử dụng hàm kích hoạt Sigmoid và Softmax tại mỗi tầng ẩn"
            ]
        ],
        "correct": "A",
        "explanation": "ConvNeXt áp dụng các triết lý thiết kế hiện đại của Vision Transformer vào CNN cổ điển: (1) Macro design: tỷ lệ số block giữa các giai đoạn đổi từ (3:4:6:3) thành (3:3:9:3); patchify stem dùng conv $4 \\times 4$ stride 4; (2) ResNeXt depthwise conv $7 \\times 7$ để tăng receptive field tương đương cửa sổ của Swin; (3) Inverted bottleneck: mở rộng số kênh gấp 4 lần ở giữa tương tự khối MLP của Transformer; (4) Micro design: thay ReLU bằng GELU, giảm số tầng kích hoạt (chỉ giữ 1 GELU giữa 2 conv $1 \\times 1$), thay BatchNorm bằng LayerNorm với số lượng tối thiểu."
    },
    {
        "slug": "top06-cv-28-r2plus1d-factorized-video",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Video Understanding",
            "R(2+1)D",
            "Spatiotemporal Convolution"
        ],
        "difficulty": 4,
        "question": "Trong xử lý video, tích chập không-thời gian 3D tiêu chuẩn có kích thước kernel $t \\times d \\times d$. Kiến trúc R(2+1)D (Tran et al., CVPR 2018) phân tích toán tử này thành tích chập không gian 2D ($1 \\times d \\times d$) theo sau bởi tích chập thời gian 1D ($t \\times 1 \\times 1$). Ưu thế vượt trội của sự phân rã này là gì?",
        "options": [
            [
                "A",
                "Nhân đôi số lượng hàm phi tuyến tính giữa hai bước mà không làm tăng số tham số, đồng thời tách biệt việc học đặc trưng không gian trong từng khung hình và đặc trưng động học chuyển động giữa các khung hình"
            ],
            [
                "B",
                "Giảm độ trễ khung hình xuống 0 cho phép chạy real-time trên webcam"
            ],
            [
                "C",
                "Loại bỏ hoàn toàn sự phụ thuộc vào thứ tự thời gian của các khung hình"
            ],
            [
                "D",
                "Chỉ cần 1 frame duy nhất để phân loại toàn bộ video"
            ]
        ],
        "correct": "A",
        "explanation": "Tích chập 3D đầy đủ dùng $t \\cdot d^2$ tham số. Phân rã (2+1)D dùng một tầng không gian $1 \\times d \\times d$ chiếu sang số chiều trung gian $M$, sau đó dùng tầng thời gian $t \\times 1 \\times 1$ chiếu về số kênh đích. Với $M$ được chọn phù hợp, số tham số tương đương hoặc nhỏ hơn 3D chuẩn, nhưng mạng có thêm một tầng phi tuyến (ReLU/GELU) và BatchNorm ở giữa. Điều này tăng cường khả năng biểu đạt phi tuyến của mô hình và giúp việc tối ưu hóa dễ dàng hơn nhiều so với tích chập 3D nguyên khối."
    },
    {
        "slug": "top06-cv-29-coco-map-calculation",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "COCO Metrics",
            "mAP",
            "Object Detection"
        ],
        "difficulty": 3,
        "question": "Chỉ số đánh giá tiêu chuẩn vàng mAP trong bộ chuẩn COCO (thường ký hiệu là mAP@[.5:.95] hoặc đơn giản là AP) được tính toán chính xác bằng quy tắc nào?",
        "options": [
            [
                "A",
                "Lấy giá trị trung bình cộng của mAP trên 10 ngưỡng IoU khác nhau trải từ 0.50 đến 0.95 với bước nhảy 0.05 ($IoU \\in \\{0.50, 0.55, 0.60, \\dots, 0.95\\}$), tính trung bình trên toàn bộ các lớp đối tượng"
            ],
            [
                "B",
                "Chỉ tính duy nhất tại ngưỡng $\\text{IoU} = 0.5$ sau đó nhân với $0.95$"
            ],
            [
                "C",
                "Lấy diện tích hình thang dưới đường cong Precision-Recall tại ngưỡng tin cậy 0.5"
            ],
            [
                "D",
                "Tính trung bình nhân của Precision và Recall tại điểm cân bằng"
            ]
        ],
        "correct": "A",
        "explanation": "Trong chuẩn đánh giá PASCAL VOC cũ, mAP chỉ tính tại một ngưỡng duy nhất $\\text{IoU} = 0.5$ (mAP@50). Tuy nhiên chỉ số này không phản ánh được độ chính xác vị trí của hộp bao (localization accuracy). Bộ tiêu chuẩn MS COCO sử dụng chỉ số nghiêm ngặt hơn: tính AP tại 10 mức ngưỡng IoU khác nhau: $0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95$, sau đó lấy trung bình cộng. Mô hình chỉ có thể đạt AP cao nếu bounding box dự đoán ôm khít mục tiêu ở các ngưỡng IoU khắt khe như 0.85 hoặc 0.95."
    },
    {
        "slug": "top06-cv-30-vit-patch-embedding-conv",
        "competition": "Olympic AI",
        "year": 2026,
        "stage": "Vòng thi Lý thuyết",
        "topic": "Thị giác máy tính (CV)",
        "tags": [
            "Vision Transformer",
            "Patch Embedding",
            "Conv2d Equivalence"
        ],
        "difficulty": 3,
        "question": "Trong tầng đầu tiên của Vision Transformer (ViT), ảnh đầu vào kích thước $C \\times H \\times W$ được chia thành các patch không chồng lấn kích thước $P \\times P$ và chiếu tuyến tính thành các vector embedding kích thước $D$. Phép toán này tương đương chính xác về mặt toán học và cài đặt với phép toán CNN nào?",
        "options": [
            [
                "A",
                "Một tầng tích chập 2D tiêu chuẩn với $D$ bộ lọc kích thước $P \\times P$, bước nhảy $\\text{stride} = P$ và $\\text{padding} = 0$"
            ],
            [
                "B",
                "Một tầng Max Pooling kích thước $P \\times P$ bước nhảy 1"
            ],
            [
                "C",
                "Một tầng Depthwise Separable Conv kích thước $1 \\times 1$"
            ],
            [
                "D",
                "Một phép nội suy Nearest-Neighbor giảm kích thước"
            ]
        ],
        "correct": "A",
        "explanation": "Mỗi patch $P \\times P \\times C$ được duỗi phẳng thành vector kích thước $P^2 C$ và nhân với ma trận trọng số $E \\in \\mathbb{R}^{(P^2 C) \\times D}$ để tạo ra vector $D$ chiều. Phép nhân ma trận này với các patch không chồng lấn (khoảng cách giữa các patch là $P$) chính xác là một phép tính tích chập 2D thông thường với số kênh ra là $D$, kích thước kernel $K = P$, bước nhảy stride $S = P$ và padding bằng 0. Trong thực tế (như thư viện `timm` hoặc PyTorch), `nn.Conv2d(in_channels=C, out_channels=D, kernel_size=P, stride=P)` được dùng làm cài đặt chuẩn vì tận dụng tối đa các thư viện phần cứng GPU tối ưu hóa (cuDNN)."
    }
]
