---
layout: post
title: "Không gian đa thức và không gian hàm"
chapter: '05'
order: 7
owner: Nguyen Le Linh
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Đa thức và hàm số như vectơ: kiểm tra độc lập tuyến tính của hàm, cơ sở Lagrange, và ma trận của phép đạo hàm trên P_n."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một họ hàm có độc lập tuyến tính không bằng cách thế điểm;
- dùng cơ sở Lagrange để viết đa thức nội suy;
- viết ma trận của phép đạo hàm trên $P_n$ và trên span của vài hàm mũ;
- dùng ma trận đó để tính đạo hàm và nguyên hàm.

</div>

## Ví dụ mở đầu

Phép đạo hàm biến $p(x) = 2 - x + 4x^2 + x^3$ thành $p'(x) = -1 + 8x + 3x^2$. Ghi toạ độ trong cơ sở $\{1, x, x^2, x^3\}$: $(2, -1, 4, 1) \mapsto (-1, 8, 3, 0)$. Phép đạo hàm có tính chất $(ap + bq)' = ap' + bq'$, giống hệt phép nhân ma trận. Vậy có ma trận $D$ cỡ $4 \times 4$ sao cho $D(2, -1, 4, 1) = (-1, 8, 3, 0)$, và một bài toán giải tích trở thành phép nhân ma trận.

## Độc lập tuyến tính của hàm

Trong $F(\mathbb{R})$, đẳng thức $c_1 f_1 + \dots + c_k f_k = 0$ nghĩa là bằng 0 *tại mọi* $x$. Để chứng minh độc lập, chỉ cần chọn $k$ điểm $x_1, \dots, x_k$ sao cho hệ $\sum_j c_j f_j(x_i) = 0$ chỉ có nghiệm tầm thường.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu có các điểm $x_1, \dots, x_k$ sao cho ma trận $M = [f_j(x_i)]$ cỡ $k \times k$ khả nghịch, thì $f_1, \dots, f_k$ độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $\sum c_j f_j = 0$ thì tại riêng các điểm $x_i$ ta có $Mc = 0$, nên $c = 0$ vì $M$ khả nghịch.
</div>

Chiều ngược lại không đúng nếu chọn điểm kém: $\sin x$ và $\sin 2x$ độc lập, nhưng tại $x = 0$ và $x = \pi$ cả hai đều bằng 0.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $e^x$ và $e^{2x}$ độc lập: tại $x = 0$ và $x = 1$, $M = \begin{bmatrix} 1 & 1 \\ e & e^2 \end{bmatrix}$ có $\det M = e^2 - e \ne 0$. Tương tự $\{1, \cos x, \sin x\}$ độc lập: tại $x = 0, \pi/2, \pi$ ma trận là $\begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$, có định thức $2 \ne 0$.
</div>

## Cơ sở Lagrange

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với ba điểm $0, 1, 2$, đặt

$$
L_0 = \tfrac12 (x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac12 x(x - 1) .
$$

Mỗi $L_i$ bằng 1 tại điểm $i$ và bằng 0 tại hai điểm còn lại. Theo Định lý 1 (ma trận $M = I$), ba đa thức này độc lập, nên là cơ sở của $P_2$. Toạ độ của $p$ trong cơ sở này chính là $(p(0), p(1), p(2))$. Ví dụ parabol qua $(0, 1)$, $(1, 2)$, $(2, 5)$ là $L_0 + 2L_1 + 5L_2 = 1 + x^2$, khớp với Bài tập 4 Bài 4.3, nhưng không cần giải hệ.
</div>

## Ma trận của phép đạo hàm

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Trên $P_3$ với cơ sở $\{1, x, x^2, x^3\}$: $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$, $D(x^3) = 3x^2$. Ghi toạ độ các ảnh làm cột:

$$
D = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Kiểm tra: $D(2, -1, 4, 1) = (-1, 8, 3, 0)$. Các tính chất của phép đạo hàm đọc được từ ma trận: $D$ có hạng 3, hạt nhân 1 chiều là các hằng số (đạo hàm bằng 0); $D^4 = 0$, đúng vì đạo hàm bốn lần đa thức bậc 3 cho 0; $D$ không khả nghịch, phản ánh việc nguyên hàm chỉ xác định sai khác một hằng số.
</div>

Trên span của $\{e^x, xe^x\}$: $D(e^x) = e^x$, $D(xe^x) = e^x + xe^x$, nên ma trận là $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, khả nghịch. Nghịch đảo $\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ cho nguyên hàm: toạ độ $(0, 1)$ của $xe^x$ biến thành $(-1, 1)$, tức $\int x e^x\,dx = xe^x - e^x + C$. Không cần tích phân từng phần.

## Ứng dụng: chuỗi Fourier và xấp xỉ tín hiệu

Không gian các đa thức lượng giác $\operatorname{span}\{1, \cos x, \sin x, \dots, \cos Nx, \sin Nx\}$ có chiều $2N + 1$. Xấp xỉ một tín hiệu tuần hoàn (âm thanh, nhịp tim) bằng một phần tử của không gian này là ý tưởng của chuỗi Fourier: mỗi tín hiệu được mô tả bằng $2N + 1$ toạ độ. Trên không gian này, đạo hàm biến $\cos kx \mapsto -k \sin kx$ và $\sin kx \mapsto k \cos kx$, nên ma trận của nó gồm các khối $2 \times 2$ trên đường chéo. Chương 7 sẽ thêm tích vô hướng để tính các toạ độ đó bằng tích phân.

## Minh hoạ

<!-- TODO(Minh hoạ): PLAN.md không giao Minh hoạ cho bài 7 (tùy chọn); có thể vẽ ba đa thức Lagrange và đa thức nội suy khi kéo ba giá trị p(0), p(1), p(2); kiểm tra không gọi polyfill.io. -->

Phần Minh hoạ cho bài này đang được chuẩn bị.

## Bài tập

**Bài tập 1 (cơ bản).** Chứng minh $1, x, x^2$ độc lập bằng cách thế ba điểm.

<details>
<summary>Đáp án</summary>

Tại $0, 1, 2$, ma trận là ma trận Vandermonde $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}$ có định thức $2 \ne 0$.

</details>

**Bài tập 2 (cơ bản).** Viết ma trận của phép đạo hàm trên $P_2$ với cơ sở $\{1, x, x^2\}$ và tìm hạng của nó.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$, hạng 2.

</details>

**Bài tập 3 (vận dụng).** Họ $\{1, \cos^2 x, \sin^2 x\}$ có độc lập không?

<details>
<summary>Đáp án</summary>

Không: $\cos^2 x + \sin^2 x - 1 = 0$ với mọi $x$.

</details>

**Bài tập 4 (vận dụng).** Trên span của $\{e^{2x}, xe^{2x}\}$, viết ma trận của $D$ và dùng nghịch đảo để tìm $\int x e^{2x}\,dx$.

<details>
<summary>Đáp án</summary>

$D = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$, $D^{-1} = \tfrac14 \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$. Toạ độ $(0, 1) \mapsto (-\tfrac14, \tfrac12)$: $\int x e^{2x}\,dx = \tfrac12 x e^{2x} - \tfrac14 e^{2x} + C$.

</details>

**Bài tập 5 (lập trình).** Dùng SymPy, viết hàm nhận một danh sách đa thức trong $P_n$, trả về ma trận toạ độ và hạng của họ. Thử với $\{1 + x, x + x^2, 1 - x^2\}$.

<details>
<summary>Đáp án</summary>

Dùng `Poly(p, x).all_coeffs()` (đảo thứ tự) để lấy toạ độ. Họ này phụ thuộc: $(1 + x) - (x + x^2) = 1 - x^2$, hạng 2.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm số là vectơ; để chứng minh độc lập, thế điểm và kiểm tra ma trận $[f_j(x_i)]$ khả nghịch.
- Cơ sở Lagrange có toạ độ là giá trị tại các nút, cho đa thức nội suy ngay.
- Phép đạo hàm có ma trận trên $P_n$ (hạng $n$, luỹ linh) và trên span các hàm mũ (khả nghịch, cho nguyên hàm).
</div>
