# -*- coding: utf-8 -*-
"""
Generator for Topics 9, 10 (60 Questions Total):
- Topic 9: Học tăng cường (30 câu)
- Topic 10: AI Tạo sinh (Generative AI) (30 câu)
"""
import sys
import json
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DEST_DIR = Path(__file__).parent / "theory_packs" / "topics_300"
DEST_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# TOPIC 9: HỌC TĂNG CƯỜNG (30 CÂU)
# =============================================================================
def get_topic_09():
    Q = []
    # 1. Bellman Expectation Equation
    Q.append({
        "slug": "top09-rl-01-bellman-expectation-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["MDP", "Bellman Expectation", "Value Function"],
        "difficulty": 4,
        "question": "Trong Quá trình Quyết định Markov (MDP), phương trình Kỳ vọng Bellman (Bellman Expectation Equation) cho hàm giá trị trạng thái $V^\\pi(s)$ dưới chính sách $\\pi$ có dạng phân tích đệ quy nào?",
        "options": [
            ("A", "$V^\\pi(s) = \\sum_{a \\in \\mathcal{A}} \\pi(a | s) \\sum_{s', r} P(s', r | s, a) [r + \\gamma V^\\pi(s')]$"),
            ("B", "$V^\\pi(s) = \\max_{a} [R(s, a) + \\gamma \\sum_{s'} P(s' | s, a) V^\\pi(s')]$"),
            ("C", "$V^\\pi(s) = \\sum_{a} \\pi(a | s) Q^\\pi(s, a) + \\gamma \\mathbb{E}[R]$"),
            ("D", "$V^\\pi(s) = (I - \\gamma P)^{-1} R$ chỉ khi ma trận $P$ là ma trận đối xứng")
        ],
        "correct": "A",
        "explanation": "Định nghĩa giá trị kỳ vọng của phần thưởng tích lũy là $V^\\pi(s) = \\mathbb{E}_\\pi [G_t | S_t = s] = \\mathbb{E}_\\pi [R_{t+1} + \\gamma G_{t+1} | S_t = s]$. Sử dụng quy tắc xác suất đầy đủ (Law of Total Expectation): lấy kỳ vọng theo hành động $a \\sim \\pi(\\cdot | s)$ và trạng thái kế tiếp $s', r \\sim P(\\cdot | s, a)$, ta thu được: $V^\\pi(s) = \\sum_{a} \\pi(a|s) \\sum_{s', r} P(s', r | s, a) [r + \\gamma V^\\pi(s')]$. Dưới dạng vector ma trận, phương trình viết là $V^\\pi = R^\\pi + \\gamma P^\\pi V^\\pi$."
    })

    # 2. Bellman Contraction Mapping
    Q.append({
        "slug": "top09-rl-02-bellman-contraction-banach",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Bellman Optimality", "Contraction Mapping", "Banach Fixed Point"],
        "difficulty": 5,
        "question": "Toán tử tối ưu Bellman $T^*: \\mathbb{R}^{|\\mathcal{S}|} \\to \\mathbb{R}^{|\\mathcal{S}|}$ được định nghĩa bởi $(T^* V)(s) = \\max_{a} [R(s, a) + \\gamma \\sum_{s'} P(s' | s, a) V(s')]$. Tính chất giải tích nào đảm bảo thuật toán Quy hoạch động Value Iteration luôn hội tụ về duy nhất một hàm giá trị tối ưu $V^*$?",
        "options": [
            ("A", "$T^*$ là một ánh xạ co ($\\gamma$-contraction mapping) trên không gian Banach dưới chuẩn vô cùng $\\|\\cdot\\|_\\infty$ với hệ số co $\\gamma < 1$: $\\|T^* U - T^* V\\|_\\infty \\le \\gamma \\|U - V\\|_\\infty$; theo định lý điểm bất động Banach, $T^*$ có duy nhất một điểm bất động $V^*$"),
            ("B", "$T^*$ là hàm lồi khả vi cấp hai"),
            ("C", "Ma trận chuyển trạng thái $P$ có tất cả các trị riêng nhỏ hơn 0"),
            ("D", "Toán tử $T^*$ bảo toàn tích vô hướng giữa hai vector giá trị")
        ],
        "correct": "A",
        "explanation": "Sử dụng bất đẳng thức $|\\max_a f(a) - \\max_a g(a)| \\le \\max_a |f(a) - g(a)|$: $|(T^* U)(s) - (T^* V)(s)| \\le \\gamma \\max_a \\sum_{s'} P(s'|s, a) |U(s') - V(s')| \\le \\gamma \\max_a (\\sum P) \\|U - V\\|_\\infty = \\gamma \\|U - V\\|_\\infty$. Lấy supremum theo $s$: $\\|T^* U - T^* V\\|_\\infty \\le \\gamma \\|U - V\\|_\\infty$. Vì $\\gamma \\in [0, 1)$, $T^*$ là một $\\gamma$-contraction trên không gian định chuẩn đầy đủ $(\\mathbb{R}^{|\\mathcal{S}|}, \\|\\cdot\\|_\\infty)$. Theo Định lý Điểm bất động Banach, phép lặp $V_{k+1} = T^* V_k$ hội tụ hình học về duy nhất một điểm bất động $V^* = T^* V^*$ với sai số $\\|V_k - V^*\\|_\\infty \\le \\frac{\\gamma^k}{1-\\gamma} \\|V_1 - V_0\\|_\\infty$."
    })

    # 3. Off-Policy Importance Sampling Ratio
    Q.append({
        "slug": "top09-rl-03-importance-sampling-ratio",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Importance Sampling", "Off-Policy", "Monte Carlo"],
        "difficulty": 4,
        "question": "Trong phương pháp Monte Carlo ngoài chính sách (Off-policy MC), để ước lượng giá trị của chính sách mục tiêu $\\pi$ từ quỹ đạo được sinh bởi chính sách hành vi $b$, tỷ số lấy mẫu quan trọng (Importance Sampling Ratio) $\\rho_{t:T-1}$ cho quỹ đạo từ bước $t$ đến $T-1$ được tính bằng:",
        "options": [
            ("A", "$\\rho_{t:T-1} = \\prod_{k=t}^{T-1} \\frac{\\pi(A_k | S_k)}{b(A_k | S_k)}$; xác suất chuyển trạng thái của môi trường $P(S_{k+1}|S_k, A_k)$ bị triệt tiêu hoàn toàn ở cả tử số và mẫu số"),
            ("B", "$\\rho_{t:T-1} = \\sum_{k=t}^{T-1} \\frac{\\pi(A_k | S_k)}{b(A_k | S_k)}$"),
            ("C", "$\\rho_{t:T-1} = \\prod_{k=t}^{T-1} \\frac{P(S_{k+1} | S_k, A_k)}{\\pi(A_k | S_k)}$"),
            ("D", "$\\rho_{t:T-1} = \\frac{\\pi(A_t | S_t)}{b(A_t | S_t)}$ chỉ phụ thuộc vào bước đầu tiên")
        ],
        "correct": "A",
        "explanation": "Xác suất của toàn bộ chuỗi quỹ đạo dưới chính sách $\\pi$ là $P_\\pi(\\tau) = P(S_t) \\prod_{k=t}^{T-1} \\pi(A_k|S_k) P(S_{k+1}|S_k, A_k)$. Khi chia cho xác suất của quỹ đạo tương ứng dưới chính sách $b$: $\\frac{P_\\pi(\\tau)}{P_b(\\tau)} = \\frac{P(S_t) \\prod \\pi(A_k|S_k) P(S_{k+1}|S_k, A_k)}{P(S_t) \\prod b(A_k|S_k) P(S_{k+1}|S_k, A_k)} = \\prod_{k=t}^{T-1} \\frac{\\pi(A_k|S_k)}{b(A_k|S_k)}$. Đặc điểm kỳ diệu là động học môi trường $P$ hoàn toàn biến mất, cho phép áp dụng importance sampling mà không cần biết mô hình chuyển trạng thái của môi trường."
    })

    # 4. TD(0) vs Monte Carlo Bias-Variance
    Q.append({
        "slug": "top09-rl-04-td-vs-mc-bias-variance",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["TD Learning", "Monte Carlo", "Bias-Variance Tradeoff"],
        "difficulty": 3,
        "question": "So sánh giữa phương pháp Monte Carlo (MC) và Học sai phân thời gian TD(0) trong việc cập nhật hàm giá trị, nhận định nào sau đây mô tả chính xác sự đánh đổi Bias-Variance (Độ chệch - Phương sai)?",
        "options": [
            ("A", "MC có độ chệch bằng 0 (unbiased) nhưng phương sai cao vì phụ thuộc vào toàn bộ chuỗi hành động ngẫu nhiên đến cuối tập; TD(0) có độ chệch (biased do ước lượng khởi đầu $V(S_{t+1})$ chưa đúng) nhưng phương sai thấp hơn nhiều vì chỉ phụ thuộc vào 1 bước chuyển"),
            ("B", "MC có độ chệch cao hơn TD(0)"),
            ("C", "TD(0) có phương sai cao hơn MC vì sử dụng cơ chế Bootstrapping"),
            ("D", "Cả hai phương pháp đều hoàn toàn không có độ chệch và không có phương sai")
        ],
        "correct": "A",
        "explanation": "Mục tiêu của MC là phần thưởng thực tế tích lũy $G_t = R_{t+1} + \\gamma R_{t+2} + \\dots$, có kỳ vọng chính xác bằng giá trị thực $\\mathbb{E}[G_t|S_t] = V^\\pi(S_t)$ (độ chệch bằng 0), nhưng vì tích lũy ngẫu nhiên qua nhiều bước nên phương sai rất lớn. Mục tiêu của TD(0) là $R_{t+1} + \\gamma V(S_{t+1})$, sử dụng ước lượng hiện tại của chính mô hình (bootstrapping). Nếu $V$ chưa chính xác, mục tiêu bị chệch (biased), nhưng vì chỉ chứa 1 bước ngẫu nhiên duy nhất $(R_{t+1}, S_{t+1})$, phương sai của bước cập nhật nhỏ hơn rất nhiều, giúp học nhanh và ổn định hơn."
    })

    # 5. SARSA vs Q-Learning
    Q.append({
        "slug": "top09-rl-05-sarsa-vs-q-learning-cliff",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Q-Learning", "SARSA", "On-Policy vs Off-Policy"],
        "difficulty": 4,
        "question": "Trong bài toán kinh điển 'Đi bộ bên vách đá' (Cliff Walking) sử dụng khám phá $\\epsilon$-greedy, hành vi của SARSA và Q-Learning khác nhau như thế nào và nguyên nhân toán học là gì?",
        "options": [
            ("A", "SARSA (on-policy) học đường đi an toàn cách xa vách đá vì nó tính đến nguy cơ hành động khám phá ngẫu nhiên $\\epsilon$ có thể đẩy tác nhân xuống vực; Q-Learning (off-policy) học đường đi tối ưu ôm sát mép vực nhưng thỉnh thoảng bị rơi trong lúc huấn luyện vì cập nhật theo $\\max_a Q$"),
            ("B", "SARSA luôn rơi xuống vực nhiều hơn Q-Learning"),
            ("C", "Q-Learning học đường đi an toàn xa bờ vực vì nó dùng hàm max"),
            ("D", "Hai thuật toán học ra chính xác cùng một lộ trình")
        ],
        "correct": "A",
        "explanation": "Q-Learning là thuật toán Off-policy: mục tiêu cập nhật là $R + \\gamma \\max_a Q(S', a)$, ước lượng chính sách tham lam tối ưu độc lập với chính sách thực thi hiện tại. Do đó Q-Learning tìm ra con đường ngắn nhất sát mép vực. Tuy nhiên trong khi thực thi với $\\epsilon$-greedy, xác suất $\\epsilon$ chọn hành động ngẫu nhiên sẽ làm tác nhân thỉnh thoảng bước nhầm xuống vực. SARSA là thuật toán On-policy: mục tiêu cập nhật là $R + \\gamma Q(S', A')$, trong đó $A'$ thực sự được chọn theo $\\epsilon$-greedy. SARSA nhận thức được nguy cơ rơi vực do hành vi khám phá $\\epsilon$, nên nó chọn đường đi vòng an toàn xa mép vực hơn."
    })

    # 6. Double Q-Learning Maximization Bias Proof
    Q.append({
        "slug": "top09-rl-06-double-q-learning-maximization-bias",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Double Q-Learning", "Maximization Bias", "Jensen Inequality"],
        "difficulty": 4,
        "question": "Hiện tượng 'Thiên lệch cực đại hóa' (Maximization Bias) trong Q-Learning tiêu chuẩn khiến giá trị $Q$ bị thổi phồng quá mức (overestimation). Bản chất toán học của hiện tượng này bắt nguồn từ bất đẳng thức nào?",
        "options": [
            ("A", "$\\mathbb{E}\\left[ \\max_a Q(s, a) \\right] \\ge \\max_a \\mathbb{E}[Q(s, a)]$, xuất phát từ tính lồi của hàm $\\max$ và bất đẳng thức Jensen"),
            ("B", "$\\mathbb{E}[\\min_a Q(s, a)] \\ge \\max_a \\mathbb{E}[Q(s, a)]$"),
            ("C", "Hàm số mũ $\\exp(x)$ luôn lớn hơn hàm tuyến tính"),
            ("D", "Do ma trận hiệp phương sai của phần thưởng không khả nghịch")
        ],
        "correct": "A",
        "explanation": "Giả sử tại trạng thái $s$, giá trị thực của mọi hành động đều bằng 0: $Q^*(s, a) = 0, \\forall a$. Tuy nhiên các ước lượng mẫu $Q(s, a)$ có nhiễu ngẫu nhiên với kỳ vọng 0. Khi lấy $\\max_a Q(s, a)$, ta luôn chọn giá trị có nhiễu dương lớn nhất, dẫn tới $\\mathbb{E}[\\max_a Q(s, a)] > 0$. Về mặt giải tích, hàm $f(x) = \\max_i x_i$ là hàm lồi (convex). Theo bất đẳng thức Jensen: $\\mathbb{E}[\\max_a X_a] \\ge \\max_a \\mathbb{E}[X_a]$. Double Q-Learning (van Hasselt, 2010) tách rời việc chọn hành động và đánh giá giá trị bằng hai mạng $Q_1, Q_2$: $a^* = \\arg\\max_a Q_1(s', a)$ và dùng $Q_2(s', a^*)$ để tính giá trị mục tiêu, triệt tiêu thiên lệch này."
    })

    # 7. DQN Experience Replay Theoretical Justification
    Q.append({
        "slug": "top09-rl-07-dqn-experience-replay",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["DQN", "Experience Replay", "Deep RL"],
        "difficulty": 4,
        "question": "Trong Deep Q-Networks (DQN - Mnih et al., Nature 2015), bộ đệm Phục hồi Trải nghiệm (Experience Replay Buffer) đóng vai trò then chốt giải quyết vấn đề thống kê nào trong quá trình tối ưu mạng nơ-ron sâu?",
        "options": [
            ("A", "Phá vỡ tính tương quan thời gian mạnh mẽ (temporal correlations) giữa các mẫu liên tiếp và chuyển dịch phân phối dữ liệu (non-stationary distribution), đưa dữ liệu về dạng độc lập và cùng phân phối (i.i.d.)"),
            ("B", "Tăng tốc độ thu thập mẫu từ môi trường lên $100$ lần"),
            ("C", "Loại bỏ hoàn toàn sự cần thiết của hàm mất mát"),
            ("D", "Đảm bảo tất cả các hành động đều được thử nghiệm một số lần bằng nhau")
        ],
        "correct": "A",
        "explanation": "Trong học tăng cường trực tuyến, chuỗi trải nghiệm $(s_t, a_t, r_{t+1}, s_{t+1})$ có tính phụ thuộc thời gian cực kỳ cao: trạng thái $s_{t+1}$ liên hệ mật thiết với $s_t$. Nếu huấn luyện mạng nơ-ron trực tiếp trên dòng dữ liệu tuần tự này, gradient sẽ dao động mạnh và mạng sẽ bị 'quên thảm họa' (catastrophic forgetting). Hơn nữa, chính sách thay đổi làm phân phối dữ liệu liên tục bị trôi dạt. Bằng cách lưu các bước chuyển vào bộ đệm Replay Buffer và lấy mẫu ngẫu nhiên đồng đều một mini-batch để huấn luyện, các mẫu trở nên độc lập và phân phối ổn định (i.i.d.), thỏa mãn giả định cốt lõi của giải thuật SGD."
    })

    # 8. Prioritized Experience Replay Importance Sampling
    Q.append({
        "slug": "top09-rl-08-per-importance-sampling-weights",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["PER", "DQN", "Importance Sampling"],
        "difficulty": 4,
        "question": "Trong Prioritized Experience Replay (PER - Schaul et al., ICLR 2016), các mẫu có sai số TD lớn $|\\delta_i|$ được ưu tiên lấy mẫu với xác suất $P(i) = \\frac{p_i^\\alpha}{\\sum p_k^\\alpha}$. Để bù trừ sự thiên lệch phân phối do việc lấy mẫu không đồng đều này gây ra, trọng số lấy mẫu quan trọng $w_i$ được áp dụng vào hàm mất mát có công thức là:",
        "options": [
            ("A", "$w_i = \\left( \\frac{1}{N \\cdot P(i)} \\right)^\\beta$ với $\\beta$ tăng dần từ $\\beta_0$ lên 1 trong quá trình huấn luyện"),
            ("B", "$w_i = N \\cdot P(i)$"),
            ("C", "$w_i = \\frac{1}{|\\delta_i|}$"),
            ("D", "$w_i = \\exp(-\\alpha P(i))$")
        ],
        "correct": "A",
        "explanation": "Việc ưu tiên các mẫu có sai số TD lớn làm thay đổi phân phối kỳ vọng của hàm mất mát, khiến mô hình chỉ tập trung vào các mẫu khó và dẫn tới nghiệm bị chệch nghiêm trọng. Theo lý thuyết Importance Sampling, để khôi phục lại phân phối kỳ vọng không chệch ban đầu, mỗi mẫu phải được nhân với trọng số tỷ lệ nghịch với xác suất lấy mẫu của nó: $w_i \\propto (N \\cdot P(i))^{-\\beta}$. Khi $\\beta = 1$, sự thiên lệch được hiệu chỉnh hoàn toàn 100%. Trong thực tế, $\\beta$ được tăng dần theo thời gian từ giá trị nhỏ (ví dụ 0.4) lên 1 ở cuối quá trình huấn luyện để đảm bảo sự ổn định khi mạng hội tụ."
    })

    # 9. Dueling DQN Identifiability
    Q.append({
        "slug": "top09-rl-09-dueling-dqn-identifiability",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Dueling DQN", "Advantage Function", "Identifiability"],
        "difficulty": 4,
        "question": "Kiến trúc Dueling DQN (Wang et al., ICML 2016) phân rã giá trị hành động thành nhánh giá trị trạng thái $V(s)$ và nhánh lợi thế $A(s, a)$. Để giải quyết vấn đề bất định (unidentifiability - tức nhiều cặp $(V, A)$ khác nhau cho ra cùng một giá trị $Q = V + A$), công thức gộp nhánh chuẩn mực được sử dụng là:",
        "options": [
            ("A", "$Q(s, a; \\theta) = V(s; \\theta, \\beta) + \\left( A(s, a; \\theta, \\alpha) - \\frac{1}{|\\mathcal{A}|} \\sum_{a'} A(s, a'; \\theta, \\alpha) \\right)$"),
            ("B", "$Q(s, a; \\theta) = V(s; \\theta, \\beta) + A(s, a; \\theta, \\alpha)$"),
            ("C", "$Q(s, a; \\theta) = V(s; \\theta, \\beta) \\times A(s, a; \\theta, \\alpha)$"),
            ("D", "$Q(s, a; \\theta) = \\max(V(s), A(s, a))$")
        ],
        "correct": "A",
        "explanation": "Nếu chỉ đơn giản dùng $Q = V + A$, với bất kỳ hằng số $c$, ta có thể cộng $c$ vào $V$ và trừ $c$ khỏi $A$ mà $Q$ không đổi (hệ phương trình vô số nghiệm, mạng không thể học tách bạch ý nghĩa vật lý của $V$ và $A$). Một giải pháp là ép $\\max_a A(s, a) = 0$ bằng cách trừ $\\max_{a'} A(s, a')$, khi đó $V(s) = \\max_a Q(s, a)$. Tuy nhiên phép trừ giá trị trung bình $\\frac{1}{|\\mathcal{A}|} \\sum_{a'} A(s, a')$ hoạt động ổn định hơn nhiều trong thực nghiệm vì nó làm mịn gradient: một thay đổi nhỏ ở hành động tối ưu không làm rung lắc đột ngột toàn bộ nhánh giá trị $V$."
    })

    # 10. Policy Gradient Theorem Derivation
    Q.append({
        "slug": "top09-rl-10-policy-gradient-theorem",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Policy Gradient", "Likelihood Ratio", "Sutton"],
        "difficulty": 4,
        "question": "Định lý Gradient Chính sách (Policy Gradient Theorem - Sutton et al., 1999) khẳng định rằng đạo hàm của hàm mục tiêu hiệu năng $J(\\theta) = \\mathbb{E}_{\\tau \\sim \\pi_\\theta} [R(\\tau)]$ theo tham số chính sách $\\theta$ có dạng đóng đẹp đẽ nào mà KHÔNG PHỤ THUỘC vào đạo hàm của phân phối trạng thái $\\nabla_\\theta d^\\pi(s)$?",
        "options": [
            ("A", "$\\nabla_\\theta J(\\theta) \\propto \\sum_{s \\in \\mathcal{S}} d^\\pi(s) \\sum_{a \\in \\mathcal{A}} Q^\\pi(s, a) \\nabla_\\theta \\pi_\\theta(a | s) = \\mathbb{E}_{\\pi_\\theta} [\\nabla_\\theta \\log \\pi_\\theta(a | s) Q^\\pi(s, a)]$"),
            ("B", "$\\nabla_\\theta J(\\theta) = \\mathbb{E}[\\nabla_\\theta Q^\\pi(s, a)]$"),
            ("C", "$\\nabla_\\theta J(\\theta) = \\sum_{s} \\nabla_\\theta d^\\pi(s) V^\\pi(s)$"),
            ("D", "$\\nabla_\\theta J(\\theta) = \\mathbb{E}[\\nabla_\\theta R(s, a)]$")
        ],
        "correct": "A",
        "explanation": "Hàm mục tiêu là $J(\\theta) = \\sum_s d^\\pi(s) \\sum_a \\pi_\\theta(a|s) Q^\\pi(s, a)$. Khi lấy đạo hàm theo $\\theta$, về nguyên tắc ta phải lấy đạo hàm của cả $d^\\pi(s)$ (phân phối dừng của trạng thái bị ảnh hưởng phức tạp bởi chính sách và động học môi trường). Phép chứng minh kỳ diệu của Sutton et al. sử dụng khai triển đệ quy chứng minh rằng tất cả các số hạng chứa $\\nabla_\\theta d^\\pi(s)$ đều triệt tiêu lẫn nhau. Kết quả còn lại chỉ chứa $\\nabla_\\theta \\pi_\\theta(a|s) = \\pi_\\theta(a|s) \\nabla_\\theta \\log \\pi_\\theta(a|s)$, cho phép lấy mẫu không chệch trực tiếp từ tương tác thực tế."
    })

    # 11. REINFORCE Baseline Variance Reduction
    Q.append({
        "slug": "top09-rl-11-reinforce-baseline-unbiased",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["REINFORCE", "Baseline", "Variance Reduction"],
        "difficulty": 4,
        "question": "Trong thuật toán REINFORCE, việc trừ một hàm đường cơ sở tùy ý $b(s)$ (chỉ phụ thuộc vào trạng thái $s$) khỏi phần thưởng tích lũy: $\\nabla_\\theta J(\\theta) = \\mathbb{E}[\\nabla_\\theta \\log \\pi_\\theta(A_t | S_t) (G_t - b(S_t))]$ giúp giảm phương sai mà KHÔNG LÀM THAY ĐỔI kỳ vọng vì lý do toán học nào?",
        "options": [
            ("A", "Kỳ vọng của số hạng trừ thêm đúng bằng 0: $\\mathbb{E}_{A_t \\sim \\pi}[\\nabla_\\theta \\log \\pi_\\theta(A_t | S_t) b(S_t)] = b(S_t) \\sum_{a} \\nabla_\\theta \\pi_\\theta(a | S_t) = b(S_t) \\nabla_\\theta (1) = 0$"),
            ("B", "Vì hàm $b(s)$ luôn có đạo hàm bằng 0 theo $\\theta$"),
            ("C", "Vì $G_t$ và $b(S_t)$ độc lập tuyến tính với nhau"),
            ("D", "Do tính chất đối xứng của phân phối phần thưởng Gauss")
        ],
        "correct": "A",
        "explanation": "Xét kỳ vọng theo phân phối hành động tại trạng thái $s$: $\\sum_a \\pi_\\theta(a|s) \\nabla_\\theta \\log \\pi_\\theta(a|s) b(s) = \\sum_a \\pi_\\theta(a|s) \\frac{\\nabla_\\theta \\pi_\\theta(a|s)}{\\pi_\\theta(a|s)} b(s) = b(s) \\sum_a \\nabla_\\theta \\pi_\\theta(a|s) = b(s) \\nabla_\\theta [\\sum_a \\pi_\\theta(a|s)] = b(s) \\nabla_\\theta (1) = 0$. Vì kỳ vọng của số hạng đường cơ sở bằng 0 tuyệt đối, việc trừ $b(s)$ không tạo ra bất kỳ độ chệch nào (unbiased). Khi chọn $b(s) \\approx V(s)$, độ lệch $G_t - V(S_t)$ dao động quanh 0 với biên độ nhỏ, làm giảm mạnh phương sai của gradient."
    })

    # 12. Generalized Advantage Estimation (GAE)
    Q.append({
        "slug": "top09-rl-12-gae-exponential-discount",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["GAE", "Advantage Estimation", "PPO"],
        "difficulty": 4,
        "question": "Thuật toán Ước lượng Lợi thế Khái quát hóa (Generalized Advantage Estimation - GAE, Schulman et al., ICLR 2016) định nghĩa $\\hat{A}_t^{\\text{GAE}(\\gamma, \\lambda)} = \\sum_{l=0}^\\infty (\\gamma \\lambda)^l \\delta_{t+l}^V$ với sai số TD $\\delta_t^V = R_{t+1} + \\gamma V(S_{t+1}) - V(S_t)$. Hai trường hợp giới hạn đặc biệt khi $\\lambda = 0$ và $\\lambda = 1$ tương ứng với các ước lượng nào?",
        "options": [
            ("A", "$\\lambda = 0$ tương ứng với sai số TD 1 bước thuần túy $\\delta_t^V$ (phương sai thấp nhất, độ chệch cao nhất); $\\lambda = 1$ tương ứng với ước lượng Monte Carlo đầy đủ $\\sum \\gamma^l R_{t+l+1} - V(S_t)$ (độ chệch bằng 0, phương sai cao nhất)"),
            ("B", "$\\lambda = 0$ là Monte Carlo và $\\lambda = 1$ là TD(0)"),
            ("C", "$\\lambda = 0$ làm cho lợi thế bằng 0 ở mọi bước"),
            ("D", "$\\lambda = 1$ tương ứng với thuật toán Q-Learning")
        ],
        "correct": "A",
        "explanation": "Khi $\\lambda = 0$, $(\\gamma \\lambda)^l = 0$ với mọi $l > 0$, chuỗi chỉ còn hạng tử đầu tiên: $\\hat{A}_t^{\\text{GAE}(\\gamma, 0)} = \\delta_t^V = R_{t+1} + \\gamma V(S_{t+1}) - V(S_t)$, chính là ước lượng TD(0) có phương sai tối thiểu nhưng phụ thuộc hoàn toàn vào độ chệch của $V$. Khi $\\lambda = 1$, chuỗi trở thành tổng rút gọn (telescoping sum): $\\sum_{l=0}^\\infty \\gamma^l (R_{t+l+1} + \\gamma V(S_{t+l+1}) - V(S_{t+l})) = \\sum_{l=0}^\\infty \\gamma^l R_{t+l+1} - V(S_t) = G_t - V(S_t)$, chính là ước lượng MC có độ chệch bằng 0 nhưng phương sai lớn. Tham số $\\lambda \\in [0, 1]$ (thường chọn $0.95$) điều chỉnh linh hoạt sự đánh đổi này."
    })

    # 13. PPO Clipped Surrogate Objective
    Q.append({
        "slug": "top09-rl-13-ppo-clipped-objective",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["PPO", "Clipped Objective", "Policy Optimization"],
        "difficulty": 4,
        "question": "Hàm mục tiêu tối ưu hóa chính sách cắt xén PPO-Clip (Schulman et al., 2017) với tỷ số xác suất $r_t(\\theta) = \\frac{\\pi_\\theta(a_t | s_t)}{\\pi_{\\theta_{\\text{old}}}(a_t | s_t)}$ được định nghĩa là $L^{\\text{CLIP}}(\\theta) = \\hat{\\mathbb{E}}_t \\left[ \\min(r_t(\\theta) \\hat{A}_t, \\text{clip}(r_t(\\theta), 1-\\epsilon, 1+\\epsilon) \\hat{A}_t) \\right]$. Vai trò của toán tử lấy giá trị nhỏ nhất $\\min$ là gì?",
        "options": [
            ("A", "Tạo ra một chặn dưới bi quan (Pessimistic Lower Bound), ngăn không cho hàm mục tiêu tăng quá mức khi tỷ số $r_t$ thay đổi lớn, chỉ phạt khi sự thay đổi chính sách làm tình hình tồi tệ hơn"),
            ("B", "Tăng tốc độ tính toán gradient trên GPU"),
            ("C", "Ép tỷ số $r_t(\\theta)$ luôn bằng chính xác 1"),
            ("D", "Đảm bảo ma trận Hessian luôn xác định âm")
        ],
        "correct": "A",
        "explanation": "Xét hai trường hợp của lợi thế: (1) Nếu $\\hat{A}_t > 0$ (hành động tốt hơn trung bình): mục tiêu muốn tăng $\\pi_\\theta$, tức $r_t > 1$. Khi $r_t > 1 + \\epsilon$, số hạng bị kẹp thành $(1 + \\epsilon) \\hat{A}_t$. Phép $\\min$ sẽ chặn không cho điểm thưởng tiếp tục tăng khi bước nhảy chính sách quá lớn; (2) Nếu $\\hat{A}_t < 0$ (hành động kém hơn trung bình): mục tiêu muốn giảm $\\pi_\\theta$, tức $r_t < 1$. Khi $r_t < 1 - \\epsilon$, số hạng bị kẹp thành $(1 - \\epsilon) \\hat{A}_t$. Vì $\\hat{A}_t < 0$, giá trị bị kẹp lớn hơn $r_t \\hat{A}_t$, nên phép $\\min$ sẽ chọn giá trị chưa kẹp $r_t \\hat{A}_t$ (tiếp tục phạt nặng chính sách nếu nó làm hành động xấu tăng thêm). Kết quả tạo ra giới hạn an toàn bi quan."
    })

    # 14. Soft Actor-Critic (SAC) Maximum Entropy
    Q.append({
        "slug": "top09-rl-14-sac-maximum-entropy-framework",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["SAC", "Maximum Entropy", "Continuous Control"],
        "difficulty": 4,
        "question": "Khung học tăng cường cực đại hóa Entropy (Maximum Entropy RL) trong Soft Actor-Critic (SAC - Haarnoja et al., ICML 2018) bổ sung số hạng entropy $\\mathcal{H}(\\pi(\\cdot|s))$ vào mục tiêu: $J(\\pi) = \\sum_t \\mathbb{E} [R(s_t, a_t) + \\alpha \\mathcal{H}(\\pi(\\cdot | s_t))]$. Lợi ích cốt lõi của nhiệt độ entropy $\\alpha > 0$ là gì?",
        "options": [
            ("A", "Khuyến khích chính sách khám phá rộng khắp không gian hành động, ngăn ngừa chính sách sụp đổ sớm vào các cực tiểu cục bộ (early sub-optimal collapse), và học được nhiều giải pháp tối ưu tương đương nhau"),
            ("B", "Biến bài toán không lồi thành bài toán quy hoạch tuyến tính"),
            ("C", "Triệt tiêu hoàn toàn sự phụ thuộc vào mạng Critic"),
            ("D", "Làm cho phần thưởng môi trường luôn nhận giá trị dương")
        ],
        "correct": "A",
        "explanation": "Trong RL truyền thống, chính sách chỉ tối đa hóa phần thưởng, thường nhanh chóng hội tụ vào một hành động khả dĩ cục bộ duy nhất và ngừng khám phá. Bằng cách khuyến khích entropy $\\mathcal{H}(\\pi) = \\mathbb{E}[-\\log \\pi(a|s)]$ lớn nhất có thể, mô hình bị phạt nếu quá tự tin vào một hành động duy nhất, buộc phải duy trì phân phối hành động ngẫu nhiên rộng khắp (đặc biệt ở các trạng thái mà các hành động đều có giá trị tương đương). Điều này tăng cường khả năng thích ứng khi môi trường thay đổi và khám phá sâu các chiến lược đa dạng."
    })

    # 15. TD3 Three Enhancements
    Q.append({
        "slug": "top09-rl-15-td3-three-tricks",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["TD3", "Continuous Control", "Overestimation Bias"],
        "difficulty": 4,
        "question": "Thuật toán Twin Delayed DDPG (TD3 - Fujimoto et al., ICML 2018) giải quyết hiện tượng thổi phồng giá trị và mất ổn định của DDPG trong không gian hành động liên tục bằng 3 cải tiến kỹ thuật đồng thời nào?",
        "options": [
            ("A", "Clipped Double Q-Learning (dùng 2 mạng Critic và lấy $\\min(Q_1, Q_2)$), Delayed Policy Updates (chỉ cập nhật Actor và Target network sau mỗi $d$ bước cập nhật Critic), và Target Policy Smoothing (thêm nhiễu bị kẹp vào hành động mục tiêu)"),
            ("B", "Thay thế Actor bằng cây quyết định, dùng 3 mạng Critic, và tăng tốc độ học"),
            ("C", "Lượng tử hóa hành động liên tục thành rời rạc"),
            ("D", "Sử dụng thuật toán di truyền kết hợp lan truyền ngược")
        ],
        "correct": "A",
        "explanation": "TD3 khắc phục 3 điểm yếu cố hữu của DDPG: (1) Clipped Double Q-learning: duy trì hai hàm Critic $Q_{\\theta_1}, Q_{\\theta_2}$ và tính mục tiêu bằng $\\min_{i=1, 2} Q_{\\theta_i'}(s', a')$, ngăn chặn hoàn toàn overestimation bias; (2) Delayed Policy Updates: Critic cần thời gian hội tụ để ước lượng chính xác hơn trước khi Actor điều chỉnh chính sách theo gradient của Critic; (3) Target Policy Smoothing: thêm nhiễu Gauss kẹp $\\epsilon \\sim \\text{clip}(\\mathcal{N}(0, \\sigma), -c, c)$ vào hành động mục tiêu $a' = \\pi(s') + \\epsilon$, dựa trên trực giác rằng các hành động tương tự nhau phải có giá trị tương tự nhau."
    })

    # 16. MCTS PUCT Selection Formula
    Q.append({
        "slug": "top09-rl-16-mcts-puct-formula",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["MCTS", "AlphaGo", "PUCT"],
        "difficulty": 5,
        "question": "Trong thuật toán Tìm kiếm Cây Monte Carlo của AlphaZero (Silver et al., Science 2018), ở bước Lựa chọn (Selection), hành động được chọn tại mỗi nút $s$ theo công thức biến thể UCB (công thức PUCT) nào?",
        "options": [
            ("A", "$a_t = \\arg\\max_a \\left[ Q(s, a) + c_{\\text{puct}} P(s, a) \\frac{\\sqrt{\\sum_b N(s, b)}}{1 + N(s, a)} \\right]$, kết hợp giá trị trung bình khai thác $Q(s, a)$, xác suất tiên nghiệm từ mạng chính sách $P(s, a)$, và số lượt thăm $N(s, a)$"),
            ("B", "$a_t = \\arg\\max_a Q(s, a)$"),
            ("C", "$a_t = \\arg\\max_a P(s, a)$"),
            ("D", "$a_t = \\arg\\min_a N(s, a)$")
        ],
        "correct": "A",
        "explanation": "Công thức PUCT (Predictor Upper Confidence bounds applied to Trees) cân bằng tối ưu giữa Khai thác (Exploitation) và Khám phá (Exploration): Thành phần thứ nhất $Q(s, a)$ là giá trị đánh giá trung bình từ các lượt duyệt trước. Thành phần thứ hai là tiền thưởng khám phá (exploration bonus): $P(s, a)$ là xác suất tiên nghiệm do mạng nơ-ron chính sách dự đoán; tử số $\\sqrt{\\sum N(s, b)}$ khuyến khích khám phá các nút cha được thăm nhiều; mẫu số $1 + N(s, a)$ làm tiền thưởng khám phá giảm dần khi hành động đó đã được thử nghiệm nhiều lần. Khi $N \\to \\infty$, $Q(s, a)$ sẽ chi phối hoàn toàn việc lựa chọn."
    })

    # 17. Multi-Agent CTDE Framework
    Q.append({
        "slug": "top09-rl-17-marl-ctde-paradigm",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["MARL", "CTDE", "QMIX"],
        "difficulty": 4,
        "question": "Khung huấn luyện 'Tập trung lúc Huấn luyện, Phi tập trung lúc Thực thi' (Centralized Training with Decentralized Execution - CTDE như MAPPO, QMIX) giải quyết thách thức cốt lõi nào của Học tăng cường Đa tác nhân (Multi-Agent RL)?",
        "options": [
            ("A", "Giải quyết hiện tượng Môi trường không dừng (Non-stationarity) trong lúc huấn luyện (khi các tác nhân khác liên tục thay đổi chính sách) bằng cách cung cấp trạng thái toàn cục cho Critic, trong khi mỗi Actor chỉ sử dụng quan sát cục bộ của riêng mình để đưa ra quyết định độc lập lúc thực thi"),
            ("B", "Tất cả các tác nhân bị ép buộc phải thực hiện cùng một hành động"),
            ("C", "Loại bỏ hoàn toàn sự cần thiết của giao tiếp mạng giữa các máy tính"),
            ("D", "Giảm số lượng tác nhân về 1 tác nhân duy nhất")
        ],
        "correct": "A",
        "explanation": "Trong Multi-Agent RL, nếu mỗi tác nhân học độc lập (Independent Q-Learning), từ góc nhìn của một tác nhân, môi trường liên tục biến đổi (non-stationary) vì các tác nhân khác đang thay đổi chính sách, làm mất hiệu lực định lý hội tụ MDP. Ngược lại, nếu thực thi tập trung, việc phối hợp đòi hỏi băng thông truyền thông tức thời và không khả thi trong môi trường thực. CTDE dung hòa cả hai: Trong lúc huấn luyện (ngoại tuyến trong simulator), Critic được quyền truy cập trạng thái toàn cục $S$ và hành động của mọi tác nhân $(a_1, \\dots, a_N)$ để đánh giá chính xác; lúc kiểm thử thực tế, Critic bị loại bỏ, mỗi Actor chỉ cần quan sát cục bộ $o_i$ để suy luận."
    })

    # 18. QMIX Individual-Global-Max (IGM)
    Q.append({
        "slug": "top09-rl-18-qmix-monotonicity-igm",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["QMIX", "MARL", "Monotonicity"],
        "difficulty": 5,
        "question": "Trong thuật toán phối hợp đa tác nhân QMIX (Rashid et al., ICML 2018), điều kiện tính đơn điệu (Monotonicity condition) nào được áp đặt lên mạng Mixing Network để đảm bảo tính nhất quán Individual-Global-Max (IGM: $\\arg\\max_{\\mathbf{a}} Q_{\\text{tot}}(\\mathbf{s}, \\mathbf{a}) = (\\arg\\max_{a_1} Q_1(s_1, a_1), \\dots, \\arg\\max_{a_n} Q_n(s_n, a_n))$)?",
        "options": [
            ("A", "Đạo hàm riêng của giá trị tổng thể theo giá trị của từng tác nhân cá nhân luôn không âm: $\\frac{\\partial Q_{\\text{tot}}}{\\partial Q_a} \\ge 0, \\forall a \\in \\{1, \\dots, n\\}$, đạt được bằng cách ép các ma trận trọng số của Mixing Network là số dương (thông qua hàm trị tuyệt đối hoặc hàm mũ)"),
            ("B", "Tổng các giá trị cá nhân phải bằng đúng $Q_{\\text{tot}}$"),
            ("C", "Tất cả các hàm giá trị cá nhân $Q_a$ phải độc lập tuyến tính"),
            ("D", "Mạng trộn chỉ được phép sử dụng các tầng tích chập 1D")
        ],
        "correct": "A",
        "explanation": "Để việc thực thi phi tập trung đạt tối ưu toàn cục, hành động tham lam của tập thể $\\arg\\max_{\\mathbf{a}} Q_{\\text{tot}}$ phải trùng khớp với tập hợp các hành động tham lam cục bộ $\\arg\\max_{a_i} Q_i$. Điều kiện đủ cho tính chất IGM này là $Q_{\\text{tot}}$ là hàm đồng biến đơn điệu theo từng $Q_i$: $\\frac{\\partial Q_{\\text{tot}}}{\\partial Q_i} \\ge 0$. QMIX hiện thực hóa điều kiện này bằng cách thiết kế Mixing Network nhận các $Q_i$ làm đầu vào và có trọng số $W$ được sinh bởi Hypernetwork từ trạng thái toàn cục $s$. Các trọng số $W$ được đưa qua hàm trị tuyệt đối ($|W| \\ge 0$), đảm bảo gradient luôn dương."
    })

    # 19. Offline RL Out-of-Distribution Actions (CQL)
    Q.append({
        "slug": "top09-rl-19-offline-rl-cql-lower-bound",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Offline RL", "CQL", "OOD Actions"],
        "difficulty": 5,
        "question": "Trong Học tăng cường Ngoại tuyến (Offline RL), các thuật toán chuẩn như Q-Learning thất bại nặng nề do sai số ngoại suy (Extrapolation Error) trên các hành động ngoài phân phối (Out-of-Distribution - OOD). Thuật toán Conservative Q-Learning (CQL - Kumar et al., NeurIPS 2020) giải quyết vấn đề này bằng cách nào?",
        "options": [
            ("A", "Cộng thêm một số hạng phạt vào hàm mất mát để hạ thấp có hệ thống giá trị $Q(s, a)$ của các hành động OOD đồng thời đẩy giá trị của các hành động có trong tập dữ liệu tĩnh lên, chứng minh tạo ra một chặn dưới an toàn cho hàm giá trị thực: $\\hat{Q}^{\\text{CQL}}(s, a) \\le Q^*(s, a)$"),
            ("B", "Xóa bỏ tất cả các mẫu có phần thưởng âm khỏi tập dữ liệu"),
            ("C", "Cho phép tác nhân gửi truy vấn tương tác trực tiếp với môi trường thực"),
            ("D", "Khởi tạo trọng số mạng Critic bằng các số 0 tuyệt đối")
        ],
        "correct": "A",
        "explanation": "Trong Offline RL, tác nhân chỉ được học trên tập dữ liệu tĩnh $\\mathcal{D}$ mà không được tương tác với môi trường. Khi tính $\\max_a Q(s', a)$, toán tử $\\max$ có xu hướng chọn các hành động OOD mà mạng chưa từng thấy nhưng vô tình gán giá trị cao ảo do sai số xấp xỉ hàm. Lỗi này tích lũy qua các bước bootstrapping làm giá trị nổ tung. CQL bổ sung số hạng điều chuẩn: cực tiểu hóa giá trị $Q$ dưới phân phối chính sách hiện tại đồng thời cực đại hóa giá trị $Q$ dưới phân phối dữ liệu $\\mathcal{D}$: $\\min_Q \\alpha (\\mathbb{E}_{a \\sim \\pi}[Q(s, a)] - \\mathbb{E}_{a \\sim \\mathcal{D}}[Q(s, a)]) + \\frac{1}{2} \\mathbb{E}[\\mathcal{L}_{\\text{TD}}]$. Kumar et al. chứng minh về mặt toán học rằng nghiệm của CQL luôn là cận dưới bảo thủ của giá trị thực."
    })

    # 20. Decision Transformer Sequence Modeling
    Q.append({
        "slug": "top09-rl-20-decision-transformer-rtg",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Decision Transformer", "Sequence Modeling", "Offline RL"],
        "difficulty": 4,
        "question": "Mô hình Decision Transformer (Chen et al., NeurIPS 2021) tái định hình bài toán Học tăng cường thành bài toán Mô hình hóa Chuỗi có điều kiện (Conditional Sequence Modeling). Quỹ đạo đưa vào kiến trúc Transformer được biểu diễn dưới dạng chuỗi token nào?",
        "options": [
            ("A", "$\\tau = (\\hat{R}_1, s_1, a_1, \\hat{R}_2, s_2, a_2, \\dots, \\hat{R}_T, s_T, a_T)$, trong đó $\\hat{R}_t = \\sum_{k=t}^T r_k$ là Phần thưởng còn lại kỳ vọng (Return-to-Go)"),
            ("B", "$\\tau = (s_1, a_1, r_1, s_2, a_2, r_2, \\dots)$"),
            ("C", "$\\tau = (a_1, a_2, \\dots, a_T)$ chỉ gồm các hành động"),
            ("D", "$\\tau = (V(s_1), Q(s_1, a_1), \\dots)$")
        ],
        "correct": "A",
        "explanation": "Thay vì dùng quy hoạch động, TD learning hay Actor-Critic, Decision Transformer biểu diễn quỹ đạo như một chuỗi gồm 3 loại token xen kẽ: (Return-to-Go, State, Action). Điểm đột phá là Return-to-Go (RTG): $\\hat{R}_t = \\sum_{t'=t}^T r_{t'}$ đại diện cho tổng phần thưởng tích lũy từ bước $t$ đến hết tập. Bằng cách huấn luyện một mạng Transformer tự hồi quy Causal chuẩn để dự đoán token hành động $a_t$ từ tiền tố $(\\hat{R}_{\\le t}, s_{\\le t}, a_{<t})$, trong giai đoạn suy luận kiểm thử, người dùng chỉ cần mớm một giá trị mong muốn cao cho $\\hat{R}_1$ (ví dụ điểm số tối đa của trò chơi), và Transformer sẽ tự động sinh ra chuỗi hành động dẫn tới phần thưởng cao đó."
    })

    # 21. Continuous DPG Silver 2014
    Q.append({
        "slug": "top09-rl-21-deterministic-policy-gradient",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["DPG", "Deterministic Policy", "Silver"],
        "difficulty": 5,
        "question": "Định lý Gradient Chính sách Xác định (Deterministic Policy Gradient - Silver et al., ICML 2014) cho chính sách tất định $a = \\mu_\\theta(s)$ có công thức gradient nào sau đây?",
        "options": [
            ("A", "$\\nabla_\\theta J(\\mu_\\theta) = \\mathbb{E}_{s \\sim d^\\mu} \\left[ \\left. \\nabla_\\theta \\mu_\\theta(s) \\nabla_a Q^\\mu(s, a) \\right|_{a = \\mu_\\theta(s)} \\right]$"),
            ("B", "$\\nabla_\\theta J(\\mu_\\theta) = \\mathbb{E}[\\nabla_\\theta \\log \\mu_\\theta(s) Q(s, \\mu(s))]$"),
            ("C", "$\\nabla_\\theta J(\\mu_\\theta) = \\nabla_\\theta \\mathbb{E}[R(s, \\mu(s))]$"),
            ("D", "Chính sách xác định không thể tính được gradient vì không có hàm logarit xác suất")
        ],
        "correct": "A",
        "explanation": "Trong chính sách ngẫu nhiên $\\pi(a|s)$, gradient đòi hỏi tích phân trên toàn bộ không gian hành động. Silver et al. chứng minh định lý nền tảng: với chính sách tất định $a = \\mu_\\theta(s)$, gradient của hàm mục tiêu hiệu năng theo $\\theta$ chỉ đơn giản là tích của đạo hàm Jacobian của chính sách theo tham số và gradient của hàm Critic theo vector hành động: $\\nabla_\\theta J = \\mathbb{E}_{s \\sim d}[\\nabla_\\theta \\mu_\\theta(s) \\nabla_a Q(s, a)|_{a=\\mu(s)}]$. Đây là dạng áp dụng trực tiếp quy tắc đạo hàm hàm hợp (Chain Rule). Kết quả này mở đường cho các giải thuật Deep RL liên tục hiệu năng cao như DDPG và TD3."
    })

    # 22. Random Network Distillation (RND) Exploration
    Q.append({
        "slug": "top09-rl-22-rnd-exploration-bonus",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["RND", "Exploration", "Intrinsic Reward"],
        "difficulty": 4,
        "question": "Phương pháp Chưng cất Mạng Ngẫu nhiên (Random Network Distillation - RND, Burda et al., ICLR 2019) tạo ra phần thưởng nội tại (intrinsic exploration bonus) để giải quyết các môi trường phần thưởng cực kỳ thưa thớt (như Montezuma's Revenge) dựa trên cơ chế nào?",
        "options": [
            ("A", "Sai số dự báo $\\|\\hat{f}(s; \\theta) - f(s)\\|^2$ giữa một mạng dự đoán khả học $\\hat{f}$ và một mạng mục tiêu cố định được khởi tạo ngẫu nhiên $f$; các trạng thái mới lạ chưa từng gặp sẽ có sai số dự báo cao"),
            ("B", "Đếm số lần một trạng thái được ghé thăm bằng bảng băm"),
            ("C", "Tính khoảng cách Euclidean giữa trạng thái hiện tại và trạng thái đích"),
            ("D", "Đo lường entropy của các nút bấm trên bàn phím")
        ],
        "correct": "A",
        "explanation": "Các phương pháp dự báo động học môi trường cũ (như ICM dự đoán $s_{t+1}$ từ $s_t, a_t$) gặp phải 'bẫy TV nhiễu' (Noisy-TV problem): nếu môi trường có nguồn nhiễu ngẫu nhiên không thể dự đoán, mô hình sẽ bị thu hút vĩnh viễn vào đó vì sai số luôn cao. RND khắc phục hoàn hảo: Sử dụng hai mạng nơ-ron: (1) Mạng mục tiêu $f$ cố định ngẫu nhiên trọng số vĩnh viễn; (2) Mạng dự báo $\\hat{f}_\\theta$ học cách khớp đầu ra của $f$. Khi tác nhân thăm lại các trạng thái quen thuộc, $\\hat{f}$ nhanh chóng học được và sai số tiến về 0. Khi gặp trạng thái hoàn toàn mới, sai số dự báo rất lớn, tạo thành phần thưởng tò mò nội tại mà hoàn toàn miễn nhiễm với bẫy Noisy-TV."
    })

    # 23. Contraction Mapping Policy Evaluation Linear System
    Q.append({
        "slug": "top09-rl-23-policy-evaluation-linear-system",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Policy Evaluation", "Linear Algebra", "Dynamic Programming"],
        "difficulty": 3,
        "question": "Trong bước Đánh giá Chính sách (Policy Evaluation) của thuật toán Policy Iteration với số trạng thái $|\mathcal{S}| = n$, vector giá trị $V^\pi$ có thể được giải chính xác bằng đại số tuyến tính thông qua nghiệm của hệ phương trình nào?",
        "options": [
            ("A", "$V^\\pi = (I - \\gamma P^\\pi)^{-1} R^\\pi$, trong đó ma trận $(I - \\gamma P^\\pi)$ luôn khả nghịch vì bán kính phổ $\\rho(\\gamma P^\\pi) \\le \\gamma < 1$"),
            ("B", "$V^\\pi = (P^\\pi - \\gamma I)^{-1} R^\\pi$"),
            ("C", "$V^\\pi = \\gamma (P^\\pi)^T R^\\pi$"),
            ("D", "$V^\\pi = (I + \\gamma P^\\pi) R^\\pi$")
        ],
        "correct": "A",
        "explanation": "Phương trình Bellman dạng ma trận là $V^\\pi = R^\\pi + \\gamma P^\\pi V^\\pi \\iff (I - \\gamma P^\\pi) V^\\pi = R^\\pi$. Vì $P^\\pi$ là ma trận ngẫu nhiên (tổng mỗi hàng bằng 1, chuẩn $\\|P^\\pi\\|_\\infty = 1$), và $\\gamma < 1$, ta có $\\|\\gamma P^\\pi\\|_\\infty \\le \\gamma < 1$. Do đó bán kính phổ của $\\gamma P^\\pi$ nhỏ hơn 1 nghiêm ngặt. Theo định lý chuỗi Neumann, ma trận $(I - \\gamma P^\\pi)$ luôn khả nghịch và nghịch đảo có thể biểu diễn thành $\\sum_{k=0}^\\infty (\\gamma P^\\pi)^k$. Do đó hệ phương trình luôn có nghiệm duy nhất $V^\\pi = (I - \\gamma P^\\pi)^{-1} R^\\pi$ với độ phức tạp giải $O(n^3)$."
    })

    # 24. GAIL Discriminator Formulation
    Q.append({
        "slug": "top09-rl-24-gail-imitation-learning",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["GAIL", "Imitation Learning", "Occupancy Measure"],
        "difficulty": 5,
        "question": "Học Bắt chước Đối kháng Sinh (Generative Adversarial Imitation Learning - GAIL, Ho & Ermon, NeurIPS 2016) bỏ qua giai đoạn trung gian tìm hàm phần thưởng của Inverse RL bằng cách tối ưu hóa trực tiếp độ đo chiếm dụng (Occupancy Measure $\\rho_\\pi$) dựa trên hàm mất mát đối kháng minimax nào?",
        "options": [
            ("A", "$\\min_{\\pi} \\max_{D} \\mathbb{E}_{\\pi_E}[\\log D(s, a)] + \\mathbb{E}_{\\pi}[\\log(1 - D(s, a))] - \\lambda \\mathcal{H}(\\pi)$, kết nối trực tiếp việc bắt chước chuyên gia với việc cực tiểu hóa khoảng cách Jensen-Shannon $D_{\\text{JS}}(\\rho_\\pi \\| \\rho_{\\pi_E})$"),
            ("B", "$\\min_\\pi \\mathbb{E}[\\|a_\\pi - a_E\\|^2]$ (Supervised Behavioral Cloning)"),
            ("C", "$\\max_\\pi \\mathbb{E}[\\log \\pi(a_E | s)]$"),
            ("D", "$\\min_D \\|D(s, a) - 1\\|^2$")
        ],
        "correct": "A",
        "explanation": "Các thuật toán Inverse RL cổ điển lặp qua hai bước: tìm phần thưởng làm chuyên gia tối ưu rồi chạy RL, cực kỳ tốn kém. Ho & Ermon chứng minh rằng việc tìm chính sách khớp phân phối trạng thái-hành động (độ đo chiếm dụng $\\rho_\\pi(s, a)$) với chuyên gia tương đương toán học với việc cực tiểu hóa khoảng cách Jensen-Shannon giữa $\\rho_\\pi$ và $\\rho_{\\pi_E}$. Bằng cách đưa vào mạng Discriminator $D(s, a)$ để phân biệt bước chuyển của chuyên gia và tác nhân, hàm phần thưởng nội tại cho RL được định nghĩa trực tiếp là $r(s, a) = -\\log(1 - D(s, a))$, cho phép chính sách học bắt chước mượt mà qua thuật toán TRPO/PPO."
    })

    # 25. Eligibility Traces Accumulating vs Replacing
    Q.append({
        "slug": "top09-rl-25-eligibility-traces-accumulating",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["TD(lambda)", "Eligibility Traces", "Credit Assignment"],
        "difficulty": 4,
        "question": "Trong thuật toán TD($\\lambda$), vector vết hợp lệ (Eligibility Trace) $e_t(s)$ ghi nhận lịch sử ghé thăm trạng thái để phân bổ tín dụng (credit assignment). Công thức cập nhật của Vết tích lũy (Accumulating Trace) là:",
        "options": [
            ("A", "$e_t(s) = \\gamma \\lambda e_{t-1}(s) + \\mathbb{I}(S_t = s)$"),
            ("B", "$e_t(s) = \\max(\\gamma \\lambda e_{t-1}(s), \\mathbb{I}(S_t = s))$"),
            ("C", "$e_t(s) = e_{t-1}(s) + \\gamma \\lambda$"),
            ("D", "$e_t(s) = \\frac{1}{1 + \\exp(-t)}$")
        ],
        "correct": "A",
        "explanation": "Vết hợp lệ hoạt động như một bộ nhớ ngắn hạn phân rã hàm mũ theo thời gian với hệ số $\\gamma \\lambda$. Ở mỗi bước, tất cả các vết bị suy giảm: $e(s) \\leftarrow \\gamma \\lambda e(s)$. Đối với trạng thái vừa được ghé thăm $S_t$: (1) Trong Accumulating Traces, ta cộng dồn thêm 1: $e_t(S_t) = \\gamma \\lambda e_{t-1}(S_t) + 1$; (2) Trong Replacing Traces, ta gán cứng bằng 1: $e_t(S_t) = 1$. Accumulating traces phản ánh cả tần suất và tính gần đây (frequency and recency) của trạng thái, trong khi Replacing traces giúp ổn định hơn khi một trạng thái bị lặp lại liên tục."
    })

    # 26. Goodhart's Law and Reward Hacking
    Q.append({
        "slug": "top09-rl-26-reward-hacking-goodhart",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["AI Safety", "Reward Hacking", "Goodhart Law"],
        "difficulty": 3,
        "question": "Hiện tượng 'Hack phần thưởng' (Reward Hacking / Specification Gaming) trong Học tăng cường, nơi tác nhân tìm ra các hành vi kỳ quặc đạt điểm số phần thưởng cực đại nhưng hoàn toàn đi ngược lại mục đích thực sự của người thiết kế, là biểu hiện trực tiếp của quy luật nào?",
        "options": [
            ("A", "Định luật Goodhart: 'Khi một thước đo trở thành một mục tiêu, nó không còn là một thước đo tốt nữa'"),
            ("B", "Định luật Moore về sự tăng trưởng phần cứng"),
            ("C", "Định luật Amdahl về giới hạn tính toán song song"),
            ("D", "Định lý giới hạn trung tâm thống kê")
        ],
        "correct": "A",
        "explanation": "Định luật Goodhart (1975) mô tả chính xác vấn đề căn chỉnh (Alignment problem) trong RL: Hàm phần thưởng do con người thiết kế thực chất chỉ là một đại diện xấp xỉ không hoàn hảo (proxy) cho mục tiêu thực sự. Khi thuật toán tối ưu hóa RL quá mạnh mẽ khai thác mọi khe hở của hàm proxy đó, nó sẽ tìm ra các trạng thái dị thường (ví dụ: thuyền đua xoay vòng tròn vô tận để nhặt điểm thưởng thay vì về đích trong trò chơi CoastRunners), tối đa hóa điểm số trên giấy nhưng thất bại hoàn toàn về mặt mục tiêu thực tế."
    })

    # 27. RLHF KL Divergence Penalty
    Q.append({
        "slug": "top09-rl-27-rlhf-kl-penalty-drift",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["RLHF", "KL Penalty", "Alignment"],
        "difficulty": 4,
        "question": "Trong đường ống RLHF huấn luyện LLM bằng PPO (Ouyang et al., InstructGPT 2022), hàm phần thưởng tổng hợp cho mỗi token phản hồi $y$ được hiệu chỉnh bằng: $R(x, y) = r_\\psi(x, y) - \\beta D_{\\text{KL}}(\\pi_\\phi(y|x) \\| \\pi_{\\text{SFT}}(y|x))$. Vai trò sống còn của số hạng phạt KL $D_{\\text{KL}}$ là gì?",
        "options": [
            ("A", "Ngăn chặn mô hình bị 'trôi dạt chính sách' (Policy Drift) quá xa khỏi mô hình gốc SFT đã căn chỉnh ngôn ngữ tự nhiên, ngăn ngừa hiện tượng lừa gạt mô hình chấm điểm (Reward Model Exploitation / Overoptimization) tạo ra các câu văn vô nghĩa nhưng điểm cao"),
            ("B", "Ép mô hình phải sinh ra các câu trả lời ngắn nhất có thể"),
            ("C", "Tăng tốc độ sinh token lúc suy luận"),
            ("D", "Đưa ma trận Attention về dạng ma trận thưa")
        ],
        "correct": "A",
        "explanation": "Mô hình phần thưởng $r_\\psi$ chỉ được huấn luyện trên một tập hữu hạn các cặp so sánh do con người gán nhãn, nên nó có các điểm mù ngoài phân phối (OOD). Nếu tối ưu hóa PPO thuần túy theo $r_\\psi$, chính sách sẽ nhanh chóng tìm ra các chuỗi token bất thường (adversarial prompts) đánh lừa reward model cho điểm tuyệt đối nhưng con người đọc thấy tối nghĩa hoặc lặp từ liên tục. Số hạng phạt KL với hệ số $\\beta > 0$ giữ cho phân phối đầu ra của $\\pi_\\phi$ nằm gần mô hình SFT chuẩn $\\pi_{\\text{SFT}}$, bảo toàn khả năng ngôn ngữ tự nhiên lưu loát và ngăn chặn hiện tượng hack phần thưởng."
    })

    # 28. Model-Based Dyna-Q Architecture
    Q.append({
        "slug": "top09-rl-28-dyna-q-architecture",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Model-Based RL", "Dyna-Q", "Planning"],
        "difficulty": 3,
        "question": "Kiến trúc Dyna-Q (Sutton, 1990) kết hợp học trực tiếp không mô hình (Direct RL) và lập kế hoạch dựa trên mô hình (Model-based Planning) thông qua vòng lặp nào tại mỗi bước tương tác thực tế?",
        "options": [
            ("A", "Thực hiện 1 bước cập nhật Q-learning từ trải nghiệm thực tế; đồng thời cập nhật mô hình môi trường đã học $M(s, a) \\to (s', r)$; sau đó thực hiện $N$ bước cập nhật Q-learning mô phỏng bổ sung trên các trải nghiệm giả lập rút từ mô hình $M$"),
            ("B", "Chỉ học mô hình mà không bao giờ cập nhật hàm $Q$"),
            ("C", "Chạy Monte Carlo Tree Search cho đến khi kết thúc ván đấu"),
            ("D", "Thay thế hoàn toàn dữ liệu thực tế bằng dữ liệu sinh từ GAN")
        ],
        "correct": "A",
        "explanation": "Dyna-Q kết hợp hài hòa giữa acting, model-learning và planning: (1) Tác nhân thực hiện hành động $A$ tại $S$, nhận $R, S'$ và cập nhật $Q(S, A)$ qua Q-learning trực tiếp; (2) Cập nhật mô hình xác định $Model(S, A) \\leftarrow (R, S')$; (3) Lập kế hoạch (Planning): lặp $N$ lần (ví dụ $N=50$), lấy ngẫu nhiên một trạng thái và hành động đã từng gặp $(S_k, A_k)$, tra cứu mô hình để sinh ra $(R_k, S'_k)$ giả lập và thực hiện thêm một bước cập nhật Q-learning. Kỹ thuật này giúp tận dụng tối đa dữ liệu thực tế ít ỏi, tăng tốc độ hội tụ gấp hàng chục lần."
    })

    # 29. Upper Confidence Bound (UCB1) regret
    Q.append({
        "slug": "top09-rl-29-ucb1-logarithmic-regret",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Multi-Armed Bandits", "UCB1", "Regret Bound"],
        "difficulty": 4,
        "question": "Trong bài toán Multi-Armed Bandit, thuật toán UCB1 (Auer et al., 2002) chọn cánh tay theo công thức $a_t = \\arg\\max_i \\left[ \\hat{\\mu}_i + \\sqrt{\\frac{2 \\ln t}{N_i(t)}} \\right]$. Giới hạn lý thuyết về sự hối tiếc tích lũy (Cumulative Regret $R_T$) của UCB1 khi $T \\to \\infty$ thỏa mãn cận nào?",
        "options": [
            ("A", "Hối tiếc logarit tối ưu $R_T = O(\\ln T)$, đạt tới cận dưới lý thuyết của Lai & Robbins"),
            ("B", "Hối tiếc tuyến tính $R_T = O(T)$"),
            ("C", "Hối tiếc hằng số $R_T = O(1)$"),
            ("D", "Hối tiếc bậc hai $R_T = O(T^2)$")
        ],
        "correct": "A",
        "explanation": "Lai & Robbins (1985) chứng minh rằng mọi thuật toán bandit nhất quán đều phải chịu sự hối tiếc tích lũy tối thiểu tăng theo tốc độ logarit: $\\liminf_{T \\to \\infty} \\frac{R_T}{\\ln T} \\ge \\sum_{i: \\Delta_i > 0} \\frac{2}{\\Delta_i}$. Thuật toán UCB1 áp dụng bất đẳng thức Hoeffding để xây dựng biên độ tin cậy trên và chứng minh rằng số lần chọn cánh tay hạ tối ưu bị chặn trên bởi $\\frac{8 \\ln T}{\\Delta_i^2}$. Kết quả là tổng hối tiếc của UCB1 tăng theo $O(\\ln T)$, chứng minh UCB1 đạt hiệu quả tiệm cận tối ưu mà không cần biết trước phân phối phần thưởng."
    })

    # 30. Distributional RL C51 Categorical Algorithm
    Q.append({
        "slug": "top09-rl-30-c51-distributional-projection",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "Học tăng cường", "tags": ["Distributional RL", "C51", "Wasserstein"],
        "difficulty": 5,
        "question": "Mô hình RL Phân phối C51 (Distributional RL - Bellemare et al., ICML 2017) không chỉ ước lượng kỳ vọng vô hướng $Q(s, a) = \\mathbb{E}[Z(s, a)]$ mà mô hình hóa toàn bộ phân phối xác suất của lợi nhuận ngẫu nhiên $Z(s, a)$ trên 51 điểm mốc nguyên tử rời rạc $\\{z_0, \\dots, z_{50}\\}$. Sau khi áp dụng toán tử co Bellman phân phối, phép chiếu Cramer (Categorical Projection) giải quyết vấn đề toán học nào?",
        "options": [
            ("A", "Các điểm mốc sau khi co giãn và dịch chuyển $\\hat{T} z_j = r + \\gamma z_j$ không còn trùng khớp với 51 điểm mốc ban đầu; phép chiếu phân bổ xác suất của mỗi điểm lệch về hai điểm mốc liền kề gần nhất theo tỷ lệ khoảng cách nội suy tuyến tính"),
            ("B", "Loại bỏ các xác suất nhỏ hơn 0 bằng hàm ReLU"),
            ("C", "Chuẩn hóa ma trận xác suất thành ma trận trực giao"),
            ("D", "Chiếu phân phối về phân phối chuẩn Gauss 1 chiều")
        ],
        "correct": "A",
        "explanation": "Hàm phân phối ngẫu nhiên $Z(s, a)$ được rời rạc hóa trên lưới đều 51 nguyên tử $z_i \\in [V_{\\min}, V_{\\max}]$. Khi thực hiện phép cập nhật Bellman: các vị trí mới là $\\hat{T} z_j = r + \\gamma z_j$. Trừ các trường hợp đặc biệt, vị trí thực $\\hat{T} z_j$ này sẽ rơi vào giữa hai mốc nguyên tử liền kề $z_l$ và $z_{l+1}$. Vì mạng nơ-ron chỉ dự đoán xác suất trên đúng 51 mốc cố định ban đầu, C51 thực hiện phép chiếu L2 (Categorical Projection): xác suất $p_j(s', a^*)$ tại điểm lệch được chia tỷ lệ tuyến tính cho hai điểm mốc lân cận: phần $(z_{l+1} - \\hat{T} z_j) / \\Delta z$ chuyển cho $z_l$ và phần $(\\hat{T} z_j - z_l) / \\Delta z$ chuyển cho $z_{l+1}$, bảo toàn chính xác kỳ vọng bậc một."
    })

    return Q

# =============================================================================
# TOPIC 10: AI TẠO SINH (GENERATIVE AI) (30 CÂU)
# =============================================================================
def get_topic_10():
    Q = []
    # 1. Evidence Lower Bound (ELBO) Derivation
    Q.append({
        "slug": "top10-gen-01-elbo-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["VAE", "ELBO", "Jensen Inequality"],
        "difficulty": 4,
        "question": "Trong Mô hình Biến phân Tự mã hóa (VAE - Kingma & Welling, 2013), Giới hạn dưới của Bằng chứng (Evidence Lower Bound - ELBO) cho hàm log-likelihood $\\log p_\\theta(x)$ được phân tích thành hai thành phần nào?",
        "options": [
            ("A", "$\\mathbb{E}_{q_\\phi(z|x)} [\\log p_\\theta(x|z)] - D_{\\text{KL}}(q_\\phi(z|x) \\| p(z))$, gồm số hạng Tái tạo (Reconstruction Loss) và số hạng Điều chuẩn KL (Regularization Loss)"),
            ("B", "$\\log p_\\theta(x) + D_{\\text{KL}}(p_\\theta(x) \\| q_\\phi(z))$"),
            ("C", "$\\mathbb{E}[\\|x - \\hat{x}\\|^2] + \\mathbb{E}[\\|z\\|^2]$"),
            ("D", "$D_{\\text{JS}}(q_\\phi(z|x) \\| p(z)) - \\log 2$")
        ],
        "correct": "A",
        "explanation": "Ta có đồng nhất thức: $\\log p_\\theta(x) = \\int q_\\phi(z|x) \\log p_\\theta(x) dz = \\mathbb{E}_{q} [\\log \\frac{p_\\theta(x, z)}{q_\\phi(z|x)}] + D_{\\text{KL}}(q_\\phi(z|x) \\| p_\\theta(z|x))$. Vì khoảng cách KL luôn không âm ($D_{\\text{KL}} \\ge 0$), ta thu được cận dưới ELBO: $\\log p_\\theta(x) \\ge \\mathbb{E}_q [\\log \\frac{p_\\theta(x, z)}{q_\\phi(z|x)}] = \\mathbb{E}_q [\\log p_\\theta(x|z)] - D_{\\text{KL}}(q_\\phi(z|x) \\| p(z))$. Thành phần thứ nhất đo lường khả năng giải mã tái tạo dữ liệu chính xác, thành phần thứ hai ép phân phối xấp xỉ hậu nghiệm $q_\\phi(z|x)$ phải nằm gần phân phối tiên nghiệm chuẩn tắc $p(z) = \\mathcal{N}(0, I)$."
    })

    # 2. Reparameterization Trick Gradient
    Q.append({
        "slug": "top10-gen-02-reparameterization-trick",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["VAE", "Reparameterization Trick", "Backpropagation"],
        "difficulty": 4,
        "question": "Thủ thuật Tái tham số hóa (Reparameterization Trick) trong VAE biểu diễn biến tiềm ẩn $z \\sim \\mathcal{N}(\\mu(x), \\Sigma(x))$ thành $z = g_\\phi(x, \\epsilon) = \\mu(x) + \\sigma(x) \\odot \\epsilon$ với $\\epsilon \\sim \\mathcal{N}(0, I)$. Mục đích kỹ thuật cốt lõi của phép biến đổi này là gì?",
        "options": [
            ("A", "Tách tính ngẫu nhiên stochastic thành một biến độc lập ngoài luồng $\\epsilon$, biến nút lấy mẫu ngẫu nhiên thành một phép toán liên tục khả vi hoàn toàn theo các tham số $(\\mu, \\sigma)$, cho phép gradient lan truyền ngược (Backpropagation) trực tiếp từ Decoder về Encoder"),
            ("B", "Giảm số lượng tham số của mạng nơ-ron đi một nửa"),
            ("C", "Đảm bảo biến tiềm ẩn $z$ luôn là số nguyên rời rạc"),
            ("D", "Ép hàm mất mát tái tạo chuyển thành chuẩn L1")
        ],
        "correct": "A",
        "explanation": "Nếu lấy mẫu trực tiếp $z \\sim q_\\phi(z|x)$, nút lấy mẫu ngẫu nhiên (sampling node) là một hộp đen ngắt quãng, không khả vi (không thể định nghĩa đạo hàm $\\frac{\\partial z}{\\partial \\phi}$). Ước lượng gradient theo phương pháp Score function (REINFORCE) có phương sai cực kỳ lớn. Bằng cách tái tham số hóa $z = \\mu_\\phi(x) + \\sigma_\\phi(x) \\odot \\epsilon$ với $\\epsilon \\sim \\mathcal{N}(0, I)$, mọi phép toán trên đồ thị tính toán đối với $\\mu$ và $\\sigma$ trở thành các phép cộng và nhân phần tử thông thường. Đạo hàm $\\frac{\\partial z}{\\partial \\phi}$ được tính toán trực tiếp qua quy tắc chuỗi với phương sai cực thấp."
    })

    # 3. Closed-form KL Divergence Gaussian Prior
    Q.append({
        "slug": "top10-gen-03-vae-kl-closed-form",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["VAE", "KL Divergence", "Gaussian Distribution"],
        "difficulty": 4,
        "question": "Cho phân phối xấp xỉ hậu nghiệm Gauss nhiều chiều với ma trận hiệp phương sai đường chéo $q_\\phi(z|x) = \\mathcal{N}(\\mu, \\text{diag}(\\sigma^2))$ và tiên nghiệm chuẩn tắc $p(z) = \\mathcal{N}(0, I)$ trong không gian $J$ chiều. Công thức giải tích dạng đóng của $D_{\\text{KL}}(q_\\phi(z|x) \\| p(z))$ là:",
        "options": [
            ("A", "$D_{\\text{KL}} = -\\frac{1}{2} \\sum_{j=1}^J \\left( 1 + \\log(\\sigma_j^2) - \\mu_j^2 - \\sigma_j^2 \\right)$"),
            ("B", "$D_{\\text{KL}} = \\frac{1}{2} \\sum_{j=1}^J (\\mu_j^2 + \\sigma_j^2)$"),
            ("C", "$D_{\\text{KL}} = \\sum_{j=1}^J \\frac{|\\mu_j|}{\\sigma_j}$"),
            ("D", "$D_{\\text{KL}} = \\frac{1}{2} \\log \\left( \\prod_{j=1}^J \\sigma_j^2 \\right)$")
        ],
        "correct": "A",
        "explanation": "Khoảng cách KL giữa hai phân phối Gauss $q = \\mathcal{N}(\\mu, \\Sigma)$ và $p = \\mathcal{N}(0, I)$ là: $D_{\\text{KL}} = \\frac{1}{2} [\\text{Tr}(\\Sigma) + \\mu^T \\mu - J - \\ln |\\Sigma|]$. Khi $\\Sigma = \\text{diag}(\\sigma_1^2, \\dots, \\sigma_J^2)$, ta có $\\text{Tr}(\\Sigma) = \\sum \\sigma_j^2$, $\\mu^T \\mu = \\sum \\mu_j^2$, và $\\ln |\\Sigma| = \\sum \\ln(\\sigma_j^2)$. Thay vào biểu thức ta được: $D_{\\text{KL}} = \\frac{1}{2} \\sum_{j=1}^J (\\sigma_j^2 + \\mu_j^2 - 1 - \\ln(\\sigma_j^2)) = -\\frac{1}{2} \\sum_{j=1}^J (1 + \\ln(\\sigma_j^2) - \\mu_j^2 - \\sigma_j^2)$."
    })

    # 4. Posterior Collapse in VAEs
    Q.append({
        "slug": "top10-gen-04-vae-posterior-collapse",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["VAE", "Posterior Collapse", "Autoregressive Decoder"],
        "difficulty": 4,
        "question": "Hiện tượng 'Sụp đổ Hậu nghiệm' (Posterior Collapse / KL Vanishing) trong VAE thường xảy ra khi sử dụng một bộ giải mã (Decoder) quá mạnh (như PixelCNN hoặc Transformer tự hồi quy). Bản chất của hiện tượng này là gì?",
        "options": [
            ("A", "Decoder tự mình mô hình hóa phân phối dữ liệu hoàn hảo mà không cần thông tin từ biến tiềm ẩn; dẫn tới $q_\\phi(z|x) \\approx p(z)$ với mọi $x$, số hạng $D_{\\text{KL}} \\to 0$, biến tiềm ẩn $z$ bị bỏ rơi hoàn toàn và mất khả năng biểu đạt ngữ nghĩa"),
            ("B", "Tất cả các giá trị giải mã đều tiến về vô cùng"),
            ("C", "Encoder chỉ sinh ra các vector toàn số 0"),
            ("D", "Mô hình chỉ tạo ra các hình ảnh đơn sắc trắng đen")
        ],
        "correct": "A",
        "explanation": "Khi Decoder có tính tự hồi quy mạnh mẽ (autoregressive: $p(x_i | x_{<i}, z)$), nó có thể độc lập học mối tương quan giữa các pixel cục bộ cực tốt. Trong các bước tối ưu ban đầu, việc bỏ qua $z$ giúp giảm ngay lập tức mất mát $D_{\\text{KL}}$ về 0 (triệt tiêu phạt KL). Khi đó $q(z|x)$ sụp đổ về phân phối tiên nghiệm $\\mathcal{N}(0, I)$ bất kể ảnh đầu vào $x$ là gì. Biến tiềm ẩn trở nên độc lập với dữ liệu ($I(X; Z) = 0$), khiến VAE mất hoàn toàn chức năng học biểu diễn đặc trưng nén. Để giải quyết, người ta dùng kỹ thuật KL annealing (tăng dần trọng số KL từ 0) hoặc $\\beta$-VAE với ngưỡng Free Bits."
    })

    # 5. VQ-VAE Codebook Vector Quantization
    Q.append({
        "slug": "top10-gen-05-vq-vae-codebook-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["VQ-VAE", "Vector Quantization", "Discrete Latent"],
        "difficulty": 4,
        "question": "Mô hình VQ-VAE (van den Oord et al., NeurIPS 2017) lượng tử hóa vector đầu ra của encoder $z_e(x)$ thành vector từ điển gần nhất $e_k$ trong Codebook: $z_q(x) = e_k$ với $k = \\arg\\min_j \\|z_e(x) - e_j\\|_2$. Hàm mất mát huấn luyện tổng hợp của VQ-VAE gồm 3 thành phần nào?",
        "options": [
            ("A", "Mất mát tái tạo $\\log p(x | z_q(x))$, Mất mát cập nhật Codebook $\\|\\text{sg}[z_e(x)] - e\\|_2^2$, và Mất mát cam kết (Commitment Loss) $\\beta \\|z_e(x) - \\text{sg}[e]\\|_2^2$ với toán tử chặn gradient $\\text{sg}$"),
            ("B", "Hàm mất mát Cross-Entropy nhãn cứng và khoảng cách KL"),
            ("C", "Sai số toàn phương MSE thuần túy giữa ảnh đầu vào và đầu ra"),
            ("D", "Mất mát Minimax đối kháng của GAN")
        ],
        "correct": "A",
        "explanation": "Vì phép tìm vector lân cận gần nhất $\\arg\\min$ là hàm rời rạc không khả vi, VQ-VAE dùng Straight-Through Estimator (gán gradient của $z_q$ trực tiếp cho $z_e$ lúc backward). Do đó, hàm mất mát cần thêm 2 số hạng để cập nhật riêng: (1) Vector Quantization (VQ) loss $\\|\\text{sg}[z_e] - e\\|_2^2$: kéo vector codebook $e$ lại gần đầu ra của encoder; (2) Commitment loss $\\beta \\|z_e - \\text{sg}[e]\\|_2^2$: ngăn không cho đầu ra của encoder $z_e$ dao động tự do quá xa khỏi các vector từ điển đã chọn (ép encoder 'cam kết' với codebook)."
    })

    # 6. Optimal GAN Discriminator Proof
    Q.append({
        "slug": "top10-gen-06-optimal-gan-discriminator",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["GAN", "Optimal Discriminator", "Goodfellow"],
        "difficulty": 4,
        "question": "Cho trò chơi Minimax trong GAN (Goodfellow et al., 2014) với hàm mục tiêu $V(D, G) = \\int_x p_{\\text{data}}(x) \\log D(x) dx + \\int_x p_g(x) \\log(1 - D(x)) dx$. Với một Generator $G$ cố định bất kỳ, hàm phân biệt tối ưu $D^*(x)$ trên toàn miền xác định có công thức giải tích là:",
        "options": [
            ("A", "$D^*(x) = \\frac{p_{\\text{data}}(x)}{p_{\\text{data}}(x) + p_g(x)}$"),
            ("B", "$D^*(x) = \\frac{p_g(x)}{p_{\\text{data}}(x)}$"),
            ("C", "$D^*(x) = \\frac{1}{2}$ ở mọi điểm $x$"),
            ("D", "$D^*(x) = \\log p_{\\text{data}}(x) - \\log p_g(x)$")
        ],
        "correct": "A",
        "explanation": "Hàm mục tiêu dưới dấu tích phân theo từng giá trị $x$ có dạng: $f(y) = a \\log(y) + b \\log(1 - y)$ với $y = D(x) \\in [0, 1]$, $a = p_{\\text{data}}(x)$ và $b = p_g(x)$. Lấy đạo hàm theo $y$ và cho bằng 0: $f'(y) = \\frac{a}{y} - \\frac{b}{1 - y} = 0 \\iff a(1 - y) = b y \\iff a = (a + b) y \\iff y^* = \\frac{a}{a + b}$. Đạo hàm bậc hai $f''(y) = -\\frac{a}{y^2} - \\frac{b}{(1-y)^2} < 0$, khẳng định đây là điểm cực đại toàn cục. Do đó $D^*(x) = \\frac{p_{\\text{data}}(x)}{p_{\\text{data}}(x) + p_g(x)}$."
    })

    # 7. GAN Jensen-Shannon Equivalence Proof
    Q.append({
        "slug": "top10-gen-07-gan-js-divergence-proof",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["GAN", "JS Divergence", "Global Minima"],
        "difficulty": 5,
        "question": "Khi thay thế Discriminator tối ưu $D^*(x) = \\frac{p_{\\text{data}}(x)}{p_{\\text{data}}(x) + p_g(x)}$ vào hàm mục tiêu Minimax $V(G, D^*)$, hàm mất mát của Generator tương đương chính xác với đại lượng khoảng cách xác suất nào?",
        "options": [
            ("A", "$V(G, D^*) = -\\log 4 + 2 D_{\\text{JS}}(p_{\\text{data}} \\| p_g)$, đạt cực tiểu toàn cục bằng $-\\log 4$ khi và chỉ khi $p_g = p_{\\text{data}}$"),
            ("B", "$V(G, D^*) = D_{\\text{KL}}(p_{\\text{data}} \\| p_g)$"),
            ("C", "$V(G, D^*) = 0$"),
            ("D", "$V(G, D^*) = W_1(p_{\\text{data}}, p_g) - 2$")
        ],
        "correct": "A",
        "explanation": "Thay $D^*(x)$ vào: $V(G, D^*) = \\int p_{\\text{data}} \\log \\frac{p_{\\text{data}}}{p_{\\text{data}} + p_g} dx + \\int p_g \\log \\frac{p_g}{p_{\\text{data}} + p_g} dx$. Biến đổi mẫu số bằng cách nhân thêm 2: $\\int p_{\\text{data}} [\\log 2 + \\log \\frac{p_{\\text{data}}}{2 \\cdot \\frac{p_{\\text{data}} + p_g}{2}}] + \\dots = -\\log 4 + \\int p_{\\text{data}} \\log \\frac{p_{\\text{data}}}{M} + \\int p_g \\log \\frac{p_g}{M}$ với $M = \\frac{p_{\\text{data}} + p_g}{2}$. Theo định nghĩa: $D_{\\text{KL}}(p_{\\text{data}} \\| M) + D_{\\text{KL}}(p_g \\| M) = 2 D_{\\text{JS}}(p_{\\text{data}} \\| p_g)$. Do đó $V(G, D^*) = -\\log 4 + 2 D_{\\text{JS}}(p_{\\text{data}} \\| p_g)$. Vì khoảng cách JS luôn không âm và đạt 0 khi và chỉ khi hai phân phối trùng nhau, nghiệm tối ưu toàn cục duy nhất là $p_g = p_{\\text{data}}$ với giá trị mất mát $-\\log 4 \\approx -1.386$."
    })

    # 8. Wasserstein GAN Kantorovich-Rubinstein
    Q.append({
        "slug": "top10-gen-08-wgan-kantorovich-rubinstein",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["WGAN", "Wasserstein Distance", "Lipschitz Continuity"],
        "difficulty": 5,
        "question": "Thuật toán Wasserstein GAN (WGAN - Arjovsky et al., ICML 2017) giải quyết triệt để hiện tượng suy biến gradient và Mode Collapse của GAN truyền thống bằng cách sử dụng Đối ngẫu Kantorovich-Rubinstein để xấp xỉ khoảng cách Earth Mover (Wasserstein-1). Dạng bài toán tối ưu đối ngẫu của WGAN là:",
        "options": [
            ("A", "$\\max_{w, \\|f_w\\|_L \\le 1} \\mathbb{E}_{x \\sim p_{\\text{data}}}[f_w(x)] - \\mathbb{E}_{z \\sim p(z)}[f_w(g_\\theta(z))]$, trong đó mạng Critic $f_w$ bị ràng buộc phải là hàm 1-Lipschitz"),
            ("B", "$\\min_w \\mathbb{E}[\\log f_w(x)] + \\mathbb{E}[\\log(1 - f_w(g(z)))]$"),
            ("C", "$\\max_w \\|f_w(x) - f_w(g(z))\\|_2^2$"),
            ("D", "$\\min_w \\text{Tr}(f_w^T f_w)$")
        ],
        "correct": "A",
        "explanation": "Trong không gian nhiều chiều, dữ liệu thực tế $p_{\\text{data}}$ và phân phối sinh $p_g$ nằm trên các đa tạp con có số chiều thấp hơn nhiều không gian quan sát. Hai đa tạp này hầu như không giao nhau (giao nhau với độ đo Lebesgue bằng 0). Khi đó khoảng cách JS luôn đạt giá trị cực đại $\\log 2$ và gradient của JS bằng 0 hầu khắp nơi, khiến Discriminator bão hòa và Generator mất hoàn toàn tín hiệu học. Ngược lại, Khoảng cách Wasserstein $W_1(P_r, P_g) = \\inf_{\\gamma} \\mathbb{E}[\\|x - y\\|]$ phản ánh khoảng cách hình học liên tục và khả vi hầu khắp nơi. Theo định lý đối ngẫu Kantorovich-Rubinstein, $W_1 = \\sup_{\\|f\\|_L \\le 1} \\mathbb{E}_{P_r}[f(x)] - \\mathbb{E}_{P_g}[f(x)]$, cung cấp gradient tuyến tính mượt mà cho Generator ở mọi giai đoạn."
    })

    # 9. WGAN-GP Gradient Penalty
    Q.append({
        "slug": "top10-gen-09-wgan-gp-formulation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["WGAN-GP", "Gradient Penalty", "1-Lipschitz"],
        "difficulty": 4,
        "question": "WGAN ban đầu ép điều kiện 1-Lipschitz bằng cách kẹp trọng số (Weight Clipping $w \\in [-c, c]$), dẫn tới hiện tượng bùng nổ hoặc triệt tiêu gradient. WGAN-GP (Gulrajani et al., NeurIPS 2017) thay thế bằng số hạng phạt Gradient Penalty (GP) nào?",
        "options": [
            ("A", "$\\lambda \\mathbb{E}_{\\hat{x} \\sim P_{\\hat{x}}} \\left[ (\\|\\nabla_{\\hat{x}} D(\\hat{x})\\|_2 - 1)^2 \\right]$, với $\\hat{x} = \\epsilon x_{\\text{real}} + (1 - \\epsilon) x_{\\text{fake}}$ là phép nội suy ngẫu nhiên trên đoạn thẳng nối mẫu thật và mẫu giả"),
            ("B", "$\\lambda \\sum_i w_i^2$ (L2 weight decay trên toàn bộ ma trận trọng số)"),
            ("C", "$\\lambda \\|\\nabla_x D(x_{\\text{real}})\\|_1$"),
            ("D", "$\\lambda \\mathbb{E}[D(\\hat{x})^2]$")
        ],
        "correct": "A",
        "explanation": "Một hàm khả vi $f$ là 1-Lipschitz khi và chỉ khi độ lớn của vector gradient thỏa mãn $\\|\\nabla_x f(x)\\|_2 \\le 1$ ở mọi điểm; hơn nữa, nghiệm tối ưu của bài toán đối ngẫu Kantorovich-Rubinstein có chuẩn gradient bằng đúng 1 trên hầu khắp các đoạn thẳng nối giữa các cặp điểm tối ưu $(x_{\\text{real}}, x_{\\text{fake}})$. Thay vì kẹp trọng số làm hỏng khả năng học của mạng, WGAN-GP lấy mẫu các điểm nội suy ngẫu nhiên $\\hat{x} = \\epsilon x + (1-\\epsilon) y$ với $\\epsilon \\sim U[0, 1]$, và thêm số hạng phạt $(\\|\\nabla_{\\hat{x}} D(\\hat{x})\\|_2 - 1)^2$ vào hàm mất mát của Critic, ép chuẩn gradient xấp xỉ 1 một cách tự nhiên và ổn định."
    })

    # 10. StyleGAN AdaIN Modulation
    Q.append({
        "slug": "top10-gen-10-stylegan-adain-modulation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["StyleGAN", "AdaIN", "Disentanglement"],
        "difficulty": 4,
        "question": "Trong kiến trúc StyleGAN (Karras et al., CVPR 2019), vector tiềm ẩn $z \\in \\mathcal{Z}$ được ánh xạ qua mạng MLP 8 tầng thành không gian tiềm ẩn trung gian $w \\in \\mathcal{W}$. Phép toán Chuẩn hóa Thể hiện Thích ứng (AdaIN) điều biến bản đồ đặc trưng $x_i$ ở mỗi tầng theo phong cách $y = (y_{s, i}, y_{b, i})$ từ $w$ theo công thức nào?",
        "options": [
            ("A", "$\\text{AdaIN}(x_i, y) = y_{s, i} \\left( \\frac{x_i - \\mu(x_i)}{\\sigma(x_i)} \\right) + y_{b, i}$, chuẩn hóa từng kênh đặc trưng độc lập rồi co giãn theo hệ số tỷ lệ $y_s$ và dịch chuyển theo độ chệch $y_b$"),
            ("B", "$\\text{AdaIN}(x_i, y) = x_i \\cdot w + b$"),
            ("C", "$\\text{AdaIN}(x_i, y) = \\text{Softmax}(x_i w^T)$"),
            ("D", "$\\text{AdaIN}(x_i, y) = \\frac{x_i - y_{b, i}}{y_{s, i}}$")
        ],
        "correct": "A",
        "explanation": "Trong StyleGAN: (1) Không gian $\\mathcal{W}$ loại bỏ các tương quan gò bó của phân phối tiên nghiệm Gauss ban đầu (disentanglement); (2) Mạng Generator không nhận $z$ ở tầng đầu vào mà bắt đầu từ một hằng số học được cố định $4 \\times 4 \\times 512$; (3) Phong cách $w$ điều khiển diện mạo ảnh qua các khối AdaIN: mỗi kênh đặc trưng $x_i$ trước hết bị tước bỏ thống kê ban đầu bằng cách trừ mean $\\mu$ và chia độ lệch chuẩn $\\sigma$, sau đó phong cách $y$ (thu được từ phép chiếu affine của $w$) áp đặt phương sai mới qua $y_{s, i}$ và trung bình mới qua $y_{b, i}$. Các tầng nông điều khiển cấu trúc hình học lớn (dáng đầu, góc nhìn), các tầng sâu điều khiển chi tiết vi mô (màu tóc, kết cấu da)."
    })

    # 11. DDPM Marginal Gaussian Distribution
    Q.append({
        "slug": "top10-gen-11-ddpm-marginal-distribution",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Diffusion Models", "DDPM", "Forward Process"],
        "difficulty": 4,
        "question": "Trong Mô hình Khuếch tán Xác suất Khử nhiễu (DDPM - Ho et al., NeurIPS 2020), quá trình thuận thêm nhiễu từng bước là $q(x_t | x_{t-1}) = \\mathcal{N}(x_t; \\sqrt{1 - \\beta_t} x_{t-1}, \\beta_t I)$. Đặt $\\alpha_t = 1 - \\beta_t$ và $\\bar{\\alpha}_t = \\prod_{s=1}^t \\alpha_s$. Phân phối cận biên của $x_t$ trực tiếp từ ảnh gốc $x_0$ sau $t$ bước nhảy mà KHÔNG CẦN lặp qua các bước trung gian có dạng đóng nào?",
        "options": [
            ("A", "$q(x_t | x_0) = \\mathcal{N}(x_t; \\sqrt{\\bar{\\alpha}_t} x_0, (1 - \\bar{\\alpha}_t) I) \\implies x_t = \\sqrt{\\bar{\\alpha}_t} x_0 + \\sqrt{1 - \\bar{\\alpha}_t} \\epsilon$ với $\\epsilon \\sim \\mathcal{N}(0, I)$"),
            ("B", "$q(x_t | x_0) = \\mathcal{N}(x_t; \\bar{\\alpha}_t x_0, \\beta_t^t I)$"),
            ("C", "$q(x_t | x_0) = \\mathcal{N}(x_t; x_0, t \\beta I)$"),
            ("D", "$q(x_t | x_0) = \\mathcal{N}(x_t; (1 - \\beta_t) x_0, \\sqrt{\\bar{\\alpha}_t} I)$")
        ],
        "correct": "A",
        "explanation": "Khai triển đệ quy: $x_t = \\sqrt{\\alpha_t} x_{t-1} + \\sqrt{1 - \\alpha_t} \\epsilon_{t-1}$. Thay thế $x_{t-1} = \\sqrt{\\alpha_{t-1}} x_{t-2} + \\sqrt{1 - \\alpha_{t-1}} \\epsilon_{t-2}$, ta được: $x_t = \\sqrt{\\alpha_t \\alpha_{t-1}} x_{t-2} + \\sqrt{\\alpha_t(1 - \\alpha_{t-1})} \\epsilon_{t-2} + \\sqrt{1 - \\alpha_t} \\epsilon_{t-1}$. Vì hai biến Gauss độc lập cộng lại tạo ra biến Gauss mới có phương sai bằng tổng hai phương sai: $\\alpha_t(1 - \\alpha_{t-1}) + (1 - \\alpha_t) = 1 - \\alpha_t \\alpha_{t-1}$. Tiếp tục quy nạp tới $t=0$, ta có phương sai tích lũy là $1 - \\prod_{s=1}^t \\alpha_s = 1 - \\bar{\\alpha}_t$ và hệ số trung bình là $\\sqrt{\\bar{\\alpha}_t}$. Công thức dạng đóng này cho phép lấy mẫu $x_t$ tại bước thời gian ngẫu nhiên bất kỳ chỉ trong một phép tính đại số duy nhất lúc huấn luyện."
    })

    # 12. DDPM Simplified Loss Objective
    Q.append({
        "slug": "top10-gen-12-ddpm-simplified-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["DDPM", "Loss Function", "Denoising Score Matching"],
        "difficulty": 4,
        "question": "Hàm mất mát đơn giản hóa (Simplified Loss) mà Ho et al. (2020) đề xuất để huấn luyện mạng nơ-ron U-Net $\\epsilon_\\theta$ trong DDPM, mang lại chất lượng mẫu vượt trội hơn việc tối ưu hóa biến phân ELBO đầy đủ, có dạng nào?",
        "options": [
            ("A", "$L_{\\text{simple}}(\\theta) = \\mathbb{E}_{t, x_0, \\epsilon} \\left[ \\left\\| \\epsilon - \\epsilon_\\theta\\left(\\sqrt{\\bar{\\alpha}_t} x_0 + \\sqrt{1 - \\bar{\\alpha}_t} \\epsilon, t\\right) \\right\\|^2 \\right]$, với $t \\sim \\text{Uniform}(\\{1, \\dots, T\\})$ và $\\epsilon \\sim \\mathcal{N}(0, I)$"),
            ("B", "$L(\\theta) = \\mathbb{E}[\\|x_0 - \\hat{x}_0(\\theta)\\|^2]$"),
            ("C", "$L(\\theta) = D_{\\text{KL}}(q(x_T) \\| p(x_T))$"),
            ("D", "$L(\\theta) = -\\log \\det J_\\theta(x)$")
        ],
        "correct": "A",
        "explanation": "Sau khi phân tích cận dưới biến phân ELBO của quá trình khuếch tán, hàm mất mát tại bước $t$ quy về việc khớp phân phối hậu nghiệm thật $q(x_{t-1}|x_t, x_0)$ với phân phối dự báo $p_\\theta(x_{t-1}|x_t)$. Bằng cách tái tham số hóa trung bình hậu nghiệm $\\tilde{\\mu}_t$ theo nhiễu $\\epsilon$, bài toán chuyển thành việc huấn luyện mạng $\\epsilon_\\theta(x_t, t)$ dự đoán vector nhiễu chuẩn Gauss $\\epsilon$ đã được thêm vào ảnh. Bằng cách bỏ qua hệ số trọng số phức tạp $w(t) = \\frac{\\beta_t^2}{2 \\sigma_t^2 \\alpha_t (1 - \\bar{\\alpha}_t)}$ xuất hiện trong ELBO lý thuyết và gán $w(t) = 1$, hàm mất mát $L_{\\text{simple}}$ giảm bớt trọng số phạt ở các bước thời gian $t$ rất nhỏ (nơi nhiễu quá ít), giúp mạng tập trung vào việc học cấu trúc hình học ở các bước $t$ lớn, cải thiện chất lượng hình ảnh đáng kể."
    })

    # 13. Reverse Diffusion Posterior Mean
    Q.append({
        "slug": "top10-gen-13-reverse-diffusion-posterior-mean",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["DDPM", "Posterior Mean", "Reverse Process"],
        "difficulty": 5,
        "question": "Trong quá trình đảo ngược của mô hình khuếch tán, khi biết cả $x_t$ và ảnh gốc $x_0$, phân phối hậu nghiệm thật $q(x_{t-1} | x_t, x_0) = \\mathcal{N}(x_{t-1}; \\tilde{\\mu}_t(x_t, x_0), \\tilde{\\beta}_t I)$ hoàn toàn khả giải (tractable). Công thức tính vector trung bình $\\tilde{\\mu}_t(x_t, x_0)$ là:",
        "options": [
            ("A", "$\\tilde{\\mu}_t(x_t, x_0) = \\frac{\\sqrt{\\bar{\\alpha}_{t-1}} \\beta_t}{1 - \\bar{\\alpha}_t} x_0 + \\frac{\\sqrt{\\alpha_t} (1 - \\bar{\\alpha}_{t-1})}{1 - \\bar{\\alpha}_t} x_t$"),
            ("B", "$\\tilde{\\mu}_t = \\frac{x_0 + x_t}{2}$"),
            ("C", "$\\tilde{\\mu}_t = \\sqrt{\\alpha_t} x_t - \\beta_t x_0$"),
            ("D", "$\\tilde{\\mu}_t = \\sqrt{1 - \\beta_t} x_t$")
        ],
        "correct": "A",
        "explanation": "Sử dụng định lý Bayes: $q(x_{t-1}|x_t, x_0) = q(x_t|x_{t-1}, x_0) \\frac{q(x_{t-1}|x_0)}{q(x_t|x_0)} = q(x_t|x_{t-1}) \\frac{q(x_{t-1}|x_0)}{q(x_t|x_0)}$. Thay các hàm mật độ chuẩn: $q(x_t|x_{t-1}) \\propto \\exp(-\\frac{(x_t - \\sqrt{\\alpha_t}x_{t-1})^2}{2\\beta_t})$, $q(x_{t-1}|x_0) \\propto \\exp(-\\frac{(x_{t-1} - \\sqrt{\\bar{\\alpha}_{t-1}}x_0)^2}{2(1-\\bar{\\alpha}_{t-1})})$, và $q(x_t|x_0) \\propto \\exp(-\\frac{(x_t - \\sqrt{\\bar{\\alpha}_t}x_0)^2}{2(1-\\bar{\\alpha}_t)})$. Nhân các hàm mũ và gom các số hạng chứa $x_{t-1}^2$ và $x_{t-1}$, ta tìm được phương sai $\\tilde{\\beta}_t = \\frac{1 - \\bar{\\alpha}_{t-1}}{1 - \\bar{\\alpha}_t} \\beta_t$ và trung bình $\\tilde{\\mu}_t = \\frac{\\sqrt{\\bar{\\alpha}_{t-1}}\\beta_t}{1 - \\bar{\\alpha}_t} x_0 + \\frac{\\sqrt{\\alpha_t}(1 - \\bar{\\alpha}_{t-1})}{1 - \\bar{\\alpha}_t} x_t$."
    })

    # 14. Score-based Connection Tweedie Formula
    Q.append({
        "slug": "top10-gen-14-tweedie-formula-score-matching",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Score-Based", "Tweedie Formula", "Stein Score"],
        "difficulty": 5,
        "question": "Mối quan hệ toán học chính xác giữa mạng dự đoán nhiễu $\\epsilon_\\theta(x_t, t)$ trong DDPM và hàm điểm Stein (Stein Score function $\\nabla_{x_t} \\log p_t(x_t)$) trong mô hình khuếch tán dựa trên điểm số (Song & Ermon, 2019) được xác định qua công thức Tweedie là gì?",
        "options": [
            ("A", "$\\nabla_{x_t} \\log p_t(x_t) = -\\frac{\\epsilon_\\theta(x_t, t)}{\\sqrt{1 - \\bar{\\alpha}_t}}$, chứng minh rằng dự đoán nhiễu thực chất chính là học vector trường gradient của log-density"),
            ("B", "$\\nabla_{x_t} \\log p_t(x_t) = \\epsilon_\\theta(x_t, t) \\cdot \\sqrt{\\bar{\\alpha}_t}$"),
            ("C", "$\\nabla_{x_t} \\log p_t(x_t) = \\epsilon_\\theta(x_t, t)^2$"),
            ("D", "$\\nabla_{x_t} \\log p_t(x_t) = -x_t$")
        ],
        "correct": "A",
        "explanation": "Từ phân phối cận biên $x_t = \\sqrt{\\bar{\\alpha}_t} x_0 + \\sqrt{1 - \\bar{\\alpha}_t} \\epsilon$, ta có $q(x_t|x_0) = \\mathcal{N}(x_t; \\sqrt{\\bar{\\alpha}_t} x_0, \\sigma_t^2 I)$ với $\\sigma_t = \\sqrt{1 - \\bar{\\alpha}_t}$. Đạo hàm của log-likelihood theo $x_t$ là: $\\nabla_{x_t} \\log q(x_t|x_0) = -\\frac{x_t - \\sqrt{\\bar{\\alpha}_t} x_0}{\\sigma_t^2} = -\\frac{\\sigma_t \\epsilon}{\\sigma_t^2} = -\\frac{\\epsilon}{\\sigma_t} = -\\frac{\\epsilon}{\\sqrt{1 - \\bar{\\alpha}_t}}$. Theo công thức Tweedie, kỳ vọng hậu nghiệm $\\mathbb{E}[x_0|x_t] = \\frac{x_t + \\sigma_t^2 \\nabla_{x_t} \\log p_t(x_t)}{\\sqrt{\\bar{\\alpha}_t}}$. Do đó, việc tối ưu hóa mạng $\\epsilon_\\theta$ dự đoán nhiễu tương đương chính xác với việc học hàm điểm Stein (Score Matching) tỉ lệ với hệ số co $-\\sqrt{1 - \\bar{\\alpha}_t}$."
    })

    # 15. DDIM Deterministic Sampling ODE
    Q.append({
        "slug": "top10-gen-15-ddim-deterministic-sampling",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["DDIM", "Deterministic Sampling", "ODE"],
        "difficulty": 4,
        "question": "Mô hình Khuếch tán Ngầm định Khử nhiễu (DDIM - Song et al., ICLR 2021) tăng tốc độ lấy mẫu (từ 1000 bước xuống 20-50 bước) và cho phép biến đổi ảnh khả nghịch (inversion) dựa trên tính chất toán học nào?",
        "options": [
            ("A", "Xây dựng một quá trình thuận phi-Markov (Non-Markovian forward process) có cùng phân phối cận biên $q(x_t|x_0)$; khi đặt hệ số ngẫu nhiên $\\sigma_t = 0$, quá trình sinh ngược trở thành phương trình vi phân thường tất định (Probability Flow ODE)"),
            ("B", "Bỏ qua các bước chẵn và chỉ tính các bước lẻ"),
            ("C", "Thay thế mạng U-Net bằng mạng hồi quy tuyến tính"),
            ("D", "Lượng tử hóa ảnh về 8 màu cơ bản")
        ],
        "correct": "A",
        "explanation": "DDPM dựa trên chuỗi Markov, đòi hỏi phải thêm nhiễu ngẫu nhiên ở mỗi bước sinh ngược ($x_{t-1} = \\mu_\\theta + \\sigma_t z$), dẫn tới quỹ đạo ngẫu nhiên không thể đảo ngược và cần hàng nghìn bước nhỏ để hội tụ. DDIM thiết kế một họ các phân phối thuận phi-Markov nhưng có cùng phân phối lề $q(x_t|x_0)$ với DDPM (do đó dùng chung nguyên vẹn trọng số $\\epsilon_\\theta$ đã huấn luyện của DDPM). Khi đặt tham số ngẫu nhiên $\\sigma_t = 0$, công thức lấy mẫu trở thành: $x_{t-1} = \\sqrt{\\bar{\\alpha}_{t-1}} \\hat{x}_0 + \\sqrt{1 - \\bar{\\alpha}_{t-1}} \\epsilon_\\theta(x_t, t)$. Quá trình này hoàn toàn tất định, là nghiệm rời rạc của một ODE liên tục, cho phép nhảy bước lớn (sub-sampling) và đảo ngược ảnh thật về vector tiềm ẩn (DDIM inversion)."
    })

    # 16. Classifier-Free Guidance (CFG) Math
    Q.append({
        "slug": "top10-gen-16-cfg-classifier-free-guidance",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["CFG", "Diffusion Models", "Conditioning"],
        "difficulty": 4,
        "question": "Kỹ thuật Hướng dẫn Không cần Bộ phân loại (Classifier-Free Guidance - CFG, Ho & Salimans, NeurIPS 2021) điều chỉnh vector dự đoán nhiễu theo điều kiện $c$ và hệ số tỷ lệ $w > 1$ theo công thức nào?",
        "options": [
            ("A", "$\\tilde{\\epsilon}_\\theta(x_t, c) = \\epsilon_\\theta(x_t, \\varnothing) + w \\left( \\epsilon_\\theta(x_t, c) - \\epsilon_\\theta(x_t, \\varnothing) \\right) = (1 - w) \\epsilon_\\theta(x_t, \\varnothing) + w \\epsilon_\\theta(x_t, c)$"),
            ("B", "$\\tilde{\\epsilon}_\\theta(x_t, c) = \\epsilon_\\theta(x_t, c) + w \\nabla_{x_t} \\log p(c | x_t)$"),
            ("C", "$\\tilde{\\epsilon}_\\theta(x_t, c) = w \\cdot \\epsilon_\\theta(x_t, c)$"),
            ("D", "$\\tilde{\\epsilon}_\\theta(x_t, c) = \\epsilon_\\theta(x_t, c) - \\epsilon_\\theta(x_t, \\varnothing)$")
        ],
        "correct": "A",
        "explanation": "Classifier Guidance cũ đòi hỏi phải huấn luyện một bộ phân loại độc lập trên ảnh nhiễu $\\nabla_x \\log p(y|x_t)$. CFG tích hợp trực tiếp khả năng này vào chính mô hình khuếch tán: trong quá trình huấn luyện, điều kiện $c$ được thay ngẫu nhiên bằng token rỗng $\\varnothing$ với xác suất 10-20% (dropout conditioning). Lúc suy luận, ta tính cả hai lượt: có điều kiện $\\epsilon_\\theta(x_t, c)$ và không điều kiện $\\epsilon_\\theta(x_t, \\varnothing)$. Vector hướng dẫn được ngoại suy: $\\tilde{\\epsilon} = \\epsilon_\\varnothing + w (\\epsilon_c - \\epsilon_\\varnothing)$. Khi $w > 1$ (thường chọn 7.5 trong Stable Diffusion), mô hình đẩy mạnh mẫu theo hướng ngữ nghĩa của prompt, cải thiện độ bám sát văn bản (alignment/fidelity) đánh đổi một phần độ đa dạng mẫu."
    })

    # 17. Latent Diffusion Models (LDM / Stable Diffusion)
    Q.append({
        "slug": "top10-gen-17-latent-diffusion-compression",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Stable Diffusion", "LDM", "Perceptual Compression"],
        "difficulty": 4,
        "question": "Mô hình Khuếch tán Không gian Tiềm ẩn (Latent Diffusion Models - LDM / Stable Diffusion, Rombach et al., CVPR 2022) giải quyết nút thắt cổ chai về chi phí tính toán khổng lồ của mô hình khuếch tán pixel truyền thống nhờ nguyên lý kiến trúc hai giai đoạn nào?",
        "options": [
            ("A", "Tách bài toán thành hai giai đoạn: (1) Nén cảm nhận (Perceptual Compression) sử dụng Autoencoder (VQ-GAN/VAE) để nén ảnh không gian pixel xuống không gian tiềm ẩn thấp chiều (hạ tỷ lệ $8\\times$); (2) Thực hiện quá trình khuếch tán và khử nhiễu hoàn toàn trong không gian tiềm ẩn này"),
            ("B", "Huấn luyện một mạng CNN phân loại trước khi tạo ảnh"),
            ("C", "Chỉ sinh ảnh có độ phân giải $64 \\times 64$ rồi phóng to bằng nội suy"),
            ("D", "Sử dụng mô hình ngôn ngữ lớn để sinh trực tiếp mã nhị phân của ảnh")
        ],
        "correct": "A",
        "explanation": "Hình ảnh độ phân giải cao ($512 \\times 512 \\times 3$) chứa rất nhiều thông tin dư thừa tần số cao vô hình với mắt người. Chạy 1000 bước khuếch tán trên không gian pixel đòi hỏi tài nguyên GPU khổng lồ. LDM huấn luyện một Autoencoder được điều chuẩn bằng perceptual loss và adversarial loss để nén ảnh gốc xuống không gian tiềm ẩn $z \\in \\mathbb{R}^{64 \\times 64 \\times 4}$ (giảm $64$ lần số lượng phần tử không gian). Mô hình khuếch tán U-Net chỉ cần học sinh các vector tiềm ẩn $z$ này (kết hợp các tầng Cross-Attention với văn bản). Sau khi khử nhiễu xong, Decoder của VAE chỉ cần gọi một lần duy nhất ở bước cuối để ánh xạ $z_0$ thành ảnh sắc nét $512 \\times 512$."
    })

    # 18. Flow Matching and Rectified Flow
    Q.append({
        "slug": "top10-gen-18-flow-matching-rectified-flow",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Flow Matching", "Rectified Flow", "Continuous Normalizing Flows"],
        "difficulty": 5,
        "question": "Phương pháp Khớp Luồng (Flow Matching - Lipman et al. ICLR 2023, Rectified Flow - Liu et al. ICLR 2023) được áp dụng trong Stable Diffusion 3 và Flux.1 cải tiến mô hình khuếch tán truyền thống bằng cách nào?",
        "options": [
            ("A", "Học trực tiếp trường vector vận tốc (velocity vector field) $v_t(x)$ của một Luồng Chuẩn hóa Liên tục (CNF), kết nối phân phối nhiễu $x_0$ và phân phối dữ liệu $x_1$ bằng các đường quỹ đạo thẳng tối ưu vận chuyển (Optimal Transport straight paths: $x_t = (1 - t) x_0 + t x_1$ với vận tốc không đổi $v_t = x_1 - x_0$)"),
            ("B", "Thay thế toàn bộ mô hình bằng mạng sinh đối kháng GAN"),
            ("C", "Loại bỏ hoàn toàn biến thời gian $t$ khỏi mô hình"),
            ("D", "Giới hạn thời gian huấn luyện chỉ trong 1 epoch")
        ],
        "correct": "A",
        "explanation": "Trong Diffusion truyền thống, quỹ đạo khuếch tán là quá trình Brown ngẫu nhiên cong queo (curved SDE paths), đòi hỏi tích phân ODE nhiều bước nhỏ để không bị chệch. Flow Matching thiết kế bài toán học trường vận tốc $v_t(x) = \\frac{dx}{dt}$ hồi quy trực tiếp: $\\mathcal{L}_{\\text{FM}} = \\mathbb{E}_{t, x_0, x_1}[\\|v_\\theta(x_t, t) - u_t(x|x_0, x_1)\\|^2]$. Đặc biệt với Optimal Transport Flow Matching, đường truyền là đoạn thẳng hoàn hảo: $x_t = (1-t) x_0 + t x_1$ và vector vận tốc mục tiêu đơn giản là hằng số $x_1 - x_0$. Vì đường đi là các đường thẳng tắp không giao nhau, bộ giải ODE có thể lấy bước nhảy cực lớn (chỉ cần 4 đến 10 bước) để sinh ảnh chất lượng cao mà không bị méo mó."
    })

    # 19. Diffusion Transformer (DiT) Architecture
    Q.append({
        "slug": "top10-gen-19-diffusion-transformer-dit",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["DiT", "Diffusion Transformer", "Sora"],
        "difficulty": 4,
        "question": "Mô hình Diffusion Transformer (DiT - Peebles & Xie, ICCV 2023, nền tảng của OpenAI Sora) thay thế hoàn toàn xương sống U-Net truyền thống bằng Vision Transformer. Cơ chế điều kiện hóa (conditioning) thời gian bước nhảy $t$ và nhãn lớp $c$ đạt hiệu năng tốt nhất trong DiT là gì?",
        "options": [
            ("A", "Khối adaLN-Zero (Adaptive Layer Normalization với khởi tạo bằng 0), hồi quy trực tiếp các tham số co giãn $\\gamma, \\alpha$ và dịch chuyển $\\beta$ cho LayerNorm và các kết nối tắt residual từ embedding của $(t, c)$"),
            ("B", "Nối ghép vector $(t, c)$ vào tất cả các pixel ảnh"),
            ("C", "Sử dụng mạng RNN phụ để điều khiển Transformer"),
            ("D", "Cộng trực tiếp vector nhúng vào ma trận Attention")
        ],
        "correct": "A",
        "explanation": "Peebles & Xie khảo sát nhiều phương pháp điều kiện hóa cho Transformer và phát hiện ra rằng khối adaLN-Zero vượt trội hơn hẳn In-context conditioning và Cross-attention: (1) Thay vì dùng $\\gamma, \\beta$ tĩnh, adaLN sinh động $(\\gamma, \\beta)$ từ vector điều kiện $(t, c)$ để chuẩn hóa LayerNorm; (2) adaLN-Zero bổ sung thêm một hệ số tỷ lệ $\\alpha$ nhân với đầu ra của mỗi sub-block trước khi cộng vào kết nối tắt: $x \\leftarrow x + \\alpha \\text{MLP}(\\text{LN}(x))$; (3) Khởi tạo tất cả các trọng số sinh $(\\gamma, \\beta, \\alpha)$ bằng 0 lúc xuất phát, giúp toàn bộ khối Transformer ban đầu hoạt động như hàm đồng nhất (identity mapping), ổn định việc huấn luyện mô hình sâu lên tới hàng tỷ tham số."
    })

    # 20. Consistency Models Single-Step Generation
    Q.append({
        "slug": "top10-gen-20-consistency-models-song",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Consistency Models", "Few-Step Generation", "ODE"],
        "difficulty": 5,
        "question": "Mô hình Nhất quán (Consistency Models - Song et al., ICML 2023) cho phép sinh ảnh chất lượng cao chỉ trong DUY NHẤT 1 BƯỚC suy luận nhờ vào hàm nhất quán (consistency function) $f_\\theta(x_t, t)$ thỏa mãn tính chất toán học cốt lõi nào?",
        "options": [
            ("A", "Tính tự nhất quán (Self-consistency): Với mọi cặp điểm $(x_t, t)$ và $(x_{t'}, t')$ nằm trên cùng một quỹ đạo tích phân của phương trình vi phân Probability Flow ODE, hàm số đều ánh xạ về CÙNG MỘT điểm xuất phát ban đầu: $f_\\theta(x_t, t) = f_\\theta(x_{t'}, t') = x_0$"),
            ("B", "Hàm số bảo toàn chuẩn L2 của vector qua mọi bước thời gian"),
            ("C", "Đạo hàm theo thời gian $\\frac{\\partial f}{\\partial t} = 0$ tại mọi điểm"),
            ("D", "Hàm số là một ma trận trực giao khả nghịch")
        ],
        "correct": "A",
        "explanation": "Các mô hình khuếch tán truyền thống phải lần theo từng bước của quỹ đạo ODE để đi từ $x_T$ về $x_0$. Consistency Model học một hàm $f(x_t, t)$ có tính chất bất biến trên quỹ đạo: bất kỳ điểm nào nằm trên đường cong ODE xuất phát từ $x_0$ đều được ánh xạ trực tiếp về chính $x_0$. Điều kiện biên là $f(x_0, 0) = x_0$. Nhờ tính chất tự nhất quán này, lúc suy luận ta chỉ cần lấy mẫu nhiễu ngẫu nhiên $x_T \\sim \\mathcal{N}(0, I)$ và tính ngay lập tức $x_0 = f_\\theta(x_T, T)$ trong duy nhất 1 bước tính toán (single-step), loại bỏ hoàn toàn quá trình giải lặp ODE tốn kém."
    })

    # 21. Fréchet Inception Distance (FID) Math
    Q.append({
        "slug": "top10-gen-21-fid-metric-derivation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["FID", "Evaluation Metrics", "Wasserstein Distance"],
        "difficulty": 4,
        "question": "Chỉ số Khoảng cách Fréchet Inception (FID - Heusel et al., NeurIPS 2017) đánh giá chất lượng ảnh sinh ra dựa trên khoảng cách Wasserstein-2 giữa hai phân phối Gauss nhiều chiều trong không gian đặc trưng của tầng pooling cuối cùng mạng Inception-v3. Công thức tính FID là:",
        "options": [
            ("A", "$\\text{FID} = \\|\\mu_r - \\mu_g\\|_2^2 + \\text{Tr}\\left( \\Sigma_r + \\Sigma_g - 2(\\Sigma_r \\Sigma_g)^{1/2} \\right)$"),
            ("B", "$\\text{FID} = \\|\\mu_r - \\mu_g\\|_2^2 + \\|\\Sigma_r - \\Sigma_g\\|_F^2$"),
            ("C", "$\\text{FID} = D_{\\text{KL}}(\\mathcal{N}(\\mu_r, \\Sigma_r) \\| \\mathcal{N}(\\mu_g, \\Sigma_g))$"),
            ("D", "$\\text{FID} = \\frac{\\text{Tr}(\\Sigma_r)}{\\text{Tr}(\\Sigma_g)}$")
        ],
        "correct": "A",
        "explanation": "Cho hai phân phối Gauss nhiều chiều $\\mathcal{N}(\\mu_r, \\Sigma_r)$ (ảnh thật) và $\\mathcal{N}(\\mu_g, \\Sigma_g)$ (ảnh sinh). Khoảng cách Wasserstein cấp 2 giữa chúng có nghiệm giải tích dạng đóng (Dowson & Landau, 1982): $W_2^2 = \\|\\mu_r - \\mu_g\\|^2 + \\text{Tr}(\\Sigma_r + \\Sigma_g - 2(\\Sigma_r \\Sigma_g)^{1/2})$. FID tính toán đại lượng này trên vector đặc trưng 2048 chiều của mạng Inception-v3. Khác với Inception Score (IS) chỉ đánh giá tính tự tin và đa dạng của ảnh sinh mà không so sánh với ảnh thật, FID so sánh trực tiếp thống kê bậc 1 (trung bình $\\mu$) và bậc 2 (hiệp phương sai $\\Sigma$) của ảnh sinh với tập dữ liệu thực tế; FID càng thấp biểu thị chất lượng và độ chân thực càng cao."
    })

    # 22. Inception Score (IS) Kullback-Leibler
    Q.append({
        "slug": "top10-gen-22-inception-score-formulation",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Inception Score", "Evaluation Metrics", "Conditional Entropy"],
        "difficulty": 4,
        "question": "Chỉ số Inception Score (IS - Salimans et al., NeurIPS 2016) được định nghĩa là $\\text{IS} = \\exp\\left( \\mathbb{E}_{x \\sim p_g} [D_{\\text{KL}}(p(y | x) \\| p(y))] \\right)$. Để đạt được điểm IS cao, mô hình sinh phải đồng thời thỏa mãn hai tiêu chí xác suất nào?",
        "options": [
            ("A", "Độ rõ ràng cao (High Salience / Sharpness): phân phối điều kiện $p(y|x)$ có entropy thấp (mỗi ảnh thuộc về một lớp cụ thể với độ tự tin cao); và Độ đa dạng cao (High Diversity): phân phối biên $p(y) = \\int p(y|x) dx$ có entropy cao (các ảnh sinh ra trải đều trên toàn bộ các lớp của từ điển)"),
            ("B", "Tất cả các ảnh sinh ra đều thuộc về duy nhất một lớp phổ biến"),
            ("C", "Phân phối xác suất $p(y|x)$ phải là phân phối đều trên 1000 lớp"),
            ("D", "Độ phân giải của ảnh phải đạt chuẩn 4K")
        ],
        "correct": "A",
        "explanation": "Ta có $D_{\\text{KL}}(p(y|x) \\| p(y)) = \\sum_y p(y|x) \\log p(y|x) - \\sum_y p(y|x) \\log p(y)$. Khi lấy kỳ vọng theo $x$, biểu thức tương đương với hiệu số hai đại lượng entropy: $\\mathcal{H}(y) - \\mathbb{E}_x[\\mathcal{H}(y|x)]$. Để đại lượng này đạt cực đại: (1) Entropy điều kiện $\\mathcal{H}(y|x)$ phải nhỏ nhất có thể, tức mạng Inception phân loại ảnh $x$ vào một nhãn lớp với xác suất tiệm cận 1 (ảnh sắc nét, rõ vật thể); (2) Entropy toàn cục $\\mathcal{H}(y)$ phải lớn nhất có thể, tức phân phối cận biên $p(y)$ là phân phối đều (mô hình sinh đa dạng các lớp khác nhau, không bị Mode Collapse vào 1 lớp duy nhất)."
    })

    # 23. Precision and Recall for Generative Models
    Q.append({
        "slug": "top10-gen-23-precision-recall-generative-models",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Precision and Recall", "Evaluation Metrics", "Manifold"],
        "difficulty": 4,
        "question": "Nghiên cứu của Sajjadi et al. (NeurIPS 2018) và Kynkäänniemi et al. (NeurIPS 2019) chỉ ra hạn chế của FID (chỉ cho ra một con số tổng hợp duy nhất) và đề xuất cặp chỉ số Precision và Recall cho mô hình sinh. Ý nghĩa hình học phân biệt giữa Precision và Recall trên đa tạp đặc trưng là gì?",
        "options": [
            ("A", "Precision đo lường độ trung thực (Fidelity - tỷ lệ phần trăm mẫu sinh nằm bên trong đa tạp dữ liệu thật); Recall đo lường độ đa dạng/bao phủ (Diversity/Coverage - tỷ lệ phần trăm mẫu thật được bao phủ bởi đa tạp dữ liệu sinh)"),
            ("B", "Precision đo lường số lượng điểm ảnh; Recall đo lường tốc độ sinh ảnh"),
            ("C", "Precision và Recall có giá trị luôn bằng nhau trong không gian đa tạp"),
            ("D", "Recall đo lường độ phân giải và Precision đo lường màu sắc")
        ],
        "correct": "A",
        "explanation": "FID có thể cho cùng một số điểm số khi mô hình bị giảm độ phân giải (low fidelity) hoặc khi mô hình bị thiếu một số lớp dữ liệu (mode drop). Phương pháp Manifold Precision & Recall xây dựng các hình cầu siêu không gian xung quanh các mẫu thật và mẫu sinh để xấp xỉ hai đa tạp: (1) Precision $= \\frac{1}{N} \\sum \\mathbb{I}(x_{\\text{fake}} \\in \\text{Manifold}(X_{\\text{real}}))$: nếu mẫu sinh trông giống hệt ảnh thật, Precision cao; (2) Recall $= \\frac{1}{N} \\sum \\mathbb{I}(x_{\\text{real}} \\in \\text{Manifold}(X_{\\text{fake}}))$: nếu mô hình có thể sinh ra tất cả các chế độ đa dạng của dữ liệu thật (không bị mode collapse), Recall cao."
    })

    # 24. CycleGAN Cycle Consistency Loss
    Q.append({
        "slug": "top10-gen-24-cyclegan-consistency-loss",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["CycleGAN", "Unpaired Translation", "Cycle Consistency"],
        "difficulty": 3,
        "question": "Trong mô hình CycleGAN (Zhu et al., ICCV 2017) cho bài toán chuyển đổi phong cách ảnh không cần cặp song hành (Unpaired Image-to-Image Translation) giữa hai miền $X$ và $Y$ với hai bộ sinh $G: X \\to Y$ và $F: Y \\to X$, hàm mất mát Tính nhất quán vòng lặp (Cycle Consistency Loss) có biểu thức là:",
        "options": [
            ("A", "$\\mathcal{L}_{\\text{cyc}}(G, F) = \\mathbb{E}_{x \\sim p(x)} [\\|F(G(x)) - x\\|_1] + \\mathbb{E}_{y \\sim p(y)} [\\|G(F(y)) - y\\|_1]$"),
            ("B", "$\\mathcal{L}_{\\text{cyc}} = \\|G(x) - y\\|_2^2$"),
            ("C", "$\\mathcal{L}_{\\text{cyc}} = D_{\\text{KL}}(G(x) \\| F(y))$"),
            ("D", "$\\mathcal{L}_{\\text{cyc}} = \\log D_Y(G(x)) + \\log D_X(F(y))$")
        ],
        "correct": "A",
        "explanation": "Vì không có các cặp ảnh tương ứng $(x_i, y_i)$ trong dữ liệu huấn luyện, nếu chỉ tối ưu hàm mất mát đối kháng GAN thuần túy, bộ sinh $G$ có thể ánh xạ mọi ảnh ngựa $x$ thành một ảnh ngựa vằn ngẫu nhiên đẹp mắt bất kỳ mà không bảo toàn tư thế, hình dáng hay hậu cảnh của con ngựa ban đầu (không gian nghiệm vô hạn). Cycle Consistency áp đặt ràng buộc song ánh chặt chẽ: Dịch từ $X \\to Y$ qua $G$, rồi dịch ngược $Y \\to X$ qua $F$ bắt buộc phải khôi phục lại chính xác bức ảnh gốc ban đầu: $F(G(x)) \\approx x$ (tiền nhất quán vòng) và $G(F(y)) \\approx y$ (hậu nhất quán vòng). Chuẩn L1 ép bảo toàn cấu trúc hình học chi tiết."
    })

    # 25. PatchGAN Receptive Field Discriminator
    Q.append({
        "slug": "top10-gen-25-pix2pix-patchgan-receptive",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Pix2Pix", "PatchGAN", "Image-to-Image"],
        "difficulty": 4,
        "question": "Trong kiến trúc Pix2Pix (Isola et al., CVPR 2017), mạng Discriminator PatchGAN (ví dụ $70 \\times 70$ PatchGAN) khác biệt với Discriminator thông thường như thế nào?",
        "options": [
            ("A", "PatchGAN chỉ phân loại xem từng mảng cục bộ kích thước $70 \\times 70$ pixel là thật hay giả thay vì đưa ra một điểm số vô hướng duy nhất cho toàn ảnh, tập trung vào việc phạt các cấu trúc tần số cao chi tiết và có ít tham số hơn"),
            ("B", "PatchGAN chia ảnh thành 70 mảnh rời rạc rồi đưa vào 70 mạng nơ-ron độc lập"),
            ("C", "PatchGAN chỉ hoạt động trên ảnh đen trắng"),
            ("D", "PatchGAN bắt buộc kích thước ảnh đầu vào phải là $70 \\times 70$ pixel")
        ],
        "correct": "A",
        "explanation": "Trong bài toán Image-to-Image, hàm mất mát L1 đã đảm nhận xuất sắc việc nắm bắt các tần số thấp (màu sắc tổng thể và bố cục lớn). Tuy nhiên L1 làm mờ các chi tiết tần số cao (vân bề mặt sắc nét). PatchGAN thiết kế Discriminator thuần túy bằng các tầng tích chập sao cho mỗi nơ-ron ở ma trận đầu ra có trường thụ cảm (receptive field) đúng bằng $70 \\times 70$ pixel trên ảnh gốc. Discriminator tính trung bình điểm số mất mát trên toàn bộ lưới các patch. Điều này ép mạng phải phân biệt các texture sắc nét ở mức độ cục bộ, giảm mạnh số tham số và có thể áp dụng cho ảnh đầu vào có kích thước tùy ý."
    })

    # 26. Normalizing Flows Change of Variables
    Q.append({
        "slug": "top10-gen-26-normalizing-flows-change-of-variables",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Normalizing Flows", "Change of Variables", "Exact Likelihood"],
        "difficulty": 5,
        "question": "Mô hình Luồng Chuẩn hóa (Normalizing Flows - Rezende & Mohamed 2015, RealNVP 2016) là mô hình sinh duy nhất cho phép tính toán hàm Log-Likelihood CHÍNH XÁC (không cần xấp xỉ). Cho biến tiềm ẩn $z \\sim p_Z(z)$ và hàm song ánh khả vi $x = f(z)$ với hàm ngược $z = f^{-1}(x)$. Công thức Đổi biến Tích phân (Change of Variables) cho hàm mật độ xác suất $p_X(x)$ là:",
        "options": [
            ("A", "$p_X(x) = p_Z(f^{-1}(x)) \\cdot \\left| \\det \\left( \\frac{\\partial f^{-1}(x)}{\\partial x} \\right) \\right| = p_Z(f^{-1}(x)) \\cdot \\left| \\det \\left( \\frac{\\partial f(z)}{\\partial z} \\right) \\right|^{-1}$"),
            ("B", "$p_X(x) = p_Z(f(x)) \\cdot \\text{Tr}(J_f)$"),
            ("C", "$p_X(x) = \\frac{p_Z(f^{-1}(x))}{\\det(f)}$"),
            ("D", "$p_X(x) = p_Z(z) + \\log |J_f|$")
        ],
        "correct": "A",
        "explanation": "Theo định lý đổi biến trong giải tích nhiều chiều, để bảo toàn tổng xác suất $\\int p_X(x) dx = \\int p_Z(z) dz = 1$, một phần tử thể tích vi phân $dx$ trong không gian dữ liệu bị biến đổi co giãn tỷ lệ với định thức của ma trận Jacobian: $dx = |\\det J_f(z)| dz$. Do đó mật độ xác suất biến đổi theo công thức: $p_X(x) = p_Z(f^{-1}(x)) |\\det J_{f^{-1}}(x)|$. Khi lấy logarit: $\\log p_X(x) = \\log p_Z(f^{-1}(x)) + \\log |\\det J_{f^{-1}}(x)|$. Để việc tính định thức có độ phức tạp thấp ($O(D)$ thay vì $O(D^3)$), các kiến trúc như RealNVP thiết kế các tầng ghép nối affine (Affine Coupling Layers) có ma trận Jacobian dạng tam giác dưới, nơi định thức chỉ đơn giản là tích của các phần tử trên đường chéo chính."
    })

    # 27. SDE Unification of Diffusion (Song et al. 2021)
    Q.append({
        "slug": "top10-gen-27-sde-unification-diffusion",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["SDE", "Probability Flow ODE", "Diffusion Theory"],
        "difficulty": 5,
        "question": "Nghiên cứu mang tính bước ngoặt của Song et al. (ICLR 2021) thống nhất các mô hình khuếch tán dưới lăng kính của Phương trình Vi phân Ngẫu nhiên thời gian liên tục (Itô SDE) thuận: $dx = f(x, t) dt + g(t) dw$. Phương trình SDE đảo ngược thời gian (Reverse-time SDE) dùng để sinh dữ liệu có dạng:",
        "options": [
            ("A", "$dx = \\left[ f(x, t) - g(t)^2 \\nabla_x \\log p_t(x) \\right] dt + g(t) d\\bar{w}$, trong đó $d\\bar{w}$ là quá trình Wiener đi ngược thời gian"),
            ("B", "$dx = -f(x, t) dt + g(t) dw$"),
            ("C", "$dx = \\nabla_x \\log p_t(x) dt$"),
            ("D", "$dx = g(t)^2 \\nabla_x p_t(x) dt + dw$")
        ],
        "correct": "A",
        "explanation": "Theo định lý nền tảng của Anderson (1982) về đảo ngược thời gian của quá trình khuếch tán liên tục: Bất kỳ quá trình khuếch tán xuôi $dx = f(x, t) dt + g(t) dw$ nào cũng có một phương trình khuếch tán ngược tương ứng chạy từ $t=T$ về $t=0$: $dx = [f(x, t) - g(t)^2 \\nabla_x \\log p_t(x)] dt + g(t) d\\bar{w}$. Thành phần duy nhất chưa biết trong phương trình vi phân ngược này là vector trường điểm số Stein $\\nabla_x \\log p_t(x)$, và nó được học xấp xỉ bởi mạng nơ-ron $\\epsilon_\\theta(x, t)$ thông qua Score Matching. Hơn nữa, Song et al. chứng minh luôn tồn tại một phương trình ODE tất định liên kết (Probability Flow ODE) có cùng nghiệm phân phối lề: $dx = [f(x, t) - \\frac{1}{2} g(t)^2 \\nabla_x \\log p_t(x)] dt$."
    })

    # 28. $\beta$-VAE Disentanglement Capacity
    Q.append({
        "slug": "top10-gen-28-beta-vae-disentanglement",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["beta-VAE", "Disentanglement", "Representation Learning"],
        "difficulty": 4,
        "question": "Trong mô hình $\\beta$-VAE (Higgins et al., ICLR 2017), hàm mục tiêu được sửa đổi thành: $\\mathcal{L}_{\\beta}(\\theta, \\phi) = \\mathbb{E}_{q_\\phi(z|x)}[\\log p_\\theta(x|z)] - \\beta D_{\\text{KL}}(q_\\phi(z|x) \\| p(z))$. Khi chọn $\\beta > 1$, hiệu ứng biểu diễn đặc trưng nào được tạo ra trong không gian tiềm ẩn?",
        "options": [
            ("A", "Tăng cường khả năng phân rã ngữ nghĩa độc lập (Disentangled Factor Representations): mỗi chiều của $z$ điều khiển riêng biệt duy nhất một thuộc tính tạo sinh độc lập (như góc xoay, kích thước, độ sáng), đánh đổi một phần chất lượng tái tạo chi tiết"),
            ("B", "Tất cả các chiều của $z$ trở nên phụ thuộc tuyến tính chặt chẽ"),
            ("C", "Tăng dung lượng bộ nhớ biểu diễn của biến tiềm ẩn lên $\\beta$ lần"),
            ("D", "Loại bỏ hoàn toàn tính chất ngẫu nhiên của Encoder")
        ],
        "correct": "A",
        "explanation": "Khi $\\beta > 1$, số hạng phạt KL được nhân hệ số phóng đại, tạo ra một 'nút thắt cổ chai thông tin' (Information Bottleneck) khắt khe hơn nhiều lần đối với kênh truyền tiềm ẩn. Ràng buộc khắt khe này ép mô hình phải cực kỳ tiết kiệm mã hóa: nó buộc mạng phải tìm ra biểu diễn nén tối thiểu và độc lập thống kê nhất giữa các chiều (Factorized representations). Kết quả thực nghiệm cho thấy các chiều của vector $z$ tự động tách biệt hoàn hảo các thuộc tính độc lập (ví dụ chiều $z_1$ chỉnh góc xoay khuôn mặt, chiều $z_2$ chỉnh nụ cười, chiều $z_3$ chỉnh đeo kính) mà không bị vướng víu với nhau."
    })

    # 29. Autoregressive Image Models PixelCNN Masked Convolutions
    Q.append({
        "slug": "top10-gen-29-pixelcnn-masked-convolutions",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["PixelCNN", "Autoregressive", "Masked Convolution"],
        "difficulty": 4,
        "question": "Mô hình sinh ảnh tự hồi quy PixelCNN (van den Oord et al., NeurIPS 2016) mô hình hóa phân phối ảnh theo thứ tự quét từ trên xuống dưới, từ trái sang phải: $p(x) = \\prod_{i=1}^{n^2} p(x_i | x_{<i})$. Để đảm bảo phép tính tích chập 2D không nhìn thấy các pixel tương lai, kỹ thuật 'Tích chập Mặt nạ Loại A' (Masked Convolution Type A) ở tầng đầu tiên áp dụng cấu trúc ma trận nhị phân nào lên kernel?",
        "options": [
            ("A", "Các trọng số ở nửa dưới kernel và nửa phải của hàng trung tâm đều bị gán bằng 0; đặc biệt tại pixel trung tâm (tâm kernel), trọng số bị gán bằng 0 tuyệt đối để ngăn pixel hiện tại nhìn thấy chính nó"),
            ("B", "Tất cả các trọng số trên đường chéo chính bằng 0"),
            ("C", "Trọng số tại tâm kernel bằng 1 và tất cả các vị trí khác bằng 0"),
            ("D", "Mặt nạ ngẫu nhiên Bernoulli với xác suất 0.5")
        ],
        "correct": "A",
        "explanation": "Trong PixelCNN, thứ tự nhân quả đòi hỏi pixel tại tọa độ $(i, j)$ chỉ được phụ thuộc vào các pixel ở các hàng phía trên ($r < i$) và các pixel ở cùng hàng bên tay trái ($r = i, c < j$). Một kernel tích chập $k \\times k$ thông thường sẽ nhìn thấy cả các pixel bên phải và bên dưới. PixelCNN nhân phần tử kernel với một ma trận mặt nạ nhị phân 0-1: tất cả các vị trí tương lai đều bị gán 0. Ở tầng đầu tiên (Mask Type A), pixel trung tâm cũng bị gán 0 để mạng không thể sao chép trực tiếp giá trị của pixel hiện tại vào đầu ra. Ở các tầng sau (Mask Type B), pixel trung tâm được phép mang giá trị 1 để truyền thông tin biểu diễn đã học từ các tầng trước."
    })

    # 30. Video Diffusion Temporal Consistency
    Q.append({
        "slug": "top10-gen-30-video-diffusion-temporal-attention",
        "competition": "Olympic AI", "year": 2026, "stage": "Vòng thi Lý thuyết",
        "topic": "AI Tạo sinh (Generative AI)", "tags": ["Video Diffusion", "Temporal Attention", "Generative Video"],
        "difficulty": 4,
        "question": "Trong các mô hình khuếch tán sinh video hiện đại (như Stable Video Diffusion, Sora), để mở rộng mô hình khuếch tán ảnh 2D sang chuỗi khung hình video mà vẫn bảo toàn tính nhất quán thời gian mượt mà (Temporal Consistency, không bị nhấp nháy flickering), cơ chế kiến trúc phổ biến nhất được chèn vào các khối mạng là gì?",
        "options": [
            ("A", "Chèn thêm một tầng Chú ý Thời gian 1D (Temporal Attention / 1D Temporal Convolutions) xen kẽ ngay sau mỗi tầng Chú ý Không gian 2D (Spatial Attention), tính tương quan dọc theo trục thời gian cho cùng một vị trí không gian"),
            ("B", "Nối tất cả các khung hình thành một bức ảnh panorama cực rộng rồi dùng 2D UNet"),
            ("C", "Sinh từng khung hình độc lập rồi dùng bộ lọc làm mịn Gaussian mờ"),
            ("D", "Chỉ sinh khung hình đầu và khung hình cuối rồi nội suy tuyến tính")
        ],
        "correct": "A",
        "explanation": "Nếu sinh video bằng cách áp dụng mô hình ảnh 2D độc lập cho từng khung hình, nhiễu ngẫu nhiên ở mỗi bước khử nhiễu sẽ làm các pixel dao động hỗn loạn giữa các frame, tạo ra hiện tượng rung lắc và biến dạng hình dạng nghiêm trọng (flickering). Các mô hình Video Diffusion tái sử dụng các khối tích chập/attention 2D tiền huấn luyện mạnh mẽ từ mô hình ảnh (Spatial layers để giữ chất lượng tạo hình), sau đó chèn thêm các tầng Temporal Attention: tensor đặc trưng kích thước $[B, C, T, H, W]$ được biến đổi thành $[(B \\cdot H \\cdot W), T, C]$, cho phép cơ chế Attention theo dõi sự chuyển động và duy trì tính nhất quán của cùng một thực thể xuyên suốt trục thời gian $T$."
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

write_file(Path("topic_09_rl.py"), "TOPIC_09_QUESTIONS", get_topic_09())
write_file(Path("topic_10_genai.py"), "TOPIC_10_QUESTIONS", get_topic_10())
print("Topics 9 and 10 completed.")
