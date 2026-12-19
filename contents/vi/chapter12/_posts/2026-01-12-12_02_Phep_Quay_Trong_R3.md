---
layout: post
title: "Phép quay trong R³"
chapter: '12'
order: 2
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Ma trận quay quanh các trục toạ độ, công thức Rodrigues cho trục bất kỳ, và vì sao các phép quay 3D không giao hoán."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận quay quanh các trục $x$, $y$, $z$;
- dùng công thức Rodrigues để viết ma trận quay quanh trục bất kỳ, và đọc trục, góc từ một ma trận quay;
- chứng minh bằng ví dụ rằng các phép quay 3D không giao hoán.

</div>

## 1. Bài toán mở đầu

Cầm một cuốn sách nằm ngửa trên bàn. Quay nó $90^\circ$ quanh trục hướng về phía bạn, rồi $90^\circ$ quanh trục thẳng đứng. Lấy cuốn sách thứ hai và làm hai bước đó theo thứ tự ngược lại. Hai cuốn sách kết thúc ở hai tư thế hoàn toàn khác nhau. Trong 2D, mọi phép quay quanh gốc giao hoán ($R(\alpha)R(\beta) = R(\alpha + \beta)$); trong 3D thì không.

**Câu hỏi:** Ma trận quay trong $\mathbb{R}^3$ được viết như thế nào cho các trục tọa độ và cho một trục bất kỳ, và làm sao đọc lại trục quay cùng góc quay từ một ma trận quay?

## 2. Trực giác và Khám phá

Mỗi phép quay trong $\mathbb{R}^3$ giữ nguyên một đường thẳng (trục quay) và quay mặt phẳng vuông góc với trục đó đúng như một phép quay 2D. Theo quy tắc bàn tay phải, khi ngón cái chỉ theo chiều dương của trục, bốn ngón tay khum lại chỉ chiều quay dương.

Vì có tới ba trục tọa độ độc lập ($x, y, z$), các phép quay quanh những trục khác nhau làm xáo trộn các thành phần không gian khác nhau, dẫn đến tích hai ma trận quay phụ thuộc vào thứ tự thực hiện. Hơn nữa, ngay cả khi ghép nhiều phép quay liên tiếp, kết quả cuối cùng luôn tương đương với **một** phép quay duy nhất quanh một trục mới nào đó (định lý Euler).

{% include interactive-frame.html path="interactives/chapter12/khoi_lap_phuong_3d.html?mode=rot" title="Minh hoạ: quay khối lập phương trong R³" description="Kéo α, β, γ, xem ma trận quay R và so sánh hai thứ tự nhân." height="660px" %}

### Video ngắn: Phép quay trong ℝ³, công thức Rodrigues và Quaternion

{% include reel.html
   src="la-1202-rotations-in-r3.mp4"
   caption="Thí nghiệm hai cuốn sách chứng minh phép quay 3D không giao hoán, ba ma trận quay quanh trục tọa độ, công thức Rodrigues quay 120° quanh đường chéo, định lý Euler và khóa gimbal vs Quaternion." %}

## 3. Định nghĩa và Kết quả chính

Quay góc $\theta$ quanh một trục tọa độ giữ trục đó cố định và quay mặt phẳng vuông góc như trong 2D:

$$
R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}, \quad R_y(\theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}, \quad R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Chú ý dấu trong $R_y$: theo chu trình $x \to y \to z \to x$, mặt phẳng vuông góc với trục $y$ được sắp theo thứ tự $(z, x)$, nên $\sin\theta$ dương nằm ở góc trên phải.

<div class="textbook-definition" markdown="1">
**Định nghĩa (Ma trận quay và nhóm $SO(3)$).** Ma trận $R$ cỡ $3 \times 3$ là **ma trận quay** nếu $R^TR = I$ và $\det R = 1$. Tập các ma trận quay ký hiệu là $SO(3)$.
</div>

Ma trận trực giao có $\det = -1$ là phép quay kèm phản xạ (Bài 07-07). Tích của hai ma trận quay vẫn là một ma trận quay.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức Rodrigues).** Phép quay góc $\theta$ quanh trục có vector đơn vị $k = (k_1, k_2, k_3)$ có ma trận

$$
R = I + \sin\theta\,K + (1 - \cos\theta)\,K^2, \qquad K = \begin{bmatrix} 0 & -k_3 & k_2 \\ k_3 & 0 & -k_1 \\ -k_2 & k_1 & 0 \end{bmatrix},
$$

trong đó $Kv = k \times v$ (tích có hướng).
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Tách $v = (k \cdot v)k + v_\perp$. Thành phần dọc trục đứng yên. Trong mặt phẳng vuông góc với $k$, hai vector vuông góc $v_\perp$ và $k \times v$ có cùng độ dài, và phép quay cho $v_\perp \mapsto \cos\theta\,v_\perp + \sin\theta\,(k \times v)$. Vì $K^2v = k \times (k \times v) = -v_\perp$, ta có $Rv = v + \sin\theta\,Kv + (1 - \cos\theta)K^2v$, đúng là công thức trên.
</div>

**Đọc trục và góc từ ma trận.** Mọi $R \in SO(3)$ là phép quay quanh một trục (định lý Euler): trục quay là vector riêng ứng với trị riêng $1$, và góc quay $\theta \in [0, \pi]$ thoả $\operatorname{tr} R = 1 + 2\cos\theta$. Các trị riêng còn lại là $e^{\pm i\theta}$ (Bài 09-05).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Không giao hoán).** Với $A = R_x(90^\circ) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}$ và $B = R_z(90^\circ) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$:

$$
AB = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}, \qquad BA = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.
$$

Xem $e_1$: $ABe_1 = Ae_2 = e_3$, còn $BAe_1 = Be_1 = e_2$. Thứ tự khác nhau cho kết quả khác nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Công thức Rodrigues và đọc lại trục – góc).** Quay $120^\circ$ quanh $k = \tfrac{1}{\sqrt3}(1, 1, 1)$. Ở đây $\sin\theta = \tfrac{\sqrt3}{2}$, $1 - \cos\theta = \tfrac32$, và $K^2 = kk^T - I$. Thay vào công thức được

$$
R = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix},
$$

phép hoán vị $e_1 \to e_2 \to e_3 \to e_1$. Đây chính là $BA$ của Ví dụ 1: tích của hai phép quay $90^\circ$ quanh hai trục tọa độ là phép quay $120^\circ$ quanh đường chéo. Kiểm tra ngược lại: $\operatorname{tr} R = 0$, nên $1 + 2\cos\theta = 0 \implies \cos\theta = -\tfrac12 \implies \theta = 120^\circ$.
</div>

## 5. Ứng dụng

**Góc Euler, khóa gimbal và quaternion.** Máy bay và camera thường mô tả tư thế bằng ba góc **yaw–pitch–roll**: $R = R_z(\psi)R_y(\vartheta)R_x(\varphi)$. Cách này trực quan nhưng có điểm kỳ dị: khi $\vartheta = \pm 90^\circ$, hai trục quay còn lại trùng phương nhau và mất một bậc tự do (**khóa gimbal**, tình huống mà các phi hành gia chương trình Apollo phải chủ động tránh). Vì vậy các engine đồ họa và hệ điều khiển dùng **quaternion** đơn vị $q = (\cos\tfrac\theta2, \sin\tfrac\theta2\,k)$ để lưu và nội suy phép quay, rồi chuyển sang ma trận Rodrigues khi cần nhân với điểm.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Tính ảnh của vector $v = (1, 2, 0)^T$ qua phép quay $R_x(90^\circ)$ và qua phép quay $R_z(-90^\circ)$.

<details markdown="1">
<summary>Đáp án</summary>

$R_x(90^\circ)(1, 2, 0)^T = (1, 0, 2)^T$; $R_z(-90^\circ)(1, 2, 0)^T = (2, -1, 0)^T$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Ma trận $A = \operatorname{diag}(1, -1, -1)$ có thuộc $SO(3)$ không? Nếu có, nó là phép quay quanh trục nào và góc bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Có: $A^T A = I$ và $\det A = 1 \cdot (-1) \cdot (-1) = 1$. Đây là phép quay $180^\circ$ quanh trục $Ox$ ($R_x(180^\circ)$).

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Với $K$ là ma trận đối xứng lệch ($K^T = -K$) tương ứng với vector đơn vị $k$, chứng minh $K^3 = -K$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $v$, $Kv = k \times v$ vuông góc với $k$, nên $K^2 v = k \times (k \times v) = (k \cdot v)k - v = -v_\perp$. Tác động thêm $K$: $K^3 v = K(-v_\perp) = -k \times v_\perp = -k \times v = -Kv$ (vì $k \times k = 0$). Suy ra $K^3 = -K$.

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** Một bạn giải thích rằng "vì $R_x(\alpha)$ giao hoán với $R_x(\beta)$, nên mọi phép quay trong $\mathbb{R}^3$ đều giao hoán với nhau miễn là tính đủ góc". Nhận định này sai ở đâu?

<details markdown="1">
<summary>Đáp án</summary>

Các phép quay quanh **cùng một trục cố định** thì giao hoán (tương đương phép quay 2D trong mặt phẳng vuông góc), nhưng các phép quay quanh **hai trục khác nhau** nói chung không giao hoán, như đã thấy với $R_x(90^\circ)$ và $R_z(90^\circ)$.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Tìm tập các điểm bất động của phép biến đổi trực giao $Q = \operatorname{diag}(-1, 1, 1)$ ($\det Q = -1$). So sánh hình học của $Q$ với một phép quay trong $SO(3)$.

---

**Luyện tập thêm.** Các bài tập dưới đây giúp củng cố việc tính toán ma trận quay, công thức Rodrigues và định lý Euler.

**Bài tập 1.** Kiểm tra $R_y(\theta)$ là ma trận quay ($R^TR = I$, $\det R = 1$) và tính $R_y(90^\circ)e_3$.

<details>
<summary>Đáp án</summary>

Các cột trực chuẩn, $\det = \cos^2\theta + \sin^2\theta = 1$. $R_y(90^\circ)e_3 = $ cột 3 $= (1, 0, 0) = e_1$: quay quanh $y$ đưa $z$ về $x$, đúng chu trình $z \to x$.

</details>

**Bài tập 2.** Bằng ví dụ số, chứng minh $R_x(90^\circ)R_y(90^\circ) \neq R_y(90^\circ)R_x(90^\circ)$.

<details>
<summary>Đáp án</summary>

Xét $e_3$: $R_y(90^\circ)e_3 = e_1$, $R_x(90^\circ)e_1 = e_1$, nên $R_xR_ye_3 = e_1$. Còn $R_x(90^\circ)e_3 = -e_2$, $R_y(90^\circ)(-e_2) = -e_2$, nên $R_yR_xe_3 = -e_2 \neq e_1$.

</details>

**Bài tập 3.** Tìm trục và góc của phép quay $R = \begin{bmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{bmatrix}$ ($AB$ của Ví dụ 1).

<details>
<summary>Đáp án</summary>

$\operatorname{tr} R = 0$, nên $\theta = 120^\circ$. Giải $Rv = v$: $-v_2 = v_1$, $-v_3 = v_2$, $v_1 = v_3$, được $v = (1, -1, 1)$. Trục $\tfrac{1}{\sqrt3}(1, -1, 1)$.

</details>

**Bài tập 4 (lập trình).** Vẽ khối lập phương $[-1, 1]^3$ (12 cạnh) bằng NumPy và Matplotlib, quay bằng $R_z(30^\circ)R_x(20^\circ)$ rồi chiếu trực giao lên mặt phẳng $xy$.

<details>
<summary>Đáp án</summary>

Lập mảng $8 \times 3$ các đỉnh $(\pm1, \pm1, \pm1)$; cạnh nối hai đỉnh khác nhau đúng một tọa độ. Tính `P = V @ R.T` (mỗi hàng là một đỉnh, nên nhân với $R^T$ bên phải) và vẽ `plt.plot` cho hai cột đầu của mỗi cặp đỉnh.

</details>

### Bài tập rèn luyện thêm: Phép quay trong $\mathbb{R}^3$ (10 bài)

1. Viết ma trận quay góc $90^\circ$ quanh trục $Ox$ và tác động lên $(0, 1, 0)^T$.
2. Viết ma trận quay góc $90^\circ$ quanh trục $Oy$ và tác động lên $(1, 0, 0)^T$.
3. Kiểm tra $R_x(\pi/2) R_y(\pi/2) \ne R_y(\pi/2) R_x(\pi/2)$ bằng cách tác động lên $(1, 0, 0)^T$.
4. Chứng minh $\det(R) = 1$ với mọi ma trận quay chuẩn trong $SO(3)$.
5. Cho $R \in SO(3)$ quay một góc $\theta$ quanh trục đơn vị $u$. Nhắc lại công thức liên hệ giữa $\text{tr}(R)$ và $\theta$.
6. Dùng công thức ở bài 5 tìm góc quay $\theta$ của $R = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.
7. Tìm trục quay của ma trận $R$ ở bài 6 (vector riêng ứng với $\lambda = 1$).
8. Chứng minh mọi phép quay $3\times 3$ đều có ít nhất một trị riêng bằng $1$ (Định lý Euler về phép quay).
9. Viết công thức Rodrigues rút gọn cho phép quay quanh trục $u = (0, 0, 1)^T$ góc $\theta$.
10. Tại sao trong đồ họa và hàng không, góc Euler có thể gặp hiện tượng **gimbal lock** (khóa vạn năng)?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $(0, 0, 1)^T$.
2. $(0, 0, -1)^T$.
3. $(1,0,0) \xrightarrow{R_y} (0,0,-1) \xrightarrow{R_x} (0,1,0)$; ngược lại $(1,0,0) \xrightarrow{R_x} (1,0,0) \xrightarrow{R_y} (0,0,-1)$.
4. Đường đi liên tục từ $I$ ($\det = 1$) trong $O(3)$ nên $\det = +1$.
5. $\text{tr}(R) = 1 + 2\cos\theta$.
6. $\text{tr}(R) = 0 \implies \cos\theta = -\tfrac{1}{2} \implies \theta = 120^\circ$.
7. $u = \tfrac{1}{\sqrt{3}}(1, 1, 1)^T$.
8. Đa thức đặc trưng bậc $3$ có ít nhất $1$ nghiệm thực; tích trị riêng bằng $1$, cặp phức có tích $\lvert\lambda\rvert^2 = 1$, nên nghiệm thực còn lại là $+1$.
9. Cho ma trận quay $R_z(\theta)$.
10. Khi góc pitch đạt $\pm 90^\circ$, hai trục quay roll và yaw trùng phương nhau, mất $1$ bậc tự do.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $R_x$, $R_y$, $R_z$ giữ một trục và quay mặt phẳng vuông góc; chú ý dấu trong $R_y$.
- Ma trận quay: $R^TR = I$, $\det R = 1$; tích các phép quay là phép quay.
- Rodrigues: $R = I + \sin\theta\,K + (1 - \cos\theta)K^2$; trục là vector riêng ứng với $1$, $\operatorname{tr} R = 1 + 2\cos\theta$.
- Phép quay 3D không giao hoán; góc Euler có khóa gimbal, nên thực tế dùng quaternion.
</div>
