---
layout: post
title: "Đa thức đặc trưng"
chapter: '09'
order: 2
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Trị riêng là nghiệm của det(A − λI) = 0; tổng trị riêng bằng vết, tích bằng định thức."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- lập đa thức đặc trưng $\det(A - \lambda I)$ và tìm trị riêng của ma trận $2 \times 2$, $3 \times 3$;
- tìm vector riêng bằng cách giải $(A - \lambda I)v = 0$;
- dùng $\operatorname{tr} A = \sum \lambda_i$ và $\det A = \prod \lambda_i$ để kiểm tra kết quả.

</div>

## 1. Bài toán mở đầu

Ở Bài 09-01, ta được *cho trước* các vector riêng rồi mới kiểm tra. Nhưng với một ma trận bất kỳ như $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, ta không thể đoán mò từng hướng trong mặt phẳng $\mathbb{R}^2$.

**Câu hỏi:** Làm thế nào để biến bài toán hình học "tìm hướng không bị xoay" thành một phương trình đại số giải được một cách hệ thống?

Định lý 1 của Bài 09-01 cho ta chiếc chìa khoá: $\lambda$ là trị riêng khi và chỉ khi $\det(A - \lambda I) = 0$. Ở đây

$$
\det\begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix} = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2).
$$

Hai trị riêng lập tức lộ diện là $5$ và $2$. Một phương trình bậc hai đã thay cho việc dò mọi hướng trong mặt phẳng.

## 2. Trực giác và Khám phá

### Từ điều kiện suy biến đến đa thức bậc $n$

Khi ta thay đổi tham số $\lambda$, ma trận $A - \lambda I$ biến thiên liên tục, và định thức $\det(A - \lambda I)$ là một đa thức bậc $n$ theo $\lambda$. Tại hầu hết các giá trị $\lambda$, $\det(A - \lambda I) \ne 0$ nên hệ $(A - \lambda I)v = 0$ chỉ có nghiệm tầm thường $v = 0$. Đúng tại những "điểm chạm không" của đa thức này ($\det(A - \lambda I) = 0$), không gian hạch $\operatorname{Null}(A - \lambda I)$ bỗng nhiên mở rộng từ $\{0\}$ thành ít nhất một đường thẳng — đó chính là các hướng riêng.

Đối với ma trận $2 \times 2$, đa thức đặc trưng chỉ phụ thuộc vào hai đại lượng bất biến quen thuộc là **vết** ($\operatorname{tr} A$, tổng các phần tử đường chéo) và **định thức** ($\det A$).

### Tương tác: Đa thức đặc trưng

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=gen" title="Minh hoạ: đa thức đặc trưng" description="Chọn các ma trận mẫu; vết và định thức cho đa thức đặc trưng và hai trị riêng." height="660px" %}

### Video ngắn: Đa thức đặc trưng và các bất biến trị riêng

{% include reel.html
   src="la-0902-characteristic-polynomial.mp4"
   caption="Trực giác tìm trị riêng qua nghiệm của det(A − λI) = 0, liên hệ bất biến với vết và định thức của ma trận, cùng ứng dụng tìm hai tần số dao động riêng của hệ lò xo ghép đôi." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đa thức đặc trưng).** *Đa thức đặc trưng* của ma trận vuông $A$ cỡ $n \times n$ là

$$
p_A(\lambda) = \det(A - \lambda I).
$$

Đây là đa thức bậc $n$ theo $\lambda$, và các trị riêng của $A$ là các nghiệm của *phương trình đặc trưng* $p_A(\lambda) = 0$.
</div>

Khai triển định thức, mỗi số hạng là tích của $n$ phần tử, mỗi phần tử có dạng $a_{ij}$ hoặc $a_{ii} - \lambda$, nên $p_A$ có bậc $n$, hệ số cao nhất $(-1)^n$. Vì vậy ma trận $n \times n$ có nhiều nhất $n$ trị riêng; theo định lý cơ bản của đại số (Bài 00-02), có đúng $n$ trị riêng phức tính cả bội.

**Quy trình tìm trị riêng và vector riêng.**

1. Tính $p_A(\lambda) = \det(A - \lambda I)$ và giải $p_A(\lambda) = 0$.
2. Với mỗi trị riêng $\lambda$, giải hệ thuần nhất $(A - \lambda I)v = 0$ bằng khử Gauss.

<div class="content-box insight-box textbook-block" markdown="1">
**Lưu ý kiểm lỗi.** Ở bước 2, ma trận $A - \lambda I$ *bắt buộc* phải suy biến. Nếu khử Gauss cho nghiệm duy nhất $v = 0$, chắc chắn giá trị $\lambda$ ở bước 1 đã tính sai.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Vết và định thức).** Nếu $\lambda_1, \dots, \lambda_n$ là các trị riêng (phức, tính cả bội) của $A$ thì

$$
\lambda_1 + \dots + \lambda_n = \operatorname{tr} A = a_{11} + \dots + a_{nn}, \qquad \lambda_1 \lambda_2 \cdots \lambda_n = \det A.
$$

Với ma trận $2 \times 2$: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Viết $p_A(\lambda) = (\lambda_1 - \lambda)\cdots(\lambda_n - \lambda)$. Thay $\lambda = 0$: $\det A = p_A(0) = \lambda_1 \cdots \lambda_n$. Hệ số của $\lambda^{n-1}$ ở vế phải là $(-1)^{n-1}\sum \lambda_i$. Trong khai triển $\det(A - \lambda I)$, chỉ tích các phần tử đường chéo $\prod(a_{ii} - \lambda)$ cho được $\lambda^{n-1}$ (mọi số hạng khác thiếu ít nhất hai phần tử đường chéo), và hệ số của nó là $(-1)^{n-1}\sum a_{ii}$.
</div>

Hệ quả trực tiếp: $A$ khả nghịch khi và chỉ khi $0$ không phải trị riêng của $A$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tiếp bài toán mở đầu).** Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, ta đã tìm được $\lambda = 5$ và $\lambda = 2$.
- Với $\lambda = 5$: $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$, hàng hai là $-2$ lần hàng một, nghiệm $v_1 = v_2$: vector riêng $(1, 1)$.
- Với $\lambda = 2$: $A - 2I = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$, nghiệm $2v_1 + v_2 = 0$: vector riêng $(1, -2)$. Kiểm tra: $A(1, -2) = (2, -4) = 2(1, -2)$.

Kiểm tra nhanh theo Định lý 1: $5 + 2 = 7 = 4 + 3 = \operatorname{tr} A$ và $5 \cdot 2 = 10 = 12 - 2 = \det A$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Ma trận $3 \times 3$ có cấu trúc đặc biệt).** Cho $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Thay vì khai triển định thức $3 \times 3$, quan sát rằng $A = I + J$ với $J$ là ma trận toàn số $1$. Ta có $J(1,1,1) = 3(1,1,1)$, và $J$ có hạng $1$ nên $Jv = 0$ với mọi $v$ trong mặt phẳng $v_1 + v_2 + v_3 = 0$. Do đó trị riêng của $A$ là $1 + 3 = 4$ (vector riêng $(1,1,1)$) và $1 + 0 = 1$ (mặt phẳng $v_1 + v_2 + v_3 = 0$, hai chiều). Đa thức đặc trưng là $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$. Kiểm tra: $4 + 1 + 1 = 6 = \operatorname{tr} A$ và $4 \cdot 1 \cdot 1 = 4 = \det A$.
</div>

## 5. Ứng dụng

**Tần số dao động riêng của hệ cơ học.** Hai vật nặng nối với nhau và với hai bức tường bằng ba lò xo giống nhau dao động theo phương trình $x'' = -Kx$ với $K = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ (đơn vị phù hợp). Tìm nghiệm dạng $x = v\cos(\omega t)$ dẫn đến $Kv = \omega^2 v$: bình phương tần số là trị riêng của $K$. Đa thức đặc trưng $\lambda^2 - 4\lambda + 3$ cho $\lambda = 1$ và $3$: hai *mode dao động riêng*, một mode hai vật cùng chiều ($v = (1, 1)$, $\omega = 1$), một mode ngược chiều ($v = (1, -1)$, $\omega = \sqrt{3}$). Kỹ sư tính các trị riêng như vậy để tránh cầu, toà nhà cộng hưởng với gió hay động đất.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Lập đa thức đặc trưng, tìm các trị riêng và mỗi trị riêng một vector riêng của $A = \begin{bmatrix} 5 & -2 \\ -2 & 2 \end{bmatrix}$.
2. Một ma trận $B$ cỡ $2 \times 2$ có $\operatorname{tr}(B) = -1$ và $\det(B) = -6$. Viết đa thức đặc trưng của $B$ và tìm hai trị riêng của nó.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $p_A(\lambda) = \lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$, nên $\lambda_1 = 6, \lambda_2 = 1$. Với $\lambda = 6$: $(A - 6I) = \begin{bmatrix} -1 & -2 \\ -2 & -4 \end{bmatrix}$, vector riêng $(2, -1)$. Với $\lambda = 1$: $(A - I) = \begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix}$, vector riêng $(1, 2)$.
2. $p_B(\lambda) = \lambda^2 + \lambda - 6 = (\lambda + 3)(\lambda - 2)$, nên hai trị riêng là $-3$ và $2$.

</details>

### Bậc 2: Hiểu khái niệm

3. Tại sao một ma trận vuông $3 \times 3$ có các phần tử thực *luôn* có ít nhất một trị riêng thực?
4. Nếu bạn biết ma trận $A$ cỡ $3 \times 3$ có $\det A = 0$, điều đó cho biết ngay giá trị nào chắc chắn là một trị riêng của $A$?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Đa thức đặc trưng $p_A(\lambda)$ có bậc $3$ với hệ số thực. Mọi đa thức bậc lẻ với hệ số thực đều có ít nhất một nghiệm thực (vì $\lim_{\lambda \to -\infty} p_A(\lambda)$ và $\lim_{\lambda \to +\infty} p_A(\lambda)$ trái dấu, nên đồ thị phải cắt trục hoành ít nhất một lần).
4. Vì $\det A = \lambda_1 \lambda_2 \lambda_3 = 0$, ít nhất một trị riêng phải bằng $0$ (tương đương $A - 0I = A$ suy biến).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng với mọi ma trận vuông $A$ và mọi số thực $c$, đa thức đặc trưng của $A + cI$ thoả $p_{A + cI}(\lambda) = p_A(\lambda - c)$, suy ra các trị riêng của $A + cI$ có dạng $\lambda_i + c$.
6. Cho $A$ là ma trận $2 \times 2$ có vết bằng $0$ và định thức bằng $-1$. Chứng minh rằng $A^2 = I$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. $p_{A + cI}(\lambda) = \det((A + cI) - \lambda I) = \det(A - (\lambda - c)I) = p_A(\lambda - c)$. Do đó $\lambda$ là nghiệm của $p_{A + cI}$ khi và chỉ khi $\lambda - c$ là trị riêng của $A$.
6. Theo Định lý 1, $p_A(\lambda) = \lambda^2 - 0\cdot \lambda - 1 = \lambda^2 - 1 = (\lambda - 1)(\lambda + 1)$, nên $A$ có hai trị riêng phân biệt $1$ và $-1$ với hai vector riêng độc lập $v_1, v_2$. Vì $A^2 v_1 = 1^2 v_1 = v_1$ và $A^2 v_2 = (-1)^2 v_2 = v_2$ trên một cơ sở của $\mathbb{R}^2$, nên $A^2 = I$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một sinh viên giải phương trình đặc trưng của $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ bằng cách đặt nhầm $\det(A + \lambda I) = 0$ thay vì $\det(A - \lambda I) = 0$, thu được $\lambda = -3, -1$. Sai lầm này liên quan thế nào đến trị riêng thực sự của $A$, và làm sao kiểm tra nhanh bằng vết để phát hiện ngay lỗi sai dấu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

$\det(A + \lambda I) = \det(A - (-\lambda)I) = 0$ thực chất tìm ra **số đối** của các trị riêng (tức trị riêng của $-A$). Nếu kiểm tra bằng vết: $\operatorname{tr} A = 2 + 2 = 4$, trong khi tổng hai nghiệm tính nhầm là $(-3) + (-1) = -4 \ne 4$, phát hiện ra ngay lỗi đổi dấu!

</details>

### Bậc 5: Khám phá mở rộng

8. Xét họ ma trận $A_t = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ t & 0 & 0 \end{bmatrix}$ phụ thuộc tham số $t \in \mathbb{R}$. Hãy tính đa thức đặc trưng $p_{A_t}(\lambda)$ và khám phá xem với những giá trị nào của $t$ thì $A_t$ có ba trị riêng thực phân biệt, có một trị riêng thực và hai trị riêng phức liên hợp, hoặc chỉ có trị riêng $0$.

**Luyện tập thêm.**

**Bài tập 1.** Tìm trị riêng và vector riêng của $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$p(\lambda) = \lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$. $\lambda = 3$: $(1, 1)$; $\lambda = -1$: $(1, -1)$.

</details>

**Bài tập 2.** Tìm trị riêng và vector riêng của $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 2 & -4 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Khai triển theo cột 3: $p(\lambda) = (2 - \lambda)\left[(1 - \lambda)(3 - \lambda)\right]$, nên $\lambda = 1, 2, 3$. Vector riêng: $\lambda = 1$: $(1, 0, -2)$; $\lambda = 2$: $(0, 0, 1)$; $\lambda = 3$: $(1, 1, -2)$. Kiểm tra vết: $1 + 2 + 3 = 6 = 1 + 3 + 2$.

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

**Bài tập 6.** Tìm đa thức đặc trưng, trị riêng và vector riêng của $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$p_A(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$, nên trị riêng là $5$ và $2$. Vector riêng: $\lambda = 5$: $(1, 1)$; $\lambda = 2$: $(1, -2)$.

</details>

**Bài tập 7.** Tìm trị riêng và vector riêng của ma trận tam giác trên $A = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 3 & 2 \\ 0 & 0 & -1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận tam giác trên nên trị riêng nằm trên đường chéo: $\lambda = 2, 3, -1$.
- $\lambda = 2$: $(1, 0, 0)$.
- $\lambda = 3$: $(1, 1, 0)$.
- $\lambda = -1$: $(1, 3, -6)$.

</details>

**Bài tập 8.** Cho ma trận $A$ cỡ $2 \times 2$ có hai trị riêng là $3$ và $-5$. Tính $\operatorname{tr}(A^2)$, $\det(A^2)$ và $\det(A + 2I)$.

<details markdown="1">
<summary>Đáp án</summary>

Các trị riêng của $A^2$ là $3^2 = 9$ và $(-5)^2 = 25$, nên $\operatorname{tr}(A^2) = 9 + 25 = 34$ và $\det(A^2) = 9 \cdot 25 = 225$. Các trị riêng của $A + 2I$ là $3 + 2 = 5$ và $-5 + 2 = -3$, nên $\det(A + 2I) = 5 \cdot (-3) = -15$.

</details>

**Bài tập 9.** Với những giá trị thực nào của $k$ thì ma trận $A = \begin{bmatrix} 1 & k \\ 4 & 1 \end{bmatrix}$ có: (a) hai trị riêng thực phân biệt; (b) một trị riêng thực kép; (c) không có trị riêng thực?

<details markdown="1">
<summary>Đáp án</summary>

$p_A(\lambda) = (1 - \lambda)^2 - 4k = \lambda^2 - 2\lambda + (1 - 4k)$, có biệt thức $\Delta = 4 - 4(1 - 4k) = 16k$.
(a) $k > 0$; (b) $k = 0$; (c) $k < 0$.

</details>

**Bài tập 10.** Chứng minh rằng với ma trận $A$ cỡ $n \times n$, số hạng tự do của $p_A(\lambda) = \det(A - \lambda I)$ bằng $\det A$, và nếu $A$ có cỡ $3 \times 3$ thì hệ số của $\lambda^2$ bằng $-\operatorname{tr} A$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $\lambda = 0$ vào $p_A(\lambda)$ ta được $p_A(0) = \det(A - 0\cdot I) = \det A$, chính là số hạng tự do. Với $A$ cỡ $3 \times 3$, trong khai triển $\det(A - \lambda I)$, chỉ tích các phần tử trên đường chéo $(a_{11} - \lambda)(a_{22} - \lambda)(a_{33} - \lambda)$ chứa $\lambda^3$ và $\lambda^2$; các số hạng khác chứa tối đa một phần tử đường chéo nên bậc theo $\lambda$ không quá $1$. Do đó hệ số của $\lambda^2$ là $-(a_{11} + a_{22} + a_{33}) = -\operatorname{tr} A$.

</details>

**Bài tập 11 (nâng cao).** Cho ma trận hạng $1$ dạng $A = uv^T \in \mathbb{R}^{n \times n}$ với $u, v \ne 0$. Tìm tất cả trị riêng của $A$ và số chiều không gian riêng tương ứng.

<details markdown="1">
<summary>Đáp án</summary>

Vì $\operatorname{rank}(A) = 1$, không gian nghiệm $\operatorname{Null}(A)$ có số chiều $n - 1$, nên $\lambda = 0$ là trị riêng với $\dim E_0 \ge n - 1$. Ngoài ra $Au = (uv^T)u = (v^T u)u$, nên $\lambda = v^T u$ là trị riêng ứng với vector riêng $u$. Nếu $v^T u \ne 0$ thì $A$ có trị riêng $v^T u$ (bội $1$) và $0$ (bội $n - 1$); nếu $v^T u = 0$ thì mọi trị riêng của $A$ đều bằng $0$ và $\dim E_0 = n - 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đa thức đặc trưng $p_A(\lambda) = \det(A - \lambda I)$ có bậc $n$; trị riêng là nghiệm của nó.
- Vector riêng: giải $(A - \lambda I)v = 0$; ma trận này phải suy biến.
- $\sum \lambda_i = \operatorname{tr} A$, $\prod \lambda_i = \det A$; với $2 \times 2$: $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$.
- Ma trận đồng dạng có cùng đa thức đặc trưng.
</div>
