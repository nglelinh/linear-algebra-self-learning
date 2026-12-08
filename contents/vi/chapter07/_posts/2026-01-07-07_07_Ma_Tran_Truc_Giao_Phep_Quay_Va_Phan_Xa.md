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

- nhận ra ma trận trực giao qua $Q^T Q = I$ và dùng $Q^{-1} = Q^T$;
- chứng minh ma trận trực giao bảo toàn tích vô hướng, độ dài và góc, và có định thức $\pm 1$;
- lập ma trận quay trong $\mathbb{R}^2$ và ma trận phản xạ Householder $H = I - 2uu^T$.

</div>

## Ví dụ mở đầu

Một camera trong trò chơi 3D xoay quanh nhân vật. Mỗi khung hình, toạ độ của mọi điểm được nhân với một ma trận quay. Sau hàng nghìn khung hình, nhân vật vẫn phải giữ đúng kích thước và hình dạng: không được co lại, không được méo. Điều kiện để một ma trận "không làm méo" là gì? Câu trả lời: các cột của nó phải trực chuẩn. Ma trận như vậy gọi là ma trận trực giao, và nghịch đảo của nó chỉ là chuyển vị, không cần khử Gauss.

## Định nghĩa và tính chất

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận trực giao).** Ma trận vuông $Q$ cỡ $n \times n$ là *ma trận trực giao* nếu $Q^T Q = I$, tức các cột của $Q$ là một cơ sở trực chuẩn của $\mathbb{R}^n$.
</div>

Chú ý tên gọi: ma trận *trực giao* có các cột *trực chuẩn*. Vì $Q$ vuông, $Q^TQ = I$ kéo theo $Q^{-1} = Q^T$, nên cũng có $QQ^T = I$: các *hàng* của $Q$ cũng trực chuẩn.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với ma trận vuông $Q$, các điều sau tương đương:

1. $Q$ trực giao;
2. $\langle Qx, Qy \rangle = \langle x, y \rangle$ với mọi $x, y$ (bảo toàn tích vô hướng);
3. $\lVert Qx \rVert = \lVert x \rVert$ với mọi $x$ (bảo toàn độ dài).

Khi đó $Q$ bảo toàn cả góc và khoảng cách, và $\det Q = \pm 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1)⇒(2): $(Qx)^T(Qy) = x^T Q^T Q y = x^T y$. (2)⇒(3): lấy $y = x$. (3)⇒(1): theo Bài 07-01, tích vô hướng khôi phục được từ chuẩn qua $\langle u, v \rangle = \tfrac14(\lVert u + v \rVert^2 - \lVert u - v \rVert^2)$, nên bảo toàn chuẩn kéo theo bảo toàn tích vô hướng; áp dụng cho $x = e_i$, $y = e_j$ được $q_i^T q_j = \delta_{ij}$, tức $Q^TQ = I$. Góc và khoảng cách được định nghĩa qua tích vô hướng và chuẩn nên được bảo toàn. Cuối cùng $1 = \det(Q^TQ) = (\det Q)^2$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Tích của hai ma trận trực giao là ma trận trực giao; nghịch đảo của ma trận trực giao là ma trận trực giao.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $(Q_1Q_2)^T(Q_1Q_2) = Q_2^T Q_1^T Q_1 Q_2 = Q_2^T Q_2 = I$, và $(Q^{-1})^T Q^{-1} = (Q^T)^T Q^T = QQ^T = I$.
</div>

## Phép quay

<div class="textbook-example" markdown="1">
**Ví dụ 1 (phép quay trong $\mathbb{R}^2$).** Ma trận quay góc $\theta$ là

$$
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.
$$

Hai cột có độ dài $1$ và vuông góc, nên $R_\theta$ trực giao, $\det R_\theta = \cos^2\theta + \sin^2\theta = 1$, và $R_\theta^{-1} = R_\theta^T = R_{-\theta}$: quay ngược lại góc $\theta$. Ta có $R_\alpha R_\beta = R_{\alpha + \beta}$, khớp với phép nhân số phức (Bài 00-02).
</div>

Mọi ma trận trực giao $2 \times 2$ có định thức $1$ là một phép quay $R_\theta$. Trong $\mathbb{R}^3$, mọi ma trận trực giao có định thức $1$ là phép quay quanh một trục (định lý Euler, chứng minh ở Chương 09 bằng trị riêng $1$). Các ma trận trực giao có định thức $1$ gọi là *phép quay*, có định thức $-1$ thì chứa một phép phản xạ.

## Phép phản xạ Householder

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phép phản xạ Householder).** Cho $u \in \mathbb{R}^n$ là vectơ đơn vị. Ma trận

$$
H = I - 2uu^T
$$

là phép *phản xạ* qua siêu phẳng $u^\perp$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** $H = I - 2uu^T$ đối xứng, trực giao, $H^2 = I$, $Hu = -u$, $Hx = x$ với mọi $x \perp u$, và $\det H = -1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $H^T = I - 2(uu^T)^T = H$. $H^2 = I - 4uu^T + 4u(u^Tu)u^T = I$ vì $u^Tu = 1$; đối xứng và $H^2 = I$ cho $H^TH = I$. $Hu = u - 2u(u^Tu) = -u$, và nếu $u^Tx = 0$ thì $Hx = x$. Trong một cơ sở gồm $u$ và $n - 1$ vectơ của $u^\perp$, $H$ có ma trận chéo với các phần tử $-1, 1, \dots, 1$, nên $\det H = -1$.
</div>

Ý nghĩa: $x = (x - \operatorname{proj}_u x) + \operatorname{proj}_u x$, và $H$ giữ phần thứ nhất, đảo dấu phần thứ hai. Đây là "soi gương" qua mặt phẳng vuông góc với $u$.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (đưa một vectơ về trục).** Tìm phép phản xạ biến $x = (3, 4)$ thành $(5, 0)$ (cùng độ dài $5$). Phép phản xạ biến $x$ thành $y$ khi $u$ cùng hướng với $x - y = (-2, 4)$. Với $w = (-2, 4)$, $w^Tw = 20$:

$$
H = I - \frac{2ww^T}{w^Tw} = I - \frac{1}{10}\begin{bmatrix} 4 & -8 \\ -8 & 16 \end{bmatrix} = \begin{bmatrix} 3/5 & 4/5 \\ 4/5 & -3/5 \end{bmatrix}.
$$

Kiểm tra: $Hx = (\tfrac{9 + 16}{5}, \tfrac{12 - 12}{5}) = (5, 0)$, và $\det H = -\tfrac{9}{25} - \tfrac{16}{25} = -1$.
</div>

Ví dụ 2 là ý tưởng của *phân rã QR bằng Householder*: dùng một phép phản xạ đưa cột thứ nhất của $A$ về dạng $(r_{11}, 0, \dots, 0)$, rồi lặp lại với ma trận con. Tích các phép phản xạ là $Q^T$. Vì chỉ nhân với ma trận trực giao, phương pháp này không khuếch đại sai số; đó là lý do `numpy.linalg.qr` giữ được trực giao tốt hơn Gram–Schmidt (Bài 07-05).

<div class="textbook-example" markdown="1">
**Ví dụ 3 (ma trận hoán vị).** Ma trận hoán vị $P$ (mỗi hàng, mỗi cột có đúng một số $1$) là ma trận trực giao: các cột là các vectơ $e_i$ theo thứ tự khác. Ví dụ $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ là phản xạ qua đường $y = x$, với định thức $-1$.
</div>

## Ứng dụng: vì sao các thuật toán số thích ma trận trực giao

Nếu $x$ có sai số $\delta x$ thì $Q(x + \delta x) = Qx + Q\,\delta x$ và $\lVert Q\,\delta x \rVert = \lVert \delta x \rVert$: nhân với ma trận trực giao không làm sai số lớn lên. Ngược lại, nhân với một ma trận bất kỳ có thể khuếch đại sai số theo số điều kiện của nó (Chương 11). Vì vậy các thuật toán hiện đại (QR bằng Householder, thuật toán QR tìm trị riêng, SVD) đều được xây từ các phép quay và phản xạ. Trong đồ hoạ và robot (Chương 12), ma trận quay được tái trực chuẩn hoá định kỳ để chống tích luỹ sai số qua hàng nghìn phép nhân, đúng như camera ở ví dụ mở đầu.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter07/quay_phan_xa.html" title="Minh hoạ: phép quay và phản xạ Householder" description="Kéo x, u: độ dài và tích vô hướng giữ nguyên; nút Householder đưa x về (‖x‖, 0)." height="640px" %}

## Bài tập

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

Cột thứ nhất là vectơ đơn vị nên có dạng $(\cos\theta, \sin\theta)$. Cột thứ hai là vectơ đơn vị vuông góc với nó, nên là $(-\sin\theta, \cos\theta)$ hoặc $(\sin\theta, -\cos\theta)$. Trường hợp thứ nhất là $R_\theta$ (định thức $1$), trường hợp thứ hai là phản xạ qua đường thẳng góc $\theta/2$ (định thức $-1$).

</details>

## Bài tập tổng hợp Chương 7 (10 bài)

1. Kiểm chứng bất đẳng thức Cauchy–Schwarz cho $u = (1, 2, -2)$ và $v = (3, 0, 4)$.
2. Tìm hình chiếu vuông góc của $b = (3, 4)$ lên đường thẳng sinh bởi $a = (1, 2)$.
3. Tìm phần bù trực giao $W^\perp$ của $W = \text{span}\{(1, 1, 1)\}$ trong $\mathbb{R}^3$.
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
- Householder đưa một vectơ về trục toạ độ, là nền của phân rã QR ổn định.
</div>
