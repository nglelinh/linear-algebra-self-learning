---
layout: post
title: "Toạ độ thuần nhất và phép tịnh tiến"
chapter: '12'
order: 1
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Thêm toạ độ thứ ba bằng 1 để phép tịnh tiến trở thành phép nhân ma trận 3×3, rồi hợp tịnh tiến với quay và co giãn trong một ma trận duy nhất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao phép tịnh tiến không phải ánh xạ tuyến tính trên $\mathbb{R}^2$;
- viết phép tịnh tiến, quay, co giãn bằng ma trận $3 \times 3$ trong toạ độ thuần nhất;
- hợp các phép biến đổi, chẳng hạn quay quanh một điểm bất kỳ, và phân biệt điểm ($w = 1$) với vectơ hướng ($w = 0$).

</div>

## Ví dụ mở đầu

Trong một trò chơi 2D, nhân vật cần được **quay** $90^\circ$ quanh tâm của nó rồi **dời** sang phải $3$ đơn vị. Phép quay là phép nhân ma trận $2 \times 2$ (Bài 06-02). Nhưng phép dời $x \mapsto x + t$ thì không: nó đưa $0$ tới $t \neq 0$, trong khi mọi ánh xạ tuyến tính giữ nguyên gốc. Nếu muốn mọi phép biến đổi là một phép nhân ma trận (để ghép nối, lưu trữ và chạy trên GPU theo cùng một cách), ta cần một mẹo.

## Toạ độ thuần nhất

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Điểm $(x, y) \in \mathbb{R}^2$ có **toạ độ thuần nhất** $(x, y, 1)$. Tổng quát hơn, $(X, Y, W)$ với $W \neq 0$ biểu diễn điểm $(X/W, Y/W)$. Vectơ hướng (hiệu hai điểm) có toạ độ thuần nhất $(x, y, 0)$.
</div>

Phép tịnh tiến theo $t = (t_x, t_y)$ giờ là phép nhân ma trận:

$$
T(t) = \begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad T(t)\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_x \\ y + t_y \\ 1 \end{bmatrix}.
$$

Hình học: đặt mặt phẳng ảnh tại $W = 1$ trong không gian 3 chiều. Ma trận $T(t)$ là một **phép trượt** tuyến tính của $\mathbb{R}^3$, giữ mặt phẳng $W = 1$ và trượt nó đi $t$. Tịnh tiến không tuyến tính trong 2D nhưng tuyến tính trong 3D.

Mọi ánh xạ tuyến tính $2 \times 2$ $M$ (quay, co giãn, trượt, phản xạ) được nhúng thành

$$
\begin{bmatrix} M & 0 \\ 0^T & 1 \end{bmatrix}, \qquad\text{ví dụ}\quad R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix},\quad S(s_x, s_y) = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Phép biến đổi dạng $x \mapsto Mx + t$ gọi là **phép biến đổi affine**; trong toạ độ thuần nhất nó là ma trận $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$.

**Điểm và vectơ.** Với vectơ hướng $(x, y, 0)$, $T(t)$ không làm gì: dời một mũi tên không đổi hướng và độ dài của nó. Còn phép quay vẫn quay nó. Đây là lý do các thư viện đồ họa phân biệt `vec4(p, 1.0)` cho điểm và `vec4(d, 0.0)` cho hướng (pháp tuyến, vận tốc).

## Hợp các phép biến đổi

Vì mọi phép biến đổi giờ là ma trận, hợp các phép biến đổi là **nhân ma trận**, và phép áp dụng **trước** đứng **bên phải**.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (quay quanh một điểm).** Để quay $90^\circ$ quanh điểm $c = (2, 1)$: dời $c$ về gốc, quay, rồi dời lại:

$$
T(c)\,R(90^\circ)\,T(-c) = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Kiểm tra: $(2, 1, 1) \mapsto (-1 + 3, 2 - 1, 1) = (2, 1, 1)$, tâm đứng yên; $(3, 1, 1) \mapsto (2, 2, 1)$, điểm bên phải tâm quay lên trên tâm, đúng phép quay ngược chiều kim đồng hồ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (thứ tự quan trọng).** Với $R = R(90^\circ)$ và $T = T(3, 0)$, xét điểm $p = (1, 0)$. $TRp$: quay được $(0, 1)$, rồi dời được $(3, 1)$. $RTp$: dời được $(4, 0)$, rồi quay được $(0, 4)$. Hai kết quả khác nhau: tịnh tiến và quay không giao hoán.
</div>

## Ứng dụng: đồ thị cảnh trong trò chơi và CAD

Một cảnh đồ họa thường là một cây: thế giới chứa chiếc xe, xe chứa bánh xe, bánh xe chứa các con ốc. Mỗi nút lưu một ma trận $3 \times 3$ (hoặc $4 \times 4$ trong 3D) mô tả vị trí so với nút cha. Vị trí thực của một con ốc là tích các ma trận từ gốc xuống nó: $M_{\text{thế giới}}M_{\text{xe}}M_{\text{bánh}}M_{\text{ốc}}$. Khi xe chạy, chỉ cần đổi một ma trận $M_{\text{xe}}$, mọi bộ phận con đi theo. Không có toạ độ thuần nhất, cách tổ chức gọn gàng này không làm được.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=one" title="Minh hoạ: tịnh tiến bằng ma trận 3 × 3" description="Kéo tịnh tiến, góc quay, tỉ lệ và xem ma trận thuần nhất M." height="640px" %}

### Video ngắn: Tịnh tiến trở thành tuyến tính khi thêm một chiều

{% include reel.html src="homogeneous-lift.mp4" caption="Điểm (x; y) ↔ (x; y; 1): đặt mặt phẳng ảnh ở W = 1. T(3; 0) là phép trượt tuyến tính của R³. Quay 90° quanh c = (2; 1): T(c) R T(−c). Thứ tự quan trọng: quay rồi dời đưa (1; 0) tới (3; 1), dời rồi quay đưa nó tới (0; 4). Bản im lặng." %}

## Bài tập

**Bài tập 1.** Viết ma trận $3 \times 3$ của phép quay $90^\circ$ quanh điểm $(2, 1)$ theo **chiều kim đồng hồ**, và kiểm tra ảnh của $(3, 1)$.

<details>
<summary>Đáp án</summary>

$T(2, 1)R(-90^\circ)T(-2, -1) = \begin{bmatrix} 0 & 1 & 1 \\ -1 & 0 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. $(3, 1) \mapsto (1 + 1, -3 + 3) = (2, 0)$: điểm bên phải tâm đi xuống dưới tâm.

</details>

**Bài tập 2.** Viết ma trận co giãn hệ số $2$ quanh điểm $(1, 1)$ (điểm $(1, 1)$ đứng yên).

<details>
<summary>Đáp án</summary>

$T(1, 1)S(2, 2)T(-1, -1) = \begin{bmatrix} 2 & 0 & -1 \\ 0 & 2 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Kiểm tra: $(1, 1) \mapsto (1, 1)$, $(2, 1) \mapsto (3, 1)$.

</details>

**Bài tập 3.** Tìm nghịch đảo của $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ khi $M$ khả nghịch.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix}$: từ $y = Mx + t$ suy ra $x = M^{-1}y - M^{-1}t$. Với $M$ là phép quay, $M^{-1} = M^T$.

</details>

**Bài tập 4.** Chứng minh tích của hai ma trận affine $\begin{bmatrix} M_1 & t_1 \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M_2 & t_2 \\ 0^T & 1 \end{bmatrix}$ là ma trận affine, và viết nó ra.

<details>
<summary>Đáp án</summary>

Nhân khối: $\begin{bmatrix} M_1M_2 & M_1t_2 + t_1 \\ 0^T & 1 \end{bmatrix}$. Hàng cuối vẫn là $(0, 0, 1)$, nên tích vẫn là affine.

</details>

**Bài tập 5.** Viết ma trận thuần nhất $3 \times 3$ cho phép tịnh tiến theo $(3, -2)$ rồi quay $90^\circ$ ngược chiều kim đồng hồ quanh gốc toạ độ. Tính ảnh của điểm $(1, 4)$ dưới phép hợp này.

<details markdown="1">
<summary>Đáp án</summary>

Phép tịnh tiến đứng bên phải, phép quay đứng bên trái:
$$M = R(90^\circ)T(3, -2) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 3 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 2 \\ 1 & 0 & 3 \\ 0 & 0 & 1 \end{bmatrix}.$$
Áp dụng lên $(1, 4, 1)^T$ được $(-2, 4, 1)^T$, tức điểm $(-2, 4)$.

</details>

**Bài tập 6.** Viết ma trận thuần nhất $3 \times 3$ của phép phản xạ qua đường thẳng $y = x + 1$ (bằng cách tịnh tiến $(0, -1)$, phản xạ qua $y = x$, rồi tịnh tiến lại $(0, 1)$), và kiểm tra trên các điểm $(0, 1)$ và $(1, 0)$.

<details markdown="1">
<summary>Đáp án</summary>

$$M = T(0, 1)\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}T(0, -1) = \begin{bmatrix} 0 & 1 & -1 \\ 1 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}.$$
Kiểm tra: $(0, 1) \mapsto (0, 1)$ (nằm trên trục phản xạ nên bất động), và $(1, 0) \mapsto (-1, 2)$.

</details>

**Bài tập 7.** Tìm ma trận afin $3 \times 3$ biến hình vuông đơn vị $[0, 1]^2$ (các đỉnh $(0, 0), (1, 0), (0, 1), (1, 1)$) thành hình bình hành có bốn đỉnh $(1, 2)$, $(3, 2)$, $(2, 5)$, $(4, 5)$.

<details markdown="1">
<summary>Đáp án</summary>

$(0, 0) \mapsto (1, 2)$ cho $t = (1, 2)^T$. Hai cạnh xuất phát từ $(1, 2)$ là $(3, 2) - (1, 2) = (2, 0)^T$ và $(2, 5) - (1, 2) = (1, 3)^T$, chính là hai cột của $M$. Vậy ma trận là
$$\begin{bmatrix} 2 & 1 & 1 \\ 0 & 3 & 2 \\ 0 & 0 & 1 \end{bmatrix}.$$
Kiểm tra $(1, 1) \mapsto (2+1+1,\, 0+3+2) = (4, 5)$.

</details>

**Bài tập 8.** Xét phép trượt $S_k = \begin{bmatrix} 1 & k & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ và phép tịnh tiến $T(a, b)$. Khi nào $S_k T(a, b) = T(a, b) S_k$?

<details markdown="1">
<summary>Đáp án</summary>

$S_k T(a, b) = \begin{bmatrix} 1 & k & a + kb \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}$, còn $T(a, b) S_k = \begin{bmatrix} 1 & k & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}$. Hai ma trận bằng nhau khi và chỉ khi $kb = 0$, tức $k = 0$ (không trượt) hoặc $b = 0$ (tịnh tiến song song với phương trượt).

</details>

**Bài tập 9.** Trong toạ độ thuần nhất, phân biệt tác động của ma trận afin $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ lên một **điểm** $p = (x, y, 1)^T$ và một **vectơ hướng** $v = (dx, dy, 0)^T$. Chứng minh hiệu hai điểm $p_2 - p_1$ biến đổi như một vectơ hướng.

<details markdown="1">
<summary>Đáp án</summary>

Điểm $p$ biến thành $(Mx + t, 1)^T$ (có cộng $t$), còn vectơ hướng $v$ biến thành $(Mv, 0)^T$ (không bị tịnh tiến). Với hai điểm $p_1, p_2$, ta có $p_2 - p_1 = (x_2 - x_1, y_2 - y_1, 0)^T$ có thành phần thứ ba bằng $0$, và ảnh của hiệu bằng $(Mx_2 + t) - (Mx_1 + t) = M(x_2 - x_1)$: độc lập với $t$.

</details>

**Bài tập 10 (nâng cao).** Tìm điểm bất động $c$ của phép biến đổi afin $y = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}x + \begin{bmatrix} 2 \\ 4 \end{bmatrix}$, rồi viết lại phép biến đổi này dưới dạng một phép quay quanh $c$.

<details markdown="1">
<summary>Đáp án</summary>

Giải $c = Mc + t \iff (I - M)c = t$:
$$\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}c = \begin{bmatrix} 2 \\ 4 \end{bmatrix} \implies c = \begin{bmatrix} -1 \\ 3 \end{bmatrix}.$$
Do đó $y - c = M(x - c)$, tức phép biến đổi chính là phép quay $90^\circ$ ngược chiều kim đồng hồ quanh tâm $c = (-1, 3)$, hay $T(-1, 3)R(90^\circ)T(1, -3)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Điểm $(x, y) \leftrightarrow (x, y, 1)$; vectơ hướng $\leftrightarrow (x, y, 0)$.
- Tịnh tiến $T(t) = \begin{bmatrix} I & t \\ 0^T & 1 \end{bmatrix}$ là phép trượt tuyến tính trong 3D; phép affine $x \mapsto Mx + t$ là $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$.
- Hợp phép biến đổi là nhân ma trận, phép áp dụng trước đứng bên phải; quay quanh $c$ là $T(c)RT(-c)$.
- Tịnh tiến và quay không giao hoán.
</div>
