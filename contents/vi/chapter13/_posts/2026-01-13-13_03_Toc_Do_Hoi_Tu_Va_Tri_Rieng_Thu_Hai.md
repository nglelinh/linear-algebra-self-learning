---
layout: post
title: "Tốc độ hội tụ và trị riêng thứ hai"
chapter: '13'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Sai số xₖ − π giảm như |λ₂|ᵏ, với λ₂ là trị riêng có môđun lớn thứ hai; khoảng phổ 1 − |λ₂| quyết định chuỗi cần bao nhiêu bước để 'quên' điểm xuất phát."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết $x_k - \pi$ theo các vectơ riêng của $P$ và chứng minh sai số giảm như $\lvert\lambda_2\rvert^k$;
- tính $P^k$ bằng chéo hoá và ước lượng số bước cần để sai số nhỏ hơn một ngưỡng;
- giải thích khoảng phổ $1 - \lvert\lambda_2\rvert$ và nhận biết chuỗi hội tụ chậm.

</div>

## Ví dụ mở đầu

Chuỗi thời tiết (Bài 13-01) gần như đạt phân phối dừng sau $10$ ngày. Chuỗi $P = \begin{bmatrix} 0{,}99 & 0{,}01 \\ 0{,}01 & 0{,}99 \end{bmatrix}$ (hai trạng thái gần như không chuyển qua lại) có phân phối dừng $(\tfrac12, \tfrac12)$, nhưng xuất phát từ $(1, 0)$ thì sau $10$ bước vẫn ở khoảng $(0{,}91;\ 0{,}09)$. Điều gì quyết định tốc độ? Câu trả lời nằm ở trị riêng **thứ hai**.

## Phân tích theo vectơ riêng

Giả sử $P$ chéo hoá được với trị riêng $\lambda_1 = 1 > \lvert\lambda_2\rvert \ge \lvert\lambda_3\rvert \ge \dots$ và vectơ riêng $v_1 = \pi, v_2, \dots, v_n$. Viết $x_0 = c_1\pi + c_2v_2 + \dots + c_nv_n$. Khi đó (Bài 09-06)

$$
x_k = P^kx_0 = c_1\pi + c_2\lambda_2^kv_2 + \dots + c_n\lambda_n^kv_n.
$$

Với $i \ge 2$: $\mathbf{1}^Tv_i = \mathbf{1}^TPv_i = \lambda_i\mathbf{1}^Tv_i$ (vì $\mathbf{1}^TP = \mathbf{1}^T$), nên $\mathbf{1}^Tv_i = 0$ khi $\lambda_i \neq 1$: các vectơ riêng khác có tổng thành phần bằng $0$. Lấy tổng các thành phần của $x_0$ được $c_1 = 1$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với $P$ chính quy và chéo hoá được, tồn tại hằng số $C$ (phụ thuộc $x_0$) sao cho

$$
\lVert x_k - \pi \rVert \le C\,\lvert\lambda_2\rvert^k \quad\text{với mọi } k.
$$

Số $1 - \lvert\lambda_2\rvert$ gọi là **khoảng phổ** (spectral gap). Khoảng phổ càng lớn, chuỗi hội tụ càng nhanh.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$, nên $\lVert x_k - \pi \rVert \le \sum_{i \ge 2}\lvert c_i\rvert\lvert\lambda_i\rvert^k\lVert v_i \rVert \le \Big(\sum_{i \ge 2}\lvert c_i\rvert\lVert v_i \rVert\Big)\lvert\lambda_2\rvert^k$.
</div>

Nếu $P$ không chéo hoá được, kết luận vẫn đúng với thêm một nhân tử đa thức theo $k$ (dạng Jordan, Bài 09-08), không làm thay đổi tốc độ mũ.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (chuỗi thời tiết).** $P = \begin{bmatrix} 0{,}8 & 0{,}4 \\ 0{,}2 & 0{,}6 \end{bmatrix}$ có $\operatorname{tr} P = 1{,}4$, nên $\lambda_2 = 0{,}4$, với vectơ riêng $v_2 = (1, -1)$. Từ $x_0 = (1, 0) = \pi + \tfrac13(1, -1)$:

$$
x_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0{,}4^k}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Kiểm tra: $k = 1$ cho $(0{,}8;\ 0{,}2)$, $k = 2$ cho $(0{,}72;\ 0{,}28)$, khớp Bài 13-01. Sai số nhỏ hơn $10^{-6}$ khi $0{,}4^k < 3 \cdot 10^{-6}$, tức $k \ge 14$.

Với cả ma trận:

$$
P^k = \begin{bmatrix} 2/3 & 2/3 \\ 1/3 & 1/3 \end{bmatrix} + 0{,}4^k\begin{bmatrix} 1/3 & -2/3 \\ -1/3 & 2/3 \end{bmatrix}.
$$

Số hạng đầu là $\pi\mathbf{1}^T$, giới hạn của Định lý Perron–Frobenius (Bài 13-02).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (ví dụ mở đầu).** Với $P = \begin{bmatrix} 0{,}99 & 0{,}01 \\ 0{,}01 & 0{,}99 \end{bmatrix}$, $\lambda_2 = 0{,}98$ và $x_k = (\tfrac12, \tfrac12) + \tfrac12 \cdot 0{,}98^k(1, -1)$. Sau $10$ bước, $0{,}98^{10} \approx 0{,}82$: $x_{10} \approx (0{,}91;\ 0{,}09)$. Để sai số dưới $1\%$ cần $0{,}98^k < 0{,}02$, tức $k \ge 194$. Khoảng phổ $0{,}02$ rất nhỏ: chuỗi có hai "cụm" gần như tách rời, và việc chuyển giữa hai cụm là nút thắt.
</div>

**Thời gian trộn.** Số bước để sai số giảm $e$ lần xấp xỉ $1/\ln(1/\lvert\lambda_2\rvert) \approx 1/(1 - \lvert\lambda_2\rvert)$ khi $\lvert\lambda_2\rvert$ gần $1$. Đây là ý nghĩa thực hành của khoảng phổ.

**Chu kỳ.** Nếu có trị riêng khác $1$ mà $\lvert\lambda\rvert = 1$ (như $-1$ ở đường $1 - 2 - 3$), khoảng phổ bằng $0$ và chuỗi không hội tụ. Mẹo thường dùng: thay $P$ bằng chuỗi **lười** $\tfrac12(I + P)$, có cùng phân phối dừng và trị riêng $\tfrac12(1 + \lambda)$, nên $-1$ biến thành $0$.

## Ứng dụng: xào bài bao nhiêu lần là đủ?

Xào một bộ bài $52$ lá là một chuỗi Markov trên $52!$ hoán vị, với phân phối dừng là phân phối đều. Bayer và Diaconis (1992) phân tích kiểu xào "riffle" (chia đôi rồi đan xen) và chứng minh cần khoảng $7$ lần xào để bộ bài gần với ngẫu nhiên đều; ít hơn thì bộ bài còn giữ rõ dấu vết thứ tự ban đầu. Trong MCMC (Bài 13-02), khoảng phổ của chuỗi quyết định cần chạy bao lâu trước khi lấy mẫu, nên người ta thiết kế các bước chuyển để khoảng phổ lớn.

## Minh hoạ

<!-- TODO(Minh hoạ): xây mới trang mô phỏng chuỗi Markov và quỹ đạo phân phối trong tam giác xác suất (kích thước bước giảm như |λ₂|ᵏ) cho bài 1, 2, 3 (PLAN.md, Chương 13); kiểm tra không gọi polyfill.io. -->

Phần Minh hoạ cho bài này đang được chuẩn bị.

## Bài tập

**Bài tập 1.** Chứng minh với chuỗi hai trạng thái $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$, $\lambda_2 = 1 - a - b$. Khi nào chuỗi hội tụ nhanh nhất?

<details>
<summary>Đáp án</summary>

$\operatorname{tr} P = 2 - a - b = 1 + \lambda_2$. Nhanh nhất khi $\lambda_2 = 0$, tức $a + b = 1$: khi đó mọi cột của $P$ bằng $\pi$ và chuỗi đạt phân phối dừng chỉ sau một bước.

</details>

**Bài tập 2.** Với chuỗi cửa hàng $P = \begin{bmatrix} 0{,}7 & 0{,}1 \\ 0{,}3 & 0{,}9 \end{bmatrix}$ và $x_0 = (0{,}5;\ 0{,}5)$, cần bao nhiêu tuần để thị phần của A chênh lệch với giá trị dừng $0{,}25$ ít hơn $0{,}01$?

<details>
<summary>Đáp án</summary>

$\lambda_2 = 1 - 0{,}3 - 0{,}1 = 0{,}6$, $x_0 - \pi = (0{,}25;\ -0{,}25)$, nên $(x_k)_1 - 0{,}25 = 0{,}25 \cdot 0{,}6^k$. Cần $0{,}6^k < 0{,}04$, tức $k \ge 7$.

</details>

**Bài tập 3.** Tính $P^{10}$ cho chuỗi thời tiết bằng công thức của Ví dụ 1 (đến $6$ chữ số thập phân).

<details>
<summary>Đáp án</summary>

$0{,}4^{10} \approx 1{,}0486 \cdot 10^{-4}$. $P^{10} \approx \begin{bmatrix} 0{,}666702 & 0{,}666597 \\ 0{,}333298 & 0{,}333403 \end{bmatrix}$.

</details>

**Bài tập 4.** Tìm trị riêng của bước ngẫu nhiên lười $\tfrac12(I + P)$ trên đường $1 - 2 - 3$ và tốc độ hội tụ của nó.

<details>
<summary>Đáp án</summary>

$P_{\text{đường}}$ có trị riêng $1, 0, -1$, nên chuỗi lười có $1, \tfrac12, 0$. Sai số giảm như $(\tfrac12)^k$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$; sai số giảm như $\lvert\lambda_2\rvert^k$.
- Khoảng phổ $1 - \lvert\lambda_2\rvert$; thời gian trộn cỡ $1/(1 - \lvert\lambda_2\rvert)$.
- $P^k = \pi\mathbf{1}^T + \sum_{i \ge 2}\lambda_i^k(\dots)$; tính bằng chéo hoá.
- Trị riêng môđun $1$ khác $1$ ngăn hội tụ; chuỗi lười $\tfrac12(I + P)$ khắc phục.
</div>
