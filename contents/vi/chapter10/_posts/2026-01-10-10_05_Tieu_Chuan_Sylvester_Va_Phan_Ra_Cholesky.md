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

## 1. Bài toán mở đầu

Tìm trị riêng của ma trận $3 \times 3$ (chưa nói đến $1000 \times 1000$) chỉ để kiểm tra xem nó có xác định dương hay không là quá tốn công: ngay cả với cỡ $3 \times 3$, ta phải giải phương trình bậc ba. Xét ma trận

$$
A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}.
$$

**Câu hỏi:** Có cách nào kiểm tra $A$ xác định dương mà không cần tìm trị riêng—chỉ dùng các định thức nhỏ ở góc trên trái hoặc một lượt khử Gauss thuận—và đồng thời tách được $A = LL^T$ để giải hệ $Ax = b$ nhanh gấp đôi phép phân rã $LU$ không?

Câu trả lời là có: tiêu chuẩn Sylvester kiểm tra dấu qua $n$ định thức con chính đầu, còn phân rã Cholesky vừa là phép kiểm tra rẻ nhất trên máy tính vừa tạo ra nhân tử tam giác $L$ cực kỳ ổn định số.

## 2. Trực giác và Khám phá

### Cắt góc tăng dần và lấy căn của khử Gauss

Ý tưởng của tiêu chuẩn Sylvester rất tự nhiên: nếu $A$ xác định dương trên toàn không gian $\mathbb{R}^n$, thì khi ta "đóng băng" các toạ độ sau bằng $0$—tức chỉ xét trên $x_1$, rồi $(x_1, x_2)$, rồi $(x_1, x_2, x_3)$—dạng toàn phương thu gọn lên từng ma trận con góc trên trái $A_k$ vẫn phải xác định dương! Vì $\det A_k$ là tích các trị riêng dương của $A_k$, mọi $D_k = \det A_k$ đều phải dương.

Ngược lại, khi mọi $D_k > 0$, phép khử Gauss chạy thẳng một mạch không cần đổi hàng, tạo ra các phần tử trụ đều dương ($d_k = D_k/D_{k-1} > 0$) và cho phép tách $A = LDL^T$. Lấy căn bậc hai của $D$ rồi gộp vào $L$, ta thu được **phân rã Cholesky** $A = \tilde{L}\tilde{L}^T$—giống như "căn bậc hai tam giác" của một ma trận xác định dương.

### Tương tác: Tiêu chuẩn Sylvester và Cholesky

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=sylv" title="Minh hoạ: Tiêu chuẩn Sylvester và Cholesky" description="Kiểm tra định thức con chính và tính L với A = LLᵀ" height="640px" %}

### Video ngắn: Tiêu chuẩn Sylvester và phân rã Cholesky A = LLᵀ

{% include reel.html
   src="la-1005-sylvester-cholesky.mp4"
   caption="Kiểm tra xác định dương bằng các định thức con chính đầu D₁, D₂, D₃, cảnh báo bẫy nửa xác định, tính phân rã Cholesky theo từng cột nhanh gấp đôi LU và sinh mẫu Gauss nhiều chiều." %}

## 3. Định nghĩa và Kết quả chính

Gọi $A_k$ là ma trận con ở góc trên trái cỡ $k \times k$ của $A$, và $D_k = \det A_k$ là **định thức con chính đầu** thứ $k$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn Sylvester).** Ma trận đối xứng $A$ cỡ $n \times n$ xác định dương khi và chỉ khi $D_1 > 0, D_2 > 0, \dots, D_n > 0$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Chiều "chỉ nếu": với $x = (x_1, \dots, x_k, 0, \dots, 0)$, $x^TAx$ chính là dạng toàn phương của $A_k$, nên $A_k$ xác định dương, và $D_k$ là tích các trị riêng dương của $A_k$.

Chiều "nếu": khi mọi $D_k > 0$, khử Gauss không cần đổi hàng và các phần tử trụ là $d_1 = D_1$, $d_k = D_k/D_{k-1} > 0$ (vì phép khử không đổi các định thức con chính đầu). Khi đó $A = LDL^T$ với $L$ tam giác dưới có đường chéo bằng $1$ và $D = \operatorname{diag}(d_k)$, nên $x^TAx = \sum d_k(L^Tx)_k^2 > 0$ khi $x \neq 0$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Cảnh báo về nửa xác định và xác định âm.** Tiêu chuẩn tương tự **không** đúng cho nửa xác định dương: $\begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ có $D_1 = D_2 = 0$ nhưng không nửa xác định dương. Với nửa xác định, phải xét *mọi* định thức con chính (không chỉ các con đầu). Với xác định âm: $A$ xác định âm $\iff$ $(-1)^k D_k > 0$ với mọi $k$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Phân rã Cholesky).** Ma trận đối xứng $A$ xác định dương khi và chỉ khi $A = LL^T$ với $L$ tam giác dưới có đường chéo dương. Khi đó $L$ là duy nhất.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Từ chứng minh Định lý Sylvester: khi $A$ xác định dương, $A = L_0 D L_0^T$ với $L_0$ tam giác dưới đơn vị và $D = \operatorname{diag}(d_1, \dots, d_n)$ ($d_k > 0$). Đặt $L = L_0 D^{1/2}$ thì $L$ tam giác dưới có đường chéo $\sqrt{d_k} > 0$ và $LL^T = A$. Ngược lại, nếu $A = LL^T$ với đường chéo của $L$ dương thì $L$ khả nghịch và $x^TAx = \lVert L^Tx \rVert^2 > 0$ với mọi $x \neq 0$. Tính duy nhất suy ra trực tiếp từ việc các phần tử của $L$ được xác định tuần tự duy nhất theo từng cột.
</div>

Trong thực hành, tính trực tiếp từng cột của $L$ bằng cách so sánh phần tử của $A = LL^T$:

$$
\ell_{jj} = \sqrt{a_{jj} - \textstyle\sum_{k < j}\ell_{jk}^2}, \qquad \ell_{ij} = \frac{1}{\ell_{jj}}\Big(a_{ij} - \textstyle\sum_{k < j}\ell_{ik}\ell_{jk}\Big)\quad (i > j).
$$

Nếu một lúc nào đó biểu thức dưới căn không dương, ma trận không xác định dương: thuật toán Cholesky đồng thời là phép **kiểm tra** xác định dương rẻ nhất trên máy tính. Để giải $Ax = b$, ta giải $Ly = b$ (thế tiến) rồi $L^Tx = y$ (thế lùi) với chi phí khoảng $n^3/3$ phép tính—bằng một nửa phân rã $LU$—và ổn định số mà không cần đổi hàng.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tiêu chuẩn Sylvester).** Với $A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}$ ở bài toán mở đầu:

$$
D_1 = 4 > 0, \qquad D_2 = \det\begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix} = 20 - 4 = 16 > 0, \qquad D_3 = \det A = 64 > 0.
$$

Cả ba định thức con chính đầu đều dương, nên $A$ xác định dương.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân rã Cholesky).** Tính $A = LL^T$ cho ma trận $A$ ở Ví dụ 1 theo từng cột:

- Cột 1: $\ell_{11} = \sqrt4 = 2$, $\ell_{21} = 2/2 = 1$, $\ell_{31} = 2/2 = 1$;
- Cột 2: $\ell_{22} = \sqrt{5 - 1} = 2$, $\ell_{32} = (3 - 1 \cdot 1)/2 = 1$;
- Cột 3: $\ell_{33} = \sqrt{6 - 1 - 1} = 2$.

$$
L = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{bmatrix}, \qquad LL^T = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}.
$$

Để ý $D_3 = (\det L)^2 = 8^2 = 64$, khớp hoàn toàn với Ví dụ 1.
</div>

## 5. Ứng dụng

Muốn sinh vector ngẫu nhiên $x \in \mathbb{R}^n$ có phân phối chuẩn nhiều chiều với trung bình $\mu$ và ma trận hiệp phương sai $\Sigma$ (xác định dương) cho trước, máy tính dễ dàng sinh $z$ gồm $n$ biến chuẩn tắc độc lập, $\operatorname{Cov}(z) = I$. Với phân rã Cholesky $\Sigma = LL^T$, đặt

$$
x = \mu + Lz \implies \operatorname{Cov}(x) = L\operatorname{Cov}(z)L^T = LL^T = \Sigma.
$$

Đây là cách `numpy.random.multivariate_normal` và các thư viện mô phỏng Monte Carlo (tài chính định lượng, quá trình Gauss) hoạt động:

```python
import numpy as np
Sigma = np.array([[4., 2., 2.], [2., 5., 3.], [2., 3., 6.]])
L = np.linalg.cholesky(Sigma)          # tam giác dưới
z = np.random.default_rng(0).standard_normal((3, 100_000))
x = L @ z
print(np.cov(x).round(1))              # xấp xỉ Sigma
```

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Dùng tiêu chuẩn Sylvester để xác định điều kiện của tham số $m$ sao cho ma trận $A = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 5 & m \\ 0 & m & 4 \end{bmatrix}$ xác định dương.
2. Tính phân rã Cholesky $A = LL^T$ của $A = \begin{bmatrix} 16 & 4 & -8 \\ 4 & 5 & 2 \\ -8 & 2 & 14 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $D_1 = 2 > 0$, $D_2 = 10 - 4 = 6 > 0$, $D_3 = \det A = 2(20 - m^2) - 2(8) = 24 - 2m^2 > 0 \iff m^2 < 12 \iff \lvert m \rvert < 2\sqrt{3}$.
2. Cột 1: $\ell_{11} = 4, \ell_{21} = 1, \ell_{31} = -2$. Cột 2: $\ell_{22} = \sqrt{5 - 1} = 2, \ell_{32} = (2 - 1(-2))/2 = 2$. Cột 3: $\ell_{33} = \sqrt{14 - 4 - 4} = \sqrt{6}$. Vậy $L = \begin{bmatrix} 4 & 0 & 0 \\ 1 & 2 & 0 \\ -2 & 2 & \sqrt{6} \end{bmatrix}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Khi chạy thuật toán Cholesky trên một ma trận đối xứng $A$, tại bước $j$ ta gặp biểu thức dưới căn $\ell_{jj} = \sqrt{a_{jj} - \sum_{k < j} \ell_{jk}^2}$ có giá trị $\le 0$. Điều này chứng tỏ điều gì về ma trận $A$ và các định thức con chính đầu của nó?
4. Tại sao tiêu chuẩn Sylvester đòi hỏi $D_1 > 0, \dots, D_n > 0$ không thể dùng ngay bằng cách đổi $> 0$ thành $\ge 0$ để kiểm tra nửa xác định dương?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Nếu tại bước $j$ biểu thức dưới căn $\le 0$, thì định thức con chính đầu $D_j \le 0$ (vì $D_j = \ell_{11}^2 \cdots \ell_{jj}^2$), chứng tỏ $A$ **không xác định dương**.
4. Nếu một định thức con chính đầu bằng $0$ (chẳng hạn $D_1 = a_{11} = 0$), phép chia Cholesky dừng lại và các biến còn lại có thể mang dấu âm ở góc dưới phải mà $D_1, \dots, D_n \ge 0$ không phát hiện được (như $\operatorname{diag}(0, -1)$ có $D_1 = D_2 = 0$). Để kiểm tra nửa xác định dương phải kiểm tra *tất cả* $\binom{n}{1} + \dots + \binom{n}{n} = 2^n - 1$ định thức con chính.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng nếu $A = LL^T$ là phân rã Cholesky của $A$ xác định dương, thì số điều kiện của $A$ theo chuẩn phổ thoả mãn $\kappa_2(A) = \kappa_2(L)^2$ (tức chuẩn 2 của $L$ bằng $\sqrt{\lambda_{\max}(A)}$).
6. Dùng tiêu chuẩn Sylvester để chứng minh tiêu chuẩn xác định âm: ma trận đối xứng $A$ xác định âm khi và chỉ khi $(-1)^k D_k > 0$ với mọi $k = 1, \dots, n$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Với mọi $x \neq 0$, $\lVert L^T x \rVert^2 = x^T L L^T x = x^T A x$. Do đó $\max_{\lVert x \rVert = 1} \lVert L^T x \rVert^2 = \lambda_{\max}(A)$ và $\min_{\lVert x \rVert = 1} \lVert L^T x \rVert^2 = \lambda_{\min}(A)$. Suy ra $\lVert L \rVert_2 = \lVert L^T \rVert_2 = \sqrt{\lambda_{\max}(A)}$ và $\lVert L^{-1} \rVert_2 = 1/\sqrt{\lambda_{\min}(A)}$, nên $\kappa_2(A) = \frac{\lambda_{\max}(A)}{\lambda_{\min}(A)} = \left(\lVert L \rVert_2 \lVert L^{-1} \rVert_2\right)^2 = \kappa_2(L)^2$.
6. $A$ xác định âm $\iff -A$ xác định dương. Định thức con chính đầu cấp $k$ của $-A$ là $\det(-A_k) = (-1)^k \det(A_k) = (-1)^k D_k$. Áp dụng Định lý 1 cho $-A$ cho ngay điều kiện $(-1)^k D_k > 0$ với mọi $k$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. So sánh ba phương pháp kiểm tra tính xác định dương của một ma trận đối xứng lớn $A$ cỡ $1000 \times 1000$: (a) tính tất cả trị riêng, (b) tính tất cả $1000$ định thức con chính đầu $D_1, \dots, D_{1000}$, (c) chạy thuật toán Cholesky. Phương pháp nào nhanh nhất và ổn định nhất trong thực hành tính toán khoa học?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

**(c) Thuật toán Cholesky** là tốt nhất và được dùng mặc định trong thực hành (`np.linalg.cholesky`): nó chỉ tốn $\approx \frac{1}{3}n^3$ phép toán (dừng ngay khi gặp số $\le 0$ dưới căn), ổn định số và không bị tràn số (overflow/underflow). Ngược lại, (a) tính toàn bộ trị riêng tốn nhiều phép lặp hơn ($\mathcal{O}(n^3)$ với hằng số lớn hơn nhiều), còn (b) tính $1000$ định thức trực tiếp rất chậm nếu không tái sử dụng phép khử và định thức $D_k = \prod_{i=1}^k d_i$ dễ bị tràn số mũ dấu phẩy động.

</details>

### Bậc 5: Khám phá mở rộng

8. Trong phân rã $A = LL^T$, ma trận $A$ đối xứng xác định dương luôn có một **căn bậc hai đối xứng** $S = A^{1/2}$ (Bài 10-02) và một **nhân tử Cholesky tam giác dưới** $L$ ($L L^T = A$). Hãy so sánh hai phép phân rã này khi dùng để sinh mẫu Gauss $x = \mu + M z$ (với $M = L$ hoặc $M = A^{1/2}$): cả hai có cho cùng phân phối xác suất của $x$ không, và mỗi lựa chọn có ưu điểm gì riêng?

**Luyện tập thêm.**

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
