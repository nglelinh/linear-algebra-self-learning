---
layout: post
title: "Các phép biến đổi hình học trong ℝ² và ℝ³"
chapter: '06'
order: 6
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Ma trận của phép quay, phản xạ, co giãn, trượt và chiếu trong mặt phẳng và không gian; toạ độ thuần nhất cho phép tịnh tiến."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận của phép quay, phản xạ qua đường thẳng, co giãn, trượt và chiếu trong $\mathbb{R}^2$;
- viết ma trận của phép quay quanh trục tọa độ, phép chiếu và phản xạ qua mặt phẳng trong $\mathbb{R}^3$;
- nhận ra loại phép biến đổi từ định thức và từ $A^2$;
- dùng tọa độ thuần nhất để biểu diễn phép tịnh tiến bằng ma trận.

</div>

## 1. Bài toán mở đầu

Ở Bài 06-02, phép "quay $60^\circ$ rồi phản xạ qua $y = x$" có ma trận $\begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$ với định thức $-1$. Nó giữ độ dài và lật hình. Có phải nó là một phép phản xạ qua đường thẳng nào đó? Bài này cho công thức chung của phép phản xạ qua đường thẳng làm góc $\theta$ với trục $x$, và ta sẽ thấy câu trả lời là có, với $\theta = 15^\circ$.

**Câu hỏi:** Làm thế nào viết được ma trận cho từng phép biến đổi hình học quen thuộc trong $\mathbb{R}^2$ và $\mathbb{R}^3$ (quay, phản xạ, co giãn, trượt, chiếu), nhận diện nhanh chúng qua $\det A$ và $A^2$, và đưa cả phép tịnh tiến vào phép nhân ma trận?

## 2. Trực giác và Khám phá

Mọi phép biến đổi tuyến tính trong $\mathbb{R}^2$ hay $\mathbb{R}^3$ đều được đọc trực tiếp từ ảnh của các vector cơ sở chuẩn $e_1, e_2$ (hoặc $e_1, e_2, e_3$). Chỉ cần hỏi "đơn vị trên mỗi trục đi đâu?" là ta có ngay từng cột của ma trận:

- Nếu hình vuông đơn vị chỉ bị quay hoặc lật mà giữ nguyên độ dài ($A^TA = I$), thì $\det A = +1$ tương ứng với phép quay (giữ hướng), còn $\det A = -1$ tương ứng với phép phản xạ (lật hướng, $A^2 = I$).
- Nếu không gian bị ép phẳng lên một đường thẳng hay mặt phẳng (phép chiếu), thì làm hai lần cũng như làm một lần ($A^2 = A$) và $\det A = 0$.

Hãy thử chọn từng ma trận mẫu và kéo thanh trượt $t$ trong minh hoạ tương tác cũng như xem video ngắn dưới đây:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=map" title="Minh hoạ: các phép biến đổi hình học" description="Chọn ma trận mẫu và kéo t từ 0 tới 1 để xem quay, đối xứng, trượt, chiếu, co giãn." height="660px" %}

### Video ngắn: Quay, phản xạ, trượt, chiếu qua ảnh của cơ sở

{% include reel.html src="basis-images-columns.mp4" caption="Phần các phép biến đổi hình học, xem từ 0:30: quay 30° cho cột (cos 30°; sin 30°) và (−sin 30°; cos 30°), phản xạ qua y = x đổi chỗ e₁ và e₂, trượt ngang đưa e₂ tới (1; 1), chiếu lên trục x ép e₂ về 0. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

Mỗi ma trận dưới đây được viết bằng cách hỏi: $e_1$ và $e_2$ đi đâu (Bài 06-02).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Các phép biến đổi cơ bản của $\mathbb{R}^2$).**

1. Quay góc $\theta$:

   $$
   R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}, \qquad \det R_\theta = 1
   $$

2. Phản xạ qua đường thẳng qua gốc làm góc $\theta$ với trục $x$:

   $$
   H_\theta = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix}, \qquad \det H_\theta = -1
   $$

3. Co giãn theo hai trục:

   $$
   \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}, \qquad \det = ab
   $$

4. Trượt ngang hệ số $k$:

   $$
   \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}, \qquad \det = 1
   $$

5. Chiếu vuông góc lên đường thẳng theo vector đơn vị $u$:

   $$
   uu^T, \qquad \det = 0
   $$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Quay: $e_1 \mapsto (\cos\theta, \sin\theta)$, $e_2$ đi tới vector vuông góc tiếp theo $(-\sin\theta, \cos\theta)$. Chiếu: hình chiếu của $x$ lên hướng $u$ là $(u \cdot x) u = u(u^T x) = (uu^T) x$ (Bài 01-02). Phản xạ: điểm phản xạ $x'$ thoả $x' = 2p - x$ với $p = uu^T x$ là hình chiếu, nên $H = 2uu^T - I$. Với $u = (\cos\theta, \sin\theta)$:

$$
2uu^T - I = \begin{bmatrix} 2\cos^2\theta - 1 & 2\sin\theta\cos\theta \\ 2\sin\theta\cos\theta & 2\sin^2\theta - 1 \end{bmatrix} = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix} .
$$

Co giãn và trượt: đọc trực tiếp ảnh của $e_1, e_2$.
</div>

Nhận biết nhanh: phép chiếu có $A^2 = A$ (chiếu hai lần như một lần); phép phản xạ có $A^2 = I$; phép quay và phản xạ có $A^TA = I$ (giữ độ dài), phân biệt bằng dấu định thức.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chiếu và phản xạ qua mặt phẳng trong $\mathbb{R}^3$).** Với mặt phẳng qua gốc có vector pháp tuyến đơn vị $n \in \mathbb{R}^3$, phần của $x$ dọc theo $n$ là $(nn^T)x$. Bỏ phần đó đi cho *phép chiếu vuông góc* lên mặt phẳng, và trừ hai lần cho *phép phản xạ* qua mặt phẳng:

$$
P = I - nn^T, \qquad H = I - 2nn^T .
$$
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Trả lời ví dụ mở đầu: cần $\cos 2\theta = \tfrac{\sqrt3}{2}$, $\sin 2\theta = \tfrac12$, tức $2\theta = 30^\circ$. Vậy "quay $60^\circ$ rồi phản xạ qua $y = x$" chính là phản xạ qua đường thẳng làm góc $15^\circ$ với trục $x$. Tổng quát hơn, $H_\beta H_\alpha = R_{2(\beta - \alpha)}$: hai lần phản xạ cho một phép quay (Bài tập 4), và $H_\beta R_\alpha$ lại là một phép phản xạ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chiếu lên đường $y = 2x$: $u = \tfrac{1}{\sqrt5}(1, 2)$, $uu^T = \tfrac15 \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, khớp với Ví dụ 2 Bài 06-05. Phản xạ: $2uu^T - I = \tfrac15 \begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$, khớp với Ví dụ 3 Bài 06-05. Hai cách (công thức và đổi cơ sở) cho cùng kết quả.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (quay quanh trục $z$ trong $\mathbb{R}^3$).** Quay góc $\theta$ quanh trục $z$ giữ nguyên $e_3$ và quay mặt phẳng $xy$:

$$
R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix} .
$$

Quay quanh trục $x$ hay $y$ viết tương tự, đặt khối $2 \times 2$ vào hai tọa độ còn lại.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (chiếu và phản xạ qua mặt phẳng trong $\mathbb{R}^3$).** Mặt phẳng $x + y + z = 0$, $n = \tfrac{1}{\sqrt3}(1, 1, 1)$, $nn^T = \tfrac13 J$ với $J$ là ma trận toàn số 1:

$$
\text{Chiếu: } I - \tfrac13 J = \frac13 \begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}, \qquad \text{Phản xạ: } I - \tfrac23 J = \frac13 \begin{bmatrix} 1 & -2 & -2 \\ -2 & 1 & -2 \\ -2 & -2 & 1 \end{bmatrix} .
$$

Kiểm tra: phép chiếu đưa $(1, 1, 1)$ về 0 và giữ $(1, -1, 0)$. Hạng của phép chiếu là 2: ảnh là mặt phẳng, hạt nhân là đường pháp tuyến.
</div>

## 5. Ứng dụng

Tịnh tiến $x \mapsto x + t$ không tuyến tính (Bài 06-01), nhưng đồ hoạ máy tính cần nó liên tục. Mẹo: dùng *tọa độ thuần nhất*, ghi điểm $(x, y)$ thành $(x, y, 1)$ trong $\mathbb{R}^3$. Khi đó

$$
\begin{bmatrix} 1 & 0 & t_1 \\ 0 & 1 & t_2 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + t_1 \\ y + t_2 \\ 1 \end{bmatrix} .
$$

Tịnh tiến $(2, 5)$ theo $(3, -1)$ cho $(5, 4)$. Giờ quay, co giãn và tịnh tiến đều là ma trận $3 \times 3$, ghép với nhau bằng phép nhân. Trong 3D người ta dùng ma trận $4 \times 4$ theo cùng cách; đây là nền tảng của mọi engine đồ hoạ (Chương 12).

## 6. Bài tập và mở rộng

**Bậc 1 — Nhận biết & Tính toán trực tiếp**

1. Viết ma trận của phép chiếu vuông góc lên đường thẳng làm góc $30^\circ$ với trục $x$ trong $\mathbb{R}^2$, và của phép phản xạ qua đường thẳng đó.
2. Viết ma trận của phép quay góc $90^\circ$ quanh trục $y$ trong $\mathbb{R}^3$ (từ $z$ sang $x$) và tính ảnh của $(1, 4, -2)$.

<details markdown="1">
<summary>Đáp án</summary>

1. Với $u = (\cos 30^\circ, \sin 30^\circ) = (\tfrac{\sqrt3}{2}, \tfrac12)$: phép chiếu là $uu^T = \begin{bmatrix} 3/4 & \sqrt3/4 \\ \sqrt3/4 & 1/4 \end{bmatrix}$; phép phản xạ là $H_{30^\circ} = \begin{bmatrix} 1/2 & \sqrt3/2 \\ \sqrt3/2 & -1/2 \end{bmatrix}$.
2. $R_y(90^\circ) = \begin{bmatrix} \cos 90^\circ & 0 & \sin 90^\circ \\ 0 & 1 & 0 \\ -\sin 90^\circ & 0 & \cos 90^\circ \end{bmatrix} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$; ảnh của $(1, 4, -2)$ là $(-2, 4, -1)$.

</details>

**Bậc 2 — Hiểu bản chất & Giải thích**

3. Không tính riêng từng giá trị, hãy nhìn vào dấu của $\det A$ và tính chất của $A^2$ để phân loại ba ma trận $2 \times 2$ sau:
   (a) $A_1 = \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix}$, (b) $A_2 = \begin{bmatrix} 0.8 & 0.6 \\ 0.6 & -0.8 \end{bmatrix}$, (c) $A_3 = \begin{bmatrix} 0.64 & 0.48 \\ 0.48 & 0.36 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

(a) $A_1^T A_1 = I$ và $\det A_1 = 1$: phép quay. (b) $A_2^T A_2 = I$, $A_2^2 = I$ và $\det A_2 = -1$: phép phản xạ. (c) $A_3^2 = A_3$ và $\det A_3 = 0$: phép chiếu vuông góc.

</details>

**Bậc 3 — Vận dụng & Kết nối**

4. Tìm ma trận của phép phản xạ qua mặt phẳng $2x - y + 2z = 0$ trong $\mathbb{R}^3$, rồi tính ảnh của điểm $(3, 0, 0)$.

<details markdown="1">
<summary>Đáp án</summary>

Vector pháp tuyến đơn vị $n = \tfrac13(2, -1, 2)$. Do đó $H = I - 2nn^T = \frac19 \begin{bmatrix} 1 & 4 & -8 \\ 4 & 7 & 4 \\ -8 & 4 & 1 \end{bmatrix}$. Ảnh của $(3, 0, 0)$ là $\tfrac13(1, 4, -8)$.

</details>

**Bậc 4 — Chứng minh & Phân tích**

5. Cho $P = I - nn^T$ và $H = I - 2nn^T$ với $n \in \mathbb{R}^3$ là vector đơn vị ($n^T n = 1$). Chứng minh bằng đại số rằng $P^2 = P$, $H^2 = I$, và $H n = -n$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$P^2 = (I - nn^T)(I - nn^T) = I - 2nn^T + n(n^T n)n^T = I - 2nn^T + nn^T = P$. Tương tự $H^2 = I - 4nn^T + 4n(n^T n)n^T = I$. Và $Hn = n - 2n(n^T n) = n - 2n = -n$.

</details>

**Bậc 5 — Thử thách & Mở rộng**

6. Trong đồ hoạ 2D dùng tọa độ thuần nhất $3 \times 3$, viết ma trận biến đổi duy nhất $M$ thực hiện chuỗi thao tác: co giãn quanh điểm $c = (2, 1)$ với hệ số $(3, 2)$, sau đó quay $90^\circ$ quanh gốc tọa độ. Kiểm tra điểm $(2, 1)$ đi về đâu và giải thích vì sao điểm $c$ chỉ chịu tác động của phép quay cuối cùng.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Viết ma trận phép quay $60^\circ$ rồi phản xạ qua đường $y = x$, tìm hạt nhân và ảnh của nó.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$ (phản xạ qua đường góc $15^\circ$). Hạt nhân $\{0\}$, ảnh $\mathbb{R}^2$.

</details>

**Bài tập 2 (cơ bản).** Viết ma trận phép quay $90^\circ$ quanh trục $x$ trong $\mathbb{R}^3$ và tính ảnh của $(1, 2, 3)$.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}$; ảnh $(1, -3, 2)$.

</details>

**Bài tập 3 (vận dụng).** Tìm ma trận của phép chiếu vuông góc lên mặt phẳng $x + y + z = 0$ và kiểm tra $A^2 = A$.

<details>
<summary>Đáp án</summary>

$\tfrac13 \begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}$ (Ví dụ 4). $(I - nn^T)^2 = I - 2nn^T + n(n^Tn)n^T = I - nn^T$ vì $n^Tn = 1$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh $H_\beta H_\alpha = R_{2(\beta - \alpha)}$. Cho ví dụ hình học.

<details>
<summary>Đáp án</summary>

Nhân hai ma trận và dùng công thức cộng: phần tử $(1, 1)$ là $\cos 2\beta \cos 2\alpha + \sin 2\beta \sin 2\alpha = \cos 2(\beta - \alpha)$, tương tự cho các phần tử khác. Phản xạ qua trục $x$ rồi qua đường $y = x$ là quay $90^\circ$.

</details>

**Bài tập 5 (lập trình).** Viết hàm Python trả về ma trận $3 \times 3$ thuần nhất của "quay góc $\theta$ quanh điểm $c$" (tịnh tiến $c$ về gốc, quay, tịnh tiến lại). Kiểm tra: điểm $c$ đứng yên.

<details>
<summary>Đáp án</summary>

$M = T(c)\, R(\theta)\, T(-c)$ với $T(c)$ là ma trận tịnh tiến. $M(c_1, c_2, 1) = (c_1, c_2, 1)$ vì $T(-c)$ đưa $c$ về gốc, phép quay giữ gốc.

</details>

### Bài tập tổng hợp Chương 6 (10 bài)

1. Kiểm tra $T(x, y) = (x + y, x - 2y, 3y)$ có phải ánh xạ tuyến tính không và viết ma trận của $T$.
2. Ánh xạ $T(x, y) = (x + 1, 2y)$ có tuyến tính không? Vì sao?
3. Tìm hạt nhân $\ker(T)$ và ảnh $\text{im}(T)$ của phép chiếu $T(x, y, z) = (x, y, 0)$.
4. Viết ma trận của phép quay ngược chiều kim đồng hồ góc $90^\circ$ quanh gốc $O$ trong $\mathbb{R}^2$.
5. Viết ma trận của phép phản xạ qua đường thẳng $y = x$ trong $\mathbb{R}^2$.
6. Cho $D: \mathcal{P}_2 \to \mathcal{P}_2$, $D(p) = p'$. Viết ma trận của $D$ trong cơ sở $\{1, x, x^2\}$ và tìm $\ker(D), \text{im}(D)$.
7. Cho $A = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ và $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Tính ma trận đồng dạng $P^{-1} A P$.
8. Chứng minh hai ma trận đồng dạng $A$ và $B = P^{-1} A P$ có cùng vết ($\text{tr}(A) = \text{tr}(B)$) và cùng định thức.
9. Tìm ma trận của phép biến dạng trượt (shear) theo phương $x$ đưa $(0, 1)$ thành $(k, 1)$ và giữ nguyên $(1, 0)$.
10. Chứng minh nếu $T: V \to W$ tuyến tính và $\dim V = \dim W < \infty$, thì $T$ đơn ánh khi và chỉ khi $T$ toàn ánh.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 6)</summary>

1. Tuyến tính; ma trận $\begin{pmatrix} 1 & 1 \\ 1 & -2 \\ 0 & 3 \end{pmatrix}$.
2. Không, vì $T(0, 0) = (1, 0) \ne (0, 0)$.
3. $\ker(T) = \text{span}\{(0, 0, 1)\}$, $\text{im}(T) = \text{mặt phẳng } Oxy$.
4. $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
5. $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
6. $\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}$; $\ker(D) = \text{hằng số}$, $\text{im}(D) = \mathcal{P}_1$.
7. $\begin{pmatrix} 1 & 4 \\ 0 & 3 \end{pmatrix}$.
8. $\text{tr}(P^{-1}AP) = \text{tr}(APP^{-1}) = \text{tr}(A)$.
9. $\begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}$.
10. Từ $\dim\ker(T) + \dim\text{im}(T) = \dim V = \dim W$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\mathbb{R}^2$: quay $R_\theta$ ($\det 1$), phản xạ $H_\theta = 2uu^T - I$ ($\det -1$), co giãn, trượt ($\det 1$), chiếu $uu^T$ ($\det 0$).
- $\mathbb{R}^3$: quay quanh trục tọa độ là khối $2 \times 2$ cộng một số 1; chiếu và phản xạ qua mặt phẳng: $I - nn^T$, $I - 2nn^T$.
- Chiếu: $A^2 = A$; phản xạ: $A^2 = I$; quay và phản xạ giữ độ dài.
- Tọa độ thuần nhất biến tịnh tiến thành phép nhân ma trận.
</div>
