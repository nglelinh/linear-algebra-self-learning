---
layout: post
title: "Ma trận xác định dương"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Ma trận đối xứng xác định dương khi xᵀAx > 0 với mọi x ≠ 0, tương đương mọi trị riêng dương; phân loại xác định dương, nửa xác định, không xác định."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa ma trận (dạng toàn phương) xác định dương, nửa xác định dương, xác định âm, không xác định;
- kiểm tra tính xác định dương bằng trị riêng;
- chứng minh $A^TA$ luôn nửa xác định dương, và xác định dương khi các cột của $A$ độc lập.

</div>

## Ví dụ mở đầu

Hàm $f(x, y) = 2x^2 - 2xy + 2y^2$ có điểm dừng tại $(0, 0)$. Đó là cực tiểu, cực đại hay điểm yên ngựa? Với một biến, ta xét dấu của $f''$. Với nhiều biến, câu hỏi trở thành: dạng toàn phương $x^TAx$ có **luôn dương** khi $x \neq 0$ không? Ở đây $A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Ma trận đối xứng $A$ (hoặc dạng toàn phương $q(x) = x^TAx$) là

- **xác định dương** nếu $x^TAx > 0$ với mọi $x \neq 0$;
- **nửa xác định dương** nếu $x^TAx \ge 0$ với mọi $x$;
- **xác định âm** (tương ứng **nửa xác định âm**) nếu $-A$ xác định dương (tương ứng nửa xác định dương);
- **không xác định** nếu $x^TAx$ nhận cả giá trị dương lẫn âm.
</div>

## Kiểm tra bằng trị riêng

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Ma trận đối xứng $A$ xác định dương khi và chỉ khi mọi trị riêng của $A$ dương; nửa xác định dương khi và chỉ khi mọi trị riêng không âm; không xác định khi và chỉ khi có trị riêng dương và trị riêng âm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định lý trục chính (Bài 10-03), với $y = Q^Tx$: $x^TAx = \sum\lambda_iy_i^2$, và $x \neq 0 \iff y \neq 0$. Nếu mọi $\lambda_i > 0$ thì tổng dương khi $y \neq 0$. Ngược lại, chọn $x = q_i$ (tức $y = e_i$) được $q_i^TAq_i = \lambda_i$, nên $A$ xác định dương buộc $\lambda_i > 0$. Các trường hợp còn lại tương tự.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** $A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ có trị riêng $1$ và $3$: xác định dương, nên $(0, 0)$ là cực tiểu chặt của $f$. Cách khác, bằng phương pháp bù bình phương: $2x^2 - 2xy + 2y^2 = 2\big(x - \tfrac{y}{2}\big)^2 + \tfrac32y^2 > 0$ khi $(x, y) \neq 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ có trị riêng $3$ và $-1$: không xác định (chẳng hạn $q(1, -1) = -2 < 0 < q(1, 1) = 6$). $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ có trị riêng $2$ và $0$: nửa xác định dương, vì $q = (x + y)^2 \ge 0$ nhưng $q(1, -1) = 0$.
</div>

Với ma trận $2 \times 2$, dùng $\operatorname{tr} A = \lambda_1 + \lambda_2$ và $\det A = \lambda_1\lambda_2$: $A$ xác định dương khi và chỉ khi $\det A > 0$ và $a_{11} > 0$ (hai điều kiện này buộc cả hai trị riêng cùng dấu và tổng dương, vì $\operatorname{tr}A > 0$ khi $a_{11} > 0$ và $a_{11}a_{22} > b^2 \ge 0$).

## Ma trận Gram $A^TA$

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Với mọi ma trận $A$ cỡ $m \times n$, $A^TA$ là nửa xác định dương. Nó xác định dương khi và chỉ khi các cột của $A$ độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $x^TA^TAx = (Ax)^T(Ax) = \lVert Ax \rVert^2 \ge 0$. Đẳng thức xảy ra khi và chỉ khi $Ax = 0$. Nếu các cột độc lập, $Ax = 0$ chỉ khi $x = 0$, nên $A^TA$ xác định dương; ngược lại, một $x \neq 0$ với $Ax = 0$ cho $x^TA^TAx = 0$.
</div>

Định lý này giải thích tại sao phương trình chuẩn $A^TA\hat x = A^Tb$ (Bài 08-02) có nghiệm duy nhất khi các cột của $A$ độc lập: $A^TA$ xác định dương nên khả nghịch. Ngược lại, mọi ma trận xác định dương đều có dạng $R^TR$ (Bài 10-05, phân rã Cholesky).

## Ứng dụng: kiểm tra cực trị bằng Hessian

Tại điểm dừng $x^\ast$ ($\nabla f(x^\ast) = 0$) của hàm trơn $f$, gọi $H$ là ma trận Hessian:

- $H$ xác định dương $\Rightarrow$ cực tiểu chặt; $H$ xác định âm $\Rightarrow$ cực đại chặt;
- $H$ không xác định $\Rightarrow$ điểm yên ngựa;
- $H$ chỉ nửa xác định: chưa kết luận được.

Trong tối ưu, một hàm có Hessian xác định dương ở mọi nơi là **lồi chặt**, và có tối đa một cực tiểu; đây là nền tảng của khoá Tối ưu (Chương 02–03). Trong xác suất, ma trận hiệp phương sai $\operatorname{Cov}(X) = \mathbb{E}[(X - \mu)(X - \mu)^T]$ luôn nửa xác định dương, vì $v^T\operatorname{Cov}(X)v = \operatorname{Var}(v^TX) \ge 0$.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=def&preset=saddle" title="Minh hoạ: Phân loại dạng toàn phương" description="Bát, yên ngựa hay máng: xem dấu của trị riêng và mặt 3D" height="900px" %}

## Bài tập

**Bài tập 1.** Xét dấu dạng toàn phương $q = 2x^2 + 2xy + 2y^2$ bằng hai cách: trị riêng và bù bình phương.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, trị riêng $3$ và $1$: xác định dương. Bù bình phương: $q = 2\big(x + \tfrac{y}{2}\big)^2 + \tfrac32y^2 > 0$ khi $(x, y) \neq 0$.

</details>

**Bài tập 2.** Với giá trị nào của $k$ thì $\begin{bmatrix} 1 & k \\ k & 4 \end{bmatrix}$ xác định dương?

<details>
<summary>Đáp án</summary>

$a_{11} = 1 > 0$ và $\det = 4 - k^2 > 0$, tức $\lvert k \rvert < 2$.

</details>

**Bài tập 3.** Chứng minh: nếu $A$ xác định dương thì $A$ khả nghịch và $A^{-1}$ cũng xác định dương.

<details>
<summary>Đáp án</summary>

Mọi trị riêng $\lambda_i > 0$, nên $\det A = \prod\lambda_i > 0$ và $A$ khả nghịch. $A^{-1}$ đối xứng với trị riêng $1/\lambda_i > 0$, nên xác định dương.

</details>

**Bài tập 4.** Phân loại điểm dừng $(0, 0)$ của $f(x, y) = x^2 + 6xy + y^2$.

<details>
<summary>Đáp án</summary>

$f = x^TAx$ với $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$, trị riêng $4$ và $-2$: không xác định, $(0, 0)$ là điểm yên ngựa.

</details>

**Bài tập 5.** Chứng minh: nếu $A$ và $B$ xác định dương thì $A + B$ cũng vậy. Tích $AB$ có nhất thiết đối xứng không?

<details>
<summary>Đáp án</summary>

$x^T(A + B)x = x^TAx + x^TBx > 0$ khi $x \neq 0$. $AB$ không nhất thiết đối xứng: với $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $AB = \begin{bmatrix} 2 & 2 \\ 1 & 2 \end{bmatrix}$.

</details>

**Bài tập 6.** Xét tính xác định dấu của dạng toàn phương $q(x, y) = 3x^2 - 4xy + 2y^2$ bằng cả hai cách: trị riêng và bù bình phương.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận $A = \begin{bmatrix} 3 & -2 \\ -2 & 2 \end{bmatrix}$ có $a_{11} = 3 > 0$ và $\det A = 6 - 4 = 2 > 0$, nên cả hai trị riêng đều dương ($\frac{5 \pm \sqrt{17}}{2} > 0$): xác định dương. Bù bình phương:
$$q(x, y) = 3\left(x - \frac{2}{3}y\right)^2 + \frac{2}{3}y^2 > 0 \quad \forall (x, y) \ne (0, 0).$$

</details>

**Bài tập 7.** Với những giá trị thực nào của $k$ thì ma trận $A = \begin{bmatrix} 2 & k & 0 \\ k & 2 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ là: (a) xác định dương; (b) nửa xác định dương nhưng không xác định dương; (c) không xác định?

<details markdown="1">
<summary>Đáp án</summary>

Các trị riêng của $A$ là $5$, $2 + k$ và $2 - k$.
- (a) Xác định dương $\iff 2 + k > 0$ và $2 - k > 0 \iff \lvert k \rvert < 2$.
- (b) Nửa xác định dương (có trị riêng $0$, không âm) $\iff k = \pm 2$.
- (c) Không xác định $\iff \lvert k \rvert > 2$.

</details>

**Bài tập 8.** Ma trận $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ có xác định dương hay nửa xác định dương không? Tìm một vectơ $x \ne 0$ sao cho $x^T A x = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} A = 5$, $\det A = 0$, nên trị riêng là $5$ và $0$: $A$ nửa xác định dương (không xác định dương). Vì $q(x_1, x_2) = (x_1 + 2x_2)^2$, chọn $x = (2, -1) \ne 0$ ta có $x^T A x = 0$.

</details>

**Bài tập 9.** Chứng minh rằng nếu $A$ đối xứng xác định dương thì mọi phần tử trên đường chéo chính $a_{ii} > 0$. Cho một ví dụ cho thấy điều ngược lại không đúng.

<details markdown="1">
<summary>Đáp án</summary>

Với vectơ cơ sở chuẩn $e_i \ne 0$, ta có $a_{ii} = e_i^T A e_i > 0$. Điều ngược lại sai: chẳng hạn $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$ có $a_{11} = a_{22} = 1 > 0$, nhưng $\det A = -8 < 0$ nên có trị riêng $-2 < 0$ (không xác định).

</details>

**Bài tập 10.** Phân loại điểm dừng $(0, 0, 0)$ của hàm $f(x, y, z) = x^2 + 2y^2 + 3z^2 + 2xy + 2yz$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $f(x, y, z) = (x + y)^2 + (y + z)^2 + 2z^2 > 0$ với mọi $(x, y, z) \ne (0, 0, 0)$. (Cách khác: ma trận $A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 3 \end{bmatrix}$ có các định thức con chính đầu $1, 1, 2 > 0$.) Do đó $(0, 0, 0)$ là điểm cực tiểu chặt.

</details>

**Bài tập 11 (nâng cao).** Cho ma trận $B$ cỡ $m \times n$ bất kỳ. Chứng minh $B^T B$ luôn nửa xác định dương, và $B^T B$ xác định dương khi và chỉ khi $\operatorname{rank}(B) = n$.

<details markdown="1">
<summary>Đáp án</summary>

$B^T B$ đối xứng và với mọi $x \in \mathbb{R}^n$, $x^T(B^T B)x = (Bx)^T(Bx) = \|Bx\|^2 \ge 0$, nên $B^T B$ nửa xác định dương. Dấu bằng xảy ra $\iff Bx = 0$. Vậy $x^T(B^T B)x > 0$ với mọi $x \ne 0 \iff \operatorname{Null}(B) = \{0\} \iff \operatorname{rank}(B) = n$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Xác định dương: $x^TAx > 0$ với mọi $x \neq 0$ $\iff$ mọi trị riêng dương.
- Nửa xác định dương: mọi trị riêng $\ge 0$; không xác định: có trị riêng trái dấu.
- $2 \times 2$: xác định dương $\iff a_{11} > 0$ và $\det A > 0$.
- $A^TA$ nửa xác định dương, xác định dương khi các cột của $A$ độc lập.
- Hessian xác định dương tại điểm dừng $\Rightarrow$ cực tiểu chặt.
</div>
