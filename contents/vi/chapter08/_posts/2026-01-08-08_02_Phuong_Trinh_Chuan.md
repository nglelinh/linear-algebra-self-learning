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

- suy ra phương trình chuẩn $A^T A x = A^T b$ bằng hình học và bằng đạo hàm;
- giải phương trình chuẩn để khớp một đường thẳng vào dữ liệu;
- biết khi nào nghiệm bình phương tối thiểu duy nhất, và mô tả tập nghiệm khi nó không duy nhất.

</div>

## Ví dụ mở đầu

Bài 08-01 tìm đường thẳng tốt nhất bằng cách chiếu $b$ lên $\operatorname{Col} A$. Nhưng trong thực tế ta không vẽ hình: ta có $A$ và $b$, và cần một hệ phương trình cụ thể cho $\hat{x}$. Điều kiện "phần dư vuông góc với mọi cột của $A$" viết bằng ma trận chỉ là một dòng: $A^T(b - A\hat{x}) = 0$. Hệ ban đầu có $m$ phương trình và vô nghiệm; hệ mới chỉ có $n$ phương trình và luôn có nghiệm.

## Phương trình chuẩn

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phương trình chuẩn).** Tập các nghiệm bình phương tối thiểu của $Ax = b$ trùng với tập nghiệm của *phương trình chuẩn*

$$
A^T A\, \hat{x} = A^T b.
$$

Phương trình chuẩn luôn có nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Định lý 1 của Bài 08-01, $\hat{x}$ là nghiệm bình phương tối thiểu khi và chỉ khi $b - A\hat{x}$ vuông góc với mọi cột của $A$, tức $A^T(b - A\hat{x}) = 0$, tức $A^T A \hat{x} = A^T b$. Phương trình luôn có nghiệm vì hình chiếu $\operatorname{proj}_{\operatorname{Col} A} b$ luôn tồn tại và nằm trong $\operatorname{Col} A$, nên có dạng $A\hat{x}$.
</div>

**Cách nhìn bằng giải tích.** Đặt $f(x) = \lVert Ax - b \rVert^2 = x^T A^T A x - 2 b^T A x + b^T b$. Gradient là $\nabla f(x) = 2A^TAx - 2A^Tb$. Cho gradient bằng $0$ được đúng phương trình chuẩn. Vì $f$ là hàm bậc hai lồi ($A^TA$ nửa xác định dương), mọi điểm dừng đều là cực tiểu toàn cục.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Khi nào nghiệm duy nhất).** Các điều sau tương đương:

1. $Ax = b$ có đúng một nghiệm bình phương tối thiểu với mọi $b$;
2. các cột của $A$ độc lập tuyến tính;
3. $A^T A$ khả nghịch.

Khi đó $\hat{x} = (A^T A)^{-1} A^T b$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (2)⇔(3): $\operatorname{Null}(A^TA) = \operatorname{Null} A$ (Bài tập 5, Bài 07-03), và ma trận vuông $A^TA$ khả nghịch khi và chỉ khi không gian không của nó là $\{0\}$. (3)⇒(1): phương trình chuẩn có nghiệm duy nhất. (1)⇒(2): nếu $Az = 0$ với $z \ne 0$ thì $\hat{x} + z$ cũng là nghiệm bình phương tối thiểu, vì $A(\hat{x} + z) = A\hat{x}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (khớp đường thẳng qua 5 điểm).** Khớp $y = C + Dt$ vào các điểm $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, $(4, 6)$. Ta có

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{bmatrix}, \quad b = \begin{bmatrix} 1 \\ 3 \\ 4 \\ 4 \\ 6 \end{bmatrix}, \quad A^TA = \begin{bmatrix} 5 & 10 \\ 10 & 30 \end{bmatrix}, \quad A^Tb = \begin{bmatrix} 18 \\ 47 \end{bmatrix}.
$$

Các phần tử có nghĩa rõ ràng: $5 = $ số điểm, $10 = \sum t_i$, $30 = \sum t_i^2$, $18 = \sum y_i$, $47 = \sum t_i y_i$. Giải $5C + 10D = 18$, $10C + 30D = 47$: nhân phương trình đầu với 2 rồi trừ được $10D = 11$, nên $D = \tfrac{11}{10}$ và $C = \tfrac{18 - 11}{5} = \tfrac{7}{5}$. Đường thẳng tốt nhất là

$$
y = 1{,}4 + 1{,}1\, t.
$$

Phần dư $r = b - A\hat{x} = \left(-\tfrac{2}{5}, \tfrac{1}{2}, \tfrac{2}{5}, -\tfrac{7}{10}, \tfrac{1}{5}\right)$. Kiểm tra: tổng các phần dư bằng $0$ (vuông góc với cột $(1,\dots,1)$), và $\sum t_i r_i = 0 + \tfrac12 + \tfrac45 - \tfrac{21}{10} + \tfrac45 = 0$ (vuông góc với cột $t$). Tổng bình phương sai lệch $\lVert r \rVert^2 = \tfrac{11}{10}$.
</div>

Từ phương trình đầu $5C + 10D = 18$, chia cho $5$: $C + 2D = 3{,}6$, tức đường thẳng đi qua điểm trung bình $(\bar{t}, \bar{y}) = (2;\ 3{,}6)$. Điều này luôn đúng khi mô hình có hệ số tự do.

## Khi nghiệm không duy nhất

Nếu các cột của $A$ phụ thuộc tuyến tính, phương trình chuẩn có vô số nghiệm, dạng $\hat{x} + z$ với $z \in \operatorname{Null} A$. Mọi nghiệm cho cùng một hình chiếu $A\hat{x}$ và cùng sai số. Ví dụ: trong một mô hình dự báo giá nhà, nếu dùng cả "diện tích theo m²" và "diện tích theo ft²" làm hai biến, hai cột tỷ lệ với nhau, và chỉ có tổ hợp của hai hệ số được xác định. Người ta thường chọn nghiệm có chuẩn nhỏ nhất, cho bởi *giả nghịch đảo* (Chương 11), hoặc dùng hồi quy ridge (Bài 08-05).

## Ứng dụng: hiệu chuẩn cảm biến

Một cảm biến nhiệt cho điện áp $v$ phụ thuộc gần tuyến tính vào nhiệt độ $T$. Để hiệu chuẩn, kỹ sư đặt cảm biến vào $m$ bể nhiệt đã biết nhiệt độ $T_1, \dots, T_m$, ghi điện áp $v_1, \dots, v_m$, rồi khớp $v = C + DT$ bằng phương trình chuẩn. Hai số $C$, $D$ được nạp vào phần mềm để đổi điện áp đo được thành nhiệt độ. Dùng nhiều bể hơn hai làm giảm ảnh hưởng của nhiễu ở từng lần đo.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=1" title="Minh hoạ: phương trình chuẩn" description="Kéo, thêm, bớt điểm: đường thẳng giải từ AᵀAx̂ = Aᵀb và tổng bình phương sai số." height="640px" %}

## Bài tập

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

## Bài tập rèn luyện thêm: Phương trình chuẩn (10 bài)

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
