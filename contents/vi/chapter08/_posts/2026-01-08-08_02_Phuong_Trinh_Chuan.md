---
layout: post
title: "Phương trình chuẩn"
chapter: '08'
order: 2
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Nghiệm bình phương tối thiểu thoả AᵀAx = Aᵀb; nghiệm duy nhất khi các cột của A độc lập tuyến tính."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- suy ra phương trình chuẩn $A^T A \hat{x} = A^T b$ bằng hình học và bằng đạo hàm;
- giải phương trình chuẩn để khớp một đường thẳng vào dữ liệu;
- biết khi nào nghiệm bình phương tối thiểu duy nhất, và mô tả tập nghiệm khi nó không duy nhất.

</div>

## 1. Bài toán mở đầu

Bài 08-01 tìm đường thẳng tốt nhất bằng cách chiếu $b$ lên $\operatorname{Col} A$. Nhưng trong thực tế với hàng trăm điểm dữ liệu và nhiều biến, ta không thể vẽ hình trong $\mathbb{R}^m$ để chiếu: ta chỉ có ma trận $A$ cỡ $m \times n$ và vector $b \in \mathbb{R}^m$, và cần một hệ phương trình đại số cụ thể cho $\hat{x}$.

**Câu hỏi:** Làm thế nào chuyển điều kiện hình học "phần dư $b - A\hat{x}$ vuông góc với mọi cột của $A$" thành một hệ phương trình vuông $n \times n$ giải được trực tiếp để tìm $\hat{x}$, và khi nào nghiệm đó là duy nhất?

## 2. Trực giác và Khám phá

Điều kiện "phần dư $r = b - A\hat{x}$ vuông góc với mọi cột $a_1, \dots, a_n$ của $A$" có nghĩa là $a_j^T (b - A\hat{x}) = 0$ với mọi $j = 1, \dots, n$. Xếp $n$ tích vô hướng này thành một vector, ta được đúng một dòng ma trận:

$$
A^T(b - A\hat{x}) = 0 \qquad \Longleftrightarrow \qquad A^T A \hat{x} = A^T b.
$$

Hệ ban đầu $Ax = b$ có $m$ phương trình ($m > n$) và vô nghiệm; hệ mới $A^T A \hat{x} = A^T b$ chỉ có $n$ phương trình với $n$ ẩn, đối xứng, và **luôn có nghiệm**.

**Cách nhìn bằng giải tích:** Đặt $f(x) = \lVert Ax - b \rVert^2 = x^T A^T A x - 2 b^T A x + b^T b$. Gradient của $f$ là $\nabla f(x) = 2A^T A x - 2A^T b$. Cho $\nabla f(x) = 0$ thu được đúng $A^T A x = A^T b$. Vì $f$ là hàm bậc hai lồi ($A^T A$ nửa xác định dương), mọi điểm dừng đều là cực tiểu toàn cục.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=1" title="Minh hoạ: phương trình chuẩn" description="Kéo, thêm, bớt điểm: đường thẳng giải từ AᵀAx̂ = Aᵀb và tổng bình phương sai số." height="640px" %}

### Video ngắn: Phương trình chuẩn AᵀA x̂ = Aᵀb

{% include reel.html src="la-0802-normal-equations.mp4" caption="Hình học sai số trực giao r ⊥ Col(A), đáy paraboloid lồi, khớp đường thẳng hồi quy qua trọng tâm cho 5 điểm dữ liệu và trường hợp cột phụ thuộc tuyến tính." %}

{% include living-textbook.html src="living_textbook_least_squares.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Nghiệm bình phương tối thiểu từ hệ phương trình chuẩn AᵀA x̂ = Aᵀb cho đường hồi quy tối ưu cực tiểu hóa tổng bình phương sai số thẳng đứng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phương trình chuẩn).** Tập các nghiệm bình phương tối thiểu của $Ax = b$ trùng với tập nghiệm của *phương trình chuẩn*

$$
A^T A\, \hat{x} = A^T b.
$$

Phương trình chuẩn luôn có nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Định lý 1 của Bài 08-01, $\hat{x}$ là nghiệm bình phương tối thiểu khi và chỉ khi $b - A\hat{x}$ vuông góc với mọi cột của $A$, tức $A^T(b - A\hat{x}) = 0$, tương đương $A^T A \hat{x} = A^T b$. Phương trình luôn có nghiệm vì hình chiếu $\operatorname{proj}_{\operatorname{Col} A} b$ luôn tồn tại và nằm trong $\operatorname{Col} A$, nên có dạng $A\hat{x}$ với ít nhất một $\hat{x} \in \mathbb{R}^n$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Điều kiện nghiệm duy nhất).** Với ma trận $A$ cỡ $m \times n$, các điều sau tương đương:

1. $Ax = b$ có đúng một nghiệm bình phương tối thiểu với mọi $b \in \mathbb{R}^m$;
2. các cột của $A$ độc lập tuyến tính ($\operatorname{rank} A = n$);
3. $A^T A$ khả nghịch.

Khi đó nghiệm duy nhất là $\hat{x} = (A^T A)^{-1} A^T b$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (2) $\Leftrightarrow$ (3): $\operatorname{Null}(A^T A) = \operatorname{Null} A$ (Bài tập 5, Bài 07-03), và ma trận vuông $A^T A$ khả nghịch khi và chỉ khi không gian không của nó là $\{0\}$. (3) $\Rightarrow$ (1): phương trình chuẩn có nghiệm duy nhất $\hat{x} = (A^T A)^{-1} A^T b$. (1) $\Rightarrow$ (2): nếu có $z \ne 0$ sao cho $Az = 0$ thì $\hat{x} + z$ cũng là nghiệm bình phương tối thiểu, vì $A(\hat{x} + z) = A\hat{x}$.
</div>

**Khi nghiệm không duy nhất:** Nếu các cột của $A$ phụ thuộc tuyến tính, phương trình chuẩn có vô số nghiệm có dạng $\hat{x} + z$ với $z \in \operatorname{Null} A$. Mọi nghiệm đều cho cùng một hình chiếu $A\hat{x}$ và cùng sai số bình phương tối thiểu. Ví dụ: trong một mô hình dự báo giá nhà, nếu dùng cả "diện tích theo $\text{m}^2$" và "diện tích theo $\text{ft}^2$" làm hai biến, hai cột tỷ lệ với nhau, và chỉ có tổ hợp của hai hệ số được xác định. Người ta thường chọn nghiệm có chuẩn nhỏ nhất, cho bởi *giả nghịch đảo* (Chương 11), hoặc dùng hồi quy ridge (Bài 08-05).

<div class="content-box insight-box textbook-block" markdown="1">
**Tính chất hình học khi khớp đường thẳng:** Khi mô hình có hệ số tự do $y = C + Dt$ (cột đầu của $A$ là $\mathbf{1} = (1,\dots,1)^T$), phương trình đầu tiên của $A^T A \hat{x} = A^T b$ có dạng $\mathbf{1}^T(A\hat{x}) = \mathbf{1}^T b$, chia cho $m$ được $C + D\bar{t} = \bar{y}$. Như vậy đường thẳng hồi quy **luôn đi qua điểm trung bình** $(\bar{t}, \bar{y})$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khớp đường thẳng qua 5 điểm).** Khớp $y = C + Dt$ vào các điểm $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, $(4, 6)$. Ta có

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 3 \\ 4 \\ 4 \\ 6 \end{bmatrix}, \quad A^T A = \begin{bmatrix} 5 & 10 \\ 10 & 30 \end{bmatrix}, \quad A^T b = \begin{bmatrix} 18 \\ 47 \end{bmatrix}.
$$

Các phần tử có nghĩa rõ ràng: $5$ là số điểm, $10 = \sum t_i$, $30 = \sum t_i^2$, $18 = \sum y_i$, $47 = \sum t_i y_i$. Giải $5C + 10D = 18$, $10C + 30D = 47$: nhân phương trình đầu với $2$ rồi trừ đi được $10D = 11$, nên $D = \tfrac{11}{10} = 1{,}1$ và $C = \tfrac{18 - 11}{5} = \tfrac{7}{5} = 1{,}4$. Đường thẳng tốt nhất là

$$
y = 1{,}4 + 1{,}1\, t.
$$

Phần dư $r = b - A\hat{x} = \left(-\tfrac{2}{5}, \tfrac{1}{2}, \tfrac{2}{5}, -\tfrac{7}{10}, \tfrac{1}{5}\right)^T$. Kiểm tra: tổng các phần dư bằng $0$ (vuông góc với cột $(1,\dots,1)^T$), và $\sum t_i r_i = 0 + \tfrac12 + \tfrac45 - \tfrac{21}{10} + \tfrac45 = 0$ (vuông góc với cột $t$). Tổng bình phương sai lệch $\lVert r \rVert^2 = \tfrac{11}{10}$. Ngoài ra, với $\bar{t} = 2$ và $\bar{y} = 3{,}6$, ta thấy $1{,}4 + 1{,}1(2) = 3{,}6$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khi các cột phụ thuộc tuyến tính).** Cho $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ 0 & 0 \end{bmatrix}$ và $b = \begin{bmatrix} 5 \\ 5 \\ 2 \end{bmatrix}$. Ta có

$$
A^T A = \begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix}, \qquad A^T b = \begin{bmatrix} 15 \\ 30 \end{bmatrix}.
$$

Phương trình chuẩn rút gọn thành một phương trình $5x_1 + 10x_2 = 15 \Longleftrightarrow x_1 + 2x_2 = 3$. Mọi nghiệm bình phương tối thiểu đều có dạng $\hat{x} = (3 - 2s, s)^T$ với $s \in \mathbb{R}$, và đều cho cùng một hình chiếu $A\hat{x} = (3, 6, 0)^T$ với sai số $\lVert b - A\hat{x} \rVert^2 = 2^2 + (-1)^2 + 2^2 = 9$.
</div>

## 5. Ứng dụng

- **Hiệu chuẩn cảm biến:** Một cảm biến nhiệt cho điện áp $v$ phụ thuộc gần tuyến tính vào nhiệt độ $T$. Để hiệu chuẩn, kỹ sư đặt cảm biến vào $m$ bể nhiệt đã biết nhiệt độ $T_1, \dots, T_m$, ghi điện áp $v_1, \dots, v_m$, rồi khớp $v = C + DT$ bằng phương trình chuẩn. Hai tham số $C, D$ được nạp vào phần mềm để đổi điện áp đo được thành nhiệt độ. Dùng nhiều bể hơn hai làm giảm ảnh hưởng của nhiễu ở từng lần đo.
- **Ước lượng tham số trong kinh tế lượng:** Phương trình chuẩn $(X^T X)\hat{\beta} = X^T y$ là công thức ước lượng bình phương tối thiểu thông thường (OLS) nổi tiếng trong thống kê và kinh tế lượng, cho phép ước lượng đồng thời tác động của nhiều biến độc lập lên biến kết quả.

## 6. Bài tập và mở rộng

**Tầng 1 (Kiểm tra khái niệm).** Cho hệ $Ax = b$ với $A$ cỡ $5 \times 3$. Phương trình chuẩn $A^T A \hat{x} = A^T b$ có kích thước bao nhiêu, và nó có thể vô nghiệm không?

<details markdown="1">
<summary>Đáp án</summary>

Ma trận $A^T A$ có kích thước $3 \times 3$, nên phương trình chuẩn là một hệ vuông $3 \times 3$. Theo Định lý 1, phương trình chuẩn **luôn có nghiệm** (dù các cột của $A$ có phụ thuộc tuyến tính hay không).

</details>

**Tầng 2 (Tính toán cơ bản).** Lập và giải phương trình chuẩn để tìm nghiệm bình phương tối thiểu của hệ $Ax = b$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 0 \end{bmatrix}$ và $b = \begin{bmatrix} 4 \\ 0 \\ 5 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$A^T A = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ và $A^T b = \begin{bmatrix} 9 \\ 4 \end{bmatrix}$. Vì $A^T A$ là ma trận đường chéo, $\hat{x}_1 = 9/3 = 3$ và $\hat{x}_2 = 4/2 = 2$, tức $\hat{x} = (3, 2)^T$.

</details>

**Tầng 3 (Vận dụng).** Một cảm biến áp suất cho điện áp $v$ (V) theo áp suất $p$ (bar) qua các lần đo $(p, v)$: $(1, 2{,}1)$, $(2, 3{,}9)$, $(3, 6{,}1)$, $(4, 7{,}9)$. Dùng phương trình chuẩn khớp đường thẳng $v = C + Dp$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\sum p_i = 10$, $\sum p_i^2 = 30$, $\sum v_i = 20{,}0$, $\sum p_i v_i = 2{,}1 + 7{,}8 + 18{,}3 + 31{,}6 = 59{,}8$. Phương trình chuẩn: $\begin{bmatrix} 4 & 10 \\ 10 & 30 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 20 \\ 59{,}8 \end{bmatrix}$. Nhân hàng 1 với $2{,}5$ rồi trừ: $5D = 9{,}8 \implies D = 1{,}96$, và $C = \frac{20 - 19{,}6}{4} = 0{,}1$. Vậy $v = 0{,}1 + 1{,}96p$.

</details>

**Tầng 4 (Chứng minh và Phân tích).** Cho $A$ cỡ $m \times n$ có các cột độc lập tuyến tính. Đặt $P = A(A^T A)^{-1} A^T$. Chứng minh rằng $P$ là ma trận đối xứng ($P^T = P$) và luỹ đẳng ($P^2 = P$), và giải thích ý nghĩa hình học của $Pb$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $(A^T A)^{-1}$ đối xứng, $P^T = (A^T)^T ((A^T A)^{-1})^T A^T = A(A^T A)^{-1} A^T = P$. Ngoài ra, $P^2 = A(A^T A)^{-1} (A^T A) (A^T A)^{-1} A^T = A(A^T A)^{-1} A^T = P$. Về mặt hình học, $Pb = A\hat{x} = \operatorname{proj}_{\operatorname{Col} A} b$ là phép chiếu vuông góc từ $\mathbb{R}^m$ lên $\operatorname{Col} A$.

</details>

**Tầng 5 (Mở rộng và Thách thức).** Giả sử ta giải hệ $Ax = b$ bằng bình phương tối thiểu nhưng gắn *trọng số* $w_i > 0$ cho từng phương trình (ví dụ các phép đo có độ tin cậy khác nhau), tức cực tiểu hóa $\sum_{i=1}^m w_i \left((Ax)_i - b_i\right)^2$. Hãy đặt $W = \operatorname{diag}(w_1, \dots, w_m)$ và suy ra **phương trình chuẩn có trọng số** $A^T W A \hat{x} = A^T W b$ bằng cách đưa về bình phương tối thiểu thông thường cho ma trận $W^{1/2} A$.

---

**Luyện tập thêm.**

**Bài tập 1.** Khớp đường thẳng $y = C + Dt$ vào bốn điểm $(-1, 1)$, $(0, 1)$, $(1, 2)$, $(2, 4)$ bằng phương trình chuẩn.

<details>
<summary>Đáp án</summary>

$A^TA = \begin{bmatrix} 4 & 2 \\ 2 & 6 \end{bmatrix}$, $A^Tb = (8, 9)$. Giải: $4C + 2D = 8$, $2C + 6D = 9$ cho $D = 1$, $C = 1{,}5$. Đường thẳng $y = 1{,}5 + t$; phần dư $(0{,}5;\ -0{,}5;\ -0{,}5;\ 0{,}5)$.

</details>

**Bài tập 2.** Khớp đường thẳng *qua gốc* $y = Dt$ vào các điểm $(1, 2)$, $(2, 3)$, $(3, 7)$.

<details>
<summary>Đáp án</summary>

$A = (1, 2, 3)^T$, $A^TA = 14$, $A^Tb = 2 + 6 + 21 = 29$, nên $D = \tfrac{29}{14}$.

</details>

**Bài tập 3.** Chứng minh: nếu các cột của $A$ độc lập tuyến tính thì $A^TA$ khả nghịch.

<details>
<summary>Đáp án</summary>

Nếu $A^TAx = 0$ thì $0 = x^TA^TAx = \lVert Ax \rVert^2$, nên $Ax = 0$, và vì các cột độc lập, $x = 0$. Ma trận vuông có không gian không $\{0\}$ thì khả nghịch.

</details>

**Bài tập 4.** Với $A = \begin{bmatrix} 1 & 2 \\ 1 & 2 \\ 1 & 2 \end{bmatrix}$ và $b = (1, 2, 6)$, tìm mọi nghiệm bình phương tối thiểu.

<details>
<summary>Đáp án</summary>

$\operatorname{Col} A = \operatorname{span}\{(1,1,1)\}$, hình chiếu của $b$ là $3(1,1,1)$. Cần $x_1 + 2x_2 = 3$: các nghiệm là $(3 - 2s, s)$, $s \in \mathbb{R}$. Phương trình chuẩn $\begin{bmatrix} 3 & 6 \\ 6 & 12 \end{bmatrix} x = (9, 18)$ cho cùng kết quả.

</details>

**Bài tập 5 (nâng cao).** Với mô hình $y = C + Dt$, chứng minh hệ số góc tối ưu là $\hat{D} = \dfrac{\sum (t_i - \bar{t})(y_i - \bar{y})}{\sum (t_i - \bar{t})^2}$.

<details>
<summary>Đáp án</summary>

Đổi biến $s_i = t_i - \bar{t}$: mô hình thành $y = C' + Ds$ với cột $(1,\dots,1)$ và $s$ trực giao (vì $\sum s_i = 0$). Khi đó $A^TA$ chéo, và $\hat{D} = \dfrac{s \cdot y}{s \cdot s} = \dfrac{\sum s_i y_i}{\sum s_i^2}$. Vì $\sum s_i \bar{y} = 0$, tử số bằng $\sum s_i (y_i - \bar{y})$.

</details>

### Bài tập rèn luyện thêm: Phương trình chuẩn (10 bài)

1. Lập phương trình chuẩn $A^T A \hat{x} = A^T b$ và giải với $A = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{pmatrix}$, $b = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}$.
2. Tính sai số bình phương nhỏ nhất $\lVert b - A\hat{x}\rVert^2$ ở bài 1.
3. Tìm giá trị gần đúng tốt nhất cho $x$ trong hệ vô nghiệm $x = 2$, $2x = 5$, $3x = 6$.
4. Khớp đường thẳng $y = mx$ đi qua gốc $O$ gần nhất với $(1, 2), (2, 3), (3, 7)$.
5. Chứng minh nghiệm $\hat{x}$ của phương trình chuẩn là duy nhất khi và chỉ khi các cột của $A$ độc lập tuyến tính.
6. Tìm hình chiếu của $b = (1, 0, 0)^T$ lên mặt phẳng sinh bởi $(1, 1, 0)^T$ và $(0, 1, 1)^T$.
7. Kiểm tra xem $\hat{x} = (A^T A)^{-1} A^T b$ có đúng bằng nghiệm của hệ $Ax = b$ khi $A$ vuông khả nghịch không.
8. Cho $A$ có hai cột trực giao $a_1, a_2$. Chứng minh $A^T A$ là ma trận đường chéo và viết ngay $\hat{x}_1, \hat{x}_2$.
9. Tìm khoảng cách từ điểm $b = (1, 2, 3)^T$ đến không gian cột của $A = (1, 1, 1)^T$.
10. Nếu $b$ nằm sẵn trong $C(A)$, giá trị $\lVert b - A\hat{x}\rVert$ bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\hat{x} = (7/6, 1/2)^T$.
2. $e = (-1/6, 1/3, -1/6)^T \implies \lVert e\rVert^2 = 1/6$.
3. $14\hat{x} = 30 \implies \hat{x} = 15/7$.
4. $m = \dfrac{2 + 6 + 21}{1 + 4 + 9} = \dfrac{29}{14}$.
5. $A^T A$ khả nghịch $\iff \text{rank}(A^T A) = \text{rank}(A) = n$.
6. $\tfrac{1}{3}(2, 1, -1)^T$.
7. Có: $(A^T A)^{-1}A^T b = A^{-1}(A^T)^{-1}A^T b = A^{-1}b$.
8. $\hat{x}_i = \dfrac{a_i^T b}{a_i^T a_i}$.
9. Hình chiếu $(2, 2, 2)^T$; khoảng cách $\sqrt{1 + 0 + 1} = \sqrt{2}$.
10. Bằng $0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phương trình chuẩn $A^TA\hat{x} = A^Tb$ là điều kiện "phần dư vuông góc với các cột của $A$", cũng là điều kiện gradient bằng $0$.
- Phương trình chuẩn luôn có nghiệm; nghiệm duy nhất khi và chỉ khi các cột của $A$ độc lập tuyến tính, khi đó $\hat{x} = (A^TA)^{-1}A^Tb$.
- Khi khớp đường thẳng, $A^TA$ và $A^Tb$ chứa các tổng $\sum t_i$, $\sum t_i^2$, $\sum y_i$, $\sum t_iy_i$; đường thẳng đi qua điểm trung bình.
- Cột phụ thuộc: vô số nghiệm $\hat{x} + \operatorname{Null} A$, cùng hình chiếu.
</div>
