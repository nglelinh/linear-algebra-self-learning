---
layout: post
title: "Dạng toàn phương và đường mức"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Viết dạng toàn phương q(x) = xᵀAx bằng ma trận đối xứng; xoay về trục chính để khử số hạng chéo và nhận biết đường mức là elip hay hyperbol."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một dạng toàn phương dưới dạng $q(x) = x^TAx$ với $A$ đối xứng;
- dùng phép đổi biến $x = Qy$ (định lý trục chính) để đưa $q$ về dạng chính tắc $\sum\lambda_iy_i^2$;
- nhận biết đường mức $q(x) = 1$ là elip, hyperbol hay suy biến, và tìm trục, nửa trục của nó.

</div>

## Ví dụ mở đầu

Đường cong $5x^2 + 4xy + 2y^2 = 1$ là gì? Không có số hạng $xy$ thì dễ: $5x^2 + 2y^2 = 1$ là elip có trục nằm trên các trục toạ độ. Số hạng chéo $4xy$ làm elip bị **xoay**. Bài này chỉ ra rằng các trục của elip là vectơ riêng của một ma trận đối xứng, và chiều dài nửa trục đọc được từ trị riêng.

## Dạng toàn phương

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **dạng toàn phương** trên $\mathbb{R}^n$ là hàm $q(x) = x^TAx = \sum_{i,j}a_{ij}x_ix_j$, với $A$ là ma trận đối xứng $n \times n$ (gọi là ma trận của $q$).
</div>

Với $n = 2$: $q(x, y) = ax^2 + 2bxy + cy^2$ ứng với $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$. Chú ý hệ số của $xy$ được **chia đôi** cho hai vị trí ngoài đường chéo. Ví dụ mở đầu: $5x^2 + 4xy + 2y^2$ có $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

Mọi ma trận vuông $M$ cho một dạng toàn phương $x^TMx$, nhưng $x^TMx = x^T\tfrac{M + M^T}{2}x$, nên luôn có thể giả sử ma trận đối xứng; khi đó nó là duy nhất.

## Định lý trục chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Trục chính).** Cho $A = Q\Lambda Q^T$ là chéo hoá trực giao của $A$ đối xứng. Với phép đổi biến $x = Qy$ (tức $y = Q^Tx$),

$$
q(x) = x^TAx = y^T\Lambda y = \lambda_1y_1^2 + \dots + \lambda_ny_n^2.
$$

Các cột $q_1, \dots, q_n$ của $Q$ gọi là các **trục chính** của $q$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $x^TAx = (Qy)^TQ\Lambda Q^T(Qy) = y^T(Q^TQ)\Lambda(Q^TQ)y = y^T\Lambda y$.
</div>

Vì $Q$ trực giao, $y = Q^Tx$ chỉ là một phép **xoay** (có thể kèm phản xạ) của hệ trục: hình dạng đường mức không đổi, chỉ là ta nhìn nó trong hệ trục mới.

## Nhận biết đường mức với $n = 2$

Trong toạ độ $y$, đường mức $q = 1$ là $\lambda_1y_1^2 + \lambda_2y_2^2 = 1$:

- $\lambda_1, \lambda_2 > 0$: **elip** với nửa trục $1/\sqrt{\lambda_1}$ theo hướng $q_1$ và $1/\sqrt{\lambda_2}$ theo hướng $q_2$. Trị riêng lớn ứng với trục ngắn.
- $\lambda_1 > 0 > \lambda_2$: **hyperbol**, cắt trục $q_1$ tại $\pm 1/\sqrt{\lambda_1}$.
- $\lambda_1 > 0 = \lambda_2$: **cặp đường thẳng song song** $y_1 = \pm1/\sqrt{\lambda_1}$.
- $\lambda_1, \lambda_2 \le 0$: tập rỗng.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ có $\lambda_1 = 6$ với $q_1 = \tfrac{1}{\sqrt5}(2, 1)$ và $\lambda_2 = 1$ với $q_2 = \tfrac{1}{\sqrt5}(1, -2)$ (Bài tập 1, Bài 10-01). Vậy $5x^2 + 4xy + 2y^2 = 6y_1^2 + y_2^2$, và đường $q = 1$ là elip với nửa trục ngắn $1/\sqrt6 \approx 0{,}41$ theo hướng $(2, 1)$, nửa trục dài $1$ theo hướng $(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $x^2 + 4xy - 2y^2 = 1$: $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$ có trị riêng $2$ (hướng $(2, 1)$) và $-3$ (hướng $(1, -2)$) (Ví dụ 1, Bài 10-01). Dạng chính tắc $2y_1^2 - 3y_2^2 = 1$: hyperbol, đỉnh tại $y_1 = \pm 1/\sqrt2$ trên trục $(2, 1)$.
</div>

Bức tranh 3D: mặt $z = q(x)$ là một cái **bát** (paraboloid elliptic) khi hai trị riêng dương, và một **yên ngựa** (paraboloid hyperbolic) khi chúng trái dấu. Đường mức là các lát cắt ngang của mặt này.

## Ứng dụng: xấp xỉ bậc hai và hàm mất mát

Gần điểm cực tiểu $x^\ast$ của hàm trơn $f$, khai triển Taylor bậc hai cho $f(x) \approx f(x^\ast) + \tfrac12(x - x^\ast)^TH(x - x^\ast)$, với $H$ là ma trận Hessian (đối xứng). Vì vậy đường mức của hàm mất mát gần cực tiểu là các elip, trục chính là vectơ riêng của $H$. Khi $\lambda_{\max}/\lambda_{\min}$ lớn, elip rất dẹt, và gradient descent đi zig-zag dọc thung lũng hẹp; đây là lý do các phương pháp tiền điều kiện và Adam cố "làm tròn" các elip này.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=level" title="Minh hoạ: Dạng toàn phương và đường mức" description="Kéo a, b, c để xem đường mức và trục chính" height="640px" %}

### Video ngắn: Elip, hyperbol và hướng chính của dạng toàn phương

{% include reel.html src="quadratic-form-ellipse.mp4" caption="5x² + 2y² = 1 là elip trên các trục; thêm 4xy làm elip xoay nghiêng. Trục của elip là vectơ riêng của A = [5 2; 2 2]: trị riêng 6 (hướng (2; 1), nửa trục 1/√6) và 1 (hướng (1; −2), nửa trục 1). Xoay hệ trục: q = 6y₁² + y₂². Đổi dấu một trị riêng thì elip thành hyperbol. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Viết ma trận của $q(x_1, x_2, x_3) = x_1^2 + 3x_2^2 - x_3^2 + 4x_1x_2 - 6x_2x_3$.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 3 & -3 \\ 0 & -3 & -1 \end{bmatrix}$.

</details>

**Bài tập 2.** Nhận biết và tìm trục chính, nửa trục của $3x^2 + 2xy + 3y^2 = 1$.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, trị riêng $4$ (hướng $(1, 1)$) và $2$ (hướng $(1, -1)$). Dạng chính tắc $4y_1^2 + 2y_2^2 = 1$: elip, nửa trục $\tfrac12$ theo $(1, 1)$ và $\tfrac{1}{\sqrt2}$ theo $(1, -1)$.

</details>

**Bài tập 3.** Nhận biết đường $xy = 1$ bằng định lý trục chính.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 0 & 1/2 \\ 1/2 & 0 \end{bmatrix}$, trị riêng $\tfrac12$ (hướng $(1, 1)$) và $-\tfrac12$ (hướng $(1, -1)$). Dạng chính tắc $\tfrac12y_1^2 - \tfrac12y_2^2 = 1$: hyperbol vuông, đỉnh tại $y_1 = \pm\sqrt2$ trên đường $y = x$, tức các điểm $(1, 1)$ và $(-1, -1)$.

</details>

**Bài tập 4.** Đường $x^2 + 2xy + y^2 = 1$ là gì?

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ có trị riêng $2$ và $0$. Thực ra $q = (x + y)^2$, nên đường mức là cặp đường thẳng song song $x + y = \pm 1$.

</details>

**Bài tập 5.** Viết ma trận đối xứng của dạng toàn phương $q(x_1, x_2, x_3) = 2x_1^2 - x_2^2 + 4x_3^2 - 2x_1x_2 + 8x_1x_3$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 2 & -1 & 4 \\ -1 & -1 & 0 \\ 4 & 0 & 4 \end{bmatrix}$.

</details>

**Bài tập 6.** Nhận dạng đường bậc hai $5x^2 - 4xy + 8y^2 = 36$, tìm các trục chính và độ dài hai nửa trục.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 5 & -2 \\ -2 & 8 \end{bmatrix}$ có $\operatorname{tr} A = 13$, $\det A = 36$, nên trị riêng $\lambda_1 = 9$ (hướng $(1, -2)$) và $\lambda_2 = 4$ (hướng $(2, 1)$). Dạng chính tắc: $9y_1^2 + 4y_2^2 = 36 \iff \frac{y_1^2}{4} + \frac{y_2^2}{9} = 1$. Đây là một elip có nửa trục $2$ theo hướng $(1, -2)$ và nửa trục $3$ theo hướng $(2, 1)$.

</details>

**Bài tập 7.** Nhận dạng đường mức $2x^2 + 4xy - y^2 = 1$ bằng định lý trục chính.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 2 & 2 \\ 2 & -1 \end{bmatrix}$ có $\operatorname{tr} A = 1$, $\det A = -6$, nên trị riêng $\lambda_1 = 3$ (hướng $(2, 1)$) và $\lambda_2 = -2$ (hướng $(-1, 2)$). Dạng chính tắc là $3y_1^2 - 2y_2^2 = 1$: hyperbol có trục thực nằm theo phương $(2, 1)$.

</details>

**Bài tập 8.** Tìm giá trị lớn nhất và nhỏ nhất của $q(x, y) = 5x^2 + 4xy + 2y^2$ trên đường tròn đơn vị $x^2 + y^2 = 1$, và chỉ ra các điểm đạt cực trị.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ có trị riêng $\lambda_{\max} = 6$ (ứng với $\pm \frac{1}{\sqrt{5}}(2, 1)$) và $\lambda_{\min} = 1$ (ứng với $\pm \frac{1}{\sqrt{5}}(1, -2)$). Trên đường tròn đơn vị $y_1^2 + y_2^2 = 1$, $q = 6y_1^2 + y_2^2$, nên $\max q = 6$ đạt tại $\pm \frac{1}{\sqrt{5}}(2, 1)$ và $\min q = 1$ đạt tại $\pm \frac{1}{\sqrt{5}}(1, -2)$.

</details>

**Bài tập 9.** Nhận dạng mặt bậc hai $x_1^2 + x_2^2 + x_3^2 + 2x_1x_2 = 1$ trong $\mathbb{R}^3$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ có trị riêng $2, 1, 0$. Dạng chính tắc là $2y_1^2 + y_2^2 = 1$ (không phụ thuộc $y_3$, tức phương $(1, -1, 0)$). Đây là một mặt trụ elip có trục song song với đường $x_1 + x_2 = 0, x_3 = 0$.

</details>

**Bài tập 10 (nâng cao).** Cho hàm $f(x, y) = x^2 + 4xy + 5y^2 - 2x - 6y + 3$. Tìm điểm dừng $(x_0, y_0)$ và viết $f(x, y)$ theo biến dịch $u = x - x_0$, $v = y - y_0$ để chứng tỏ các đường mức $f(x, y) = c$ ($c > 1$) là các elip đồng tâm.

<details markdown="1">
<summary>Đáp án</summary>

Giải $\nabla f = (2x + 4y - 2,\, 4x + 10y - 6) = (0, 0)$ được điểm dừng $(x_0, y_0) = (-1, 1)$, với $f(-1, 1) = 1$. Khai triển Taylor quanh $(-1, 1)$ cho
$$f(x, y) = 1 + u^2 + 4uv + 5v^2 = 1 + \begin{bmatrix} u & v \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}\begin{bmatrix} u \\ v \end{bmatrix}.$$
Ma trận Hessian $\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$ có $\operatorname{tr} = 6 > 0$ và $\det = 1 > 0$ nên có hai trị riêng dương. Vậy với $c > 1$, đường mức $f(x, y) = c$ là elip có tâm tại $(-1, 1)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $q(x) = x^TAx$ với $A$ đối xứng; hệ số của $x_ix_j$ ($i \neq j$) chia đôi vào $a_{ij}$ và $a_{ji}$.
- Định lý trục chính: $x = Qy$ biến $q$ thành $\sum\lambda_iy_i^2$; trục chính là vectơ riêng.
- $q = 1$: elip (hai trị riêng dương, nửa trục $1/\sqrt{\lambda_i}$), hyperbol (trái dấu), suy biến (có trị riêng $0$).
- Gần cực tiểu, hàm mất mát có đường mức là elip theo Hessian.
</div>
