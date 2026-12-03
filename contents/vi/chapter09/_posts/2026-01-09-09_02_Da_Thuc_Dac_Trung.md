---
layout: post
title: "Đa thức đặc trưng"
chapter: '09'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Trị riêng là nghiệm của det(A − λI) = 0; tổng trị riêng bằng vết, tích bằng định thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- lập đa thức đặc trưng $\det(A - \lambda I)$ và tìm trị riêng của ma trận $2 \times 2$, $3 \times 3$;
- tìm vectơ riêng bằng cách giải $(A - \lambda I)v = 0$;
- dùng $\operatorname{tr} A = \sum \lambda_i$ và $\det A = \prod \lambda_i$ để kiểm tra kết quả.

</div>

## Ví dụ mở đầu

Ở Bài 09-01, ta được *cho* các vectơ riêng rồi kiểm tra. Nhưng với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, làm sao *tìm* chúng? Định lý 1 của Bài 09-01 đổi câu hỏi hình học thành một phương trình: $\lambda$ là trị riêng khi và chỉ khi $\det(A - \lambda I) = 0$. Ở đây

$$
\det\begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix} = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2).
$$

Hai trị riêng là $5$ và $2$. Một phương trình bậc hai đã thay cho việc dò mọi hướng trong mặt phẳng.

## Đa thức đặc trưng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đa thức đặc trưng).** *Đa thức đặc trưng* của ma trận vuông $A$ cỡ $n \times n$ là

$$
p_A(\lambda) = \det(A - \lambda I).
$$

Đây là đa thức bậc $n$ theo $\lambda$, và các trị riêng của $A$ là các nghiệm của *phương trình đặc trưng* $p_A(\lambda) = 0$.
</div>

Khai triển định thức, mỗi số hạng là tích của $n$ phần tử, mỗi phần tử có dạng $a_{ij}$ hoặc $a_{ii} - \lambda$, nên $p_A$ có bậc $n$, hệ số cao nhất $(-1)^n$. Vì vậy ma trận $n \times n$ có nhiều nhất $n$ trị riêng; theo định lý cơ bản của đại số (Bài 00-02), có đúng $n$ trị riêng phức tính cả bội.

**Quy trình tìm trị riêng và vectơ riêng.**

1. Tính $p_A(\lambda) = \det(A - \lambda I)$ và giải $p_A(\lambda) = 0$.
2. Với mỗi trị riêng $\lambda$, giải hệ thuần nhất $(A - \lambda I)v = 0$ bằng khử Gauss.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tiếp ví dụ mở đầu).** Với $\lambda = 5$: $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$, hàng hai là $-2$ lần hàng một, nghiệm $v_1 = v_2$: vectơ riêng $(1, 1)$. Với $\lambda = 2$: $A - 2I = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$, nghiệm $2v_1 + v_2 = 0$: vectơ riêng $(1, -2)$. Kiểm tra: $A(1, -2) = (2, -4) = 2(1, -2)$.
</div>

Nhận xét: ở bước 2, ma trận $A - \lambda I$ *phải* suy biến. Nếu khử Gauss cho nghiệm duy nhất $v = 0$, thì $\lambda$ đã tính sai.

## Vết và định thức

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $\lambda_1, \dots, \lambda_n$ là các trị riêng (phức, tính cả bội) của $A$ thì

$$
\lambda_1 + \dots + \lambda_n = \operatorname{tr} A = a_{11} + \dots + a_{nn}, \qquad \lambda_1 \lambda_2 \cdots \lambda_n = \det A.
$$

Với ma trận $2 \times 2$: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Viết $p_A(\lambda) = (\lambda_1 - \lambda)\cdots(\lambda_n - \lambda)$. Thay $\lambda = 0$: $\det A = p_A(0) = \lambda_1 \cdots \lambda_n$. Hệ số của $\lambda^{n-1}$ ở vế phải là $(-1)^{n-1}\sum \lambda_i$. Trong khai triển $\det(A - \lambda I)$, chỉ tích các phần tử đường chéo $\prod(a_{ii} - \lambda)$ cho được $\lambda^{n-1}$ (mọi số hạng khác thiếu ít nhất hai phần tử đường chéo), và hệ số của nó là $(-1)^{n-1}\sum a_{ii}$.
</div>

Kiểm tra Ví dụ 1: $5 + 2 = 7 = 4 + 3$ và $5 \cdot 2 = 10 = 12 - 2$. Hệ quả: $A$ khả nghịch khi và chỉ khi $0$ không phải trị riêng.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (ma trận $3 \times 3$).** Cho $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Thay vì khai triển, quan sát: $A = I + J$ với $J$ là ma trận toàn số $1$. Ta có $J(1,1,1) = 3(1,1,1)$, và $J$ có hạng 1 nên $Jv = 0$ với mọi $v$ trong mặt phẳng $v_1 + v_2 + v_3 = 0$. Vậy trị riêng của $A$ là $1 + 3 = 4$ (vectơ $(1,1,1)$) và $1 + 0 = 1$ (mặt phẳng $v_1 + v_2 + v_3 = 0$, hai chiều). Đa thức đặc trưng $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$. Kiểm tra: $4 + 1 + 1 = 6 = \operatorname{tr} A$ và $4 \cdot 1 \cdot 1 = 4 = \det A$.
</div>

## Ứng dụng: tần số dao động

Hai vật nặng nối với nhau và với hai bức tường bằng ba lò xo giống nhau dao động theo phương trình $x'' = -Kx$ với $K = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ (đơn vị phù hợp). Tìm nghiệm dạng $x = v\cos(\omega t)$ dẫn đến $Kv = \omega^2 v$: bình phương tần số là trị riêng của $K$. Đa thức đặc trưng $\lambda^2 - 4\lambda + 3$ cho $\lambda = 1$ và $3$: hai *mode dao động riêng*, một mode hai vật cùng chiều ($v = (1, 1)$, $\omega = 1$), một mode ngược chiều ($v = (1, -1)$, $\omega = \sqrt{3}$). Kỹ sư tính các trị riêng như vậy để tránh cầu, toà nhà cộng hưởng với gió hay động đất.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=gen" title="Minh hoạ: đa thức đặc trưng" description="Chọn các ma trận mẫu; vết và định thức cho đa thức đặc trưng và hai trị riêng." height="660px" %}

## Bài tập

**Bài tập 1.** Tìm trị riêng và vectơ riêng của $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$p(\lambda) = \lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$. $\lambda = 3$: $(1, 1)$; $\lambda = -1$: $(1, -1)$.

</details>

**Bài tập 2.** Tìm trị riêng và vectơ riêng của $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 2 & -4 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Khai triển theo cột 3: $p(\lambda) = (2 - \lambda)\left[(1 - \lambda)(3 - \lambda)\right]$, nên $\lambda = 1, 2, 3$. Vectơ riêng: $\lambda = 1$: $(1, 0, -2)$; $\lambda = 2$: $(0, 0, 1)$; $\lambda = 3$: $(1, 1, -2)$. Kiểm tra vết: $1 + 2 + 3 = 6 = 1 + 3 + 2$.

</details>

**Bài tập 3.** Ma trận $2 \times 2$ có vết $6$ và định thức $8$. Tìm các trị riêng.

<details>
<summary>Đáp án</summary>

$\lambda^2 - 6\lambda + 8 = 0$, nên $\lambda = 2$ và $4$.

</details>

**Bài tập 4.** Chứng minh: nếu $A^2 = 0$ thì mọi trị riêng của $A$ bằng $0$. Cho một ví dụ $A \ne 0$ như vậy.

<details>
<summary>Đáp án</summary>

Nếu $Av = \lambda v$, $v \ne 0$, thì $0 = A^2v = \lambda^2v$, nên $\lambda = 0$. Ví dụ $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh hai ma trận đồng dạng $B = P^{-1}AP$ có cùng đa thức đặc trưng.

<details>
<summary>Đáp án</summary>

$B - \lambda I = P^{-1}(A - \lambda I)P$, nên $\det(B - \lambda I) = \det(P^{-1})\det(A - \lambda I)\det P = \det(A - \lambda I)$. Vậy trị riêng, vết và định thức là thuộc tính của ánh xạ tuyến tính, không phụ thuộc cơ sở (Bài 06-05).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đa thức đặc trưng $p_A(\lambda) = \det(A - \lambda I)$ có bậc $n$; trị riêng là nghiệm của nó.
- Vectơ riêng: giải $(A - \lambda I)v = 0$; ma trận này phải suy biến.
- $\sum \lambda_i = \operatorname{tr} A$, $\prod \lambda_i = \det A$; với $2 \times 2$: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
- Ma trận đồng dạng có cùng đa thức đặc trưng.
</div>
