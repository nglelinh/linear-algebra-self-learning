---
layout: post
title: "Tiêu chuẩn Sylvester và phân rã Cholesky"
chapter: '10'
order: 5
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Kiểm tra xác định dương qua các định thức con chính đầu; phân rã A = LLᵀ với L tam giác dưới và ứng dụng sinh mẫu Gauss nhiều chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra tính xác định dương bằng tiêu chuẩn Sylvester (các định thức con chính đầu dương);
- tính phân rã Cholesky $A = LL^T$ của ma trận xác định dương;
- dùng phân rã Cholesky để giải hệ và sinh mẫu Gauss nhiều chiều với hiệp phương sai cho trước.

</div>

## Ví dụ mở đầu

Tìm trị riêng của ma trận $3 \times 3$ để kiểm tra xác định dương là tốn công: phải giải phương trình bậc ba. Với

$$
A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix},
$$

có cách nhanh hơn không? Có: chỉ cần ba định thức nhỏ, hoặc chạy khử Gauss một lần.

## Tiêu chuẩn Sylvester

Gọi $A_k$ là ma trận con ở góc trên trái cỡ $k \times k$ của $A$, và $D_k = \det A_k$ là **định thức con chính đầu** thứ $k$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Sylvester).** Ma trận đối xứng $A$ cỡ $n \times n$ xác định dương khi và chỉ khi $D_1 > 0, D_2 > 0, \dots, D_n > 0$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Chiều "chỉ nếu": với $x = (x_1, \dots, x_k, 0, \dots, 0)$, $x^TAx$ chính là dạng toàn phương của $A_k$, nên $A_k$ xác định dương, và $D_k$ là tích các trị riêng dương của $A_k$.

Chiều "nếu": khi mọi $D_k > 0$, khử Gauss không cần đổi hàng và các phần tử trụ là $d_1 = D_1$, $d_k = D_k/D_{k-1} > 0$ (vì phép khử không đổi các định thức con chính đầu). Khi đó $A = LDL^T$ với $L$ tam giác dưới có đường chéo bằng $1$ và $D = \operatorname{diag}(d_k)$, nên $x^TAx = \sum d_k(L^Tx)_k^2 > 0$ khi $x \neq 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A$ của ví dụ mở đầu: $D_1 = 4$, $D_2 = 4 \cdot 5 - 2 \cdot 2 = 16$, $D_3 = \det A = 64$. Cả ba dương, nên $A$ xác định dương.
</div>

**Cảnh báo.** Tiêu chuẩn tương tự **không** đúng cho nửa xác định: $\begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ có $D_1 = D_2 = 0$ nhưng không nửa xác định dương. Với nửa xác định, phải xét mọi định thức con chính (không chỉ các con đầu). Với xác định âm: $A$ xác định âm $\iff$ $(-1)^kD_k > 0$ với mọi $k$.

## Phân rã Cholesky

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cholesky).** Ma trận đối xứng $A$ xác định dương khi và chỉ khi $A = LL^T$ với $L$ tam giác dưới có đường chéo dương. Khi đó $L$ là duy nhất.
</div>

Từ chứng minh định lý Sylvester: $A = LDL^T = (LD^{1/2})(LD^{1/2})^T$. Trong thực hành, tính trực tiếp từng cột của $L$ bằng cách so sánh phần tử của $A = LL^T$:

$$
\ell_{jj} = \sqrt{a_{jj} - \textstyle\sum_{k < j}\ell_{jk}^2}, \qquad \ell_{ij} = \frac{1}{\ell_{jj}}\Big(a_{ij} - \textstyle\sum_{k < j}\ell_{ik}\ell_{jk}\Big)\quad (i > j).
$$

Nếu một lúc nào đó biểu thức dưới căn không dương, ma trận không xác định dương: thuật toán Cholesky đồng thời là phép **kiểm tra** xác định dương rẻ nhất trên máy tính.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $A$ của ví dụ mở đầu:

- cột 1: $\ell_{11} = \sqrt4 = 2$, $\ell_{21} = 2/2 = 1$, $\ell_{31} = 2/2 = 1$;
- cột 2: $\ell_{22} = \sqrt{5 - 1} = 2$, $\ell_{32} = (3 - 1 \cdot 1)/2 = 1$;
- cột 3: $\ell_{33} = \sqrt{6 - 1 - 1} = 2$.

$$
L = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{bmatrix}, \qquad LL^T = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}.
$$

Để ý $D_3 = (\det L)^2 = 8^2 = 64$, khớp với Ví dụ 1.
</div>

Giải $Ax = b$: giải $Ly = b$ (thế tiến) rồi $L^Tx = y$ (thế lùi). Chi phí khoảng $n^3/3$ phép tính, bằng một nửa phân rã LU, và ổn định số mà không cần đổi hàng.

## Ứng dụng: sinh mẫu Gauss nhiều chiều

Muốn sinh vectơ ngẫu nhiên $x \in \mathbb{R}^n$ có phân phối chuẩn với trung bình $\mu$ và hiệp phương sai $\Sigma$ (xác định dương) cho trước. Máy tính dễ dàng sinh $z$ gồm $n$ số chuẩn tắc độc lập, $\operatorname{Cov}(z) = I$. Với $\Sigma = LL^T$, đặt

$$
x = \mu + Lz, \qquad \operatorname{Cov}(x) = L\operatorname{Cov}(z)L^T = LL^T = \Sigma.
$$

Đây là cách `numpy.random.multivariate_normal` và các thư viện mô phỏng Monte Carlo (tài chính, quá trình Gauss) hoạt động.

```python
import numpy as np
Sigma = np.array([[4., 2., 2.], [2., 5., 3.], [2., 3., 6.]])
L = np.linalg.cholesky(Sigma)          # tam giác dưới
z = np.random.default_rng(0).standard_normal((3, 100_000))
x = L @ z
print(np.cov(x).round(1))              # xấp xỉ Sigma
```

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=sylv" title="Minh hoạ: Tiêu chuẩn Sylvester và Cholesky" description="Kiểm tra định thức con chính và tính L với A = LLᵀ" height="640px" %}

## Bài tập

**Bài tập 1.** Dùng tiêu chuẩn Sylvester kiểm tra $\begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ xác định dương.

<details>
<summary>Đáp án</summary>

$D_1 = 2$, $D_2 = 3$, $D_3 = 2 \cdot 3 - (-1)(-2) = 4$. Cả ba dương, nên xác định dương.

</details>

**Bài tập 2.** Ma trận $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ có xác định dương không?

<details>
<summary>Đáp án</summary>

$D_1 = 1 > 0$ nhưng $D_2 = 1 - 4 = -3 < 0$: không xác định dương (thực ra không xác định, vì trị riêng là $3, -1, 1$).

</details>

**Bài tập 3.** Tính phân rã Cholesky của $\begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix}$ và dùng nó giải $Ax = (2, 7)$.

<details>
<summary>Đáp án</summary>

$L = \begin{bmatrix} 2 & 0 \\ 1 & 2 \end{bmatrix}$. $Ly = (2, 7)$ cho $y = (1, 3)$; $L^Tx = y$ cho $x_2 = \tfrac32$, $x_1 = \tfrac{1 - 3/2}{2} = -\tfrac14$. Kiểm tra: $4(-\tfrac14) + 2 \cdot \tfrac32 = 2$, $2(-\tfrac14) + 5 \cdot \tfrac32 = 7$.

</details>

**Bài tập 4.** Tìm mọi $a$ để $\begin{bmatrix} a & 1 & 1 \\ 1 & a & 1 \\ 1 & 1 & a \end{bmatrix}$ xác định dương.

<details>
<summary>Đáp án</summary>

$D_1 = a > 0$, $D_2 = a^2 - 1 > 0$, $D_3 = (a - 1)^2(a + 2) > 0$. Kết hợp: $a > 1$. (Cách khác: trị riêng $a + 2$, $a - 1$, $a - 1$.)

</details>

**Bài tập 5 (lập trình).** Sinh $10^5$ mẫu Gauss 2 chiều với $\mu = (1, -1)$, $\Sigma = \begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix}$ và kiểm tra trung bình, hiệp phương sai mẫu.

<details>
<summary>Đáp án</summary>

Với $L$ của Bài tập 3: `x = mu[:, None] + L @ z`, `z` là mảng chuẩn tắc cỡ $2 \times 10^5$. `x.mean(axis=1)` xấp xỉ $(1, -1)$ và `np.cov(x)` xấp xỉ $\Sigma$ (sai số cỡ $0{,}02$).

</details>

**Bài tập 6.** Dùng tiêu chuẩn Sylvester kiểm tra ma trận $A = \begin{bmatrix} 3 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 3 \end{bmatrix}$ có xác định dương không.

<details markdown="1">
<summary>Đáp án</summary>

Các định thức con chính đầu: $D_1 = 3 > 0$, $D_2 = 9 - 1 = 8 > 0$, $D_3 = 3 \cdot 8 - 1 \cdot 3 = 21 > 0$. Cả ba đều dương nên $A$ xác định dương.

</details>

**Bài tập 7.** Tính phân rã Cholesky $A = LL^T$ của $A = \begin{bmatrix} 9 & 6 & -3 \\ 6 & 5 & -4 \\ -3 & -4 & 14 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

- Cột 1: $l_{11} = \sqrt{9} = 3$, $l_{21} = 6/3 = 2$, $l_{31} = -3/3 = -1$.
- Cột 2: $l_{22} = \sqrt{5 - 2^2} = 1$, $l_{32} = (-4 - 2(-1))/1 = -2$.
- Cột 3: $l_{33} = \sqrt{14 - (-1)^2 - (-2)^2} = \sqrt{9} = 3$.
Vậy $L = \begin{bmatrix} 3 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -2 & 3 \end{bmatrix}$.

</details>

**Bài tập 8.** Dùng phân rã Cholesky ở Bài tập 7 để giải hệ phương trình $Ax = \begin{bmatrix} 18 \\ 12 \\ 3 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Giải $Ly = (18, 12, 3)^T$ bằng thế xuôi: $3y_1 = 18 \implies y_1 = 6$; $2(6) + y_2 = 12 \implies y_2 = 0$; $-6 - 2(0) + 3y_3 = 3 \implies y_3 = 3$.
Giải $L^T x = (6, 0, 3)^T$ bằng thế ngược: $3x_3 = 3 \implies x_3 = 1$; $x_2 - 2(1) = 0 \implies x_2 = 2$; $3x_1 + 2(2) - 1 = 6 \implies x_1 = 1$. Vậy $x = (1, 2, 1)^T$.

</details>

**Bài tập 9.** Dùng tiêu chuẩn Sylvester tìm tất cả giá trị thực của $a$ để ma trận $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & a & 1 \\ 0 & 1 & 1 \end{bmatrix}$ xác định dương.

<details markdown="1">
<summary>Đáp án</summary>

$D_1 = 1 > 0$; $D_2 = a - 4 > 0 \iff a > 4$; $D_3 = \det A = 1(a - 1) - 2(2) = a - 5 > 0 \iff a > 5$. Kết hợp lại: $a > 5$.

</details>

**Bài tập 10.** Cho một ví dụ ma trận đối xứng $2 \times 2$ có $D_1 \ge 0$ và $D_2 \ge 0$ (thậm chí $D_1 = D_2 = 0$), nhưng **không** nửa xác định dương. Giải thích vì sao tiêu chuẩn Sylvester đòi hỏi bất đẳng thức ngặt $> 0$.

<details markdown="1">
<summary>Đáp án</summary>

Xét $A = \begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$. Ta có $D_1 = 0 \ge 0$ và $D_2 = \det A = 0 \ge 0$, nhưng $e_2^T A e_2 = -1 < 0$ nên $A$ không nửa xác định dương. Khi $D_1 = 0$, ta không thể khử biến đầu theo phép chia Cholesky, nên các định thức con chính đầu không còn kiểm soát được dấu ở các góc dưới phải (cần kiểm tra *mọi* định thức con chính, không chỉ các con chính đầu).

</details>

**Bài tập 11 (nâng cao).** Cho $A = LL^T$ là phân rã Cholesky của ma trận đối xứng xác định dương $A$. Chứng minh $\det A = \prod_{i=1}^n l_{ii}^2$ và $\operatorname{tr} A = \sum_{i \ge j} l_{ij}^2$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $L$ tam giác dưới, $\det L = \prod_{i=1}^n l_{ii}$, nên $\det A = (\det L)(\det L^T) = \prod_{i=1}^n l_{ii}^2$. Mặt khác phần tử đường chéo thứ $i$ của $A = LL^T$ là $(LL^T)_{ii} = \sum_{j=1}^i l_{ij}^2$, suy ra $\operatorname{tr} A = \sum_{i=1}^n \sum_{j=1}^i l_{ij}^2 = \sum_{i \ge j} l_{ij}^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Sylvester: $A$ đối xứng xác định dương $\iff$ mọi định thức con chính đầu $D_k > 0$; không áp dụng trực tiếp cho nửa xác định.
- Cholesky: $A$ xác định dương $\iff A = LL^T$, $L$ tam giác dưới có đường chéo dương.
- Thuật toán Cholesky vừa phân rã vừa kiểm tra xác định dương; giải hệ với chi phí bằng nửa LU.
- Sinh mẫu Gauss: $x = \mu + Lz$ có hiệp phương sai $LL^T = \Sigma$.
</div>
