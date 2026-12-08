---
layout: post
title: "Khai triển Laplace và ma trận phụ hợp"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Tính định thức bằng khai triển theo hàng hoặc cột, phần bù đại số, ma trận phụ hợp và công thức A⁻¹ = adj(A)/det A."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính định thức con và phần bù đại số, nhớ bảng dấu kiểu bàn cờ;
- khai triển định thức theo một hàng hoặc một cột, chọn hàng/cột có nhiều số 0;
- lập ma trận phụ hợp và tính nghịch đảo của ma trận cấp 2, cấp 3;
- biết khi nào nên dùng khai triển Laplace và khi nào nên khử Gauss.

</div>

## Ví dụ mở đầu

Công thức cấp 3 ở Bài 4.1 có dạng

$$
\det A = a_{11} \begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix} - a_{12} \begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix} + a_{13} \begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix} .
$$

Mỗi phần tử ở hàng 1 nhân với định thức cấp 2 thu được khi xoá hàng và cột của nó, với dấu luân phiên $+, -, +$. Bài này cho thấy làm vậy được với bất kỳ hàng hay cột nào, ở mọi cấp.

## Định thức con và phần bù đại số

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Cho $A$ vuông cấp $n$.

- *Định thức con* $M_{ij}$ là định thức cấp $n-1$ của ma trận thu được khi xoá hàng $i$ và cột $j$ của $A$.
- *Phần bù đại số* (cofactor) của $a_{ij}$ là $C_{ij} = (-1)^{i+j} M_{ij}$.
</div>

Dấu $(-1)^{i+j}$ xếp theo kiểu bàn cờ, góc trên trái luôn là dấu cộng:

$$
\begin{bmatrix} + & - & + & - \\ - & + & - & + \\ + & - & + & - \\ - & + & - & + \end{bmatrix} .
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Khai triển Laplace).** Với mọi hàng $i$,

$$
\det A = a_{i1} C_{i1} + a_{i2} C_{i2} + \dots + a_{in} C_{in},
$$

và với mọi cột $j$, $\det A = a_{1j} C_{1j} + a_{2j} C_{2j} + \dots + a_{nj} C_{nj}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo, cho hàng 1).** Viết hàng 1 là $\sum_j a_{1j} e_j^T$. Theo tính chất tuyến tính (Bài 4.2), $\det A = \sum_j a_{1j} \det A^{(j)}$, trong đó $A^{(j)}$ có hàng 1 là $e_j^T$. Trong $A^{(j)}$, trừ bội của hàng 1 khỏi các hàng khác để làm 0 cột $j$ ở dưới (định thức không đổi). Đổi chỗ cột $j$ lần lượt với các cột $j-1, \dots, 1$: mất $j - 1$ lần đổi chỗ cột, mỗi lần đổi dấu (đổi cột cũng đổi dấu, vì $\det A^T = \det A$, Bài 4.5). Ta được ma trận khối $\begin{bmatrix} 1 & 0 \\ 0 & A_{1j} \end{bmatrix}$ với $A_{1j}$ là ma trận xoá hàng 1 cột $j$; định thức của nó là $M_{1j}$ (khử theo hàng như Định lý 3 Bài 4.2). Vậy $\det A^{(j)} = (-1)^{j-1} M_{1j} = (-1)^{1+j} M_{1j} = C_{1j}$. Với hàng $i$, trước hết đưa hàng $i$ lên đầu bằng $i - 1$ lần đổi chỗ hàng liền kề; với cột, áp dụng cho $A^T$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (chọn hàng có số 0).**

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 0 & 1 \\ 2 & 1 & 5 \end{bmatrix} .
$$

Hàng 2 có một số 0, dấu hàng 2 là $-, +, -$:

$$
\det A = -4 \begin{vmatrix} 2 & 3 \\ 1 & 5 \end{vmatrix} + 0 - 1 \begin{vmatrix} 1 & 2 \\ 2 & 1 \end{vmatrix} = -4 \cdot 7 - 1 \cdot (-3) = -25 .
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (định thức Vandermonde cấp 3).**

$$
V = \begin{vmatrix} 1 & a & a^2 \\ 1 & b & b^2 \\ 1 & c & c^2 \end{vmatrix} .
$$

Trừ hàng 1 khỏi hàng 2 và 3: các hàng mới là $(0, b - a, b^2 - a^2)$ và $(0, c - a, c^2 - a^2)$. Khai triển theo cột 1:

$$
V = \begin{vmatrix} b - a & (b-a)(b+a) \\ c - a & (c-a)(c+a) \end{vmatrix} = (b - a)(c - a) \begin{vmatrix} 1 & b + a \\ 1 & c + a \end{vmatrix} = (b - a)(c - a)(c - b) .
$$

Vậy $V \ne 0$ khi và chỉ khi $a, b, c$ đôi một khác nhau. Đây là lý do có đúng một parabol $y = p_0 + p_1 x + p_2 x^2$ đi qua ba điểm có hoành độ khác nhau: ma trận hệ số của hệ tìm $p_0, p_1, p_2$ chính là ma trận Vandermonde.
</div>

## Ma trận phụ hợp và công thức nghịch đảo

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ma trận phụ hợp).** *Ma trận phụ hợp* của $A$ là chuyển vị của ma trận các phần bù đại số:

$$
\operatorname{adj}(A) = [C_{ij}]^T, \qquad \text{tức là phần tử } (i, j) \text{ của } \operatorname{adj}(A) \text{ là } C_{ji} .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A) I$. Do đó nếu $\det A \ne 0$ thì

$$
A^{-1} = \frac{1}{\det A} \operatorname{adj}(A) .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử $(i, k)$ của $A \operatorname{adj}(A)$ là $\sum_j a_{ij} C_{kj}$. Khi $k = i$, đây là khai triển Laplace theo hàng $i$, bằng $\det A$. Khi $k \ne i$, đây là khai triển theo hàng $k$ của ma trận $A'$ thu được từ $A$ bằng cách thay hàng $k$ bởi hàng $i$ (các phần bù $C_{kj}$ không phụ thuộc hàng $k$ nên không đổi). $A'$ có hai hàng bằng nhau nên $\det A' = 0$ (Bổ đề 1, Bài 4.2). Đẳng thức $\operatorname{adj}(A) A = (\det A) I$ chứng minh tương tự bằng khai triển theo cột.
</div>

Với cấp 2, $\operatorname{adj} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$, và ta thu lại công thức của Bài 3.3.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $C = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Khai triển theo hàng 1: $\det C = 2(6 - 1) - 1(2 - 0) = 8$. Các phần bù đại số:

$$
C_{11} = 5,\ C_{12} = -2,\ C_{13} = 1,\quad C_{21} = -2,\ C_{22} = 4,\ C_{23} = -2,\quad C_{31} = 1,\ C_{32} = -2,\ C_{33} = 5 .
$$

Ma trận đối xứng nên chuyển vị không đổi gì:

$$
C^{-1} = \frac18 \begin{bmatrix} 5 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 5 \end{bmatrix} .
$$

Kiểm tra hàng 1 nhân cột 1: $\tfrac18(2 \cdot 5 + 1 \cdot (-2) + 0) = 1$.
</div>

## Ứng dụng: nghịch đảo ma trận số nguyên trong mật mã Hill

Ở Bài 3.3 ta giải mã Hill $2 \times 2$ modulo 26. Với khoá $3 \times 3$, công thức $K^{-1} = (\det K)^{-1} \operatorname{adj}(K)$ vẫn đúng khi làm modulo 26, vì $\operatorname{adj}(K)$ chỉ gồm các phép nhân và cộng số nguyên, không có phép chia. Điều kiện để giải mã được là $\det K$ nguyên tố cùng nhau với 26, tức $\det K$ lẻ và không chia hết cho 13. Khử Gauss thông thường thì cần chia ở mỗi bước, nên công thức phụ hợp tiện hơn trong trường hợp này.

Ngoài trường hợp đó, khai triển Laplace tốn khoảng $n!$ phép tính, nên chỉ dùng cho $n \le 3$, cho ma trận có nhiều số 0, hoặc cho ma trận có tham số chữ như Ví dụ 2.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter04/laplace.html" title="Minh hoạ: khai triển Laplace từng số hạng" description="Chọn hàng hoặc cột, xem bảng dấu, các định thức con và tổng." height="640px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Tính $\begin{vmatrix} 2 & 0 & 1 & 0 \\ 1 & 3 & 0 & 0 \\ 0 & 1 & 2 & 0 \\ 4 & 2 & 1 & 5 \end{vmatrix}$ bằng khai triển theo cột 4.

<details>
<summary>Đáp án</summary>

Chỉ có phần tử $5$ ở vị trí $(4, 4)$, dấu $+$: $5 \begin{vmatrix} 2 & 0 & 1 \\ 1 & 3 & 0 \\ 0 & 1 & 2 \end{vmatrix} = 5(2 \cdot 6 - 0 + 1 \cdot 1) = 65$.

</details>

**Bài tập 2 (cơ bản).** Tìm nghịch đảo của $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$ (định thức bằng 13, Ví dụ 1 Bài 4.1) bằng ma trận phụ hợp.

<details>
<summary>Đáp án</summary>

$\dfrac{1}{13} \begin{bmatrix} 1 & -2 & 6 \\ 6 & 1 & -3 \\ -2 & 4 & 1 \end{bmatrix}$.

</details>

**Bài tập 3 (vận dụng).** Chứng minh $\det(\operatorname{adj} A) = (\det A)^{n-1}$ khi $\det A \ne 0$.

<details>
<summary>Đáp án</summary>

Lấy định thức hai vế $A \operatorname{adj}(A) = (\det A) I$ và dùng $\det(AB) = \det A \det B$ (Bài 4.5): $\det A \cdot \det(\operatorname{adj} A) = (\det A)^n$, rồi chia cho $\det A$.

</details>

**Bài tập 4 (vận dụng).** Tìm parabol $y = p_0 + p_1 x + p_2 x^2$ đi qua $(0, 1)$, $(1, 2)$, $(2, 5)$, và tính định thức Vandermonde của hệ.

<details>
<summary>Đáp án</summary>

$y = 1 + x^2$. Với $a, b, c = 0, 1, 2$: $V = (1)(2)(1) = 2$.

</details>

**Bài tập 5 (lập trình).** Cài đặt định thức bằng khai triển Laplace đệ quy, đo thời gian với $n = 5, 6, \dots, 10$ và so với `numpy.linalg.det`.

<details>
<summary>Đáp án</summary>

Thời gian Laplace tăng khoảng $n$ lần mỗi khi $n$ tăng 1 (tăng như $n!$); tới $n = 10$ đã mất cỡ giây trong Python, còn `numpy.linalg.det` vẫn dưới một phần nghìn giây.

</details>

**Bài tập 6 (cơ bản).** Tính định thức sau bằng cách khai triển Laplace theo hàng hoặc cột có nhiều số $0$ nhất:
$$\det A = \begin{vmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & -1 & 4 \\ 0 & 0 & 5 & 0 \\ 2 & -2 & 1 & 1 \end{vmatrix}.$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khai triển theo hàng 3: chỉ có $a_{33} = 5 \ne 0$, dấu $(-1)^{3+3} = +1$:
$$\det A = 5 \begin{vmatrix} 1 & 0 & 0 \\ 3 & 1 & 4 \\ 2 & -2 & 1 \end{vmatrix} = 5 \cdot 1 \cdot (1 - (-8)) = 45.$$

</details>

**Bài tập 7 (cơ bản).** Tính ma trận phụ hợp $\operatorname{adj} A$ và $A^{-1}$ cho $A = \begin{bmatrix} 3 & 5 \\ 1 & 2 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$\det A = 6 - 5 = 1$. Các phần bù đại số: $C_{11} = 2$, $C_{12} = -1$, $C_{21} = -5$, $C_{22} = 3$. Vậy:
$$A^{-1} = \operatorname{adj} A = \begin{bmatrix} 2 & -5 \\ -1 & 3 \end{bmatrix}.$$

</details>

**Bài tập 8 (vận dụng).** Tìm $\operatorname{adj} A$ với $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 3 & 0 \\ 1 & 0 & 1 \end{bmatrix}$ và kiểm tra $A (\operatorname{adj} A) = (\det A) I$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$\det A = 3(1 - 2) = -3$. Ma trận phần bù đại số là:
$$C = \begin{bmatrix} 3 & 0 & -3 \\ 0 & -1 & 0 \\ -6 & 0 & 3 \end{bmatrix},\quad \operatorname{adj} A = C^T = \begin{bmatrix} 3 & 0 & -6 \\ 0 & -1 & 0 \\ -3 & 0 & 3 \end{bmatrix}.$$
Kiểm tra: $A (\operatorname{adj} A) = \begin{bmatrix} -3 & 0 & 0 \\ 0 & -3 & 0 \\ 0 & 0 & -3 \end{bmatrix} = -3 I$.

</details>

**Bài tập 9 (vận dụng).** Trong mật mã Hill modulo $26$, ma trận khoá $K = \begin{bmatrix} 3 & 3 \\ 2 & 5 \end{bmatrix}$ có $\det K = 9$. Tìm $K^{-1} \pmod{26}$ bằng công thức $K^{-1} \equiv (\det K)^{-1} \operatorname{adj} K \pmod{26}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ta có $9 \cdot 3 = 27 \equiv 1 \pmod{26}$, nên $9^{-1} \equiv 3 \pmod{26}$. Ngoài ra $\operatorname{adj} K = \begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix}$. Nhân với $3$ rồi lấy modulo $26$:
$$K^{-1} \equiv 3 \begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix} = \begin{bmatrix} 15 & -9 \\ -6 & 9 \end{bmatrix} \equiv \begin{bmatrix} 15 & 17 \\ 20 & 9 \end{bmatrix} \pmod{26}.$$

</details>

**Bài tập 10 (vận dụng).** Tính định thức Vandermonde tổng quát cấp $3$:
$$V(x_1, x_2, x_3) = \begin{vmatrix} 1 & x_1 & x_1^2 \\ 1 & x_2 & x_2^2 \\ 1 & x_3 & x_3^2 \end{vmatrix}.$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Trừ hàng 1 khỏi hàng 2 và hàng 3, rồi khai triển theo cột 1:
$$V = \begin{vmatrix} x_2 - x_1 & x_2^2 - x_1^2 \\ x_3 - x_1 & x_3^2 - x_1^2 \end{vmatrix} = (x_2 - x_1)(x_3 - x_1)\begin{vmatrix} 1 & x_2 + x_1 \\ 1 & x_3 + x_1 \end{vmatrix} = (x_2 - x_1)(x_3 - x_1)(x_3 - x_2).$$

</details>

**Bài tập 11 (nâng cao).** Cho ma trận khối tam giác trên $M = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ với $A$ cỡ $2 \times 2$ và $D$ cỡ $2 \times 2$. Dùng khai triển Laplace (hoặc khử hàng) chứng minh $\det M = (\det A)(\det D)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nếu viết $M = \begin{bmatrix} A & 0 \\ 0 & I_2 \end{bmatrix} \begin{bmatrix} I_2 & A^{-1}B \\ 0 & D \end{bmatrix}$ (khi $A$ khả nghịch), hoặc dùng trực tiếp phép biến đổi hàng sơ cấp: đưa $A$ về tam giác trên bằng các phép trên $2$ hàng đầu (nhân định thức với $\det A$) và đưa $D$ về tam giác trên bằng các phép trên $2$ hàng cuối (nhân định thức với $\det D$). Kết quả là tích các phần tử chéo: $(\det A)(\det D)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $C_{ij} = (-1)^{i+j} M_{ij}$; dấu theo kiểu bàn cờ.
- $\det A = \sum_j a_{ij} C_{ij}$ với mọi hàng $i$, và tương tự với mọi cột. Nên chọn hàng/cột nhiều số 0.
- $\operatorname{adj}(A) = [C_{ij}]^T$ và $A^{-1} = \operatorname{adj}(A) / \det A$.
- Khai triển Laplace tốn cỡ $n!$ phép tính; với $n$ lớn hãy khử Gauss.
</div>
