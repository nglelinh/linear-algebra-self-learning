---
layout: post
title: "Hình chiếu vuông góc"
chapter: '07'
order: 4
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Hình chiếu lên đường thẳng và không gian con, ma trận chiếu P = A(AᵀA)⁻¹Aᵀ, và hình chiếu là điểm gần nhất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính hình chiếu của một vector lên một đường thẳng và lên một không gian con;
- phân rã duy nhất $x = \hat{x} + (x - \hat{x})$ với $\hat{x} \in W$ và $x - \hat{x} \in W^\perp$;
- lập ma trận chiếu $P = A(A^T A)^{-1} A^T$, kiểm tra $P^2 = P$, $P^T = P$, và áp dụng định lý xấp xỉ tốt nhất.

</div>

## 1. Bài toán mở đầu

Một chiếc drone bay tới điểm $b = (6, 0, 0)$, nhưng nó chỉ được phép di chuyển trong một mặt phẳng $W$ đi qua gốc tọa độ, căng bởi $a_1 = (1, 1, 1)$ và $a_2 = (0, 1, 2)$. Điểm nào trên $W$ gần mục tiêu $b$ nhất? Trực giác hình học cho ta câu trả lời ngay: hãy hạ đường vuông góc từ $b$ xuống mặt phẳng $W$.

**Câu hỏi:** Làm sao biến trực giác "hạ đường vuông góc" thành công thức đại số cho bất kỳ không gian con $W$ nào (kể cả trong không gian hàm), và vì sao điểm hạ vuông góc luôn là điểm gần nhất?

## 2. Trực giác và Khám phá

Khi chiếu điểm $x$ lên một đường thẳng $\operatorname{span}\{a\}$, ta tìm điểm $ta$ trên đường thẳng sao cho "dây nối" $x - ta$ vuông góc với $a$. Điều kiện $\langle x - ta, a \rangle = 0$ giải ra đúng một giá trị $t = \frac{\langle x, a \rangle}{\langle a, a \rangle}$.

Tổng quát lên không gian con $W$ bất kỳ, ta tách $x$ thành hai thành phần vuông góc với nhau: $\hat{x} \in W$ (bóng của $x$ trên $W$) và phần dư $z = x - \hat{x} \in W^\perp$ (vuông góc với mọi vector trong $W$). Khi chọn một điểm $w \in W$ bất kỳ khác $\hat{x}$, tam giác tạo bởi $x$, $\hat{x}$ và $w$ là một **tam giác vuông** tại $\hat{x}$. Theo định lý Pythagore, cạnh huyền $x - w$ luôn dài hơn cạnh góc vuông $x - \hat{x}$—vì thế $\hat{x}$ chính là điểm của $W$ gần $x$ nhất!

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter07/hinh_chieu_3d.html?mode=plane" title="Minh hoạ: hình chiếu vuông góc trong ℝ³" description="Kéo y: ŷ là điểm gần y nhất trong W, phần dư z vuông góc với W." height="720px" %}

### Video ngắn: Hình chiếu là điểm gần nhất

{% include reel.html src="projection-3d.mp4" caption="Mặt phẳng C(A) với a₁ = (1; 0; 1), a₂ = (0; 1; 0) và điểm b = (0; 1; 2) ở ngoài. Cho p chạy trên mặt phẳng: |b − p| nhỏ nhất bằng √2 ≈ 1,41 tại p = (1; 1; 1), đúng lúc b − p vuông góc với cả hai cột, nên AᵀA x̂ = Aᵀb. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_projection.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Phép chiếu trực giao hạ đường vuông góc từ đầu mút v xuống đường thẳng chứa u để tìm hình bóng gần nhất proj_u(v)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chiếu lên đường thẳng).** Cho $a \ne 0$. *Hình chiếu* của $x$ lên đường thẳng $\operatorname{span}\{a\}$ là

$$
\operatorname{proj}_a x = \frac{\langle x, a \rangle}{\langle a, a \rangle}\, a.
$$
</div>

Đây là vector duy nhất $ta$ trên đường thẳng sao cho $x - ta \perp a$. Với tích vô hướng thông thường trên $\mathbb{R}^n$, ma trận của phép chiếu lên $\operatorname{span}\{a\}$ là

$$
P = \frac{a a^T}{a^T a},
$$

vì $P x = a\, (a^T x) / (a^T a)$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân rã trực giao).** Cho $W$ là không gian con hữu hạn chiều của không gian tích vô hướng $V$. Mọi $x \in V$ viết được duy nhất dưới dạng

$$
x = \hat{x} + z, \qquad \hat{x} \in W,\ z \in W^\perp.
$$

Nếu $u_1, \dots, u_k$ là cơ sở trực giao của $W$ thì

$$
\hat{x} = \operatorname{proj}_W x = \sum_{i=1}^k \frac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle}\, u_i.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $\hat{x}$ như công thức và $z = x - \hat{x}$. Với mỗi $j$, do các $u_i$ trực giao, $\langle z, u_j \rangle = \langle x, u_j \rangle - \frac{\langle x, u_j \rangle}{\langle u_j, u_j \rangle} \langle u_j, u_j \rangle = 0$, nên $z \in W^\perp$. Tính duy nhất: nếu $\hat{x} + z = \hat{x}' + z'$ thì $\hat{x} - \hat{x}' = z' - z$ nằm trong $W \cap W^\perp = \{0\}$, suy ra $\hat{x} = \hat{x}'$ và $z = z'$.
</div>

Chú ý: công thức tổng chỉ đúng khi cơ sở *trực giao*. Với cơ sở bất kỳ trong $\mathbb{R}^m$, dùng công thức ma trận dưới đây.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ma trận chiếu).** Cho $A$ là ma trận $m \times k$ có các cột độc lập tuyến tính và $W = \operatorname{Col} A \subseteq \mathbb{R}^m$. Khi đó $A^T A$ khả nghịch, và

$$
\operatorname{proj}_W b = A \hat{c}, \quad \text{với } A^T A\, \hat{c} = A^T b, \qquad P = A (A^T A)^{-1} A^T.
$$

Ma trận $P$ thoả $P^2 = P$ và $P^T = P$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A^T A$ khả nghịch vì $\operatorname{Null}(A^T A) = \operatorname{Null} A = \{0\}$ (Bài tập 5, Bài 07-03). Hình chiếu có dạng $A\hat{c}$ và phần dư $b - A\hat{c}$ vuông góc với mọi cột của $A$, tức $A^T(b - A\hat{c}) = 0$. Giải ra $\hat{c} = (A^T A)^{-1} A^T b$. Cuối cùng $P^2 = A (A^TA)^{-1} A^T A (A^TA)^{-1} A^T = P$, và $P^T = P$ vì $(A^T A)^{-1}$ đối xứng.
</div>

Ta cũng có $I - P$ là ma trận chiếu lên $W^\perp$.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Xấp xỉ tốt nhất).** Với $W$ và $\hat{x} = \operatorname{proj}_W x$ như Định lý 1, với mọi $w \in W$ khác $\hat{x}$:

$$
\lVert x - \hat{x} \rVert < \lVert x - w \rVert.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $x - w = (x - \hat{x}) + (\hat{x} - w)$. Số hạng đầu thuộc $W^\perp$, số hạng sau thuộc $W$, nên chúng trực giao. Theo Pythagore, $\lVert x - w \rVert^2 = \lVert x - \hat{x} \rVert^2 + \lVert \hat{x} - w \rVert^2 > \lVert x - \hat{x} \rVert^2$ khi $w \ne \hat{x}$.
</div>

Định lý 3 là nền tảng của Chương 08: khi $Ax = b$ vô nghiệm, ta thay $b$ bằng điểm gần nhất $\hat{b} \in \operatorname{Col} A$, và phương trình $A^T A \hat{c} = A^T b$ ở Định lý 2 chính là *phương trình chuẩn*.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (chiếu lên đường thẳng).** Chiếu $x = (1, 2, 3)$ lên $a = (1, 1, 1)$: $\operatorname{proj}_a x = \tfrac{6}{3}(1, 1, 1) = (2, 2, 2)$. Phần dư $x - (2, 2, 2) = (-1, 0, 1)$ vuông góc với $a$. Phần dư này chính là hình chiếu của $x$ lên mặt phẳng $x_1 + x_2 + x_3 = 0$, phần bù trực giao của đường thẳng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (giải bài toán mở đầu).** Với $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$ và $b = (6, 0, 0)$:

$$
A^T A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}, \qquad A^T b = \begin{bmatrix} 6 \\ 0 \end{bmatrix}.
$$

Giải $3c_1 + 3c_2 = 6$, $3c_1 + 5c_2 = 0$ được $c_2 = -3$, $c_1 = 5$. Hình chiếu $\hat{b} = 5(1,1,1) - 3(0,1,2) = (5, 2, -1)$, phần dư $b - \hat{b} = (1, -2, 1)$. Kiểm tra: $(1,-2,1) \cdot (1,1,1) = 0$ và $(1,-2,1) \cdot (0,1,2) = 0$. Ma trận chiếu là

$$
P = \frac{1}{6} \begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix}, \qquad I - P = \frac{1}{6}(1,-2,1)(1,-2,1)^T.
$$
</div>

## 5. Ứng dụng

Trong $C[0, 1]$ với tích vô hướng tích phân, tìm hàm bậc nhất $a + bx$ gần $f(x) = x^2$ nhất theo chuẩn bình phương trung bình chính là tìm hình chiếu của $x^2$ lên $W = \operatorname{span}\{1, x\}$. Điều kiện phần dư vuông góc với $1$ và $x$ cho hệ phương trình chuẩn

$$
\begin{bmatrix} \langle 1, 1 \rangle & \langle x, 1 \rangle \\ \langle 1, x \rangle & \langle x, x \rangle \end{bmatrix} \begin{bmatrix} a \\ b \end{bmatrix} = \begin{bmatrix} \langle x^2, 1 \rangle \\ \langle x^2, x \rangle \end{bmatrix}, \quad\text{tức}\quad \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} \begin{bmatrix} a \\ b \end{bmatrix} = \begin{bmatrix} 1/3 \\ 1/4 \end{bmatrix}.
$$

Nghiệm là $a = -1/6$, $b = 1$: đường thẳng $x - \tfrac{1}{6}$ là xấp xỉ bình phương trung bình tốt nhất của $x^2$ trên $[0, 1]$. Cùng ý tưởng chiếu lên không gian hàm trực giao tạo nên chuỗi Fourier và phép nén tín hiệu số (JPEG, MP3).

## 6. Bài tập và mở rộng

**Tầng 1 (Nhận biết).** Tính hình chiếu vuông góc của $x = (4, -2, 1)$ lên đường thẳng $\operatorname{span}\{a\}$ với $a = (1, 1, 1)$ và tìm khoảng cách từ $x$ đến đường thẳng đó.

<details markdown="1">
<summary>Đáp án</summary>

$\hat{x} = \frac{x \cdot a}{a \cdot a} a = \frac{4 - 2 + 1}{3}(1, 1, 1) = (1, 1, 1)$. Phần dư $z = x - \hat{x} = (3, -3, 0)$, nên khoảng cách là $\lVert z \rVert = \sqrt{9 + 9 + 0} = 3\sqrt{2}$.

</details>

**Tầng 2 (Kỹ năng cơ bản).** Tìm ma trận chiếu $P$ lên không gian cột của $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$ và tính hình chiếu của $b = (3, 0, 0)$ lên $\operatorname{Col} A$.

<details markdown="1">
<summary>Đáp án</summary>

$A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, suy ra $(A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$. Nhân ra được $P = A(A^T A)^{-1}A^T = \frac{1}{3}\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Với $b = (3, 0, 0)$, $\hat{b} = Pb = (2, -1, 1)$.

</details>

**Tầng 3 (Vận dụng).** Trong $C[-1, 1]$ với tích vô hướng $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$, tìm hình chiếu vuông góc của $f(x) = x^3$ lên không gian con $W = \operatorname{span}\{1, x\}$.

<details markdown="1">
<summary>Đáp án</summary>

Hai hàm $1$ và $x$ trực giao trên $[-1, 1]$ vì $\int_{-1}^1 x\,dx = 0$. Do đó hình chiếu của $x^3$ là $\hat{f}(x) = \frac{\langle x^3, 1 \rangle}{\langle 1, 1 \rangle} \cdot 1 + \frac{\langle x^3, x \rangle}{\langle x, x \rangle} \cdot x$. Ta có $\langle x^3, 1 \rangle = \int_{-1}^1 x^3\,dx = 0$, $\langle x^3, x \rangle = \int_{-1}^1 x^4\,dx = \frac{2}{5}$, và $\langle x, x \rangle = \int_{-1}^1 x^2\,dx = \frac{2}{3}$. Suy ra $\hat{f}(x) = \frac{2/5}{2/3}x = \frac{3}{5}x$.

</details>

**Tầng 4 (Chứng minh).** Giả sử $P$ là ma trận chiếu vuông góc lên không gian con $W \subseteq \mathbb{R}^n$ (tức $P^2 = P$ và $P^T = P$). Chứng minh rằng $I - P$ cũng là ma trận chiếu vuông góc, và ảnh của $I - P$ chính là $W^\perp$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $(I - P)^T = I - P^T = I - P$, và $(I - P)^2 = I - 2P + P^2 = I - 2P + P = I - P$, nên $I - P$ là ma trận chiếu vuông góc. Với mọi $x \in \mathbb{R}^n$ và $w \in W$ (nên $Pw = w$), ta có $w^T (I - P)x = (Pw)^T (I - P)x = w^T P(I - P)x = w^T (P - P^2)x = 0$, nên $(I - P)x \in W^\perp$. Ngược lại, nếu $z \in W^\perp$ thì $Pz \in W$ và $Pz \perp z - Pz$, dẫn tới $\lVert Pz \rVert^2 = \langle Pz, z \rangle = 0$ (vì $z \in W^\perp, Pz \in W$), nên $Pz = 0$ và $(I - P)z = z$.

</details>

**Tầng 5 (Thử thách / Mở rộng).** Cho ma trận $A$ cỡ $m \times k$ có các cột độc lập tuyến tính và $P = A(A^T A)^{-1} A^T$. Hãy chứng minh các trị riêng thực của $P$ chỉ có thể là $0$ hoặc $1$, từ đó giải thích vì sao hạng của $P$ bằng $\operatorname{tr}(P) = k$. Điều gì xảy ra với $P$ khi ta thay các cột của $A$ bằng một cơ sở khác của cùng không gian cột $\operatorname{Col} A$?

**Luyện tập thêm.**

**Bài tập 1.** Tính hình chiếu của $(1, 2, 3)$ lên mặt phẳng $x + y + z = 0$.

<details>
<summary>Đáp án</summary>

Mặt phẳng là phần bù trực giao của $n = (1, 1, 1)$. Trừ đi thành phần theo $n$: $(1,2,3) - \tfrac{6}{3}(1,1,1) = (-1, 0, 1)$.

</details>

**Bài tập 2.** Tìm ma trận chiếu lên đường thẳng qua $a = (1, 2)$ trong $\mathbb{R}^2$ và chiếu $x = (3, 1)$ lên đường thẳng đó.

<details>
<summary>Đáp án</summary>

$P = \tfrac{1}{5}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ (khớp với Bài 06-05). $Px = \tfrac{1}{5}(5, 10) = (1, 2)$.

</details>

**Bài tập 3.** Chiếu $x = (1, 1, 1, 1)$ lên $W = \operatorname{span}\{(1, 1, 0, 0), (0, 0, 1, -1)\}$ trong $\mathbb{R}^4$.

<details>
<summary>Đáp án</summary>

Hai vector đã trực giao. $\hat{x} = \tfrac{2}{2}(1,1,0,0) + \tfrac{0}{2}(0,0,1,-1) = (1, 1, 0, 0)$. Phần dư $(0, 0, 1, 1)$ vuông góc với cả hai vector.

</details>

**Bài tập 4.** Chứng minh: nếu $P$ là ma trận đối xứng thoả $P^2 = P$ thì $Px \perp x - Px$ với mọi $x$.

<details>
<summary>Đáp án</summary>

$(Px)^T (x - Px) = x^T P^T x - x^T P^T P x = x^T P x - x^T P^2 x = x^T P x - x^T P x = 0$.

</details>

**Bài tập 5 (nâng cao).** Cho $P$ là ma trận chiếu lên không gian con $W$ có $\dim W = k$ trong $\mathbb{R}^n$. Chứng minh $\operatorname{tr} P = k$.

<details>
<summary>Đáp án</summary>

Chọn cơ sở trực chuẩn $u_1, \dots, u_k$ của $W$ và đặt $Q = [u_1 \cdots u_k]$. Khi đó $Q^T Q = I_k$ và $P = Q(Q^TQ)^{-1}Q^T = QQ^T$. Vậy $\operatorname{tr} P = \operatorname{tr}(QQ^T) = \operatorname{tr}(Q^TQ) = \operatorname{tr} I_k = k$.

</details>

**Bài tập 6 (cơ bản).** Tìm hình chiếu vuông góc của $b = (3, 1, 5)$ lên đường thẳng đi qua $a = (1, 2, -2)$, và kiểm tra phần dư $b - \hat{b}$ vuông góc với $a$.

<details markdown="1">
<summary>Đáp án</summary>

$\hat{b} = \frac{b \cdot a}{a \cdot a} a = \frac{3 + 2 - 10}{1 + 4 + 4}(1, 2, -2) = -\frac{5}{9}(1, 2, -2) = \left(-\frac{5}{9}, -\frac{10}{9}, \frac{10}{9}\right)$. Phần dư $b - \hat{b} = \left(\frac{32}{9}, \frac{19}{9}, \frac{35}{9}\right)$ có tích vô hướng với $a$ bằng $\frac{32 + 38 - 70}{9} = 0$.

</details>

**Bài tập 7 (cơ bản).** Chiếu $b = (2, 1, 3, -1)$ lên $W = \operatorname{span}\{(1, 1, 0, 0),\ (0, 0, 1, 1)\}$ và tính khoảng cách từ $b$ đến $W$.

<details markdown="1">
<summary>Đáp án</summary>

Hai vector cơ sở đã trực giao. $\hat{b} = \frac{3}{2}(1, 1, 0, 0) + \frac{2}{2}(0, 0, 1, 1) = \left(\frac{3}{2}, \frac{3}{2}, 1, 1\right)$. Phần dư $b - \hat{b} = \left(\frac{1}{2}, -\frac{1}{2}, 2, -2\right)$, nên khoảng cách $d(b, W) = \lVert b - \hat{b} \rVert = \sqrt{\frac{1}{4} + \frac{1}{4} + 4 + 4} = \sqrt{\frac{17}{2}}$.

</details>

**Bài tập 8 (vận dụng).** Cho $W = \operatorname{Col} A$ với $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$. Tính ma trận chiếu $P = A(A^T A)^{-1} A^T$ lên $W$ và chiếu vector $b = (3, 0, 3)$.

<details markdown="1">
<summary>Đáp án</summary>

$A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $(A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$, nên $P = \frac{1}{3}\begin{bmatrix} 2 & 1 & -1 \\ 1 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}$. Khi đó $\hat{b} = Pb = (1, 2, 1)$.

</details>

**Bài tập 9 (vận dụng).** Trong $C[-1, 1]$ với $\langle f, g \rangle = \int_{-1}^{1} f(x)g(x)\,dx$, tìm đa thức bậc nhất $a + bx$ xấp xỉ tốt nhất (gần nhất theo chuẩn tích phân) cho hàm $f(x) = x^2$.

<details markdown="1">
<summary>Đáp án</summary>

Hai hàm $1$ và $x$ trực giao trên $[-1, 1]$ vì $\int_{-1}^1 x\,dx = 0$. Hình chiếu của $x^2$ lên $\operatorname{span}\{1, x\}$ là $a \cdot 1 + b \cdot x$ với $a = \frac{\int_{-1}^1 x^2\,dx}{\int_{-1}^1 1\,dx} = \frac{2/3}{2} = \frac{1}{3}$ và $b = \frac{\int_{-1}^1 x^3\,dx}{\int_{-1}^1 x^2\,dx} = 0$. Đa thức tốt nhất là $p(x) = \frac{1}{3}$.

</details>

**Bài tập 10 (vận dụng).** Cho $u \in \mathbb{R}^n$ là vector đơn vị ($\lVert u \rVert = 1$) và đặt $P = u u^T$. Kiểm tra $P^2 = P$, $P^T = P$, và giải thích ý nghĩa hình học của $I - P$.

<details markdown="1">
<summary>Đáp án</summary>

$P^2 = u(u^T u)u^T = u(1)u^T = P$ và $P^T = (u^T)^T u^T = u u^T = P$. Với mọi $x$, $Px$ là hình chiếu của $x$ lên đường thẳng qua $u$, còn $(I - P)x = x - Px$ là thành phần của $x$ vuông góc với $u$ (tức hình chiếu lên siêu phẳng $u^\perp$).

</details>

**Bài tập 11 (nâng cao).** Chứng minh định lý xấp xỉ tốt nhất: nếu $\hat{x} = \operatorname{proj}_W(x)$ thì $\lVert x - \hat{x} \rVert < \lVert x - w \rVert$ với mọi $w \in W$, $w \ne \hat{x}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $x - w = (x - \hat{x}) + (\hat{x} - w)$. Vì $x - \hat{x} \in W^\perp$ và $\hat{x} - w \in W$, hai vector này trực giao. Theo định lý Pythagore, $\lVert x - w \rVert^2 = \lVert x - \hat{x} \rVert^2 + \lVert \hat{x} - w \rVert^2 > \lVert x - \hat{x} \rVert^2$ do $w \ne \hat{x}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hình chiếu lên đường thẳng: $\operatorname{proj}_a x = \dfrac{\langle x, a \rangle}{\langle a, a \rangle} a$, ma trận $aa^T / a^Ta$.
- Mọi $x$ phân rã duy nhất $x = \hat{x} + z$ với $\hat{x} \in W$, $z \in W^\perp$; với cơ sở trực giao, $\hat{x}$ là tổng các hình chiếu lên từng vector.
- Lên $\operatorname{Col} A$: giải $A^T A \hat{c} = A^T b$; $P = A(A^TA)^{-1}A^T$, $P^2 = P = P^T$.
- $\hat{x}$ là điểm của $W$ gần $x$ nhất (định lý xấp xỉ tốt nhất).
</div>
