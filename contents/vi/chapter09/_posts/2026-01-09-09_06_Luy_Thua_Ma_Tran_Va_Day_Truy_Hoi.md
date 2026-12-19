---
layout: post
title: "Lũy thừa ma trận và dãy truy hồi"
chapter: '09'
order: 6
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Aᵏ = PDᵏP⁻¹; công thức Binet cho dãy Fibonacci, hành vi dài hạn theo trị riêng trội, và phép lặp luỹ thừa."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính $A^k$ bằng chéo hóa $A^k = PD^kP^{-1}$;
- viết dãy truy hồi tuyến tính dưới dạng $x_{k+1} = Ax_k$ và tìm công thức tường minh, ví dụ công thức Binet cho dãy Fibonacci;
- dự đoán hành vi dài hạn của $A^kx_0$ từ trị riêng trội, và cài đặt phép lặp lũy thừa.

</div>

## 1. Bài toán mở đầu

Dãy Fibonacci $0, 1, 1, 2, 3, 5, 8, \dots$ thoả hệ thức truy hồi $F_{k+2} = F_{k+1} + F_k$. Muốn tính $F_{100}$ bằng cách cộng lần lượt ta cần 99 phép cộng nối tiếp. Liệu có công thức trực tiếp cho $F_k$ mà không cần tính 99 số hạng trước đó? Ta hãy xếp hai số liên tiếp thành một vector:

$$
\begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}, \quad\text{nên}\quad \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}^k \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

**Câu hỏi:** Làm thế nào tính nhanh lũy thừa bậc $k$ của một ma trận $A$, và vì sao trị riêng lại quyết định cả công thức tường minh lẫn xu hướng dài hạn khi $k \to \infty$?

Câu hỏi về dãy số đã biến thành câu hỏi về lũy thừa ma trận $A^k$. Khi chéo hóa được $A = PDP^{-1}$, các cặp $P^{-1}P$ ở giữa triệt tiêu hàng loạt, biến phép nhân ma trận lặp lại thành lũy thừa từng trị riêng riêng lẻ $\lambda_i^k$.

## 2. Trực giác và Khám phá

### Trị riêng trội chi phối tương lai

Giả sử $\lvert\lambda_1\rvert > \lvert\lambda_2\rvert \ge \dots \ge \lvert\lambda_n\rvert$ ($\lambda_1$ gọi là *trị riêng trội*) và thành phần của $x_0$ theo $v_1$ khác $0$ ($c_1 \ne 0$). Khi đó

$$
A^kx_0 = \lambda_1^k\left[c_1v_1 + c_2\left(\tfrac{\lambda_2}{\lambda_1}\right)^kv_2 + \dots\right] \approx c_1\lambda_1^kv_1 \quad (k \text{ lớn}).
$$

Mọi vector ban đầu (với $c_1 \ne 0$) đều bị kéo quay dần về hướng $v_1$, và độ dài tăng (hoặc giảm) theo $\lvert\lambda_1\rvert^k$. Tốc độ hội tụ về hướng $v_1$ phụ thuộc vào tỷ số $\lvert\lambda_2/\lambda_1\rvert$.

### Tương tác: Lũy thừa ma trận hội tụ về vector riêng trội

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=power" title="Minh hoạ: lũy thừa ma trận hội tụ về vector riêng trội" description="Bấm +1 nhiều lần: hướng của Aᵏx tiến về vector riêng có ∣λ∣ lớn nhất." height="660px" %}

### Video ngắn: Lũy thừa ma trận và tỷ lệ vàng

{% include reel.html src="fibonacci-power.mp4" caption="Dãy Fibonacci ghép thành vector (Fₖ₊₁; Fₖ) = Aᵏ (1; 0) với A = [1 1; 1 0]. Các điểm dồn về hướng riêng (φ; 1), nằm xen kẽ hai bên và ngày càng sát; tỷ số Fₖ₊₁/Fₖ → φ ≈ 1,618. Phương trình đặc trưng λ² − λ − 1 = 0; phép lặp lũy thừa; công thức Binet Fₖ = (φᵏ − ψᵏ)/√5. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Lũy thừa qua chéo hóa).** Nếu $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ thì với mọi $k \ge 0$,

$$
A^k = PD^kP^{-1}, \qquad D^k = \operatorname{diag}(\lambda_1^k, \dots, \lambda_n^k).
$$

Tương đương: nếu $x_0 = c_1v_1 + \dots + c_nv_n$ theo cơ sở vector riêng thì $A^kx_0 = c_1\lambda_1^kv_1 + \dots + c_n\lambda_n^kv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A^2 = PDP^{-1}PDP^{-1} = PD^2P^{-1}$, và quy nạp: các cặp $P^{-1}P$ ở giữa triệt tiêu. Dạng thứ hai: $Av_i = \lambda_iv_i$ nên $A^kv_i = \lambda_i^kv_i$, rồi dùng tính tuyến tính.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép lặp lũy thừa).** Ý tưởng trội hóa dẫn đến thuật toán tìm trị riêng trội $\lambda_1$ và vector riêng $v_1$ chỉ bằng phép nhân ma trận với vector: bắt đầu từ $x_0$ bất kỳ, lặp $x_{k+1} = Ax_k / \lVert Ax_k \rVert$. Khi hội tụ, $x_k \approx v_1$ (đã chuẩn hóa) và thương Rayleigh $x_k^TAx_k \approx \lambda_1$.
</div>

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

<div class="content-box insight-box textbook-block" markdown="1">
**Tại sao phải chuẩn hóa ở mỗi bước?** Nếu không chia cho $\lVert Ax_k \rVert$ ở mỗi vòng lặp, khi $\lvert\lambda_1\rvert > 1$ các tọa độ sẽ tràn số (overflow), còn khi $\lvert\lambda_1\rvert < 1$ chúng sẽ tụt về $0$ (underflow) rất nhanh. Việc chuẩn hóa giữ $\lVert x_k \rVert = 1$ để chỉ theo dõi hướng hội tụ.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $A^k$ tường minh).** Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = PDP^{-1}$ ở Bài 09-04:

$$
A^k = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}\frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \cdot 5^k + 2^k & 5^k - 2^k \\ 2 \cdot 5^k - 2 \cdot 2^k & 5^k + 2 \cdot 2^k \end{bmatrix}.
$$

Kiểm tra với $k = 2$: $\tfrac{1}{3}\begin{bmatrix} 54 & 21 \\ 42 & 33 \end{bmatrix} = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix} = A^2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Công thức Binet cho dãy Fibonacci).** Ma trận $F = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ có $p(\lambda) = \lambda^2 - \lambda - 1$, trị riêng

$$
\varphi = \frac{1 + \sqrt{5}}{2} \approx 1{,}618, \qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0{,}618,
$$

với vector riêng $(\varphi, 1)$ và $(\psi, 1)$ (vì $F(\lambda, 1) = (\lambda + 1, \lambda) = \lambda(\lambda, 1)$ khi $\lambda^2 = \lambda + 1$). Viết $(1, 0) = \tfrac{1}{\sqrt{5}}\left[(\varphi, 1) - (\psi, 1)\right]$ (vì $\varphi - \psi = \sqrt{5}$). Theo Định lý 1,

$$
\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = \frac{1}{\sqrt{5}}\left[\varphi^k\begin{bmatrix} \varphi \\ 1 \end{bmatrix} - \psi^k\begin{bmatrix} \psi \\ 1 \end{bmatrix}\right], \quad\text{nên}\quad F_k = \frac{\varphi^k - \psi^k}{\sqrt{5}}.
$$

Vì $\lvert\psi\rvert < 1$, số hạng $\psi^k$ nhanh chóng không đáng kể: $F_k$ là số nguyên gần $\varphi^k/\sqrt{5}$ nhất, và $F_{k+1}/F_k \to \varphi$, tỷ lệ vàng.
</div>

## 5. Ứng dụng

**Phân bố dân cư dài hạn (Xích Markov).** Mỗi năm, $10\%$ dân thành phố chuyển về nông thôn và $20\%$ dân nông thôn chuyển lên thành phố. Với $x_k = (\text{thành phố}, \text{nông thôn})$: $x_{k+1} = Mx_k$, $M = \begin{bmatrix} 0{,}9 & 0{,}2 \\ 0{,}1 & 0{,}8 \end{bmatrix}$. Trị riêng $1$ với vector riêng $(2, 1)$ và $0{,}7$ với vector riêng $(1, -1)$. Vì $0{,}7^k \to 0$, mọi phân bố ban đầu đều tiến về tỷ lệ $2 : 1$: dài hạn, hai phần ba dân số sống ở thành phố, bất kể ban đầu thế nào. Đây là ví dụ kinh điển của xích Markov (Chương 13).

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tính $A^k$ với $A = \begin{bmatrix} 3 & 0 \\ 4 & 1 \end{bmatrix}$ bằng cách chéo hóa.
2. Viết dãy truy hồi $u_0 = 1$, $u_1 = 4$, $u_{k+2} = 4u_{k+1} - 3u_k$ dưới dạng ma trận và tìm công thức tường minh cho $u_k$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Trị riêng $3$ (vector riêng $(1, 2)$) và $1$ (vector riêng $(0, 1)$). Với $P = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \begin{bmatrix} 1 & 0 \\ -2 & 1 \end{bmatrix}$, ta được
   $$A^k = P\begin{bmatrix} 3^k & 0 \\ 0 & 1 \end{bmatrix}P^{-1} = \begin{bmatrix} 3^k & 0 \\ 2(3^k - 1) & 1 \end{bmatrix}.$$
2. Ma trận chuyển $A = \begin{bmatrix} 4 & -3 \\ 1 & 0 \end{bmatrix}$ có $p_A(\lambda) = \lambda^2 - 4\lambda + 3 = (\lambda - 3)(\lambda - 1)$, nên $u_k = \alpha 3^k + \beta$. Từ $u_0 = \alpha + \beta = 1$ và $u_1 = 3\alpha + \beta = 4$ suy ra $\alpha = 3/2, \beta = -1/2$, tức $u_k = \frac{3^{k+1} - 1}{2}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Khi thực hiện phép lặp lũy thừa trên ma trận $A$ có trị riêng $\lambda_1 = -6, \lambda_2 = 3, \lambda_3 = 1$, dãy vector $x_k = A^k x_0 / \lVert A^k x_0 \rVert$ có hội tụ không, hay đổi dấu qua lại ở mỗi bước? Thương Rayleigh $x_k^T A x_k$ có hội tụ về $-6$ không?
4. Trong bài toán phân bố dân cư $x_{k+1} = Mx_k$, tại sao tổng số dân $x_{k,1} + x_{k,2}$ không đổi qua mọi bước $k$, và điều đó liên quan gì đến trị riêng $\lambda = 1$?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Hướng của $A^k x_0$ tiến về đường thẳng sinh bởi $v_1$, nhưng vì $\lambda_1 = -6 < 0$ nên $x_k$ **đảo dấu qua lại** ($v_1 \leftrightarrow -v_1$) ở mỗi bước. Tuy nhiên thương Rayleigh $x_k^T A x_k = (-x_k)^T A (-x_k)$ không đổi dấu khi đổi dấu $x_k$, nên nó vẫn hội tụ về $\lambda_1 = -6$!
4. Tổng số dân là $(1, 1) \cdot x_{k+1} = \mathbf{1}^T M x_k$. Vì tổng mỗi cột của $M$ bằng $1$ ($\mathbf{1}^T M = \mathbf{1}^T$, tức $M^T \mathbf{1} = \mathbf{1}$), nên $\mathbf{1}^T M x_k = \mathbf{1}^T x_k$. Do $M^T$ có trị riêng $1$, nên $M$ cũng có trị riêng $1$ (trạng thái dừng).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng nếu $A = PDP^{-1}$ là ma trận đối xứng hoặc bất kỳ ma trận chéo hóa được nào thoả $\lvert \lambda_i \rvert < 1$ với mọi $i$, thì $\lim_{k \to \infty} A^k x_0 = 0$ với mọi $x_0 \in \mathbb{R}^n$.
6. Cho $A$ có hai trị riêng thực $\lambda_1, \lambda_2$ với $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$. Nếu $A$ khả nghịch, phép lặp lũy thừa áp dụng cho $A^{-1}$ sẽ hội tụ về trị riêng nào của $A$? Giải thích ý nghĩa (đây là nền tảng của *phép lặp nghịch đảo*).

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Viết $x_0 = \sum_{i=1}^n c_i v_i$ theo cơ sở vector riêng. Khi đó $A^k x_0 = \sum_{i=1}^n c_i \lambda_i^k v_i$. Vì $\lvert\lambda_i\rvert < 1 \implies \lim_{k\to\infty} \lambda_i^k = 0$ với từng $i$, suy ra $\lim_{k\to\infty} A^k x_0 = 0$.
6. Các trị riêng của $A^{-1}$ là $\lambda_1^{-1}$ và $\lambda_2^{-1}$ (với cùng vector riêng). Vì $\lvert\lambda_1\rvert > \lvert\lambda_2\rvert \implies \lvert\lambda_2^{-1}\rvert > \lvert\lambda_1^{-1}\rvert$, nên phép lặp lũy thừa trên $A^{-1}$ sẽ hội tụ về $\lambda_2^{-1}$, tức tìm ra trị riêng **nhỏ nhất** theo trị tuyệt đối của $A$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Hai ma trận $A$ và $B$ có cùng trị riêng trội $\lambda_1 = 10$. Trị riêng thứ hai của $A$ là $\lambda_2 = 9{,}9$, còn của $B$ là $\lambda_2 = 2$. Nếu dùng phép lặp lũy thừa để tìm $\lambda_1$, ma trận nào hội tụ nhanh hơn hẳn, và khi tính $A^{100} x_0$ ta cần cẩn thận điều gì hơn?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Ma trận $B$ hội tụ nhanh hơn hẳn: tỷ số hội tụ của $B$ là $\lvert 2/10 \rvert = 0{,}2$ (sau 10 bước sai số giảm $0{,}2^{10} \approx 10^{-7}$), trong khi của $A$ là $\lvert 9{,}9/10 \rvert = 0{,}99$ (sau 100 bước $0{,}99^{100} \approx 0{,}366$, hướng $v_2$ vẫn còn rất đáng kể!). Do đó với $A$, ngay cả khi $k = 100$, thành phần theo $v_2$ chưa tắt hẳn và phép lặp lũy thừa đơn giản hội tụ rất chậm.

</details>

### Bậc 5: Khám phá mở rộng

8. Xét dãy *Tribonacci* định nghĩa bởi $T_0 = 0, T_1 = 0, T_2 = 1$ và $T_{k+3} = T_{k+2} + T_{k+1} + T_k$. Hãy viết dãy này dưới dạng $x_{k+1} = A x_k$ với một ma trận $A$ cỡ $3 \times 3$, lập đa thức đặc trưng của $A$, và dự đoán giới hạn tỷ số $\lim_{k\to\infty} T_{k+1}/T_k$ (hằng số Tribonacci).

**Luyện tập thêm.**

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

**Bài tập 4 (lập trình).** Cài đặt phép lặp lũy thừa và so với `numpy.linalg.eig` trên $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Thuật toán hội tụ nhanh cỡ nào, và vì sao?

<details>
<summary>Đáp án</summary>

Thuật toán hội tụ về $\lambda_1 = 4$, $v_1 = \tfrac{1}{\sqrt3}(1,1,1)$, cùng kết quả với `eig`. Sai số hướng giảm theo $(1/4)^k$ vì $\lambda_2 = 1$: rất nhanh, khoảng 25 bước cho 15 chữ số.

</details>

**Bài tập 5 (nâng cao).** Chứng minh $F_{k+1}F_{k-1} - F_k^2 = (-1)^k$ (đẳng thức Cassini) bằng định thức.

<details>
<summary>Đáp án</summary>

Bằng quy nạp, $F^k = \begin{bmatrix} F_{k+1} & F_k \\ F_k & F_{k-1} \end{bmatrix}$. Lấy định thức hai vế: $F_{k+1}F_{k-1} - F_k^2 = (\det F)^k = (-1)^k$.

</details>

**Bài tập 6.** Tính $A^k$ với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ bằng cách chéo hóa.

<details markdown="1">
<summary>Đáp án</summary>

Từ Bài tập 6 Bài 09-02: $\lambda_1 = 5$ với $v_1 = (1, 1)$ và $\lambda_2 = 2$ với $v_2 = (1, -2)$. Đặt $P = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}$, $P^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$, ta được
$$A^k = P\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}P^{-1} = \frac{1}{3}\begin{bmatrix} 2\cdot 5^k + 2^k & 5^k - 2^k \\ 2\cdot 5^k - 2\cdot 2^k & 5^k + 2\cdot 2^k \end{bmatrix}.$$

</details>

**Bài tập 7.** Tìm công thức tường minh cho dãy truy hồi $x_0 = 2$, $x_1 = 5$, $x_{k+2} = 3x_{k+1} - 2x_k$ bằng phương pháp ma trận.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận chuyển là $A = \begin{bmatrix} 3 & -2 \\ 1 & 0 \end{bmatrix}$ với $p_A(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 2)(\lambda - 1)$. Do đó $x_k = \alpha 2^k + \beta 1^k$. Từ $x_0 = \alpha + \beta = 2$ và $x_1 = 2\alpha + \beta = 5$ suy ra $\alpha = 3, \beta = -1$, tức $x_k = 3 \cdot 2^k - 1$.

</details>

**Bài tập 8.** Cho $M = \begin{bmatrix} 0{,}8 & 0{,}3 \\ 0{,}2 & 0{,}7 \end{bmatrix}$ và $x_0 = \begin{bmatrix} 100 \\ 0 \end{bmatrix}$. Tìm $x_k = M^k x_0$ và $\lim_{k \to \infty} x_k$.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} M = 1{,}5$, $\det M = 0{,}5$, nên trị riêng là $\lambda_1 = 1$ với $v_1 = (3, 2)$ và $\lambda_2 = 0{,}5$ với $v_2 = (1, -1)$. Phân tích $x_0 = 20 v_1 + 40 v_2$, suy ra
$$x_k = 20\begin{bmatrix} 3 \\ 2 \end{bmatrix} + 40(0{,}5)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix} \xrightarrow{k \to \infty} \begin{bmatrix} 60 \\ 40 \end{bmatrix}.$$

</details>

**Bài tập 9.** Cho $A = \begin{bmatrix} 5 & 2 \\ 2 & 5 \end{bmatrix}$. Tìm trị riêng trội và tốc độ hội tụ $\lvert \lambda_2 / \lambda_1 \rvert$ của phép lặp lũy thừa. Điều gì xảy ra nếu ta khởi tạo đúng vector $x_0 = (1, -1)$?

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng là $\lambda_1 = 7$ với $v_1 = (1, 1)$ và $\lambda_2 = 3$ với $v_2 = (1, -1)$. Trị riêng trội là $7$ và tốc độ hội tụ theo $\lvert\lambda_2/\lambda_1\rvert = 3/7$. Nếu $x_0 = (1, -1) = v_2$ (thành phần theo $v_1$ bằng $0$), thì $A^k x_0 = 3^k(1, -1)$ luôn giữ hướng $v_2$ và phép lặp không hội tụ về $v_1$ (trừ khi sai số làm tròn đưa vào thành phần $v_1$).

</details>

**Bài tập 10.** Viết hệ $x_{k+1} = 2x_k + 3y_k$, $y_{k+1} = x_k + 4y_k$ dưới dạng ma trận $v_{k+1} = Av_k$ và tìm giới hạn tỷ số $x_k / y_k$ khi $k \to \infty$ với $v_0 = (1, 0)$.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix}$ có $\operatorname{tr} A = 6$, $\det A = 5$, nên trị riêng là $\lambda_1 = 5$ với $v_1 = (1, 1)$ và $\lambda_2 = 1$ với $v_2 = (-3, 1)$. Vì $v_0 = \frac{1}{4}v_1 - \frac{1}{4}v_2$ có thành phần khác $0$ theo $v_1$, khi $k \to \infty$ thì $v_k \approx \frac{1}{4} 5^k (1, 1)$, nên $\lim_{k \to \infty} x_k / y_k = 1$.

</details>

**Bài tập 11 (nâng cao).** Giả sử $A$ chéo hóa được và mọi trị riêng $\lambda_i$ đều thoả $\lvert \lambda_i \rvert < 1$. Chứng minh $\lim_{k \to \infty} A^k = 0$ và chuỗi ma trận $\sum_{k=0}^\infty A^k$ hội tụ về $(I - A)^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó $A^k = PD^kP^{-1} \to 0$ vì $\lambda_i^k \to 0$ với mọi $i$. Hơn nữa, $I - A = P(I - D)P^{-1}$ khả nghịch (vì $1 - \lambda_i \ne 0$), và
$$\sum_{k=0}^{m-1} A^k = P\left(\sum_{k=0}^{m-1} D^k\right)P^{-1} \xrightarrow{m \to \infty} P(I - D)^{-1}P^{-1} = (I - A)^{-1}.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $A^k = PD^kP^{-1}$; theo cơ sở vector riêng, $A^kx_0 = \sum c_i\lambda_i^kv_i$.
- Dãy truy hồi tuyến tính viết được thành $x_{k+1} = Ax_k$; Fibonacci cho công thức Binet $F_k = (\varphi^k - \psi^k)/\sqrt5$.
- Dài hạn, $A^kx_0$ quay về hướng vector riêng trội với tốc độ $\lvert\lambda_2/\lambda_1\rvert^k$.
- Phép lặp lũy thừa tìm trị riêng trội chỉ bằng phép nhân ma trận với vector.
</div>
