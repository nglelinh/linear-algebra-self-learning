---
layout: post
title: "Lũy thừa ma trận và dãy truy hồi"
chapter: '09'
order: 6
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Aᵏ = PDᵏP⁻¹; công thức Binet cho dãy Fibonacci, hành vi dài hạn theo trị riêng trội, và phép lặp luỹ thừa."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính $A^k$ bằng chéo hoá $A^k = PD^kP^{-1}$;
- viết dãy truy hồi tuyến tính dưới dạng $x_{k+1} = Ax_k$ và tìm công thức tường minh, ví dụ công thức Binet cho dãy Fibonacci;
- dự đoán hành vi dài hạn của $A^kx_0$ từ trị riêng trội, và cài đặt phép lặp luỹ thừa.

</div>

## Ví dụ mở đầu

Dãy Fibonacci $0, 1, 1, 2, 3, 5, 8, \dots$ thoả $F_{k+2} = F_{k+1} + F_k$. Tính $F_{100}$ bằng cách cộng lần lượt cần 99 phép cộng; còn có công thức nào trực tiếp không? Viết hai số liên tiếp thành một vectơ:

$$
\begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}, \quad\text{nên}\quad \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}^k \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

Câu hỏi về dãy số thành câu hỏi về luỹ thừa ma trận. Và luỹ thừa của ma trận chéo hoá được thì dễ.

## Luỹ thừa qua chéo hoá

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ thì với mọi $k \ge 0$,

$$
A^k = PD^kP^{-1}, \qquad D^k = \operatorname{diag}(\lambda_1^k, \dots, \lambda_n^k).
$$

Tương đương: nếu $x_0 = c_1v_1 + \dots + c_nv_n$ theo cơ sở vectơ riêng thì $A^kx_0 = c_1\lambda_1^kv_1 + \dots + c_n\lambda_n^kv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A^2 = PDP^{-1}PDP^{-1} = PD^2P^{-1}$, và quy nạp: các cặp $P^{-1}P$ ở giữa triệt tiêu. Dạng thứ hai: $Av_i = \lambda_iv_i$ nên $A^kv_i = \lambda_i^kv_i$, rồi dùng tính tuyến tính.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = PDP^{-1}$ ở Bài 09-04:

$$
A^k = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}\frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \cdot 5^k + 2^k & 5^k - 2^k \\ 2 \cdot 5^k - 2 \cdot 2^k & 5^k + 2 \cdot 2^k \end{bmatrix}.
$$

Kiểm tra với $k = 2$: $\tfrac{1}{3}\begin{bmatrix} 54 & 21 \\ 42 & 33 \end{bmatrix} = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix} = A^2$.
</div>

## Công thức Binet

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Fibonacci).** Ma trận $F = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ có $p(\lambda) = \lambda^2 - \lambda - 1$, trị riêng

$$
\varphi = \frac{1 + \sqrt{5}}{2} \approx 1{,}618, \qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0{,}618,
$$

với vectơ riêng $(\varphi, 1)$ và $(\psi, 1)$ (vì $F(\lambda, 1) = (\lambda + 1, \lambda) = \lambda(\lambda, 1)$ khi $\lambda^2 = \lambda + 1$). Viết $(1, 0) = \tfrac{1}{\sqrt{5}}\left[(\varphi, 1) - (\psi, 1)\right]$ (vì $\varphi - \psi = \sqrt{5}$). Theo Định lý 1,

$$
\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \frac{1}{\sqrt{5}}\left[\varphi^k\begin{bmatrix} \varphi \\ 1 \end{bmatrix} - \psi^k\begin{bmatrix} \psi \\ 1 \end{bmatrix}\right], \quad\text{nên}\quad F_k = \frac{\varphi^k - \psi^k}{\sqrt{5}}.
$$

Vì $\lvert\psi\rvert < 1$, số hạng $\psi^k$ nhanh chóng không đáng kể: $F_k$ là số nguyên gần $\varphi^k/\sqrt{5}$ nhất, và $F_{k+1}/F_k \to \varphi$, tỷ lệ vàng.
</div>

## Hành vi dài hạn và trị riêng trội

Giả sử $\lvert\lambda_1\rvert > \lvert\lambda_2\rvert \ge \dots \ge \lvert\lambda_n\rvert$ ($\lambda_1$ là *trị riêng trội*) và $c_1 \ne 0$. Khi đó

$$
A^kx_0 = \lambda_1^k\left[c_1v_1 + c_2\left(\tfrac{\lambda_2}{\lambda_1}\right)^kv_2 + \dots\right] \approx c_1\lambda_1^kv_1 \quad (k \text{ lớn}).
$$

Mọi vectơ ban đầu (với $c_1 \ne 0$) đều quay dần về hướng $v_1$, và độ dài tăng (hay giảm) theo $\lvert\lambda_1\rvert^k$. Tốc độ hội tụ về hướng $v_1$ phụ thuộc tỷ số $\lvert\lambda_2/\lambda_1\rvert$.

**Phép lặp luỹ thừa.** Ý tưởng trên cho một thuật toán tìm trị riêng trội: bắt đầu từ $x_0$ bất kỳ, lặp $x_{k+1} = Ax_k / \lVert Ax_k \rVert$. Khi hội tụ, $x_k \approx v_1$ (đã chuẩn hoá) và $x_k^TAx_k \approx \lambda_1$.

```python
import numpy as np

def power_iteration(A, steps=50):
    x = np.random.rand(A.shape[0])
    for _ in range(steps):
        x = A @ x
        x /= np.linalg.norm(x)
    return x @ A @ x, x
```

Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, sáu bước từ $x_0 = e_1$ đã cho ước lượng $\lambda_1 \approx 5{,}003$; sai số giảm theo $(2/5)^k$.

## Ứng dụng: phân bố dài hạn

Mỗi năm, $10\%$ dân thành phố chuyển về nông thôn và $20\%$ dân nông thôn chuyển lên thành phố. Với $x_k = (\text{thành phố}, \text{nông thôn})$: $x_{k+1} = Mx_k$, $M = \begin{bmatrix} 0{,}9 & 0{,}2 \\ 0{,}1 & 0{,}8 \end{bmatrix}$. Trị riêng $1$ với vectơ riêng $(2, 1)$ và $0{,}7$ với vectơ riêng $(1, -1)$. Vì $0{,}7^k \to 0$, mọi phân bố ban đầu đều tiến về tỷ lệ $2 : 1$: dài hạn, hai phần ba dân số sống ở thành phố, bất kể ban đầu thế nào. Đây là ví dụ về xích Markov (Chương 13).

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=power" title="Minh hoạ: luỹ thừa ma trận hội tụ về vectơ riêng trội" description="Bấm +1 nhiều lần: hướng của Aᵏx tiến về vectơ riêng có ∣λ∣ lớn nhất." height="660px" %}

### Video ngắn: Lũy thừa ma trận và tỷ lệ vàng

{% include reel.html src="fibonacci-power.mp4" caption="Dãy Fibonacci ghép thành vectơ (Fₖ₊₁; Fₖ) = Aᵏ (1; 0) với A = [1 1; 1 0]. Các điểm dồn về hướng riêng (φ; 1), nằm xen kẽ hai bên và ngày càng sát; tỷ số Fₖ₊₁/Fₖ → φ ≈ 1,618. Phương trình đặc trưng λ² − λ − 1 = 0; phép lặp luỹ thừa; công thức Binet Fₖ = (φᵏ − ψᵏ)/√5. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Tính $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}^k$.

<details>
<summary>Đáp án</summary>

Từ Bài tập 1 Bài 09-04: $A^k = \tfrac{1}{2}\begin{bmatrix} 3^k + (-1)^k & 3^k - (-1)^k \\ 3^k - (-1)^k & 3^k + (-1)^k \end{bmatrix}$.

</details>

**Bài tập 2.** Với $M$ ở phần Ứng dụng, tìm $\lim_{k \to \infty} M^k$.

<details>
<summary>Đáp án</summary>

$M^k = P\operatorname{diag}(1, 0{,}7^k)P^{-1}$ với $P = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$, nên $M^k \to P\operatorname{diag}(1, 0)P^{-1} = \tfrac{1}{3}\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$. Mọi cột đều là phân bố dừng $(\tfrac23, \tfrac13)$.

</details>

**Bài tập 3.** Tìm công thức tường minh cho dãy $a_0 = 0$, $a_1 = 1$, $a_{k+2} = 5a_{k+1} - 6a_k$.

<details>
<summary>Đáp án</summary>

Ma trận $\begin{bmatrix} 5 & -6 \\ 1 & 0 \end{bmatrix}$ có $p(\lambda) = \lambda^2 - 5\lambda + 6$, trị riêng $3$, $2$. Nên $a_k = \alpha 3^k + \beta 2^k$; từ $a_0 = 0$, $a_1 = 1$ được $\alpha = 1$, $\beta = -1$: $a_k = 3^k - 2^k$.

</details>

**Bài tập 4 (lập trình).** Cài đặt phép lặp luỹ thừa và so với `numpy.linalg.eig` trên $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Thuật toán hội tụ nhanh cỡ nào, và vì sao?

<details>
<summary>Đáp án</summary>

Thuật toán hội tụ về $\lambda_1 = 4$, $v_1 = \tfrac{1}{\sqrt3}(1,1,1)$, cùng kết quả với `eig`. Sai số hướng giảm theo $(1/4)^k$ vì $\lambda_2 = 1$: rất nhanh, khoảng 25 bước cho 15 chữ số.

</details>

**Bài tập 5 (nâng cao).** Chứng minh $F_{k+1}F_{k-1} - F_k^2 = (-1)^k$ (đẳng thức Cassini) bằng định thức.

<details>
<summary>Đáp án</summary>

Bằng quy nạp, $F^k = \begin{bmatrix} F_{k+1} & F_k \\ F_k & F_{k-1} \end{bmatrix}$. Lấy định thức hai vế: $F_{k+1}F_{k-1} - F_k^2 = (\det F)^k = (-1)^k$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $A^k = PD^kP^{-1}$; theo cơ sở vectơ riêng, $A^kx_0 = \sum c_i\lambda_i^kv_i$.
- Dãy truy hồi tuyến tính viết được thành $x_{k+1} = Ax_k$; Fibonacci cho công thức Binet $F_k = (\varphi^k - \psi^k)/\sqrt5$.
- Dài hạn, $A^kx_0$ quay về hướng vectơ riêng trội với tốc độ $\lvert\lambda_2/\lambda_1\rvert^k$.
- Phép lặp luỹ thừa tìm trị riêng trội chỉ bằng phép nhân ma trận với vectơ.
</div>
