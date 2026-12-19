---
layout: post
title: "Tọa độ thuần nhất và phép tịnh tiến"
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
- viết phép tịnh tiến, quay, co giãn bằng ma trận $3 \times 3$ trong tọa độ thuần nhất;
- hợp các phép biến đổi, chẳng hạn quay quanh một điểm bất kỳ, và phân biệt điểm ($w = 1$) với vector hướng ($w = 0$).

</div>

## 1. Bài toán mở đầu

Trong một trò chơi 2D, nhân vật cần được **quay** $90^\circ$ quanh tâm của nó rồi **dời** sang phải $3$ đơn vị. Phép quay là phép nhân ma trận $2 \times 2$ (Bài 06-02). Nhưng phép dời $x \mapsto x + t$ thì không: nó đưa $0$ tới $t \neq 0$, trong khi mọi ánh xạ tuyến tính đều giữ nguyên gốc tọa độ. Nếu muốn mọi phép biến đổi đều viết được thành phép nhân ma trận — để ghép nối, lưu trữ và chạy đồng nhất trên GPU — ta cần một biểu diễn mới.

**Câu hỏi:** Làm thế nào biến phép tịnh tiến phi tuyến trong $\mathbb{R}^2$ thành một phép nhân ma trận, đồng thời vẫn phân biệt được vị trí của một điểm với hướng của một vector?

## 2. Trực giác và Khám phá

Ý chính là nhúng mặt phẳng $\mathbb{R}^2$ vào không gian ba chiều $\mathbb{R}^3$ ở độ cao $W = 1$. Khi đó, mỗi điểm $(x, y) \in \mathbb{R}^2$ ứng với điểm $(x, y, 1)$ trên mặt phẳng $W = 1$. Một phép **trượt** (shear) tuyến tính trong $\mathbb{R}^3$ giữ nguyên tọa độ $W = 1$ nhưng cộng thêm $t_x \cdot W$ vào $x$ và $t_y \cdot W$ vào $y$ — trên mặt phẳng $W = 1$, hiệu ứng đúng bằng phép tịnh tiến $(x, y) \mapsto (x + t_x, y + t_y)$!

Ngược lại, một **vector hướng** (hiệu của hai điểm) nằm song song với mặt phẳng $W = 0$, nên thành phần thứ ba bằng $0$. Vì $0 \cdot t_x = 0$, phép trượt $3 \times 3$ tự động bỏ qua vector hướng: dời một mũi tên không làm thay đổi hướng hay độ dài của nó.

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=one" title="Minh hoạ: tịnh tiến bằng ma trận 3 × 3" description="Kéo tịnh tiến, góc quay, tỷ lệ và xem ma trận thuần nhất M." height="640px" %}

### Video ngắn: Tịnh tiến trở thành tuyến tính khi thêm một chiều

{% include reel.html src="homogeneous-lift.mp4" caption="Điểm (x; y) ↔ (x; y; 1): đặt mặt phẳng ảnh ở W = 1. T(3; 0) là phép trượt tuyến tính của R³. Quay 90° quanh c = (2; 1): T(c) R T(−c). Thứ tự quan trọng: quay rồi dời đưa (1; 0) tới (3; 1), dời rồi quay đưa nó tới (0; 4). Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tọa độ thuần nhất).** Điểm $(x, y) \in \mathbb{R}^2$ có **tọa độ thuần nhất** chuẩn tắc là $(x, y, 1)$. Tổng quát hơn, bộ ba $(X, Y, W)$ với $W \neq 0$ biểu diễn điểm $(X/W, Y/W)$. Vector hướng (hiệu hai điểm) có tọa độ thuần nhất là $(x, y, 0)$.
</div>

Với biểu diễn này, phép tịnh tiến theo vector $t = (t_x, t_y)$ trở thành phép nhân ma trận:

$$
T(t) = \begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad T(t)\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_x \\ y + t_y \\ 1 \end{bmatrix}.
$$

Mọi ánh xạ tuyến tính $2 \times 2$ $M$ (quay, co giãn, trượt, phản xạ) được nhúng vào không gian thuần nhất dưới dạng khối:

$$
\begin{bmatrix} M & 0 \\ 0^T & 1 \end{bmatrix}, \qquad\text{ví dụ}\quad R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix},\quad S(s_x, s_y) = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phép biến đổi affine).** Phép biến đổi dạng $x \mapsto Mx + t$ trên $\mathbb{R}^2$ gọi là **phép biến đổi affine**. Trong tọa độ thuần nhất, nó được biểu diễn bởi ma trận $3 \times 3$:

$$
A = \begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính đóng và phân biệt điểm – vector).**
1. Tích của hai ma trận affine là một ma trận affine:
   $$\begin{bmatrix} M_1 & t_1 \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M_2 & t_2 \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} M_1M_2 & M_1t_2 + t_1 \\ 0^T & 1 \end{bmatrix}.$$
2. Trên vector hướng $v = (x, y, 0)^T$, ma trận $A$ tác động như $Av = (Mx, 0)^T$ (không chịu ảnh hưởng của tịnh tiến $t$). Trên điểm $p = (x, y, 1)^T$, $Ap = (Mx + t, 1)^T$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nhân khối trực tiếp cho hàng cuối của tích là $0^T M_2 + 1 \cdot 0^T = 0^T$ và phần tử góc dưới phải là $0^T t_2 + 1 \cdot 1 = 1$, còn khối trên trái là $M_1 M_2$ và cột phải trên là $M_1 t_2 + t_1$. Với vector hướng $v = (x, y, 0)^T$, cột cuối nhân với $0$ nên $t$ triệt tiêu hoàn toàn, chỉ còn $Mx$.
</div>

Vì mọi phép biến đổi đều là ma trận, hợp các phép biến đổi chính là **nhân ma trận**, trong đó phép áp dụng **trước** đứng ở **bên phải**. Đây là lý do các thư viện đồ họa phân biệt `vec4(p, 1.0)` cho điểm và `vec4(d, 0.0)` cho hướng (pháp tuyến, vận tốc).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Quay quanh một điểm).** Để quay $90^\circ$ ngược chiều kim đồng hồ quanh điểm $c = (2, 1)$: ta dời $c$ về gốc, quay quanh gốc, rồi dời ngược lại $c$:

$$
T(c)\,R(90^\circ)\,T(-c) = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Kiểm tra: $(2, 1, 1)^T \mapsto (-1 + 3, 2 - 1, 1)^T = (2, 1, 1)^T$, tâm $c$ đứng yên; $(3, 1, 1)^T \mapsto (2, 2, 1)^T$, điểm bên phải tâm quay lên ngay phía trên tâm, đúng phép quay ngược chiều kim đồng hồ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thứ tự nhân ma trận rất quan trọng).** Với $R = R(90^\circ)$ và $T = T(3, 0)$, xét điểm $p = (1, 0)$.
- Tính $TRp$: quay trước được $(0, 1)$, rồi dời sang phải $3$ đơn vị được $(3, 1)$.
- Tính $RTp$: dời trước được $(4, 0)$, rồi quay $90^\circ$ được $(0, 4)$.

Hai kết quả khác nhau vì phép tịnh tiến và phép quay không giao hoán: $TR \neq RT$.
</div>

## 5. Ứng dụng

**Đồ thị cảnh trong trò chơi và CAD.** Một cảnh đồ họa thường được tổ chức thành một cây phân cấp (scene graph): thế giới chứa chiếc xe, xe chứa bánh xe, bánh xe chứa các con ốc. Mỗi nút lưu một ma trận $3 \times 3$ (hoặc $4 \times 4$ trong 3D) mô tả vị trí tương đối so với nút cha. Vị trí thực của một con ốc trong thế giới là tích các ma trận từ gốc xuống tới nó:

$$
M_{\text{ốc trong thế giới}} = M_{\text{thế giới}}\,M_{\text{xe}}\,M_{\text{bánh}}\,M_{\text{ốc}}.
$$

Khi chiếc xe di chuyển, lập trình viên chỉ cần cập nhật duy nhất một ma trận $M_{\text{xe}}$, toàn bộ bánh xe và các con ốc con tự động đi theo. Không có tọa độ thuần nhất, cách tổ chức phân cấp gọn gàng này không thể thực hiện chỉ bằng phép nhân ma trận.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Viết ma trận thuần nhất $3 \times 3$ biểu diễn phép tịnh tiến theo $t = (-4, 5)$, rồi tính ảnh của điểm $p = (2, 1)$ và vector hướng $v = (2, 1, 0)^T$.

<details markdown="1">
<summary>Đáp án</summary>

$$T(-4, 5) = \begin{bmatrix} 1 & 0 & -4 \\ 0 & 1 & 5 \\ 0 & 0 & 1 \end{bmatrix}.$$
Ảnh của điểm $(2, 1, 1)^T$ là $(-2, 6, 1)^T$, tức điểm $(-2, 6)$. Ảnh của vector hướng $(2, 1, 0)^T$ vẫn là $(2, 1, 0)^T$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Một điểm trong tọa độ thuần nhất được cho bởi $(6, -9, 3)^T$. Điểm tương ứng trên mặt phẳng $\mathbb{R}^2$ là gì? Nếu nhân cả ba thành phần với $-2$ để được $(-12, 18, -6)^T$ thì điểm trên $\mathbb{R}^2$ có thay đổi không?

<details markdown="1">
<summary>Đáp án</summary>

Chia cho thành phần thứ ba $W = 3$: $(6/3, -9/3) = (2, -3)$. Khi nhân với $-2$, điểm trở thành $(-12/(-6), 18/(-6)) = (2, -3)$ — hoàn toàn không thay đổi. Trong tọa độ thuần nhất, mọi bội khác $0$ của $(X, Y, W)$ đều biểu diễn cùng một điểm trong $\mathbb{R}^2$.

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng mọi ma trận affine $A = \begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ với $M$ khả nghịch đều khả nghịch, và công thức nghịch đảo là $\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân trực tiếp hai ma trận:
$$\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}\begin{bmatrix} M^{-1} & -M^{-1}t \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} MM^{-1} & -MM^{-1}t + t \\ 0^T & 1 \end{bmatrix} = \begin{bmatrix} I & 0 \\ 0^T & 1 \end{bmatrix} = I_3.$$
Tương tự khi nhân theo thứ tự ngược lại, nên ma trận trên chính là $A^{-1}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** Một học viên muốn phóng to hình gấp $3$ lần quanh tâm $c = (1, 2)$ và viết $S(3, 3)T(-1, -2)$ (quên bước $T(1, 2)$ ở ngoài cùng bên trái). Hãy chỉ ra lỗi sai hình học của ma trận này đối với chính tâm $c$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu quên $T(1, 2)$, tâm $c = (1, 2)$ bị đưa về gốc $(0, 0)$ bởi $T(-1, -2)$, rồi $S(3, 3)$ giữ nguyên $(0, 0)$ thay vì trả tâm về lại $(1, 2)$. Do đó tâm phóng to bị kéo lệch về gốc tọa độ thay vì đứng yên tại $c$.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Thử biểu diễn một phép **chiếu phối cảnh 1D** từ mặt phẳng $(x, z)$ lên đường thẳng $z = 1$ bằng ma trận $2 \times 2$ trên tọa độ thuần nhất $(x, z)^T$ rồi chia cho thành phần thứ hai. Điều gì xảy ra với các điểm có $z = 0$?

---

**Luyện tập thêm.** Các bài tập dưới đây giúp củng cố kỹ năng thiết lập ma trận thuần nhất, tìm nghịch đảo và hợp các phép biến đổi affine.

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

**Bài tập 5.** Viết ma trận thuần nhất $3 \times 3$ cho phép tịnh tiến theo $(3, -2)$ rồi quay $90^\circ$ ngược chiều kim đồng hồ quanh gốc tọa độ. Tính ảnh của điểm $(1, 4)$ dưới phép hợp này.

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

**Bài tập 9.** Trong tọa độ thuần nhất, phân biệt tác động của ma trận afin $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$ lên một **điểm** $p = (x, y, 1)^T$ và một **vector hướng** $v = (dx, dy, 0)^T$. Chứng minh hiệu hai điểm $p_2 - p_1$ biến đổi như một vector hướng.

<details markdown="1">
<summary>Đáp án</summary>

Điểm $p$ biến thành $(Mx + t, 1)^T$ (có cộng $t$), còn vector hướng $v$ biến thành $(Mv, 0)^T$ (không bị tịnh tiến). Với hai điểm $p_1, p_2$, ta có $p_2 - p_1 = (x_2 - x_1, y_2 - y_1, 0)^T$ có thành phần thứ ba bằng $0$, và ảnh của hiệu bằng $(Mx_2 + t) - (Mx_1 + t) = M(x_2 - x_1)$: độc lập với $t$.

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
- Điểm $(x, y) \leftrightarrow (x, y, 1)$; vector hướng $\leftrightarrow (x, y, 0)$.
- Tịnh tiến $T(t) = \begin{bmatrix} I & t \\ 0^T & 1 \end{bmatrix}$ là phép trượt tuyến tính trong 3D; phép affine $x \mapsto Mx + t$ là $\begin{bmatrix} M & t \\ 0^T & 1 \end{bmatrix}$.
- Hợp phép biến đổi là nhân ma trận, phép áp dụng trước đứng bên phải; quay quanh $c$ là $T(c)RT(-c)$.
- Tịnh tiến và quay không giao hoán.
</div>
