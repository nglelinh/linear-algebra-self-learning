---
layout: post
title: "Hệ phương trình vi phân tuyến tính x′ = Ax"
chapter: '09'
order: 7
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Giải x′ = Ax bằng vectơ riêng: x(t) = Σ cᵢ e^{λᵢt} vᵢ; phân loại điểm cân bằng (nút, yên ngựa, xoáy, tâm) theo trị riêng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải hệ $x' = Ax$ với $A$ chéo hoá được bằng công thức $x(t) = \sum c_ie^{\lambda_it}v_i$;
- tìm các hệ số $c_i$ từ điều kiện đầu và viết $e^{At} = Pe^{Dt}P^{-1}$;
- phân loại điểm cân bằng $x = 0$ của hệ $2 \times 2$ (nút, yên ngựa, xoáy, tâm) và tính ổn định theo trị riêng.

</div>

## Ví dụ mở đầu

Hai phòng thông nhau, nhiệt độ (so với ngoài trời) là $x_1(t)$ và $x_2(t)$. Mỗi phòng mất nhiệt ra ngoài và trao đổi nhiệt với phòng kia:

$$
x_1' = -2x_1 + x_2, \qquad x_2' = x_1 - 2x_2, \qquad\text{tức}\qquad x' = Ax,\ A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}.
$$

Hai phương trình ràng buộc nhau. Nhưng với một phương trình $x' = \lambda x$, ta biết nghiệm $x = ce^{\lambda t}$. Nếu chuyển sang toạ độ riêng của $A$ (Bài 09-04), hệ tách thành hai phương trình như vậy.

## Nghiệm bằng vectơ riêng

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $Av = \lambda v$ thì $x(t) = e^{\lambda t}v$ là nghiệm của $x' = Ax$. Nếu $A$ chéo hoá được với các cặp riêng $(\lambda_i, v_i)$, mọi nghiệm có dạng

$$
x(t) = c_1e^{\lambda_1t}v_1 + \dots + c_ne^{\lambda_nt}v_n,
$$

với các hằng số $c_i$ xác định bởi $x(0) = c_1v_1 + \dots + c_nv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\frac{d}{dt}(e^{\lambda t}v) = \lambda e^{\lambda t}v = e^{\lambda t}Av = A(e^{\lambda t}v)$. Tổ hợp tuyến tính của các nghiệm là nghiệm. Ngược lại, cho nghiệm $x(t)$, đặt $y = P^{-1}x$; khi đó $y' = P^{-1}APy = Dy$, tức $y_i' = \lambda_iy_i$, nên $y_i = c_ie^{\lambda_it}$ và $x = Py$ có đúng dạng trên.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ có trị riêng $-1$ với $v_1 = (1, 1)$ và $-3$ với $v_2 = (1, -1)$. Với $x(0) = (3, 1)$: $c_1(1,1) + c_2(1,-1) = (3, 1)$ cho $c_1 = 2$, $c_2 = 1$. Vậy

$$
x(t) = 2e^{-t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{-3t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Hiệu nhiệt độ hai phòng $x_1 - x_2 = 2e^{-3t}$ tắt nhanh; nhiệt độ trung bình $\tfrac12(x_1 + x_2) = 2e^{-t}$ giảm chậm hơn. Sau ít phút hai phòng gần như cùng nhiệt độ, rồi cùng nguội dần.
</div>

## Hàm mũ ma trận

Với phương trình vô hướng, nghiệm là $x(t) = e^{at}x(0)$. Với hệ, định nghĩa

$$
e^{At} = I + At + \frac{(At)^2}{2!} + \frac{(At)^3}{3!} + \cdots.
$$

Chuỗi này luôn hội tụ, và $x(t) = e^{At}x(0)$ là nghiệm duy nhất của $x' = Ax$ với điều kiện đầu cho trước. Nếu $A = PDP^{-1}$ thì $(At)^k = PD^kt^kP^{-1}$, nên

$$
e^{At} = Pe^{Dt}P^{-1}, \qquad e^{Dt} = \operatorname{diag}(e^{\lambda_1t}, \dots, e^{\lambda_nt}).
$$

## Phân loại điểm cân bằng

Điểm $x = 0$ luôn là điểm cân bằng của $x' = Ax$. Với $A$ cỡ $2 \times 2$, dáng điệu các quỹ đạo quanh $0$ (bức tranh pha) được quyết định bởi hai trị riêng:

- **Hai trị riêng thực cùng dấu âm**: *nút ổn định*. Mọi quỹ đạo đi vào $0$, cuối cùng tiếp xúc với hướng của trị riêng có $\lvert\lambda\rvert$ nhỏ hơn (Ví dụ 1: hướng $(1, 1)$).
- **Hai trị riêng thực cùng dấu dương**: *nút không ổn định*, các quỹ đạo đi ra xa.
- **Hai trị riêng thực trái dấu**: *điểm yên ngựa*. Quỹ đạo đi vào theo hướng của trị riêng âm và đi ra theo hướng của trị riêng dương; hầu hết nghiệm ra vô cùng.
- **Cặp phức $a \pm bi$, $a < 0$**: *xoáy ổn định*, quỹ đạo xoắn ốc vào $0$ (dao động tắt dần, Bài 09-05).
- **Cặp phức $a \pm bi$, $a > 0$**: *xoáy không ổn định*.
- **Cặp thuần ảo $\pm bi$**: *tâm*, quỹ đạo là các elip khép kín (dao động không tắt).

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ổn định).** Mọi nghiệm của $x' = Ax$ tiến về $0$ khi $t \to \infty$ khi và chỉ khi mọi trị riêng của $A$ có phần thực âm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp chéo hoá được).** Với $\lambda = a + bi$, $\lvert e^{\lambda t} \rvert = e^{at}$, tiến về $0$ khi và chỉ khi $a < 0$. Nếu mọi phần thực âm, mọi số hạng $c_ie^{\lambda_it}v_i$ tiến về $0$. Nếu một trị riêng có phần thực $\ge 0$, nghiệm $e^{\lambda t}v$ (hoặc phần thực của nó) không tiến về $0$.
</div>

So sánh với Bài 09-06: với hệ rời rạc $x_{k+1} = Ax_k$, điều kiện ổn định là $\lvert\lambda_i\rvert < 1$; với hệ liên tục $x' = Ax$, điều kiện là $\operatorname{Re}\lambda_i < 0$. Liên hệ: $e^{\lambda}$ có môđun nhỏ hơn 1 đúng khi $\operatorname{Re}\lambda < 0$.

## Ứng dụng: lò xo có giảm chấn

Một vật nặng gắn lò xo có giảm chấn thoả $y'' + 2\zeta y' + y = 0$. Đặt $x = (y, y')$ được $x' = \begin{bmatrix} 0 & 1 \\ -1 & -2\zeta \end{bmatrix}x$, với trị riêng $-\zeta \pm \sqrt{\zeta^2 - 1}$. Khi $\zeta = 0$: tâm (dao động mãi); $0 < \zeta < 1$: xoáy ổn định (dao động tắt dần, như giảm xóc ô tô hơi mềm); $\zeta > 1$: nút ổn định (trở về cân bằng không dao động, như cánh cửa có tay đẩy hơi). Kỹ sư thiết kế giảm xóc chọn $\zeta$ gần $1$ để vật về cân bằng nhanh nhất mà không nảy.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/pha.html?preset=saddle" title="Minh hoạ: bức tranh pha của x′ = Ax" description="Chọn nút, yên ngựa, xoáy, tâm; bấm vào hình để thả điểm ban đầu." height="640px" %}

## Bài tập

**Bài tập 1.** Giải $x' = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}x$, $x(0) = (2, 0)$. Phân loại điểm cân bằng.

<details>
<summary>Đáp án</summary>

Trị riêng $3$ với $(1, 1)$ và $-1$ với $(1, -1)$. $x(0) = (1,1) + (1,-1)$, nên $x(t) = e^{3t}(1, 1) + e^{-t}(1, -1)$. Hai trị riêng trái dấu: điểm yên ngựa, không ổn định.

</details>

**Bài tập 2.** Phân loại điểm cân bằng của $x' = Ax$ với (a) $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$; (b) $A = \begin{bmatrix} -1 & -2 \\ 2 & -1 \end{bmatrix}$; (c) $A = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

(a) $\lambda^2 + 4 = 0$, $\lambda = \pm 2i$: tâm. (b) $\lambda = -1 \pm 2i$: xoáy ổn định. (c) $\lambda = 3, 1$: nút không ổn định.

</details>

**Bài tập 3.** Tính $e^{At}$ với $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 P$, $e^{At} = \tfrac{1}{2}\begin{bmatrix} e^{-t} + e^{-3t} & e^{-t} - e^{-3t} \\ e^{-t} - e^{-3t} & e^{-t} + e^{-3t} \end{bmatrix}$.

</details>

**Bài tập 4.** Với ma trận $2 \times 2$, chứng minh: $x = 0$ ổn định (mọi nghiệm về $0$) khi và chỉ khi $\operatorname{tr} A < 0$ và $\det A > 0$.

<details>
<summary>Đáp án</summary>

Nếu hai trị riêng thực: cả hai âm $\iff$ tổng âm và tích dương. Nếu cặp phức $a \pm bi$: tích $a^2 + b^2 > 0$ luôn đúng, và tổng $2a < 0 \iff a < 0$. Trong cả hai trường hợp, điều kiện là $\operatorname{tr} A < 0$, $\det A > 0$.

</details>

**Bài tập 5 (nâng cao).** Với $\zeta = 1$ trong phần Ứng dụng, ma trận có trị riêng kép $-1$ và không chéo hoá được. Kiểm tra $y(t) = te^{-t}$ là nghiệm của $y'' + 2y' + y = 0$.

<details>
<summary>Đáp án</summary>

$y' = (1 - t)e^{-t}$, $y'' = (t - 2)e^{-t}$. Tổng $y'' + 2y' + y = (t - 2 + 2 - 2t + t)e^{-t} = 0$. Số hạng $te^{-t}$ xuất hiện vì ma trận không chéo hoá được (khối Jordan, Bài 09-08).

</details>

**Bài tập 6.** Giải hệ $x' = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} x$ với $x(0) = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$, và phân loại điểm cân bằng $x = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng $\lambda_1 = 5$ với $v_1 = (1, 1)$ và $\lambda_2 = 2$ với $v_2 = (1, -2)$. Phân tích $x(0) = 2v_1 + v_2$, suy ra
$$x(t) = 2e^{5t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{2t}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2e^{5t} + e^{2t} \\ 2e^{5t} - 2e^{2t} \end{bmatrix}.$$
Vì cả hai trị riêng đều thực và dương, $x = 0$ là nút không ổn định.

</details>

**Bài tập 7.** Phân loại điểm cân bằng tại gốc toạ độ của hệ $x' = Ax$ trong các trường hợp:
(a) $A = \begin{bmatrix} -3 & 1 \\ 0 & -2 \end{bmatrix}$; (b) $A = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$; (c) $A = \begin{bmatrix} 1 & 4 \\ 2 & -1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

(a) $\lambda = -3, -2$ (thực, cùng âm): nút ổn định.
(b) $\lambda = 2 \pm i$ (phức, phần thực dương): xoáy không ổn định.
(c) $\lambda = \pm 3$ (thực, trái dấu): điểm yên ngựa (không ổn định).

</details>

**Bài tập 8.** Tính $e^{At}$ với $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và kiểm tra trực tiếp $\frac{d}{dt}(e^{At}) = A e^{At}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A^2 = -I$, $A^3 = -A$, $A^4 = I$, khai triển Taylor của $e^{At}$ tách thành phần $\cos t$ và $\sin t$:
$$e^{At} = I\cos t + A\sin t = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}.$$
Lấy đạo hàm theo $t$: $\frac{d}{dt}(e^{At}) = \begin{bmatrix} -\sin t & -\cos t \\ \cos t & -\sin t \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix} = A e^{At}$.

</details>

**Bài tập 9.** Đưa phương trình vi phân bậc hai $y'' - 5y' + 6y = 0$ về hệ bậc nhất $x' = Ax$ với $x = (y, y')^T$, rồi giải bằng trị riêng và vectơ riêng.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $x' = \begin{bmatrix} 0 & 1 \\ -6 & 5 \end{bmatrix}x$. Đa thức đặc trưng $\lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$, cho $\lambda_1 = 2$ với $v_1 = (1, 2)$ và $\lambda_2 = 3$ với $v_2 = (1, 3)$. Nghiệm tổng quát là $x(t) = c_1 e^{2t}(1, 2) + c_2 e^{3t}(1, 3)$, tức $y(t) = c_1 e^{2t} + c_2 e^{3t}$.

</details>

**Bài tập 10.** Tìm tất cả các giá trị thực của $k$ sao cho gốc toạ độ của hệ $x' = \begin{bmatrix} -2 & k \\ 1 & -3 \end{bmatrix}x$ ổn định tiệm cận (mọi nghiệm đều tiến về $0$ khi $t \to \infty$).

<details markdown="1">
<summary>Đáp án</summary>

Theo tiêu chuẩn ổn định cho ma trận $2 \times 2$, cần $\operatorname{tr} A < 0$ và $\det A > 0$. Ở đây $\operatorname{tr} A = -5 < 0$ luôn thoả, còn $\det A = 6 - k > 0 \iff k < 6$. Vậy điều kiện là $k < 6$.

</details>

**Bài tập 11 (nâng cao).** Với $A$ chéo hoá được, chứng minh $e^{A(t+s)} = e^{At}e^{As}$ với mọi $t, s \in \mathbb{R}$, và suy ra $e^{At}$ luôn khả nghịch với nghịch đảo là $e^{-At}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó $e^{At} = Pe^{Dt}P^{-1}$ và
$$e^{At}e^{As} = Pe^{Dt}P^{-1}Pe^{Ds}P^{-1} = Pe^{Dt}e^{Ds}P^{-1} = Pe^{D(t+s)}P^{-1} = e^{A(t+s)}$$
vì $e^{\lambda_i t}e^{\lambda_i s} = e^{\lambda_i(t+s)}$. Thay $s = -t$ được $e^{At}e^{-At} = e^{A \cdot 0} = I$, nên $(e^{At})^{-1} = e^{-At}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$ cho nghiệm $e^{\lambda t}v$ của $x' = Ax$; với $A$ chéo hoá được, $x(t) = \sum c_ie^{\lambda_it}v_i$, các $c_i$ là toạ độ của $x(0)$ theo cơ sở vectơ riêng.
- $x(t) = e^{At}x(0)$ với $e^{At} = Pe^{Dt}P^{-1}$.
- Hệ $2 \times 2$: nút (thực cùng dấu), yên ngựa (thực trái dấu), xoáy (phức), tâm (thuần ảo).
- Ổn định $\iff$ mọi $\operatorname{Re}\lambda_i < 0$; với $2 \times 2$: $\operatorname{tr} A < 0$ và $\det A > 0$.
</div>
