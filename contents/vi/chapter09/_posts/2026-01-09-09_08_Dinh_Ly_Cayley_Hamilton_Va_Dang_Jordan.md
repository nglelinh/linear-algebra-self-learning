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

## 1. Bài toán mở đầu

Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, đa thức đặc trưng là $p(\lambda) = \lambda^2 - 7\lambda + 10$. Thử thay biến số $\lambda$ bằng chính ma trận $A$ (và số $10$ bằng $10I$):

$$
A^2 = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}, \qquad A^2 - 7A + 10I = \begin{bmatrix} 18 - 28 + 10 & 7 - 7 \\ 14 - 14 & 11 - 21 + 10 \end{bmatrix} = 0.
$$

**Câu hỏi:** Tại sao một ma trận lại tự triệt tiêu khi thay vào đa thức đặc trưng của chính nó, và khi ma trận *thiếu* vector riêng để chéo hoá, dạng gần chéo nhất mà nó có thể đạt tới là gì?

Kết quả $p(A) = 0$ không phải sự trùng hợp mà là Định lý Cayley–Hamilton, đúng cho mọi ma trận vuông bất kể có chéo hoá được hay không. Và khi $A$ không chéo hoá được, ta luôn đưa được nó về *dạng Jordan* — gồm các khối tam giác gần chéo chứa trị riêng trên đường chéo và số $1$ ngay phía trên.

## 2. Trực giác và Khám phá

### Vì sao $p(A) = 0$ và khối Jordan xuất hiện thế nào?

Khi $A$ chéo hoá được ($A = PDP^{-1}$), mọi đa thức theo $A$ đều biến thành đa thức theo từng trị riêng $\lambda_i$ trên đường chéo. Vì mỗi $\lambda_i$ là nghiệm của $p(\lambda)$, mọi phần tử trên đường chéo của $p(D)$ đều bằng $0$, kéo theo $p(A) = Pp(D)P^{-1} = 0$.

Nhưng ngay cả khi thiếu vector riêng — như ma trận trượt $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ chỉ có một hướng riêng $(1, 0)$ — ta vẫn có thể tách $J = 2I + N$ thành tổng của phép co giãn thuần tuý $2I$ và phần trượt luỹ linh $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ ($N^2 = 0$). Vì $2I$ giao hoán với $N$, khai triển nhị thức $(2I + N)^k$ tự động cắt cụt chỉ còn hai số hạng:

$$
J^k = 2^kI + k2^{k-1}N = \begin{bmatrix} 2^k & k2^{k-1} \\ 0 & 2^k \end{bmatrix}, \qquad e^{tJ} = e^{2t}(I + tN) = e^{2t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

Các thừa số $k$ và $t$ chính là dấu hiệu đặc trưng của ma trận không chéo hoá được, đúng như số hạng $te^{-t}$ trong Bài tập 5 của Bài 09-07.

### Video ngắn: Định lý Cayley–Hamilton và khối Jordan

{% include reel.html
   src="la-0908-cayley-hamilton-jordan.mp4"
   caption="Vì sao mọi ma trận vuông đều tự triệt tiêu khi thay vào đa thức đặc trưng p(A) = 0, mẹo tính nhanh A⁻¹ và hạ bậc Aᵏ, hình học khối Jordan 2I + N và nguồn gốc số hạng t·e⁻ᵗ." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cayley–Hamilton).** Nếu $p(\lambda) = \det(\lambda I - A)$ là đa thức đặc trưng của ma trận vuông $A$ thì $p(A) = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp chéo hoá được).** Với $A = PDP^{-1}$, ta có $A^k = PD^kP^{-1}$ nên $p(A) = Pp(D)P^{-1}$, với $p(D) = \operatorname{diag}(p(\lambda_1), \dots, p(\lambda_n)) = 0$ vì mỗi $\lambda_i$ là nghiệm của $p$. Trường hợp tổng quát được chứng minh qua dạng Jordan (bên dưới) hoặc qua ma trận phụ hợp; ta không trình bày ở đây.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả.** Với $n = 2$: $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.
</div>

- *Nghịch đảo.* Nếu $\det A \neq 0$, nhân hai vế với $A^{-1}$: $A^{-1} = \dfrac{(\operatorname{tr} A)I - A}{\det A}$.
- *Luỹ thừa.* Mọi $A^k$ đều viết được dưới dạng $\alpha_kA + \beta_kI$, vì có thể liên tục thay $A^2$ bằng $(\operatorname{tr} A)A - (\det A)I$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khối Jordan).** Một *khối Jordan* cỡ $m \times m$ ứng với trị riêng $\lambda$ có dạng $J_m(\lambda) = \lambda I_m + N$, tức gồm $\lambda$ trên đường chéo chính, số $1$ trên đường chéo phụ ngay phía trên, và $0$ ở mọi vị trí khác.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dạng Jordan, phát biểu không chứng minh).** Mọi ma trận vuông phức $A$ đồng dạng với một ma trận khối chéo $J = \operatorname{diag}(J_1, \dots, J_s)$, mỗi $J_i$ là một khối Jordan (trị riêng $\lambda_i$ trên đường chéo, số $1$ ngay trên). Dạng này duy nhất nếu không kể thứ tự các khối. $A$ chéo hoá được khi và chỉ khi mọi khối có cỡ $1 \times 1$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Ý nghĩa của hệ số $1$ trên đường chéo phụ.** Trong một khối Jordan cỡ $m \times m$, chỉ có đúng một vector riêng (bội hình học bằng $1$); $m - 1$ vector còn lại của cơ sở Jordan là các *vector riêng tổng quát* thoả $(A - \lambda I)v_j = v_{j-1}$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính nghịch đảo và luỹ thừa bằng Cayley–Hamilton).** Với ma trận mở đầu $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, ta có $\operatorname{tr} A = 7$, $\det A = 10$, nên $A^2 - 7A + 10I = 0$.
- *Tính $A^{-1}$:* $A^{-1} = \tfrac{1}{10}(7I - A) = \tfrac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$.
- *Tính $A^3$:* $A^3 = A(7A - 10I) = 7A^2 - 10A = 7(7A - 10I) - 10A = 39A - 70I$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm dạng Jordan và ma trận chuyển cơ sở $P$).** $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ có $\operatorname{tr} A = 4$, $\det A = 4$, nên $p(\lambda) = (\lambda - 2)^2$. Ma trận $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ có hạng $1$, nên chỉ có một hướng riêng $v_1 = (1, -1)$: $A$ không chéo hoá được, và dạng Jordan là $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$.

Để tìm $P$, giải $(A - 2I)v_2 = v_1$: $v_2 = (1, 0)$. Với $P = [v_1\ v_2] = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}$ ta có $AP = PJ$, kiểm tra: $Av_1 = 2v_1$, $Av_2 = (3, -1) = v_1 + 2v_2$.
</div>

## 5. Ứng dụng

**Tính nhanh luỹ thừa trong thuật toán.** Cayley–Hamilton biến một luỹ thừa cao thành đa thức bậc thấp: với $A$ cỡ $n \times n$, $A^k$ là tổ hợp của $I, A, \dots, A^{n-1}$. Các thuật toán tính số hạng thứ $k$ của dãy truy hồi tuyến tính (như Fibonacci, Bài 09-06) dùng ý này: rút gọn $\lambda^k$ theo modulo đa thức đặc trưng, chỉ cần khoảng $\log k$ phép nhân đa thức bậc nhỏ thay vì nhân ma trận.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Dùng Cayley–Hamilton để biểu diễn $A^{-1}$ và $A^3$ theo $A$ và $I$ với $A = \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}$.
2. Cho khối Jordan $J = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$. Tính $J^5$ và $e^{tJ}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $\operatorname{tr} A = 7$, $\det A = 10$, nên $A^2 - 7A + 10I = 0$. Do đó $A^{-1} = \frac{1}{10}(7I - A) = \frac{1}{10}\begin{bmatrix} 4 & -2 \\ -1 & 3 \end{bmatrix}$, và $A^3 = 7A^2 - 10A = 7(7A - 10I) - 10A = 39A - 70I$.
2. Viết $J = -I + N$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, N^2 = 0$. Ta được:
   $$J^5 = (-1)^5 I + 5(-1)^4 N = \begin{bmatrix} -1 & 5 \\ 0 & -1 \end{bmatrix}, \qquad e^{tJ} = e^{-t}(I + tN) = e^{-t}\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.$$

</details>

### Bậc 2: Hiểu khái niệm

3. Nếu $A$ là ma trận $3 \times 3$ có ba khối Jordan đều là $1 \times 1$, điều đó có ý nghĩa gì đối với tính chéo hoá được của $A$? Nếu $A$ có một khối $2 \times 2$ và một khối $1 \times 1$, bội hình học của trị riêng tương ứng với khối $2 \times 2$ là bao nhiêu?
4. Tại sao Định lý Cayley–Hamilton không cho phép ta rút gọn $A^k$ xuống tổ hợp của chỉ $I$ và $A$ khi $A$ có cỡ $4 \times 4$ (trường hợp tổng quát)?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Khi mọi khối Jordan đều có cỡ $1 \times 1$, dạng Jordan chính là một ma trận chéo, nên $A$ chéo hoá được. Nếu có một khối $2 \times 2$ (và một khối $1 \times 1$ ứng với trị riêng khác), khối $2 \times 2$ đóng góp đúng $1$ vector riêng độc lập, nên bội hình học bằng $1$ (trong khi bội đại số bằng $2$).
4. Vì với ma trận $4 \times 4$, đa thức đặc trưng $p(\lambda)$ có bậc $4$, nên Cayley–Hamilton chỉ cho phép biểu diễn $A^4$ qua $I, A, A^2, A^3$. Do đó mọi $A^k$ nói chung rút gọn được về tổ hợp tuyến tính của $I, A, A^2, A^3$ (bậc tối đa $n - 1 = 3$), chứ không thể xuống bậc $1$ trừ khi đa thức tối tiểu có bậc nhỏ hơn.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Dùng Định lý Cayley–Hamilton chứng minh rằng nếu $A$ là ma trận $n \times n$ khả nghịch thì $A^{-1}$ luôn là một đa thức theo $A$ (bậc tối đa $n - 1$).
6. Cho $J = \lambda I + N$ là một khối Jordan $3 \times 3$ với $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Tính công thức tổng quát của $J^k$ (với $k \ge 2$) và $e^{tJ}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Viết $p(\lambda) = (-1)^n \lambda^n + c_{n-1}\lambda^{n-1} + \dots + c_1 \lambda + c_0$, với $c_0 = p(0) = \det A \ne 0$. Theo Cayley–Hamilton, $(-1)^n A^n + \dots + c_1 A + c_0 I = 0$. Nhân hai vế với $A^{-1}$ và chia cho $-c_0$:
   $$A^{-1} = -\frac{1}{c_0}\left((-1)^n A^{n-1} + c_{n-1}A^{n-2} + \dots + c_1 I\right).$$
6. Vì $N^3 = 0$ và $\lambda I$ giao hoán với $N$, khai triển nhị thức chỉ giữ ba số hạng đầu:
   $$J^k = \lambda^k I + k\lambda^{k-1}N + \frac{k(k-1)}{2}\lambda^{k-2}N^2 = \begin{bmatrix} \lambda^k & k\lambda^{k-1} & \frac{k(k-1)}{2}\lambda^{k-2} \\ 0 & \lambda^k & k\lambda^{k-1} \\ 0 & 0 & \lambda^k \end{bmatrix}.$$
   Tương tự, $e^{tJ} = e^{\lambda t}\left(I + tN + \frac{t^2}{2}N^2\right) = e^{\lambda t}\begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một sinh viên muốn kiểm chứng Định lý Cayley–Hamilton cho $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ bằng cách viết: *"Vì $p(\lambda) = \det(\lambda I - A) = \lambda^2 - 5\lambda - 2$, thay $\lambda = A$ ta được $p(A) = \det(AI - A) = \det(0) = 0$!"* Lập luận "một dòng" này sai ở đâu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Lập luận sai ở bước thay ma trận $A$ vào bên trong $\det(\lambda I - A)$! Đa thức $p(\lambda)$ là một hàm vô hướng; khi viết $p(A)$, ta phải khai triển $p(\lambda)$ thành các luỹ thừa của $\lambda$ trước rồi mới thay $\lambda \mapsto A$ (cho kết quả là **ma trận không** $0_{n\times n}$), chứ không phải thay $\lambda = A$ vào định thức (biểu thức $\det(AI - A)$ vô nghĩa về kiểu đối tượng hoặc chỉ cho **số** $0$, không chứng minh $A^2 - 5A - 2I = 0$).

</details>

### Bậc 5: Khám phá mở rộng

8. Một ma trận $4 \times 4$ có đa thức đặc trưng $p(\lambda) = (\lambda - 2)^4$. Hãy liệt kê tất cả các cấu trúc dạng Jordan có thể có của ma trận này (gợi ý: phân hoạch số $4$ thành tổng kích thước các khối Jordan), và đối với mỗi cấu trúc, xác định bội hình học $\dim E_2$ tương ứng.

**Luyện tập thêm.**

**Bài tập 1.** Dùng Cayley–Hamilton tính $A^{-1}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\operatorname{tr} A = 3$, $\det A = 1$. $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Bài tập 2.** Với $A$ của Ví dụ 2, biểu diễn $A^2$ và $A^3$ dưới dạng $\alpha A + \beta I$.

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

**Bài tập tổng hợp Chương 9 (10 bài)**

1. Tìm trị riêng và vector riêng của $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$.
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
