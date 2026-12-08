---
layout: post
title: "Định lý Cayley–Hamilton và dạng Jordan"
chapter: '09'
order: 8
lang: vi
categories:
- chapter09
lesson_type: optional
excerpt: "Mỗi ma trận thoả đa thức đặc trưng của chính nó; ma trận không chéo hoá được vẫn đồng dạng với dạng Jordan gần chéo."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định lý Cayley–Hamilton và dùng nó để tính $A^{-1}$ và luỹ thừa của $A$;
- nhận ra khối Jordan và tính luỹ thừa, hàm mũ của nó;
- tìm dạng Jordan của ma trận $2 \times 2$ có trị riêng kép.

</div>

Đây là bài **tùy chọn**: các chương sau không dùng trực tiếp, nhưng bài giải thích điều gì xảy ra khi ma trận *không* chéo hoá được (Bài 09-04).

## Ví dụ mở đầu

Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, đa thức đặc trưng là $p(\lambda) = \lambda^2 - 7\lambda + 10$. Thay $\lambda$ bằng $A$ (và số $10$ bằng $10I$):

$$
A^2 = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}, \qquad A^2 - 7A + 10I = \begin{bmatrix} 18 - 28 + 10 & 7 - 7 \\ 14 - 14 & 11 - 21 + 10 \end{bmatrix} = 0.
$$

Đây không phải trùng hợp.

## Định lý Cayley–Hamilton

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cayley–Hamilton).** Nếu $p(\lambda) = \det(\lambda I - A)$ là đa thức đặc trưng của ma trận vuông $A$ thì $p(A) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp chéo hoá được).** Với $A = PDP^{-1}$, ta có $A^k = PD^kP^{-1}$ nên $p(A) = Pp(D)P^{-1}$, với $p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)) = 0$ vì mỗi $\lambda_i$ là nghiệm của $p$. Trường hợp tổng quát được chứng minh qua dạng Jordan (bên dưới) hoặc qua ma trận phụ hợp; ta không trình bày ở đây.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả.** Với $n = 2$: $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.
</div>

- *Nghịch đảo.* Nếu $\det A \neq 0$, nhân hai vế với $A^{-1}$: $A^{-1} = \dfrac{(\operatorname{tr} A)I - A}{\det A}$. Với ví dụ mở đầu: $A^{-1} = \tfrac{1}{10}(7I - A) = \tfrac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$.
- *Luỹ thừa.* Mọi $A^k$ đều viết được dưới dạng $\alpha_kA + \beta_kI$, vì có thể liên tục thay $A^2$ bằng $7A - 10I$.

## Khối Jordan

Ma trận $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ có trị riêng kép $2$ nhưng chỉ một hướng riêng $(1, 0)$, nên không chéo hoá được. Đó là một **khối Jordan**: trị riêng trên đường chéo, số $1$ ngay trên đường chéo.

Viết $J = 2I + N$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $N^2 = 0$. Vì $2I$ giao hoán với $N$, khai triển nhị thức chỉ còn hai số hạng:

$$
J^k = 2^kI + k2^{k-1}N = \begin{bmatrix} 2^k & k2^{k-1} \\ 0 & 2^k \end{bmatrix}, \qquad e^{tJ} = e^{2t}(I + tN) = e^{2t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

Hệ số $k$ và $t$ là dấu hiệu của ma trận không chéo hoá được, đúng như số hạng $te^{-t}$ trong Bài tập 5 của Bài 09-07.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dạng Jordan, phát biểu không chứng minh).** Mọi ma trận vuông phức $A$ đồng dạng với một ma trận khối chéo $J = \operatorname{diag}(J_1, \dots, J_s)$, mỗi $J_i$ là một khối Jordan (trị riêng $\lambda_i$ trên đường chéo, số $1$ ngay trên). Dạng này duy nhất nếu không kể thứ tự các khối. $A$ chéo hoá được khi và chỉ khi mọi khối có cỡ $1 \times 1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ có $\operatorname{tr} A = 4$, $\det A = 4$, nên $p(\lambda) = (\lambda - 2)^2$. Ma trận $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ có hạng $1$, nên chỉ có một hướng riêng $v_1 = (1, -1)$: $A$ không chéo hoá được, và dạng Jordan là $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

Để tìm $P$, giải $(A - 2I)v_2 = v_1$: $v_2 = (1, 0)$. Với $P = [v_1\ v_2] = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}$ ta có $AP = PJ$, kiểm tra: $Av_1 = 2v_1$, $Av_2 = (3, -1) = v_1 + 2v_2$.
</div>

## Ứng dụng: tính nhanh luỹ thừa trong thuật toán

Cayley–Hamilton biến một luỹ thừa cao thành đa thức bậc thấp: với $A$ cỡ $n \times n$, $A^k$ là tổ hợp của $I, A, \dots, A^{n-1}$. Các thuật toán tính số hạng thứ $k$ của dãy truy hồi tuyến tính (như Fibonacci, Bài 09-06) dùng ý này: rút gọn $\lambda^k$ theo modulo đa thức đặc trưng, chỉ cần khoảng $\log k$ phép nhân đa thức bậc nhỏ thay vì nhân ma trận.

## Bài tập

**Bài tập 1.** Dùng Cayley–Hamilton tính $A^{-1}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\operatorname{tr} A = 3$, $\det A = 1$. $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Bài tập 2.** Với $A$ của Ví dụ 1, biểu diễn $A^2$ và $A^3$ dưới dạng $\alpha A + \beta I$.

<details>
<summary>Đáp án</summary>

$A^2 = 4A - 4I$, $A^3 = 4A^2 - 4A = 4(4A - 4I) - 4A = 12A - 16I$. Kiểm tra: $A^2 = \begin{bmatrix} 8 & 4 \\ -4 & 0 \end{bmatrix} = 4A - 4I$.

</details>

**Bài tập 3.** Tính $J^{10}$ với $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$J^{10} = \begin{bmatrix} 1024 & 10 \cdot 512 \\ 0 & 1024 \end{bmatrix} = \begin{bmatrix} 1024 & 5120 \\ 0 & 1024 \end{bmatrix}$.

</details>

**Bài tập 4.** Cho $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Tính $N^2$, $N^3$ và $e^{tN}$.

<details>
<summary>Đáp án</summary>

$N^2$ chỉ có số $1$ ở vị trí $(1, 3)$; $N^3 = 0$. Vậy $e^{tN} = I + tN + \tfrac{t^2}{2}N^2 = \begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}$.

</details>

## Bài tập tổng hợp Chương 9 (10 bài)

1. Tìm trị riêng và vectơ riêng của $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$.
2. Chéo hóa ma trận $A = \begin{pmatrix} 1 & 4 \\ 2 & 3 \end{pmatrix}$ dưới dạng $P D P^{-1}$.
3. Dùng chéo hóa tính $A^{10}$ với $A = \begin{pmatrix} 3 & 0 \\ 4 & 1 \end{pmatrix}$.
4. Tìm trị riêng phức của ma trận quay $R(\pi/2) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
5. Giải hệ vi phân $\vec{x}'(t) = \begin{pmatrix} 2 & 0 \\ 0 & -3 \end{pmatrix}\vec{x}(t)$ với $\vec{x}(0) = (1, 4)^T$.
6. Chứng minh tích các trị riêng bằng $\det(A)$ và tổng các trị riêng bằng $\text{tr}(A)$.
7. Kiểm chứng định lý Cayley–Hamilton cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ ($A^2 - 5A - 2I = 0$).
8. Dùng Cayley–Hamilton biểu diễn $A^{-1}$ theo $A$ và $I$ cho ma trận ở bài 7.
9. Ma trận $J = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ có chéo hóa được không? Vì sao?
10. Tìm số hạng tổng quát $F_n$ của dãy Fibonacci qua trị riêng của $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 9)</summary>

1. $\lambda_1 = 5$ với $(1, 1)^T$; $\lambda_2 = 2$ với $(1, -2)^T$.
2. $\lambda = 5, -1$; $P = \begin{pmatrix} 1 & 2 \\ 1 & -1 \end{pmatrix}$, $D = \text{diag}(5, -1)$.
3. $P = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, $D^{10} = \text{diag}(3^{10}, 1) \implies A^{10} = \begin{pmatrix} 3^{10} & 0 \\ 2(3^{10}-1) & 1 \end{pmatrix}$.
4. $\lambda = \pm i$.
5. $(e^{2t}, 4e^{-3t})^T$.
6. Từ hệ số tự do và hệ số $\lambda^{n-1}$ của $\det(\lambda I - A)$.
7. $A^2 = \begin{pmatrix} 7 & 10 \\ 15 & 22 \end{pmatrix} = 5A + 2I$.
8. $A^{-1} = \tfrac{1}{2}(A - 5I)$.
9. Không, vì bội đại số của $\lambda = 2$ là $2$ nhưng bội hình học là $1$.
10. $F_n = \dfrac{1}{\sqrt{5}}\left[\left(\dfrac{1+\sqrt{5}}{2}\right)^n - \left(\dfrac{1-\sqrt{5}}{2}\right)^n\right]$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cayley–Hamilton: $p(A) = 0$; với $2 \times 2$, $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$ và $A^{-1} = \frac{(\operatorname{tr} A)I - A}{\det A}$.
- Khối Jordan $J = \lambda I + N$, $N$ luỹ linh: $J^k$ và $e^{tJ}$ chứa các hệ số $k$, $t$.
- Mọi ma trận phức đồng dạng với dạng Jordan; chéo hoá được $\iff$ mọi khối cỡ $1$.
</div>
