---
layout: post
title: "Bất đẳng thức Cauchy–Schwarz và góc"
chapter: '07'
order: 2
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Chứng minh |⟨u, v⟩| ≤ ‖u‖‖v‖, suy ra bất đẳng thức tam giác và định nghĩa góc trong mọi không gian tích vô hướng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và chứng minh bất đẳng thức Cauchy–Schwarz, kể cả điều kiện xảy ra dấu bằng;
- suy ra bất đẳng thức tam giác cho chuẩn và khoảng cách;
- định nghĩa và tính góc giữa hai vector, giữa hai hàm, và áp dụng độ tương tự cosin.

</div>

## 1. Bài toán mở đầu

Trong $\mathbb{R}^2$, ta biết $u \cdot v = \lVert u \rVert \lVert v \rVert \cos\theta$ (Chương 01), nên $\lvert u \cdot v \rvert \le \lVert u \rVert \lVert v \rVert$ hiển nhiên đúng vì $\lvert \cos\theta \rvert \le 1$. Nhưng với tích vô hướng $\langle f, g \rangle = \int_0^1 f(x)g(x)\,dx$ trên không gian hàm liên tục, khái niệm "góc giữa hai hàm" chưa hề được định nghĩa. Nếu không có góc trước, ta làm sao biết đại lượng $\dfrac{\langle f, g \rangle}{\lVert f \rVert \lVert g \rVert}$ luôn nằm trong $[-1, 1]$ để có thể lấy $\arccos$?

**Câu hỏi:** Làm sao chứng minh bất đẳng thức $\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \lVert v \rVert$ chỉ từ ba tiên đề của tích vô hướng, để từ đó định nghĩa được góc và kiểm chứng bất đẳng thức tam giác trong mọi không gian tích vô hướng?

## 2. Trực giác và Khám phá

Để nối hình học với đại số, hãy xét vector sai khác $u - tv$ khi $t$ chạy trên $\mathbb{R}$. Về mặt trực giác, $tv$ chạy dọc theo đường thẳng sinh bởi $v$, và khoảng cách từ đầu mút của $u$ tới đường thẳng đó đạt cực tiểu khi $u - tv$ vuông góc với $v$. Vì bình phương độ dài $\lVert u - tv \rVert^2$ luôn không âm với mọi $t$, tam thức bậc hai theo $t$ này không thể cắt trục hoành tại hai điểm phân biệt—tức biệt thức của nó phải không dương. Điều kiện không dương của biệt thức chính xác là bất đẳng thức Cauchy–Schwarz!

Khi đã có Cauchy–Schwarz, tỉ số $\dfrac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert}$ bị kẹp chặt trong $[-1, 1]$ bất kể không gian là $\mathbb{R}^{100}$, không gian đa thức hay không gian hàm liên tục. Nhờ đó ta định nghĩa được góc $\theta \in [0, \pi]$, mở rộng định lý Pythagore cho các đối tượng trừu tượng, và đảm bảo đường thẳng luôn là đường ngắn nhất (bất đẳng thức tam giác).

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=cs" title="Minh hoạ: bất đẳng thức Cauchy–Schwarz" description="Tỉ số ∣u·v∣ / (‖u‖‖v‖) không bao giờ vượt quá 1, và bằng 1 khi u, v cùng phương." height="620px" %}

### Video ngắn: Bất đẳng thức Cauchy–Schwarz và khái niệm góc

{% include reel.html src="la-0702-cauchy-schwarz-and-angle.mp4" caption="Chứng minh hình học từ parabol ‖u − tv‖² ≥ 0, thanh đo góc cos θ ∈ [−1, 1] và bất đẳng thức tam giác, trực giao giữa sin(x) và cos(x), độ tương tự cosin trong AI và tối ưu hoá trên mặt cầu (3 phút 05 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cauchy–Schwarz).** Trong mọi không gian tích vô hướng, với mọi $u, v$:

$$
\lvert \langle u, v \rangle \rvert \le \lVert u \rVert\, \lVert v \rVert.
$$

Dấu bằng xảy ra khi và chỉ khi $u$ và $v$ phụ thuộc tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $v = 0$, hai vế đều bằng $0$ và $u, v$ phụ thuộc tuyến tính. Giả sử $v \ne 0$. Với mọi $t \in \mathbb{R}$,

$$
0 \le \lVert u - tv \rVert^2 = \lVert u \rVert^2 - 2t\langle u, v \rangle + t^2 \lVert v \rVert^2.
$$

Chọn $t = \langle u, v \rangle / \lVert v \rVert^2$ (giá trị làm vế phải nhỏ nhất) được

$$
0 \le \lVert u \rVert^2 - \frac{\langle u, v \rangle^2}{\lVert v \rVert^2},
$$

tức $\langle u, v \rangle^2 \le \lVert u \rVert^2 \lVert v \rVert^2$. Dấu bằng xảy ra khi và chỉ khi $\lVert u - tv \rVert = 0$, tức $u = tv$.
</div>

Giá trị $t = \langle u, v \rangle / \lVert v \rVert^2$ trong chứng minh không ngẫu nhiên: $tv$ là hình chiếu của $u$ lên đường thẳng qua $v$ (Bài 07-04), và bất đẳng thức chỉ nói "phần dư $u - tv$ có độ dài không âm".

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Bất đẳng thức tam giác).** Với mọi $u, v$: $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Cauchy–Schwarz,

$$
\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2 \le \lVert u \rVert^2 + 2\lVert u \rVert \lVert v \rVert + \lVert v \rVert^2 = (\lVert u \rVert + \lVert v \rVert)^2.
$$

Lấy căn hai vế (đều không âm) cho điều phải chứng minh.
</div>

Hệ quả cho khoảng cách: $d(u, w) \le d(u, v) + d(v, w)$. Đường thẳng là đường ngắn nhất, trong mọi không gian tích vô hướng.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc, trực giao).** Với $u, v \ne 0$, Cauchy–Schwarz cho $-1 \le \dfrac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert} \le 1$. *Góc* giữa $u$ và $v$ là số $\theta \in [0, \pi]$ với

$$
\cos\theta = \frac{\langle u, v \rangle}{\lVert u \rVert\, \lVert v \rVert}.
$$

Hai vector $u, v$ (có thể bằng $0$) *trực giao*, viết $u \perp v$, nếu $\langle u, v \rangle = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Pythagore).** $u \perp v$ khi và chỉ khi $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$. Đẳng thức $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$ tương đương với $2\langle u, v \rangle = 0$, tức $u \perp v$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (dạng tổng hữu hạn và tích phân).** Với tích vô hướng thông thường trên $\mathbb{R}^n$, Cauchy–Schwarz là

$$
(u_1 v_1 + \dots + u_n v_n)^2 \le (u_1^2 + \dots + u_n^2)(v_1^2 + \dots + v_n^2).
$$

Với tích vô hướng tích phân trên $C[a, b]$, nó là

$$
\left( \int_a^b f(x)g(x)\,dx \right)^2 \le \int_a^b f(x)^2\,dx \cdot \int_a^b g(x)^2\,dx.
$$

Cùng một chứng minh từ ba tiên đề cho cả hai bất đẳng thức, dù một cái về tổng hữu hạn và một cái về tích phân.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (góc trong $\mathbb{R}^3$ và không gian hàm).**

- Góc giữa $u = (1, 0, 1)$ và $v = (0, 1, 1)$ trong $\mathbb{R}^3$: $u \cdot v = 1$, $\lVert u \rVert = \lVert v \rVert = \sqrt{2}$, nên $\cos\theta = 1/2$ và $\theta = \pi/3$.
- Góc giữa $f(x) = 1$ và $g(x) = x$ trong $C[0, 1]$: theo Bài 07-01, $\langle 1, x \rangle = \tfrac{1}{2}$, $\lVert 1 \rVert = 1$, $\lVert x \rVert = 1/\sqrt{3}$. Vậy $\cos\theta = \tfrac{1}{2} \cdot \sqrt{3} = \tfrac{\sqrt{3}}{2}$ và $\theta = \pi/6$.
- Trên $C[-\pi, \pi]$, $\langle \sin x, \cos x \rangle = \int_{-\pi}^{\pi} \sin x \cos x\, dx = 0$: hai hàm này trực giao. Đây là nền tảng của chuỗi Fourier.
</div>

## 5. Ứng dụng

Trong tìm kiếm văn bản và xử lý ngôn ngữ tự nhiên, mỗi tài liệu được biểu diễn bằng một vector đếm từ $d \in \mathbb{R}^N$, với $N$ là kích thước từ điển. Hai tài liệu cùng chủ đề có vector "cùng hướng", dù một tài liệu dài gấp mười lần tài liệu kia. Vì vậy người ta so sánh bằng *độ tương tự cosin* $\cos\theta = \dfrac{d_1 \cdot d_2}{\lVert d_1 \rVert \lVert d_2 \rVert}$ thay vì khoảng cách Euclid: nhân một vector với hằng số dương không làm thay đổi cosin góc. Các hệ thống tìm kiếm ngữ nghĩa hiện đại và cơ chế attention trong Transformer đều dùng phép đo này trên các vector nhúng (embedding).

## 6. Bài tập và mở rộng

**Tầng 1 (Nhận biết).** Cho $u = (2, -1, 2)$ và $v = (1, 4, 1)$ trong $\mathbb{R}^3$. Tính $\cos\theta$ giữa $u$ và $v$, và cho biết góc $\theta$ nhọn, vuông hay tù.

<details markdown="1">
<summary>Đáp án</summary>

$u \cdot v = 2(1) + (-1)(4) + 2(1) = 0$. Do đó $\cos\theta = 0$ và góc $\theta = 90^\circ$ (vuông).

</details>

**Tầng 2 (Kỹ năng cơ bản).** Kiểm chứng bất đẳng thức Cauchy–Schwarz cho $u = (1, 2, -2)$ và $v = (3, 0, 4)$, rồi tính $\cos\theta$ và $\lVert u + v \rVert$.

<details markdown="1">
<summary>Đáp án</summary>

$\lvert u \cdot v \rvert = \lvert 3 + 0 - 8 \rvert = 5$, trong khi $\lVert u \rVert = \sqrt{1 + 4 + 4} = 3$ và $\lVert v \rVert = \sqrt{9 + 0 + 16} = 5$. Rõ ràng $5 \le 3 \cdot 5 = 15$. Ta có $\cos\theta = -\frac{5}{15} = -\frac{1}{3}$, và $\lVert u + v \rVert = \lVert (4, 2, 2) \rVert = \sqrt{16 + 4 + 4} = 2\sqrt{6} \le 3 + 5 = 8$.

</details>

**Tầng 3 (Vận dụng).** Dùng bất đẳng thức Cauchy–Schwarz trên $\mathbb{R}^3$ để tìm giá trị lớn nhất của biểu thức $S = 2x + 3y + 6z$ biết $x^2 + y^2 + z^2 = 4$. Giá trị lớn nhất đạt được tại $(x, y, z)$ nào?

<details markdown="1">
<summary>Đáp án</summary>

Đặt $a = (2, 3, 6)$ và $b = (x, y, z)$. Theo Cauchy–Schwarz: $\lvert S \rvert = \lvert a \cdot b \rvert \le \lVert a \rVert \lVert b \rVert = \sqrt{4 + 9 + 36}\cdot \sqrt{4} = 7 \cdot 2 = 14$. Dấu bằng $S = 14$ đạt được khi $b = c a$ với $c > 0$, tức $(x, y, z) = \frac{2}{7}(2, 3, 6) = \left(\frac{4}{7}, \frac{6}{7}, \frac{12}{7}\right)$.

</details>

**Tầng 4 (Chứng minh).** Chứng minh rằng trong không gian tích vô hướng, dấu bằng trong bất đẳng thức tam giác $\lVert u + v \rVert = \lVert u \rVert + \lVert v \rVert$ (với $u, v \ne 0$) xảy ra khi và chỉ khi $u = cv$ với một số thực $c > 0$.

<details markdown="1">
<summary>Đáp án</summary>

Từ chứng minh Định lý 2, dấu bằng $\lVert u + v \rVert = \lVert u \rVert + \lVert v \rVert$ tương đương với $\langle u, v \rangle = \lVert u \rVert \lVert v \rVert$ (không có trị tuyệt đối). Theo Định lý 1, đẳng thức $\lvert \langle u, v \rangle \rvert = \lVert u \rVert \lVert v \rVert$ xảy ra khi và chỉ khi $u = cv$ với $c \in \mathbb{R}$. Thay $u = cv$ cho $\langle cv, v \rangle = c\lVert v \rVert^2$ và $\lVert cv \rVert \lVert v \rVert = \lvert c \rvert \lVert v \rVert^2$. Do đó $c = \lvert c \rvert$, và vì $u \ne 0$ nên $c > 0$.

</details>

**Tầng 5 (Thử thách / Mở rộng).** Cho hai ma trận $A, B \in \mathbb{R}^{m \times n}$ với tích vô hướng Frobenius $\langle A, B \rangle = \operatorname{tr}(A^T B)$. Hãy viết bất đẳng thức Cauchy–Schwarz cho cặp ma trận này, và chứng minh bất đẳng thức $\operatorname{tr}(A)^2 \le n \operatorname{tr}(A^T A)$ với mọi ma trận vuông $A$ cỡ $n \times n$. Khi nào dấu bằng xảy ra?

**Luyện tập thêm.**

**Bài tập 1.** Tính góc giữa $(1, 2, 2)$ và $(2, -1, 2)$, và giữa $(1, 1)$ và $(1, -1)$ theo tích vô hướng ở Ví dụ 2 Bài 07-01.

<details>
<summary>Đáp án</summary>

$(1,2,2) \cdot (2,-1,2) = 2 - 2 + 4 = 4$, hai chuẩn đều bằng $3$, nên $\cos\theta = 4/9$, $\theta \approx 63{,}6^\circ$. Với $M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$: $\langle (1,1), (1,-1) \rangle = 2 - 1 + 1 - 1 = 1$, $\lVert (1,1) \rVert = \sqrt{5}$, $\lVert (1,-1) \rVert^2 = 2 - 1 - 1 + 1 = 1$. Vậy $\cos\theta = 1/\sqrt{5}$, $\theta \approx 63{,}4^\circ$, không phải $90^\circ$ như với tích vô hướng thông thường.

</details>

**Bài tập 2.** Chứng minh bất đẳng thức Cauchy–Schwarz cho tích vô hướng $\langle f, g \rangle = \int_0^1 f g$, rồi áp dụng để chứng minh $\left(\int_0^1 f\right)^2 \le \int_0^1 f^2$ với mọi $f$ liên tục.

<details>
<summary>Đáp án</summary>

Chứng minh ở Định lý 1 chỉ dùng các tiên đề, nên áp dụng nguyên văn: xét $0 \le \int_0^1 (f - tg)^2$ và chọn $t = \int fg / \int g^2$. Áp dụng với $g = 1$: $\left(\int_0^1 f \cdot 1\right)^2 \le \int_0^1 f^2 \cdot \int_0^1 1 = \int_0^1 f^2$.

</details>

**Bài tập 3.** Với $a, b, c > 0$, chứng minh $(a + b + c)\left(\tfrac{1}{a} + \tfrac{1}{b} + \tfrac{1}{c}\right) \ge 9$.

<details>
<summary>Đáp án</summary>

Áp dụng Cauchy–Schwarz cho $u = (\sqrt{a}, \sqrt{b}, \sqrt{c})$ và $v = (1/\sqrt{a}, 1/\sqrt{b}, 1/\sqrt{c})$: $(u \cdot v)^2 = 9 \le \lVert u \rVert^2 \lVert v \rVert^2$, chính là bất đẳng thức cần chứng minh. Dấu bằng khi $a = b = c$.

</details>

**Bài tập 4.** Chứng minh: nếu $u \perp v$ thì $\lVert u - v \rVert = \lVert u + v \rVert$. Giải thích bằng hình chữ nhật.

<details>
<summary>Đáp án</summary>

$\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$. Hình bình hành dựng trên $u, v$ vuông góc là hình chữ nhật, và hai đường chéo $u + v$, $u - v$ của hình chữ nhật bằng nhau.

</details>

**Bài tập 5 (nâng cao).** Chứng minh $\lvert \lVert u \rVert - \lVert v \rVert \rvert \le \lVert u - v \rVert$.

<details>
<summary>Đáp án</summary>

Bất đẳng thức tam giác với $u = (u - v) + v$ cho $\lVert u \rVert - \lVert v \rVert \le \lVert u - v \rVert$. Đổi vai trò $u$, $v$ cho $\lVert v \rVert - \lVert u \rVert \le \lVert u - v \rVert$.

</details>

**Bài tập 6 (cơ bản).** Tìm góc $\theta$ giữa hai vector $u = (1, -2, 2)$ và $v = (2, 2, -1)$ trong $\mathbb{R}^3$ với tích vô hướng chính tắc.

<details markdown="1">
<summary>Đáp án</summary>

$u \cdot v = 2 - 4 - 2 = -4$, $\lVert u \rVert = 3$, $\lVert v \rVert = 3$. Do đó $\cos\theta = -\frac{4}{9}$, hay $\theta = \arccos(-4/9) \approx 116{,}4^\circ$.

</details>

**Bài tập 7 (cơ bản).** Trong $C[0, 1]$ với tích vô hướng $\langle f, g \rangle = \int_0^1 f(x)g(x)\,dx$, tính $\cos\theta$ giữa hai hàm $f(x) = 1$ và $g(x) = x$.

<details markdown="1">
<summary>Đáp án</summary>

$\langle 1, x \rangle = \int_0^1 x\,dx = \frac{1}{2}$, $\lVert 1 \rVert = 1$, $\lVert x \rVert = \sqrt{\int_0^1 x^2\,dx} = \frac{1}{\sqrt{3}}$. Suy ra $\cos\theta = \frac{1/2}{1 \cdot 1/\sqrt{3}} = \frac{\sqrt{3}}{2}$, nên góc giữa hai hàm là $30^\circ$.

</details>

**Bài tập 8 (vận dụng).** Hai văn bản có vector tần suất từ là $d_1 = (3, 1, 0, 2)$ và $d_2 = (6, 2, 0, 4)$, còn văn bản thứ ba là $d_3 = (0, 1, 4, 0)$. Tính độ tương tự cosin giữa $(d_1, d_2)$ và giữa $(d_1, d_3)$, và giải thích vì sao độ dài văn bản không làm thay đổi độ tương tự cosin.

<details markdown="1">
<summary>Đáp án</summary>

Vì $d_2 = 2d_1$, $\cos(d_1, d_2) = 1$ (giống hệt về tỷ lệ từ). Với $d_1, d_3$: $d_1 \cdot d_3 = 1$, $\lVert d_1 \rVert = \sqrt{14}$, $\lVert d_3 \rVert = \sqrt{17}$, nên $\cos(d_1, d_3) = \frac{1}{\sqrt{238}} \approx 0{,}065$. Vì công thức chia cho $\lVert d_i \rVert \lVert d_j \rVert$, nhân một vector với hằng số dương $c$ triệt tiêu hoàn toàn.

</details>

**Bài tập 9 (vận dụng).** Dùng bất đẳng thức Cauchy–Schwarz, chứng minh rằng với mọi số thực $x_1, \dots, x_n$: $\left(\sum_{i=1}^n x_i\right)^2 \le n \sum_{i=1}^n x_i^2$. Dấu bằng xảy ra khi nào?

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng Cauchy–Schwarz cho $u = (x_1, \dots, x_n)$ và $v = (1, \dots, 1)$ trong $\mathbb{R}^n$: $(u \cdot v)^2 \le \lVert u \rVert^2 \lVert v \rVert^2$, tức $\left(\sum x_i\right)^2 \le \left(\sum x_i^2\right) \cdot n$. Dấu bằng khi $u$ tỷ lệ với $v$, tức $x_1 = x_2 = \dots = x_n$.

</details>

**Bài tập 10 (vận dụng).** Kiểm chứng bất đẳng thức tam giác $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$ với $u = (3, 4)$ và $v = (5, -12)$. Tổng quát, dấu bằng xảy ra khi nào?

<details markdown="1">
<summary>Đáp án</summary>

$u + v = (8, -8)$ có $\lVert u + v \rVert = \sqrt{128} = 8\sqrt{2} \approx 11{,}31$, trong khi $\lVert u \rVert + \lVert v \rVert = 5 + 13 = 18$, đúng với $8\sqrt{2} < 18$. Tổng quát, dấu bằng xảy ra khi $u = 0$, $v = 0$, hoặc $u = cv$ với $c > 0$ (cùng hướng).

</details>

**Bài tập 11 (nâng cao).** Cho $u, v$ là hai vector trong không gian tích vô hướng $V$. Chứng minh định lý Pythagore: $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$ khi và chỉ khi $u \perp v$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\lVert u + v \rVert^2 = \langle u + v, u + v \rangle = \lVert u \rVert^2 + 2\langle u, v \rangle + \lVert v \rVert^2$. Do đó $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2 \iff 2\langle u, v \rangle = 0 \iff \langle u, v \rangle = 0$, tức $u \perp v$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cauchy–Schwarz: $\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \lVert v \rVert$, dấu bằng khi $u, v$ phụ thuộc tuyến tính; chứng minh bằng $\lVert u - tv \rVert^2 \ge 0$.
- Hệ quả: bất đẳng thức tam giác $\lVert u + v \rVert \le \lVert u \rVert + \lVert v \rVert$.
- Góc: $\cos\theta = \langle u, v \rangle / (\lVert u \rVert \lVert v \rVert)$; trực giao khi $\langle u, v \rangle = 0$; Pythagore đúng khi và chỉ khi $u \perp v$.
- Độ tương tự cosin so sánh hướng, bỏ qua độ dài.
</div>
