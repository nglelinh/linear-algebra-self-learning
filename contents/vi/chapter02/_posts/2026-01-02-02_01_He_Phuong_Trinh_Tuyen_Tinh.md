---
layout: post
title: "Hệ phương trình tuyến tính: cách nhìn theo hàng và theo cột"
chapter: '02'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Viết hệ dưới dạng Ax = b; nghiệm là giao của các đường thẳng, mặt phẳng (theo hàng) hoặc là hệ số của một tổ hợp các cột (theo cột)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một hệ phương trình tuyến tính dưới dạng ma trận $Ax = b$ và dạng ma trận mở rộng $[A \mid b]$;
- giải thích nghiệm theo cách nhìn hàng: giao của các đường thẳng hoặc mặt phẳng;
- giải thích nghiệm theo cách nhìn cột: hệ số để tổ hợp các cột của $A$ thành $b$;
- nhận ra ba khả năng: vô nghiệm, đúng một nghiệm, vô số nghiệm.

</div>

## Ví dụ mở đầu

Xét hệ

$$
\begin{aligned}
2x - y &= 1,\\
x + y &= 5.
\end{aligned}
$$

Cộng hai phương trình được $3x = 6$, nên $x = 2$ và $y = 3$. Bài này không bàn về cách giải (đó là Bài 2.3) mà về cách *nhìn* hệ. Có hai cách nhìn, và cả hai đều dùng suốt khoá học.

## Hệ phương trình tuyến tính và dạng ma trận

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ phương trình tuyến tính).** Một *hệ $m$ phương trình tuyến tính $n$ ẩn* có dạng

$$
\begin{aligned}
a_{11} x_1 + a_{12} x_2 + \cdots + a_{1n} x_n &= b_1,\\
&\ \,\vdots\\
a_{m1} x_1 + a_{m2} x_2 + \cdots + a_{mn} x_n &= b_m,
\end{aligned}
$$

với các hệ số $a_{ij}$ và vế phải $b_i$ là số thực. Một *nghiệm* là một vectơ $x = (x_1, \dots, x_n)$ thoả mọi phương trình. *Tập nghiệm* là tập mọi nghiệm. Hệ gọi là *tương thích* nếu có ít nhất một nghiệm.
</div>

Bảng hệ số $A = [a_{ij}]$ có $m$ hàng và $n$ cột gọi là *ma trận hệ số*. Ghép thêm cột $b$ được *ma trận mở rộng* $[A \mid b]$. Hệ được viết gọn là $Ax = b$, trong đó tích $Ax$ được định nghĩa ở mục 4.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hệ mở đầu có

$$
A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 5 \end{bmatrix}, \quad [A \mid b] = \left[\begin{array}{rr|r} 2 & -1 & 1 \\ 1 & 1 & 5 \end{array}\right].
$$
</div>

## Cách nhìn theo hàng

Mỗi phương trình là một điều kiện. Với hai ẩn, mỗi phương trình là một *đường thẳng* trong mặt phẳng; với ba ẩn, là một *mặt phẳng* trong không gian (Bài 1.3). Nghiệm của hệ là các điểm nằm trên *tất cả* các đường (mặt) đó cùng lúc.

Ở ví dụ mở đầu, đường $2x - y = 1$ đi qua $(0, -1)$ và $(1, 1)$, dốc lên; đường $x + y = 5$ đi qua $(5, 0)$ và $(0, 5)$, dốc xuống. Hai đường cắt nhau tại đúng một điểm $(2, 3)$.

Hai đường thẳng trong mặt phẳng chỉ có ba vị trí: cắt nhau (một nghiệm), song song (vô nghiệm), trùng nhau (vô số nghiệm). Định lý 2 cho thấy điều này đúng cho mọi hệ.

## Cách nhìn theo cột

Viết lại hệ mở đầu theo cột:

$$
x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}.
$$

Câu hỏi bây giờ là: cần bao nhiêu lần cột thứ nhất và bao nhiêu lần cột thứ hai để tổ hợp thành $b$? Đây chính là câu hỏi $b \in \operatorname{span}$ của Bài 1.4. Đáp số $x = 2$, $y = 3$: đi hai lần mũi tên $(2, 1)$ được $(4, 2)$, rồi ba lần mũi tên $(-1, 1)$ được $(1, 5)$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tích ma trận với vectơ).** Cho ma trận $A$ cỡ $m \times n$ với các cột $a_1, \dots, a_n \in \mathbb{R}^m$ và $x \in \mathbb{R}^n$. Ta định nghĩa

$$
Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n .
$$
</div>

Thành phần thứ $i$ của $Ax$ là $a_{i1}x_1 + \cdots + a_{in}x_n$, tức tích vô hướng của hàng $i$ của $A$ với $x$. Như vậy cùng một tích $Ax$ có hai cách tính: theo cột (tổ hợp các cột) và theo hàng (các tích vô hướng). Hai cách nhìn hệ phương trình đến từ đây.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hai cách nhìn là một).** Hệ $Ax = b$ có nghiệm khi và chỉ khi $b$ thuộc span các cột của $A$. Hơn nữa $x$ là nghiệm khi và chỉ khi $x_1, \dots, x_n$ là các hệ số của một cách viết $b = x_1 a_1 + \cdots + x_n a_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Định nghĩa 2, đẳng thức $Ax = b$ chính là đẳng thức $x_1 a_1 + \cdots + x_n a_n = b$. So sánh thành phần thứ $i$ của hai vế, ta được đúng phương trình thứ $i$ của hệ. Vậy hai điều kiện trùng nhau.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Không có đúng hai nghiệm).** Nếu hệ $Ax = b$ có hai nghiệm khác nhau thì nó có vô số nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $Au = b$ và $Av = b$ với $u \ne v$. Với mọi số $t$, đặt $w = u + t(v - u)$. Vì $A(cx + dy) = cAx + dAy$ (kiểm tra trực tiếp từ Định nghĩa 2),

$$
Aw = Au + t(Av - Au) = b + t(b - b) = b .
$$

Các vectơ $w$ khác nhau với các $t$ khác nhau, vì $v - u \ne 0$. Về hình học: cả đường thẳng qua $u$ và $v$ đều là nghiệm.
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 2 (vô nghiệm).** Hệ $x + 2y = 3$, $2x + 4y = 5$. Theo hàng: hai đường thẳng có cùng vectơ pháp tuyến hướng $(1, 2)$ nên song song; nhân phương trình đầu với 2 được $2x + 4y = 6 \ne 5$, nên chúng không trùng nhau. Theo cột: hai cột $(1, 2)$ và $(2, 4)$ cùng phương, span là đường $y = 2x$, còn $b = (3, 5)$ không nằm trên đường đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (ba ẩn).** Hệ

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5
$$

có nghiệm $(1, 2, 3)$ (thay vào để kiểm tra). Theo hàng: ba mặt phẳng trong không gian gặp nhau tại một điểm, giống góc phòng nơi hai bức tường và sàn nhà gặp nhau. Theo cột:

$$
1\begin{bmatrix}1\\2\\1\end{bmatrix} + 2\begin{bmatrix}1\\3\\-1\end{bmatrix} + 3\begin{bmatrix}1\\1\\2\end{bmatrix} = \begin{bmatrix}6\\11\\5\end{bmatrix}.
$$
</div>

## Ứng dụng: đường cong qua các điểm dữ liệu

Tìm parabol $y = ax^2 + bx + c$ đi qua ba điểm $(1, 2)$, $(2, 3)$, $(3, 6)$. Mỗi điểm cho một phương trình tuyến tính với ẩn $a, b, c$:

$$
a + b + c = 2, \qquad 4a + 2b + c = 3, \qquad 9a + 3b + c = 6.
$$

Trừ phương trình đầu khỏi hai phương trình sau: $3a + b = 1$ và $8a + 2b = 4$, tức $4a + b = 2$. Suy ra $a = 1$, $b = -2$, $c = 3$, và parabol là $y = x^2 - 2x + 3$. Phương trình là tuyến tính theo các *hệ số* $a, b, c$ dù đường cong không phải đường thẳng. Đây là ý tưởng của nội suy và của hồi quy (Chương 08): phần mềm vẽ đồ thị, mô hình học máy tuyến tính đều đưa về hệ $Ax = b$.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter02/hang_cot.html" title="Minh hoạ: cách nhìn theo hàng và theo cột" description="Sửa hệ 2 × 2, kéo b: giao điểm hai đường thẳng (trái) và cách pha hai cột thành b (phải)." height="640px" %}

### Video ngắn: Một hệ phương trình, hai cách nhìn

{% include reel.html src="row-column-picture.mp4" caption="Cách nhìn hàng: hai đường thẳng cắt nhau tại nghiệm. Cách nhìn cột: ghép hai cột để được vế phải. Khi hai cột cùng phương, cả hai cách nhìn cùng suy biến. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Viết ma trận hệ số và ma trận mở rộng của hệ $3x - z = 2$, $x + y + z = 0$.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 3 & 0 & -1 \\ 1 & 1 & 1 \end{bmatrix}$, $[A \mid b] = \left[\begin{array}{rrr|r} 3 & 0 & -1 & 2 \\ 1 & 1 & 1 & 0 \end{array}\right]$.

</details>

**Bài tập 2 (cơ bản).** Tính $Ax$ theo cột và theo hàng với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 0 & -1 \end{bmatrix}$, $x = (2, -1)$.

<details>
<summary>Đáp án</summary>

Theo cột: $2(1, 3, 0) - (2, 4, -1) = (0, 2, 1)$. Theo hàng: $1\cdot 2 + 2 \cdot(-1) = 0$, $3 \cdot 2 + 4 \cdot (-1) = 2$, $0 - (-1) = 1$.

</details>

**Bài tập 3 (vận dụng).** Với giá trị nào của $k$ thì hệ $x + 2y = 3$, $2x + 4y = k$ có nghiệm? Khi đó có bao nhiêu nghiệm? Giải thích theo cả hai cách nhìn.

<details>
<summary>Đáp án</summary>

$k = 6$, và khi đó có vô số nghiệm $x = 3 - 2t$, $y = t$. Theo hàng: hai đường thẳng trùng nhau. Theo cột: $b = (3, 6)$ nằm trên đường thẳng sinh bởi hai cột cùng phương.

</details>

**Bài tập 4 (vận dụng).** Tìm parabol $y = ax^2 + bx + c$ qua $(0, 1)$, $(1, 0)$, $(2, 3)$.

<details>
<summary>Đáp án</summary>

$c = 1$; $a + b = -1$; $4a + 2b = 2$. Suy ra $a = 2$, $b = -3$: $y = 2x^2 - 3x + 1$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh $A(cx + dy) = c\,Ax + d\,Ay$ với mọi $x, y \in \mathbb{R}^n$ và số $c, d$ (đã dùng trong Định lý 2).

<details>
<summary>Đáp án</summary>

Theo Định nghĩa 2, $A(cx + dy) = \sum_j (c x_j + d y_j) a_j = c \sum_j x_j a_j + d \sum_j y_j a_j$, dùng Định lý 1 của Bài 1.1.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ $m$ phương trình $n$ ẩn viết gọn là $Ax = b$; ma trận mở rộng là $[A \mid b]$.
- Theo hàng: nghiệm là giao của các đường thẳng hoặc mặt phẳng.
- Theo cột: $Ax = x_1 a_1 + \cdots + x_n a_n$, và hệ có nghiệm khi và chỉ khi $b$ thuộc span các cột.
- Một hệ tuyến tính chỉ có thể vô nghiệm, có đúng một nghiệm, hoặc có vô số nghiệm.
</div>
