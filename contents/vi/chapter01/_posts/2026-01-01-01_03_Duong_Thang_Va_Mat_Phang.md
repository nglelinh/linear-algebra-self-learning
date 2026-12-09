---
layout: post
title: "Đường thẳng và mặt phẳng"
chapter: '01'
order: 3
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Phương trình tham số và phương trình tổng quát của đường thẳng, mặt phẳng; vector pháp tuyến và khoảng cách từ điểm đến mặt phẳng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết phương trình tham số của đường thẳng và mặt phẳng từ một điểm và các vector chỉ phương;
- viết phương trình tổng quát của mặt phẳng từ một điểm và một vector pháp tuyến;
- chuyển qua lại giữa hai dạng phương trình;
- tính giao điểm của đường thẳng với mặt phẳng và khoảng cách từ một điểm đến mặt phẳng.

</div>

## 1. Bài toán mở đầu

Trong một trò chơi 3D, camera ở gốc toạ độ nhìn theo hướng $d = (1, 1, 1)$. Phía trước có một bức tường phẳng đi qua ba điểm $(1, 0, 0)$, $(0, 2, 0)$, $(0, 0, 3)$.

**Câu hỏi:** Làm thế nào để mô tả tia nhìn và bức tường bằng vector để xác định chính xác điểm tia nhìn chạm vào tường, cũng như tính khoảng cách từ một điểm bất kỳ tới bức tường đó?

Để trả lời, ta cần hai thứ: mô tả tia nhìn bằng một tham số $t$ (đi $t$ bước theo $d$), và mô tả bức tường bằng một phương trình. Bài này dựng cả hai bằng vector, rồi giải bài toán ở Ví dụ 3.

## 2. Trực giác và Khám phá

### Hình dung tham số và pháp tuyến

- **Đường thẳng:** đứng ở điểm $p$, đi $t$ bước theo hướng $d$: $x = p + t\,d$. Với $t > 0$ đi về phía trước, $t < 0$ đi lùi, $t = 0$ đứng yên ở $p$. Một đường thẳng có nhiều phương trình tham số: đổi $p$ thành một điểm khác trên đường thẳng, hoặc đổi $d$ thành một bội khác không của $d$, vẫn được cùng đường thẳng. Đường thẳng qua hai điểm $p, q$ có vector chỉ phương $q - p$: $x = p + t(q - p)$; khi $t$ chạy từ 0 đến 1, điểm $x$ đi hết đoạn $pq$.
- **Mặt phẳng:** cắm một cây kim pháp tuyến $n$ thẳng đứng tại $p$. Mặt phẳng là tất cả các hướng đi từ $p$ mà vuông góc với cây kim ($n \cdot (x - p) = 0$).

### Video ngắn: Đường thẳng tham số x(t) = p₀ + tv & Mặt phẳng pháp tuyến n·(x − p₀) = 0

{% include reel.html src="la-0103-lines-and-planes.mp4" caption="Video dài 3 phút 04 giây: Trực quan hoá đường thẳng tham số, kiểm chứng tích vô hướng pháp tuyến n·(x − p₀) = 0, tính tay khoảng cách điểm đến mặt phẳng và cầu nối sang hệ Ax = b (có nhạc nền nhẹ)." %}

### Tương tác: Đường thẳng và mặt phẳng trong ℝ³

{% include interactive-frame.html path="interactives/chapter01/duong_mat_3d.html" title="Minh hoạ: đường thẳng và mặt phẳng trong ℝ³" description="Đổi p, d, n, c; kéo chuột để xoay; xem giao điểm." height="700px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường thẳng).** Cho điểm $p \in \mathbb{R}^n$ và vector $d \ne 0$. *Đường thẳng* qua $p$ với vector chỉ phương $d$ là tập

$$
L = \{\, p + t\,d : t \in \mathbb{R} \,\}.
$$

Đẳng thức $x = p + t\,d$ gọi là *phương trình tham số* của $L$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Mặt phẳng qua một điểm, với pháp tuyến cho trước).** Cho điểm $p \in \mathbb{R}^3$ và vector $n = (a, b, c) \ne 0$. Mặt phẳng qua $p$ có *vector pháp tuyến* $n$ là tập các điểm $x$ sao cho $x - p$ vuông góc với $n$:

$$
n \cdot (x - p) = 0 \quad\Longleftrightarrow\quad a x_1 + b x_2 + c x_3 = d, \ \text{ với } d = n \cdot p.
$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Mặt phẳng tham số).** Cho điểm $p$ và hai vector $u, v$ không cùng phương. Tập

$$
\{\, p + s\,u + t\,v : s, t \in \mathbb{R} \,\}
$$

là mặt phẳng qua $p$ chứa hai hướng $u, v$.
</div>

Để chuyển từ dạng tham số sang dạng tổng quát, ta cần một vector vuông góc với cả $u$ và $v$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Tích có hướng).** Với $u = (u_1, u_2, u_3)$ và $v = (v_1, v_2, v_3)$,

$$
u \times v = (u_2 v_3 - u_3 v_2,\ \ u_3 v_1 - u_1 v_3,\ \ u_1 v_2 - u_2 v_1).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $u \times v$ vuông góc với cả $u$ và $v$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tính trực tiếp:

$$
u \cdot (u \times v) = u_1(u_2 v_3 - u_3 v_2) + u_2(u_3 v_1 - u_1 v_3) + u_3(u_1 v_2 - u_2 v_1) = 0,
$$

vì sáu số hạng triệt tiêu từng cặp. Tương tự với $v \cdot (u \times v)$.
</div>

Ở Chương 04 ta sẽ thấy độ dài của $u \times v$ là diện tích hình bình hành dựng trên $u, v$, và $u \times v = 0$ khi và chỉ khi $u, v$ cùng phương.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Khoảng cách từ điểm đến mặt phẳng).** Khoảng cách từ điểm $q$ đến mặt phẳng $n \cdot x = d$ là

$$
\operatorname{dist} = \frac{\lvert n \cdot q - d \rvert}{\lVert n \rVert}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đường thẳng qua $q$ theo hướng $n$ là $x = q + t\,n$. Nó cắt mặt phẳng khi $n \cdot q + t \lVert n \rVert^2 = d$, tức $t_0 = (d - n\cdot q)/\lVert n \rVert^2$. Điểm cắt $h = q + t_0 n$ là chân đường vuông góc. Với mọi điểm $x$ khác trên mặt phẳng, $x - h$ vuông góc với $n$, nên theo Pythagore $\lVert x - q \rVert^2 = \lVert x - h \rVert^2 + \lVert h - q \rVert^2 \ge \lVert h - q \rVert^2$. Vậy khoảng cách là $\lVert h - q \rVert = \lvert t_0 \rvert\, \lVert n \rVert = \lvert n\cdot q - d \rvert / \lVert n \rVert$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Đường thẳng trong $\mathbb{R}^2$ có phương trình $2x + 3y = 6$. Cho $x = 0$ được điểm $(0, 2)$; cho $y = 0$ được $(3, 0)$. Vector chỉ phương là $(3, 0) - (0, 2) = (3, -2)$, nên

$$
(x, y) = (0, 2) + t\,(3, -2).
$$

Chú ý $(2, 3) \cdot (3, -2) = 0$: vector hệ số $(2, 3)$ vuông góc với đường thẳng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (mặt phẳng qua ba điểm).** Lấy $A = (1, 0, 0)$, $B = (0, 2, 0)$, $C = (0, 0, 3)$. Hai vector trong mặt phẳng là $B - A = (-1, 2, 0)$ và $C - A = (-1, 0, 3)$. Pháp tuyến:

$$
n = (B - A) \times (C - A) = (2 \cdot 3 - 0,\ 0 - (-1)\cdot 3,\ 0 - 2 \cdot (-1)) = (6, 3, 2).
$$

Với $d = n \cdot A = 6$, mặt phẳng là $6x + 3y + 2z = 6$. Kiểm tra: $B$ cho $6$, $C$ cho $6$. Mặt phẳng này cắt ba trục tại $x = 1$, $y = 2$, $z = 3$, đúng ba điểm đã cho.
</div>

### Từ dạng tổng quát sang dạng tham số

Với $2x - y + z = 4$: chọn hai ẩn làm tham số, chẳng hạn $x = s$, $y = t$. Khi đó $z = 4 - 2s + t$, nên

$$
(x, y, z) = (0, 0, 4) + s\,(1, 0, -2) + t\,(0, 1, 1).
$$

Kiểm tra: hai vector chỉ phương đều vuông góc với pháp tuyến $(2, -1, 1)$. Cách "chọn ẩn tự do làm tham số" này chính là cách ta viết nghiệm tổng quát của hệ phương trình ở Chương 02.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (tia nhìn chạm tường).** Quay lại bài toán mở đầu. Tia nhìn là $x = t\,(1, 1, 1)$ với $t \ge 0$. Thế vào $6x + 3y + 2z = 6$: $11 t = 6$, nên $t = 6/11$ và điểm chạm là $\left(\tfrac{6}{11}, \tfrac{6}{11}, \tfrac{6}{11}\right)$. Vì $t > 0$, bức tường nằm phía trước camera.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Khoảng cách từ $q = (1, 1, 1)$ đến $6x + 3y + 2z = 6$ bằng $\dfrac{\lvert 6 + 3 + 2 - 6 \rvert}{\sqrt{36 + 9 + 4}} = \dfrac57$.
</div>

## 5. Ứng dụng

Phần mềm dựng ảnh bằng phương pháp *dò tia* (ray tracing) bắn một tia $x = c + t\,d$ từ camera qua mỗi điểm ảnh. Với mỗi mặt phẳng $n \cdot x = k$ trong cảnh, nó giải

$$
t = \frac{k - n \cdot c}{n \cdot d}.
$$

Nếu $n \cdot d = 0$, tia song song với mặt phẳng và không chạm. Nếu $t < 0$, mặt phẳng ở sau camera. Trong các $t > 0$ còn lại, giá trị nhỏ nhất cho vật gần nhất, tức vật mà ta nhìn thấy. Một ảnh Full HD cần khoảng hai triệu phép tính như vậy cho mỗi mặt phẳng, và mỗi phép chỉ gồm vài tích vô hướng. Chương 12 sẽ quay lại chủ đề đồ hoạ.

## 6. Bài tập và mở rộng

**Bậc 1: Tính toán cơ bản.**

1. Viết phương trình tham số của đường thẳng đi qua $P = (2, -1, 4)$ và $Q = (5, 1, -2)$, rồi tìm giao điểm của nó với mặt phẳng $z = 0$.
2. Tính khoảng cách từ điểm $A = (1, -2, 3)$ đến mặt phẳng $x - 2y + 2z = 5$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Vector chỉ phương $Q - P = (3, 2, -6)$, nên đường thẳng là $x(t) = (2, -1, 4) + t(3, 2, -6)$. Cho $z = 4 - 6t = 0 \implies t = \tfrac23$, giao điểm là $\left(4, \tfrac13, 0\right)$.
2. $d = \dfrac{\lvert 1(1) - 2(-2) + 2(3) - 5 \rvert}{\sqrt{1^2 + (-2)^2 + 2^2}} = \dfrac{\lvert 1 + 4 + 6 - 5 \rvert}{3} = \dfrac{6}{3} = 2$.

</details>

**Bậc 2: Hiểu khái niệm.**

3. Hai phương trình tham số $x = (1, 2, 3) + t(2, -4, 6)$ và $x = (3, -2, 9) + s(-1, 2, -3)$ có biểu diễn cùng một đường thẳng trong $\mathbb{R}^3$ không? Giải thích.
4. Một mặt phẳng đi qua gốc toạ độ $(0, 0, 0)$ có phương trình tổng quát đặc biệt ở điểm nào? Khi đó hệ số $d$ bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. **Có.** Hai vector chỉ phương $(2, -4, 6) = -2(-1, 2, -3)$ cùng phương, và điểm $(3, -2, 9)$ nằm trên đường thẳng thứ nhất (ứng với $t = 1$).
4. Hệ số tự do $d = n \cdot 0 = 0$, tức phương trình có dạng thuần nhất $ax + by + cz = 0$.

</details>

**Bậc 3: Phân tích và Chứng minh.**

5. Chứng minh tính phản giao hoán của tích có hướng: với mọi $u, v \in \mathbb{R}^3$, $u \times v = -(v \times u)$, và suy ra $u \times u = 0$.
6. Cho đường thẳng $L : x = p + t\,d$ và mặt phẳng $\Pi : n \cdot x = k$. Chứng minh rằng $L$ song song hoặc nằm trọn trong $\Pi$ khi và chỉ khi $n \cdot d = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Khi đổi chỗ $u$ và $v$ trong công thức $u \times v = (u_2 v_3 - u_3 v_2, u_3 v_1 - u_1 v_3, u_1 v_2 - u_2 v_1)$, mỗi thành phần đổi dấu, nên $v \times u = -(u \times v)$. Đặt $v = u$ suy ra $u \times u = -(u \times u) \implies u \times u = 0$.
6. Thế $x = p + t\,d$ vào $n \cdot x = k$: $n \cdot p + t(n \cdot d) = k \iff t(n \cdot d) = k - n \cdot p$. Phương trình này không có nghiệm duy nhất (vô nghiệm khi $n \cdot p \ne k$, vô số nghiệm khi $n \cdot p = k$) khi và chỉ khi $n \cdot d = 0$.

</details>

**Bậc 4: So sánh và Tư duy phản biện.**

7. Một sinh viên giải bài toán tìm khoảng cách từ điểm $q$ đến một đường thẳng $L : x = p + t\,d$ trong $\mathbb{R}^3$ bằng cách cố gắng tìm "vector pháp tuyến $n$ của đường thẳng $L$" để áp dụng công thức $\lvert n \cdot q - k \rvert / \lVert n \rVert$. Cách làm này gặp vấn đề gì trong $\mathbb{R}^3$ so với trong $\mathbb{R}^2$?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Trong $\mathbb{R}^2$, đường thẳng có duy nhất một phương vuông góc (một vector pháp tuyến $n$ sai khác hệ số tỷ lệ). Nhưng trong $\mathbb{R}^3$, có cả một *mặt phẳng* các hướng vuông góc với đường thẳng $L$, nên không có "một phương trình pháp tuyến" duy nhất cho $L$. Thay vào đó, trong $\mathbb{R}^3$ ta tính khoảng cách từ $q$ đến $L$ bằng cách chiếu $q - p$ lên $d$ (hoặc dùng $\lVert (q - p) \times d \rVert / \lVert d \rVert$).

</details>

**Bậc 5: Khám phá mở rộng.**

8. Khái niệm *siêu phẳng* (hyperplane) trong $\mathbb{R}^n$ được định nghĩa tổng quát bằng phương trình $n \cdot x = d$ với $n \in \mathbb{R}^n \setminus \{0\}$. Trong $\mathbb{R}^4$, một siêu phẳng có bao nhiêu tham số tự do (bậc tự do)? Công thức khoảng cách từ điểm $q \in \mathbb{R}^n$ đến siêu phẳng $n \cdot x = d$ có giữ nguyên dạng $\lvert n \cdot q - d \rvert / \lVert n \rVert$ không? Hãy kiểm chứng bằng chứng minh của Định lý 2.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Viết phương trình mặt phẳng qua ba điểm $(1, 1, 1)$, $(2, 0, 1)$, $(0, 1, 3)$.

<details>
<summary>Đáp án</summary>

Hai vector $(1, -1, 0)$ và $(-1, 0, 2)$, tích có hướng $(-2, -2, -1)$. Đổi dấu được pháp tuyến $(2, 2, 1)$, và mặt phẳng là $2x + 2y + z = 5$.

</details>

**Bài tập 2 (cơ bản).** Viết phương trình tham số của đường thẳng qua $(1, 0, 2)$ và $(3, 1, 0)$. Tìm giao điểm của nó với mặt phẳng $x + y + z = 7$.

<details>
<summary>Đáp án</summary>

$x = (1, 0, 2) + t(2, 1, -2)$. Thế vào: $3 + t = 7$, $t = 4$, giao điểm $(9, 4, -6)$.

</details>

**Bài tập 3 (vận dụng).** Tìm một phương trình tham số cho giao tuyến của hai mặt phẳng $x + y + z = 1$ và $x - y + 2z = 3$.

<details>
<summary>Đáp án</summary>

Vector chỉ phương vuông góc với cả hai pháp tuyến: $(1, 1, 1) \times (1, -1, 2) = (3, -1, -2)$. Cho $z = 0$: $x + y = 1$, $x - y = 3$, nên $(2, -1, 0)$ thuộc giao tuyến. Vậy $x = (2, -1, 0) + t(3, -1, -2)$.

</details>

**Bài tập 4 (vận dụng).** Tính khoảng cách giữa hai mặt phẳng song song $x + 2y + 2z = 3$ và $x + 2y + 2z = 12$.

<details>
<summary>Đáp án</summary>

Lấy điểm $(3, 0, 0)$ trên mặt thứ nhất. Khoảng cách đến mặt thứ hai là $\lvert 3 - 12 \rvert / 3 = 3$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh rằng nếu $p$ và $q$ đều thuộc mặt phẳng $n \cdot x = d$ thì cả đường thẳng qua $p, q$ nằm trong mặt phẳng đó.

<details>
<summary>Đáp án</summary>

Với $x = p + t(q - p)$: $n \cdot x = n\cdot p + t(n \cdot q - n \cdot p) = d + t(d - d) = d$ với mọi $t$.

</details>

**Bài tập 6 (cơ bản).** Tìm khoảng cách từ điểm $P = (2, -1, 3)$ đến mặt phẳng $2x - y + 2z = 5$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Áp dụng công thức khoảng cách $d(P, \Pi) = \dfrac{\lvert n \cdot P - d \rvert}{\lVert n \rVert}$ với $n = (2, -1, 2)$, $d = 5$:
$$d(P, \Pi) = \frac{\lvert 2(2) - (-1) + 2(3) - 5 \rvert}{\sqrt{2^2 + (-1)^2 + 2^2}} = \frac{\lvert 4 + 1 + 6 - 5 \rvert}{3} = \frac{6}{3} = 2.$$

</details>

**Bài tập 7 (cơ bản).** Tìm giao điểm của đường thẳng $\ell(t) = (1, 2, -1) + t(2, -1, 3)$ với mặt phẳng $x + 2y + z = 10$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thay $x = 1 + 2t$, $y = 2 - t$, $z = -1 + 3t$ vào phương trình mặt phẳng:
$$(1 + 2t) + 2(2 - t) + (-1 + 3t) = 10 \iff 4 + 3t = 10 \iff t = 2.$$
Giao điểm là $\ell(2) = (5, 0, 5)$.

</details>

**Bài tập 8 (vận dụng).** Xác định góc nhọn giữa hai mặt phẳng $x + y = 2$ và $y + z = 3$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Các vector pháp tuyến là $n_1 = (1, 1, 0)$ và $n_2 = (0, 1, 1)$. Ta có:
$$\cos \theta = \frac{\lvert n_1 \cdot n_2 \rvert}{\lVert n_1 \rVert \, \lVert n_2 \rVert} = \frac{1}{\sqrt{2}\sqrt{2}} = \frac{1}{2},$$
suy ra $\theta = 60^\circ$ ($\pi/3$ radian).

</details>

**Bài tập 9 (vận dụng).** Viết phương trình mặt phẳng đi qua điểm $A = (1, 0, -2)$ và vuông góc với đường thẳng $x = 2 + 3t$, $y = -1 + t$, $z = 4 - 2t$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vector chỉ phương của đường thẳng là $v = (3, 1, -2)$, cũng là vector pháp tuyến của mặt phẳng. Phương trình mặt phẳng là:
$$3(x - 1) + 1(y - 0) - 2(z + 2) = 0 \iff 3x + y - 2z = 7.$$

</details>

**Bài tập 10 (vận dụng).** Trong dò tia (ray tracing), một tia xuất phát từ $O = (0, 0, 5)$ theo hướng $d = (1, 2, -2)$ hướng tới mặt phẳng $z = 1$. Tia có cắt mặt phẳng không? Nếu có, tìm toạ độ điểm va chạm và giá trị $t$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Phương trình tia: $r(t) = (t, 2t, 5 - 2t)$ với $t \ge 0$. Tại mặt phẳng $z = 1$: $5 - 2t = 1 \implies t = 2 > 0$. Vậy tia cắt mặt phẳng tại $(2, 4, 1)$.

</details>

**Bài tập 11 (nâng cao).** Cho hai đường thẳng chéo nhau $\ell_1(t) = (1, 0, 0) + t(0, 1, 1)$ và $\ell_2(s) = (0, 1, 0) + s(1, 0, 1)$. Tính khoảng cách ngắn nhất giữa $\ell_1$ và $\ell_2$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vector chỉ phương lần lượt là $u = (0, 1, 1)$ và $v = (1, 0, 1)$. Vector vuông góc chung $n = u \times v = (1, 1, -1)$ có $\lVert n \rVert = \sqrt{3}$. Lấy $P_1 = (1, 0, 0) \in \ell_1$ và $P_2 = (0, 1, 0) \in \ell_2$, ta có $P_2 - P_1 = (-1, 1, 0)$. Khoảng cách ngắn nhất là:
$$d(\ell_1, \ell_2) = \frac{\lvert (P_2 - P_1) \cdot n \rvert}{\lVert n \rVert} = \frac{\lvert -1 + 1 + 0 \rvert}{\sqrt{3}} = 0.$$
Hai đường thẳng thực ra cắt nhau (tại $(1, 1, 1)$ với $t = 1, s = 1$)!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường thẳng: $x = p + t\,d$. Mặt phẳng tham số: $x = p + s\,u + t\,v$.
- Mặt phẳng tổng quát: $n \cdot x = d$, với $n$ là pháp tuyến; $u \times v$ cho pháp tuyến từ hai hướng $u, v$.
- Từ dạng tổng quát sang tham số: chọn ẩn tự do làm tham số.
- Khoảng cách từ $q$ đến mặt phẳng: $\lvert n \cdot q - d \rvert / \lVert n \rVert$.
</div>
