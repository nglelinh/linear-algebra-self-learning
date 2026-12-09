---
layout: post
title: "Chuỗi Markov và ma trận chuyển"
chapter: '13'
order: 1
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Mô hình hệ nhảy ngẫu nhiên giữa các trạng thái bằng ma trận chuyển P có các cột cộng lại bằng 1; phân phối sau k bước là Pᵏx₀."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa chuỗi Markov hữu hạn trạng thái và ma trận chuyển (ma trận ngẫu nhiên theo cột);
- lập ma trận chuyển cho một mô hình đơn giản từ mô tả bằng lời hoặc từ đồ thị;
- tính phân phối sau $k$ bước $x_k = P^kx_0$ và đọc phần tử của $P^k$ là xác suất chuyển $k$ bước;
- kết nối mô hình Markov với bước ngẫu nhiên trên đồ thị và xử lý ngôn ngữ tự nhiên.

</div>

## 1. Bài toán mở đầu: Dự báo thời tiết sau 3 ngày và sau 30 ngày

Một mô hình thời tiết đơn giản: mỗi ngày hoặc **nắng** hoặc **mưa**. Nếu hôm nay nắng, ngày mai nắng với xác suất $0{,}8$ và mưa với xác suất $0{,}2$. Nếu hôm nay mưa, ngày mai nắng với xác suất $0{,}4$ và mưa với xác suất $0{,}6$. Giả sử hôm nay (ngày $0$) trời nắng. Xác suất trời nắng sau $3$ ngày là bao nhiêu? Và sau $30$ ngày?

Điểm mấu chốt của mô hình: thời tiết ngày mai **chỉ phụ thuộc vào hôm nay**, không phụ thuộc vào chuỗi những ngày trước đó.

**Câu hỏi:** Tính chất "không nhớ quá khứ" này — gọi là **tính chất Markov** — biến bài toán xác suất nhiều ngày thành phép toán đại số tuyến tính nào?

## 2. Trực giác và Khám phá: Xác suất chuyển dưới dạng nhân ma trận

Thay vì vẽ cây xác suất phình to theo cấp số nhân qua $30$ ngày, hãy gom trạng thái hôm nay thành một **vector phân phối** $x_k = \begin{bmatrix} \Pr(\text{nắng}) \\ \Pr(\text{mưa}) \end{bmatrix}$.

Nếu hôm nay chắc chắn nắng, $x_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, thì ngày mai $x_1 = \begin{bmatrix} 0{,}8 \\ 0{,}2 \end{bmatrix}$. Nếu hôm nay chắc chắn mưa, $x_0 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, thì ngày mai $x_1 = \begin{bmatrix} 0{,}4 \\ 0{,}6 \end{bmatrix}$. Xếp hai cột kết quả này cạnh nhau tạo thành **ma trận chuyển** $P$:

$$
P = \begin{bmatrix} 0{,}8 & 0{,}4 \\ 0{,}2 & 0{,}6 \end{bmatrix}.
$$

Khi đó bước chuyển sang ngày mai chỉ là một phép nhân ma trận $x_1 = P x_0$, và sau $k$ ngày là $x_k = P^k x_0$!

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=chain" title="Minh hoạ: ma trận chuyển trạng thái" description="Sửa P, kéo bước k để xem xác suất ở mỗi trạng thái thay đổi." height="640px" %}

### Video ngắn: Chuỗi Markov và ma trận chuyển trạng thái

{% include reel.html src="la-1301-markov-chains.mp4" caption="Trực giác mô hình thời tiết 2 trạng thái, phân phối dừng π, tính chất tổng cột bằng 1 và bước đi chu kỳ." %}

## 3. Định nghĩa chính thức và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa (Chuỗi Markov và Ma trận chuyển).** Một **chuỗi Markov** trên $n$ trạng thái $1, \dots, n$ là một dãy trạng thái ngẫu nhiên $S_0, S_1, S_2, \dots$ sao cho xác suất chuyển $p_{ij} = \Pr(S_{k+1} = i \mid S_k = j)$ không phụ thuộc vào $k$ và vào các trạng thái trước $S_k$. **Ma trận chuyển** là $P = [p_{ij}]$: cột $j$ liệt kê xác suất đi từ trạng thái $j$ tới mỗi trạng thái.
</div>

Mỗi cột của $P$ là một phân phối xác suất, nên $p_{ij} \ge 0$ và **tổng mỗi cột bằng $1$**. Ma trận như vậy gọi là **ma trận ngẫu nhiên theo cột** (column-stochastic).

**Lưu ý quy ước.** Nhiều sách xác suất dùng **ma trận ngẫu nhiên theo hàng** $Q = P^T$ (hàng $i$ là phân phối của bước tiếp theo khi đang ở $i$) và viết phân phối là vector hàng: $\pi_{k+1} = \pi_kQ$. Khoá này dùng quy ước cột, khớp với $x_{k+1} = Mx_k$ ở Bài 09-06. Hai quy ước chỉ khác nhau một phép chuyển vị.

Gọi $x_k$ là vector phân phối tại bước $k$: $(x_k)_i = \Pr(S_k = i)$, với $x_k \ge 0$ và tổng các thành phần bằng $1$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân phối sau $k$ bước).** $x_{k+1} = Px_k$, do đó $x_k = P^kx_0$. Phần tử $(P^k)_{ij}$ là xác suất đi từ trạng thái $j$ tới trạng thái $i$ sau đúng $k$ bước.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo công thức xác suất toàn phần, $\Pr(S_{k+1} = i) = \sum_j\Pr(S_{k+1} = i \mid S_k = j)\Pr(S_k = j) = \sum_jp_{ij}(x_k)_j = (Px_k)_i$. Quy nạp cho $x_k = P^kx_0$. Chọn $x_0 = e_j$ (chắc chắn bắt đầu ở $j$): $x_k = P^ke_j$ là cột $j$ của $P^k$.
</div>

Hệ quả: $P^k$ cũng là ma trận ngẫu nhiên theo cột, và $(P^{k+l})_{ij} = \sum_m(P^l)_{im}(P^k)_{mj}$: để đi từ $j$ tới $i$ trong $k + l$ bước, đi tới một trạng thái trung gian $m$ sau $k$ bước rồi từ $m$ tới $i$ sau $l$ bước (phương trình Chapman–Kolmogorov).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bài toán mở đầu).** $x_0 = (1, 0)$.

$$
x_1 = \begin{bmatrix} 0{,}8 \\ 0{,}2 \end{bmatrix}, \quad x_2 = \begin{bmatrix} 0{,}72 \\ 0{,}28 \end{bmatrix}, \quad x_3 = \begin{bmatrix} 0{,}688 \\ 0{,}312 \end{bmatrix}, \quad \dots, \quad x_{10} \approx \begin{bmatrix} 0{,}66670 \\ 0{,}33330 \end{bmatrix}.
$$

Xác suất nắng sau $3$ ngày là $0{,}688$. Dãy có vẻ tiến về $(\tfrac23, \tfrac13)$; Bài 13-02 và 13-03 giải thích vì sao và nhanh tới mức nào.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bước ngẫu nhiên trên đồ thị).** Một nguồn chuỗi Markov quan trọng là **bước ngẫu nhiên** trên đồ thị: ở mỗi bước, từ đỉnh hiện tại đi tới một đỉnh kề chọn đều ngẫu nhiên (với đồ thị có hướng, đi theo một cạnh ra chọn đều ngẫu nhiên). Khi đó $p_{ij} = 1/\deg(j)$ nếu có cạnh $j \to i$, và $0$ nếu không.

Xét đường thẳng ba đỉnh $1 - 2 - 3$. Từ $1$ chắc chắn sang $2$; từ $3$ chắc chắn sang $2$; từ $2$ sang $1$ hoặc $3$ với xác suất $\tfrac12$ mỗi bên:

$$
P = \begin{bmatrix} 0 & 0{,}5 & 0 \\ 1 & 0 & 1 \\ 0 & 0{,}5 & 0 \end{bmatrix}.
$$

Bắt đầu tại $1$: $x_1 = (0, 1, 0)$, $x_2 = (0{,}5;\ 0;\ 0{,}5)$, $x_3 = (0, 1, 0)$, ... Phân phối dao động mãi, không hội tụ; Bài 13-02 sẽ xem xét hiện tượng này.
</div>

## 5. Ứng dụng: Mô hình ngôn ngữ và Khoa học dữ liệu

Trước các mô hình ngôn ngữ lớn, cách đơn giản nhất để sinh văn bản là chuỗi Markov trên các từ: trạng thái là từ hiện tại, $p_{ij}$ là tần suất từ $i$ đứng sau từ $j$ trong một kho văn bản (mô hình bigram). Andrey Markov đã dùng ý tưởng này năm 1913 để phân tích chuỗi nguyên âm và phụ âm trong tác phẩm *Eugene Onegin* của Pushkin. Các ứng dụng hiện đại: mô hình hàng đợi, sinh học (chuỗi DNA), tài chính (chuyển đổi xếp hạng tín dụng), và thuật toán lấy mẫu MCMC trong thống kê Bayes.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Cho chuỗi Markov $3$ trạng thái có ma trận chuyển $P = \begin{bmatrix} 0{,}5 & 0{,}2 & 0 \\ 0{,}5 & 0{,}5 & 0{,}4 \\ 0 & 0{,}3 & 0{,}6 \end{bmatrix}$. Kiểm tra $P$ ngẫu nhiên theo cột và tính phân phối $x_1, x_2$ khi xuất phát từ $x_0 = (1, 0, 0)^T$.
2. Lập ma trận chuyển $P$ cho bước ngẫu nhiên trên chu trình $4$ đỉnh $1 - 2 - 3 - 4 - 1$ (mỗi bước đi sang một trong hai đỉnh kề với xác suất bằng nhau), và tính $P^2$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Mọi phần tử không âm và tổng các cột đều bằng $1$: $0{,}5+0{,}5+0 = 1$, $0{,}2+0{,}5+0{,}3 = 1$, $0+0{,}4+0{,}6 = 1$. Từ $x_0 = (1, 0, 0)^T$: $x_1 = (0{,}5;\ 0{,}5;\ 0)^T$, $x_2 = (0{,}35;\ 0{,}5;\ 0{,}15)^T$.
2. $P = \frac{1}{2}\begin{bmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}$, $P^2 = \frac{1}{2}\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$. Sau $2$ bước, từ đỉnh $1$ chỉ có thể ở đỉnh $1$ hoặc $3$ (mỗi nơi xác suất $1/2$).

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Phần tử $(P^3)_{ij}$ biểu diễn xác suất gì? Dùng $P$ của bài tập 2 để tìm xác suất quay về đúng đỉnh $1$ sau đúng $3$ bước khi xuất phát từ đỉnh $1$.
4. Một ma trận chuyển ngẫu nhiên kép (doubly stochastic) vừa ngẫu nhiên theo cột vừa đối xứng ($P^T = P$). Chứng minh tổng các hàng của $P$ cũng bằng $1$, và phân phối đều $\pi = (\frac{1}{n}, \dots, \frac{1}{n})^T$ luôn thoả mãn $P\pi = \pi$.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $(P^3)_{ij}$ là xác suất chuyển từ trạng thái $j$ sang trạng thái $i$ sau đúng $3$ bước. Tính $P^3 = P^2 P = P$, nên $(P^3)_{11} = P_{11} = 0$ (đồ thị hai phía nên sau số bước lẻ không thể quay về đỉnh cũ).
4. Vì $\mathbf{1}^T P = \mathbf{1}^T$ và $P^T = P$, lấy chuyển vị hai vế được $P\mathbf{1} = \mathbf{1}$ (tổng mỗi hàng bằng $1$). Chia cho $n$: $P\pi = \frac{1}{n}P\mathbf{1} = \pi$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh: nếu $P$ ngẫu nhiên theo cột và $x \ge 0$ có tổng thành phần bằng $1$ thì $Px$ cũng vậy. Suy ra $P^k$ ngẫu nhiên theo cột với mọi $k \ge 1$.
6. Chứng minh rằng với mọi ma trận ngẫu nhiên theo cột $P$, $\lambda = 1$ luôn là một trị riêng của $P$, và mọi trị riêng $\lambda$ của $P$ đều thoả mãn $\lvert\lambda\rvert \le 1$.
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $Px \ge 0$ vì mọi phần tử không âm. Với $\mathbf{1} = (1, \dots, 1)^T$: tổng cột bằng $1$ nghĩa là $\mathbf{1}^TP = \mathbf{1}^T$, nên $\mathbf{1}^T(Px) = \mathbf{1}^Tx = 1$. Mỗi cột của $P^k$ là $P^ke_j$.
6. Vì $P^T \mathbf{1} = \mathbf{1}$, nên $1$ là trị riêng của $P^T$, do đó của $P$. Nếu $Pv = \lambda v$ ($v \ne 0$), lấy tổng chuẩn $\ell_1$: $\lvert\lambda\rvert \sum_i \lvert v_i \rvert = \sum_i \lvert \sum_j p_{ij} v_j \rvert \le \sum_j (\sum_i p_{ij}) \lvert v_j \rvert = \sum_j \lvert v_j \rvert \implies \lvert\lambda\rvert \le 1$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh chuỗi Markov trên đồ thị tam giác ($3$ đỉnh nối đôi một) với chuỗi trên chu trình $4$ đỉnh $1-2-3-4-1$: tại sao trên tam giác bạn có thể quay về đỉnh cũ sau $2$, $3$, hoặc $4$ bước, còn trên chu trình $4$ đỉnh thì sau số bước lẻ bạn *không bao giờ* quay về đỉnh cũ? Tính chất đồ thị nào gây ra sự khác biệt này?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Chu trình $4$ đỉnh là **đồ thị hai phía** (bipartite: chỉ có chu trình độ dài chẵn, các đỉnh chia thành $\{1,3\}$ và $\{2,4\}$ và mỗi bước đều nhảy từ nhóm này sang nhóm kia), tạo ra tính **tuần hoàn (periodic)** chu kỳ $2$. Đồ thị tam giác có chu trình lẻ độ dài $3$ nên **không tuần hoàn (aperiodic)** và $P^k > 0$ từ $k=2$ trở đi.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Giả sử một chuỗi Markov có **trạng thái hấp thụ** $s$ (một khi vào $s$ thì ở lại mãi mãi: $p_{ss} = 1$ và $p_{is} = 0$ với $i \ne s$). Cột thứ $s$ của $P^k$ có dạng như thế nào với mọi $k \ge 1$? Nếu một chuỗi có đúng hai trạng thái hấp thụ (ví dụ: người chơi phá sản hoặc đạt mục tiêu trong bài toán "con bạc"), phân phối giới hạn $P^k x_0$ có còn độc lập với điểm xuất phát $x_0$ không?
{: start="8"}

**Luyện tập thêm.**

9. Một cửa hàng: khách mua nhãn A tuần này thì tuần sau mua lại A với xác suất $0{,}7$, chuyển sang B với $0{,}3$; khách mua B thì tuần sau mua A với $0{,}1$, B với $0{,}9$. Lập $P$. Nếu tuần này $50\%$ mua A, tính phân phối hai tuần sau.
10. Lập ma trận chuyển cho bước ngẫu nhiên trên tam giác (ba đỉnh, mỗi đỉnh nối với hai đỉnh kia) và tính $P^2$.
11. *(Lập trình)* Mô phỏng $10\,000$ ngày theo chuỗi thời tiết của ví dụ mở đầu và so tỷ lệ số ngày nắng với $\tfrac23$.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Luyện tập thêm)</summary>

9. $P = \begin{bmatrix} 0{,}7 & 0{,}1 \\ 0{,}3 & 0{,}9 \end{bmatrix}$. $x_1 = P(0{,}5;\ 0{,}5) = (0{,}4;\ 0{,}6)$, $x_2 = (0{,}34;\ 0{,}66)$.
10. $P = \tfrac12\begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, $P^2 = \tfrac14\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$: sau hai bước, quay về chỗ cũ với xác suất $\tfrac12$.
11. Ở mỗi bước, lấy `rng.random() < P[0, s]` để quyết định ngày mai nắng ($s$ là trạng thái hôm nay). Tỷ lệ ngày nắng xấp xỉ $0{,}667$, sai lệch cỡ $0{,}01$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chuỗi Markov: bước tiếp theo chỉ phụ thuộc trạng thái hiện tại; $p_{ij} = \Pr(\text{tới } i \mid \text{từ } j)$.
- Ma trận chuyển ngẫu nhiên theo cột: phần tử không âm, $\mathbf{1}^TP = \mathbf{1}^T$.
- $x_k = P^kx_0$; $(P^k)_{ij}$ là xác suất chuyển $k$ bước.
- Bước ngẫu nhiên trên đồ thị: $p_{ij} = 1/\deg(j)$ khi có cạnh $j \to i$.
</div>
