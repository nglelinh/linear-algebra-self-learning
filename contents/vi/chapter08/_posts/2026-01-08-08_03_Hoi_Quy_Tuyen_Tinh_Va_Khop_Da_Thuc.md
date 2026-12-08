---
layout: post
title: "Hồi quy tuyến tính và khớp đa thức"
chapter: '08'
order: 3
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Ma trận thiết kế cho hồi quy nhiều biến, khớp đa thức và khớp hàm tuần hoàn; đọc phần dư và hệ số R²."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dựng ma trận thiết kế cho mọi mô hình *tuyến tính theo tham số*: đường thẳng, đa thức, hàm tuần hoàn, nhiều biến;
- khớp mô hình bằng phương trình chuẩn và đọc phần dư;
- tính hệ số xác định $R^2$ và nhận ra hiện tượng quá khớp khi bậc đa thức quá cao.

</div>

## Ví dụ mở đầu

Dữ liệu doanh thu hàng tháng của một quán cà phê tăng dần nhưng cong lên; dữ liệu điện tiêu thụ trong ngày lên xuống theo chu kỳ 24 giờ. Đường thẳng không mô tả được những dữ liệu này. Nhưng $y = a + bt + ct^2$ hay $y = a + b\cos t + c\sin t$ đều *tuyến tính theo các tham số* $a, b, c$, dù chúng không tuyến tính theo $t$. Đó là tất cả những gì bình phương tối thiểu cần: mọi mô hình như vậy đưa về $A\hat{x} \approx b$ với một ma trận $A$ thích hợp.

## Ma trận thiết kế

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mô hình tuyến tính, ma trận thiết kế).** Một *mô hình tuyến tính* (theo tham số) có dạng

$$
y = x_1 f_1(t) + x_2 f_2(t) + \dots + x_n f_n(t),
$$

với các hàm cơ sở $f_1, \dots, f_n$ cho trước và các tham số $x_1, \dots, x_n$ cần tìm. Với dữ liệu $(t_1, y_1), \dots, (t_m, y_m)$, *ma trận thiết kế* là ma trận $m \times n$ có phần tử $a_{ij} = f_j(t_i)$. Việc khớp mô hình là giải bài toán bình phương tối thiểu $Ax \approx y$.
</div>

Một số mô hình thường gặp:

- đường thẳng $y = x_1 + x_2 t$: cột $1$ và cột $t_i$;
- đa thức bậc $d$: cột $1, t_i, t_i^2, \dots, t_i^d$ (ma trận Vandermonde);
- hàm tuần hoàn: cột $1, \cos t_i, \sin t_i, \cos 2t_i, \dots$;
- hồi quy nhiều biến $y = x_0 + x_1 u + x_2 v$: cột $1$, $u_i$, $v_i$, với $u$, $v$ là hai đặc trưng đo được.

Mô hình $y = ae^{bt}$ không tuyến tính theo $b$, nhưng lấy logarit được $\ln y = \ln a + bt$, tuyến tính theo $\ln a$ và $b$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (khớp parabol).** Khớp $y = x_1 + x_2 t + x_3 t^2$ vào các điểm $(-1, 3)$, $(0, 1)$, $(1, 2)$, $(2, 5)$.

$$
A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}, \quad A^TA = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \quad A^Tb = \begin{bmatrix} 11 \\ 9 \\ 25 \end{bmatrix}.
$$

Giải được $\hat{x} = \left(\tfrac{23}{20}, -\tfrac{11}{20}, \tfrac{5}{4}\right)$, tức $y = 1{,}15 - 0{,}55t + 1{,}25t^2$. Phần dư $r = \left(\tfrac{1}{20}, -\tfrac{3}{20}, \tfrac{3}{20}, -\tfrac{1}{20}\right)$, tổng bình phương $\tfrac{1}{20} = 0{,}05$: parabol đi rất sát cả bốn điểm.
</div>

## Đọc phần dư và hệ số $R^2$

Phần dư cho biết mô hình đã nắm được gì và bỏ sót gì. Nếu phần dư trông ngẫu nhiên, không có quy luật, mô hình phù hợp. Nếu phần dư có dạng cong hoặc tuần hoàn, mô hình thiếu một hàm cơ sở.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hệ số xác định).** Với mô hình có hệ số tự do, đặt $\bar{y}$ là trung bình của $y_i$. *Hệ số xác định* là

$$
R^2 = 1 - \frac{\lVert y - A\hat{x} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}.
$$
</div>

Mẫu số là sai số khi chỉ khớp hằng số $\bar{y}$ (Bài tập 2, Bài 08-01). Vậy $R^2$ đo tỷ lệ "biến thiên của $y$" mà mô hình giải thích được: $R^2 = 1$ là khớp hoàn hảo, $R^2 = 0$ là không hơn gì giá trị trung bình. Với Ví dụ 1 Bài 08-02: $\lVert y - \bar{y}\mathbf{1} \rVert^2 = 2{,}6^2 + 0{,}6^2 + 0{,}4^2 + 0{,}4^2 + 2{,}4^2 = 13{,}2$ và $\lVert r \rVert^2 = 1{,}1$, nên $R^2 = 1 - 1{,}1/13{,}2 \approx 0{,}917$.

## Quá khớp

Với $m$ điểm có các $t_i$ khác nhau, đa thức bậc $m - 1$ luôn đi qua mọi điểm (ma trận Vandermonde vuông khả nghịch): phần dư bằng $0$ và $R^2 = 1$. Nhưng đa thức như vậy thường dao động mạnh giữa các điểm và dự báo rất tệ cho dữ liệu mới. Đây là *quá khớp*: mô hình học cả nhiễu. Tăng số tham số luôn làm $R^2$ tăng (cột mới chỉ làm $\operatorname{Col} A$ lớn lên), nên $R^2$ cao chưa chắc là mô hình tốt. Cách kiểm tra thường dùng: giữ lại một phần dữ liệu không dùng để khớp, rồi đo sai số trên phần đó.

## Ứng dụng: định luật Hooke và hồi quy nhiều biến

Một kỹ sư đo độ giãn của lò xo dưới các khối lượng khác nhau, khớp đường thẳng và đọc hệ số góc để có độ cứng. Trong kinh tế, giá nhà được mô hình hoá bằng $y = x_0 + x_1 \cdot \text{diện tích} + x_2 \cdot \text{số phòng} + x_3 \cdot \text{khoảng cách đến trung tâm}$: ma trận thiết kế có bốn cột, mỗi căn nhà là một hàng. Mọi phần mềm thống kê (R, `statsmodels`, `scikit-learn`) giải đúng bài toán bình phương tối thiểu này, thường bằng QR (Bài 08-04).

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=2" title="Minh hoạ: hồi quy tuyến tính và khớp đa thức" description="Đổi bậc đa thức để thấy sai số giảm và hiện tượng quá khớp." height="640px" %}

## Bài tập

**Bài tập 1.** Viết ma trận thiết kế để khớp $y = a + bt + ct^2$ vào 5 điểm có $t = -2, -1, 0, 1, 2$.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & -2 & 4 \\ 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}$. Chú ý cột $t$ trực giao với hai cột còn lại vì các $t_i$ đối xứng quanh $0$.

</details>

**Bài tập 2.** Khớp $y = a + b\cos t + c\sin t$ vào dữ liệu $t = 0, \tfrac{\pi}{2}, \pi, \tfrac{3\pi}{2}$ với $y = 4, 2, 0, 1$.

<details>
<summary>Đáp án</summary>

Ba cột $(1,1,1,1)$, $(1,0,-1,0)$, $(0,1,0,-1)$ đôi một trực giao, nên mỗi hệ số là một hình chiếu: $a = \tfrac{7}{4}$, $b = \tfrac{4 - 0}{2} = 2$, $c = \tfrac{2 - 1}{2} = \tfrac{1}{2}$. Giá trị khớp $(3{,}75;\ 2{,}25;\ -0{,}25;\ 1{,}25)$, phần dư $(0{,}25;\ -0{,}25;\ 0{,}25;\ -0{,}25)$.

</details>

**Bài tập 3.** Dữ liệu tăng trưởng vi khuẩn $(t, N)$: $(0, 2)$, $(1, 5)$, $(2, 15)$. Khớp $N = ae^{bt}$ bằng cách lấy logarit (dùng $\ln 2 \approx 0{,}693$, $\ln 5 \approx 1{,}609$, $\ln 15 \approx 2{,}708$).

<details>
<summary>Đáp án</summary>

Khớp $\ln N = \alpha + bt$ với $\alpha = \ln a$. Với $t = 0, 1, 2$: $b = \tfrac{2{,}708 - 0{,}693}{2} \approx 1{,}008$ và $\alpha = \overline{\ln N} - b\bar{t} \approx 1{,}670 - 1{,}008 \approx 0{,}662$, nên $a \approx 1{,}94$. Mô hình $N \approx 1{,}94\, e^{1{,}008t}$. (Đây là bình phương tối thiểu cho $\ln N$, không phải cho $N$.)

</details>

**Bài tập 4.** Giải thích vì sao thêm một cột vào ma trận thiết kế không bao giờ làm tăng tổng bình phương phần dư.

<details>
<summary>Đáp án</summary>

Không gian cột mới chứa không gian cột cũ, nên khoảng cách nhỏ nhất từ $b$ đến nó chỉ có thể giảm hoặc giữ nguyên (đặt hệ số của cột mới bằng $0$ thì được lại nghiệm cũ).

</details>

**Bài tập 5 (lập trình).** Sinh 10 điểm $y_i = \sin(\pi t_i) + \varepsilon_i$ với $t_i$ cách đều trên $[0, 1]$ và nhiễu nhỏ. Khớp đa thức bậc $1, 3, 9$ bằng `numpy.polyfit` và vẽ. Bậc nào dự báo tốt nhất tại các điểm mới?

<details>
<summary>Đáp án</summary>

Bậc 1 quá đơn giản (thiếu khớp). Bậc 9 đi qua cả 10 điểm, phần dư $0$, nhưng dao động mạnh giữa các điểm (quá khớp). Bậc 3 thường cho sai số nhỏ nhất trên điểm mới.

</details>

**Bài tập 6 (cơ bản).** Khớp đường thẳng $y = a + bt$ theo bình phương tối thiểu vào bốn điểm $(-1, 0)$, $(0, 1)$, $(1, 3)$, $(2, 4)$, rồi tính giá trị khớp $\hat{y}$ và phần dư $r = y - \hat{y}$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, $A^T A = \begin{bmatrix} 4 & 2 \\ 2 & 6 \end{bmatrix}$, $A^T y = \begin{bmatrix} 8 \\ 11 \end{bmatrix}$. Giải ra $a = 1{,}3$, $b = 1{,}4$ (đường thẳng $y = 1{,}3 + 1{,}4t$). Khi đó $\hat{y} = (-0{,}1;\ 1{,}3;\ 2{,}7;\ 4{,}1)$ và $r = (0{,}1;\ -0{,}3;\ 0{,}3;\ -0{,}1)$.

</details>

**Bài tập 7 (cơ bản).** Tính hệ số xác định $R^2 = 1 - \frac{\lVert y - \hat{y} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}$ cho mô hình ở Bài tập 6.

<details markdown="1">
<summary>Đáp án</summary>

$\lVert y - \hat{y} \rVert^2 = 0{,}1^2 + (-0{,}3)^2 + 0{,}3^2 + (-0{,}1)^2 = 0{,}2$. Với $\bar{y} = 2$, $\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-2)^2 + (-1)^2 + 1^2 + 2^2 = 10$. Vậy $R^2 = 1 - \frac{0{,}2}{10} = 0{,}98$.

</details>

**Bài tập 8 (vận dụng).** Trong thí nghiệm định luật Hooke, độ giãn lò xo $x = (1, 2, 3, 4)\text{ cm}$ ứng với lực $F = (2{,}1;\ 3{,}9;\ 6{,}2;\ 7{,}8)\text{ N}$. Khớp mô hình đi qua gốc $F = kx$ theo bình phương tối thiểu để ước lượng độ cứng $k$.

<details markdown="1">
<summary>Đáp án</summary>

$\hat{k} = \frac{x \cdot F}{x \cdot x} = \frac{1(2{,}1) + 2(3{,}9) + 3(6{,}2) + 4(7{,}8)}{1 + 4 + 9 + 16} = \frac{59{,}7}{30} = 1{,}99\text{ N/cm}$.

</details>

**Bài tập 9 (vận dụng).** Viết ma trận thiết kế $4 \times 3$ cho mô hình hồi quy hai biến $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2$ trên dữ liệu $(x_1, x_2, y)$: $(1, 0, 3)$, $(0, 1, 2)$, $(1, 1, 5)$, $(2, 1, 7)$, và lập hệ phương trình chuẩn $A^T A \hat{\beta} = A^T y$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \\ 1 & 2 & 1 \end{bmatrix}$, $y = \begin{bmatrix} 3 \\ 2 \\ 5 \\ 7 \end{bmatrix}$. Khi đó $A^T A = \begin{bmatrix} 4 & 4 & 3 \\ 4 & 6 & 3 \\ 3 & 3 & 3 \end{bmatrix}$ và $A^T y = \begin{bmatrix} 17 \\ 22 \\ 14 \end{bmatrix}$.

</details>

**Bài tập 10 (vận dụng).** Giải thích vì sao việc quy tâm biến dự báo $t$ quanh trung bình $\bar{t}$ (dùng $t - \bar{t}$ thay cho $t$) làm hai cột của ma trận thiết kế hồi quy đơn trở nên trực giao, và điều đó giúp đơn giản hoá việc tính hệ số góc và tung độ gốc như thế nào.

<details markdown="1">
<summary>Đáp án</summary>

Cột đầu là $\mathbf{1} = (1, \dots, 1)^T$, cột thứ hai là $t - \bar{t}\mathbf{1}$. Tích vô hướng của chúng bằng $\sum_{i=1}^m (t_i - \bar{t}) = 0$, nên $A^T A$ trở thành ma trận đường chéo: hệ số tung độ gốc tách rời thành $\bar{y}$ và hệ số góc chỉ là phép chiếu một chiều $\hat{b} = \frac{(t - \bar{t}\mathbf{1}) \cdot y}{\lVert t - \bar{t}\mathbf{1} \rVert^2}$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng trong mọi mô hình hồi quy tuyến tính có cột hệ số tự do $\mathbf{1}$, tổng các phần dư luôn bằng $0$ ($\sum_{i=1}^m r_i = 0$) và điểm $(\bar{t}, \bar{y})$ luôn nằm trên đường thẳng khớp (với hồi quy đơn $y = a + bt$).

<details markdown="1">
<summary>Đáp án</summary>

Vì $\mathbf{1}$ là cột đầu của $A$ và $r = y - \hat{y} \perp \operatorname{Col} A$, ta có $\mathbf{1} \cdot r = \sum_{i=1}^m r_i = 0$. Do đó $\sum \hat{y}_i = \sum y_i$, chia cho $m$ được $\bar{y} = \frac{1}{m}\sum (\hat{a} + \hat{b} t_i) = \hat{a} + \hat{b}\bar{t}$, tức $(\bar{t}, \bar{y})$ nằm trên đường thẳng khớp.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mô hình tuyến tính theo tham số $y = \sum x_j f_j(t)$ cho ma trận thiết kế $a_{ij} = f_j(t_i)$; khớp bằng bình phương tối thiểu.
- Đa thức: ma trận Vandermonde; hàm tuần hoàn: cột $\cos kt$, $\sin kt$; mũ: lấy logarit.
- Phần dư có quy luật báo hiệu mô hình thiếu thành phần; $R^2 = 1 - \lVert r \rVert^2 / \lVert y - \bar{y}\mathbf{1} \rVert^2$.
- Thêm tham số luôn làm phần dư nhỏ đi; quá nhiều tham số dẫn đến quá khớp.
</div>
