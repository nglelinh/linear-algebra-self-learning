---
layout: post
title: "Thương Rayleigh và cực trị có ràng buộc"
chapter: '10'
order: 6
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Trên mặt cầu đơn vị, dạng toàn phương xᵀAx đạt cực đại bằng trị riêng lớn nhất và cực tiểu bằng trị riêng nhỏ nhất, tại các vectơ riêng tương ứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa thương Rayleigh $R(x) = \dfrac{x^TAx}{x^Tx}$ và chứng minh $\lambda_{\min} \le R(x) \le \lambda_{\max}$;
- tìm cực đại, cực tiểu của $x^TAx$ trên $\lVert x \rVert = 1$ và điểm đạt cực trị;
- mở rộng cho ràng buộc trực giao: trị riêng thứ hai là cực đại trên phần bù trực giao của vectơ riêng thứ nhất.

</div>

## Ví dụ mở đầu

Trong các vectơ đơn vị $(x, y)$, vectơ nào làm $q = 5x^2 + 4xy + 2y^2$ lớn nhất? Hình học: trên đường tròn đơn vị, tìm điểm mà mặt $z = q(x, y)$ cao nhất. Bài 10-03 cho biết $q = 6y_1^2 + y_2^2$ trong hệ trục chính. Trên đường tròn đơn vị $y_1^2 + y_2^2 = 1$, nên $q = 1 + 5y_1^2$, lớn nhất bằng $6$ khi $y_1 = \pm1$, tức $x = \pm\tfrac{1}{\sqrt5}(2, 1)$, và nhỏ nhất bằng $1$ tại $\pm\tfrac{1}{\sqrt5}(1, -2)$. Cực trị đúng bằng các trị riêng.

## Thương Rayleigh

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với $A$ đối xứng và $x \neq 0$, **thương Rayleigh** là $R(x) = \dfrac{x^TAx}{x^Tx}$.
</div>

$R(cx) = R(x)$ với mọi $c \neq 0$, nên chỉ cần xét $x$ đơn vị; khi đó $R(x) = x^TAx$. Nếu $Ax = \lambda x$ thì $R(x) = \lambda$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Rayleigh).** Cho $A$ đối xứng với trị riêng $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ và cơ sở trực chuẩn vectơ riêng $q_1, \dots, q_n$. Khi đó

$$
\lambda_n \le R(x) \le \lambda_1 \quad\text{với mọi } x \neq 0,
$$

$\max_{\lVert x \rVert = 1} x^TAx = \lambda_1$ đạt tại $x = q_1$, và $\min_{\lVert x \rVert = 1} x^TAx = \lambda_n$ đạt tại $x = q_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $\lVert x \rVert = 1$, đặt $y = Q^Tx$, ta có $\lVert y \rVert = 1$ và $x^TAx = \sum\lambda_iy_i^2$. Vì $\sum y_i^2 = 1$, tổng này là trung bình có trọng số không âm của các $\lambda_i$, nên nằm giữa $\lambda_n$ và $\lambda_1$. Giá trị $\lambda_1$ đạt khi $y = e_1$, tức $x = q_1$; tương tự cho $\lambda_n$.
</div>

**Nhìn từ phương pháp nhân tử Lagrange.** Cực trị của $x^TAx$ với ràng buộc $x^Tx = 1$ thoả $\nabla(x^TAx) = \mu\nabla(x^Tx)$, tức $2Ax = 2\mu x$: điểm dừng chính là vectơ riêng, và giá trị tại đó là $x^TAx = \mu$. Trị riêng lớn nhất cho cực đại.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cực trị với ràng buộc trực giao).** Với các ký hiệu trên,

$$
\lambda_2 = \max\{x^TAx : \lVert x \rVert = 1,\ x \perp q_1\},
$$

đạt tại $x = q_2$. Tổng quát, $\lambda_k$ là cực đại của $x^TAx$ trên các vectơ đơn vị trực giao với $q_1, \dots, q_{k-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $x \perp q_1$ thì $y_1 = q_1^Tx = 0$, nên $x^TAx = \sum_{i \ge 2}\lambda_iy_i^2 \le \lambda_2$, đạt tại $y = e_2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm cực đại, cực tiểu của $q = 2(x^2 + y^2 + z^2 + xy + yz + zx)$ trên mặt cầu đơn vị. Ma trận là $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ với trị riêng $4, 1, 1$ (Bài 10-01). Cực đại $4$ tại $\pm\tfrac{1}{\sqrt3}(1, 1, 1)$; cực tiểu $1$ tại mọi vectơ đơn vị trong mặt phẳng $x + y + z = 0$.
</div>

## Ứng dụng: hướng có phương sai lớn nhất

Cho dữ liệu đã trừ trung bình với ma trận hiệp phương sai $C$. Chiếu mọi điểm lên hướng đơn vị $u$; phương sai của các hình chiếu là $u^TCu$. Hướng giữ được nhiều "thông tin" nhất (phương sai lớn nhất) là nghiệm của bài toán $\max_{\lVert u \rVert = 1} u^TCu$: theo Định lý 1, đó là vectơ riêng ứng với trị riêng lớn nhất của $C$. Theo Định lý 2, hướng tốt thứ hai (trực giao với hướng thứ nhất) là vectơ riêng thứ hai. Đó chính là **thành phần chính** của PCA (Chương 11).

Thương Rayleigh còn là công cụ ước lượng trị riêng: nếu $x$ gần một vectơ riêng với sai số $\varepsilon$ thì $R(x)$ gần trị riêng với sai số chỉ cỡ $\varepsilon^2$. Phép lặp luỹ thừa kết hợp thương Rayleigh hội tụ rất nhanh.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=ray" title="Minh hoạ: Thương Rayleigh trên đường tròn đơn vị" description="Kéo x trên đường tròn, xem R(x) nằm giữa hai trị riêng" height="640px" %}

## Bài tập

**Bài tập 1.** Tìm $\max x^TAx$ và $\min x^TAx$ với $\lVert x \rVert = 1$, $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, và các điểm đạt cực trị.

<details>
<summary>Đáp án</summary>

Trị riêng $4$ (hướng $(1, 1)$) và $2$ (hướng $(1, -1)$). Cực đại $4$ tại $\pm\tfrac{1}{\sqrt2}(1, 1)$, cực tiểu $2$ tại $\pm\tfrac{1}{\sqrt2}(1, -1)$.

</details>

**Bài tập 2.** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, tính $R(x)$ tại $x = (1, 0)$ và $x = (1; 0{,}9)$. So sánh với trị riêng lớn nhất.

<details>
<summary>Đáp án</summary>

$R(1, 0) = 2$. Với $x = (1; 0{,}9)$: $x^TAx = 2 + 1{,}8 + 1{,}62 = 5{,}42$, $x^Tx = 1{,}81$, $R \approx 2{,}9945$. Trị riêng lớn nhất là $3$; $x$ đã gần $(1, 1)$ nên $R$ rất gần $3$.

</details>

**Bài tập 3.** Chứng minh: với $A$ đối xứng, $\lambda_{\max} \ge a_{ii} \ge \lambda_{\min}$ với mọi $i$.

<details>
<summary>Đáp án</summary>

$a_{ii} = e_i^TAe_i = R(e_i)$, nằm giữa $\lambda_{\min}$ và $\lambda_{\max}$ theo Định lý 1.

</details>

**Bài tập 4.** Chứng minh: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sqrt{\lambda_{\max}(A^TA)}$ với mọi ma trận $A$.

<details>
<summary>Đáp án</summary>

$\lVert Ax \rVert^2 = x^T(A^TA)x$, với $A^TA$ đối xứng nửa xác định dương. Theo Định lý 1, cực đại trên $\lVert x \rVert = 1$ là $\lambda_{\max}(A^TA)$; lấy căn. Số này là giá trị kỳ dị lớn nhất của $A$ (Chương 11).

</details>

## Bài tập tổng hợp Chương 10 (10 bài)

1. Chéo hóa trực giao $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ dưới dạng $Q \Lambda Q^T$.
2. Chéo hóa trực giao $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$.
3. Viết ma trận đối xứng $A$ của dạng toàn phương $q(x, y) = 3x^2 - 4xy + 5y^2$.
4. Đưa đường cong $5x^2 + 4xy + 5y^2 = 9$ về dạng chính tắc và nhận dạng hình học.
5. Dùng tiêu chuẩn Sylvester kiểm tra tính xác định dương của $A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$.
6. Tìm $c$ để $A = \begin{pmatrix} 1 & 2 \\ 2 & c \end{pmatrix}$ xác định dương.
7. Tìm phân rã Cholesky $A = L L^T$ cho $A = \begin{pmatrix} 4 & 2 \\ 2 & 10 \end{pmatrix}$.
8. Tìm giá trị lớn nhất và nhỏ nhất của thương số Rayleigh $R(x) = \dfrac{x^T A x}{x^T x}$ với $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$.
9. Chứng minh với mọi ma trận đối xứng thực $A$, hai vectơ riêng ứng với hai trị riêng phân biệt luôn trực giao.
10. Chứng minh nếu $A$ xác định dương thì mọi trị riêng của $A$ đều dương và $A$ khả nghịch.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 10)</summary>

1. $\Lambda = \text{diag}(3, 1)$, $Q = \tfrac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
2. $\Lambda = \text{diag}(5, 0)$, $Q = \tfrac{1}{\sqrt{5}}\begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$.
3. $A = \begin{pmatrix} 3 & -2 \\ -2 & 5 \end{pmatrix}$.
4. Trị riêng $7, 3 \implies 7u^2 + 3v^2 = 9$ (hình elip).
5. Định thức con chính: $\Delta_1 = 2 > 0, \Delta_2 = 3 > 0, \Delta_3 = 4 > 0$: xác định dương.
6. $c > 4$.
7. $L = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$.
8. $\min = \lambda_{\min} = 2$, $\max = \lambda_{\max} = 4$.
9. $\lambda_1 (v_1\cdot v_2) = (Av_1)\cdot v_2 = v_1\cdot(Av_2) = \lambda_2(v_1\cdot v_2)$.
10. $v^T A v = \lambda \lVert v\rVert^2 > 0 \implies \lambda > 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Thương Rayleigh $R(x) = x^TAx / x^Tx$ thoả $\lambda_{\min} \le R(x) \le \lambda_{\max}$.
- Trên mặt cầu đơn vị: cực đại $\lambda_{\max}$ tại vectơ riêng $q_1$, cực tiểu $\lambda_{\min}$ tại $q_n$; điểm dừng (Lagrange) là các vectơ riêng.
- $\lambda_k$ là cực đại trên các vectơ đơn vị trực giao với $q_1, \dots, q_{k-1}$.
- Ứng dụng: hướng phương sai lớn nhất (PCA), ước lượng trị riêng.
</div>
