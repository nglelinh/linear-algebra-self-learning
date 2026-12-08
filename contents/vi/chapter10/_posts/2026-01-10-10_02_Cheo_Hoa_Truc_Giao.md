---
layout: post
title: "Chéo hoá trực giao"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "A = QΛQᵀ với Q trực giao; phân tích phổ A = Σ λᵢ qᵢqᵢᵀ và hàm của ma trận đối xứng như Aᵏ, A⁻¹, √A."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chéo hoá trực giao ma trận đối xứng: $A = Q\Lambda Q^T$;
- viết phân tích phổ $A = \sum\lambda_iq_iq_i^T$ thành tổng các phép chiếu;
- tính $A^k$, $A^{-1}$ và $\sqrt{A}$ của ma trận đối xứng.

</div>

## Ví dụ mở đầu

Chéo hoá thông thường $A = PDP^{-1}$ (Bài 09-04) đòi hỏi tính $P^{-1}$. Với ma trận đối xứng, định lý phổ (Bài 10-01) cho phép chọn $P = Q$ có các cột trực chuẩn, khi đó $Q^{-1} = Q^T$: nghịch đảo đến "miễn phí".

Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $q_1 = \tfrac{1}{\sqrt2}(1, 1)$ (trị riêng $3$), $q_2 = \tfrac{1}{\sqrt2}(1, -1)$ (trị riêng $1$):

$$
A = \underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q^T}.
$$

## Chéo hoá trực giao và phân tích phổ

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Ma trận $A$ **chéo hoá trực giao được** nếu $A = Q\Lambda Q^T$ với $Q$ trực giao ($Q^TQ = I$) và $\Lambda$ chéo.
</div>

Theo định lý phổ, $A$ chéo hoá trực giao được khi và chỉ khi $A$ đối xứng. Quy trình:

1. Tìm các trị riêng (thực) của $A$.
2. Với mỗi trị riêng, tìm cơ sở của không gian riêng rồi trực chuẩn hoá bằng Gram–Schmidt.
3. Ghép các vectơ đơn vị thành cột của $Q$, trị riêng tương ứng thành đường chéo của $\Lambda$.

Nhân ra $Q\Lambda Q^T$ theo cột–hàng:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân tích phổ).** Nếu $A$ đối xứng với cơ sở trực chuẩn vectơ riêng $q_1, \dots, q_n$ và trị riêng $\lambda_1, \dots, \lambda_n$ thì

$$
A = \lambda_1q_1q_1^T + \lambda_2q_2q_2^T + \dots + \lambda_nq_nq_n^T.
$$

Mỗi $q_iq_i^T$ là phép chiếu vuông góc lên đường thẳng $\operatorname{span}(q_i)$ (Bài 07-04).
</div>

Diễn giải hình học: để tính $Ax$, chiếu $x$ lên từng trục chính, kéo dãn mỗi thành phần với hệ số $\lambda_i$, rồi cộng lại.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$: $q_1q_1^T = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $q_2q_2^T = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$, và $3q_1q_1^T + 1\cdot q_2q_2^T = \tfrac12\begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix} = A$.
</div>

## Hàm của ma trận đối xứng

Vì $q_iq_i^T$ là các phép chiếu trực giao lẫn nhau ($q_i^Tq_j = 0$ khi $i \neq j$), ta có $A^k = \sum\lambda_i^kq_iq_i^T$. Tổng quát, với hàm $f$ xác định trên các trị riêng, định nghĩa

$$
f(A) = Q\,f(\Lambda)\,Q^T = \sum f(\lambda_i)\,q_iq_i^T.
$$

- $A^{-1} = \sum\lambda_i^{-1}q_iq_i^T$ khi mọi $\lambda_i \neq 0$.
- $\sqrt{A} = \sum\sqrt{\lambda_i}\,q_iq_i^T$ khi mọi $\lambda_i \ge 0$; đây là ma trận đối xứng duy nhất có trị riêng không âm và bình phương bằng $A$.
- $e^{tA} = \sum e^{t\lambda_i}q_iq_i^T$ (Bài 09-07).

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$:

$$
A^k = \frac{3^k}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad \sqrt{A} = \frac12\begin{bmatrix} \sqrt3 + 1 & \sqrt3 - 1 \\ \sqrt3 - 1 & \sqrt3 + 1 \end{bmatrix}.
$$

Kiểm tra: phần tử $(1,1)$ của $(\sqrt A)^2$ là $\tfrac14\big[(\sqrt3 + 1)^2 + (\sqrt3 - 1)^2\big] = \tfrac14 \cdot 8 = 2$, phần tử $(1,2)$ là $\tfrac14 \cdot 2(\sqrt3 + 1)(\sqrt3 - 1) = 1$.
</div>

## Ứng dụng: làm trắng dữ liệu

Trong học máy, dữ liệu có ma trận hiệp phương sai $C$ (đối xứng, trị riêng dương) thường được **làm trắng** (whitening) trước khi huấn luyện: thay mỗi điểm $x$ bằng $C^{-1/2}x$, với $C^{-1/2} = \sum\lambda_i^{-1/2}q_iq_i^T$. Dữ liệu mới có hiệp phương sai $C^{-1/2}CC^{-1/2} = I$: các đặc trưng không còn tương quan và có cùng phương sai. Hình học: xoay về trục chính, co mỗi trục theo độ lệch chuẩn, rồi xoay lại.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=sym" title="Minh hoạ: chéo hoá trực giao A = QΛQᵀ" description="Với A đối xứng, P là phép quay (trực giao): quay về trục chính, kéo dãn theo Λ, quay lại." height="660px" %}

## Bài tập

**Bài tập 1.** Chéo hoá trực giao $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ và viết phân tích phổ.

<details>
<summary>Đáp án</summary>

$\lambda = 6$ với $q_1 = \tfrac{1}{\sqrt5}(2, 1)$, $\lambda = 1$ với $q_2 = \tfrac{1}{\sqrt5}(1, -2)$. $Q = \tfrac{1}{\sqrt5}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}$, $\Lambda = \operatorname{diag}(6, 1)$, $A = \tfrac65\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \tfrac15\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}$.

</details>

**Bài tập 2.** Dùng phân tích phổ tính $A^{-1}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$A^{-1} = \tfrac13 q_1q_1^T + q_2q_2^T = \tfrac16\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \tfrac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Bài tập 3.** Chéo hoá trực giao $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Ví dụ 2, Bài 10-01) và tính $A^k$.

<details>
<summary>Đáp án</summary>

Với $P_1 = \tfrac13\mathbf{1}\mathbf{1}^T$ (chiếu lên $\mathbf{1}$) và $P_2 = I - P_1$ (chiếu lên mặt phẳng): $A = 4P_1 + P_2$, nên $A^k = 4^kP_1 + P_2 = I + \tfrac{4^k - 1}{3}\mathbf{1}\mathbf{1}^T$.

</details>

**Bài tập 4.** Chứng minh: nếu $A$ đối xứng và $A^2 = A$ thì $A$ là phép chiếu vuông góc lên $\operatorname{Col}(A)$.

<details>
<summary>Đáp án</summary>

Trị riêng thoả $\lambda^2 = \lambda$, nên $\lambda \in \{0, 1\}$. Phân tích phổ cho $A = \sum_{\lambda_i = 1}q_iq_i^T$, là phép chiếu vuông góc lên không gian sinh bởi các $q_i$ ứng với $1$, chính là $\operatorname{Col}(A)$.

</details>

**Bài tập 5.** Chéo hoá trực giao $A = \begin{bmatrix} 7 & 2 \\ 2 & 4 \end{bmatrix}$ dưới dạng $A = Q\Lambda Q^T$ và viết phân tích phổ.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} A = 11$, $\det A = 24$, nên trị riêng là $\lambda_1 = 8$ với $q_1 = \frac{1}{\sqrt{5}}(2, 1)$ và $\lambda_2 = 3$ với $q_2 = \frac{1}{\sqrt{5}}(-1, 2)$. Vậy
$$Q = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \quad \Lambda = \operatorname{diag}(8, 3), \quad A = \frac{8}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac{3}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}.$$

</details>

**Bài tập 6.** Tính căn bậc hai đối xứng xác định dương $\sqrt{A}$ của $A = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ sao cho $(\sqrt{A})^2 = A$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng là $\lambda_1 = 9$ với $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ và $\lambda_2 = 1$ với $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Do đó
$$\sqrt{A} = Q\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}Q^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}.$$
Kiểm tra: $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}^2 = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$.

</details>

**Bài tập 7.** Dùng chéo hoá trực giao để tính $e^{tA}$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng $\lambda_1 = 2$ với $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ và $\lambda_2 = 0$ với $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Khi đó
$$e^{tA} = e^{2t}q_1 q_1^T + e^0 q_2 q_2^T = \frac{e^{2t}}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} e^{2t}+1 & e^{2t}-1 \\ e^{2t}-1 & e^{2t}+1 \end{bmatrix}.$$

</details>

**Bài tập 8.** Chéo hoá trực giao ma trận $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$\det(A - \lambda I) = (2 - \lambda)\left[(1 - \lambda)^2 - 1\right] = -\lambda(2 - \lambda)^2$, nên $\lambda = 2$ (bội $2$) và $\lambda = 0$ (bội $1$).
- $E_2$: cơ sở trực chuẩn $\left\{(0, 1, 0),\, \frac{1}{\sqrt{2}}(1, 0, 1)\right\}$.
- $E_0$: cơ sở trực chuẩn $\left\{\frac{1}{\sqrt{2}}(-1, 0, 1)\right\}$.
Vậy $Q = \begin{bmatrix} 0 & 1/\sqrt{2} & -1/\sqrt{2} \\ 1 & 0 & 0 \\ 0 & 1/\sqrt{2} & 1/\sqrt{2} \end{bmatrix}$ và $\Lambda = \operatorname{diag}(2, 2, 0)$.

</details>

**Bài tập 9.** Chứng minh rằng nếu $A$ chéo hoá trực giao được thành $A = Q\Lambda Q^T$, thì $\sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^2) = \sum_{i=1}^n \lambda_i^2$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A$ đối xứng, $\operatorname{tr}(A^2) = \operatorname{tr}(A^T A) = \sum_{i,j} a_{ij}^2$. Mặt khác $A^2 = Q\Lambda^2 Q^T$, và vết bất biến dưới phép đồng dạng nên $\operatorname{tr}(A^2) = \operatorname{tr}(Q\Lambda^2 Q^T) = \operatorname{tr}(\Lambda^2) = \sum_{i=1}^n \lambda_i^2$.

</details>

**Bài tập 10 (nâng cao).** Cho ma trận hiệp phương sai $C$ đối xứng có các trị riêng dương $\lambda_1, \dots, \lambda_n > 0$ và phân tích phổ $C = \sum_{i=1}^n \lambda_i q_i q_i^T$. Chứng minh ma trận làm trắng $W = C^{-1/2} = \sum_{i=1}^n \lambda_i^{-1/2} q_i q_i^T$ thoả mãn $W^T C W = I$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $C = Q\Lambda Q^T$ và $W = Q\Lambda^{-1/2}Q^T$. Vì $W$ đối xứng nên $W^T = W$, suy ra
$$W^T C W = (Q\Lambda^{-1/2}Q^T)(Q\Lambda Q^T)(Q\Lambda^{-1/2}Q^T) = Q\Lambda^{-1/2}\Lambda\Lambda^{-1/2}Q^T = QQ^T = I.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận đối xứng: $A = Q\Lambda Q^T$, $Q^{-1} = Q^T$.
- Phân tích phổ: $A = \sum\lambda_iq_iq_i^T$, tổng các phép chiếu lên trục chính có trọng số.
- $f(A) = Qf(\Lambda)Q^T$: $A^k$, $A^{-1}$, $\sqrt A$, $e^{tA}$.
- Ứng dụng: làm trắng dữ liệu bằng $C^{-1/2}$.
</div>
