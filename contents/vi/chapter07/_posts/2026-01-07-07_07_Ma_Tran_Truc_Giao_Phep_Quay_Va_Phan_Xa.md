---
layout: post
title: "Ma trận trực giao, phép quay và phép phản xạ"
chapter: '07'
order: 7
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Ma trận trực giao QᵀQ = I bảo toàn độ dài và góc; phép quay có định thức 1, phép phản xạ Householder có định thức −1."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- nhận diện ma trận trực giao qua $Q^T Q = I$ và sử dụng $Q^{-1} = Q^T$;
- chứng minh ma trận trực giao bảo toàn tích vô hướng, độ dài và góc, đồng thời có định thức $\pm 1$;
- lập ma trận quay $R_\theta$ trong $\mathbb{R}^2$ và ma trận phản xạ Householder $H = I - 2uu^T$.

</div>

## 1. Bài toán mở đầu

Một camera trong trò chơi 3D xoay quanh nhân vật. Ở mỗi khung hình, tọa độ của mọi điểm được nhân với một ma trận quay. Sau hàng nghìn khung hình, nhân vật vẫn phải giữ nguyên kích thước và hình dạng ban đầu: không bị co lại, không bị kéo giãn hay méo mó.

**Câu hỏi:** Điều kiện đại số nào đảm bảo một ma trận vuông $Q$ hoàn toàn "không làm biến dạng" không gian, và hai phép biến đổi trực giao quan trọng nhất—phép quay và phép phản xạ—được xây dựng như thế nào?

## 2. Trực giác và Khám phá

Để một phép biến đổi tuyến tính $x \mapsto Qx$ không làm méo không gian, nó phải giữ nguyên mọi độ dài ($\lVert Qx \rVert = \lVert x \rVert$) và mọi góc giữa hai vector. Điều này xảy ra khi và chỉ khi các cột của $Q$ tạo thành một cơ sở **trực chuẩn** của $\mathbb{R}^n$—tức $Q^T Q = I$. Đặc biệt, nghịch đảo của $Q$ chính là chuyển vị $Q^T$, không cần khử Gauss!

Về mặt hình học, điều kiện $1 = \det(Q^T Q) = (\det Q)^2$ ép $\det Q = \pm 1$, chia ma trận trực giao thành hai họ:
- $\det Q = +1$ (bảo toàn hướng): đây là các **phép quay** (xoay quanh gốc trong $\mathbb{R}^2$, xoay quanh một trục trong $\mathbb{R}^3$).
- $\det Q = -1$ (đảo hướng): điển hình là **phép phản xạ Householder** $H = I - 2uu^T$, hoạt động như một chiếc gương soi qua siêu phẳng $u^\perp$, giữ nguyên thành phần nằm trên gương và đảo dấu thành phần vuông góc với gương.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter07/quay_phan_xa.html" title="Minh hoạ: phép quay và phản xạ Householder" description="Kéo x, u: độ dài và tích vô hướng giữ nguyên; nút Householder đưa x về (‖x‖, 0)." height="640px" %}

### Video ngắn: Ma trận trực giao, Phép quay & Phản xạ Householder

{% include reel.html src="la-0707-orthogonal-matrices-rotations-reflections.mp4" caption="Phép đẳng cự bảo toàn độ dài và góc, phân biệt phép quay (det = +1) với phép phản xạ (det = −1), gương Householder H = I − 2uuᵀ và tính ổn định số." %}

{% include living-textbook.html src="living_textbook_orthogonal.mp4" caption="Video Living Textbook: Ma trận trực giao Q^T Q = I — phép biến đổi cứng bảo toàn độ dài và góc." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận trực giao).** Ma trận vuông $Q$ cỡ $n \times n$ là *ma trận trực giao* nếu $Q^T Q = I$, tức các cột của $Q$ là một cơ sở trực chuẩn của $\mathbb{R}^n$.
</div>

Chú ý tên gọi: ma trận *trực giao* có các cột *trực chuẩn*. Vì $Q$ vuông, $Q^T Q = I$ kéo theo $Q^{-1} = Q^T$, nên cũng có $Q Q^T = I$: các *hàng* của $Q$ cũng trực chuẩn.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với ma trận vuông $Q$, các điều sau tương đương:

1. $Q$ trực giao;
2. $\langle Qx, Qy \rangle = \langle x, y \rangle$ với mọi $x, y$ (bảo toàn tích vô hướng);
3. $\lVert Qx \rVert = \lVert x \rVert$ với mọi $x$ (bảo toàn độ dài).

Khi đó $Q$ bảo toàn cả góc và khoảng cách, và $\det Q = \pm 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1)⇒(2): $(Qx)^T(Qy) = x^T Q^T Q y = x^T y$. (2)⇒(3): lấy $y = x$. (3)⇒(1): theo Bài 07-01, tích vô hướng khôi phục được từ chuẩn qua đồng nhất thức phân cực $\langle u, v \rangle = \tfrac14(\lVert u + v \rVert^2 - \lVert u - v \rVert^2)$, nên bảo toàn chuẩn kéo theo bảo toàn tích vô hướng; áp dụng cho $x = e_i$, $y = e_j$ được $q_i^T q_j = \delta_{ij}$, tức $Q^TQ = I$. Góc và khoảng cách được định nghĩa qua tích vô hướng và chuẩn nên được bảo toàn. Cuối cùng $1 = \det(Q^TQ) = (\det Q)^2$, suy ra $\det Q = \pm 1$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Tích của hai ma trận trực giao là ma trận trực giao; nghịch đảo của ma trận trực giao là ma trận trực giao.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $(Q_1Q_2)^T(Q_1Q_2) = Q_2^T Q_1^T Q_1 Q_2 = Q_2^T Q_2 = I$, và $(Q^{-1})^T Q^{-1} = (Q^T)^T Q^T = QQ^T = I$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phép phản xạ Householder).** Cho $u \in \mathbb{R}^n$ là vector đơn vị ($\lVert u \rVert = 1$). Ma trận

$$
H = I - 2uu^T
$$

là phép *phản xạ Householder* qua siêu phẳng $u^\perp$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** $H = I - 2uu^T$ đối xứng, trực giao, $H^2 = I$, $Hu = -u$, $Hx = x$ với mọi $x \perp u$, và $\det H = -1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $H^T = I - 2(uu^T)^T = H$. $H^2 = I - 4uu^T + 4u(u^Tu)u^T = I$ vì $u^Tu = 1$; đối xứng và $H^2 = I$ cho $H^TH = I$. $Hu = u - 2u(u^Tu) = -u$, và nếu $u^Tx = 0$ thì $Hx = x$. Trong một cơ sở gồm $u$ và $n - 1$ vector của $u^\perp$, $H$ có ma trận chéo với các phần tử $-1, 1, \dots, 1$, nên $\det H = -1$.
</div>

Ý nghĩa hình học: phân rã $x = (x - \operatorname{proj}_u x) + \operatorname{proj}_u x$, và $H$ giữ nguyên phần thứ nhất, đảo dấu phần thứ hai—đúng như "soi gương" qua mặt phẳng vuông góc với $u$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (phép quay trong $\mathbb{R}^2$).** Ma trận quay góc $\theta$ là

$$
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.
$$

Hai cột có độ dài $1$ và vuông góc, nên $R_\theta$ trực giao, $\det R_\theta = \cos^2\theta + \sin^2\theta = 1$, và $R_\theta^{-1} = R_\theta^T = R_{-\theta}$: quay ngược lại góc $\theta$. Ta có $R_\alpha R_\beta = R_{\alpha + \beta}$, khớp với phép nhân số phức (Bài 00-02). Mọi ma trận trực giao $2 \times 2$ có định thức $1$ là một phép quay $R_\theta$; trong $\mathbb{R}^3$, mọi ma trận trực giao có định thức $1$ là phép quay quanh một trục (định lý Euler, Chương 09).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (đưa một vector về trục bằng Householder).** Tìm phép phản xạ biến $x = (3, 4)$ thành $(5, 0)$ (cùng độ dài $5$). Phép phản xạ biến $x$ thành $y$ khi $u$ cùng hướng với $w = x - y = (-2, 4)$. Với $w^Tw = 20$:

$$
H = I - \frac{2ww^T}{w^Tw} = I - \frac{1}{10}\begin{bmatrix} 4 & -8 \\ -8 & 16 \end{bmatrix} = \begin{bmatrix} 3/5 & 4/5 \\ 4/5 & -3/5 \end{bmatrix}.
$$

Kiểm tra: $Hx = (\tfrac{9 + 16}{5}, \tfrac{12 - 12}{5}) = (5, 0)$, và $\det H = -\tfrac{9}{25} - \tfrac{16}{25} = -1$. Đây chính là ý tưởng của *phân rã QR bằng Householder*: dùng một phép phản xạ đưa cột thứ nhất của $A$ về $(r_{11}, 0, \dots, 0)$, rồi lặp lại với ma trận con.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (ma trận hoán vị).** Ma trận hoán vị $P$ (mỗi hàng, mỗi cột có đúng một số $1$) là ma trận trực giao: các cột là các vector $e_i$ theo thứ tự khác. Ví dụ $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ là phản xạ qua đường $y = x$, với định thức $-1$.
</div>

## 5. Ứng dụng

Nếu $x$ có sai số $\delta x$ thì $Q(x + \delta x) = Qx + Q\,\delta x$ và $\lVert Q\,\delta x \rVert = \lVert \delta x \rVert$: nhân với ma trận trực giao không bao giờ làm sai số lớn lên. Ngược lại, nhân với một ma trận bất kỳ có thể khuếch đại sai số theo số điều kiện của nó (Chương 11). Vì vậy các thuật toán số hiện đại (phân rã QR bằng Householder trong `numpy.linalg.qr`, thuật toán QR tìm trị riêng, SVD) đều được xây từ các phép quay và phản xạ. Trong đồ hoạ máy tính và robot (Chương 12), ma trận quay được tái trực chuẩn hóa định kỳ để chống tích luỹ sai số qua hàng nghìn khung hình, đúng như camera ở bài toán mở đầu.

## 6. Bài tập và mở rộng

**Tầng 1 (Nhận biết).** Cho $Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Kiểm tra $Q$ có trực giao không, tìm $Q^{-1}$ và $\det Q$, rồi cho biết $Q$ là phép quay hay phép phản xạ.

<details markdown="1">
<summary>Đáp án</summary>

$Q^T Q = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = I_2$, nên $Q$ trực giao và $Q^{-1} = Q^T = Q$. Ta có $\det Q = -\frac{1}{2} - \frac{1}{2} = -1$, vậy $Q$ là một phép phản xạ (qua đường thẳng tạo với trục $Ox$ góc $22{,}5^\circ$).

</details>

**Tầng 2 (Kỹ năng cơ bản).** Lập ma trận quay $R_{\pi/3}$ trong $\mathbb{R}^2$ (quay ngược chiều kim đồng hồ góc $60^\circ$) và tìm ảnh của điểm $x = (2, 0)$. Sau đó viết ma trận phản xạ Householder $H$ qua đường thẳng $x_2 = 2x_1$ trong $\mathbb{R}^2$.

<details markdown="1">
<summary>Đáp án</summary>

$R_{\pi/3} = \begin{bmatrix} 1/2 & -\sqrt{3}/2 \\ \sqrt{3}/2 & 1/2 \end{bmatrix}$, ảnh của $(2, 0)$ là $(1, \sqrt{3})$.
Đường thẳng $x_2 = 2x_1$ có vector pháp tuyến $w = (-2, 1)$ (vuông góc với đường thẳng, nên đây là gương $w^\perp$). Với $w^T w = 5$: $H = I - \frac{2}{5}\begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$.

</details>

**Tầng 3 (Vận dụng).** Dùng một phép phản xạ Householder $H = I - 2\frac{ww^T}{w^T w}$ để đưa vector $x = (2, -1, 2)^T$ về vector $(3, 0, 0)^T$ (cùng độ dài $3$). Kiểm tra $Hx = (3, 0, 0)^T$.

<details markdown="1">
<summary>Đáp án</summary>

Chọn $w = x - (3, 0, 0)^T = (-1, -1, 2)^T$, có $w^T w = 1 + 1 + 4 = 6$. Khi đó

$$
H = I - \frac{1}{3}\begin{bmatrix} 1 & 1 & -2 \\ 1 & 1 & -2 \\ -2 & -2 & 4 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 & -1 & 2 \\ -1 & 2 & 2 \\ 2 & 2 & -1 \end{bmatrix}.
$$

Kiểm tra: $Hx = \frac{1}{3}(4 + 1 + 4,\ -2 - 2 + 4,\ 4 - 2 - 2)^T = (3, 0, 0)^T$.

</details>

**Tầng 4 (Chứng minh).** Chứng minh rằng nếu $Q$ là ma trận trực giao và $P$ là ma trận chiếu vuông góc lên không gian con $W \subseteq \mathbb{R}^n$, thì $Q P Q^T$ là ma trận chiếu vuông góc lên không gian con $Q(W) = \{Qw : w \in W\}$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $P' = Q P Q^T$. Ta có $(P')^T = Q P^T Q^T = Q P Q^T = P'$ (đối xứng) và $(P')^2 = Q P Q^T Q P Q^T = Q P^2 Q^T = Q P Q^T = P'$, nên $P'$ là ma trận chiếu vuông góc. Với mọi $x \in \mathbb{R}^n$, $P' x = Q(P(Q^T x)) \in Q(W)$ vì $P(Q^T x) \in W$. Ngược lại, với mọi $y = Qw \in Q(W)$, $P' y = Q P Q^T Q w = Q P w = Q w = y$. Do đó ảnh của $P'$ chính là $Q(W)$.

</details>

**Tầng 5 (Thử thách / Mở rộng).** Cho một ma trận trực giao $Q$ cỡ $3 \times 3$ với $\det Q = 1$. Hãy chứng minh $Q$ luôn có ít nhất một trị riêng bằng $1$ (bằng cách xét $\det(Q - I) = \det(Q - Q Q^T) = \det Q \det(I - Q^T) = -\det(Q - I)$). Kết quả này giải thích vì sao mọi phép quay trong không gian 3D đều có một trục quay cố định (Định lý quay Euler).

**Luyện tập thêm.**

**Bài tập 1.** Ma trận nào sau đây trực giao? $A = \tfrac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$A$ trực giao: các cột là $\tfrac13(1,2,2)$, $\tfrac13(2,1,-2)$, $\tfrac13(2,-2,1)$, đôi một vuông góc (Bài tập 1, Bài 07-03) và có độ dài $1$. $B$ không trực giao: các cột vuông góc nhưng có độ dài $\sqrt{2}$; $\tfrac{1}{\sqrt{2}}B$ là ma trận quay góc $-45^\circ$.

</details>

**Bài tập 2.** Tìm phép phản xạ Householder biến $x = (1, 2, 2)$ thành $(3, 0, 0)$.

<details>
<summary>Đáp án</summary>

$w = x - (3,0,0) = (-2, 2, 2)$, $w^Tw = 12$, $H = I - \tfrac{1}{6}ww^T = \tfrac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$. Kiểm tra: $Hx = \tfrac13(1 + 4 + 4,\ 2 + 2 - 4,\ 2 - 4 + 2) = (3, 0, 0)$.

</details>

**Bài tập 3.** Chứng minh: nếu $\lambda$ là trị riêng thực của ma trận trực giao $Q$ thì $\lambda = \pm 1$.

<details>
<summary>Đáp án</summary>

Nếu $Qx = \lambda x$ với $x \ne 0$ thì $\lVert x \rVert = \lVert Qx \rVert = \lvert \lambda \rvert \lVert x \rVert$, nên $\lvert \lambda \rvert = 1$.

</details>

**Bài tập 4.** Chứng minh tích của hai phép phản xạ trong $\mathbb{R}^2$ là một phép quay.

<details>
<summary>Đáp án</summary>

Tích của hai ma trận trực giao là trực giao (Định lý 2), và định thức bằng $(-1)(-1) = 1$. Một ma trận trực giao $2 \times 2$ có định thức $1$ là một phép quay. (Hình học: phản xạ qua hai đường thẳng cách nhau góc $\alpha$ là quay góc $2\alpha$.)

</details>

**Bài tập 5 (nâng cao).** Chứng minh mọi ma trận trực giao $2 \times 2$ có dạng $R_\theta$ hoặc $\begin{bmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Cột thứ nhất là vector đơn vị nên có dạng $(\cos\theta, \sin\theta)$. Cột thứ hai là vector đơn vị vuông góc với nó, nên là $(-\sin\theta, \cos\theta)$ hoặc $(\sin\theta, -\cos\theta)$. Trường hợp thứ nhất là $R_\theta$ (định thức $1$), trường hợp thứ hai là phản xạ qua đường thẳng góc $\theta/2$ (định thức $-1$).

</details>

### Bài tập tổng hợp Chương 7 (10 bài)

1. Kiểm chứng bất đẳng thức Cauchy–Schwarz cho $u = (1, 2, -2)$ và $v = (3, 0, 4)$.
2. Tìm hình chiếu vuông góc của $b = (3, 4)$ lên đường thẳng sinh bởi $a = (1, 2)$.
3. Tìm phần bù trực giao $W^\perp$ của $W = \operatorname{span}\{(1, 1, 1)\}$ trong $\mathbb{R}^3$.
4. Trực chuẩn hóa Gram–Schmidt cho cơ sở $\{(1, 1, 0), (1, 0, 1)\}$.
5. Tìm phân rã $A = QR$ của $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \\ 0 & 0 \end{pmatrix}$? (Thử với $A = \begin{pmatrix} 3 & 1 \\ 4 & 2 \end{pmatrix}$.)
6. Kiểm tra $Q = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ có phải ma trận trực giao không và tìm $Q^{-1}$.
7. Chứng minh mọi ma trận trực giao $Q$ đều bảo toàn độ dài: $\lVert Qx\rVert = \lVert x\rVert$.
8. Tìm ma trận phản xạ Householder $H = I - 2\dfrac{uu^T}{u^T u}$ đối xứng qua đường thẳng $x + y = 0$ trong $\mathbb{R}^2$.
9. Trong không gian $\mathcal{P}_1$ với tích vô hướng $\langle f, g\rangle = \int_0^1 f(x)g(x)\,dx$, trực giao hóa $\{1, x\}$.
10. Chứng minh nếu $Q$ trực giao thì $\det(Q) = \pm 1$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 7)</summary>

1. $\lvert u\cdot v\rvert = 5 \le \lVert u\rVert \lVert v\rVert = 3\cdot 5 = 15$.
2. $\dfrac{3+8}{5}(1, 2) = \left(\tfrac{11}{5}, \tfrac{22}{5}\right)$.
3. Mặt phẳng $x + y + z = 0$, $\dim W^\perp = 2$.
4. $q_1 = \tfrac{1}{\sqrt{2}}(1, 1, 0)$, $q_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$.
5. $Q = \begin{pmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{pmatrix}$, $R = \begin{pmatrix} 5 & 11/5 \\ 0 & 2/5 \end{pmatrix}$.
6. $Q^T Q = I_2 \implies Q^{-1} = Q^T$.
7. $\lVert Qx\rVert^2 = x^T Q^T Q x = x^T x = \lVert x\rVert^2$.
8. $u = (1, 1)^T \implies H = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$.
9. $\{1, x - \tfrac{1}{2}\}$.
10. $1 = \det(I) = \det(Q^T Q) = (\det Q)^2 \implies \det Q = \pm 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $Q$ trực giao khi $Q^TQ = I$ (cột trực chuẩn); khi đó $Q^{-1} = Q^T$ và các hàng cũng trực chuẩn.
- Ma trận trực giao bảo toàn tích vô hướng, độ dài, góc; $\det Q = \pm 1$; tích và nghịch đảo của ma trận trực giao vẫn trực giao.
- Phép quay $R_\theta$ có định thức $1$; phản xạ Householder $H = I - 2uu^T$ đối xứng, $H^2 = I$, định thức $-1$.
- Phản xạ Householder đưa một vector về trục tọa độ, là nền tảng của phân rã QR ổn định.
</div>
