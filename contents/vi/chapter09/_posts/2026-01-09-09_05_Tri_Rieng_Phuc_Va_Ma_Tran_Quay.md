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

- tìm trị riêng và vector riêng phức của ma trận thực $2 \times 2$;
- giải thích vì sao trị riêng phức của ma trận thực đi thành cặp liên hợp;
- viết $A = PCP^{-1}$ với $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ là ma trận quay–co giãn, và đọc góc quay, hệ số co giãn.

</div>

## 1. Bài toán mở đầu

Xét ma trận thực $A = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ biến $e_1$ thành $(1, 1)$ và $e_2$ thành $(-1, 1)$: mọi vector đều quay $45^\circ$ và dài thêm $\sqrt{2}$ lần. Vì mọi hướng thực đều bị xoay đi, không có hướng thực nào được giữ nguyên, và quả thật $p_A(\lambda) = \lambda^2 - 2\lambda + 2$ có biệt thức $4 - 8 < 0$.

**Câu hỏi:** Khi đa thức đặc trưng không có nghiệm thực, liệu ma trận có "mất hẳn" trị riêng không, hay các nghiệm phức $\lambda = 1 \pm i$ đang ẩn chứa một ý nghĩa hình học cụ thể nào đó?

Trong $\mathbb{C}$, $\lambda = 1 \pm i = \sqrt{2}\, e^{\pm i\pi/4}$: môđun $\sqrt{2}$ đúng là hệ số co giãn, còn argument $\pi/4$ đúng là góc quay $45^\circ$. Trị riêng phức không phải là "nghiệm vô nghĩa" — chúng chính là cách đại số tuyến tính mã hoá phép quay kèm co giãn.

## 2. Trực giác và Khám phá

### Từ phép quay đến cặp trị riêng liên hợp và hành vi xoắn ốc

Mối liên hệ với Bài 00-02 rất trực tiếp: ma trận $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ chính là phép nhân với số phức $a + bi$ trên mặt phẳng. Với bất kỳ ma trận thực $2 \times 2$ nào có cặp trị riêng phức $a \pm bi$, khi đổi sang hệ toạ độ của $\operatorname{Re} v$ và $\operatorname{Im} v$, tác động của $A$ trở thành phép quay thuần tuý kèm co giãn theo hệ số $r = \lvert\lambda\rvert = \sqrt{a^2 + b^2}$.

Nhờ đó, ta đọc được ngay hành vi dài hạn của dãy $x_{k+1} = Ax_k$:

- $r < 1$: các điểm xoắn ốc đi vào gốc;
- $r = 1$: các điểm chạy quanh một đường elip (quay thuần tuý trong hệ toạ độ $P$);
- $r > 1$: các điểm xoắn ốc đi ra xa gốc.

Trị riêng phức cho biết hệ *dao động*; môđun của chúng cho biết dao động tắt dần hay tăng dần.

### Tương tác: Ma trận quay không có hướng riêng thực

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=rot" title="Minh hoạ: ma trận quay không có hướng riêng thực" description="Cho x quay một vòng: Ax không bao giờ cùng phương với x; trị riêng là số phức." height="660px" %}

### Video ngắn: Trị riêng phức và động lực học quay — xoắn ốc

{% include reel.html
   src="la-0905-complex-eigenvalues-rotation.mp4"
   caption="Vì sao phép quay không có phương bất biến thực mà mang cặp trị riêng phức liên hợp, phân loại ba quỹ đạo xoắn ốc theo mô-đun r, dạng chuẩn thực và chu kỳ dao động thú săn mồi." %}

## 3. Định nghĩa và Kết quả chính

Mọi định nghĩa và định lý của Bài 09-01 đến 09-04 giữ nguyên khi cho phép số và vector phức: $\lambda \in \mathbb{C}$ là trị riêng nếu $Av = \lambda v$ với $v \in \mathbb{C}^n$, $v \ne 0$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cặp liên hợp).** Nếu $A$ là ma trận thực và $Av = \lambda v$ với $\lambda \in \mathbb{C}$, $v \in \mathbb{C}^n$, thì $A\bar{v} = \bar{\lambda}\bar{v}$. Vậy trị riêng không thực của ma trận thực đi thành cặp liên hợp $\lambda$, $\bar\lambda$, với vector riêng liên hợp.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Lấy liên hợp từng phần tử hai vế của $Av = \lambda v$. Vì $A$ thực, $\bar{A} = A$, nên $A\bar{v} = \bar{\lambda}\bar{v}$.
</div>

Với ma trận $2 \times 2$ thực, $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$ có nghiệm phức khi và chỉ khi $(\operatorname{tr} A)^2 < 4\det A$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Dạng thực: quay và co giãn).** Cho $A$ là ma trận thực $2 \times 2$ có trị riêng $\lambda = a - bi$ với $b \ne 0$ và vector riêng $v \in \mathbb{C}^2$. Đặt $P = \begin{bmatrix} \operatorname{Re} v & \operatorname{Im} v \end{bmatrix}$ (ma trận thực). Khi đó $P$ khả nghịch và

$$
A = PCP^{-1}, \qquad C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},
$$

với $r = \lvert\lambda\rvert = \sqrt{a^2 + b^2}$ và $\varphi$ là argument của $a + bi$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Viết $v = x + iy$ với $x, y$ thực. Tách phần thực và phần ảo của $A(x + iy) = (a - bi)(x + iy) = (ax + by) + i(-bx + ay)$: $Ax = ax + by$ và $Ay = -bx + ay$. Đây chính là $AP = PC$ đọc theo cột. Nếu $x$, $y$ phụ thuộc tuyến tính thì $v$ là bội phức của một vector thực, và $\lambda$ sẽ thực; vậy $P$ khả nghịch.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Chú ý dấu của $b$ trong Định lý 2.** Khi chọn $\lambda = a - bi$ (dấu trừ ở phần ảo) để lập $P = [\operatorname{Re} v\ \operatorname{Im} v]$, ma trận ở vế phải đúng dạng $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, quay theo góc $\varphi = \arg(a + bi)$. Nếu bạn chọn $\lambda = a + bi$, dấu của $b$ ở các vị trí ngoài đường chéo sẽ đảo lại thành $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm trị riêng và vector riêng phức).** Cho $A = \begin{bmatrix} 1 & -2 \\ 1 & 3 \end{bmatrix}$: $\operatorname{tr} A = 4$, $\det A = 5$, $p_A(\lambda) = \lambda^2 - 4\lambda + 5$, nên $\lambda = 2 \pm i$. Với $\lambda = 2 - i$:

$$
A - (2 - i)I = \begin{bmatrix} -1 + i & -2 \\ 1 & 1 + i \end{bmatrix}.
$$

Hàng hai cho $v_1 + (1 + i)v_2 = 0$; chọn $v_2 = 1$ được $v = (-1 - i, 1)$. Kiểm tra hàng một: $(-1 + i)(-1 - i) - 2 = (1 + 1) - 2 = 0$. Vector riêng của $2 + i$ là $\bar{v} = (-1 + i, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đưa về dạng quay–co giãn thực $A = PCP^{-1}$).** Tiếp Ví dụ 1: $\lambda = 2 - i$ ($a = 2$, $b = 1$), $v = (-1 - i, 1)$, nên $\operatorname{Re} v = (-1, 1)$, $\operatorname{Im} v = (-1, 0)$ và

$$
P = \begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} = \sqrt{5}\begin{bmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{bmatrix},\ \varphi = \arctan\tfrac{1}{2} \approx 26{,}6^\circ.
$$

Trong hệ toạ độ cho bởi các cột của $P$, $A$ là phép quay $26{,}6^\circ$ kèm co giãn $\sqrt{5}$ lần. Trong toạ độ chuẩn, các điểm $A^k x$ chạy trên một đường xoắn ốc dạng elip đi ra xa gốc.
</div>

## 5. Ứng dụng

**Chu kỳ thú mồi – kẻ săn mồi.** Mô hình tuyến tính hoá quanh điểm cân bằng của số lượng thỏ và cáo thường có ma trận với trị riêng phức. Số lượng hai loài khi đó dao động lệch pha: thỏ nhiều thì cáo tăng, cáo nhiều thì thỏ giảm. Góc $\varphi$ cho biết mỗi năm hệ đi được bao nhiêu phần của một chu kỳ (chu kỳ khoảng $2\pi/\varphi$ năm), và $r$ cho biết dao động tắt dần về cân bằng hay ngày càng mạnh. Các chu kỳ khoảng 10 năm của linh miêu và thỏ rừng ở Canada là ví dụ nổi tiếng.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm trị riêng phức và một vector riêng ứng với mỗi trị riêng của $A = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$.
2. Cho $B = \begin{bmatrix} 3 & -2 \\ 1 & 1 \end{bmatrix}$. Tìm dạng thực $B = PCP^{-1}$ với $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, rồi đọc hệ số co giãn $r$ và góc quay $\varphi$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $p_A(\lambda) = (2 - \lambda)^2 + 1 = 0 \implies \lambda = 2 \pm i$. Với $\lambda = 2 + i$: $(A - (2+i)I)v = \begin{bmatrix} -i & -1 \\ 1 & -i \end{bmatrix} v = 0$, chọn $v = (i, 1)$. Với $\lambda = 2 - i$: $\bar{v} = (-i, 1)$.
2. $\operatorname{tr} B = 4$, $\det B = 5$, nên $\lambda = 2 \pm i$. Chọn $\lambda = 2 - i$ ($a = 2, b = 1$): $(B - (2 - i)I)v = \begin{bmatrix} 1+i & -2 \\ 1 & -1+i \end{bmatrix}v = 0$, chọn $v = (1 - i, 1) = (1, 1) + i(-1, 0)$. Vậy $P = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$, $C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $r = \sqrt{5}$, $\varphi = \arctan(1/2) \approx 26{,}6^\circ$.

</details>

### Bậc 2: Hiểu khái niệm

3. Nếu $A$ là ma trận $2 \times 2$ thực có trị riêng phức $a \pm bi$ ($b \ne 0$), liệu $A$ có chéo hoá được trên $\mathbb{R}$ không? Còn trên $\mathbb{C}$ thì sao?
4. Cho một ma trận thực $2 \times 2$ có $\det A = 1$ và $\lvert\operatorname{tr} A\rvert < 2$. Hãy giải thích tại sao các điểm $A^k x_0$ luôn nằm trên một elip đóng (không xoắn vào gốc cũng không xoắn ra vô cực).

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Trên $\mathbb{R}$: **không**, vì $p_A(\lambda)$ không có nghiệm thực. Trên $\mathbb{C}$: **có**, vì $A$ có hai trị riêng phức phân biệt $a + bi \ne a - bi$, nên có hai vector riêng độc lập trong $\mathbb{C}^2$.
4. Vì $(\operatorname{tr} A)^2 < 4 = 4\det A$, $A$ có cặp trị riêng phức liên hợp $\lambda, \bar{\lambda}$. Tích của chúng là $\lvert\lambda\rvert^2 = \lambda\bar{\lambda} = \det A = 1$, nên $r = \lvert\lambda\rvert = 1$. Do đó trong hệ toạ độ $P$, $A$ là phép quay thuần tuý bảo toàn khoảng cách, và trong toạ độ chuẩn quỹ đạo nằm trên một đường elip.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $A$ là ma trận thực $2 \times 2$ có trị riêng $a \pm bi$ ($b \ne 0$). Chứng minh rằng $A$ là phép quay thuần tuý trong một cơ sở thích hợp (tức $r = 1$) khi và chỉ khi $\det A = 1$ và $\lvert\operatorname{tr} A\rvert < 2$.
6. Chứng minh rằng mọi ma trận thực $4 \times 4$ không thể có đúng *ba* trị riêng thực và *một* trị riêng không thực (tính cả bội).

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Điều kiện cần và đủ để $A$ có hai trị riêng phức liên hợp là $(\operatorname{tr} A)^2 - 4\det A < 0$. Khi đó $\lvert\lambda\rvert^2 = \lambda\bar{\lambda} = \det A$. Vậy $r = 1 \iff \det A = 1$; thay vào bất đẳng thức trên được $(\operatorname{tr} A)^2 < 4 \iff \lvert\operatorname{tr} A\rvert < 2$.
6. Vì $p_A(\lambda)$ là đa thức bậc $4$ có hệ số thực, mọi nghiệm không thực luôn đi thành cặp liên hợp $\lambda, \bar{\lambda}$ với cùng bội đại số. Do đó số nghiệm không thực (tính cả bội) luôn là một số **chẵn** ($0, 2$, hoặc $4$), không bao giờ bằng $1$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Bạn Bình tính trị riêng của $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ được $\pm i$ và kết luận: *"Vì $\lambda = \pm i$ đều là nghiệm đơn, nên ma trận $A$ có thể viết được thành $A = PDP^{-1}$ với $D = \operatorname{diag}(i, -i)$, nghĩa là $A$ chéo hoá được theo nghĩa thực."* Nhận xét của Bình đúng chỗ nào và sai chỗ nào?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Bình **đúng** ở chỗ $A$ chéo hoá được trên $\mathbb{C}$ với $D = \operatorname{diag}(i, -i)$. Nhưng Bình **sai** khi kết luận đó là chéo hoá *thực*: ma trận $P$ và $D$ buộc phải chứa số phức, không tồn tại ma trận thực $P$ và ma trận chéo thực $D$ nào thoả $A = PDP^{-1}$ (vì $A$ không có hướng riêng thực nào). Dạng thực gần nhất với chéo hoá của $A$ chính là $A = PCP^{-1}$ với khối quay $C$.

</details>

### Bậc 5: Khám phá mở rộng

8. Xét ma trận $3 \times 3$: $M = \begin{bmatrix} 0{,}8 & -0{,}6 & 0 \\ 0{,}6 & 0{,}8 & 0 \\ 0 & 0 & 0{,}5 \end{bmatrix}$. Khối $2 \times 2$ góc trên trái là một phép quay trong mặt phẳng $(x, y)$, còn trục $z$ bị co lại một nửa ở mỗi bước. Hãy thử mô tả bằng hình học quỹ đạo của điểm $M^k x_0$ trong không gian $\mathbb{R}^3$ khi $k \to \infty$, bắt đầu từ một điểm $x_0 = (1, 0, 2)$.

**Luyện tập thêm.**

**Bài tập 1.** Tìm trị riêng và vector riêng phức của $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.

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

$p_A$ là đa thức thực bậc 3, có ít nhất một nghiệm thực (đa thức bậc lẻ đổi dấu). Với phép quay $Q$ trong $\mathbb{R}^3$ ($\det Q = 1$), các trị riêng có môđun $1$; nếu hai trị riêng là cặp phức $e^{\pm i\theta}$ thì trị riêng thực còn lại bằng $\det Q / 1 = 1$, và vector riêng của nó là trục quay (định lý Euler, Bài 07-07).

</details>

**Bài tập 5.** Tìm các trị riêng phức và vector riêng tương ứng của $A = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$. Xác định hệ số co giãn và góc quay.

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

**Bài tập 9.** Chứng minh rằng nếu $v \in \mathbb{C}^n$ là vector riêng của ma trận thực $A$ ứng với trị riêng không thực $\lambda = a + bi$ ($b \ne 0$), thì hai vector thực $\operatorname{Re} v$ và $\operatorname{Im} v$ độc lập tuyến tính trong $\mathbb{R}^n$.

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
- Trị riêng không thực của ma trận thực đi thành cặp liên hợp $a \pm bi$, với vector riêng liên hợp.
- Ma trận $2 \times 2$ thực có trị riêng phức khi $(\operatorname{tr} A)^2 < 4\det A$.
- Với $\lambda = a - bi$ và vector riêng $v$: $A = PCP^{-1}$, $P = [\operatorname{Re} v\ \operatorname{Im} v]$, $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ là quay góc $\arg(a + bi)$ và co giãn $\lvert\lambda\rvert$.
- $\lvert\lambda\rvert < 1$, $= 1$, $> 1$: xoắn vào, quay quanh, xoắn ra.
</div>
