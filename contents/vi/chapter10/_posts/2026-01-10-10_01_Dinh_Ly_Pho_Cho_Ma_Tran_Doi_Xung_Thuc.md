---
layout: post
title: "Định lý phổ cho ma trận đối xứng thực"
chapter: '10'
order: 1
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Ma trận đối xứng thực có mọi trị riêng thực và các vector riêng ứng với trị riêng khác nhau trực giao; luôn có cơ sở trực chuẩn gồm vector riêng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh trị riêng của ma trận đối xứng thực là số thực;
- chứng minh vector riêng ứng với hai trị riêng khác nhau của ma trận đối xứng thì trực giao;
- phát biểu định lý phổ và tìm cơ sở trực chuẩn gồm vector riêng của ma trận đối xứng $2 \times 2$.

</div>

## 1. Bài toán mở đầu

Trong Chương 09, ta gặp hai ma trận "khó chịu": ma trận quay $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ không có trị riêng thực, còn ma trận trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ lại không chéo hóa được. Bây giờ xét ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Các trị riêng của nó là $3$ với vector riêng $(1, 1)$ và $1$ với vector riêng $(1, -1)$. Hai vector riêng này không chỉ độc lập tuyến tính mà còn **vuông góc** với nhau: $(1, 1) \cdot (1, -1) = 0$.

**Câu hỏi:** Điều gì ở cấu trúc $A^T = A$ đảm bảo rằng mọi ma trận đối xứng thực đều có trị riêng thực, các hướng riêng trực giao và luôn chéo hóa được—kể cả khi có trị riêng lặp?

Hiện tượng này không phải ngẫu nhiên: nó đúng với mọi ma trận đối xứng ($A^T = A$). Ma trận đối xứng xuất hiện khắp nơi trong toán học và khoa học dữ liệu—từ ma trận hiệp phương sai, ma trận Hessian trong tối ưu, ma trận độ cứng trong cơ học đến $A^TA$ trong bài toán bình phương tối thiểu.

## 2. Trực giác và Khám phá

### Không xoay, chỉ kéo dãn dọc theo các trục vuông góc

Một biến đổi tuyến tính tổng quát $x \mapsto Mx$ có thể vừa kéo dãn, vừa xoay, vừa làm trượt không gian. Nhưng khi $A^T = A$, ma trận $A$ không tạo ra thành phần "xoay thuần" nào: nếu chọn một hệ trục tọa độ vuông góc (xoay các trục chuẩn đi một góc thích hợp), tác động của $A$ chỉ đơn thuần là **kéo dãn hoặc nén độc lập** dọc theo từng trục đó.

Chìa khóa đại số nằm ở tính chất đối xứng qua tích vô hướng: với mọi $x, y \in \mathbb{R}^n$,

$$
(Ax) \cdot y = (Ax)^T y = x^T A^T y = x^T A y = x \cdot (Ay).
$$

Nói cách khác, $A$ có thể "nhảy" từ vế trái sang vế phải của tích vô hướng mà không thay đổi gì. Chính sự cân bằng này triệt tiêu mọi trị riêng phức (không có phép quay trong mặt phẳng nào ẩn bên trong $A$) và ép các không gian riêng khác nhau phải vuông góc với nhau.

### Tương tác: Vector riêng của ma trận đối xứng

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=sym" title="Minh hoạ: vector riêng của ma trận đối xứng vuông góc" description="Sửa A sao cho a₁₂ = a₂₁: hai hướng riêng luôn vuông góc, trị riêng luôn thực." height="660px" %}

### Video ngắn: Định lý phổ cho ma trận đối xứng thực

{% include reel.html
   src="la-1001-spectral-theorem-symmetric.mp4"
   caption="Trực giác hình học không xoay, không trượt của ma trận đối xứng Aᵀ = A, chứng minh trực giao qua (Ax)·y = x·(Ay), trường hợp trị riêng lặp trong ℝ³ và ứng dụng trục chính PCA." %}

{% include living-textbook.html src="living_textbook_spectral.mp4" caption="Video Living Textbook: Định lý Phổ cho ma trận đối xứng thực (A = Q Λ Q^T) — co giãn thuần túy dọc hai trục chính vuông góc." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận đối xứng thực).** Ma trận vuông $A \in \mathbb{R}^{n \times n}$ được gọi là **đối xứng thực** nếu $A^T = A$, tức $a_{ij} = a_{ji}$ với mọi $i, j$. Tính chất đặc trưng qua tích vô hướng là

$$
(Ax) \cdot y = x \cdot (Ay) \quad \text{với mọi } x, y \in \mathbb{R}^n.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $A$ là ma trận đối xứng thực.

1. Mọi trị riêng của $A$ (kể cả nghiệm phức của đa thức đặc trưng) là số thực.
2. Nếu $Au = \lambda u$, $Av = \mu v$ với $\lambda \neq \mu$ thì $u \cdot v = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Giả sử $Av = \lambda v$ với $v \in \mathbb{C}^n$, $v \neq 0$. Ký hiệu $\bar v$ là liên hợp phức. Vì $A$ thực, $A\bar v = \bar\lambda\bar v$. Tính $\bar v^TAv$ theo hai cách: $\bar v^T(Av) = \lambda\,\bar v^Tv$ và $(A\bar v)^Tv = \bar\lambda\,\bar v^Tv$ (dùng $A^T = A$). Vì $\bar v^Tv = \sum\lvert v_i\rvert^2 > 0$, suy ra $\lambda = \bar\lambda$, tức $\lambda$ thực.

(2) $\lambda(u \cdot v) = (Au) \cdot v = u \cdot (Av) = \mu(u \cdot v)$, nên $(\lambda - \mu)(u \cdot v) = 0$, và vì $\lambda \neq \mu$ ta có $u \cdot v = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý phổ).** Ma trận thực $A$ cỡ $n \times n$ là đối xứng khi và chỉ khi $\mathbb{R}^n$ có một cơ sở trực chuẩn gồm các vector riêng của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Chiều "nếu": nếu $Q$ trực giao có các cột là vector riêng thì $A = Q\Lambda Q^T$ và $A^T = Q\Lambda^TQ^T = A$.

Chiều "chỉ nếu", quy nạp theo $n$. Theo Định lý 1, $A$ có một trị riêng thực $\lambda_1$ với vector riêng đơn vị $q_1$. Gọi $W = q_1^{\perp}$. Với $w \in W$: $(Aw) \cdot q_1 = w \cdot (Aq_1) = \lambda_1(w \cdot q_1) = 0$, nên $A$ biến $W$ vào $W$. Hạn chế của $A$ lên $W$ (có số chiều $n - 1$) vẫn "đối xứng" theo nghĩa $(Ax) \cdot y = x \cdot (Ay)$, nên theo giả thiết quy nạp $W$ có cơ sở trực chuẩn $q_2, \dots, q_n$ gồm vector riêng. Thêm $q_1$ được cơ sở cần tìm.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhận xét về trị riêng lặp.** Ma trận đối xứng **luôn** chéo hóa được, kể cả khi có trị riêng lặp. Khi trị riêng $\lambda$ có bội đại số $m$, không gian riêng của nó có đúng số chiều $m$; ta chọn trong đó một cơ sở trực chuẩn bằng Gram–Schmidt (Bài 07-05). Các vector riêng từ các không gian riêng khác nhau tự động trực giao theo Định lý 1.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm cơ sở trực chuẩn gồm vector riêng của $A = \begin{bmatrix} 1 & 2 \\ 2 & -2 \end{bmatrix}$.

Đa thức đặc trưng là $\det(A - \lambda I) = (\lambda - 1)(\lambda + 2) - 4 = \lambda^2 + \lambda - 6 = (\lambda - 2)(\lambda + 3)$, nên trị riêng là $\lambda_1 = 2$ và $\lambda_2 = -3$.

- Với $\lambda_1 = 2$: $A - 2I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$, chọn vector riêng $v_1 = (2, 1)$.
- Với $\lambda_2 = -3$: $A + 3I = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$, chọn vector riêng $v_2 = (1, -2)$.

Kiểm tra trực giao: $(2, 1) \cdot (1, -2) = 2 - 2 = 0$. Chuẩn hóa hai vector được cơ sở trực chuẩn:

$$
q_1 = \frac{1}{\sqrt{5}}(2, 1), \qquad q_2 = \frac{1}{\sqrt{5}}(1, -2).
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (trị riêng lặp).** Tìm cơ sở trực chuẩn gồm vector riêng của $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} = I + \mathbf{1}\mathbf{1}^T$.

Ta có $A\mathbf{1} = (1 + 3)\mathbf{1} = 4\mathbf{1}$, và với mọi $v \perp \mathbf{1}$ thì $\mathbf{1}^T v = 0$ nên $Av = v + \mathbf{1}(\mathbf{1}^T v) = v$. Vậy trị riêng là $\lambda_1 = 4$ (bội $1$) và $\lambda_2 = 1$ (bội $2$), trong đó không gian riêng $E_1$ là mặt phẳng $x_1 + x_2 + x_3 = 0$.

Chọn hai vector trực giao trong mặt phẳng $x_1 + x_2 + x_3 = 0$ rồi chuẩn hóa (Gram–Schmidt), chẳng hạn:

$$
q_1 = \frac{1}{\sqrt{3}}(1, 1, 1), \qquad q_2 = \frac{1}{\sqrt{2}}(1, -1, 0), \qquad q_3 = \frac{1}{\sqrt{6}}(1, 1, -2).
$$
</div>

## 5. Ứng dụng

Ma trận hiệp phương sai $C$ của một tập dữ liệu là đối xứng. Theo định lý phổ, $C$ có các hướng riêng vuông góc với nhau; đó là các **trục chính** của đám mây điểm, và trị riêng là phương sai của dữ liệu dọc theo từng trục. Đây là nền tảng của phân tích thành phần chính PCA (Chương 11).

Trong cơ học, ma trận quán tính của một vật rắn cũng đối xứng; các hướng riêng của nó là các trục quay chính ("cân bằng") của vật, giúp đơn giản hóa phương trình động lực học vật rắn.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm trị riêng và một cơ sở trực chuẩn gồm vector riêng của $A = \begin{bmatrix} 3 & 2 \\ 2 & 0 \end{bmatrix}$.
2. Cho $A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$. Kiểm tra $v_1 = (1, 1, 1)^T$ và $v_2 = (1, -1, 0)^T$ là các vector riêng của $A$, rồi tìm một vector riêng $v_3$ trực giao với cả $v_1$ và $v_2$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Đa thức đặc trưng $\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1) = 0$, nên $\lambda_1 = 4, \lambda_2 = -1$. Với $\lambda_1 = 4$: $(A - 4I)v = 0 \implies v_1 = (2, 1)$. Với $\lambda_2 = -1$: $(A + I)v = 0 \implies v_2 = (-1, 2)$. Cơ sở trực chuẩn: $q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$, $q_2 = \frac{1}{\sqrt{5}}(-1, 2)^T$.
2. $Av_1 = (2, 2, 2)^T = 2v_1$ (trị riêng $2$); $Av_2 = (-1, 1, 0)^T = -v_2$ (trị riêng $-1$). Vì $A$ đối xứng, $v_3$ thuộc không gian trực giao của $v_1, v_2$: chọn $v_3 = (1, 1, -2)^T$ (trực giao với cả hai, và $Av_3 = (-1, -1, 2)^T = -v_3$).

</details>

### Bậc 2: Hiểu khái niệm

3. Giải thích vì sao một ma trận đối xứng $3 \times 3$ có trị riêng $\lambda = 5$ với bội đại số $2$ không thể có số chiều không gian riêng bằng $1$, khác hẳn với ma trận không đối xứng $\begin{bmatrix} 5 & 1 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 2 \end{bmatrix}$.
4. Giả sử $A$ đối xứng thực có $u = (1, 2, -1)^T$ là vector riêng ứng với $\lambda = 3$. Nếu $v = (2, a, 4)^T$ là vector riêng ứng với $\mu = -1$, thì $a$ phải bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Theo Định lý phổ, $\mathbb{R}^3$ có một cơ sở trực chuẩn gồm $3$ vector riêng của $A$, nên $A$ luôn chéo hóa được; bội hình học luôn bằng bội đại số ($2$). Ngược lại, ma trận tam giác trên đã cho không đối xứng nên có thể bị "thiếu vector riêng" cho trị riêng $5$.
4. Vì $\lambda \neq \mu$ và $A$ đối xứng, $u \cdot v = 0 \implies 1(2) + 2a + (-1)(4) = 0 \implies 2a - 2 = 0 \implies a = 1$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $A$ là ma trận đối xứng thực cỡ $n \times n$ thoả mãn $A^3 = A$. Chứng minh mọi trị riêng của $A$ chỉ có thể thuộc $\{-1, 0, 1\}$, và $A^2$ là phép chiếu vuông góc.
6. Chứng minh rằng nếu $A$ đối xứng thực và $A$ khả nghịch thì $A^{-1}$ cũng là ma trận đối xứng thực có cùng hệ vector riêng với $A$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Nếu $Av = \lambda v$ ($v \neq 0$) thì $A^3 v = \lambda^3 v = Av = \lambda v \implies \lambda^3 = \lambda \implies \lambda \in \{-1, 0, 1\}$. Với mọi $v$, trên cơ sở trực chuẩn vector riêng, $(A^2)$ có các trị riêng $\lambda_i^2 \in \{0, 1\}$ và vẫn đối xứng ($(A^2)^T = (A^T)^2 = A^2$), nên $A^2$ là phép chiếu vuông góc.
6. $(A^{-1})^T = (A^T)^{-1} = A^{-1}$, nên $A^{-1}$ đối xứng. Nếu $Av = \lambda v$ với $\lambda \neq 0$, nhân hai vế với $A^{-1}$ được $v = \lambda A^{-1}v \implies A^{-1}v = \lambda^{-1}v$, tức $v$ cũng là vector riêng của $A^{-1}$ ứng với trị riêng $\lambda^{-1}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một sinh viên phát biểu: "Mọi ma trận vuông $A$ có đủ $n$ trị riêng thực và chéo hóa được thì đều đối xứng." Phát biểu này đúng hay sai? Hãy đối chiếu với Định lý phổ và đưa ra một phản ví dụ $2 \times 2$ nếu sai.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Phát biểu **sai**. Định lý phổ đòi hỏi cơ sở vector riêng phải **trực chuẩn** ($A = Q\Lambda Q^T$), chứ không chỉ độc lập tuyến tính ($A = P\Lambda P^{-1}$). Chẳng hạn $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ có hai trị riêng thực phân biệt $1$ và $2$ nên chéo hóa được, nhưng các vector riêng $(1, 0)$ và $(1, 1)$ không vuông góc với nhau, và $A$ không đối xứng.

</details>

### Bậc 5: Khám phá mở rộng

8. Định lý phổ phát biểu cho ma trận đối xứng thực ($A^T = A$). Điều gì xảy ra nếu ta mở rộng sang ma trận phức **Hermite** ($A^* = \overline{A}^T = A$) hoặc ma trận **phản đối xứng** thực ($A^T = -A$)? Hãy thử nghiệm với một ma trận phản đối xứng $2 \times 2$ và $3 \times 3$ để dự đoán dạng trị riêng và tính trực giao của vector riêng của chúng.

**Luyện tập thêm.**

**Bài tập 1.** Tìm cơ sở trực chuẩn gồm vector riêng của $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\lambda^2 - 7\lambda + 6 = 0$, $\lambda = 6, 1$. Với $6$: $(2, 1)$; với $1$: $(1, -2)$. Cơ sở $\tfrac{1}{\sqrt5}(2, 1)$, $\tfrac{1}{\sqrt5}(1, -2)$.

</details>

**Bài tập 2.** Chứng minh mọi trị riêng của ma trận $2 \times 2$ đối xứng $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ là thực bằng cách xét biệt thức.

<details>
<summary>Đáp án</summary>

Đa thức đặc trưng $\lambda^2 - (a + c)\lambda + (ac - b^2)$ có biệt thức $(a + c)^2 - 4(ac - b^2) = (a - c)^2 + 4b^2 \ge 0$.

</details>

**Bài tập 3.** Ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ có hai vector riêng trực giao không? Điều này có mâu thuẫn với Định lý 1 không?

<details>
<summary>Đáp án</summary>

Vector riêng $(1, 0)$ (ứng với $1$) và $(1, 1)$ (ứng với $3$), không trực giao. Không mâu thuẫn: ma trận không đối xứng.

</details>

**Bài tập 4.** Cho $A$ đối xứng có trị riêng $\lambda_1, \dots, \lambda_n$. Chứng minh $\operatorname{tr}(A^2) = \sum \lambda_i^2 = \sum_{i,j} a_{ij}^2$.

<details>
<summary>Đáp án</summary>

$A^2$ có trị riêng $\lambda_i^2$, nên $\operatorname{tr}(A^2) = \sum\lambda_i^2$. Mặt khác $(A^2)_{ii} = \sum_j a_{ij}a_{ji} = \sum_j a_{ij}^2$ (vì $A$ đối xứng), cộng theo $i$ được $\sum_{i,j}a_{ij}^2$.

</details>

**Bài tập rèn luyện thêm: Ma trận đối xứng & Định lý Phổ (10 bài)**

1. Tìm trị riêng và các vector riêng trực chuẩn của $A = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$.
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
- Trị riêng luôn thực; vector riêng ứng với trị riêng khác nhau trực giao.
- Định lý phổ: $A$ đối xứng $\iff$ có cơ sở trực chuẩn gồm vector riêng; ma trận đối xứng luôn chéo hóa được.
- Ứng dụng: trục chính của dữ liệu (hiệp phương sai), trục quán tính.
</div>
