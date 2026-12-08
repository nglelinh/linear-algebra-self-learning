---
layout: post
title: "Phân phối dừng và trị riêng 1"
chapter: '13'
order: 2
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Phân phối dừng là vectơ riêng của trị riêng 1 của ma trận chuyển; mọi ma trận ngẫu nhiên có trị riêng 1, và với chuỗi chính quy phân phối dừng là duy nhất (Perron–Frobenius)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh mọi ma trận ngẫu nhiên theo cột có trị riêng $1$ và mọi trị riêng có $\lvert\lambda\rvert \le 1$;
- tìm phân phối dừng $\pi$ bằng cách giải $(P - I)\pi = 0$ với $\sum\pi_i = 1$;
- nhận biết khi nào phân phối dừng duy nhất và khi nào $P^kx_0$ hội tụ về nó (chuỗi chính quy, định lý Perron–Frobenius).

</div>

## Ví dụ mở đầu

Trong chuỗi thời tiết của Bài 13-01, $x_k$ tiến về $(\tfrac23, \tfrac13)$. Nếu hôm nay xác suất nắng đúng bằng $\tfrac23$, ngày mai thì sao?

$$
\begin{bmatrix} 0{,}8 & 0{,}4 \\ 0{,}2 & 0{,}6 \end{bmatrix}\begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}.
$$

Phân phối không đổi: nó là một **điểm cố định** của $x \mapsto Px$, tức là một vectơ riêng của $P$ với trị riêng $1$.

## Phân phối dừng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **phân phối dừng** của chuỗi Markov có ma trận chuyển $P$ là vectơ $\pi$ với $\pi \ge 0$, $\sum_i\pi_i = 1$ và $P\pi = \pi$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $P$ ngẫu nhiên theo cột thì $1$ là trị riêng của $P$, và mọi trị riêng (thực hoặc phức) của $P$ thoả $\lvert\lambda\rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tổng mỗi cột bằng $1$ nghĩa là $P^T\mathbf{1} = \mathbf{1}$, nên $1$ là trị riêng của $P^T$; $P$ và $P^T$ có cùng đa thức đặc trưng (Bài 09-02), nên $1$ là trị riêng của $P$.

Với $P^Ty = \lambda y$, $y \neq 0$, chọn $i$ có $\lvert y_i\rvert$ lớn nhất. Khi đó $\lvert\lambda\rvert\lvert y_i\rvert = \lvert\sum_jp_{ji}y_j\rvert \le \sum_jp_{ji}\lvert y_i\rvert = \lvert y_i\rvert$, nên $\lvert\lambda\rvert \le 1$. Lại dùng $P$ và $P^T$ có cùng trị riêng.
</div>

Trị riêng $1$ có vectơ riêng; người ta chứng minh được luôn chọn được một vectơ riêng không âm (định lý Perron–Frobenius dạng yếu), và chuẩn hoá cho tổng bằng $1$ được một phân phối dừng. Vậy **mọi chuỗi Markov hữu hạn trạng thái có ít nhất một phân phối dừng**.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (chuỗi hai trạng thái tổng quát).** $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ với $0 < a, b \le 1$. Phương trình $(P - I)\pi = 0$ là $-a\pi_1 + b\pi_2 = 0$, nên $\pi \propto (b, a)$ và

$$
\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right).
$$

Với chuỗi thời tiết, $a = 0{,}2$, $b = 0{,}4$: $\pi = (\tfrac23, \tfrac13)$. Về lâu dài, hai phần ba số ngày là ngày nắng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (bước ngẫu nhiên trên đồ thị vô hướng).** Với đồ thị vô hướng liên thông, $\pi_i = \dfrac{\deg(i)}{2\lvert E\rvert}$ là phân phối dừng: $(P\pi)_i = \sum_{j \sim i}\dfrac{1}{\deg(j)}\cdot\dfrac{\deg(j)}{2\lvert E\rvert} = \dfrac{\deg(i)}{2\lvert E\rvert}$. Với đường $1 - 2 - 3$ (Ví dụ 2, Bài 13-01): $\pi = (\tfrac14, \tfrac12, \tfrac14)$. Đỉnh càng nhiều cạnh, càng hay được ghé thăm.
</div>

## Khi nào duy nhất, khi nào hội tụ?

Hai hiện tượng có thể làm hỏng câu chuyện:

- **Không duy nhất.** Với $P = I$ (không ai di chuyển), mọi phân phối đều dừng. Tổng quát, nếu chuỗi tách thành hai nhóm trạng thái không liên lạc với nhau, mỗi nhóm có phân phối dừng riêng, và trị riêng $1$ có bội lớn hơn $1$.
- **Không hội tụ.** Với $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, phân phối dừng duy nhất là $(\tfrac12, \tfrac12)$, nhưng $x_0 = (1, 0)$ cho $x_k$ luân phiên $(0, 1), (1, 0), \dots$ mãi. Nguyên nhân: $P$ có trị riêng $-1$, cũng có môđun $1$. Đường $1 - 2 - 3$ cũng vậy (trị riêng $1, 0, -1$).

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Ma trận ngẫu nhiên $P$ là **chính quy** nếu có $k$ sao cho mọi phần tử của $P^k$ đều dương: từ mọi trạng thái có thể tới mọi trạng thái trong đúng $k$ bước.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Perron–Frobenius cho ma trận ngẫu nhiên, phát biểu không chứng minh).** Nếu $P$ chính quy thì:

1. trị riêng $1$ là đơn và mọi trị riêng khác có $\lvert\lambda\rvert < 1$;
2. có duy nhất một phân phối dừng $\pi$, và $\pi > 0$;
3. với mọi phân phối ban đầu $x_0$, $P^kx_0 \to \pi$; tương đương, $P^k \to \pi\mathbf{1}^T$ (mọi cột của $P^k$ tiến về $\pi$).
</div>

Chuỗi thời tiết là chính quy ($P > 0$ ngay từ $k = 1$). Phần 3 giải thích vì sao trong Bài 13-01 phân phối sau $30$ ngày hầu như không phụ thuộc thời tiết hôm nay.

## Ứng dụng: thuật toán Metropolis và MCMC

Trong thống kê Bayes và vật lý thống kê, ta cần lấy mẫu từ một phân phối $\pi$ phức tạp trên một tập trạng thái khổng lồ. Ý tưởng **MCMC** (Markov chain Monte Carlo) đảo ngược bài học này: thay vì cho $P$ rồi tìm $\pi$, ta *thiết kế* một chuỗi chính quy có phân phối dừng đúng bằng $\pi$ (thuật toán Metropolis–Hastings làm được điều đó), rồi chạy chuỗi đủ lâu. Theo Định lý 2, trạng thái sau nhiều bước có phân phối gần $\pi$.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=stat" title="Minh hoạ: mọi điểm xuất phát đều về phân phối dừng" description="Kéo x₀ trong tam giác xác suất, xem dãy xₖ chạy về π." height="640px" %}

### Video ngắn: Chuỗi Markov hội tụ về phân phối dừng

{% include reel.html src="markov-stationary.mp4" caption="Thời tiết: P = [0,8 0,4; 0,2 0,6]. Bắt đầu từ nắng chắc chắn hay mưa chắc chắn, xác suất nắng đều tiến về 2/3: phân phối dừng π = (2/3; 1/3), vectơ riêng ứng với trị riêng 1. Sai số co lại 0,4 lần mỗi ngày. Mô phỏng 60 ngày: tỷ lệ ngày nắng ≈ 0,67. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Tìm phân phối dừng của chuỗi cửa hàng $P = \begin{bmatrix} 0{,}7 & 0{,}1 \\ 0{,}3 & 0{,}9 \end{bmatrix}$ (Bài tập 1, Bài 13-01).

<details>
<summary>Đáp án</summary>

$a = 0{,}3$, $b = 0{,}1$: $\pi = (\tfrac{0{,}1}{0{,}4}, \tfrac{0{,}3}{0{,}4}) = (0{,}25;\ 0{,}75)$. Về lâu dài nhãn B chiếm $75\%$ thị phần.

</details>

**Bài tập 2.** Tìm phân phối dừng của $P = \begin{bmatrix} 0{,}5 & 0{,}25 & 0 \\ 0{,}5 & 0{,}5 & 0{,}5 \\ 0 & 0{,}25 & 0{,}5 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Từ hàng 1: $0{,}5\pi_1 = 0{,}25\pi_2$, nên $\pi_2 = 2\pi_1$; từ hàng 3: $0{,}5\pi_3 = 0{,}25\pi_2$, nên $\pi_3 = \pi_1$. Chuẩn hoá: $\pi = (\tfrac14, \tfrac12, \tfrac14)$. (Đây là bước ngẫu nhiên "lười" trên đường $1 - 2 - 3$: $P = \tfrac12(I + P_{\text{đường}})$.)

</details>

**Bài tập 3.** Cho một chuỗi bốn trạng thái mà $\{1, 2\}$ và $\{3, 4\}$ không liên lạc với nhau. Chứng minh phân phối dừng không duy nhất.

<details>
<summary>Đáp án</summary>

$P = \begin{bmatrix} A & 0 \\ 0 & B \end{bmatrix}$ với $A$, $B$ ngẫu nhiên $2 \times 2$. Nếu $\alpha$, $\beta$ là phân phối dừng của $A$, $B$ thì $(\alpha, 0)$ và $(0, \beta)$ đều dừng, và mọi tổ hợp lồi $t(\alpha, 0) + (1 - t)(0, \beta)$ cũng vậy.

</details>

**Bài tập 4.** Ma trận $P = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$ (đi vòng $1 \to 2 \to 3 \to 1$) có chính quy không? Tìm các trị riêng và phân phối dừng.

<details>
<summary>Đáp án</summary>

Không chính quy: $P^3 = I$, các luỹ thừa của $P$ luôn có số $0$. Trị riêng là ba căn bậc ba của $1$: $1$, $e^{\pm 2\pi i/3}$, đều có môđun $1$. Phân phối dừng duy nhất $(\tfrac13, \tfrac13, \tfrac13)$, nhưng $P^kx_0$ không hội tụ nếu $x_0$ khác phân phối đều.

</details>

## Bài tập rèn luyện thêm: Phân phối dừng & Trị riêng 1 (10 bài)

1. Tìm phân phối dừng của $P = \begin{pmatrix} 0{,}5 & 0{,}2 \\ 0{,}5 & 0{,}8 \end{pmatrix}$.
2. Tìm phân phối dừng của chuỗi 3 trạng thái $P = \begin{pmatrix} 0{,}5 & 0{,}5 & 0 \\ 0{,}5 & 0 & 0{,}5 \\ 0 & 0{,}5 & 0{,}5 \end{pmatrix}$.
3. Nếu $P$ đối xứng và là ma trận Markov ($P^T = P$, tổng mỗi cột $= 1$), chứng minh phân phối đều $\pi = (\tfrac{1}{n}, \dots, \tfrac{1}{n})^T$ luôn là phân phối dừng.
4. Một thành phố có tỉ lệ người đi xe buýt chuyển sang tàu là $30\%$ mỗi năm, còn người đi tàu chuyển sang xe buýt là $10\%$. Về lâu dài, tỉ lệ người đi tàu là bao nhiêu?
5. Chứng minh mọi trị riêng $\lambda$ của ma trận Markov $P$ đều thỏa $\lvert\lambda\rvert \le 1$.
6. Tìm một ma trận Markov có hai phân phối dừng khác nhau (không liên thông).
7. Với $P = \begin{pmatrix} 1 & 0{,}4 \\ 0 & 0{,}6 \end{pmatrix}$, tìm phân phối dừng và giải thích trạng thái $1$ gọi là trạng thái gì.
8. Kiểm chứng định lý Perron–Frobenius trên $P = \begin{pmatrix} 0{,}9 & 0{,}1 \\ 0{,}1 & 0{,}9 \end{pmatrix}$: tìm $\pi$ và $\lambda_2$.
9. Tính xác suất đứng ở trạng thái $1$ sau $2$ bước nếu bắt đầu từ trạng thái $1$ với $P$ ở bài 1.
10. Giải thích vì sao tổng các thành phần của $p_k = P^k p_0$ luôn bảo toàn bằng $1$ qua mọi bước $k$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\pi = (2/7, 5/7)^T$.
2. Ma trận đối xứng kép $\implies \pi = (1/3, 1/3, 1/3)^T$.
3. $P \mathbf{1} = \mathbf{1} \implies P(\tfrac{1}{n}\mathbf{1}) = \tfrac{1}{n}\mathbf{1}$.
4. $0{,}3 b = 0{,}1 t$ và $b + t = 1 \implies t = 75\%$.
5. Xét chuẩn $\lVert P^T\rVert_\infty = 1$.
6. $I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
7. $\pi = (1, 0)^T$; trạng thái $1$ là trạng thái hấp thụ (absorbing).
8. $\pi = (0{,}5; 0{,}5)^T$; $\lambda_2 = 0{,}8$.
9. $0{,}5\cdot 0{,}5 + 0{,}2\cdot 0{,}5 = 0{,}35$.
10. $\mathbf{1}^T p_{k+1} = (\mathbf{1}^T P) p_k = \mathbf{1}^T p_k = 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phân phối dừng: $P\pi = \pi$, $\pi \ge 0$, $\sum\pi_i = 1$; là vectơ riêng của trị riêng $1$.
- Mọi ma trận ngẫu nhiên có trị riêng $1$ và $\lvert\lambda\rvert \le 1$; luôn có ít nhất một phân phối dừng.
- Hai trạng thái: $\pi = (b, a)/(a + b)$; bước ngẫu nhiên trên đồ thị vô hướng: $\pi_i = \deg(i)/2\lvert E\rvert$.
- Chuỗi chính quy (Perron–Frobenius): $\pi$ duy nhất, dương, và $P^kx_0 \to \pi$ với mọi $x_0$.
</div>
