---
layout: post
title: "Họ trực giao và phần bù trực giao"
chapter: '07'
order: 3
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Họ trực giao luôn độc lập tuyến tính và cho toạ độ bằng tích vô hướng; phần bù trực giao và quan hệ với bốn không gian con cơ bản."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh một họ trực giao gồm các vector khác $0$ là độc lập tuyến tính;
- tìm toạ độ của một vector theo cơ sở trực giao bằng tích vô hướng mà không cần giải hệ phương trình;
- tìm phần bù trực giao $W^\perp$ của một không gian con và vận dụng $(\operatorname{Row} A)^\perp = \operatorname{Null} A$, $(\operatorname{Col} A)^\perp = \operatorname{Null} A^T$.

</div>

## 1. Bài toán mở đầu

Giả sử cần viết $x = (3, 1, 2)$ theo cơ sở $u_1 = (1, 1, 0)$, $u_2 = (1, -1, 0)$, $u_3 = (0, 0, 1)$. Cách làm ở Chương 05 là lập và giải một hệ phương trình tuyến tính $3 \times 3$. Nhưng ba vector này có một điểm đặc biệt: chúng đôi một vuông góc với nhau. Liệu ta có thể tận dụng tính vuông góc đó để tìm từng hệ số $c_1, c_2, c_3$ một cách độc lập, không cần khử Gauss?

**Câu hỏi:** Tính trực giao giúp đơn giản hóa việc tìm tọa độ như thế nào, và tập hợp tất cả các vector vuông góc với một không gian con $W$ có cấu trúc đại số và hình học ra sao?

## 2. Trực giác và Khám phá

Nếu lấy tích vô hướng hai vế của $x = c_1 u_1 + c_2 u_2 + c_3 u_3$ với $u_1$, mọi số hạng chứa $u_2$ và $u_3$ lập tức triệt tiêu vì $u_1 \cdot u_2 = u_1 \cdot u_3 = 0$:

$$
x \cdot u_1 = c_1\, (u_1 \cdot u_1) \quad\Longrightarrow\quad c_1 = \frac{4}{2} = 2.
$$

Tương tự, $c_2 = 2/2 = 1$ và $c_3 = 2/1 = 2$. Kiểm tra lại: $2(1,1,0) + (1,-1,0) + 2(0,0,1) = (3,1,2)$. Không có hệ phương trình nào bị trộn lẫn—mỗi trục tọa độ hoàn toàn độc lập với các trục khác!

Mở rộng ý tưởng này, khi có một không gian con $W$ (như một đường thẳng hay một mặt phẳng qua gốc trong $\mathbb{R}^3$), tập hợp $W^\perp$ gồm mọi vector vuông góc với *toàn bộ* $W$ lập thành một không gian con bổ sung hoàn hảo cho $W$: hai không gian chỉ cắt nhau tại vector $0$, và tổng số chiều của chúng lấp đầy toàn bộ không gian chứa nó.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter07/hinh_chieu_3d.html?mode=line" title="Minh hoạ: phần bù trực giao W⊥" description="Xoay hình: W là đường thẳng thì W⊥ là mặt phẳng vuông góc, và ngược lại." height="720px" %}

### Video ngắn: Họ trực giao & Phần bù trực giao W⊥

{% include reel.html src="la-0703-orthogonal-sets-complement.mp4" caption="Tìm tọa độ tức thì bằng phép chiếu trực giao, hình học phần bù trực giao W⊥ trong ℝ³, bốn không gian con cơ bản và phép thử phân biệt họ trực giao với trực chuẩn." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Họ trực giao, trực chuẩn).** Một họ vector $u_1, \dots, u_k$ là *trực giao* nếu $\langle u_i, u_j \rangle = 0$ với mọi $i \ne j$. Họ là *trực chuẩn* nếu thêm vào đó mọi $\lVert u_i \rVert = 1$. Một cơ sở là họ trực giao (trực chuẩn) gọi là *cơ sở trực giao* (*trực chuẩn*).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Một họ trực giao gồm các vector khác $0$ là độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $c_1 u_1 + \dots + c_k u_k = 0$. Lấy tích vô hướng với $u_j$: mọi số hạng $c_i \langle u_i, u_j \rangle$ với $i \ne j$ bằng $0$, còn lại $c_j \lVert u_j \rVert^2 = 0$. Vì $u_j \ne 0$ nên $\lVert u_j \rVert^2 > 0$, suy ra $c_j = 0$ với mọi $j$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Toạ độ theo cơ sở trực giao).** Nếu $u_1, \dots, u_n$ là cơ sở trực giao của $V$ thì với mọi $x \in V$,

$$
x = \sum_{i=1}^n \frac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle}\, u_i.
$$

Nếu cơ sở trực chuẩn thì $x = \sum_{i=1}^n \langle x, u_i \rangle\, u_i$ và $\lVert x \rVert^2 = \sum_{i=1}^n \langle x, u_i \rangle^2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $x = \sum c_i u_i$ và lấy tích vô hướng với $u_j$ như ở mục mở đầu: $\langle x, u_j \rangle = c_j \langle u_j, u_j \rangle$. Với cơ sở trực chuẩn, định lý Pythagore áp dụng cho các vector trực giao $c_i u_i$ cho $\lVert x \rVert^2 = \sum c_i^2$.
</div>

Trong cơ sở trực chuẩn, việc "tìm toạ độ" chỉ là $n$ phép tính tích vô hướng, và độ dài tính như trong $\mathbb{R}^n$ thông thường. Đây là lý do ta luôn muốn có cơ sở trực chuẩn; Bài 07-05 sẽ chỉ cách dựng nó từ một cơ sở bất kỳ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phần bù trực giao).** Cho $W$ là không gian con của không gian tích vô hướng $V$. *Phần bù trực giao* của $W$ là

$$
W^\perp = \{v \in V : \langle v, w \rangle = 0 \text{ với mọi } w \in W\}.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Cho $W$ là không gian con của $V$.

1. $W^\perp$ là không gian con của $V$, và $W \cap W^\perp = \{0\}$.
2. Nếu $W = \operatorname{span}\{w_1, \dots, w_k\}$ thì $v \in W^\perp$ khi và chỉ khi $\langle v, w_i \rangle = 0$ với mọi $i$.
3. Nếu $V$ hữu hạn chiều thì $\dim W + \dim W^\perp = \dim V$ và $(W^\perp)^\perp = W$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** (1) Tích vô hướng tuyến tính theo $v$, nên $W^\perp$ đóng với phép cộng và nhân số. Nếu $v \in W \cap W^\perp$ thì $\langle v, v \rangle = 0$, nên $v = 0$. (2) Mọi $w \in W$ là tổ hợp tuyến tính của các $w_i$, và tích vô hướng tuyến tính. (3) Trong $\mathbb{R}^n$, đặt các $w_i$ làm hàng của ma trận $A$; theo (2), $W^\perp = \operatorname{Null} A$, và định lý hạng–số khuyết cho $\dim W^\perp = n - \operatorname{rank} A = n - \dim W$. Trường hợp tổng quát dùng một cơ sở trực chuẩn (Bài 07-05) để đưa về $\mathbb{R}^n$. Cuối cùng $W \subseteq (W^\perp)^\perp$ và hai không gian cùng số chiều nên bằng nhau.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 4 (Bốn không gian con cơ bản).** Với ma trận $A$ cỡ $m \times n$:

$$
(\operatorname{Row} A)^\perp = \operatorname{Null} A \ \text{ trong } \mathbb{R}^n, \qquad (\operatorname{Col} A)^\perp = \operatorname{Null} A^T \ \text{ trong } \mathbb{R}^m.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $Ax = 0$ nghĩa là tích vô hướng của $x$ với mọi hàng của $A$ bằng $0$, tức $x \perp \operatorname{Row} A$ theo Định lý 3(2). Áp dụng cho $A^T$, có hàng là các cột của $A$, thu được đẳng thức thứ hai.
</div>

Định lý 4 hoàn thiện bức tranh ở Bài 05-04: không chỉ $\dim \operatorname{Row} A + \dim \operatorname{Null} A = n$, mà hai không gian còn *vuông góc* với nhau và cùng nhau lấp đầy $\mathbb{R}^n$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (phần bù trực giao trong $\mathbb{R}^3$).** Cho $W = \operatorname{span}\{(1, 1, 1)\}$ trong $\mathbb{R}^3$. Khi đó $W^\perp = \{x : x_1 + x_2 + x_3 = 0\}$, là một mặt phẳng qua gốc, với cơ sở $(1, -1, 0)$, $(1, 0, -1)$. Ta có $\dim W + \dim W^\perp = 1 + 2 = 3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (kiểm tra điều kiện trực giao với bốn không gian con).** Cho $A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix}$ (Bài 05-04). Không gian không trái là $\operatorname{Null} A^T = \operatorname{span}\{(-1, -1, 1)\}$. Thật vậy, cột 1 là $(1, 2, 3)$ và $-1 - 2 + 3 = 0$; cột 3 là $(0, 1, 1)$ và $0 - 1 + 1 = 0$. Vậy $(-1, -1, 1) \perp \operatorname{Col} A$, và hệ $Ax = b$ có nghiệm khi và chỉ khi $-b_1 - b_2 + b_3 = 0$.
</div>

## 5. Ứng dụng

Định lý 4 cho một tiêu chuẩn hình học để kiểm tra $Ax = b$ có nghiệm: $b \in \operatorname{Col} A$ khi và chỉ khi $b \perp \operatorname{Null} A^T$, tức $y^T b = 0$ với mọi $y$ thoả $A^T y = 0$. Trong phân tích mạch điện (Bài 05-05), $\operatorname{Null} A^T$ tương ứng với các vòng kín của mạch, và điều kiện trực giao này chính là định luật Kirchhoff về điện áp: tổng hiệu điện thế quanh mỗi vòng kín bằng $0$. Đây là dạng hữu hạn chiều của *bổ đề Fredholm* trong giải tích và phương trình vi phân.

## 6. Bài tập và mở rộng

**Tầng 1 (Nhận biết).** Kiểm tra xem họ ba vector $u_1 = (1, 0, -1)$, $u_2 = (1, 2, 1)$, $u_3 = (1, -1, 1)$ có trực giao hay trực chuẩn trong $\mathbb{R}^3$ không.

<details markdown="1">
<summary>Đáp án</summary>

$u_1 \cdot u_2 = 1 + 0 - 1 = 0$, $u_1 \cdot u_3 = 1 + 0 - 1 = 0$, $u_2 \cdot u_3 = 1 - 2 + 1 = 0$: họ này trực giao. Tuy nhiên $\lVert u_1 \rVert = \sqrt{2} \ne 1$, nên nó không trực chuẩn.

</details>

**Tầng 2 (Kỹ năng cơ bản).** Sử dụng họ trực giao $u_1, u_2, u_3$ ở Tầng 1, hãy biểu diễn $x = (5, 1, 1)$ dưới dạng tổ hợp tuyến tính $c_1 u_1 + c_2 u_2 + c_3 u_3$ mà không giải hệ phương trình.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\lVert u_1 \rVert^2 = 2$, $\lVert u_2 \rVert^2 = 6$, $\lVert u_3 \rVert^2 = 3$. Các hệ số là $c_1 = \frac{5 - 1}{2} = 2$, $c_2 = \frac{5 + 2 + 1}{6} = \frac{4}{3}$, $c_3 = \frac{5 - 1 + 1}{3} = \frac{5}{3}$. Vậy $x = 2u_1 + \frac{4}{3}u_2 + \frac{5}{3}u_3$.

</details>

**Tầng 3 (Vận dụng).** Cho $W = \operatorname{span}\{(1, 2, 1, 0),\, (0, 1, -1, 2)\} \subseteq \mathbb{R}^4$. Tìm một cơ sở của $W^\perp$ và kiểm chứng hệ thức $\dim W + \dim W^\perp = 4$.

<details markdown="1">
<summary>Đáp án</summary>

$v = (x_1, x_2, x_3, x_4) \in W^\perp$ khi và chỉ khi $x_1 + 2x_2 + x_3 = 0$ và $x_2 - x_3 + 2x_4 = 0$. Chọn $x_3 = s$, $x_4 = t$ làm biến tự do được $x_2 = s - 2t$ và $x_1 = -2(s - 2t) - s = -3s + 4t$. Vậy cơ sở của $W^\perp$ là $\{(-3, 1, 1, 0),\, (4, -2, 0, 1)\}$, có $\dim W^\perp = 2$, nên $\dim W + \dim W^\perp = 2 + 2 = 4$.

</details>

**Tầng 4 (Chứng minh).** Chứng minh rằng với mọi không gian con $W_1, W_2$ của không gian tích vô hướng hữu hạn chiều $V$, ta có $(W_1 + W_2)^\perp = W_1^\perp \cap W_2^\perp$.

<details markdown="1">
<summary>Đáp án</summary>

$v \in (W_1 + W_2)^\perp \iff \langle v, w_1 + w_2 \rangle = 0$ với mọi $w_1 \in W_1, w_2 \in W_2$. Chọn $w_2 = 0$ suy ra $v \in W_1^\perp$; chọn $w_1 = 0$ suy ra $v \in W_2^\perp$, nên $(W_1 + W_2)^\perp \subseteq W_1^\perp \cap W_2^\perp$. Ngược lại, nếu $v \in W_1^\perp \cap W_2^\perp$ thì $\langle v, w_1 + w_2 \rangle = \langle v, w_1 \rangle + \langle v, w_2 \rangle = 0 + 0 = 0$, nên $v \in (W_1 + W_2)^\perp$.

</details>

**Tầng 5 (Thử thách / Mở rộng).** Cho $W$ là không gian con gồm các hàm chẵn trên $[-1, 1]$ (tức $f(-x) = f(x)$) trong $C[-1, 1]$ với tích vô hướng $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$. Hãy chứng minh mọi hàm lẻ (tức $g(-x) = -g(x)$) đều nằm trong $W^\perp$, và giải thích vì sao mọi hàm $h \in C[-1, 1]$ đều phân tích duy nhất thành tổng của một hàm chẵn và một hàm lẻ.

**Luyện tập thêm.**

**Bài tập 1.** Kiểm tra $u_1 = (1, 2, 2)$, $u_2 = (2, 1, -2)$, $u_3 = (2, -2, 1)$ đôi một trực giao và viết $x = (9, 0, 9)$ theo cơ sở này.

<details>
<summary>Đáp án</summary>

$u_1 \cdot u_2 = 2 + 2 - 4 = 0$, $u_1 \cdot u_3 = 2 - 4 + 2 = 0$, $u_2 \cdot u_3 = 4 - 2 - 2 = 0$, và mọi $\lVert u_i \rVert^2 = 9$. Hệ số: $c_1 = 27/9 = 3$, $c_2 = 0/9 = 0$, $c_3 = 27/9 = 3$. Vậy $x = 3u_1 + 3u_3$.

</details>

**Bài tập 2.** Tìm một cơ sở của $W^\perp$ với $W = \operatorname{span}\{(1, 0, 1, 0), (0, 1, 0, 1)\}$ trong $\mathbb{R}^4$.

<details>
<summary>Đáp án</summary>

$W^\perp$ là nghiệm của $x_1 + x_3 = 0$, $x_2 + x_4 = 0$: cơ sở $(-1, 0, 1, 0)$, $(0, -1, 0, 1)$. Số chiều $2 + 2 = 4$.

</details>

**Bài tập 3.** Chứng minh: nếu $W_1 \subseteq W_2$ thì $W_2^\perp \subseteq W_1^\perp$.

<details>
<summary>Đáp án</summary>

Nếu $v$ vuông góc với mọi vector của $W_2$ thì nó vuông góc với mọi vector của tập nhỏ hơn $W_1$.

</details>

**Bài tập 4.** Trong $C[-\pi, \pi]$ với $\langle f, g \rangle = \int_{-\pi}^{\pi} fg$, kiểm tra $1, \cos x, \sin x$ đôi một trực giao và tính chuẩn của chúng.

<details>
<summary>Đáp án</summary>

$\int_{-\pi}^{\pi} \cos x\, dx = \int_{-\pi}^{\pi} \sin x\, dx = 0$, và $\int_{-\pi}^{\pi} \sin x \cos x\, dx = \tfrac{1}{2}\int_{-\pi}^{\pi} \sin 2x\, dx = 0$. Chuẩn: $\lVert 1 \rVert = \sqrt{2\pi}$, $\lVert \cos x \rVert = \lVert \sin x \rVert = \sqrt{\pi}$.

</details>

**Bài tập 5 (nâng cao).** Cho $A$ là ma trận $m \times n$. Chứng minh $\operatorname{Null}(A^T A) = \operatorname{Null} A$, rồi suy ra $\operatorname{rank}(A^T A) = \operatorname{rank} A$.

<details>
<summary>Đáp án</summary>

Nếu $Ax = 0$ thì $A^T A x = 0$. Ngược lại, nếu $A^T A x = 0$ thì $0 = x^T A^T A x = \lVert Ax \rVert^2$, nên $Ax = 0$. Hai ma trận cùng có $n$ cột và cùng không gian không, nên theo định lý hạng–số khuyết chúng cùng hạng. Kết quả này dùng ở Chương 08.

</details>

**Bài tập 6 (cơ bản).** Kiểm tra $u_1 = (1, 1, 1)$, $u_2 = (1, -1, 0)$, $u_3 = (1, 1, -2)$ lập thành một cơ sở trực giao của $\mathbb{R}^3$, rồi tìm toạ độ của $x = (4, 1, -2)$ theo cơ sở này mà không giải hệ phương trình.

<details markdown="1">
<summary>Đáp án</summary>

$u_1 \cdot u_2 = 0$, $u_1 \cdot u_3 = 0$, $u_2 \cdot u_3 = 0$, và $\lVert u_1 \rVert^2 = 3$, $\lVert u_2 \rVert^2 = 2$, $\lVert u_3 \rVert^2 = 6$. Các hệ số: $c_1 = \frac{4 + 1 - 2}{3} = 1$, $c_2 = \frac{4 - 1}{2} = \frac{3}{2}$, $c_3 = \frac{4 + 1 + 4}{6} = \frac{3}{2}$. Vậy $x = u_1 + \frac{3}{2}u_2 + \frac{3}{2}u_3$.

</details>

**Bài tập 7 (cơ bản).** Tìm một cơ sở của $W^\perp$ với $W = \operatorname{span}\{(1, 2, -1, 1),\ (0, 1, 1, -1)\} \subseteq \mathbb{R}^4$.

<details markdown="1">
<summary>Đáp án</summary>

$W^\perp$ là không gian nghiệm của hệ $x_1 + 2x_2 - x_3 + x_4 = 0$ và $x_2 + x_3 - x_4 = 0$. Đặt $x_3 = s, x_4 = t$ được $x_2 = t - s$ và $x_1 = -2(t - s) + s - t = 3s - 3t$. Cơ sở của $W^\perp$: $(3, -1, 1, 0)$ và $(-3, 1, 0, 1)$.

</details>

**Bài tập 8 (vận dụng).** Cho $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ -1 & -2 \end{bmatrix}$. Tìm cơ sở của $\operatorname{Col} A$ và $(\operatorname{Col} A)^\perp = \operatorname{Nul} A^T$, đồng thời kiểm tra $\dim(\operatorname{Col} A) + \dim(\operatorname{Col} A)^\perp = 3$.

<details markdown="1">
<summary>Đáp án</summary>

Cột 2 gấp đôi cột 1, nên $\operatorname{Col} A = \operatorname{span}\{(1, 2, -1)\}$ có chiều $1$. $(\operatorname{Col} A)^\perp$ gồm các vector $(y_1, y_2, y_3)$ thoả $y_1 + 2y_2 - y_3 = 0$, có cơ sở $(-2, 1, 0)$ và $(1, 0, 1)$, chiều $2$. Tổng số chiều $1 + 2 = 3$.

</details>

**Bài tập 9 (vận dụng).** Dùng điều kiện có nghiệm ($Ax = b$ có nghiệm $\iff b \perp \operatorname{Nul} A^T$), xác định điều kiện trên $b = (b_1, b_2, b_3)$ để hệ $x_1 + 2x_2 = b_1$, $2x_1 + 4x_2 = b_2$, $-x_1 - 2x_2 = b_3$ có nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

Từ Bài tập 8, $\operatorname{Nul} A^T = \operatorname{span}\{(-2, 1, 0), (1, 0, 1)\}$. Điều kiện $b \perp \operatorname{Nul} A^T$ cho $-2b_1 + b_2 = 0$ và $b_1 + b_3 = 0$, tức $b_2 = 2b_1$ và $b_3 = -b_1$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh mọi họ trực giao gồm các vector khác $0$ là $\{u_1, \dots, u_k\}$ trong không gian tích vô hướng $V$ đều độc lập tuyến tính.

<details markdown="1">
<summary>Đáp án</summary>

Giả sử $c_1 u_1 + \dots + c_k u_k = \mathbf{0}$. Lấy tích vô hướng hai vế với $u_j$: vì $\langle u_i, u_j \rangle = 0$ khi $i \ne j$, ta còn $c_j \lVert u_j \rVert^2 = 0$. Vì $u_j \ne \mathbf{0}$ nên $\lVert u_j \rVert^2 > 0$, suy ra $c_j = 0$ với mọi $j$.

</details>

**Bài tập 11 (nâng cao).** Với mọi không gian con $W$ của không gian tích vô hướng hữu hạn chiều $V$, chứng minh $(W^\perp)^\perp = W$.

<details markdown="1">
<summary>Đáp án</summary>

Mọi $w \in W$ vuông góc với mọi $z \in W^\perp$, nên $W \subseteq (W^\perp)^\perp$. Mặt khác, $\dim(W^\perp) = \dim V - \dim W$ và $\dim((W^\perp)^\perp) = \dim V - \dim(W^\perp) = \dim W$. Một không gian con nằm trong không gian khác cùng số chiều thì phải trùng nhau: $(W^\perp)^\perp = W$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Họ trực giao các vector khác $0$ thì độc lập tuyến tính.
- Theo cơ sở trực giao: $x = \sum_i \dfrac{\langle x, u_i \rangle}{\langle u_i, u_i \rangle} u_i$; theo cơ sở trực chuẩn, hệ số là $\langle x, u_i \rangle$.
- $W^\perp$ là không gian con, $\dim W + \dim W^\perp = \dim V$, $(W^\perp)^\perp = W$.
- $(\operatorname{Row} A)^\perp = \operatorname{Null} A$ và $(\operatorname{Col} A)^\perp = \operatorname{Null} A^T$.
</div>
