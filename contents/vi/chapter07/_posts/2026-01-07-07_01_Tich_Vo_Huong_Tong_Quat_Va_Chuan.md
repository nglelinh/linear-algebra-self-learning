---
layout: post
title: "Tích vô hướng tổng quát và chuẩn"
chapter: '07'
order: 1
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Tích vô hướng trừu tượng, chuẩn và khoảng cách sinh bởi nó, trong ℝⁿ và trong không gian hàm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một dạng $\langle \cdot, \cdot \rangle$ có phải tích vô hướng hay không bằng bốn tiên đề;
- tính chuẩn và khoảng cách theo một tích vô hướng cho trước, kể cả tích vô hướng có trọng số và tích vô hướng tích phân;
- viết một tích vô hướng trên $\mathbb{R}^n$ dưới dạng $u^T M v$.

</div>

## Ví dụ mở đầu

Một cửa hàng đo hai đại lượng cho mỗi sản phẩm: giá (triệu đồng) và khối lượng (kg). Hai sản phẩm $u = (2, 10)$ và $v = (3, 10)$ cách nhau $\lVert u - v \rVert = 1$ theo khoảng cách Euclid. Nếu đổi khối lượng sang gam, cùng hai sản phẩm thành $(2, 10000)$ và $(3, 10000)$, khoảng cách vẫn là 1; nhưng nếu hai sản phẩm khác nhau 1 kg, khoảng cách nhảy từ 1 lên 1000. "Khoảng cách" phụ thuộc cách ta cân các thành phần.

Tích vô hướng tổng quát cho phép chọn cách cân đó, miễn là giữ được các tính chất hình học cơ bản. Nó cũng cho phép đo "góc" và "độ dài" của những đối tượng không phải mũi tên, như hàm số.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích vô hướng).** Cho $V$ là không gian vectơ thực. Một *tích vô hướng* trên $V$ là một quy tắc gán cho mỗi cặp $u, v \in V$ một số thực $\langle u, v \rangle$ sao cho với mọi $u, v, w \in V$ và $c \in \mathbb{R}$:

1. *đối xứng*: $\langle u, v \rangle = \langle v, u \rangle$;
2. *tuyến tính theo biến thứ nhất*: $\langle u + w, v \rangle = \langle u, v \rangle + \langle w, v \rangle$ và $\langle cu, v \rangle = c\langle u, v \rangle$;
3. *xác định dương*: $\langle v, v \rangle \ge 0$, và $\langle v, v \rangle = 0$ chỉ khi $v = 0$.

Không gian $V$ cùng một tích vô hướng là một *không gian tích vô hướng*.
</div>

Từ đối xứng và tuyến tính theo biến thứ nhất suy ra tuyến tính theo cả biến thứ hai. Tích vô hướng thông thường $u \cdot v = u_1 v_1 + \dots + u_n v_n$ trên $\mathbb{R}^n$ (Chương 01) thoả cả ba tiên đề.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chuẩn và khoảng cách).** Trong không gian tích vô hướng, *chuẩn* (độ dài) của $v$ là $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, và *khoảng cách* giữa $u$ và $v$ là $d(u, v) = \lVert u - v \rVert$. Vectơ có chuẩn 1 gọi là *vectơ đơn vị*.
</div>

Chuẩn có các tính chất $\lVert cv \rVert = \lvert c \rvert\, \lVert v \rVert$ và $\lVert v \rVert = 0$ chỉ khi $v = 0$. Bất đẳng thức tam giác $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$ cần Cauchy–Schwarz và được chứng minh ở Bài 07-02.

## Tích vô hướng trên $\mathbb{R}^n$ dạng $u^T M v$

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tích vô hướng có trọng số).** Với các số $w_1, \dots, w_n > 0$, công thức

$$
\langle u, v \rangle = w_1 u_1 v_1 + \dots + w_n u_n v_n
$$

là một tích vô hướng trên $\mathbb{R}^n$: đối xứng và tuyến tính là rõ, và $\langle v, v \rangle = \sum w_i v_i^2 \ge 0$, bằng $0$ chỉ khi mọi $v_i = 0$. Trọng số $w_i$ cho biết thành phần thứ $i$ "quan trọng" đến đâu, đúng như ví dụ mở đầu.
</div>

Tổng quát hơn, với ma trận đối xứng $M$ cỡ $n \times n$, đặt $\langle u, v \rangle_M = u^T M v$. Đối xứng và tuyến tính luôn đúng; tiên đề 3 đúng khi và chỉ khi $v^T M v > 0$ với mọi $v \ne 0$. Ma trận như vậy gọi là *xác định dương* và được nghiên cứu kỹ ở Chương 10.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Trên $\mathbb{R}^2$, xét

$$
\langle u, v \rangle = 2u_1 v_1 + u_1 v_2 + u_2 v_1 + u_2 v_2 = u^T \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} v.
$$

Ta có $\langle v, v \rangle = 2v_1^2 + 2v_1 v_2 + v_2^2 = v_1^2 + (v_1 + v_2)^2$, luôn $\ge 0$ và bằng $0$ chỉ khi $v_1 = 0$ và $v_1 + v_2 = 0$, tức $v = 0$. Vậy đây là tích vô hướng. Theo nó, $\lVert e_1 \rVert = \sqrt{2}$, $\lVert e_2 \rVert = 1$ và $\langle e_1, e_2 \rangle = 1 \ne 0$: hai vectơ chuẩn tắc không còn vuông góc.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (không phải tích vô hướng).** Công thức $\langle u, v \rangle = u_1 v_1 - u_2 v_2$ đối xứng và tuyến tính, nhưng $\langle e_2, e_2 \rangle = -1 < 0$, vi phạm tiên đề 3. Công thức $\langle u, v \rangle = u_1 v_1$ cũng không phải: $\langle e_2, e_2 \rangle = 0$ dù $e_2 \ne 0$.
</div>

## Tích vô hướng trên không gian hàm

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Trên không gian $C[a, b]$ các hàm liên tục trên $[a, b]$, đặt

$$
\langle f, g \rangle = \int_a^b f(x)\, g(x)\, dx.
$$

Đối xứng và tuyến tính suy ra từ tính chất của tích phân. Với tiên đề 3: $\langle f, f \rangle = \int_a^b f(x)^2\, dx \ge 0$, và nếu $f$ liên tục, khác $0$ tại một điểm thì $f^2 > 0$ trên một khoảng nhỏ quanh điểm đó, nên tích phân dương. Đây là tích vô hướng.

Trên $[0, 1]$: $\langle 1, x \rangle = \int_0^1 x\, dx = \tfrac{1}{2}$, $\lVert x \rVert^2 = \int_0^1 x^2\, dx = \tfrac{1}{3}$, và khoảng cách giữa $f(x) = 1$ và $g(x) = x$ là

$$
\lVert 1 - x \rVert = \sqrt{\int_0^1 (1 - x)^2\, dx} = \frac{1}{\sqrt{3}}.
$$
</div>

Khoảng cách này đo sai lệch "trung bình bình phương" giữa hai hàm, khác với sai lệch lớn nhất $\max \lvert f - g \rvert = 1$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Đồng nhất thức hình bình hành).** Trong mọi không gian tích vô hướng,

$$
\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển bằng tính tuyến tính: $\lVert u \pm v \rVert^2 = \langle u \pm v, u \pm v \rangle = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$. Cộng hai đẳng thức, các số hạng $\pm 2\langle u, v \rangle$ triệt tiêu.
</div>

Hệ quả: tích vô hướng được khôi phục từ chuẩn qua $\langle u, v \rangle = \tfrac{1}{4}\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$. Chuẩn "max" $\max_i \lvert v_i \rvert$ không thoả đồng nhất thức hình bình hành (thử $u = e_1$, $v = e_2$), nên không sinh bởi tích vô hướng nào.

## Ứng dụng: khoảng cách Mahalanobis

Trong thống kê, khi các đặc trưng có độ lệch chuẩn khác nhau và tương quan với nhau, khoảng cách Euclid đánh giá sai mức "khác thường" của một điểm. Khoảng cách Mahalanobis dùng tích vô hướng $\langle u, v \rangle = u^T \Sigma^{-1} v$, với $\Sigma$ là ma trận hiệp phương sai. Trường hợp các đặc trưng độc lập, nó là tích vô hướng có trọng số $w_i = 1/\sigma_i^2$: mỗi thành phần được đo theo đơn vị độ lệch chuẩn của chính nó, giải quyết vấn đề đơn vị ở ví dụ mở đầu.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot" title="Minh hoạ: tích vô hướng, chuẩn và góc" description="Kéo u, v: u·v, ‖u‖, cos θ và hình chiếu thay đổi theo." height="620px" %}

## Bài tập

**Bài tập 1.** Với tích vô hướng ở Ví dụ 2, tính $\lVert (1, 1) \rVert$ và $\langle (1, 0), (1, -2) \rangle$.

<details>
<summary>Đáp án</summary>

$\langle (1,1), (1,1) \rangle = 2 + 1 + 1 + 1 = 5$, nên $\lVert (1, 1) \rVert = \sqrt{5}$. $\langle (1,0), (1,-2) \rangle = 2 \cdot 1 \cdot 1 + 1 \cdot (-2) + 0 + 0 = 0$: hai vectơ này vuông góc theo tích vô hướng mới.

</details>

**Bài tập 2.** Với giá trị nào của $k$ thì $\langle u, v \rangle = u_1 v_1 + k u_2 v_2$ là tích vô hướng trên $\mathbb{R}^2$?

<details>
<summary>Đáp án</summary>

Khi $k > 0$. Nếu $k \le 0$ thì $\langle e_2, e_2 \rangle = k \le 0$ dù $e_2 \ne 0$.

</details>

**Bài tập 3.** Trong $C[0, 1]$ với tích vô hướng tích phân, tính $\lVert x^2 \rVert$ và $\langle x, x^2 \rangle$.

<details>
<summary>Đáp án</summary>

$\lVert x^2 \rVert^2 = \int_0^1 x^4\, dx = \tfrac{1}{5}$, nên $\lVert x^2 \rVert = 1/\sqrt{5}$. $\langle x, x^2 \rangle = \int_0^1 x^3\, dx = \tfrac{1}{4}$.

</details>

**Bài tập 4.** Kiểm tra rằng $\langle A, B \rangle = \operatorname{tr}(A^T B)$ là tích vô hướng trên không gian các ma trận $m \times n$, và chuẩn sinh bởi nó là $\sqrt{\sum_{i,j} a_{ij}^2}$.

<details>
<summary>Đáp án</summary>

$\operatorname{tr}(A^T B) = \sum_{i,j} a_{ij} b_{ij}$, chính là tích vô hướng thông thường khi xếp các phần tử thành một vectơ dài $mn$. Vì vậy ba tiên đề đúng, và $\langle A, A \rangle = \sum a_{ij}^2$. Chuẩn này gọi là chuẩn Frobenius.

</details>

**Bài tập 5 (nâng cao).** Chứng minh chuẩn $\lVert v \rVert_1 = \lvert v_1 \rvert + \lvert v_2 \rvert$ trên $\mathbb{R}^2$ không sinh bởi tích vô hướng nào.

<details>
<summary>Đáp án</summary>

Với $u = e_1$, $v = e_2$: $\lVert u + v \rVert_1^2 + \lVert u - v \rVert_1^2 = 4 + 4 = 8$, còn $2\lVert u \rVert_1^2 + 2\lVert v \rVert_1^2 = 4$. Đồng nhất thức hình bình hành sai, nên theo Định lý 1 không có tích vô hướng nào sinh ra chuẩn này.

</details>

**Bài tập 6 (cơ bản).** Trên $\mathbb{R}^2$, xét tích vô hướng $\langle u, v \rangle = 3u_1 v_1 + 2u_2 v_2$. Tính $\langle (2, -1), (1, 3) \rangle$, $\lVert (2, -1) \rVert$ và khoảng cách $d((2, -1), (1, 3))$.

<details markdown="1">
<summary>Đáp án</summary>

$\langle (2, -1), (1, 3) \rangle = 3(2)(1) + 2(-1)(3) = 0$ (trực giao). $\lVert (2, -1) \rVert = \sqrt{3(4) + 2(1)} = \sqrt{14}$. Hiệu hai vectơ là $(1, -4)$, nên $d = \sqrt{3(1) + 2(16)} = \sqrt{35}$.

</details>

**Bài tập 7 (cơ bản).** Với những giá trị nào của $c \in \mathbb{R}$ thì ma trận $M = \begin{bmatrix} 2 & c \\ c & 5 \end{bmatrix}$ xác định một tích vô hướng $\langle u, v \rangle = u^T M v$ trên $\mathbb{R}^2$?

<details markdown="1">
<summary>Đáp án</summary>

$M$ đã đối xứng. Để $u^T M u = 2u_1^2 + 2c u_1 u_2 + 5u_2^2 > 0$ với mọi $u \ne 0$, ta cần định thức $2 \cdot 5 - c^2 > 0$, tức $-\sqrt{10} < c < \sqrt{10}$.

</details>

**Bài tập 8 (vận dụng).** Trên $P_2$, định nghĩa $\langle p, q \rangle = p(-1)q(-1) + p(0)q(0) + p(1)q(1)$. Kiểm tra tính xác định dương của tích vô hướng này và tính $\lVert x^2 \rVert$.

<details markdown="1">
<summary>Đáp án</summary>

Rõ ràng $\langle p, p \rangle = p(-1)^2 + p(0)^2 + p(1)^2 \ge 0$. Nếu $\langle p, p \rangle = 0$ thì $p(-1) = p(0) = p(1) = 0$; vì $p$ là đa thức bậc $\le 2$ có $3$ nghiệm phân biệt nên $p \equiv 0$. Với $p(x) = x^2$: $\lVert x^2 \rVert^2 = (-1)^4 + 0^4 + 1^4 = 2$, suy ra $\lVert x^2 \rVert = \sqrt{2}$.

</details>

**Bài tập 9 (vận dụng).** Trong ứng dụng khoảng cách Mahalanobis với $\Sigma^{-1} = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}$, xét hai điểm $x = (1, 0)$ và $y = (0, 2)$ so với gốc $(0, 0)$. Điểm nào có chuẩn Euclid lớn hơn, nhưng hai điểm có chuẩn Mahalanobis $\sqrt{z^T \Sigma^{-1} z}$ như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Chuẩn Euclid: $\lVert x \rVert_2 = 1 < \lVert y \rVert_2 = 2$. Chuẩn Mahalanobis: $\sqrt{x^T \Sigma^{-1} x} = \sqrt{4 \cdot 1^2} = 2$ và $\sqrt{y^T \Sigma^{-1} y} = \sqrt{1 \cdot 2^2} = 2$: bằng nhau, vì hướng thứ hai có phương sai gấp $4$ lần nên độ lệch $2$ theo hướng đó tương đương độ lệch $1$ theo hướng thứ nhất.

</details>

**Bài tập 10 (vận dụng).** Trên $C[0, 1]$, xét tích vô hướng có trọng số $\langle f, g \rangle = \int_0^1 (1 + x) f(x) g(x)\,dx$. Tính $\langle 1, x \rangle$ và $\lVert 1 \rVert$.

<details markdown="1">
<summary>Đáp án</summary>

$\langle 1, x \rangle = \int_0^1 (x + x^2)\,dx = \frac{1}{2} + \frac{1}{3} = \frac{5}{6}$. $\lVert 1 \rVert^2 = \int_0^1 (1 + x)\,dx = \frac{3}{2}$, nên $\lVert 1 \rVert = \sqrt{\frac{3}{2}}$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh đồng nhất thức phân cực trong mọi không gian tích vô hướng thực: $\langle u, v \rangle = \frac{1}{4}\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$.

<details markdown="1">
<summary>Đáp án</summary>

Khai triển $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$ và $\lVert u - v \rVert^2 = \lVert u \rVert^2 - 2\langle u, v \rangle + \lVert v \rVert^2$. Trừ hai đẳng thức theo vế được $4\langle u, v \rangle$, chia $4$ có điều phải chứng minh.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tích vô hướng: đối xứng, tuyến tính, xác định dương. Chuẩn $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, khoảng cách $\lVert u - v \rVert$.
- Trên $\mathbb{R}^n$: $\langle u, v \rangle = u^T M v$ với $M$ đối xứng xác định dương; trường hợp riêng là tích vô hướng có trọng số.
- Trên hàm liên tục: $\langle f, g \rangle = \int_a^b f g$.
- Chuẩn sinh bởi tích vô hướng thoả đồng nhất thức hình bình hành.
</div>
