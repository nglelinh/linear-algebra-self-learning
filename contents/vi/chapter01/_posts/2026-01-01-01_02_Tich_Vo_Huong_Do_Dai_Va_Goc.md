---
layout: post
title: "Tích vô hướng, độ dài và góc"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Tích vô hướng cho ta độ dài, góc và phép thử vuông góc; bất đẳng thức Cauchy–Schwarz và bất đẳng thức tam giác."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính tích vô hướng, độ dài của vector và góc giữa hai vector trong $\mathbb{R}^n$;
- kiểm tra hai vector vuông góc bằng tích vô hướng;
- phát biểu và chứng minh bất đẳng thức Cauchy–Schwarz và bất đẳng thức tam giác;
- dùng độ tương tự cosin để so sánh hai mẫu dữ liệu.

</div>

## 1. Bài toán mở đầu

Hai vector $a = (3, 4)$ và $b = (4, -3)$ trên giấy kẻ ô trông như vuông góc với nhau.

**Câu hỏi:** Làm sao kiểm tra hai vector có vuông góc hay không mà không cần thước đo góc, và làm sao mở rộng khái niệm độ dài và góc sang không gian nhiều chiều như $\mathbb{R}^{100}$?

Tính $3 \cdot 4 + 4 \cdot (-3) = 12 - 12 = 0$. Con số $0$ này chính là dấu hiệu vuông góc. Tổng "nhân từng cặp thành phần rồi cộng lại" gọi là tích vô hướng. Từ nó ta có độ dài, góc, và một phép thử vuông góc dùng được cả trong $\mathbb{R}^{100}$, nơi không ai vẽ được hình.

## 2. Trực giác và Khám phá

### Từ định lý Pythagore đến hình chiếu

Với $n = 2$, công thức độ dài $\lVert x \rVert = \sqrt{x_1^2 + x_2^2}$ chính là định lý Pythagore. Trong $\mathbb{R}^2$ và $\mathbb{R}^3$, góc giữa hai vector trùng với góc đo bằng thước nhờ định lý cosin: tam giác có hai cạnh $x, y$ thì cạnh thứ ba là $x - y$, và

$$
\lVert x - y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2 - 2\, x\cdot y
$$

so với $c^2 = a^2 + b^2 - 2ab\cos\theta$ cho đúng $x \cdot y = \lVert x \rVert \lVert y \rVert \cos\theta$.

Dấu của tích vô hướng cho biết ngay loại góc: dương thì góc nhọn, bằng 0 thì vuông, âm thì tù. Một cách hình dung trực quan: $x \cdot y$ bằng độ dài của $x$ nhân với độ dài có dấu của *bóng* của $y$ chiếu vuông góc lên đường thẳng chứa $x$.

### Tương tác: Tích vô hướng, góc và hình chiếu

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot" title="Minh hoạ: tích vô hướng, góc và hình chiếu" description="Kéo u, v để xem u·v, cos θ và hình chiếu của u lên v." height="620px" %}

### Video ngắn: Tích vô hướng là cái bóng

{% include reel.html src="dot-product-shadow.mp4" caption="Đèn chiếu vuông góc với a, b in bóng lên a: a · b = |a| × bóng. Quay b qua 90° thì bóng đổi chiều và a · b đổi dấu. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_dot_product.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Tích vô hướng u · v = ‖u‖‖v‖ cos θ đổi dấu khi góc θ quét từ góc nhọn (> 0) qua vuông góc (= 0) đến góc tù (< 0)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích vô hướng).** Tích vô hướng của $x = (x_1, \dots, x_n)$ và $y = (y_1, \dots, y_n)$ là số thực

$$
x \cdot y = x_1 y_1 + x_2 y_2 + \cdots + x_n y_n .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất của tích vô hướng).** Với mọi $x, y, z \in \mathbb{R}^n$ và số thực $c$:

1. $x \cdot y = y \cdot x$ (đối xứng);
2. $(x + y) \cdot z = x \cdot z + y \cdot z$ và $(c\,x) \cdot y = c\,(x \cdot y)$ (tuyến tính);
3. $x \cdot x \ge 0$, và $x \cdot x = 0$ khi và chỉ khi $x = 0$ (xác định dương).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tính chất 1 và 2 suy ra trực tiếp từ định nghĩa và tính giao hoán, phân phối của số thực. Với tính chất 3: $x \cdot x = x_1^2 + \cdots + x_n^2$ là tổng các bình phương nên không âm, và tổng này bằng 0 chỉ khi mọi $x_i = 0$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Độ dài, vector đơn vị, khoảng cách).** *Độ dài* (hay *chuẩn*) của $x$ là

$$
\lVert x \rVert = \sqrt{x \cdot x} = \sqrt{x_1^2 + \cdots + x_n^2}.
$$

Vector có độ dài 1 gọi là *vector đơn vị*. Với $x \ne 0$, vector $x / \lVert x \rVert$ là vector đơn vị cùng hướng với $x$. *Khoảng cách* giữa hai điểm $x, y$ là $\lVert x - y \rVert$.
</div>

Từ định nghĩa, $\lVert c\,x \rVert = \lvert c \rvert\, \lVert x \rVert$: nhân vector với $c$ thì độ dài nhân với $\lvert c \rvert$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cauchy–Schwarz).** Với mọi $x, y \in \mathbb{R}^n$,

$$
\lvert x \cdot y \rvert \le \lVert x \rVert\, \lVert y \rVert .
$$

Dấu bằng xảy ra khi và chỉ khi một trong hai vector là bội của vector kia.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $y = 0$ thì hai vế đều bằng 0. Giả sử $y \ne 0$. Với mọi số thực $t$, theo Định lý 1,

$$
0 \le \lVert x - t y \rVert^2 = (x - ty)\cdot(x - ty) = \lVert x \rVert^2 - 2t\,(x \cdot y) + t^2 \lVert y \rVert^2 .
$$

Vế phải là một tam thức bậc hai theo $t$ với hệ số $t^2$ dương, và nó không âm với mọi $t$. Do đó biệt thức không dương: $4 (x \cdot y)^2 - 4 \lVert x \rVert^2 \lVert y \rVert^2 \le 0$. Lấy căn hai vế ta được bất đẳng thức.

Dấu bằng xảy ra khi biệt thức bằng 0, tức là có một $t$ làm $\lVert x - ty \rVert = 0$, nghĩa là $x = t y$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Bất đẳng thức tam giác).** Với mọi $x, y \in \mathbb{R}^n$, $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\lVert x + y \rVert^2 = \lVert x \rVert^2 + 2\, x\cdot y + \lVert y \rVert^2 \le \lVert x \rVert^2 + 2 \lVert x \rVert \lVert y \rVert + \lVert y \rVert^2 = (\lVert x \rVert + \lVert y \rVert)^2$, trong đó bước $\le$ dùng Cauchy–Schwarz. Lấy căn hai vế (cả hai đều không âm).
</div>

Về hình học: trong tam giác có hai cạnh là $x$ và $y$, cạnh thứ ba $x + y$ không dài hơn tổng hai cạnh kia. Đi thẳng luôn ngắn nhất.

Theo Cauchy–Schwarz, với $x, y \ne 0$ ta có $-1 \le \dfrac{x \cdot y}{\lVert x \rVert \lVert y \rVert} \le 1$. Vì vậy định nghĩa sau hợp lệ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Góc, vuông góc).** Góc $\theta \in [0, \pi]$ giữa hai vector khác không $x, y$ xác định bởi

$$
\cos\theta = \frac{x \cdot y}{\lVert x \rVert\, \lVert y \rVert}.
$$

Hai vector $x, y$ gọi là *vuông góc* (hay *trực giao*), ký hiệu $x \perp y$, nếu $x \cdot y = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Pythagore).** $x \perp y$ khi và chỉ khi $\lVert x + y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển $\lVert x + y \rVert^2 = \lVert x \rVert^2 + 2\,x \cdot y + \lVert y \rVert^2$. Đẳng thức cần chứng minh tương đương với $x \cdot y = 0$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $u = (1, 2, 2)$, $v = (2, 0, 1)$. Ta có

$$
u \cdot v = 2 + 0 + 2 = 4, \quad \lVert u \rVert = \sqrt{1 + 4 + 4} = 3, \quad \lVert v \rVert = \sqrt{5}.
$$

Vậy $\cos\theta = \dfrac{4}{3\sqrt5} \approx 0.596$ và $\theta \approx 53.4^\circ$. Tích vô hướng dương nên góc nhọn, khớp với kết quả. Vector đơn vị cùng hướng với $u$ là $\tfrac13 (1, 2, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm mọi vector trong $\mathbb{R}^2$ vuông góc với $a = (1, 2)$.

Điều kiện $x_1 + 2x_2 = 0$ cho $x_1 = -2x_2$, tức là $x = t(-2, 1)$ với $t$ tuỳ ý. Tập này là một đường thẳng qua gốc. Mặt phẳng có đúng một hướng vuông góc với $a$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Khoảng cách giữa $P = (1, 1, 0)$ và $Q = (3, 0, 2)$ là $\lVert Q - P \rVert = \lVert (2, -1, 2) \rVert = \sqrt{4 + 1 + 4} = 3$.
</div>

## 5. Ứng dụng

Một văn bản có thể biểu diễn bằng vector đếm từ. Chọn bốn từ khóa "ma trận", "vector", "mèo", "định thức". Ba văn bản cho ba vector:

$$
d_1 = (2, 1, 0, 1), \quad d_2 = (1, 1, 1, 0), \quad d_3 = (0, 0, 3, 1).
$$

*Độ tương tự cosin* là $\cos\theta$ giữa hai vector. Nó không phụ thuộc độ dài văn bản, chỉ phụ thuộc tỷ lệ các từ:

- $\cos(d_1, d_2) = \dfrac{3}{\sqrt6 \cdot \sqrt3} \approx 0.71$;
- $\cos(d_1, d_3) = \dfrac{1}{\sqrt6 \cdot \sqrt{10}} \approx 0.13$;
- $\cos(d_2, d_3) = \dfrac{3}{\sqrt3 \cdot \sqrt{10}} \approx 0.55$.

Văn bản 1 và 2 gần nhau nhất (cùng nói về đại số), văn bản 1 và 3 gần như "vuông góc". Các công cụ tìm kiếm và các mô hình ngôn ngữ dùng đúng phép đo này trên vector có hàng trăm thành phần; cơ chế attention trong Transformer cũng bắt đầu bằng các tích vô hướng.

## 6. Bài tập và mở rộng

**Bậc 1: Tính toán cơ bản.**

1. Cho $a = (2, -1, 2)$ và $b = (1, 4, -2)$. Tính $a \cdot b$, $\lVert a \rVert$, $\lVert b \rVert$, và khoảng cách $\lVert a - b \rVert$.
2. Chuẩn hóa vector $v = (3, 0, -4)$ thành vector đơn vị cùng hướng với $v$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $a \cdot b = 2 - 4 - 4 = -6$; $\lVert a \rVert = \sqrt{4 + 1 + 4} = 3$; $\lVert b \rVert = \sqrt{1 + 16 + 4} = \sqrt{21}$; $\lVert a - b \rVert = \lVert (1, -5, 4) \rVert = \sqrt{1 + 25 + 16} = \sqrt{42}$.
2. $\lVert v \rVert = 5$, nên vector đơn vị là $\hat{v} = \left(\dfrac{3}{5}, 0, -\dfrac{4}{5}\right)$.

</details>

**Bậc 2: Hiểu khái niệm.**

3. Vector nào có độ dài bằng $0$? Có tồn tại hai vector khác không $u, v$ mà $u \cdot v = \lVert u \rVert \lVert v \rVert$ nhưng $u$ và $v$ ngược hướng nhau không?
4. Hai văn bản có vector đếm từ là $d_1 = (1, 2, 0)$ và $d_2 = (10, 20, 0)$. Hãy tính độ tương tự cosin và khoảng cách Euclid $\lVert d_1 - d_2 \rVert$, rồi giải thích tại sao độ tương tự cosin được ưa chuộng hơn trong tìm kiếm văn bản.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Chỉ có vector không $0$ mới có độ dài bằng $0$. Không tồn tại: nếu $u, v$ ngược hướng thì góc giữa chúng là $180^\circ$ ($\cos\theta = -1$), nên $u \cdot v = -\lVert u \rVert \lVert v \rVert < 0$.
4. Độ tương tự cosin là $1$ (hai văn bản có tỷ lệ chủ đề giống hệt nhau, chỉ khác độ dài), trong khi khoảng cách Euclid là $9\sqrt{5} \approx 20.1$ rất lớn. Độ tương tự cosin bất biến theo tỷ lệ (độ dài văn bản).

</details>

**Bậc 3: Phân tích và Chứng minh.**

5. Chứng minh bất đẳng thức tam giác ngược: với mọi $x, y \in \mathbb{R}^n$, $\bigl\lvert \lVert x \rVert - \lVert y \rVert \bigr\rvert \le \lVert x - y \rVert$.
6. Cho $u, v \in \mathbb{R}^n$ là hai vector đơn vị trực giao ($u \perp v$ và $\lVert u \rVert = \lVert v \rVert = 1$). Tính độ dài của $3u - 4v$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Viết $x = (x - y) + y$, theo bất đẳng thức tam giác ta có $\lVert x \rVert \le \lVert x - y \rVert + \lVert y \rVert \implies \lVert x \rVert - \lVert y \rVert \le \lVert x - y \rVert$. Đổi vai trò $x, y$ được $\lVert y \rVert - \lVert x \rVert \le \lVert x - y \rVert$. Kết hợp lại cho $\bigl\lvert \lVert x \rVert - \lVert y \rVert \bigr\rvert \le \lVert x - y \rVert$.
6. Theo định lý Pythagore (hoặc khai triển tích vô hướng với $u \cdot v = 0$): $\lVert 3u - 4v \rVert^2 = 9\lVert u \rVert^2 + 16\lVert v \rVert^2 = 9 + 16 = 25 \implies \lVert 3u - 4v \rVert = 5$.

</details>

**Bậc 4: So sánh và Tư duy phản biện.**

7. Phép nhân số thực có tính chất rút gọn: nếu $ab = ac$ và $a \ne 0$ thì $b = c$. Tích vô hướng có tính chất rút gọn tương tự không: nếu $a \cdot b = a \cdot c$ và $a \ne 0$, ta có thể suy ra $b = c$ không? Hãy chứng minh hoặc đưa ra phản ví dụ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

**Không.** Đẳng thức $a \cdot b = a \cdot c$ tương đương với $a \cdot (b - c) = 0$, tức là $b - c$ chỉ cần vuông góc với $a$, chứ không nhất thiết phải bằng $0$. Phản ví dụ trong $\mathbb{R}^2$: lấy $a = (1, 0)$, $b = (2, 1)$, $c = (2, 5)$; khi đó $a \cdot b = 2 = a \cdot c$ nhưng $b \ne c$.

</details>

**Bậc 5: Khám phá mở rộng.**

8. Trong $\mathbb{R}^n$, tập hợp các vector có $\lVert x \rVert_1 = |x_1| + \dots + |x_n| \le 1$ (chuẩn $L_1$) và $\lVert x \rVert_\infty = \max_i |x_i| \le 1$ (chuẩn $L_\infty$) tạo thành hình gì trong $\mathbb{R}^2$ so với hình tròn đơn vị chuẩn $L_2$ ($\lVert x \rVert_2 \le 1$)? Hãy vẽ chúng và kiểm tra xem bất đẳng thức tam giác có còn đúng cho hai chuẩn mới này không.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tính góc giữa $(1, 1, 0)$ và $(0, 1, 1)$.

<details>
<summary>Đáp án</summary>

Tích vô hướng bằng 1, mỗi vector dài $\sqrt2$, nên $\cos\theta = 1/2$ và $\theta = 60^\circ$.

</details>

**Bài tập 2 (cơ bản).** Tìm $m$ để $(m, 2, -1)$ vuông góc với $(3, m, 4)$.

<details>
<summary>Đáp án</summary>

$3m + 2m - 4 = 0$, nên $m = 4/5$.

</details>

**Bài tập 3 (vận dụng).** Chứng minh *đẳng thức hình bình hành*: $\lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2\lVert x \rVert^2 + 2\lVert y \rVert^2$. Giải thích bằng hình.

<details>
<summary>Đáp án</summary>

Khai triển hai bình phương: các số hạng $\pm 2\,x\cdot y$ triệt tiêu. Về hình học: tổng bình phương hai đường chéo của hình bình hành bằng tổng bình phương bốn cạnh.

</details>

**Bài tập 4 (vận dụng).** Cho $\lVert x \rVert = 3$, $\lVert y \rVert = 4$, $x \cdot y = 6$. Tính $\lVert 2x - y \rVert$.

<details>
<summary>Đáp án</summary>

$\lVert 2x - y \rVert^2 = 4 \cdot 9 - 4 \cdot 6 + 16 = 28$, nên $\lVert 2x - y \rVert = 2\sqrt7$.

</details>

**Bài tập 5 (nâng cao / lập trình).** Cho ma trận dữ liệu NumPy có các cột là $d_1, d_2, d_3$ ở mục Ứng dụng. Chuẩn hóa từng cột về độ dài 1 rồi tính `D.T @ D`. Giải thích vì sao các phần tử trên đường chéo bằng 1 và các phần tử còn lại là độ tương tự cosin.

<details>
<summary>Đáp án</summary>

Phần tử $(i, j)$ của `D.T @ D` là tích vô hướng của cột $i$ và cột $j$. Sau khi chuẩn hóa, tích vô hướng của hai vector đơn vị bằng cosin góc giữa chúng; một cột với chính nó cho $\cos 0 = 1$. Ma trận nhận được có các phần tử ngoài đường chéo xấp xỉ $0.71$, $0.13$, $0.55$.

</details>

**Bài tập rèn luyện thêm: Tích vô hướng, Độ dài & Góc (10 bài)**

1. Tính $\lVert u\rVert$ và vector đơn vị cùng hướng với $u = (2, -3, 6)$.
2. Cho $u = (1, 2, -1)$ và $v = (2, -1, 0)$. Tính $u\cdot v$ và $\cos(u, v)$.
3. Tìm tất cả các giá trị của $t$ để $(t, 2, -1)$ và $(1, t, 3)$ trực giao.
4. Tính hình chiếu vô hướng của $a = (3, -4, 0)$ lên $b = (1, 0, 0)$ và lên $c = (1, 2, 2)$.
5. Cho $\lVert u\rVert = 3$, $\lVert v\rVert = 4$ và góc giữa $u, v$ là $60^\circ$. Tính $\lVert u + v\rVert$ và $\lVert u - v\rVert$.
6. Chứng minh định lý đường trung bình / hình bình hành: $\lVert u + v\rVert^2 + \lVert u - v\rVert^2 = 2\lVert u\rVert^2 + 2\lVert v\rVert^2$.
7. Chứng minh nếu $\lVert u + v\rVert = \lVert u - v\rVert$ thì $u \perp v$.
8. Tìm một vector đơn vị trong $\mathbb{R}^3$ vuông góc với cả $(1, 1, 0)$ và $(0, 1, 1)$.
9. Chứng minh với mọi $a_i, b_i \in \mathbb{R}$, $\left(\sum_{i=1}^n a_i b_i\right)^2 \le \left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n b_i^2\right)$.
10. Phân tích $v = (5, 3)$ thành tổng $v_\parallel + v_\perp$ với $v_\parallel$ song song $(2, 1)$ và $v_\perp \perp (2, 1)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\lVert u\rVert = 7$; $\hat{u} = \tfrac{1}{7}(2, -3, 6)$.
2. $u\cdot v = 0 \implies \cos = 0$ (vuông góc).
3. $3t - 3 = 0 \implies t = 1$.
4. Lên $b$: $3$; lên $c$: $\dfrac{3 - 8}{3} = -\dfrac{5}{3}$.
5. $\lVert u+v\rVert = \sqrt{9 + 16 + 12} = \sqrt{37}$; $\lVert u-v\rVert = \sqrt{13}$.
6. Khai triển $(u\pm v)\cdot(u\pm v)$.
7. Bình phương hai vế thu được $4 u\cdot v = 0$.
8. $\pm\tfrac{1}{\sqrt{3}}(1, -1, 1)$.
9. Bất đẳng thức Cauchy–Schwarz cho $a, b \in \mathbb{R}^n$.
10. $v_\parallel = \tfrac{13}{5}(2, 1) = (\tfrac{26}{5}, \tfrac{13}{5})$, $v_\perp = (-\tfrac{1}{5}, \tfrac{2}{5})$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $x \cdot y = \sum x_i y_i$; độ dài $\lVert x \rVert = \sqrt{x \cdot x}$.
- Cauchy–Schwarz: $\lvert x \cdot y \rvert \le \lVert x \rVert \lVert y \rVert$, kéo theo bất đẳng thức tam giác.
- $\cos\theta = \dfrac{x \cdot y}{\lVert x \rVert \lVert y \rVert}$; vuông góc khi và chỉ khi $x \cdot y = 0$.
- Độ tương tự cosin so sánh hai mẫu dữ liệu mà không phụ thuộc độ lớn.
</div>
