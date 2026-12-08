---
layout: post
title: "Trị riêng phức và ma trận quay"
chapter: '09'
order: 5
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Ma trận thực có thể có cặp trị riêng phức liên hợp a ± bi; mỗi cặp ứng với một phép quay kèm co giãn trong một mặt phẳng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tìm trị riêng và vectơ riêng phức của ma trận thực $2 \times 2$;
- giải thích vì sao trị riêng phức của ma trận thực đi thành cặp liên hợp;
- viết $A = PCP^{-1}$ với $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ là ma trận quay–co giãn, và đọc góc quay, hệ số co giãn.

</div>

## Ví dụ mở đầu

Ma trận $A = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ biến $e_1$ thành $(1, 1)$ và $e_2$ thành $(-1, 1)$: mọi vectơ quay $45^\circ$ và dài thêm $\sqrt{2}$ lần. Không có hướng thực nào được giữ nguyên, và quả thật $p_A(\lambda) = \lambda^2 - 2\lambda + 2$ có biệt thức $4 - 8 < 0$. Nhưng trong $\mathbb{C}$, $\lambda = 1 \pm i = \sqrt{2}\, e^{\pm i\pi/4}$: môđun $\sqrt{2}$ đúng là hệ số co giãn, argument $\pi/4$ đúng là góc quay. Trị riêng phức không phải "nghiệm vô nghĩa"; chúng mã hoá phép quay.

## Trị riêng phức của ma trận thực

Mọi định nghĩa và định lý của Bài 09-01 đến 09-04 giữ nguyên khi cho phép số và vectơ phức: $\lambda \in \mathbb{C}$ là trị riêng nếu $Av = \lambda v$ với $v \in \mathbb{C}^n$, $v \ne 0$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $A$ là ma trận thực và $Av = \lambda v$ với $\lambda \in \mathbb{C}$, $v \in \mathbb{C}^n$, thì $A\bar{v} = \bar{\lambda}\bar{v}$. Vậy trị riêng không thực của ma trận thực đi thành cặp liên hợp $\lambda$, $\bar\lambda$, với vectơ riêng liên hợp.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lấy liên hợp từng phần tử hai vế của $Av = \lambda v$. Vì $A$ thực, $\bar{A} = A$, nên $A\bar{v} = \bar{\lambda}\bar{v}$.
</div>

Với ma trận $2 \times 2$ thực, $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$ có nghiệm phức khi và chỉ khi $(\operatorname{tr} A)^2 < 4\det A$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $A = \begin{bmatrix} 1 & -2 \\ 1 & 3 \end{bmatrix}$: $\operatorname{tr} A = 4$, $\det A = 5$, $p_A(\lambda) = \lambda^2 - 4\lambda + 5$, nên $\lambda = 2 \pm i$. Với $\lambda = 2 - i$:

$$
A - (2 - i)I = \begin{bmatrix} -1 + i & -2 \\ 1 & 1 + i \end{bmatrix}.
$$

Hàng hai cho $v_1 + (1 + i)v_2 = 0$; chọn $v_2 = 1$ được $v = (-1 - i, 1)$. Kiểm tra hàng một: $(-1 + i)(-1 - i) - 2 = (1 + 1) - 2 = 0$. Vectơ riêng của $2 + i$ là $\bar{v} = (-1 + i, 1)$.
</div>

## Dạng thực: quay và co giãn

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Cho $A$ là ma trận thực $2 \times 2$ có trị riêng $\lambda = a - bi$ với $b \ne 0$ và vectơ riêng $v \in \mathbb{C}^2$. Đặt $P = \begin{bmatrix} \operatorname{Re} v & \operatorname{Im} v \end{bmatrix}$ (ma trận thực). Khi đó $P$ khả nghịch và

$$
A = PCP^{-1}, \qquad C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},
$$

với $r = \lvert\lambda\rvert = \sqrt{a^2 + b^2}$ và $\varphi$ là argument của $a + bi$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Viết $v = x + iy$ với $x, y$ thực. Tách phần thực và phần ảo của $A(x + iy) = (a - bi)(x + iy) = (ax + by) + i(-bx + ay)$: $Ax = ax + by$ và $Ay = -bx + ay$. Đây chính là $AP = PC$ đọc theo cột. Nếu $x$, $y$ phụ thuộc tuyến tính thì $v$ là bội phức của một vectơ thực, và $\lambda$ sẽ thực; vậy $P$ khả nghịch.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tiếp Ví dụ 1: $\lambda = 2 - i$ ($a = 2$, $b = 1$), $v = (-1 - i, 1)$, nên $\operatorname{Re} v = (-1, 1)$, $\operatorname{Im} v = (-1, 0)$ và

$$
P = \begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} = \sqrt{5}\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},\ \varphi = \arctan\tfrac{1}{2} \approx 26{,}6^\circ.
$$

Trong hệ toạ độ cho bởi các cột của $P$, $A$ là phép quay $26{,}6^\circ$ kèm co giãn $\sqrt{5}$ lần. Trong toạ độ chuẩn, các điểm $A^k x$ chạy trên một đường xoắn ốc dạng elip đi ra xa gốc.
</div>

Liên hệ Bài 00-02: ma trận $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ chính là phép nhân với số phức $a + bi$ trên mặt phẳng.

## Hành vi dài hạn

Với $x_{k+1} = Ax_k$ và trị riêng $a \pm bi$, $r = \sqrt{a^2 + b^2}$:

- $r < 1$: các điểm xoắn ốc vào gốc;
- $r = 1$: các điểm chạy trên một elip (quay thuần tuý trong hệ toạ độ $P$);
- $r > 1$: các điểm xoắn ốc ra xa.

Trị riêng phức cho biết hệ *dao động*; môđun của chúng cho biết dao động tắt dần hay tăng dần.

## Ứng dụng: chu kỳ thú mồi – kẻ săn mồi

Mô hình tuyến tính hoá quanh điểm cân bằng của số lượng thỏ và cáo thường có ma trận với trị riêng phức. Số lượng hai loài khi đó dao động lệch pha: thỏ nhiều thì cáo tăng, cáo nhiều thì thỏ giảm. Góc $\varphi$ cho biết mỗi năm hệ đi được bao nhiêu phần của một chu kỳ (chu kỳ khoảng $2\pi/\varphi$ năm), và $r$ cho biết dao động tắt dần về cân bằng hay ngày càng mạnh. Các chu kỳ khoảng 10 năm của linh miêu và thỏ rừng ở Canada là ví dụ nổi tiếng.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=rot" title="Minh hoạ: ma trận quay không có hướng riêng thực" description="Cho x quay một vòng: Ax không bao giờ cùng phương với x; trị riêng là số phức." height="660px" %}

## Bài tập

**Bài tập 1.** Tìm trị riêng và vectơ riêng phức của $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$p(\lambda) = \lambda^2 + 1$, $\lambda = \pm i$. Với $\lambda = i$: $(A - iI)v = 0$ cho $-iv_1 - v_2 = 0$, nên $v = (i, 1)$; với $\lambda = -i$: $v = (-i, 1)$.

</details>

**Bài tập 2.** Tìm trị riêng của $A = \begin{bmatrix} 3 & -5 \\ 1 & -1 \end{bmatrix}$ và hệ số co giãn, góc quay tương ứng.

<details>
<summary>Đáp án</summary>

$\operatorname{tr} A = 2$, $\det A = -3 + 5 = 2$, $\lambda^2 - 2\lambda + 2 = 0$, $\lambda = 1 \pm i$. Hệ số co giãn $r = \sqrt{2}$, góc $\varphi = 45^\circ$ (trong hệ toạ độ $P$ thích hợp).

</details>

**Bài tập 3.** Chứng minh ma trận quay $R_\theta$ có trị riêng $e^{\pm i\theta}$.

<details>
<summary>Đáp án</summary>

$\operatorname{tr} R_\theta = 2\cos\theta$, $\det R_\theta = 1$, nên $\lambda^2 - 2\cos\theta\,\lambda + 1 = 0$ cho $\lambda = \cos\theta \pm i\sin\theta = e^{\pm i\theta}$.

</details>

**Bài tập 4.** Chứng minh: ma trận thực cỡ $3 \times 3$ luôn có ít nhất một trị riêng thực. Áp dụng cho phép quay trong $\mathbb{R}^3$.

<details>
<summary>Đáp án</summary>

$p_A$ là đa thức thực bậc 3, có ít nhất một nghiệm thực (đa thức bậc lẻ đổi dấu). Với phép quay $Q$ trong $\mathbb{R}^3$ ($\det Q = 1$), các trị riêng có môđun $1$; nếu hai trị riêng là cặp phức $e^{\pm i\theta}$ thì trị riêng thực còn lại bằng $\det Q / 1 = 1$, và vectơ riêng của nó là trục quay (định lý Euler, Bài 07-07).

</details>

**Bài tập 5.** Tìm các trị riêng phức và vectơ riêng tương ứng của $A = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$. Xác định hệ số co giãn và góc quay.

<details markdown="1">
<summary>Đáp án</summary>

$p_A(\lambda) = (1 - \lambda)^2 + 4 = 0 \implies \lambda = 1 \pm 2i$.
- $\lambda = 1 + 2i$: $(A - (1+2i)I)v = 0 \implies -2iv_1 - 2v_2 = 0$, chọn $v = (i, 1)$.
- $\lambda = 1 - 2i$: $\bar{v} = (-i, 1)$.
Hệ số co giãn $r = \sqrt{1^2 + 2^2} = \sqrt{5}$, góc quay $\varphi = \arctan 2 \approx 63{,}4^\circ$.

</details>

**Bài tập 6.** Phân tích ma trận $A = \begin{bmatrix} 1 & -1 \\ 2 & 3 \end{bmatrix}$ về dạng $A = PCP^{-1}$ với $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} A = 4$, $\det A = 5$, nên $\lambda^2 - 4\lambda + 5 = 0 \implies \lambda = 2 \pm i$. Với $\lambda = 2 - i$: $(A - (2-i)I)v = \begin{bmatrix} -1+i & -1 \\ 2 & 1+i \end{bmatrix} v = 0$, chọn $v = (1, -1+i) = (1, -1) + i(0, 1)$. Đặt $P = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix}$, khi đó $P^{-1}AP = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$.

</details>

**Bài tập 7.** Cho $A = \begin{bmatrix} 0{,}5 & -0{,}5 \\ 0{,}5 & 0{,}5 \end{bmatrix}$. Tìm trị riêng và mô tả quỹ đạo dài hạn của $x_k = A^k x_0$ khi $k \to \infty$ với $x_0 \ne 0$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \frac{1}{\sqrt{2}} R_{45^\circ}$, có trị riêng $\lambda = 0{,}5 \pm 0{,}5i$, môđun $\lvert\lambda\rvert = \frac{1}{\sqrt{2}} < 1$ và góc $\varphi = 45^\circ$. Ở mỗi bước, $x_k$ quay $45^\circ$ ngược chiều kim đồng hồ và co ngắn còn $1/\sqrt{2}$ lần, nên quỹ đạo xoắn ốc hội tụ về gốc toạ độ $(0, 0)$.

</details>

**Bài tập 8.** Tìm tất cả giá trị thực của $c$ sao cho $A = \begin{bmatrix} 2 & c \\ 1 & 4 \end{bmatrix}$ có cặp trị riêng phức (không thực).

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} A = 6$, $\det A = 8 - c$. Điều kiện để $p_A(\lambda) = \lambda^2 - 6\lambda + (8 - c)$ có nghiệm không thực là $(\operatorname{tr} A)^2 - 4\det A < 0 \iff 36 - 4(8 - c) < 0 \iff 4 + 4c < 0 \iff c < -1$.

</details>

**Bài tập 9.** Chứng minh rằng nếu $v \in \mathbb{C}^n$ là vectơ riêng của ma trận thực $A$ ứng với trị riêng không thực $\lambda = a + bi$ ($b \ne 0$), thì hai vectơ thực $\operatorname{Re} v$ và $\operatorname{Im} v$ độc lập tuyến tính trong $\mathbb{R}^n$.

<details markdown="1">
<summary>Đáp án</summary>

Giả sử $\operatorname{Re} v$ và $\operatorname{Im} v$ phụ thuộc tuyến tính thực, tức tồn tại $c_1, c_2 \in \mathbb{R}$ không đồng thời bằng $0$ sao cho $c_1 \operatorname{Re} v + c_2 \operatorname{Im} v = 0$. Khi đó tồn tại $z \in \mathbb{C} \setminus \{0\}$ sao cho $zv \in \mathbb{R}^n$ (chẳng hạn nếu $\operatorname{Im} v = t\operatorname{Re} v$ thì $v = (1+it)\operatorname{Re} v$, suy ra $(1+it)^{-1}v \in \mathbb{R}^n$). Đặt $w = zv \in \mathbb{R}^n \setminus \{0\}$, ta vẫn có $Aw = \lambda w$. Vì $A$ và $w$ đều thực nên $Aw \in \mathbb{R}^n$, kéo theo $\lambda w \in \mathbb{R}^n \implies \lambda \in \mathbb{R}$, mâu thuẫn với $b \ne 0$.

</details>

**Bài tập 10 (nâng cao).** Một ma trận thực $A$ cỡ $3 \times 3$ có $\det A = 5$ và một trị riêng là $1 + 2i$. Tìm hai trị riêng còn lại và vết $\operatorname{tr} A$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A$ là ma trận thực, trị riêng liên hợp $1 - 2i$ cũng là trị riêng của $A$. Gọi trị riêng thứ ba là $\lambda_3 \in \mathbb{R}$. Ta có $(1 + 2i)(1 - 2i)\lambda_3 = \det A = 5 \implies 5\lambda_3 = 5 \implies \lambda_3 = 1$. Do đó hai trị riêng còn lại là $1 - 2i$ và $1$, và $\operatorname{tr} A = (1 + 2i) + (1 - 2i) + 1 = 3$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trị riêng không thực của ma trận thực đi thành cặp liên hợp $a \pm bi$, với vectơ riêng liên hợp.
- Ma trận $2 \times 2$ thực có trị riêng phức khi $(\operatorname{tr} A)^2 < 4\det A$.
- Với $\lambda = a - bi$ và vectơ riêng $v$: $A = PCP^{-1}$, $P = [\operatorname{Re} v\ \operatorname{Im} v]$, $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ là quay góc $\arg(a + bi)$ và co giãn $\lvert\lambda\rvert$.
- $\lvert\lambda\rvert < 1$, $= 1$, $> 1$: xoắn vào, quay quanh, xoắn ra.
</div>
