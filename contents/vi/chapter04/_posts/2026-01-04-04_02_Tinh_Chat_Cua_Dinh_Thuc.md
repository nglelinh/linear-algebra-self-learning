---
layout: post
title: "Tính chất của định thức"
chapter: '04'
order: 2
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Ba tính chất theo hàng xác định định thức; từ đó tính định thức bằng khử Gauss và nhận biết ma trận khả nghịch."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu ba tính chất cơ bản của định thức theo hàng;
- suy ra tác động của từng phép biến đổi sơ cấp lên định thức;
- tính định thức cấp 4 trở lên bằng khử Gauss;
- dùng định thức để kiểm tra một ma trận có khả nghịch hay không.

</div>

## 1. Bài toán mở đầu

Công thức định thức cấp 3 có $6$ số hạng. Viết tương tự cho cấp 4 sẽ có $4! = 24$ số hạng, và cấp 10 có hơn $3{,}6$ triệu số hạng — hoàn toàn không khả thi để tính trực tiếp. Hãy nhìn vào ma trận tam giác trên:

$$
U = \begin{bmatrix} 2 & 5 & -1 \\ 0 & 3 & 4 \\ 0 & 0 & -1 \end{bmatrix} .
$$

Theo công thức cấp 3, chỉ có số hạng $2 \cdot 3 \cdot (-1) = -6$ còn lại, còn mọi số hạng khác đều chứa ít nhất một số $0$ nằm dưới đường chéo. Bài học này chứng minh điều đó đúng với mọi cấp $n$: định thức của ma trận tam giác luôn bằng tích các phần tử trên đường chéo.

**Câu hỏi:** Nếu ta biết chính xác ba phép biến đổi hàng sơ cấp làm thay đổi định thức như thế nào, liệu ta có thể biến bài toán tính định thức cấp $n$ bất kỳ về khử Gauss đưa ma trận về dạng tam giác rồi nhân đường chéo hay không?

## 2. Trực giác và Khám phá

Hãy hình dung định thức như **thể tích có dấu** của khối hộp dựng trên các hàng (hoặc cột) của ma trận:

- **Tuyến tính theo từng hàng:** Nếu bạn kéo dài một cạnh của khối hộp lên $\alpha$ lần (giữ nguyên các cạnh kia), thể tích tăng lên đúng $\alpha$ lần. Tương tự, thể tích phân phối đối với phép cộng hai cạnh.
- **Đổi dấu khi đổi chỗ hai hàng:** Đổi thứ tự hai cạnh làm đảo ngược định hướng (như soi gương), nên thể tích giữ nguyên độ lớn nhưng đổi dấu.
- **Phép trượt (cộng $k$ lần hàng này vào hàng khác):** Đẩy một cạnh dọc theo hướng song song với một cạnh khác giống như làm nghiêng một chồng bài — đáy và chiều cao không đổi, nên **định thức hoàn toàn không đổi**.
- **Chuẩn hóa:** Khối lập phương đơn vị $I$ có thể tích bằng $1$.

Hãy kéo thanh trượt $k$ trong khung tương tác và xem video ngắn dưới đây để quan sát trực quan tác động của các phép biến đổi hàng lên diện tích hình bình hành:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=shear" title="Minh hoạ: cộng bội cột không đổi định thức" description="Kéo k: hình bình hành bị trượt nhưng diện tích giữ nguyên." height="640px" %}

{% include reel.html src="determinant-properties.mp4" caption="Nhân hàng, cộng k lần hàng khác, đổi chỗ hàng, tuyến tính theo hàng; ma trận tam giác, khử Gauss và vì sao dùng khử Gauss thay cho n! số hạng." %}

## 3. Định nghĩa và Kết quả chính

Ta ký hiệu $r_1, \dots, r_n$ là các hàng của $A$ và viết $\det A = D(r_1, \dots, r_n)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất xác định định thức).** Với mọi $n$, có duy nhất một hàm $D$ trên các ma trận vuông cấp $n$ thoả mãn:

1. **Tuyến tính theo từng hàng.** Khi giữ cố định các hàng khác, $D(\dots, \alpha r + \beta r', \dots) = \alpha D(\dots, r, \dots) + \beta D(\dots, r', \dots)$.
2. **Đổi dấu khi đổi chỗ.** Đổi chỗ hai hàng thì $D$ đổi dấu.
3. **Chuẩn hóa.** $D(I) = 1$.

Hàm này gọi là *định thức*. Với $n = 2, 3$, nó trùng với công thức ở Bài 04-01.
</div>

Ta công nhận sự tồn tại và duy nhất (một cách chứng minh dùng công thức theo hoán vị; Bài 04-03 cho một công thức tường minh khác). Với $n = 2$, bạn có thể kiểm tra trực tiếp ba tính chất cho $ad - bc$.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Nếu $A$ có hai hàng bằng nhau thì $\det A = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đổi chỗ hai hàng bằng nhau, ma trận không đổi nhưng theo tính chất 2 định thức đổi dấu. Vậy $\det A = -\det A$, nên $\det A = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định thức và phép biến đổi hàng).**

1. Đổi chỗ hai hàng: định thức đổi dấu.
2. Nhân một hàng với $c$: định thức nhân với $c$.
3. Cộng $k$ lần hàng $j$ vào hàng $i$ ($i \ne j$): định thức không đổi.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) là tính chất 2, (2) là tính chất 1 với $\beta = 0$. Với (3), theo tính chất 1,

$$
D(\dots, r_i + k r_j, \dots, r_j, \dots) = D(\dots, r_i, \dots, r_j, \dots) + k\, D(\dots, r_j, \dots, r_j, \dots),
$$

và số hạng sau bằng $0$ theo Bổ đề 1.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Ma trận tam giác).** Nếu $U$ là ma trận tam giác (trên hoặc dưới) thì $\det U = u_{11} u_{22} \cdots u_{nn}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $U$ tam giác trên. Nếu mọi $u_{ii} \ne 0$: dùng phép (3) với hàng cuối để khử các phần tử phía trên $u_{nn}$, rồi với hàng $n-1$, … cho tới khi được ma trận đường chéo, định thức không đổi. Theo tính chất 1, rút $u_{11}, \dots, u_{nn}$ ra khỏi từng hàng được $u_{11} \cdots u_{nn} \det I$. Nếu có $u_{ii} = 0$, lấy $i$ lớn nhất như vậy; khử ngược bằng các hàng $i+1, \dots, n$ làm hàng $i$ thành hàng $0$, và định thức có hàng $0$ bằng $0$ (tính chất 1 với $\alpha = 0$). Cả hai vế đều bằng $0$. Trường hợp tam giác dưới làm tương tự.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4.** Ma trận vuông $A$ khả nghịch khi và chỉ khi $\det A \ne 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khử Gauss đưa $A$ về dạng bậc thang $U$. Mỗi bước chỉ nhân định thức với một số khác $0$ (đổi dấu, hoặc nhân với $c \ne 0$, hoặc giữ nguyên), nên $\det A \ne 0 \iff \det U \ne 0$. $U$ là tam giác trên, nên $\det U \ne 0 \iff$ mọi phần tử đường chéo khác $0$ $\iff$ có $n$ phần tử chốt $\iff A$ khả nghịch (Định lý 3 của Bài 03-03).
</div>

### Quy trình tính định thức bằng khử Gauss

Khử Gauss đưa $A$ về dạng tam giác trên $U$, ghi lại số lần đổi chỗ hàng $s$ (và các hệ số rút ra nếu có nhân hàng), rồi tính:

$$
\det A = (-1)^s \times (\text{tích các phần tử chốt}).
$$

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (khử Gauss cấp 4).** Tính định thức của

$$
A = \begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 5 & 3 & 1 \\ 1 & 3 & 4 & 2 \\ 0 & 1 & 2 & 5 \end{bmatrix} .
$$

Thực hiện $R_2 - 2R_1$, $R_3 - R_1$:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & 3 & 2 \\ 0 & 1 & 2 & 5 \end{bmatrix}
\xrightarrow{R_3 - R_2,\ R_4 - R_2}
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 1 & 4 \end{bmatrix}
\xrightarrow{R_4 - \frac{1}{2} R_3}
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 7/2 \end{bmatrix} .
$$

Chỉ dùng phép (3), không đổi chỗ hàng: $\det A = 1 \cdot 1 \cdot 2 \cdot \frac{7}{2} = 7$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (có đổi chỗ hàng).**

$$
\begin{vmatrix} 0 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 1 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 2 & 4 & 1 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & -2 & -3 \end{vmatrix}
= -\begin{vmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & -2 \end{vmatrix}
= -(1 \cdot 2 \cdot (-2)) = 4 .
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (rút nhân tử chung).**

$$
\begin{vmatrix} 3 & 6 & 9 \\ 1 & 0 & 2 \\ 2 & 1 & 1 \end{vmatrix} = 3 \begin{vmatrix} 1 & 2 & 3 \\ 1 & 0 & 2 \\ 2 & 1 & 1 \end{vmatrix} .
$$

Khử: $R_2 - R_1 = (0, -2, -1)$, $R_3 - 2R_1 = (0, -3, -5)$, rồi $R_3 - \frac{3}{2} R_2 = (0, 0, -\frac{7}{2})$. Định thức bằng $3 \cdot 1 \cdot (-2) \cdot (-\frac{7}{2}) = 21$.
</div>

## 5. Ứng dụng

- **Chi phí tính toán trong thư viện số:** Khử Gauss cần khoảng $\frac{2}{3} n^3$ phép tính, trong khi công thức khai triển đầy đủ có $n!$ số hạng. Với $n = 20$: $\frac{2}{3} \cdot 8000 \approx 5300$ phép tính so với $20! \approx 2{,}4 \cdot 10^{18}$ số hạng. Hàm `numpy.linalg.det` thực chất làm đúng việc này: phân rã $PA = LU$ (Bài 03-04) rồi nhân các phần tử đường chéo của $U$, kèm dấu của $P$.
- **Lưu ý thực tế về "gần suy biến":** Định thức không phải thước đo tốt để đánh giá một ma trận có gần suy biến hay không. Ma trận $0{,}1 I$ cấp $20$ có định thức $10^{-20}$ nhưng lại cực kỳ dễ nghịch đảo ($10 I$). Muốn đo mức độ nhạy cảm và gần suy biến trong tính toán số, người ta dùng *số điều kiện* (Chương 11).

## 6. Bài tập và mở rộng

### Tầng 1: Củng cố khái niệm

**Câu 1.** Nếu nhân toàn bộ ma trận $A$ cấp $4$ với $2$ (tức là $2A$), định thức thay đổi thế nào so với $\det A$?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Mỗi hàng trong $4$ hàng đều được nhân với $2$, nên $\det(2A) = 2^4 \det A = 16 \det A$.

</details>

**Câu 2.** Phép biến đổi nào sau đây làm **giữ nguyên** định thức của $A$: (a) đổi chỗ hàng 1 và hàng 2, (b) nhân hàng 3 với $-1$, (c) thay hàng 2 bằng hàng 2 cộng $5$ lần hàng 1?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Phép (c) giữ nguyên định thức (Định lý 2, ý 3). Phép (a) và (b) đều làm đổi dấu định thức.

</details>

### Tầng 2: Thực hành tính toán

**Câu 3.** Dùng khử Gauss tính định thức:
$$\begin{vmatrix} 0 & 1 & 2 \\ 1 & 2 & 1 \\ 2 & 3 & 0 \end{vmatrix}.$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Đổi chỗ hàng 1 và hàng 2 (dấu trừ): $-\begin{vmatrix} 1 & 2 & 1 \\ 0 & 1 & 2 \\ 2 & 3 & 0 \end{vmatrix}$.
Lấy $R_3 - 2R_1$: $-\begin{vmatrix} 1 & 2 & 1 \\ 0 & 1 & 2 \\ 0 & -1 & -2 \end{vmatrix}$.
Lấy $R_3 + R_2$: hàng 3 thành $(0, 0, 0)$, nên định thức bằng $0$.

</details>

**Câu 4.** Tính $\det \begin{bmatrix} 2 & 4 & 6 \\ 1 & 3 & 5 \\ 0 & 2 & 7 \end{bmatrix}$ bằng cách rút nhân tử ở hàng 1 rồi khử Gauss.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Rút $2$ từ hàng 1: $2 \begin{vmatrix} 1 & 2 & 3 \\ 1 & 3 & 5 \\ 0 & 2 & 7 \end{vmatrix}$.
Lấy $R_2 - R_1$: $2 \begin{vmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 2 & 7 \end{vmatrix}$.
Lấy $R_3 - 2R_2$: $2 \begin{vmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 3 \end{vmatrix} = 2 \cdot 1 \cdot 1 \cdot 3 = 6$.

</details>

### Tầng 3: Vận dụng & Mô hình hóa

**Câu 5.** Tìm tất cả giá trị $k$ để ma trận $M = \begin{bmatrix} 1 & 2 & k \\ 2 & 4 & 1 \\ 1 & k & 3 \end{bmatrix}$ khả nghịch.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử: $R_2 - 2R_1 = (0, 0, 1 - 2k)$ và $R_3 - R_1 = (0, k - 2, 3 - k)$. Đổi chỗ $R_2$ và $R_3$ (dấu trừ):
$\det M = -\begin{vmatrix} 1 & 2 & k \\ 0 & k - 2 & 3 - k \\ 0 & 0 & 1 - 2k \end{vmatrix} = -(k - 2)(1 - 2k)$.
Ma trận khả nghịch khi $\det M \ne 0$, tức $k \ne 2$ và $k \ne \frac{1}{2}$.

</details>

### Tầng 4: Chứng minh & Lập luận

**Câu 6.** Cho $A$ là ma trận vuông cấp $n$ có tổng các phần tử trên mỗi hàng đều bằng $0$. Chứng minh rằng $\det A = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nếu cộng tất cả các cột từ cột $2$ đến cột $n$ vào cột $1$ (hoặc nhận xét $A\mathbf{1} = \mathbf{0}$ với $\mathbf{1} = (1, \dots, 1)^T \ne \mathbf{0}$), thì hệ $Ax = 0$ có nghiệm không tầm thường, do đó $A$ không khả nghịch. Theo Định lý 4, $\det A = 0$.

</details>

### Tầng 5: Mở rộng & Khám phá

**Câu 7.** Thử nghiệm trong Python với các ma trận $A_n = 0{,}1 I_n$ với $n = 10, 50, 100, 500$. Tính `numpy.linalg.det(A_n)` và `numpy.linalg.slogdet(A_n)`. Hiện tượng tràn số dưới (underflow) xảy ra khi nào và `slogdet` giải quyết điều đó ra sao?

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tính bằng khử Gauss: $\begin{vmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 2 & 2 \\ 1 & 2 & 3 & 3 \\ 1 & 2 & 3 & 4 \end{vmatrix}$.

<details>
<summary>Đáp án</summary>

Trừ mỗi hàng cho hàng ngay trên nó (từ dưới lên) được ma trận tam giác trên có đường chéo toàn 1. Định thức bằng 1.

</details>

**Bài tập 2 (cơ bản).** Biết $\det A = 5$ với $A$ cấp 3. Tính $\det(2A)$, $\det(-A)$, và định thức của ma trận thu được khi đổi chỗ hàng 1 và hàng 3 của $A$.

<details>
<summary>Đáp án</summary>

$2^3 \cdot 5 = 40$; $(-1)^3 \cdot 5 = -5$; $-5$.

</details>

**Bài tập 3 (vận dụng).** Chứng minh: nếu một hàng của $A$ là tổ hợp tuyến tính của các hàng khác thì $\det A = 0$.

<details>
<summary>Đáp án</summary>

Nếu $r_i = \sum_{j \ne i} c_j r_j$, trừ dần $c_j r_j$ khỏi hàng $i$ (phép (3), định thức không đổi) được hàng 0, nên định thức bằng 0.

</details>

**Bài tập 4 (vận dụng).** Với giá trị nào của $x$ thì $\begin{bmatrix} 1 & 1 & 1 \\ 1 & x & 1 \\ 1 & 1 & x \end{bmatrix}$ không khả nghịch?

<details>
<summary>Đáp án</summary>

Trừ hàng 1 khỏi hai hàng còn lại: đường chéo $1, x - 1, x - 1$. Định thức $(x-1)^2 = 0$ khi $x = 1$.

</details>

**Bài tập 5 (lập trình).** Viết hàm tính định thức bằng khử Gauss có chọn phần tử chốt theo cột (Bài 02-06) và so với `numpy.linalg.det` trên ma trận ngẫu nhiên $100 \times 100$.

<details>
<summary>Đáp án</summary>

Mỗi lần đổi hàng thì đổi dấu một biến `sign`; kết quả là `sign * prod(diag(U))`. Hai kết quả khớp tới khoảng $10^{-12}$ sai số tương đối. Với $n$ lớn, tích có thể tràn số; khi đó dùng tổng logarit, như `numpy.linalg.slogdet`.

</details>

**Bài tập rèn luyện thêm: Tính chất của Định thức (10 bài)**

1. Tính $\det\begin{pmatrix} 101 & 102 & 103 \\ 104 & 105 & 106 \\ 107 & 108 & 109 \end{pmatrix}$ bằng phép trừ hàng.
2. Tính $\det\begin{pmatrix} a & b & c \\ a+x & b+x & c+x \\ a+y & b+y & c+y \end{pmatrix}$.
3. Tính định thức ma trận tam giác khối $\det\begin{pmatrix} 2 & 1 & 5 & 7 \\ 3 & 4 & -1 & 2 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 2 & 8 \end{pmatrix}$.
4. Cho $A$ cỡ $4\times 4$ với $\det(A) = -2$. Tính $\det(-3A)$ và $\det(A^{-1})$.
5. Tìm $x$ để $\det\begin{pmatrix} x & 1 & 1 \\ 1 & x & 1 \\ 1 & 1 & x \end{pmatrix} = 0$.
6. Tính $\det\begin{pmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{pmatrix}$.
7. Chứng minh nếu $A^2 = I$ thì $\det(A) = \pm 1$.
8. Chứng minh nếu $A$ lũy linh ($A^k = 0$) thì $\det(A) = 0$.
9. Tính định thức của ma trận hoán vị đổi chỗ hàng $1$ và hàng $3$ của $I_4$.
10. Biết $\det(AB) = 12$ và $\det(A) = 3$. Tính $\det(B^T A)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. Trừ hàng 1 khỏi hàng 2 và 3 thu được hai hàng tỷ lệ $\implies 0$.
2. Hàng 2 trừ hàng 1 cho $(x, x, x)$, hàng 3 trừ hàng 1 cho $(y, y, y) \implies 0$.
3. $(2\cdot 4 - 3)(1\cdot 8 - 6) = 5 \cdot 2 = 10$.
4. $(-3)^4(-2) = -162$ và $-\frac{1}{2}$.
5. $(x + 2)(x - 1)^2 = 0 \implies x \in \{-2, 1\}$.
6. Cộng các hàng vào hàng 1 rút $3$, rồi khử: $-3$.
7. $(\det A)^2 = \det(I) = 1$.
8. $(\det A)^k = \det(0) = 0 \implies \det A = 0$.
9. $-1$ (1 phép đổi chỗ).
10. $\det(B) = 4 \implies \det(B^T A) = 4 \cdot 3 = 12$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Định thức là hàm duy nhất tuyến tính theo từng hàng, đổi dấu khi đổi chỗ hai hàng, và bằng 1 tại $I$.
- Đổi chỗ hàng: đổi dấu; nhân hàng với $c$: nhân với $c$; cộng bội hàng khác: không đổi.
- Ma trận tam giác: định thức là tích đường chéo. Tính định thức bằng khử Gauss, khoảng $\frac{2}{3} n^3$ phép tính.
- $A$ khả nghịch $\iff \det A \ne 0$.
</div>
