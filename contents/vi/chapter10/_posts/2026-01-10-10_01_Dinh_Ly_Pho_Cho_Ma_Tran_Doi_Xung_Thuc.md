---
layout: post
title: "Định lý phổ cho ma trận đối xứng thực"
chapter: '10'
order: 1
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Ma trận đối xứng thực có mọi trị riêng thực và các vectơ riêng ứng với trị riêng khác nhau trực giao; luôn có cơ sở trực chuẩn gồm vectơ riêng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh trị riêng của ma trận đối xứng thực là số thực;
- chứng minh vectơ riêng ứng với hai trị riêng khác nhau của ma trận đối xứng thì trực giao;
- phát biểu định lý phổ và tìm cơ sở trực chuẩn gồm vectơ riêng của ma trận đối xứng $2 \times 2$.

</div>

## Ví dụ mở đầu

Trong Chương 09, ma trận quay $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ không có trị riêng thực, và $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ không chéo hoá được. Còn ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ thì sao? Trị riêng là $3$ với $(1, 1)$ và $1$ với $(1, -1)$. Hai vectơ riêng không chỉ độc lập mà còn **vuông góc**: $(1, 1) \cdot (1, -1) = 0$.

Điều đó xảy ra với mọi ma trận đối xứng ($A^T = A$). Ma trận đối xứng xuất hiện khắp nơi: ma trận hiệp phương sai, Hessian, ma trận độ cứng, $A^TA$ trong bình phương tối thiểu.

## Trị riêng thực, vectơ riêng trực giao

Một tính chất then chốt: với $A$ đối xứng và mọi $x, y$,

$$
(Ax) \cdot y = x^TA^Ty = x^TAy = x \cdot (Ay).
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $A$ là ma trận đối xứng thực.

1. Mọi trị riêng của $A$ (kể cả nghiệm phức của đa thức đặc trưng) là số thực.
2. Nếu $Au = \lambda u$, $Av = \mu v$ với $\lambda \neq \mu$ thì $u \cdot v = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Giả sử $Av = \lambda v$ với $v \in \mathbb{C}^n$, $v \neq 0$. Ký hiệu $\bar v$ là liên hợp phức. Vì $A$ thực, $A\bar v = \bar\lambda\bar v$. Tính $\bar v^TAv$ theo hai cách: $\bar v^T(Av) = \lambda\,\bar v^Tv$ và $(A\bar v)^Tv = \bar\lambda\,\bar v^Tv$ (dùng $A^T = A$). Vì $\bar v^Tv = \sum\lvert v_i\rvert^2 > 0$, suy ra $\lambda = \bar\lambda$, tức $\lambda$ thực.

(2) $\lambda(u \cdot v) = (Au) \cdot v = u \cdot (Av) = \mu(u \cdot v)$, nên $(\lambda - \mu)(u \cdot v) = 0$, và vì $\lambda \neq \mu$ ta có $u \cdot v = 0$.
</div>

## Định lý phổ

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý phổ).** Ma trận thực $A$ cỡ $n \times n$ là đối xứng khi và chỉ khi $\mathbb{R}^n$ có một cơ sở trực chuẩn gồm các vectơ riêng của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Chiều "nếu": nếu $Q$ trực giao có các cột là vectơ riêng thì $A = Q\Lambda Q^T$ và $A^T = Q\Lambda^TQ^T = A$.

Chiều "chỉ nếu", quy nạp theo $n$. Theo Định lý 1, $A$ có một trị riêng thực $\lambda_1$ với vectơ riêng đơn vị $q_1$. Gọi $W = q_1^{\perp}$. Với $w \in W$: $(Aw) \cdot q_1 = w \cdot (Aq_1) = \lambda_1(w \cdot q_1) = 0$, nên $A$ biến $W$ vào $W$. Hạn chế của $A$ lên $W$ (có số chiều $n - 1$) vẫn "đối xứng" theo nghĩa $(Ax) \cdot y = x \cdot (Ay)$, nên theo giả thiết quy nạp $W$ có cơ sở trực chuẩn $q_2, \dots, q_n$ gồm vectơ riêng. Thêm $q_1$ được cơ sở cần tìm.
</div>

Điểm đáng chú ý: ma trận đối xứng **luôn** chéo hoá được, kể cả khi có trị riêng lặp. Khi trị riêng $\lambda$ có bội $m$, không gian riêng của nó có đúng số chiều $m$; ta chọn trong đó một cơ sở trực chuẩn bằng Gram–Schmidt (Bài 07-05).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$. Đa thức đặc trưng $\lambda^2 + \lambda - 6 = (\lambda - 2)(\lambda + 3)$. Với $\lambda = 2$: $A - 2I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$, vectơ riêng $(2, 1)$. Với $\lambda = -3$: $A + 3I = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$, vectơ riêng $(1, -2)$. Kiểm tra $(2, 1) \cdot (1, -2) = 0$. Cơ sở trực chuẩn: $q_1 = \tfrac{1}{\sqrt5}(2, 1)$, $q_2 = \tfrac{1}{\sqrt5}(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (trị riêng lặp).** $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} = I + \mathbf{1}\mathbf{1}^T$. Ta có $A\mathbf{1} = 4\cdot\mathbf{1}$ và $Av = v$ với mọi $v \perp \mathbf{1}$. Vậy trị riêng là $4$ (bội 1) và $1$ (bội 2), không gian riêng của $1$ là mặt phẳng $x_1 + x_2 + x_3 = 0$. Chọn trong đó cơ sở trực chuẩn, chẳng hạn $\tfrac{1}{\sqrt2}(1, -1, 0)$ và $\tfrac{1}{\sqrt6}(1, 1, -2)$, cùng với $\tfrac{1}{\sqrt3}(1, 1, 1)$.
</div>

## Ứng dụng: trục chính của một đám mây điểm

Ma trận hiệp phương sai $C$ của một tập dữ liệu là đối xứng. Theo định lý phổ, $C$ có các hướng riêng vuông góc với nhau; đó là các **trục chính** của đám mây điểm, và trị riêng là phương sai của dữ liệu dọc theo từng trục. Đây là nền tảng của PCA (Chương 11). Trong cơ học, ma trận quán tính của một vật rắn cũng đối xứng; các hướng riêng của nó là các trục quay "cân bằng" của vật.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=sym" title="Minh hoạ: vectơ riêng của ma trận đối xứng vuông góc" description="Sửa A sao cho a₁₂ = a₂₁: hai hướng riêng luôn vuông góc, trị riêng luôn thực." height="660px" %}

## Bài tập

**Bài tập 1.** Tìm cơ sở trực chuẩn gồm vectơ riêng của $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\lambda^2 - 7\lambda + 6 = 0$, $\lambda = 6, 1$. Với $6$: $(2, 1)$; với $1$: $(1, -2)$. Cơ sở $\tfrac{1}{\sqrt5}(2, 1)$, $\tfrac{1}{\sqrt5}(1, -2)$.

</details>

**Bài tập 2.** Chứng minh mọi trị riêng của ma trận $2 \times 2$ đối xứng $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ là thực bằng cách xét biệt thức.

<details>
<summary>Đáp án</summary>

Đa thức đặc trưng $\lambda^2 - (a + c)\lambda + (ac - b^2)$ có biệt thức $(a + c)^2 - 4(ac - b^2) = (a - c)^2 + 4b^2 \ge 0$.

</details>

**Bài tập 3.** Ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ có hai vectơ riêng trực giao không? Điều này có mâu thuẫn với Định lý 1 không?

<details>
<summary>Đáp án</summary>

Vectơ riêng $(1, 0)$ (ứng với $1$) và $(1, 1)$ (ứng với $3$), không trực giao. Không mâu thuẫn: ma trận không đối xứng.

</details>

**Bài tập 4.** Cho $A$ đối xứng có trị riêng $\lambda_1, \dots, \lambda_n$. Chứng minh $\operatorname{tr}(A^2) = \sum \lambda_i^2 = \sum_{i,j} a_{ij}^2$.

<details>
<summary>Đáp án</summary>

$A^2$ có trị riêng $\lambda_i^2$, nên $\operatorname{tr}(A^2) = \sum\lambda_i^2$. Mặt khác $(A^2)_{ii} = \sum_j a_{ij}a_{ji} = \sum_j a_{ij}^2$ (vì $A$ đối xứng), cộng theo $i$ được $\sum_{i,j}a_{ij}^2$.

</details>

## Bài tập rèn luyện thêm: Ma trận đối xứng & Định lý Phổ (10 bài)

1. Tìm trị riêng và các vectơ riêng trực chuẩn của $A = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$.
2. Viết khai triển phổ $A = \lambda_1 q_1 q_1^T + \lambda_2 q_2 q_2^T$ cho ma trận ở bài 1.
3. Chéo hóa trực giao $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 3 & 1 \\ 0 & 1 & 3 \end{pmatrix}$.
4. Kiểm tra tính xác định của $q(x, y, z) = x^2 + 2y^2 + 5z^2$.
5. Dạng toàn phương $q(x, y) = 2x^2 + 6xy + 2y^2$ xác định dương, xác định âm hay không xác định?
6. Chứng minh với mọi ma trận $B$ bất kỳ, $B^T B$ luôn là ma trận đối xứng nửa xác định dương.
7. Chứng minh đường chéo chính của một ma trận xác định dương luôn dương.
8. Tìm $k$ để $q(x, y) = x^2 + 2kxy + 9y^2$ xác định dương.
9. Cho $A$ đối xứng thực có các trị riêng $2$ và $8$. Tìm $\lVert A\rVert_2$ (chuẩn phổ).
10. Cho $A$ đối xứng thực. Chứng minh $e^A = Q\,\text{diag}(e^{\lambda_1}, \dots, e^{\lambda_n})\,Q^T$ luôn xác định dương.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\lambda_1 = 5, q_1 = \tfrac{1}{\sqrt{5}}(2, 1)^T$; $\lambda_2 = 0, q_2 = \tfrac{1}{\sqrt{5}}(-1, 2)^T$.
2. $A = 5 q_1 q_1^T + 0\cdot q_2 q_2^T$.
3. $\lambda = 1, 4, 2$; ghép cơ sở trực chuẩn tương ứng.
4. Xác định dương (các hệ số bình phương đều $> 0$).
5. $\Delta_1 = 2 > 0$, $\Delta_2 = 4 - 9 = -5 < 0 \implies$ không xác định (yên ngựa).
6. $x^T B^T B x = \lVert Bx\rVert^2 \ge 0$.
7. Chọn $x = e_i \implies a_{ii} = e_i^T A e_i > 0$.
8. $9 - k^2 > 0 \iff -3 < k < 3$.
9. $\max\lvert\lambda_i\rvert = 8$.
10. Mọi trị riêng $e^{\lambda_i} > 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận đối xứng thực: $(Ax) \cdot y = x \cdot (Ay)$.
- Trị riêng luôn thực; vectơ riêng ứng với trị riêng khác nhau trực giao.
- Định lý phổ: $A$ đối xứng $\iff$ có cơ sở trực chuẩn gồm vectơ riêng; ma trận đối xứng luôn chéo hoá được.
- Ứng dụng: trục chính của dữ liệu (hiệp phương sai), trục quán tính.
</div>
