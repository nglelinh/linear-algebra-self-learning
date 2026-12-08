---
layout: post
title: "Hệ phương trình tuyến tính: cách nhìn theo hàng và theo cột"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Ghi hệ bằng ma trận mở rộng; nghiệm là giao của các đường thẳng, mặt phẳng (theo hàng) hoặc là hệ số của một tổ hợp các cột (theo cột)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận hệ số và ma trận mở rộng $[A \mid b]$ của một hệ phương trình tuyến tính;
- giải thích nghiệm theo cách nhìn hàng: giao của các đường thẳng hoặc mặt phẳng;
- giải thích nghiệm theo cách nhìn cột: hệ số để tổ hợp các cột hệ số thành vế phải $b$;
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

## Hệ phương trình tuyến tính và ma trận mở rộng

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

Bảng hệ số $A = [a_{ij}]$ có $m$ hàng và $n$ cột gọi là *ma trận hệ số*. Ghép thêm cột vế phải $b = (b_1, \dots, b_m)$ được *ma trận mở rộng* $[A \mid b]$. Mỗi hàng của $[A \mid b]$ là một phương trình, mỗi cột (trừ cột cuối) chứa hệ số của một ẩn. Khi nói "hệ $[A \mid b]$" là nói hệ phương trình có ma trận mở rộng này.

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi chú.** Ở Chương 2, ma trận chỉ là **bảng ghi hệ số** để làm phép biến đổi trên hàng. Ta chưa cộng hay nhân ma trận. Nhiều sách viết gọn hệ là $Ax = b$; cách viết này cần phép nhân ma trận với vectơ, sẽ học ở [Bài 3.1]({{ site.baseurl }}/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/).
</div>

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

Gọi $a_1, \dots, a_n \in \mathbb{R}^m$ là các cột của ma trận hệ số ($a_j$ chứa các hệ số của ẩn $x_j$). Cách viết theo cột ở trên là một *phương trình vectơ*: chỉ dùng phép cộng vectơ và nhân vectơ với số của Chương 1.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hai cách nhìn là một).** Bộ số $(x_1, \dots, x_n)$ là nghiệm của hệ $[A \mid b]$ khi và chỉ khi

$$
x_1 a_1 + x_2 a_2 + \cdots + x_n a_n = b .
$$

Do đó hệ có nghiệm khi và chỉ khi $b$ thuộc span các cột $a_1, \dots, a_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cộng vectơ và nhân với số làm theo từng thành phần (Bài 1.1), nên thành phần thứ $i$ của vế trái là $a_{i1}x_1 + \cdots + a_{in}x_n$. Hai vectơ bằng nhau khi mọi thành phần bằng nhau. So sánh thành phần thứ $i$ của hai vế, ta được đúng phương trình thứ $i$ của hệ. Vậy hai điều kiện trùng nhau.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Không có đúng hai nghiệm).** Nếu một hệ tuyến tính có hai nghiệm khác nhau thì nó có vô số nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $u \ne v$ đều là nghiệm. Với mọi số $t$, đặt $w = (1 - t)u + t v$. Xét phương trình thứ $i$:

$$
\sum_{j} a_{ij} w_j = (1 - t)\sum_{j} a_{ij} u_j + t \sum_{j} a_{ij} v_j = (1 - t) b_i + t b_i = b_i .
$$

Vậy $w$ thoả mọi phương trình. Các vectơ $w = u + t(v - u)$ khác nhau với các $t$ khác nhau, vì $v - u \ne 0$. Về hình học: cả đường thẳng qua $u$ và $v$ đều là nghiệm.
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

Trừ phương trình đầu khỏi hai phương trình sau: $3a + b = 1$ và $8a + 2b = 4$, tức $4a + b = 2$. Suy ra $a = 1$, $b = -2$, $c = 3$, và parabol là $y = x^2 - 2x + 3$. Phương trình là tuyến tính theo các *hệ số* $a, b, c$ dù đường cong không phải đường thẳng. Đây là ý tưởng của nội suy và của hồi quy (Chương 08): phần mềm vẽ đồ thị, mô hình học máy tuyến tính đều đưa về một hệ phương trình tuyến tính như thế.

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

**Bài tập 2 (cơ bản).** Viết hệ $x + 2y = 0$, $3x + 4y = 2$, $-y = 1$ dưới dạng phương trình vectơ theo cột. Hệ có nghiệm không?

<details>
<summary>Đáp án</summary>

$x(1, 3, 0) + y(2, 4, -1) = (0, 2, 1)$. Phương trình ba cho $y = -1$, phương trình một cho $x = 2$, và phương trình hai đúng: $6 - 4 = 2$. Vậy hệ có nghiệm $(2, -1)$, tức $(0, 2, 1) = 2(1, 3, 0) - (2, 4, -1)$ thuộc span hai cột.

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

**Bài tập 5 (nâng cao).** Cho $u, v$ là hai nghiệm của hệ $[A \mid b]$. Chứng minh $(1 - t)u + tv$ là nghiệm với mọi $t$, nhưng $u + v$ không phải nghiệm nếu $b \ne 0$.

<details>
<summary>Đáp án</summary>

Phần đầu là chứng minh của Định lý 2. Với $u + v$: phương trình thứ $i$ cho $\sum_j a_{ij}(u_j + v_j) = b_i + b_i = 2b_i$. Vì $b \ne 0$ nên có $b_i \ne 0$, khi đó $2b_i \ne b_i$, nên $u + v$ không thoả phương trình thứ $i$.

</details>

**Bài tập 6 (cơ bản).** Chuyển ma trận mở rộng sau thành hệ phương trình tuyến tính:
$$\left[\begin{array}{ccc|c} 2 & -1 & 0 & 4 \\ 0 & 3 & 5 & -2 \\ 1 & 1 & -2 & 0 \end{array}\right].$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$\begin{cases} 2x_1 - x_2 = 4, \\ 3x_2 + 5x_3 = -2, \\ x_1 + x_2 - 2x_3 = 0. \end{cases}$$

</details>

**Bài tập 7 (cơ bản).** Viết phương trình vectơ $x_1 \begin{bmatrix} 1 \\ 2 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 0 \end{bmatrix}$ thành hệ phương trình tuyến tính và giải tìm $(x_1, x_2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ là $x_1 - 3x_2 = 7$ và $2x_1 + x_2 = 0$. Từ $x_2 = -2x_1$, thay vào phương trình đầu: $x_1 + 6x_1 = 7 \implies x_1 = 1$, $x_2 = -2$.

</details>

**Bài tập 8 (vận dụng).** Mô tả bằng hình học (theo cách nhìn theo hàng) tập nghiệm của hệ $x + y + z = 2$ và $2x + 2y + 2z = 5$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hai phương trình biểu diễn hai mặt phẳng song song phân biệt trong $\mathbb{R}^3$ (cùng vectơ pháp tuyến $(1, 1, 1)$ nhưng hằng số vế phải khác nhau sau khi rút gọn: $x + y + z = 2$ và $x + y + z = 2.5$). Chúng không cắt nhau nên hệ **vô nghiệm**.

</details>

**Bài tập 9 (vận dụng).** Tìm đường thẳng $y = ax + b$ đi qua hai điểm $(1, 3)$ và $(4, -3)$ bằng cách lập hệ phương trình cho $(a, b)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ: $a + b = 3$ và $4a + b = -3$. Trừ hai phương trình được $3a = -6 \implies a = -2$, suy ra $b = 5$. Đường thẳng là $y = -2x + 5$.

</details>

**Bài tập 10 (vận dụng).** Cho hệ $Ax = b$. Theo cách nhìn theo cột, khi nào hệ $Ax = b$ có nghiệm?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ $Ax = b$ có nghiệm khi và chỉ khi vectơ vế phải $b$ là một tổ hợp tuyến tính của các cột của $A$, tức $b \in \operatorname{span}\{a_1, \dots, a_n\}$.

</details>

**Bài tập 11 (nâng cao).** Tìm đa thức bậc ba $p(x) = ax^3 + bx^2 + cx + d$ đi qua bốn điểm $(0, 1)$, $(1, 2)$, $(-1, 0)$, $(2, 9)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thay $x = 0 \implies d = 1$. Với $x = 1$ và $x = -1$:
$a + b + c + 1 = 2 \implies a + b + c = 1$ và $-a + b - c + 1 = 0 \implies -a + b - c = -1$.
Cộng hai phương trình cho $2b = 0 \implies b = 0$, nên $a + c = 1$.
Thay $x = 2$: $8a + 4(0) + 2c + 1 = 9 \implies 4a + c = 4$.
Trừ $a + c = 1$ cho $3a = 3 \implies a = 1$, $c = 0$. Vậy $p(x) = x^3 + 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ $m$ phương trình $n$ ẩn được ghi bằng ma trận mở rộng $[A \mid b]$, một bảng hệ số để làm phép biến đổi trên hàng.
- Theo hàng: nghiệm là giao của các đường thẳng hoặc mặt phẳng.
- Theo cột: hệ chính là phương trình vectơ $x_1 a_1 + \cdots + x_n a_n = b$, và hệ có nghiệm khi và chỉ khi $b$ thuộc span các cột.
- Cách viết gọn $Ax = b$ (tích ma trận với vectơ) học ở Bài 3.1.
- Một hệ tuyến tính chỉ có thể vô nghiệm, có đúng một nghiệm, hoặc có vô số nghiệm.
</div>
