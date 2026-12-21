---
layout: post
title: "Dạng toàn phương và đường đồng mức"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Viết dạng toàn phương q(x) = xᵀAx bằng ma trận đối xứng; xoay về trục chính để khử số hạng chéo và nhận biết đường đồng mức là elip hay hyperbol."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một dạng toàn phương dưới dạng $q(x) = x^TAx$ với $A$ đối xứng;
- dùng phép đổi biến $x = Qy$ (định lý trục chính) để đưa $q$ về dạng chính tắc $\sum\lambda_iy_i^2$;
- nhận biết đường đồng mức $q(x) = 1$ là elip, hyperbol hay suy biến, và tìm trục, nửa trục của nó.

</div>

## 1. Bài toán mở đầu

Đường cong $5x^2 + 4xy + 2y^2 = 1$ là hình gì? Nếu không có số hạng $xy$ thì rất dễ: $5x^2 + 2y^2 = 1$ là một elip có hai trục nằm dọc theo các trục tọa độ. Nhưng số hạng chéo $4xy$ làm cho elip bị **xoay nghiêng** đi, khiến ta không đọc ngay được hướng trục hay độ dài nửa trục.

**Câu hỏi:** Làm thế nào để xoay hệ trục tọa độ nhằm khử hoàn toàn số hạng chéo $4xy$, nhận biết chính xác hình dạng của đường cong $q(x, y) = 1$, và đọc ra các trục đối xứng cùng độ dài nửa trục của nó?

Bài học này chỉ ra rằng mọi đa thức bậc hai thuần nhất đều viết được dưới dạng $q(x) = x^TAx$ với $A$ đối xứng. Khi chéo hóa trực giao $A = Q\Lambda Q^T$, các trục chính của đường đồng mức chính là các vector riêng của $A$, và độ dài nửa trục đọc trực tiếp từ các trị riêng.

## 2. Trực giác và Khám phá

### Xoay hệ trục để làm biến mất số hạng chéo

Đổi biến $x = Qy$ (với $Q$ trực giao) thực chất chỉ là **xoay tờ giấy** (hoặc xoay kèm phản xạ) sao cho hai trục tọa độ mới $y_1, y_2$ trùng khít với hai trục đối xứng tự nhiên của đường cong. Bản thân đường cong không hề thay đổi hình dạng hay kích thước, nhưng trong hệ tọa độ mới $y$, mọi số hạng chéo $y_i y_j$ ($i \neq j$) đều triệt tiêu, chỉ còn lại tổng các bình phương $\lambda_1 y_1^2 + \dots + \lambda_n y_n^2$.

Bức tranh 3D cũng rất trực quan: mặt $z = q(x)$ là một cái **bát** (paraboloid elliptic) khi hai trị riêng cùng dương, và là một **yên ngựa** (paraboloid hyperbolic) khi hai trị riêng trái dấu. Đường đồng mức $q(x) = 1$ chính là lát cắt ngang của mặt này ở độ cao $z = 1$.

### Video ngắn: Elip, hyperbol và hướng chính của dạng toàn phương

{% include reel.html src="quadratic-form-ellipse.mp4" caption="5x² + 2y² = 1 là elip trên các trục; thêm 4xy làm elip xoay nghiêng. Trục của elip là vector riêng của A = [5 2; 2 2]: trị riêng 6 (hướng (2; 1), nửa trục 1/√6) và 1 (hướng (1; −2), nửa trục 1). Xoay hệ trục: q = 6y₁² + y₂². Đổi dấu một trị riêng thì elip thành hyperbol. Bản im lặng." %}

### Tương tác: Dạng toàn phương và đường đồng mức

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=level" title="Minh hoạ: Dạng toàn phương và đường mức" description="Kéo a, b, c để xem đường mức và trục chính" height="640px" %}

{% include living-textbook.html src="living_textbook_quadratic_form.mp4" caption="Video Living Textbook: Dạng toàn phương q(x) = x^T A x và họ đường mức elip theo hệ trục chính." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dạng toàn phương).** Một **dạng toàn phương** trên $\mathbb{R}^n$ là hàm $q(x) = x^TAx = \sum_{i,j}a_{ij}x_ix_j$, với $A$ là ma trận đối xứng $n \times n$ (gọi là ma trận của $q$).
</div>

Với $n = 2$: $q(x, y) = ax^2 + 2bxy + cy^2$ ứng với $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$. Chú ý hệ số của $xy$ được **chia đôi** cho hai vị trí ngoài đường chéo. Ví dụ mở đầu: $5x^2 + 4xy + 2y^2$ có $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

Mọi ma trận vuông $M$ cho một dạng toàn phương $x^TMx$, nhưng $x^TMx = x^T\tfrac{M + M^T}{2}x$, nên luôn có thể giả sử ma trận đối xứng; khi đó ma trận đối xứng $A$ là duy nhất.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý trục chính).** Cho $A = Q\Lambda Q^T$ là chéo hóa trực giao của $A$ đối xứng. Với phép đổi biến $x = Qy$ (tức $y = Q^Tx$),

$$
q(x) = x^TAx = y^T\Lambda y = \lambda_1y_1^2 + \dots + \lambda_ny_n^2.
$$

Các cột $q_1, \dots, q_n$ của $Q$ gọi là các **trục chính** của $q$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $x^TAx = (Qy)^TQ\Lambda Q^T(Qy) = y^T(Q^TQ)\Lambda(Q^TQ)y = y^T\Lambda y$.
</div>

Trong tọa độ $y$ với $n = 2$, đường đồng mức $q = 1$ là $\lambda_1y_1^2 + \lambda_2y_2^2 = 1$:

- $\lambda_1, \lambda_2 > 0$: **elip** với nửa trục $1/\sqrt{\lambda_1}$ theo hướng $q_1$ và $1/\sqrt{\lambda_2}$ theo hướng $q_2$. Trị riêng lớn ứng với trục ngắn.
- $\lambda_1 > 0 > \lambda_2$: **hyperbol**, cắt trục $q_1$ tại $\pm 1/\sqrt{\lambda_1}$.
- $\lambda_1 > 0 = \lambda_2$: **cặp đường thẳng song song** $y_1 = \pm1/\sqrt{\lambda_1}$.
- $\lambda_1, \lambda_2 \le 0$: tập rỗng.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Xét $5x^2 + 4xy + 2y^2 = 1$. Ma trận đối xứng là $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$, có $\lambda_1 = 6$ với $q_1 = \tfrac{1}{\sqrt5}(2, 1)$ và $\lambda_2 = 1$ với $q_2 = \tfrac{1}{\sqrt5}(1, -2)$ (Bài tập 1, Bài 10-01).

Do đó $5x^2 + 4xy + 2y^2 = 6y_1^2 + y_2^2$, và đường $q = 1$ là **elip** với nửa trục ngắn $1/\sqrt6 \approx 0{,}41$ theo hướng $(2, 1)$, nửa trục dài $1$ theo hướng $(1, -2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Nhận dạng đường đồng mức $x^2 + 4xy - 2y^2 = 1$. Ma trận $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$ có trị riêng $2$ (hướng $(2, 1)$) và $-3$ (hướng $(1, -2)$) (Ví dụ 1, Bài 10-01).

Dạng chính tắc là $2y_1^2 - 3y_2^2 = 1$: đây là **hyperbol**, có hai đỉnh tại $y_1 = \pm 1/\sqrt2$ trên trục $(2, 1)$.
</div>

## 5. Ứng dụng

Gần điểm cực tiểu $x^\ast$ của hàm trơn $f$, khai triển Taylor bậc hai cho

$$
f(x) \approx f(x^\ast) + \frac{1}{2}(x - x^\ast)^T H(x - x^\ast),
$$

với $H$ là ma trận Hessian (đối xứng). Vì vậy các đường đồng mức của hàm mất mát gần cực tiểu là những **elip** (hoặc ellipsoid trong $\mathbb{R}^n$), với các trục chính là vector riêng của $H$. Khi tỷ số điều kiện $\lambda_{\max}/\lambda_{\min}$ lớn, các elip rất dẹt và phương pháp gradient descent đi zig-zag chậm chạp dọc theo thung lũng hẹp; đây chính là lý do các phương pháp tiền điều kiện và thuật toán Adam cố gắng "làm tròn" các đường đồng mức này.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Viết ma trận đối xứng $A$ của dạng toàn phương $q(x, y) = 4x^2 - 6xy + 4y^2$, rồi đưa $q(x, y)$ về dạng chính tắc $\lambda_1 y_1^2 + \lambda_2 y_2^2$.
2. Viết ma trận đối xứng của $q(x_1, x_2, x_3) = 3x_1^2 + 2x_2^2 + x_3^2 - 4x_1x_2 + 2x_1x_3 + 8x_2x_3$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $A = \begin{bmatrix} 4 & -3 \\ -3 & 4 \end{bmatrix}$. Trị riêng: $\operatorname{tr} A = 8$, $\det A = 7 \implies \lambda_1 = 7$ (hướng $(1, -1)$) và $\lambda_2 = 1$ (hướng $(1, 1)$). Dạng chính tắc: $q = 7y_1^2 + y_2^2$.
2. Chia đôi các hệ số chéo: $A = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 2 & 4 \\ 1 & 4 & 1 \end{bmatrix}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Tại sao khi viết $q(x) = x^T A x$ cho đa thức bậc hai thuần nhất, ta lại chọn $A$ đối xứng thay vì một ma trận bất kỳ? Nếu dùng $M = \begin{bmatrix} 5 & 4 \\ 0 & 2 \end{bmatrix}$ cho $5x^2 + 4xy + 2y^2$ thì sai ở đâu?
4. Trong đường đồng mức $q(x, y) = \lambda_1 y_1^2 + \lambda_2 y_2^2 = 1$ với $\lambda_1 > \lambda_2 > 0$, vì sao trị riêng **lớn hơn** lại ứng với nửa trục **ngắn hơn** của elip?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Tuy $x^T M x = 5x^2 + 4xy + 2y^2$ cho cùng giá trị hàm, nhưng $M$ không đối xứng nên không chéo hóa trực giao được, và các vector riêng của $M$ không cho các trục vuông góc của elip. Phải đối xứng hóa thành $A = \tfrac{M + M^T}{2} = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ để áp dụng Định lý trục chính.
4. Trên đường đồng mức $q = 1$, độ dài nửa trục dọc theo $q_i$ thoả $\lambda_i y_i^2 = 1 \implies \lvert y_i \rvert = 1/\sqrt{\lambda_i}$. Vì $\lambda_i$ nằm ở mẫu, $\lambda_i$ càng lớn thì giá trị $q(x)$ tăng càng nhanh theo hướng $q_i$, nên đường đồng mức chạm $q = 1$ sớm hơn (nửa trục ngắn hơn).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $q(x) = x^T A x$ với $A$ đối xứng. Chứng minh gradient của $q$ là $\nabla q(x) = 2Ax$, và giải thích vì sao tại các đỉnh của elip $q(x) = 1$, vector pháp tuyến của elip cùng phương với vector vị trí $x$ (tức $Ax = \lambda x$).
6. Cho $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ là ma trận đối xứng $2 \times 2$. Chứng minh bằng biểu thức $\det A$ rằng đường đồng mức $q(x, y) = 1$ là elip khi và chỉ khi $ac - b^2 > 0$ và $a > 0$; là hyperbol khi và chỉ khi $ac - b^2 < 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Viết $q(x) = \sum_{i,j} a_{ij}x_i x_j$. Đạo hàm riêng theo $x_k$ là $\frac{\partial q}{\partial x_k} = \sum_j a_{kj}x_j + \sum_i a_{ik}x_i = 2\sum_j a_{kj}x_j$ (do $a_{ik} = a_{ki}$), nên $\nabla q(x) = 2Ax$. Đỉnh của elip $q(x) = 1$ là các điểm gần hoặc xa gốc nhất (cực trị của $\lVert x \rVert^2$ với ràng buộc $q(x) = 1$). Theo nhân tử Lagrange, $\nabla(\lVert x \rVert^2) = 2x$ phải cùng phương với $\nabla q(x) = 2Ax$, tức $Ax = \lambda x$.
6. Ta có $\det A = ac - b^2 = \lambda_1 \lambda_2$. Nếu $ac - b^2 < 0$, hai trị riêng trái dấu nên đường đồng mức là hyperbol. Nếu $ac - b^2 > 0$, hai trị riêng cùng dấu; thêm $a = e_1^T A e_1 > 0$ (hoặc $\operatorname{tr} A = a + c > 0$ vì $ac > b^2 \ge 0 \implies a, c$ cùng dấu dương) buộc cả hai trị riêng dương, nên đường đồng mức là elip.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Hai elip $E_1: x^2 + 100y^2 = 1$ và $E_2: 50x^2 + 50y^2 + 98xy$? Khoan—hãy xét hai hàm mất mát có Hessian $H_1 = \begin{bmatrix} 1 & 0 \\ 0 & 100 \end{bmatrix}$ và $H_2 = \begin{bmatrix} 50{,}5 & 49{,}5 \\ 49{,}5 & 50{,}5 \end{bmatrix}$. Hãy so sánh các trị riêng và đường đồng mức của hai hàm này: tại sao gradient descent thông thường lại gặp khó khăn y hệt nhau trên cả hai hàm, dù $H_1$ không có số hạng chéo còn $H_2$ có số hạng chéo rất lớn?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Ma trận $H_2$ có $\operatorname{tr} H_2 = 101$ và $\det H_2 = 50{,}5^2 - 49{,}5^2 = 100 \cdot 1 = 100$, nên $H_2$ có đúng hai trị riêng $\lambda_1 = 100$ và $\lambda_2 = 1$, giống hệt $H_1$! Về hình học, đường đồng mức của $H_2$ chính là đường đồng mức của $H_1$ xoay đi $45^\circ$. Tỷ số điều kiện $\lambda_{\max}/\lambda_{\min} = 100$ như nhau làm thung lũng dẹt như nhau, nên gradient descent bị dao động zig-zag y hệt nhau—sự hiện diện của số hạng chéo chỉ phản ánh góc xoay của hệ trục, không làm thay đổi hình dạng nội tại của hàm mất mát.

</details>

### Bậc 5: Khám phá mở rộng

8. Trong $\mathbb{R}^3$, một dạng toàn phương $q(x_1, x_2, x_3) = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \lambda_3 y_3^2 = 1$ có thể tạo ra những mặt bậc hai nào tuỳ theo dấu của ba trị riêng $(\lambda_1, \lambda_2, \lambda_3)$? Hãy liệt kê các trường hợp (ellipsoid, hyperboloid một tầng, hyperboloid hai tầng, mặt trụ) và kiểm tra một ví dụ có $\lambda_1 > 0 > \lambda_2 \ge \lambda_3$.

**Luyện tập thêm.**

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

$A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ có trị riêng $2$ và $0$. Thực ra $q = (x + y)^2$, nên đường đồng mức là cặp đường thẳng song song $x + y = \pm 1$.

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

**Bài tập 7.** Nhận dạng đường đồng mức $2x^2 + 4xy - y^2 = 1$ bằng định lý trục chính.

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

**Bài tập 10 (nâng cao).** Cho hàm $f(x, y) = x^2 + 4xy + 5y^2 - 2x - 6y + 3$. Tìm điểm dừng $(x_0, y_0)$ và viết $f(x, y)$ theo biến dịch $u = x - x_0$, $v = y - y_0$ để chứng tỏ các đường đồng mức $f(x, y) = c$ ($c > 1$) là các elip đồng tâm.

<details markdown="1">
<summary>Đáp án</summary>

Giải $\nabla f = (2x + 4y - 2,\, 4x + 10y - 6) = (0, 0)$ được điểm dừng $(x_0, y_0) = (-1, 1)$, với $f(-1, 1) = 1$. Khai triển Taylor quanh $(-1, 1)$ cho
$$f(x, y) = 1 + u^2 + 4uv + 5v^2 = 1 + \begin{bmatrix} u & v \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}\begin{bmatrix} u \\ v \end{bmatrix}.$$
Ma trận Hessian $\begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$ có $\operatorname{tr} = 6 > 0$ và $\det = 1 > 0$ nên có hai trị riêng dương. Vậy với $c > 1$, đường đồng mức $f(x, y) = c$ là elip có tâm tại $(-1, 1)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $q(x) = x^TAx$ với $A$ đối xứng; hệ số của $x_ix_j$ ($i \neq j$) chia đôi vào $a_{ij}$ và $a_{ji}$.
- Định lý trục chính: $x = Qy$ biến $q$ thành $\sum\lambda_iy_i^2$; trục chính là vector riêng.
- $q = 1$: elip (hai trị riêng dương, nửa trục $1/\sqrt{\lambda_i}$), hyperbol (trái dấu), suy biến (có trị riêng $0$).
- Gần cực tiểu, hàm mất mát có đường đồng mức là elip theo Hessian.
</div>
