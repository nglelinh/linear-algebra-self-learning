---
layout: post
title: "Quá trình Gram–Schmidt"
chapter: '07'
order: 5
lang: vi
categories:
- chapter07
lesson_type: required
excerpt: "Biến một cơ sở bất kỳ thành cơ sở trực chuẩn bằng cách trừ dần các hình chiếu; phiên bản cải tiến ổn định hơn trên máy."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- áp dụng quá trình Gram–Schmidt để trực chuẩn hoá một cơ sở của $\mathbb{R}^n$ hoặc của một không gian hàm;
- giải thích vì sao các vectơ thu được căng cùng các không gian con $\operatorname{span}\{a_1, \dots, a_j\}$;
- phân biệt Gram–Schmidt cổ điển và cải tiến, và biết hiện tượng mất trực giao trên máy.

</div>

## Ví dụ mở đầu

Bài 07-03 và 07-04 cho thấy cơ sở trực chuẩn làm mọi thứ đơn giản: toạ độ là tích vô hướng, hình chiếu là tổng các hình chiếu lên từng vectơ. Nhưng các không gian con thường được cho bằng một cơ sở *không* trực giao, ví dụ mặt phẳng căng bởi $(1, 1, 0)$ và $(1, 0, 1)$. Làm sao "nắn" một cơ sở thành cơ sở trực chuẩn mà vẫn căng cùng không gian? Ý tưởng: giữ vectơ đầu, rồi lấy mỗi vectơ tiếp theo trừ đi phần của nó nằm trên các hướng đã có.

## Thuật toán

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Gram–Schmidt).** Cho $a_1, \dots, a_k$ độc lập tuyến tính trong không gian tích vô hướng $V$. Đặt

$$
v_1 = a_1, \qquad v_j = a_j - \sum_{i=1}^{j-1} \frac{\langle a_j, v_i \rangle}{\langle v_i, v_i \rangle}\, v_i \quad (j = 2, \dots, k),
$$

và $q_j = v_j / \lVert v_j \rVert$. Khi đó $q_1, \dots, q_k$ là họ trực chuẩn, và với mọi $j$,

$$
\operatorname{span}\{q_1, \dots, q_j\} = \operatorname{span}\{a_1, \dots, a_j\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Quy nạp theo $j$. Giả sử $v_1, \dots, v_{j-1}$ trực giao, khác $0$ và căng $W_{j-1} = \operatorname{span}\{a_1, \dots, a_{j-1}\}$. Theo Bài 07-04, tổng trong công thức là $\operatorname{proj}_{W_{j-1}} a_j$, nên $v_j = a_j - \operatorname{proj}_{W_{j-1}} a_j \in W_{j-1}^\perp$: $v_j$ trực giao với mọi $v_i$, $i < j$. Nếu $v_j = 0$ thì $a_j \in W_{j-1}$, trái với giả thiết độc lập. Cuối cùng $v_j$ là $a_j$ cộng một vectơ của $W_{j-1}$, nên $\operatorname{span}\{v_1, \dots, v_j\} = \operatorname{span}\{a_1, \dots, a_j\}$. Chia cho chuẩn không đổi không gian căng.
</div>

Hệ quả: mọi không gian tích vô hướng hữu hạn chiều đều có cơ sở trực chuẩn (áp dụng Gram–Schmidt cho một cơ sở bất kỳ).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Trực chuẩn hoá $a_1 = (1, 1, 0)$, $a_2 = (1, 0, 1)$, $a_3 = (0, 1, 1)$.

*Bước 1.* $v_1 = (1, 1, 0)$, $q_1 = \tfrac{1}{\sqrt{2}}(1, 1, 0)$.

*Bước 2.* $\langle a_2, q_1 \rangle = \tfrac{1}{\sqrt{2}}$, nên $v_2 = (1, 0, 1) - \tfrac{1}{2}(1, 1, 0) = \left(\tfrac{1}{2}, -\tfrac{1}{2}, 1\right)$. Chuẩn $\lVert v_2 \rVert = \sqrt{3/2}$, nên $q_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$.

*Bước 3.* $\langle a_3, q_1 \rangle = \tfrac{1}{\sqrt{2}}$ và $\langle a_3, q_2 \rangle = \tfrac{1}{\sqrt{6}}$, nên

$$
v_3 = (0, 1, 1) - \tfrac{1}{2}(1, 1, 0) - \tfrac{1}{6}(1, -1, 2) = \left(-\tfrac{2}{3}, \tfrac{2}{3}, \tfrac{2}{3}\right), \qquad q_3 = \tfrac{1}{\sqrt{3}}(-1, 1, 1).
$$

Kiểm tra: $q_1 \cdot q_2 = \tfrac{1}{\sqrt{12}}(1 - 1 + 0) = 0$, $q_1 \cdot q_3 = \tfrac{1}{\sqrt{6}}(-1 + 1) = 0$, $q_2 \cdot q_3 = \tfrac{1}{\sqrt{18}}(-1 - 1 + 2) = 0$.
</div>

Mẹo tính tay: có thể nhân $v_j$ với một số khác $0$ trước khi đi tiếp (ví dụ thay $v_2$ bằng $(1, -1, 2)$) để tránh phân số; tính trực giao không đổi.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (đa thức Legendre).** Trong không gian đa thức với $\langle p, q \rangle = \int_{-1}^1 p(x) q(x)\, dx$, áp dụng Gram–Schmidt cho $1, x, x^2$:

- $v_1 = 1$;
- $v_2 = x - \frac{\langle x, 1 \rangle}{\langle 1, 1 \rangle} \cdot 1 = x$, vì $\int_{-1}^1 x\, dx = 0$;
- $v_3 = x^2 - \frac{\langle x^2, 1 \rangle}{\langle 1, 1 \rangle} - \frac{\langle x^2, x \rangle}{\langle x, x \rangle} x = x^2 - \frac{2/3}{2} - 0 = x^2 - \tfrac{1}{3}$.

Các đa thức $1$, $x$, $x^2 - \tfrac{1}{3}$ (sai khác hằng số) là ba đa thức Legendre đầu tiên, dùng trong cầu phương Gauss và vật lý.
</div>

## Gram–Schmidt trên máy tính

Công thức ở Định lý 1 (Gram–Schmidt *cổ điển*) tính mọi hệ số $\langle a_j, q_i \rangle$ từ vectơ gốc $a_j$. Với số thực dấu phẩy động, khi các $a_j$ gần phụ thuộc tuyến tính, sai số làm tròn khiến các $q_j$ thu được không còn trực giao.

*Gram–Schmidt cải tiến* (modified) cho cùng kết quả trong số học chính xác, nhưng trừ từng hình chiếu một và dùng vectơ *đã được cập nhật* để tính hệ số tiếp theo:

```python
import numpy as np

def mgs(A):
    m, n = A.shape
    Q = np.zeros((m, n))
    for j in range(n):
        v = A[:, j].astype(float)
        for i in range(j):
            v -= (Q[:, i] @ v) * Q[:, i]   # cổ điển dùng A[:, j] thay cho v
        Q[:, j] = v / np.linalg.norm(v)
    return Q
```

Trên ma trận Hilbert $10 \times 10$, sai lệch $\max \lvert Q^TQ - I \rvert$ của Gram–Schmidt cổ điển xấp xỉ $1$ (mất trực giao hoàn toàn), của bản cải tiến khoảng $10^{-5}$, còn `numpy.linalg.qr` (dùng phép phản xạ Householder, Bài 07-07) khoảng $10^{-16}$. Trong thực hành, dùng thư viện; Gram–Schmidt là công cụ để hiểu và để tính tay.

## Ứng dụng: chuỗi Fourier

Trong $C[-\pi, \pi]$, các hàm $1, \cos x, \sin x, \cos 2x, \sin 2x, \dots$ đã trực giao (Bài tập 4, Bài 07-03), nên không cần Gram–Schmidt. Hình chiếu của $f$ lên không gian căng bởi $N$ hàm đầu là tổng Fourier riêng phần, với hệ số $\langle f, \cos kx \rangle / \langle \cos kx, \cos kx \rangle$. Khi một họ hàm cơ sở *không* trực giao (ví dụ $1, x, x^2, \dots$), Gram–Schmidt sinh ra họ trực giao như các đa thức Legendre ở Ví dụ 2.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter07/gram_schmidt.html" title="Minh hoạ: Gram–Schmidt từng bước" description="Bấm ▶ để trừ hình chiếu và chuẩn hoá từng vectơ; bảng eᵢ·eⱼ kiểm tra tính trực chuẩn." height="760px" %}

### Video ngắn: Gram–Schmidt từng bước

{% include reel.html src="gram-schmidt-steps.mp4" caption="a₁ = (1; 1; 0), a₂ = (1; 0; 1), a₃ = (0; 1; 1). Co a₁ được q₁; bỏ khỏi a₂ bóng của nó trên q₁ rồi co, được q₂; bỏ khỏi a₃ bóng trên q₁ và q₂ rồi co, được q₃. Các hệ số vừa trừ và độ dài phần dư xếp thành R tam giác trên: A = QR. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Trực chuẩn hoá $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$.

<details>
<summary>Đáp án</summary>

$q_1 = \tfrac{1}{\sqrt{3}}(1, 1, 1)$. $v_2 = (0,1,1) - \tfrac{2}{3}(1,1,1) = \left(-\tfrac{2}{3}, \tfrac{1}{3}, \tfrac{1}{3}\right)$, $q_2 = \tfrac{1}{\sqrt{6}}(-2, 1, 1)$. $v_3 = (0,0,1) - \tfrac{1}{3}(1,1,1) - \tfrac{1}{6}(-2,1,1) = \left(0, -\tfrac{1}{2}, \tfrac{1}{2}\right)$, $q_3 = \tfrac{1}{\sqrt{2}}(0, -1, 1)$.

</details>

**Bài tập 2.** Tìm cơ sở trực chuẩn của mặt phẳng $x_1 + x_2 + x_3 = 0$ trong $\mathbb{R}^3$.

<details>
<summary>Đáp án</summary>

Bắt đầu từ cơ sở $(1, -1, 0)$, $(1, 0, -1)$. $q_1 = \tfrac{1}{\sqrt{2}}(1, -1, 0)$; $v_2 = (1, 0, -1) - \tfrac{1}{2}(1, -1, 0) = \left(\tfrac{1}{2}, \tfrac{1}{2}, -1\right)$, $q_2 = \tfrac{1}{\sqrt{6}}(1, 1, -2)$.

</details>

**Bài tập 3.** Điều gì xảy ra nếu áp dụng Gram–Schmidt cho $(1, 2)$, $(2, 4)$, và vì sao?

<details>
<summary>Đáp án</summary>

$v_2 = (2, 4) - \tfrac{10}{5}(1, 2) = 0$, nên không chia được cho chuẩn. Hai vectơ phụ thuộc tuyến tính. Trong thực hành, gặp $v_j = 0$ (hoặc rất nhỏ) là dấu hiệu $a_j$ thuộc không gian căng bởi các vectơ trước, và ta bỏ $a_j$.

</details>

**Bài tập 4.** Trong $C[0, 1]$ với tích vô hướng tích phân, trực giao hoá $1, x$.

<details>
<summary>Đáp án</summary>

$v_1 = 1$, $v_2 = x - \frac{\langle x, 1 \rangle}{\langle 1, 1 \rangle} = x - \tfrac{1}{2}$. Chuẩn hoá: $\lVert x - \tfrac{1}{2} \rVert^2 = \int_0^1 (x - \tfrac12)^2 dx = \tfrac{1}{12}$, nên $q_2 = \sqrt{12}\,(x - \tfrac{1}{2})$.

</details>

**Bài tập 5 (lập trình).** So sánh Gram–Schmidt cổ điển, cải tiến và `numpy.linalg.qr` trên ma trận Hilbert $n \times n$ với $n = 6, 8, 10, 12$ qua đại lượng $\max \lvert Q^TQ - I \rvert$.

<details>
<summary>Đáp án</summary>

Sai lệch của bản cổ điển tăng rất nhanh theo $n$ (đến cỡ $1$ khi $n = 10$), bản cải tiến tăng tỷ lệ với số điều kiện của ma trận (cỡ $10^{-5}$ khi $n = 10$), còn Householder trong `numpy.linalg.qr` giữ ở mức $10^{-16}$ đến $10^{-15}$.

</details>

## Bài tập rèn luyện thêm: Trực chuẩn hóa Gram–Schmidt (10 bài)

1. Trực chuẩn hóa tập $\{(3, 4), (1, 0)\}$ trong $\mathbb{R}^2$.
2. Trực chuẩn hóa tập $\{(1, 1, 1), (0, 1, 1), (0, 0, 1)\}$ trong $\mathbb{R}^3$.
3. Tìm hình chiếu vuông góc của $(2, 1, 3)$ lên không gian con $W = \text{span}\{(1, 1, 0), (1, -1, 0)\}$.
4. Kiểm chứng hệ $\{q_1, q_2\}$ thu được từ Gram–Schmidt thỏa $q_1 \cdot q_2 = 0$ và $\lVert q_i\rVert = 1$.
5. Tìm một cơ sở trực chuẩn cho mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$.
6. Cho cơ sở trực chuẩn $\{q_1, q_2, q_3\}$ của $\mathbb{R}^3$. Viết công thức tọa độ của $v$ theo $\{q_i\}$.
7. Áp dụng Gram–Schmidt cho $\{(1, 0, 1, 0), (1, 1, 0, 0), (0, 1, 1, 0)\}$ trong $\mathbb{R}^4$.
8. Tại sao thứ tự các vectơ đầu vào trong Gram–Schmidt làm thay đổi các vectơ trực chuẩn đầu ra nhưng không đổi không gian sinh?
9. Trong Gram–Schmidt cổ điển (CGS) và Gram–Schmidt sửa đổi (MGS), cách nào ổn định hơn về mặt số học?
10. Chứng minh mọi tập trực giao gồm các vectơ khác $0$ đều độc lập tuyến tính.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $q_1 = (3/5, 4/5)$, $q_2 = (4/5, -3/5)$.
2. $q_1 = \tfrac{1}{\sqrt{3}}(1,1,1)$, $q_2 = \tfrac{1}{\sqrt{6}}(-2,1,1)$, $q_3 = \tfrac{1}{\sqrt{2}}(0,-1,1)$.
3. $(2, 1, 0)$ (vì $W$ chính là mặt phẳng $Oxy$).
4. Kiểm tra bằng tích vô hướng trực tiếp.
5. Lấy $\{(1, -1, 0), (1, 0, -1)\}$ rồi Gram–Schmidt: $\tfrac{1}{\sqrt{2}}(1,-1,0)$, $\tfrac{1}{\sqrt{6}}(1,1,-2)$.
6. $v = (v\cdot q_1)q_1 + (v\cdot q_2)q_2 + (v\cdot q_3)q_3$.
7. $q_1 = \tfrac{1}{\sqrt{2}}(1,0,1,0)$, $q_2 = \tfrac{1}{\sqrt{6}}(1,2,-1,0)$, $q_3 = \tfrac{1}{\sqrt{3}}(-1,1,1,0)$.
8. Tại bước $k$, $\text{span}\{q_1, \dots, q_k\} = \text{span}\{v_1, \dots, v_k\}$.
9. MGS ổn định hơn vì trừ hình chiếu tuần tự lên các vectơ vừa trực chuẩn hóa.
10. Lấy tích vô hướng của $\sum c_i v_i = 0$ với $v_j$ được $c_j \lVert v_j\rVert^2 = 0 \implies c_j = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Gram–Schmidt: $v_j = a_j - \sum_{i<j} \operatorname{proj}_{v_i} a_j$, $q_j = v_j / \lVert v_j \rVert$; mỗi bước trừ đi hình chiếu lên không gian đã dựng.
- $\operatorname{span}\{q_1, \dots, q_j\} = \operatorname{span}\{a_1, \dots, a_j\}$ với mọi $j$; mọi không gian hữu hạn chiều có cơ sở trực chuẩn.
- Gặp $v_j = 0$ nghĩa là $a_j$ phụ thuộc các vectơ trước.
- Trên máy: bản cổ điển mất trực giao, bản cải tiến tốt hơn, Householder tốt nhất.
</div>
