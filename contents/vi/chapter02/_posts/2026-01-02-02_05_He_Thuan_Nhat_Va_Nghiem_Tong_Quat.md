---
layout: post
title: "Hệ thuần nhất và nghiệm tổng quát"
chapter: '02'
order: 5
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Tập nghiệm của hệ thuần nhất là span của một số vectơ; nghiệm tổng quát của một hệ là một nghiệm riêng cộng nghiệm của hệ thuần nhất tương ứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải hệ thuần nhất (mọi vế phải bằng 0) và viết tập nghiệm dưới dạng span của các vectơ cụ thể;
- viết nghiệm tổng quát của một hệ dưới dạng nghiệm riêng cộng nghiệm của hệ thuần nhất tương ứng;
- chứng minh hệ thuần nhất có nhiều ẩn hơn phương trình luôn có nghiệm khác không;
- giải thích cấu trúc tập nghiệm bằng hình học: một tập con qua gốc được tịnh tiến đi.

</div>

## Ví dụ mở đầu

Ở Bài 2.4, hệ $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ có nghiệm

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1).
$$

Thử thay vectơ $(2, -1, 1)$ vào vế trái: $2 - 3 + 1 = 0$, $2 - 1 - 1 = 0$, $6 - 11 + 5 = 0$. Nó là nghiệm của hệ có cùng vế trái nhưng *vế phải bằng 0*. Còn $(-3, 4, 0)$ là một nghiệm của hệ ban đầu. Nghiệm tổng quát là "một nghiệm cộng mọi nghiệm của hệ thuần nhất". Bài này chứng minh điều đó luôn đúng.

## Hệ thuần nhất

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ thuần nhất).** Hệ tuyến tính có mọi vế phải bằng 0, tức ma trận mở rộng $[A \mid 0]$, gọi là *hệ thuần nhất*. Nó luôn có *nghiệm tầm thường* $x = 0$. Tập nghiệm của nó gọi là *không gian nghiệm* hay *hạt nhân* của $A$, ký hiệu $\operatorname{Nul} A$. Với một hệ $[A \mid b]$, hệ $[A \mid 0]$ (giữ vế trái, thay vế phải bằng 0) gọi là *hệ thuần nhất tương ứng*.
</div>

Để viết gọn, gọi $L_i(x) = a_{i1}x_1 + \cdots + a_{in}x_n$ là vế trái của phương trình thứ $i$. Cộng từng số hạng, ta có $L_i(u + v) = L_i(u) + L_i(v)$ và $L_i(cu) = c\,L_i(u)$.

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi chú.** Ở [Bài 3.1]({{ site.baseurl }}/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/), sau khi có tích ma trận với vectơ, hệ thuần nhất được viết gọn là $Ax = 0$ và hệ $[A \mid b]$ là $Ax = b$. Ở đây ta chỉ cần các phương trình.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $u, v \in \operatorname{Nul} A$ và $c$ là số thực thì $u + v \in \operatorname{Nul} A$ và $c\,u \in \operatorname{Nul} A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với mọi phương trình $i$: $L_i(u + v) = L_i(u) + L_i(v) = 0 + 0 = 0$ và $L_i(cu) = c\,L_i(u) = 0$.
</div>

Như vậy $\operatorname{Nul} A$ chứa $0$ và đóng với hai phép toán: đó là một không gian con. Cách khử Gauss cho thấy nó luôn là span của một số vectơ cụ thể.

### Cách viết $\operatorname{Nul} A$ thành span

Đưa $A$ về dạng bậc thang rút gọn. Mỗi biến chốt được biểu diễn qua các biến tự do. Viết nghiệm thành tổng, mỗi biến tự do nhân với một vectơ. Các vectơ đó sinh ra $\operatorname{Nul} A$, và số vectơ bằng số biến tự do, tức $n - \operatorname{rank} A$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho

$$
A = \begin{bmatrix} 1 & 2 & 1 & 1 \\ 2 & 4 & 3 & 4 \\ 1 & 2 & 2 & 3 \end{bmatrix}
\quad\longrightarrow\quad
\begin{bmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Cột chốt là cột 1 và 3; biến tự do là $x_2 = s$, $x_4 = t$. Từ hai hàng: $x_1 = -2s + t$, $x_3 = -2t$. Vậy

$$
x = s \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 0 \\ -2 \\ 1 \end{bmatrix},
\qquad \operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, -2, 1)\}.
$$

Hai vectơ này độc lập tuyến tính: nhìn thành phần thứ 2 và thứ 4, chỉ vectơ đầu có số 1 ở vị trí 2, chỉ vectơ sau có số 1 ở vị trí 4. Không gian nghiệm là một "mặt phẳng" qua gốc trong $\mathbb{R}^4$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Nhiều ẩn hơn phương trình).** Hệ thuần nhất $m$ phương trình, $n$ ẩn với $m < n$ luôn có nghiệm khác không.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hệ thuần nhất luôn có nghiệm. Theo Hệ quả 1 của Bài 2.4, vì $m < n$ nên có ít nhất một biến tự do. Cho biến tự do đó bằng 1, các biến tự do khác bằng 0, ta được một nghiệm khác không.
</div>

Định lý 2 hoàn thành chứng minh Định lý 3 của Bài 1.5: $k > n$ vectơ trong $\mathbb{R}^n$ luôn phụ thuộc tuyến tính, vì đẳng thức $c_1 v_1 + \cdots + c_k v_k = 0$ là một hệ thuần nhất $n$ phương trình, $k$ ẩn.

## Nghiệm tổng quát của hệ không thuần nhất

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Cấu trúc tập nghiệm).** Giả sử $x_p$ là một nghiệm của hệ $[A \mid b]$ (gọi là *nghiệm riêng*). Khi đó tập nghiệm của hệ là

$$
\{\, x_p + x_h : x_h \in \operatorname{Nul} A \,\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $x_h \in \operatorname{Nul} A$ thì $L_i(x_p + x_h) = b_i + 0 = b_i$ với mọi $i$, nên $x_p + x_h$ là nghiệm. Ngược lại, nếu $x$ là nghiệm thì $L_i(x - x_p) = b_i - b_i = 0$ với mọi $i$, nên $x_h = x - x_p$ thuộc $\operatorname{Nul} A$ và $x = x_p + x_h$.
</div>

Hình học: tập nghiệm của hệ $[A \mid b]$ là $\operatorname{Nul} A$ *tịnh tiến* đi một vectơ $x_p$. Trong $\mathbb{R}^3$, nếu $\operatorname{Nul} A$ là một đường thẳng qua gốc thì tập nghiệm của hệ là một đường thẳng song song với nó; nếu $\operatorname{Nul} A = \{0\}$ thì nghiệm duy nhất. Đổi vế phải $b$ chỉ làm dời chỗ tập nghiệm, không làm đổi hình dạng của nó.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $A$ ở Ví dụ 1 và $b = (3, 8, 5)$, dạng bậc thang rút gọn của $[A \mid b]$ có hai hàng khác 0: $x_1 + 2x_2 - x_4 = 1$ và $x_3 + 2x_4 = 2$. Cho các biến tự do bằng 0 được nghiệm riêng $x_p = (1, 0, 2, 0)$. Kiểm tra: $1 + 2 = 3$, $2 + 6 = 8$, $1 + 4 = 5$. Nghiệm tổng quát:

$$
x = (1, 0, 2, 0) + s\,(-2, 1, 0, 0) + t\,(1, 0, -2, 1).
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Hệ $x + y + z = 0$, $x - y + 2z = 0$ (hai mặt phẳng qua gốc). Biến tự do $z = t$: cộng hai phương trình được $2x + 3z = 0$, nên $x = -\tfrac32 t$, $y = \tfrac12 t$. Không gian nghiệm là đường thẳng $\operatorname{span}\{(-3, 1, 2)\}$, giao tuyến của hai mặt phẳng. Đổi vế phải thành $(1, 0)$ thì giao tuyến dời đi nhưng vẫn song song với $(-3, 1, 2)$.
</div>

## Ứng dụng: cùng cấu trúc trong phương trình vi phân

Phương trình vi phân $y'' + y = 1$ có nghiệm riêng $y_p = 1$. Phương trình thuần nhất $y'' + y = 0$ có nghiệm $c_1 \cos t + c_2 \sin t$. Nghiệm tổng quát là

$$
y = 1 + c_1 \cos t + c_2 \sin t .
$$

Lý do giống hệt Định lý 3: phép $y \mapsto y'' + y$ "tuyến tính" giống như các vế trái $L_i$, tức là giữ phép cộng và phép nhân với số. Khoá Phương trình vi phân dùng chính cấu trúc "nghiệm riêng + nghiệm thuần nhất" này. Trong kỹ thuật, nghiệm thuần nhất mô tả dao động tự do của hệ, còn nghiệm riêng mô tả phản ứng với lực tác động bên ngoài.

## Minh hoạ

### Video ngắn: Hệ thuần nhất & Cấu trúc nghiệm tổng quát x = xₚ + xₕ

{% include reel.html src="la-0205-homogeneous-general.mp4" caption="Video dài 3 phút 02 giây: Hình học phép tịnh tiến không gian hạch Null(A) theo nghiệm riêng xₚ, ví dụ tách x = xₚ + xₕ, liên hệ tới phương trình vi phân tuyến tính và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=hom" title="Minh hoạ: hệ thuần nhất và nghiệm tổng quát" description="Hệ thuần nhất luôn có nghiệm 0; nghiệm tổng quát = nghiệm riêng + tổ hợp các vectơ của Nul A." height="680px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Viết $\operatorname{Nul} A$ thành span với $A = \begin{bmatrix} 1 & -1 & 2 \\ 2 & -2 & 4 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Hạng 1, hai biến tự do $x_2 = s$, $x_3 = t$: $x_1 = s - 2t$. $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (-2, 0, 1)\}$, một mặt phẳng qua gốc.

</details>

**Bài tập 2 (cơ bản).** Biết $x_p = (1, 1)$ là một nghiệm của hệ $[A \mid b]$ và $\operatorname{Nul} A = \operatorname{span}\{(2, -1)\}$. Viết nghiệm tổng quát và chỉ ra một nghiệm khác.

<details>
<summary>Đáp án</summary>

$x = (1, 1) + t(2, -1)$. Với $t = 1$: $(3, 0)$.

</details>

**Bài tập 3 (vận dụng).** Giải hệ $x_1 + 2x_2 - x_3 = 4$, $2x_1 + 4x_2 + x_3 = 5$ và viết nghiệm dưới dạng $x_p + x_h$.

<details>
<summary>Đáp án</summary>

$R_2 \to R_2 - 2R_1$: $3x_3 = -3$, $x_3 = -1$. Khi đó $x_1 + 2x_2 = 3$. Với $x_2 = t$: $x = (3, 0, -1) + t(-2, 1, 0)$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh: nếu $x_1$ và $x_2$ là hai nghiệm của hệ $[A \mid b]$ thì $x_1 - x_2 \in \operatorname{Nul} A$, nhưng $x_1 + x_2$ là nghiệm của hệ $[A \mid 2b]$ chứ không phải của hệ $[A \mid b]$ (khi $b \ne 0$).

<details>
<summary>Đáp án</summary>

Với mọi $i$: $L_i(x_1 - x_2) = b_i - b_i = 0$ và $L_i(x_1 + x_2) = 2b_i$. Vì $b \ne 0$ nên có $b_i \ne 0$, và khi đó $2b_i \ne b_i$. Vì vậy tập nghiệm của hệ không thuần nhất không phải không gian con.

</details>

**Bài tập 5 (nâng cao / lập trình).** Dùng `sympy.Matrix(A).nullspace()` với $A$ ở Ví dụ 1. So kết quả với cơ sở tính tay. Sau đó dùng `scipy.linalg.null_space(A)` (số thực) và kiểm tra các cột kết quả cũng sinh ra cùng không gian.

<details>
<summary>Đáp án</summary>

SymPy trả về đúng $(-2, 1, 0, 0)$ và $(1, 0, -2, 1)$. SciPy trả về hai vectơ trực chuẩn khác (tính từ SVD, Chương 11). Mỗi vectơ của SciPy là tổ hợp tuyến tính của hai vectơ của SymPy và ngược lại; có thể kiểm tra bằng cách xem hạng của ma trận ghép bốn cột vẫn bằng 2.

</details>

**Bài tập 6 (cơ bản).** Tìm tập nghiệm của hệ thuần nhất $Ax = 0$ dưới dạng $\operatorname{span}$ với:
$$A = \begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \end{bmatrix}.$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

RREF của $A$ là $\begin{bmatrix} 1 & 2 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. Biến chốt $x_1$, biến tự do $x_2, x_3, x_4$. Ta có $x_1 = -2x_2 + x_3 - 3x_4$. Vậy:
$$\operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, 1, 0),\ (-3, 0, 0, 1)\}.$$

</details>

**Bài tập 7 (cơ bản).** Cho $x_1 = (1, 2, 0)$ và $x_2 = (3, 1, -1)$ là hai nghiệm của hệ $Ax = b$. Hãy tìm một nghiệm khác $0$ của hệ thuần nhất $Ax = 0$ và tìm thêm một nghiệm của $Ax = b$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Hiệu hai nghiệm là nghiệm của hệ thuần nhất: $x_h = x_2 - x_1 = (2, -1, -1) \ne 0$ thoả $Ax_h = 0$.
- Một nghiệm khác của $Ax = b$ là $x_1 + 2x_h = (5, 0, -2)$ (hoặc $\tfrac12(x_1 + x_2) = (2, \tfrac32, -\tfrac12)$).

</details>

**Bài tập 8 (vận dụng).** Biết $x_p = (2, -1, 3)$ là một nghiệm riêng của $Ax = b$ và $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (0, -2, 1)\}$. Kiểm tra xem $y = (4, -3, 5)$ có phải là nghiệm của $Ax = b$ không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$y$ là nghiệm khi và chỉ khi $y - x_p \in \operatorname{Nul} A$. Ta có $y - x_p = (2, -2, 2)$. Thử viết:
$$c_1(1, 1, 0) + c_2(0, -2, 1) = (2, -2, 2) \implies c_1 = 2,\ c_2 = 2.$$
Kiểm tra thành phần thứ hai: $c_1 - 2c_2 = 2 - 4 = -2$, khớp! Vậy $y$ **là** nghiệm của $Ax = b$.

</details>

**Bài tập 9 (vận dụng).** Giải hệ không thuần nhất sau và viết nghiệm tổng quát dưới dạng $x_p + x_h$:
$$\begin{cases} x_1 - 2x_2 + x_3 = 3, \\ 2x_1 - 4x_2 + 5x_3 = 9. \end{cases}$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử trên ma trận mở rộng $\left[\begin{array}{ccc|c} 1 & -2 & 1 & 3 \\ 2 & -4 & 5 & 9 \end{array}\right] \to \left[\begin{array}{ccc|c} 1 & -2 & 1 & 3 \\ 0 & 0 & 3 & 3 \end{array}\right] \to \left[\begin{array}{ccc|c} 1 & -2 & 0 & 2 \\ 0 & 0 & 1 & 1 \end{array}\right]$.
Biến tự do $x_2 = t$, ta được $x_3 = 1$, $x_1 = 2 + 2t$. Vậy:
$$x = (2, 0, 1) + t(2, 1, 0),\quad t \in \mathbb{R}.$$

</details>

**Bài tập 10 (vận dụng).** So sánh cấu trúc nghiệm của phương trình vi phân $y'' - y = 2$ với hệ $Ax = b$: cho biết một nghiệm riêng $y_p$ và nghiệm tổng quát của phương trình thuần nhất $y'' - y = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Một nghiệm riêng hằng số là $y_p(t) = -2$. Phương trình thuần nhất $y'' - y = 0$ có nghiệm tổng quát $y_h(t) = c_1 e^t + c_2 e^{-t}$. Do tính tuyến tính của đạo hàm, nghiệm tổng quát của $y'' - y = 2$ là $y(t) = -2 + c_1 e^t + c_2 e^{-t}$, hoàn toàn tương tự cấu trúc $x = x_p + x_h$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng một hệ có nghiệm $Ax = b$ có **nghiệm duy nhất** khi và chỉ khi hệ thuần nhất liên kết $Ax = 0$ chỉ có nghiệm tầm thường $x = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Gọi $x_p$ là một nghiệm của $Ax = b$. Mọi nghiệm của $Ax = b$ đều có dạng $x_p + x_h$ với $x_h \in \operatorname{Nul} A$.
- Nếu $\operatorname{Nul} A = \{0\}$, thì $x_p + x_h = x_p$ là nghiệm duy nhất.
- Ngược lại, nếu $Ax = b$ có nghiệm duy nhất $x_p$, thì với mọi $x_h \in \operatorname{Nul} A$, $x_p + x_h$ cũng là nghiệm nên $x_p + x_h = x_p \implies x_h = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Nul} A$ = tập nghiệm của hệ thuần nhất $[A \mid 0]$; nó chứa $0$, đóng với phép cộng và phép nhân với số, và là span của $n - \operatorname{rank} A$ vectơ đọc ra từ dạng bậc thang rút gọn.
- Hệ thuần nhất có nhiều ẩn hơn phương trình luôn có nghiệm khác không.
- Nghiệm tổng quát của hệ $[A \mid b]$ là $x_p + x_h$ với $x_h \in \operatorname{Nul} A$: tập nghiệm là $\operatorname{Nul} A$ tịnh tiến đi.
- Ở Bài 3.1, hai hệ này được viết gọn là $Ax = 0$ và $Ax = b$.
</div>
