---
layout: post
title: "Định thức cấp 2 và cấp 3 qua diện tích và thể tích"
chapter: '04'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "det A là hệ số co giãn diện tích (thể tích) có dấu của phép biến đổi x ↦ Ax; công thức cấp 2, cấp 3 và tích hỗn tạp."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính định thức cấp 2 và cấp 3;
- giải thích $\lvert \det A \rvert$ là diện tích hình bình hành (thể tích khối hộp) dựng trên các cột của $A$;
- giải thích dấu của định thức qua định hướng: có lật hình hay không;
- dùng định thức để tính diện tích tam giác và kiểm tra ba vectơ đồng phẳng.

</div>

## Ví dụ mở đầu

Ma trận $A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$ biến hình vuông đơn vị (cạnh $e_1, e_2$) thành hình bình hành có cạnh là hai cột $(3, 1)$ và $(1, 2)$. Diện tích hình bình hành là bao nhiêu?

Vẽ hình chữ nhật $4 \times 3$ bao quanh nó (các đỉnh $(0,0)$, $(3,1)$, $(4,3)$, $(1,2)$). Phần thừa gồm hai tam giác vuông $3 \times 1$, hai tam giác vuông $1 \times 2$, và hai hình vuông $1 \times 1$ ở góc: tổng $3 + 2 + 2 = 7$. Diện tích hình bình hành là $12 - 7 = 5$. Con số $3 \cdot 2 - 1 \cdot 1 = 5$ chính là định thức của $A$. Vì mọi ô vuông nhỏ trên lưới đều biến thành hình bình hành cùng hình dạng, *mọi* hình bị $A$ phóng to diện tích đúng 5 lần.

## Định thức cấp 2

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Định thức cấp 2).** Với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$,

$$
\det A = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Diện tích).** Diện tích hình bình hành dựng trên hai cột $u = (a, c)$ và $v = (b, d)$ của $A$ bằng $\lvert \det A \rvert$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Diện tích bằng đáy nhân chiều cao: $\lVert u \rVert \cdot \lVert v \rVert \sin\theta$, với $\theta$ là góc giữa $u$ và $v$. Bình phương và dùng $\sin^2\theta = 1 - \cos^2\theta$ cùng $u \cdot v = \lVert u \rVert \lVert v \rVert \cos\theta$:

$$
S^2 = \lVert u \rVert^2 \lVert v \rVert^2 - (u \cdot v)^2 = (a^2 + c^2)(b^2 + d^2) - (ab + cd)^2 .
$$

Khai triển, các số hạng $a^2b^2$ và $c^2d^2$ triệt tiêu, còn lại $a^2 d^2 + b^2 c^2 - 2abcd = (ad - bc)^2$. Vậy $S = \lvert ad - bc \rvert$.
</div>

### Dấu của định thức

Dấu cho biết *định hướng*. Nếu đi từ $u$ tới $v$ theo góc nhỏ hơn $180^\circ$ là ngược chiều kim đồng hồ (như từ $e_1$ tới $e_2$), thì $\det A > 0$: phép biến đổi giữ nguyên định hướng. Nếu là cùng chiều kim đồng hồ thì $\det A < 0$: hình bị lật như soi gương. Đổi chỗ hai cột làm đổi dấu: $\begin{vmatrix} 1 & 3 \\ 2 & 1 \end{vmatrix} = -5$.

Khi $\det A = 0$, hai cột cùng phương, hình bình hành dẹt thành đoạn thẳng, và $A$ ép cả mặt phẳng xuống một đường thẳng. Đúng như Bài 3.3: $A$ khả nghịch khi và chỉ khi $\det A \ne 0$.

## Định thức cấp 3

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Định thức cấp 3).** Với $A = [a_{ij}]$ cấp 3,

$$
\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31}) .
$$
</div>

Khai triển ra được sáu số hạng: ba tích theo các "đường chéo xuống" mang dấu cộng, ba tích theo "đường chéo lên" mang dấu trừ (quy tắc Sarrus). Quy tắc Sarrus chỉ đúng cho cấp 3; Bài 4.3 cho cách tổng quát.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Thể tích và tích hỗn tạp).** Gọi $u, v, w$ là ba cột của $A$. Khi đó

$$
\det A = u \cdot (v \times w),
$$

và $\lvert \det A \rvert$ là thể tích khối hộp (hình hộp xiên) dựng trên $u, v, w$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $v \times w$ theo Định nghĩa 4 của Bài 1.3 rồi nhân vô hướng với $u = (a_{11}, a_{21}, a_{31})$; so sánh với khai triển của $\det A$ (đã sắp lại theo cột đầu) thấy hai biểu thức trùng nhau. Về thể tích: đáy là hình bình hành dựng trên $v, w$, có diện tích $\lVert v \times w \rVert$ (công nhận, sẽ thấy lại ở Bài 4.5). Vectơ $v \times w$ vuông góc với đáy, nên chiều cao là độ dài hình chiếu của $u$ lên hướng đó, bằng $\lvert u \cdot (v \times w) \rvert / \lVert v \times w \rVert$. Nhân đáy với chiều cao được $\lvert u \cdot (v \times w) \rvert$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $B = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$:

$$
\det B = 1(1 \cdot 1 - 3 \cdot 0) - 2(0 \cdot 1 - 3 \cdot 2) + 0 = 1 + 12 = 13 .
$$

Phép biến đổi $x \mapsto Bx$ biến khối lập phương đơn vị thành khối hộp có thể tích 13 và giữ nguyên định hướng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (ba vectơ đồng phẳng).** Ba vectơ $(1, 2, 3)$, $(4, 5, 6)$, $(7, 8, 9)$ ở Bài 1.5 cho

$$
\begin{vmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{vmatrix} = 1(45 - 48) - 4(18 - 24) + 7(12 - 15) = -3 + 24 - 21 = 0 .
$$

Khối hộp dẹt, thể tích 0: ba vectơ nằm trên cùng một mặt phẳng qua gốc, tức phụ thuộc tuyến tính.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (diện tích tam giác).** Tam giác có đỉnh $P = (1, 1)$, $Q = (4, 2)$, $R = (2, 5)$. Hai cạnh từ $P$ là $Q - P = (3, 1)$ và $R - P = (1, 4)$. Tam giác bằng nửa hình bình hành, nên

$$
S = \tfrac12 \left\lvert \begin{vmatrix} 3 & 1 \\ 1 & 4 \end{vmatrix} \right\rvert = \tfrac12 \cdot 11 = 5.5 .
$$

Định thức dương: đi $P \to Q \to R$ là ngược chiều kim đồng hồ.
</div>

## Ứng dụng: diện tích đa giác và kiểm tra hướng trong đồ hoạ

Cắt một đa giác thành các tam giác chung đỉnh $P$ và cộng diện tích có dấu, ta được *công thức dây giày* (shoelace) tính diện tích của đa giác từ toạ độ các đỉnh. Phần mềm bản đồ dùng công thức này để tính diện tích thửa đất.

Dấu của định thức $2 \times 2$ là phép kiểm tra cơ bản trong hình học tính toán: điểm $R$ nằm bên trái hay bên phải đường đi $P \to Q$. Các thuật toán bao lồi, kiểm tra hai đoạn thẳng có cắt nhau, và việc loại bỏ các mặt quay lưng lại camera trong đồ hoạ 3D (back-face culling) đều dựa trên dấu này.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=det" title="Minh hoạ: định thức là hệ số phóng diện tích" description="Kéo hai cột của A: ô vuông đơn vị thành hình bình hành có diện tích ∣det A∣; chữ F bị lật khi det A < 0." height="640px" %}

### Video ngắn: Định thức là hệ số co giãn diện tích

{% include reel.html src="determinant-area.mp4" caption="Ô vuông đơn vị biến thành hình bình hành dựng từ hai cột; diện tích có dấu chính là det. Hai cột thẳng hàng thì det = 0, đổi chỗ hai cột thì hình lật và det đổi dấu. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Tính $\begin{vmatrix} 2 & -3 \\ 4 & 5 \end{vmatrix}$ và $\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{vmatrix}$.

<details>
<summary>Đáp án</summary>

$10 + 12 = 22$. Định thức cấp 3 bằng $1(50 - 48) - 2(40 - 42) + 3(32 - 35) = 2 + 4 - 9 = -3$.

</details>

**Bài tập 2 (cơ bản).** Tính diện tích tam giác có đỉnh $(0, 0)$, $(5, 1)$, $(2, 4)$.

<details>
<summary>Đáp án</summary>

$\tfrac12 \lvert 5 \cdot 4 - 1 \cdot 2 \rvert = 9$.

</details>

**Bài tập 3 (vận dụng).** Tìm $t$ để $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, t)$ đồng phẳng. So với Ví dụ 3 của Bài 1.5.

<details>
<summary>Đáp án</summary>

Định thức bằng $-1 - t$, bằng 0 khi $t = -1$, khớp với Bài 1.5.

</details>

**Bài tập 4 (vận dụng).** Phép quay góc $\theta$ và phép phản xạ qua trục $x$ có định thức bao nhiêu? Giải thích bằng hình học.

<details>
<summary>Đáp án</summary>

Quay: $\cos^2\theta + \sin^2\theta = 1$, giữ diện tích và định hướng. Phản xạ $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$: $-1$, giữ diện tích nhưng lật hình.

</details>

**Bài tập 5 (nâng cao).** Chứng minh ba điểm $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ thẳng hàng khi và chỉ khi $\begin{vmatrix} 1 & x_1 & y_1 \\ 1 & x_2 & y_2 \\ 1 & x_3 & y_3 \end{vmatrix} = 0$.

<details>
<summary>Đáp án</summary>

Khai triển (hoặc trừ hàng 1 khỏi hai hàng còn lại) cho định thức bằng $(x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1)$, tức hai lần diện tích có dấu của tam giác. Tam giác suy biến khi và chỉ khi ba điểm thẳng hàng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$; cấp 3 có công thức sáu số hạng, $\det[u\ v\ w] = u \cdot (v \times w)$.
- $\lvert \det A \rvert$ là diện tích (thể tích) của hình dựng trên các cột, và là hệ số co giãn diện tích của $x \mapsto Ax$.
- Dấu cho biết phép biến đổi giữ hay lật định hướng; $\det A = 0$ khi các cột phụ thuộc tuyến tính.
</div>
