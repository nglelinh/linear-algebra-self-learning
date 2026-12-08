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

- tính tích vô hướng, độ dài của vectơ và góc giữa hai vectơ trong $\mathbb{R}^n$;
- kiểm tra hai vectơ vuông góc bằng tích vô hướng;
- phát biểu và chứng minh bất đẳng thức Cauchy–Schwarz và bất đẳng thức tam giác;
- dùng độ tương tự cosin để so sánh hai mẫu dữ liệu.

</div>

## Ví dụ mở đầu

Hai vectơ $a = (3, 4)$ và $b = (4, -3)$ trên giấy kẻ ô trông như vuông góc với nhau. Làm sao kiểm tra mà không cần thước đo góc?

Tính $3 \cdot 4 + 4 \cdot (-3) = 12 - 12 = 0$. Con số $0$ này chính là dấu hiệu vuông góc. Tổng "nhân từng cặp thành phần rồi cộng lại" gọi là tích vô hướng. Từ nó ta có độ dài, góc, và một phép thử vuông góc dùng được cả trong $\mathbb{R}^{100}$, nơi không ai vẽ được hình.

## Tích vô hướng và độ dài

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
**Định nghĩa 2 (Độ dài, vectơ đơn vị, khoảng cách).** *Độ dài* (hay *chuẩn*) của $x$ là

$$
\lVert x \rVert = \sqrt{x \cdot x} = \sqrt{x_1^2 + \cdots + x_n^2}.
$$

Vectơ có độ dài 1 gọi là *vectơ đơn vị*. Với $x \ne 0$, vectơ $x / \lVert x \rVert$ là vectơ đơn vị cùng hướng với $x$. *Khoảng cách* giữa hai điểm $x, y$ là $\lVert x - y \rVert$.
</div>

Với $n = 2$, công thức độ dài chính là định lý Pythagore: mũi tên $(x_1, x_2)$ là cạnh huyền của tam giác vuông có hai cạnh $\lvert x_1 \rvert$ và $\lvert x_2 \rvert$. Với $n = 3$, ta áp dụng Pythagore hai lần.

Từ định nghĩa, $\lVert c\,x \rVert = \lvert c \rvert\, \lVert x \rVert$: nhân vectơ với $c$ thì độ dài nhân với $\lvert c \rvert$.

## Bất đẳng thức Cauchy–Schwarz

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cauchy–Schwarz).** Với mọi $x, y \in \mathbb{R}^n$,

$$
\lvert x \cdot y \rvert \le \lVert x \rVert\, \lVert y \rVert .
$$

Dấu bằng xảy ra khi và chỉ khi một trong hai vectơ là bội của vectơ kia.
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

## Góc giữa hai vectơ và vuông góc

Theo Cauchy–Schwarz, với $x, y \ne 0$ ta có $-1 \le \dfrac{x \cdot y}{\lVert x \rVert \lVert y \rVert} \le 1$. Vì vậy định nghĩa sau hợp lệ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Góc, vuông góc).** Góc $\theta \in [0, \pi]$ giữa hai vectơ khác không $x, y$ xác định bởi

$$
\cos\theta = \frac{x \cdot y}{\lVert x \rVert\, \lVert y \rVert}.
$$

Hai vectơ $x, y$ gọi là *vuông góc* (hay *trực giao*), ký hiệu $x \perp y$, nếu $x \cdot y = 0$.
</div>

Trong $\mathbb{R}^2$ và $\mathbb{R}^3$, góc này trùng với góc đo bằng thước, nhờ định lý cosin: tam giác có hai cạnh $x, y$ thì cạnh thứ ba là $x - y$, và

$$
\lVert x - y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2 - 2\, x\cdot y
$$

so với $c^2 = a^2 + b^2 - 2ab\cos\theta$ cho đúng $x \cdot y = \lVert x \rVert \lVert y \rVert \cos\theta$.

Dấu của tích vô hướng cho biết ngay loại góc: dương thì góc nhọn, bằng 0 thì vuông, âm thì tù. Một cách hình dung: $x \cdot y$ bằng độ dài của $x$ nhân với độ dài có dấu của *bóng* của $y$ chiếu lên đường thẳng chứa $x$.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Pythagore).** $x \perp y$ khi và chỉ khi $\lVert x + y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển $\lVert x + y \rVert^2 = \lVert x \rVert^2 + 2\,x \cdot y + \lVert y \rVert^2$. Đẳng thức cần chứng minh tương đương với $x \cdot y = 0$.
</div>

## Ví dụ tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $u = (1, 2, 2)$, $v = (2, 0, 1)$. Ta có

$$
u \cdot v = 2 + 0 + 2 = 4, \quad \lVert u \rVert = \sqrt{1 + 4 + 4} = 3, \quad \lVert v \rVert = \sqrt{5}.
$$

Vậy $\cos\theta = \dfrac{4}{3\sqrt5} \approx 0.596$ và $\theta \approx 53.4^\circ$. Tích vô hướng dương nên góc nhọn, khớp với kết quả. Vectơ đơn vị cùng hướng với $u$ là $\tfrac13 (1, 2, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm mọi vectơ trong $\mathbb{R}^2$ vuông góc với $a = (1, 2)$.

Điều kiện $x_1 + 2x_2 = 0$ cho $x_1 = -2x_2$, tức là $x = t(-2, 1)$ với $t$ tuỳ ý. Tập này là một đường thẳng qua gốc. Mặt phẳng có đúng một hướng vuông góc với $a$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Khoảng cách giữa $P = (1, 1, 0)$ và $Q = (3, 0, 2)$ là $\lVert Q - P \rVert = \lVert (2, -1, 2) \rVert = \sqrt{4 + 1 + 4} = 3$.
</div>

## Ứng dụng: độ tương tự cosin

Một văn bản có thể biểu diễn bằng vectơ đếm từ. Chọn bốn từ khoá "ma trận", "vectơ", "mèo", "định thức". Ba văn bản cho ba vectơ:

$$
d_1 = (2, 1, 0, 1), \quad d_2 = (1, 1, 1, 0), \quad d_3 = (0, 0, 3, 1).
$$

*Độ tương tự cosin* là $\cos\theta$ giữa hai vectơ. Nó không phụ thuộc độ dài văn bản, chỉ phụ thuộc tỉ lệ các từ:

- $\cos(d_1, d_2) = \dfrac{3}{\sqrt6 \cdot \sqrt3} \approx 0.71$;
- $\cos(d_1, d_3) = \dfrac{1}{\sqrt6 \cdot \sqrt{10}} \approx 0.13$;
- $\cos(d_2, d_3) = \dfrac{3}{\sqrt3 \cdot \sqrt{10}} \approx 0.55$.

Văn bản 1 và 2 gần nhau nhất (cùng nói về đại số), văn bản 1 và 3 gần như "vuông góc". Các công cụ tìm kiếm và các mô hình ngôn ngữ dùng đúng phép đo này trên vectơ có hàng trăm thành phần; cơ chế attention trong Transformer cũng bắt đầu bằng các tích vô hướng.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=dot" title="Minh hoạ: tích vô hướng, góc và hình chiếu" description="Kéo u, v để xem u·v, cos θ và hình chiếu của u lên v." height="620px" %}

### Video ngắn: Tích vô hướng là cái bóng

{% include reel.html src="dot-product-shadow.mp4" caption="Đèn chiếu vuông góc với a, b in bóng lên a: a · b = |a| × bóng. Quay b qua 90° thì bóng đổi chiều và a · b đổi dấu. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Tính góc giữa $(1, 1, 0)$ và $(0, 1, 1)$.

<details>
<summary>Đáp án</summary>

Tích vô hướng bằng 1, mỗi vectơ dài $\sqrt2$, nên $\cos\theta = 1/2$ và $\theta = 60^\circ$.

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

**Bài tập 5 (nâng cao / lập trình).** Cho ma trận dữ liệu NumPy có các cột là $d_1, d_2, d_3$ ở mục Ứng dụng. Chuẩn hoá từng cột về độ dài 1 rồi tính `D.T @ D`. Giải thích vì sao các phần tử trên đường chéo bằng 1 và các phần tử còn lại là độ tương tự cosin.

<details>
<summary>Đáp án</summary>

Phần tử $(i, j)$ của `D.T @ D` là tích vô hướng của cột $i$ và cột $j$. Sau khi chuẩn hoá, tích vô hướng của hai vectơ đơn vị bằng cosin góc giữa chúng; một cột với chính nó cho $\cos 0 = 1$. Ma trận nhận được có các phần tử ngoài đường chéo xấp xỉ $0.71$, $0.13$, $0.55$.

</details>

## Bài tập rèn luyện thêm: Tích vô hướng, Độ dài & Góc (10 bài)

1. Tính $\lVert u\rVert$ và vectơ đơn vị cùng hướng với $u = (2, -3, 6)$.
2. Cho $u = (1, 2, -1)$ và $v = (2, -1, 0)$. Tính $u\cdot v$ và $\cos(u, v)$.
3. Tìm tất cả các giá trị của $t$ để $(t, 2, -1)$ và $(1, t, 3)$ trực giao.
4. Tính hình chiếu vô hướng của $a = (3, -4, 0)$ lên $b = (1, 0, 0)$ và lên $c = (1, 2, 2)$.
5. Cho $\lVert u\rVert = 3$, $\lVert v\rVert = 4$ và góc giữa $u, v$ là $60^\circ$. Tính $\lVert u + v\rVert$ và $\lVert u - v\rVert$.
6. Chứng minh định lý đường trung bình / hình bình hành: $\lVert u + v\rVert^2 + \lVert u - v\rVert^2 = 2\lVert u\rVert^2 + 2\lVert v\rVert^2$.
7. Chứng minh nếu $\lVert u + v\rVert = \lVert u - v\rVert$ thì $u \perp v$.
8. Tìm một vectơ đơn vị trong $\mathbb{R}^3$ vuông góc với cả $(1, 1, 0)$ và $(0, 1, 1)$.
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
