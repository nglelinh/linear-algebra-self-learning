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
- khớp mô hình bằng phương trình chuẩn và đọc phần dư để phát hiện thành phần còn thiếu;
- tính hệ số xác định $R^2$ và nhận ra hiện tượng quá khớp khi bậc đa thức quá cao.

</div>

## 1. Bài toán mở đầu

Dữ liệu doanh thu hàng tháng của một quán cà phê tăng dần nhưng cong lên; dữ liệu điện tiêu thụ trong ngày lên xuống theo chu kỳ 24 giờ. Đường thẳng không mô tả được những dữ liệu này. Nhưng $y = a + bt + ct^2$ hay $y = a + b\cos t + c\sin t$ đều *tuyến tính theo các tham số* $a, b, c$, dù chúng không tuyến tính theo $t$.

**Câu hỏi:** Làm thế nào dùng đúng bộ máy đại số tuyến tính $A\hat{x} \approx y$ để khớp đường cong (đa thức, hàm lượng giác, hàm mũ) hoặc dữ liệu nhiều biến, và làm sao biết khi nào mô hình khớp vừa đủ tốt mà không bị quá khớp?

## 2. Trực giác và Khám phá

Bình phương tối thiểu chỉ cần một điều: mô hình phải **tuyến tính theo các tham số** $x_1, \dots, x_n$ cần tìm, còn các hàm cơ sở $f_1(t), \dots, f_n(t)$ có thể là bất kỳ hàm phi tuyến nào của biến đầu vào $t$ (như $t^2$, $\cos t$, $\sin t$, $\ln t$). Khi thay từng điểm dữ liệu $t_i$ vào, mỗi hàm cơ sở $f_j$ trở thành một cột số cố định trong **ma trận thiết kế** $A$.

Một số mô hình thường gặp:
- đường thẳng $y = x_1 + x_2 t$: cột $1$ và cột $t_i$;
- đa thức bậc $d$: cột $1, t_i, t_i^2, \dots, t_i^d$ (ma trận Vandermonde);
- hàm tuần hoàn: cột $1, \cos t_i, \sin t_i, \cos 2t_i, \dots$;
- hồi quy nhiều biến $y = x_0 + x_1 u + x_2 v$: cột $1$, $u_i$, $v_i$, với $u, v$ là hai đặc trưng đo được.

Mô hình $y = ae^{bt}$ không tuyến tính theo $b$, nhưng lấy logarit được $\ln y = \ln a + bt$, tuyến tính theo $\ln a$ và $b$.

Sau khi khớp, **đọc phần dư** cho biết mô hình đã nắm được gì và bỏ sót gì: nếu phần dư trông ngẫu nhiên, không có quy luật, mô hình phù hợp; nếu phần dư có dạng cong hoặc tuần hoàn, mô hình đang thiếu một hàm cơ sở. Tuy nhiên, nếu cứ tăng bậc đa thức lên mãi ($d = m - 1$ với $m$ điểm phân biệt), đa thức đi qua mọi điểm với phần dư $0$ và $R^2 = 1$, nhưng dao động dữ dội giữa các điểm và dự báo rất tệ cho dữ liệu mới — đó là **quá khớp** (overfitting).

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit&deg=2" title="Minh hoạ: hồi quy tuyến tính và khớp đa thức" description="Đổi bậc đa thức để thấy sai số giảm và hiện tượng quá khớp." height="640px" %}

### Video ngắn: Hồi quy tuyến tính, khớp đa thức và bẫy quá khớp

{% include reel.html
   src="la-0803-linear-regression-poly-fit.mp4"
   caption="Từ khớp đường cong parabol và sóng tuần hoàn bằng ma trận thiết kế tuyến tính theo tham số, đến ý nghĩa hệ số xác định R² và cái bẫy quá khớp khi tăng bậc đa thức." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mô hình tuyến tính, ma trận thiết kế).** Một *mô hình tuyến tính* (theo tham số) có dạng

$$
y = x_1 f_1(t) + x_2 f_2(t) + \dots + x_n f_n(t),
$$

với các hàm cơ sở $f_1, \dots, f_n$ cho trước và các tham số $x_1, \dots, x_n$ cần tìm. Với dữ liệu $(t_1, y_1), \dots, (t_m, y_m)$, *ma trận thiết kế* là ma trận $A$ cỡ $m \times n$ có phần tử $a_{ij} = f_j(t_i)$. Việc khớp mô hình là giải bài toán bình phương tối thiểu $Ax \approx y$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hệ số xác định $R^2$).** Với mô hình có hệ số tự do, đặt $\bar{y}$ là trung bình cộng của các $y_i$. *Hệ số xác định* là

$$
R^2 = 1 - \frac{\lVert y - A\hat{x} \rVert^2}{\lVert y - \bar{y}\mathbf{1} \rVert^2}.
$$
</div>

Mẫu số là tổng bình phương sai lệch khi chỉ khớp hằng số $\bar{y}$ (Bài tập 2, Bài 08-01). Vậy $R^2$ đo tỷ lệ "biến thiên của $y$" mà mô hình giải thích được: $R^2 = 1$ là khớp hoàn hảo, $R^2 = 0$ là không tốt hơn việc dự báo bằng giá trị trung bình.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính đơn điệu của sai số và $R^2$ khi thêm biến).** Nếu thêm một cột mới $f_{n+1}(t)$ vào ma trận thiết kế $A$ để tạo thành ma trận mở rộng $\tilde{A} = [A \;\; f_{n+1}]$, thì sai số bình phương tối thiểu không bao giờ tăng ($\min \lVert \tilde{A}\tilde{x} - y \rVert^2 \le \min \lVert Ax - y \rVert^2$) và $R^2$ không bao giờ giảm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $\operatorname{Col} A \subseteq \operatorname{Col} \tilde{A}$, hình chiếu của $y$ lên không gian con lớn hơn $\operatorname{Col} \tilde{A}$ có khoảng cách đến $y$ nhỏ hơn hoặc bằng khoảng cách từ $y$ đến $\operatorname{Col} A$ (đặt hệ số của cột mới bằng $0$ luôn cho lại nghiệm cũ). Do đó $\lVert y - \tilde{A}\hat{\tilde{x}} \rVert^2 \le \lVert y - A\hat{x} \rVert^2$, kéo theo $R^2$ không giảm.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Cảnh báo thực hành:** Vì thêm tham số luôn làm $R^2$ tăng trên tập dữ liệu huấn luyện, $R^2$ cao chưa chắc là mô hình tốt. Cách kiểm tra chuẩn là *tách dữ liệu* (giữ lại một phần dữ liệu không dùng để khớp, rồi đo sai số dự báo trên phần đó).
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khớp parabol).** Khớp $y = x_1 + x_2 t + x_3 t^2$ vào các điểm $(-1, 3)$, $(0, 1)$, $(1, 2)$, $(2, 5)$. Ma trận thiết kế và phương trình chuẩn là

$$
A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}, \quad A^T A = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \quad A^T b = \begin{bmatrix} 11 \\ 9 \\ 25 \end{bmatrix}.
$$

Giải hệ được $\hat{x} = \left(\tfrac{23}{20}, -\tfrac{11}{20}, \tfrac{5}{4}\right)^T$, tức

$$
y = 1{,}15 - 0{,}55t + 1{,}25t^2.
$$

Phần dư là $r = \left(\tfrac{1}{20}, -\tfrac{3}{20}, \tfrac{3}{20}, -\tfrac{1}{20}\right)^T$, với tổng bình phương $\lVert r \rVert^2 = \tfrac{1}{20} = 0{,}05$: parabol đi rất sát cả bốn điểm. Với $\bar{y} = \tfrac{11}{4} = 2{,}75$, ta có $\lVert y - \bar{y}\mathbf{1} \rVert^2 = 0{,}25^2 + (-1{,}75)^2 + (-0{,}75)^2 + 2{,}25^2 = 8{,}75$, nên $R^2 = 1 - \tfrac{0{,}05}{8{,}75} \approx 0{,}994$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $R^2$ cho mô hình đường thẳng ở Bài 08-02).** Trong Ví dụ 1 của Bài 08-02, dữ liệu $y = (1, 3, 4, 4, 6)^T$ có trung bình $\bar{y} = 3{,}6$. Tổng bình phương sai lệch quanh trung bình là

$$
\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-2{,}6)^2 + (-0{,}6)^2 + 0{,}4^2 + 0{,}4^2 + 2{,}4^2 = 13{,}2.
$$

Đường thẳng khớp $y = 1{,}4 + 1{,}1t$ có $\lVert r \rVert^2 = 1{,}1$. Vậy $R^2 = 1 - \dfrac{1{,}1}{13{,}2} \approx 0{,}917$: mô hình tuyến tính giải thích được $91{,}7\%$ biến thiên của $y$.
</div>

## 5. Ứng dụng

- **Định luật Hooke trong vật lý:** Một kỹ sư đo độ giãn của lò xo dưới các khối lượng khác nhau, khớp đường thẳng $F = kx$ hoặc $F = F_0 + kx$ và đọc hệ số góc để xác định độ cứng $k$.
- **Hồi quy nhiều biến trong kinh tế:** Giá nhà được mô hình hoá bằng $y = x_0 + x_1 \cdot \text{diện tích} + x_2 \cdot \text{số phòng} + x_3 \cdot \text{khoảng cách đến trung tâm}$. Ma trận thiết kế có bốn cột, mỗi căn nhà là một hàng. Mọi phần mềm thống kê (R, `statsmodels`, `scikit-learn`) giải đúng bài toán bình phương tối thiểu này, thường bằng phân rã QR (Bài 08-04).

## 6. Bài tập và mở rộng

**Tầng 1 (Kiểm tra khái niệm).** Mô hình nào sau đây *tuyến tính theo các tham số* $a, b, c$? (i) $y = a + b\ln t + c\sqrt{t}$; (ii) $y = a \sin(bt + c)$.

<details markdown="1">
<summary>Đáp án</summary>

Mô hình (i) tuyến tính theo $a, b, c$ với các hàm cơ sở $1, \ln t, \sqrt{t}$. Mô hình (ii) **không** tuyến tính theo $b$ và $c$ vì chúng nằm bên trong hàm $\sin$.

</details>

**Tầng 2 (Tính toán cơ bản).** Viết ma trận thiết kế $A$ để khớp mô hình tuần hoàn $y = a + b\cos t + c\sin t$ tại bốn thời điểm $t = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}$.

<details markdown="1">
<summary>Đáp án</summary>

$$
A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{bmatrix}.
$$

</details>

**Tầng 3 (Vận dụng).** Một mô hình khớp đường thẳng vào 4 điểm cho tổng bình phương phần dư $\lVert y - \hat{y} \rVert^2 = 2{,}4$. Biết $y = (2, 4, 6, 8)^T$, hãy tính hệ số xác định $R^2$.

<details markdown="1">
<summary>Đáp án</summary>

Trung bình $\bar{y} = 5$, nên $\lVert y - \bar{y}\mathbf{1} \rVert^2 = (-3)^2 + (-1)^2 + 1^2 + 3^2 = 20$. Do đó $R^2 = 1 - \frac{2{,}4}{20} = 0{,}88$.

</details>

**Tầng 4 (Chứng minh và Phân tích).** Chứng minh rằng với mô hình có hệ số tự do $\mathbf{1}$, ta có đẳng thức phân tích phương sai $\lVert y - \bar{y}\mathbf{1} \rVert^2 = \lVert \hat{y} - \bar{y}\mathbf{1} \rVert^2 + \lVert y - \hat{y} \rVert^2$, và suy ra $0 \le R^2 \le 1$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $y - \bar{y}\mathbf{1} = (\hat{y} - \bar{y}\mathbf{1}) + (y - \hat{y})$. Vì $\mathbf{1} \in \operatorname{Col} A$ và $\hat{y} \in \operatorname{Col} A$, vector $\hat{y} - \bar{y}\mathbf{1}$ thuộc $\operatorname{Col} A$, còn phần dư $y - \hat{y} \perp \operatorname{Col} A$. Theo định lý Pythagore, $\lVert y - \bar{y}\mathbf{1} \rVert^2 = \lVert \hat{y} - \bar{y}\mathbf{1} \rVert^2 + \lVert y - \hat{y} \rVert^2$. Do cả hai số hạng không âm, $0 \le \lVert y - \hat{y} \rVert^2 \le \lVert y - \bar{y}\mathbf{1} \rVert^2$, suy ra $0 \le R^2 \le 1$.

</details>

**Tầng 5 (Mở rộng và Thách thức).** Để chống quá khớp mà vẫn giữ mô hình đủ linh hoạt, người ta dùng *chuẩn hoá chéo* (k-fold cross-validation) hoặc thêm tiêu chí *điều chỉnh* như $R^2_{\text{adj}} = 1 - \frac{\lVert r \rVert^2 / (m - n)}{\lVert y - \bar{y}\mathbf{1} \rVert^2 / (m - 1)}$. Giải thích vì sao $R^2_{\text{adj}}$ có thể *giảm* khi thêm một biến không hữu ích, khác với $R^2$ thông thường.

---

**Luyện tập thêm.**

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
