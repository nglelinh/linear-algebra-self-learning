---
layout: post
title: "Số phức và trường số"
chapter: '00'
order: 2
lang: vi
categories:
- chapter00
lesson_type: required
excerpt: "Số phức ở dạng đại số và dạng lượng giác; trường số qua các ví dụ ℝ, ℂ và 𝔽₂."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- cộng, nhân, chia số phức ở dạng đại số $a + bi$ và tính số phức liên hợp, môđun;
- chuyển số phức sang dạng lượng giác và dùng công thức de Moivre để tính luỹ thừa và căn;
- nêu định nghĩa trường và kiểm tra $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_2$ là trường.

</div>

## 1. Bài toán mở đầu

Ma trận quay góc $90^\circ$ trong mặt phẳng là

$$
A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}.
$$

Không có vector thực khác $0$ nào được $A$ giữ nguyên phương: mọi vector đều bị quay đi. Ở Chương 09, điều này có nghĩa là $A$ không có trị riêng thực; phương trình đặc trưng của nó là $\lambda^2 + 1 = 0$.

**Câu hỏi:** Tại sao phương trình $\lambda^2 + 1 = 0$ vô nghiệm trên $\mathbb{R}$, và việc mở rộng sang số phức giúp ta hiểu phép quay và các phép toán đại số tuyến tính tổng quát như thế nào?

Trong số phức, phương trình $\lambda^2 + 1 = 0$ có hai nghiệm $\lambda = \pm i$. Số phức cho phép ta nói về "trị riêng" của phép quay, và nhân với $i$ chính là quay $90^\circ$.

## 2. Trực giác và Khám phá

### Mặt phẳng phức và ý nghĩa hình học

Số phức $a + bi$ ứng với điểm $(a, b)$ trong *mặt phẳng phức* (mặt phẳng Argand). Phép cộng số phức là phép cộng vector trong $\mathbb{R}^2$; số phức liên hợp $\bar z = a - bi$ là ảnh đối xứng của $z$ qua trục thực; môđun $|z| = \sqrt{a^2 + b^2}$ là độ dài vector.

Ở dạng lượng giác $z = r(\cos\theta + i\sin\theta) = r e^{i\theta}$, nhân với $w = s e^{i\beta}$ là *quay* mặt phẳng phức góc $\beta$ và *co giãn* hệ số $s$. Nhân với $i = e^{i\pi/2}$ là quay $90^\circ$, khớp với bài toán mở đầu.

### Tương tác: Số phức trên mặt phẳng phức

{% include interactive-frame.html path="interactives/chapter00/so_phuc.html" title="Minh hoạ: số phức trên mặt phẳng phức" description="Kéo z₁, z₂ để thấy phép cộng, nhân (nhân mô-đun, cộng góc), chia, liên hợp và luỹ thừa." height="640px" %}

### Video ngắn: Nhân số phức là quay và co giãn mặt phẳng

{% include reel.html src="complex-rotation.mp4" caption="Nhân với i quay 90°, nhân với 1 + i quay 45° và giãn √2 lần; độ dài nhân nhau, góc cộng nhau. Bản im lặng." %}

### Số phức như ma trận

Phép nhân với $z = a + bi$ là ánh xạ $\mathbb{R}^2 \to \mathbb{R}^2$ biến $(x, y)$ thành $(ax - by,\ bx + ay)$. Ánh xạ này tuyến tính, với ma trận

$$
M_z = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.
$$

Ta có $M_{zw} = M_z M_w$ và $M_{z + w} = M_z + M_w$: số phức "là" các ma trận quay–co giãn. Với $z = i$ ta được đúng ma trận $A$ ở bài toán mở đầu.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số phức).** Một *số phức* là biểu thức $z = a + bi$ với $a, b \in \mathbb{R}$ và $i^2 = -1$. Số $a = \operatorname{Re} z$ là *phần thực*, $b = \operatorname{Im} z$ là *phần ảo*. Tập các số phức ký hiệu $\mathbb{C}$. Phép cộng và nhân:

$$
(a + bi) + (c + di) = (a + c) + (b + d)i, \qquad (a + bi)(c + di) = (ac - bd) + (ad + bc)i.
$$

*Số phức liên hợp* của $z = a + bi$ là $\bar z = a - bi$, *môđun* của $z$ là $|z| = \sqrt{a^2 + b^2}$.
</div>

Công thức nhân không cần nhớ: khai triển như đa thức theo $i$ rồi thay $i^2 = -1$. Ta có $z \bar z = a^2 + b^2 = |z|^2$, nên với $z \ne 0$:

$$
\frac{1}{z} = \frac{\bar z}{|z|^2}.
$$

Mọi $z \ne 0$ viết được dưới dạng

$$
z = r(\cos\theta + i \sin\theta) = r e^{i\theta}, \qquad r = |z|,
$$

trong đó $\theta$ là góc từ trục thực dương đến vector $z$, gọi là *argument* của $z$ (xác định sai khác bội của $2\pi$). Ký hiệu $e^{i\theta} = \cos\theta + i\sin\theta$ là *công thức Euler*.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Nhân ở dạng lượng giác).** Nếu $z = r e^{i\alpha}$ và $w = s e^{i\beta}$ thì $zw = rs\, e^{i(\alpha + \beta)}$. Hệ quả (công thức de Moivre): $z^n = r^n e^{in\alpha}$ với mọi số nguyên $n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nhân trực tiếp:
$(\cos\alpha + i\sin\alpha)(\cos\beta + i\sin\beta) = (\cos\alpha\cos\beta - \sin\alpha\sin\beta) + i(\sin\alpha\cos\beta + \cos\alpha\sin\beta)$,
và theo công thức cộng góc, vế phải bằng $\cos(\alpha + \beta) + i\sin(\alpha + \beta)$. Công thức de Moivre suy ra bằng quy nạp theo $n$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý cơ bản của đại số).** Mọi đa thức bậc $n \ge 1$ với hệ số phức có đúng $n$ nghiệm phức, tính cả bội.
</div>

Ta công nhận định lý này (chứng minh cần giải tích phức). Nó đảm bảo mọi ma trận vuông cỡ $n$ có đúng $n$ trị riêng phức tính cả bội (Chương 09).

Khi giải hệ phương trình bằng khử Gauss (Chương 02), ta chỉ dùng bốn phép toán cộng, trừ, nhân, chia cho số khác $0$. Mọi tập số có bốn phép toán này với các quy tắc quen thuộc đều dùng được.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Trường).** Một *trường* là một tập $\mathbb{F}$ có hai phép toán $+$ và $\cdot$ thoả mãn, với mọi $a, b, c \in \mathbb{F}$:

1. $+$ và $\cdot$ giao hoán, kết hợp, và $a(b + c) = ab + ac$;
2. có phần tử $0$ với $a + 0 = a$, và mỗi $a$ có phần tử đối $-a$ với $a + (-a) = 0$;
3. có phần tử $1 \ne 0$ với $a \cdot 1 = a$, và mỗi $a \ne 0$ có nghịch đảo $a^{-1}$ với $a a^{-1} = 1$.
</div>

Trong khoá này, trừ khi nói khác, các số là số thực. Hầu hết định lý ở Chương 01 đến Chương 06 đúng nguyên văn trên mọi trường; ta sẽ chỉ rõ khi cần đến $\mathbb{C}$ (trị riêng phức, Chương 09) hoặc khi cần đến thứ tự và căn bậc hai của $\mathbb{R}$ (độ dài, góc, Chương 07).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $z = 2 + 3i$, $w = 1 - i$:

- $z + w = 3 + 2i$;
- $zw = 2 - 2i + 3i - 3i^2 = 5 + i$;
- $\dfrac{z}{w} = \dfrac{(2 + 3i)(1 + i)}{(1 - i)(1 + i)} = \dfrac{2 + 2i + 3i - 3}{2} = -\dfrac{1}{2} + \dfrac{5}{2} i$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (luỹ thừa).** Tính $(1 + i)^{10}$. Ta có $1 + i = \sqrt{2}\, e^{i\pi/4}$, nên

$$
(1 + i)^{10} = (\sqrt{2})^{10} e^{i \cdot 10\pi/4} = 32\, e^{i 5\pi/2} = 32\, e^{i\pi/2} = 32 i.
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (căn bậc $n$).** Giải $z^3 = 8i$. Viết $8i = 8 e^{i\pi/2}$ và $z = r e^{i\theta}$. Từ $r^3 e^{3i\theta} = 8 e^{i\pi/2}$ được $r = 2$ và $3\theta = \pi/2 + 2k\pi$, tức $\theta = \pi/6 + 2k\pi/3$ với $k = 0, 1, 2$. Ba nghiệm:

$$
z_0 = 2e^{i\pi/6} = \sqrt{3} + i, \qquad z_1 = 2e^{i5\pi/6} = -\sqrt{3} + i, \qquad z_2 = 2e^{i3\pi/2} = -2i.
$$

Ba nghiệm là ba đỉnh của một tam giác đều nội tiếp đường tròn bán kính 2.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.**

- $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ là trường. Với $\mathbb{C}$, nghịch đảo của $z \ne 0$ là $\bar z / |z|^2$.
- $\mathbb{Z}$ không phải trường: $2$ không có nghịch đảo trong $\mathbb{Z}$.
- $\mathbb{F}_2 = \{0, 1\}$ với phép cộng và nhân theo modulo 2 ($1 + 1 = 0$) là một trường. Đây là hai lớp chẵn, lẻ ở Bài 00-01.
</div>

Bảng phép toán của $\mathbb{F}_2$: $0 + 0 = 0$, $0 + 1 = 1$, $1 + 1 = 0$; $0 \cdot 0 = 0 \cdot 1 = 0$, $1 \cdot 1 = 1$. Trong $\mathbb{F}_2$, $-1 = 1$, nên trừ cũng là cộng.

<div class="textbook-example" markdown="1">
**Ví dụ 5 (cùng một hệ, khác trường).** Xét hệ

$$
x + y = 1, \qquad y + z = 1, \qquad x + z = 1.
$$

Trên $\mathbb{R}$, cộng ba phương trình được $2(x + y + z) = 3$, và hệ có nghiệm duy nhất $x = y = z = 1/2$. Trên $\mathbb{F}_2$, cộng ba phương trình được $2(x + y + z) = 0$ ở vế trái và $1 + 1 + 1 = 1$ ở vế phải, tức $0 = 1$: hệ vô nghiệm. Kết quả phụ thuộc trường ta làm việc.
</div>

## 5. Ứng dụng

Dữ liệu số là dãy bit, tức là vector trên $\mathbb{F}_2$. Mã sửa lỗi Hamming $(7, 4)$ gửi 4 bit dữ liệu kèm 3 bit kiểm tra, sao cho mỗi từ mã $c$ thoả $Hc = 0$ với một ma trận $H$ cỡ $3 \times 7$ trên $\mathbb{F}_2$. Nếu đường truyền làm sai một bit, người nhận tính $Hc'$, và kết quả cho biết ngay vị trí bit bị sai để khôi phục dữ liệu. Toàn bộ phép tính là đại số tuyến tính trên trường hữu hạn $\mathbb{F}_2$.

Trong xử lý tín hiệu và đồ hoạ 2D, số phức (và biểu diễn ma trận $M_z$ tương ứng) là công cụ gọn nhẹ để biểu diễn phép quay, phép co giãn và dao động điều hoà.

## 6. Bài tập và mở rộng

**Bậc 1: Tính toán cơ bản.**

1. Cho $z = 4 - 3i$ và $w = -1 + 2i$. Tính $z + w$, $zw$, $|z|$, và $\dfrac{z}{w}$.
2. Viết $z = 1 + i$ ở dạng lượng giác $r e^{i\theta}$, rồi tính $z^8$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $z + w = 3 - i$; $zw = -4 + 8i + 3i - 6i^2 = 2 + 11i$; $|z| = \sqrt{4^2 + (-3)^2} = 5$; $\dfrac{z}{w} = \dfrac{(4 - 3i)(-1 - 2i)}{1 + 4} = \dfrac{-10 - 5i}{5} = -2 - i$.
2. $z = \sqrt{2} e^{i\pi/4}$, suy ra $z^8 = (\sqrt{2})^8 e^{i 8\pi/4} = 16 e^{2\pi i} = 16$.

</details>

**Bậc 2: Hiểu khái niệm.**

3. Giải thích về mặt hình học trên mặt phẳng phức phép biến đổi $z \mapsto i\bar{z}$. Phép biến đổi này là phép quay, phép phản xạ, hay kết hợp cả hai?
4. Trong trường $\mathbb{F}_3 = \{0, 1, 2\}$ (cộng và nhân modulo $3$), hãy tìm phần tử đối $-1$, $-2$ và nghịch đảo $1^{-1}$, $2^{-1}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Lấy liên hợp $\bar{z}$ là phản xạ qua trục thực, sau đó nhân với $i$ là quay ngược chiều kim đồng hồ $90^\circ$. Với $z = x + iy$, $i\bar{z} = i(x - iy) = y + ix$, tức hoán đổi $(x, y) \mapsto (y, x)$: đây là phép phản xạ qua đường thẳng $y = x$.
4. Trong $\mathbb{F}_3$: $-1 = 2$, $-2 = 1$ (vì $1 + 2 \equiv 0 \pmod 3$). Nghịch đảo: $1^{-1} = 1$, $2^{-1} = 2$ (vì $2 \cdot 2 = 4 \equiv 1 \pmod 3$).

</details>

**Bậc 3: Phân tích và Chứng minh.**

5. Chứng minh rằng với mọi $z, w \in \mathbb{C}$, ta có $|z + w|^2 + |z - w|^2 = 2(|z|^2 + |w|^2)$ (đẳng thức hình bình hành).
6. Chứng minh rằng nếu $z_0 \in \mathbb{C}$ là một nghiệm của đa thức hệ số thực $P(z) = a_n z^n + \dots + a_1 z + a_0$ thì số phức liên hợp $\overline{z_0}$ cũng là nghiệm của $P(z)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Dùng $|u|^2 = u\bar{u}$: $|z+w|^2 + |z-w|^2 = (z+w)(\bar{z}+\bar{w}) + (z-w)(\bar{z}-\bar{w}) = 2z\bar{z} + 2w\bar{w} = 2(|z|^2 + |w|^2)$.
6. Lấy liên hợp hai vế của $P(z_0) = 0$ và dùng tính chất $\overline{u+v} = \bar{u}+\bar{v}$, $\overline{uv} = \bar{u}\bar{v}$, và $\overline{a_k} = a_k$ (vì $a_k \in \mathbb{R}$): $P(\overline{z_0}) = \overline{P(z_0)} = 0$.

</details>

**Bậc 4: So sánh và Tư duy phản biện.**

7. Ta có thể định nghĩa một quan hệ thứ tự $\le$ trên $\mathbb{C}$ sao cho mọi quy tắc bất đẳng thức quen thuộc như trên $\mathbb{R}$ (nếu $a \le b$ thì $a + c \le b + c$, và nếu $0 \le a, b$ thì $0 \le ab$, đồng thời với mọi $z \in \mathbb{C}$ thì hoặc $0 \le z$ hoặc $0 \le -z$) đều đúng không? Giải thích vì sao.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

**Không.** Nếu có thứ tự như vậy, với mọi $z \ne 0$, hoặc $0 < z$ hoặc $0 < -z$, suy ra $z^2 > 0$ trong mọi trường hợp. Khi đó $1 = 1^2 > 0$ và $-1 = i^2 > 0$, dẫn đến $0 = 1 + (-1) > 0$, vô lý. Vì vậy $\mathbb{C}$ là trường nhưng không thể sắp thứ tự tương thích với phép toán đại số.

</details>

**Bậc 5: Khám phá mở rộng.**

8. Ma trận $M_z = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ biểu diễn số phức $z = a + bi$. Hãy kiểm tra xem phép chuyển vị $M_z^T$ tương ứng với số phức nào, và định thức $\det(M_z)$ liên hệ thế nào với môđun $|z|$? Từ đó dự đoán công thức nghịch đảo của $M_z$ khi $z \ne 0$.

**Luyện tập thêm.**

**Bài tập 1.** Tính $(3 - 2i)(1 + 4i)$ và $\dfrac{3 - 2i}{1 + 4i}$.

<details>
<summary>Đáp án</summary>

$(3 - 2i)(1 + 4i) = 3 + 12i - 2i - 8i^2 = 11 + 10i$.
$\dfrac{3 - 2i}{1 + 4i} = \dfrac{(3 - 2i)(1 - 4i)}{17} = \dfrac{3 - 12i - 2i + 8i^2}{17} = \dfrac{-5 - 14i}{17}$.

</details>

**Bài tập 2.** Viết $z = -1 + \sqrt{3}\, i$ ở dạng lượng giác rồi tính $z^6$.

<details>
<summary>Đáp án</summary>

$|z| = 2$, $\theta = 2\pi/3$, nên $z = 2e^{i2\pi/3}$ và $z^6 = 64\, e^{i4\pi} = 64$.

</details>

**Bài tập 3.** Giải $z^4 = -16$ trong $\mathbb{C}$.

<details>
<summary>Đáp án</summary>

$-16 = 16 e^{i\pi}$, nên $z = 2 e^{i(\pi/4 + k\pi/2)}$, $k = 0, 1, 2, 3$: $z = \pm\sqrt{2} \pm \sqrt{2}\, i$ (bốn tổ hợp dấu).

</details>

**Bài tập 4.** Kiểm tra $M_z M_w = M_{zw}$ với $z = 1 + i$, $w = 2 - i$.

<details>
<summary>Đáp án</summary>

$zw = 2 - i + 2i - i^2 = 3 + i$. Ta có $M_z M_w = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & -1 \\ 1 & 3 \end{bmatrix} = M_{3 + i}$.

</details>

**Bài tập 5 (nâng cao).** Tập $\mathbb{Z}_4 = \{0, 1, 2, 3\}$ với cộng và nhân modulo 4 có phải trường không? Còn $\mathbb{Z}_5$?

<details>
<summary>Đáp án</summary>

$\mathbb{Z}_4$ không phải trường: $2 \cdot 2 = 0$, nên $2$ không có nghịch đảo (nếu $2a = 1$ thì $0 = 2 \cdot 2a = 2$, vô lý). $\mathbb{Z}_5$ là trường: $1^{-1} = 1$, $2^{-1} = 3$, $3^{-1} = 2$, $4^{-1} = 4$. Tổng quát, $\mathbb{Z}_p$ là trường đúng khi $p$ là số nguyên tố.

</details>

**Bài tập rèn luyện thêm: Số phức & Trường số (10 bài)**

1. Tính $\dfrac{3 + 4i}{1 - 2i}$ dưới dạng $a + bi$.
2. Tìm tất cả các nghiệm phức của phương trình $z^2 + 2z + 5 = 0$.
3. Tìm $\lvert z\rvert$ và $\arg(z)$ của $z = -\sqrt{3} + i$.
4. Chứng minh $\overline{z_1 z_2} = \overline{z_1}\,\overline{z_2}$ và $\lvert z_1 z_2\rvert = \lvert z_1\rvert\,\lvert z_2\rvert$.
5. Giải phương trình $z^4 + 16 = 0$ trên $\mathbb{C}$.
6. Tính tổng $1 + \omega + \omega^2 + \dots + \omega^{n-1}$ với $\omega = e^{2\pi i / n}$ ($n \ge 2$).
7. Tìm quỹ tích các điểm $z \in \mathbb{C}$ thoả $\lvert z - 1\rvert = \lvert z + i\rvert$.
8. Trong trường $\mathbb{F}_5 = \{0, 1, 2, 3, 4\}$ (cộng và nhân modulo $5$), tìm $3^{-1}$ và giải $3x \equiv 2 \pmod 5$.
9. Chứng minh với mọi $z \in \mathbb{C}$, $\operatorname{Re}(z) = \dfrac{z + \bar{z}}{2}$ và $\operatorname{Im}(z) = \dfrac{z - \bar{z}}{2i}$.
10. Tính $(1 - i\sqrt{3})^6$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\dfrac{(3+4i)(1+2i)}{5} = -1 + 2i$.
2. $z = -1 \pm 2i$.
3. $\lvert z\rvert = 2$, $\arg(z) = \dfrac{5\pi}{6}$.
4. Đặt $z_k = r_k e^{i\theta_k}$ hoặc viết $a_k + b_k i$ rồi khai triển.
5. $z_k = 2 e^{i(\pi + 2k\pi)/4}$ ($k=0,1,2,3$): $\pm\sqrt{2}(1\pm i)$.
6. $\dfrac{1 - \omega^n}{1 - \omega} = 0$.
7. Đường trung trực của đoạn nối $1$ và $-i$, tức đường thẳng $y = -x$.
8. $3\cdot 2 = 6 \equiv 1 \implies 3^{-1} = 2$; $x \equiv 2\cdot 2 = 4 \pmod 5$.
9. Thay $z = a + bi, \bar{z} = a - bi$.
10. $(2e^{-i\pi/3})^6 = 64 e^{-2\pi i} = 64$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $z = a + bi$, $i^2 = -1$; $\bar z = a - bi$; $|z|^2 = z\bar z$; $1/z = \bar z / |z|^2$.
- Dạng lượng giác $z = re^{i\theta}$: nhân là nhân môđun và cộng góc, $z^n = r^n e^{in\theta}$; phương trình $z^n = w$ có $n$ nghiệm cách đều trên một đường tròn.
- Nhân với $a + bi$ là ánh xạ tuyến tính của $\mathbb{R}^2$ với ma trận $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ (quay và co giãn).
- Trường là tập có bốn phép toán với các quy tắc quen thuộc: $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_2$. Đại số tuyến tính làm được trên mọi trường.
</div>
