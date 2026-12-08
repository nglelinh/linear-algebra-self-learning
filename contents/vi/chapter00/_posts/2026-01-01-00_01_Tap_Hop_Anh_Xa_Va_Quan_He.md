---
layout: post
title: "Tập hợp, ánh xạ và quan hệ"
chapter: '00'
order: 1
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Ký hiệu tập hợp, đơn ánh, toàn ánh, song ánh và quan hệ tương đương dùng trong cả khoá."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- đọc và viết tập hợp bằng ký hiệu liệt kê và ký hiệu mô tả, dùng đúng $\in$, $\subseteq$, $\cup$, $\cap$, $\times$;
- kiểm tra một ánh xạ có phải đơn ánh, toàn ánh, song ánh hay không;
- nhận ra một quan hệ tương đương và mô tả các lớp tương đương của nó.

</div>

## Ví dụ mở đầu

Một hệ thống cấp mã số cho sinh viên. Mỗi sinh viên nhận đúng một mã: đó là một *ánh xạ* từ tập sinh viên vào tập mã. Hai câu hỏi tự nhiên:

- Có hai sinh viên nào trùng mã không? Nếu không, ánh xạ là *đơn ánh*.
- Mã nào cũng có người dùng không? Nếu có, ánh xạ là *toàn ánh*.

Khi cả hai đều đúng, từ mã ta tìm lại được đúng một sinh viên: ánh xạ có *nghịch đảo*. Trong đại số tuyến tính, câu hỏi "hệ $Ax = b$ có nghiệm không, có duy nhất không" chính là hai câu hỏi này cho ánh xạ $x \mapsto Ax$.

## Tập hợp

Một *tập hợp* là một bộ sưu tập các đối tượng, gọi là *phần tử*. Viết $x \in S$ nếu $x$ là phần tử của $S$, và $x \notin S$ nếu không.

Có hai cách mô tả tập hợp:

- liệt kê: $S = \{1, 2, 3\}$;
- mô tả bằng tính chất: $S = \{x \in \mathbb{Z} : 1 \le x \le 3\}$, đọc là "tập các số nguyên $x$ sao cho $1 \le x \le 3$".

Các tập số dùng trong khoá: $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{Z}$ (số nguyên), $\mathbb{Q}$ (số hữu tỉ), $\mathbb{R}$ (số thực), $\mathbb{C}$ (số phức, Bài 00-02).

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các phép toán tập hợp).** Cho hai tập $A$, $B$.

- $A \subseteq B$ ($A$ là *tập con* của $B$) nếu mọi phần tử của $A$ đều thuộc $B$. Hai tập bằng nhau khi $A \subseteq B$ và $B \subseteq A$.
- *Hợp*: $A \cup B = \{x : x \in A \text{ hoặc } x \in B\}$.
- *Giao*: $A \cap B = \{x : x \in A \text{ và } x \in B\}$.
- *Hiệu*: $A \setminus B = \{x \in A : x \notin B\}$.
- *Tích Descartes*: $A \times B = \{(a, b) : a \in A,\ b \in B\}$, tập các cặp có thứ tự.

Tập không có phần tử nào là *tập rỗng*, ký hiệu $\varnothing$.
</div>

Tích Descartes là nơi $\mathbb{R}^n$ ra đời: $\mathbb{R}^2 = \mathbb{R} \times \mathbb{R}$ là tập các cặp $(x_1, x_2)$, và $\mathbb{R}^n$ là tập các bộ $n$ số thực.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tập nghiệm của bất phương trình $x^2 < 4$ trong $\mathbb{R}$ là

$$
\{x \in \mathbb{R} : x^2 < 4\} = \{x \in \mathbb{R} : -2 < x < 2\} = (-2, 2).
$$

Với $A = \{1, 2, 3\}$ và $B = \{2, 3, 4\}$: $A \cup B = \{1, 2, 3, 4\}$, $A \cap B = \{2, 3\}$, $A \setminus B = \{1\}$.
</div>

Để chứng minh $A = B$, cách chuẩn là chứng minh hai chiều $A \subseteq B$ và $B \subseteq A$: lấy $x$ tuỳ ý trong một tập rồi chỉ ra $x$ thuộc tập kia. Ta sẽ dùng cách này nhiều lần, ví dụ khi chứng minh hai không gian con bằng nhau ở Chương 05.

## Ánh xạ

### Video ngắn: Ánh xạ (Đơn · Toàn · Song ánh) & Quan hệ tương đương

{% include reel.html src="la-0001-sets-maps-equivalence.mp4" caption="Video dài 3 phút 10 giây: Minh hoạ trực quan 3 tính chất đơn ánh, toàn ánh, song ánh, kiểm chứng hàm f(x) = x² trên 3 miền, lớp tương đương và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ánh xạ).** Một *ánh xạ* $f : X \to Y$ gán cho mỗi phần tử $x \in X$ đúng một phần tử $f(x) \in Y$. Tập $X$ là *tập nguồn*, $Y$ là *tập đích*. *Ảnh* của $f$ là

$$
f(X) = \{f(x) : x \in X\} \subseteq Y.
$$

Với $y \in Y$, *tạo ảnh* (hay *nghịch ảnh*) của $y$ là $f^{-1}(y) = \{x \in X : f(x) = y\}$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Đơn ánh, toàn ánh, song ánh).** Ánh xạ $f : X \to Y$ là

- *đơn ánh* nếu $f(x_1) = f(x_2)$ kéo theo $x_1 = x_2$ (hai phần tử khác nhau có ảnh khác nhau);
- *toàn ánh* nếu với mọi $y \in Y$ có $x \in X$ sao cho $f(x) = y$ (tức $f(X) = Y$);
- *song ánh* nếu vừa đơn ánh vừa toàn ánh.
</div>

Nói theo phương trình: $f$ là đơn ánh khi phương trình $f(x) = y$ có *nhiều nhất* một nghiệm với mọi $y$; toàn ánh khi nó có *ít nhất* một nghiệm với mọi $y$; song ánh khi nó có *đúng* một nghiệm.

<div class="textbook-example" markdown="1">
**Ví dụ 2.**

- $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$ không đơn ánh ($f(-1) = f(1)$) và không toàn ánh (không có $x$ nào với $f(x) = -1$).
- $g : \mathbb{R} \to [0, \infty)$, $g(x) = x^2$ là toàn ánh nhưng không đơn ánh. Cùng công thức, đổi tập đích thì tính chất đổi.
- $h : \mathbb{R} \to \mathbb{R}$, $h(x) = 2x + 1$ là song ánh: $2x + 1 = y$ có đúng một nghiệm $x = (y - 1)/2$.
- $p : \mathbb{R}^2 \to \mathbb{R}$, $p(x_1, x_2) = x_1$ là toàn ánh nhưng không đơn ánh: mọi điểm trên một đường thẳng đứng có cùng ảnh.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Hợp và nghịch đảo).** Với $f : X \to Y$ và $g : Y \to Z$, *ánh xạ hợp* $g \circ f : X \to Z$ là $(g \circ f)(x) = g(f(x))$. *Ánh xạ đồng nhất* trên $X$ là $\mathrm{id}_X(x) = x$. Ánh xạ $g : Y \to X$ là *nghịch đảo* của $f$ nếu $g \circ f = \mathrm{id}_X$ và $f \circ g = \mathrm{id}_Y$; khi đó viết $g = f^{-1}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Ánh xạ $f : X \to Y$ có nghịch đảo khi và chỉ khi $f$ là song ánh. Nghịch đảo, nếu có, là duy nhất.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Nếu $f$ song ánh, với mỗi $y$ có đúng một $x$ để $f(x) = y$; đặt $g(y) = x$ thì $g \circ f = \mathrm{id}_X$ và $f \circ g = \mathrm{id}_Y$. Ngược lại, nếu có $g$: từ $f(x_1) = f(x_2)$ suy ra $x_1 = g(f(x_1)) = g(f(x_2)) = x_2$, nên $f$ đơn ánh; với mọi $y$ có $f(g(y)) = y$, nên $f$ toàn ánh. Nếu $g$ và $g'$ đều là nghịch đảo thì $g = g \circ (f \circ g') = (g \circ f) \circ g' = g'$.
</div>

Ở Chương 03, ma trận vuông $A$ khả nghịch đúng khi ánh xạ $x \mapsto Ax$ là song ánh từ $\mathbb{R}^n$ vào $\mathbb{R}^n$; ở Chương 06, đơn ánh tương ứng với hạt nhân bằng $\{0\}$ và toàn ánh tương ứng với ảnh bằng cả tập đích.

## Quan hệ tương đương

<div class="textbook-definition" markdown="1">
**Định nghĩa 5 (Quan hệ tương đương).** Một *quan hệ* $\sim$ trên tập $X$ là một cách nói hai phần tử "có liên hệ" hay không. Quan hệ $\sim$ là *quan hệ tương đương* nếu với mọi $x, y, z \in X$:

1. *phản xạ*: $x \sim x$;
2. *đối xứng*: $x \sim y$ kéo theo $y \sim x$;
3. *bắc cầu*: $x \sim y$ và $y \sim z$ kéo theo $x \sim z$.

*Lớp tương đương* của $x$ là $[x] = \{y \in X : y \sim x\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Các lớp tương đương của một quan hệ tương đương trên $X$ phủ kín $X$, và hai lớp bất kỳ hoặc trùng nhau hoặc rời nhau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Mỗi $x$ thuộc lớp $[x]$ vì $x \sim x$. Giả sử $z \in [x] \cap [y]$. Khi đó $z \sim x$ và $z \sim y$, nên $x \sim y$ (đối xứng rồi bắc cầu). Với $w \in [x]$ thì $w \sim x \sim y$, nên $w \in [y]$; vậy $[x] \subseteq [y]$, và tương tự $[y] \subseteq [x]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.**

- Trên $\mathbb{Z}$, đặt $a \sim b$ nếu $a - b$ chia hết cho 2. Có hai lớp: số chẵn và số lẻ. Đây là nền của trường $\mathbb{F}_2$ ở Bài 00-02.
- Trên tập các ma trận cỡ $m \times n$, đặt $A \sim B$ nếu biến đổi được $A$ thành $B$ bằng các phép biến đổi sơ cấp trên hàng. Đây là quan hệ tương đương (mỗi phép biến đổi có phép ngược), và mỗi lớp chứa đúng một ma trận bậc thang rút gọn (Chương 02).
- Ở Chương 06, "đồng dạng" $B = P^{-1} A P$ là một quan hệ tương đương trên ma trận vuông.
</div>

## Ứng dụng: phân loại bằng lớp tương đương

Quan hệ tương đương là cách toán học nói "coi như giống nhau". Khi giải $Ax = b$, ta thay hệ bằng một hệ tương đương đơn giản hơn; mọi hệ trong cùng lớp có cùng tập nghiệm. Khi nghiên cứu ánh xạ tuyến tính, ta chọn trong lớp các ma trận đồng dạng một đại diện đơn giản nhất (ma trận chéo ở Chương 09). Tư duy "chọn đại diện tốt cho mỗi lớp" xuất hiện xuyên suốt khoá học.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter00/anh_xa.html" title="Minh hoạ: sơ đồ mũi tên của ánh xạ" description="Nối các phần tử của A với B, xem ánh xạ có là đơn ánh, toàn ánh, song ánh không." height="620px" %}

## Bài tập

**Bài tập 1.** Viết tập nghiệm thực của $|x - 1| \le 3$ bằng ký hiệu tập hợp và dưới dạng khoảng.

<details>
<summary>Đáp án</summary>

$\{x \in \mathbb{R} : |x - 1| \le 3\} = \{x \in \mathbb{R} : -2 \le x \le 4\} = [-2, 4]$.

</details>

**Bài tập 2.** Với $A = \{1, 2\}$, $B = \{a, b, c\}$, liệt kê $A \times B$. Tập này có bao nhiêu phần tử?

<details>
<summary>Đáp án</summary>

$\{(1,a), (1,b), (1,c), (2,a), (2,b), (2,c)\}$, gồm $2 \cdot 3 = 6$ phần tử.

</details>

**Bài tập 3.** Ánh xạ nào sau đây là đơn ánh, toàn ánh, song ánh?
(a) $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$.
(b) $g : \mathbb{R}^2 \to \mathbb{R}^2$, $g(x_1, x_2) = (x_1 + x_2,\ x_1 - x_2)$.
(c) $h : \mathbb{R} \to \mathbb{R}^2$, $h(t) = (t, 2t)$.

<details>
<summary>Đáp án</summary>

(a) Song ánh: $x^3 = y$ có đúng một nghiệm thực $x = \sqrt[3]{y}$.
(b) Song ánh: hệ $x_1 + x_2 = y_1$, $x_1 - x_2 = y_2$ có đúng một nghiệm $x_1 = (y_1 + y_2)/2$, $x_2 = (y_1 - y_2)/2$.
(c) Đơn ánh nhưng không toàn ánh: ảnh chỉ là đường thẳng $y_2 = 2 y_1$, không chứa $(1, 0)$.

</details>

**Bài tập 4.** Chứng minh: nếu $f : X \to Y$ và $g : Y \to Z$ đều là đơn ánh thì $g \circ f$ là đơn ánh.

<details>
<summary>Đáp án</summary>

Nếu $g(f(x_1)) = g(f(x_2))$ thì $f(x_1) = f(x_2)$ vì $g$ đơn ánh, rồi $x_1 = x_2$ vì $f$ đơn ánh.

</details>

**Bài tập 5 (nâng cao).** Trên $\mathbb{R}^2$, đặt $u \sim v$ nếu $u - v$ nằm trên đường thẳng $L = \{t(1, 1) : t \in \mathbb{R}\}$. Chứng minh $\sim$ là quan hệ tương đương và mô tả các lớp tương đương bằng hình học.

<details>
<summary>Đáp án</summary>

Phản xạ: $u - u = 0 \in L$. Đối xứng: nếu $u - v = t(1,1)$ thì $v - u = (-t)(1,1)$. Bắc cầu: $(u - v) + (v - w) = (t + s)(1,1)$. Lớp của $u$ là $u + L$, đường thẳng qua $u$ song song với $L$. Các lớp là các đường thẳng song song với $L$; đây là ví dụ đầu tiên của "không gian thương".

</details>

**Bài tập 6 (cơ bản).** Cho $A = \{1, 2, 3, 4\}$ và $B = \{2, 4, 6\}$. Tìm $A \cup B$, $A \cap B$, $A \setminus B$, và $B \setminus A$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $A \cup B = \{1, 2, 3, 4, 6\}$.
- $A \cap B = \{2, 4\}$.
- $A \setminus B = \{1, 3\}$.
- $B \setminus A = \{6\}$.

</details>

**Bài tập 7 (cơ bản).** Cho ánh xạ $f : \mathbb{R} \to \mathbb{R}$ xác định bởi $f(x) = 2x - 5$. Chứng minh $f$ là song ánh và tìm ánh xạ ngược $f^{-1}(y)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Với mọi $y \in \mathbb{R}$, phương trình $2x - 5 = y$ có nghiệm duy nhất $x = \dfrac{y + 5}{2}$. Do đó $f$ vừa đơn ánh vừa toàn ánh, nên $f$ là song ánh và $f^{-1}(y) = \dfrac{y + 5}{2}$.

</details>

**Bài tập 8 (vận dụng).** Cho $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$. Tìm ảnh $f([-1, 2])$ và nghịch ảnh $f^{-1}([1, 4])$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Khi $x \in [-1, 2]$, giá trị nhỏ nhất của $x^2$ là $0$ (tại $x = 0$) và lớn nhất là $4$ (tại $x = 2$), nên $f([-1, 2]) = [0, 4]$.
- $f^{-1}([1, 4]) = \{x \in \mathbb{R} : 1 \le x^2 \le 4\} = [-2, -1] \cup [1, 2]$.

</details>

**Bài tập 9 (vận dụng).** Chứng minh công thức De Morgan: với mọi tập con $A, B \subseteq X$, ta có $(A \cup B)^c = A^c \cap B^c$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Với mọi $x \in X$:
$$x \in (A \cup B)^c \iff x \notin A \cup B \iff (x \notin A \text{ và } x \notin B) \iff (x \in A^c \text{ và } x \in B^c) \iff x \in A^c \cap B^c.$$

</details>

**Bài tập 10 (vận dụng).** Trên tập số nguyên $\mathbb{Z}$, định nghĩa $a \equiv b \pmod 3$ nếu $a - b$ chia hết cho $3$. Chứng minh đây là một quan hệ tương đương và liệt kê tất cả các lớp tương đương phân biệt.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- **Phản xạ:** $a - a = 0 = 3 \cdot 0$.
- **Đối xứng:** Nếu $a - b = 3k$ thì $b - a = 3(-k)$.
- **Bắc cầu:** Nếu $a - b = 3k$ và $b - c = 3m$ thì $a - c = 3(k + m)$.
- Có đúng $3$ lớp tương đương là $[0] = \{3k : k \in \mathbb{Z}\}$, $[1] = \{3k + 1 : k \in \mathbb{Z}\}$, và $[2] = \{3k + 2 : k \in \mathbb{Z}\}$.

</details>

**Bài tập 11 (nâng cao).** Cho $f : X \to Y$ và $g : Y \to Z$. Chứng minh rằng nếu $g \circ f$ là toàn ánh thì $g$ là toàn ánh. Có suy ra $f$ là toàn ánh được không? Cho phản ví dụ nếu không.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Lấy bất kỳ $z \in Z$. Vì $g \circ f$ toàn ánh nên tồn tại $x \in X$ sao cho $g(f(x)) = z$. Đặt $y = f(x) \in Y$, ta có $g(y) = z$, suy ra $g$ toàn ánh.
Tuy nhiên $f$ **không nhất thiết** toàn ánh. Phản ví dụ: $X = \{1\}$, $Y = \{1, 2\}$, $Z = \{0\}$, $f(1) = 1$, $g(1) = g(2) = 0$. Khi đó $(g \circ f)(1) = 0$ (toàn ánh), nhưng $f$ không toàn ánh vì $2 \notin \operatorname{im} f$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tập hợp viết bằng liệt kê hoặc mô tả $\{x \in S : \dots\}$; chứng minh $A = B$ bằng hai chiều $A \subseteq B$, $B \subseteq A$.
- $\mathbb{R}^n$ là tích Descartes của $n$ bản $\mathbb{R}$.
- Đơn ánh: $f(x) = y$ có nhiều nhất một nghiệm; toàn ánh: có ít nhất một nghiệm; song ánh: đúng một nghiệm, tương đương với có nghịch đảo.
- Quan hệ tương đương (phản xạ, đối xứng, bắc cầu) chia tập thành các lớp rời nhau.
</div>
