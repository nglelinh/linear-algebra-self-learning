---
layout: post
title: "Toạ độ thuần nhất và phép tịnh tiến"
chapter: '12'
order: 1
owner: Nguyen Le Linh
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

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Điểm $(x, y) \leftrightarrow (x, y, 1)$; vectơ hướng $\leftrightarrow (x, y, 0)$.
- Tịnh tiến $T(t) = \begin{bmatrix} I & t \\ 0^T & 1 \end{bmatrix}$ là phép trượt tuyến tính trong 3D; phép affine $x \mapsto Mx + t$ là $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$.
- Hợp phép biến đổi là nhân ma trận, phép áp dụng trước đứng bên phải; quay quanh $c$ là $T(c)RT(-c)$.
- Tịnh tiến và quay không giao hoán.
</div>
