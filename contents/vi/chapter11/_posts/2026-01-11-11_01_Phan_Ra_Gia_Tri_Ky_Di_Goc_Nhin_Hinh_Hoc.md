---
layout: post
title: "Phân rã giá trị kỳ dị: góc nhìn hình học"
chapter: '11'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Mọi ma trận là quay, co giãn theo các trục, rồi quay: A = UΣVᵀ biến hình tròn đơn vị thành elip có nửa trục σᵢuᵢ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu phân rã giá trị kỳ dị (SVD) $A = U\Sigma V^T$ cho mọi ma trận thực;
- giải thích SVD như ba bước: quay ($V^T$), co giãn theo trục ($\Sigma$), quay ($U$);
- đọc từ SVD ảnh của hình tròn đơn vị, hạng, và chuẩn $\max_{\lVert x \rVert = 1}\lVert Ax \rVert$.

</div>

## Ví dụ mở đầu

Ma trận $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ không đối xứng, nên không có cơ sở trực chuẩn gồm vectơ riêng. Nhưng hãy nhìn ảnh của đường tròn đơn vị: đó là một elip. Elip có hai trục vuông góc. Câu hỏi: vectơ đơn vị nào của đường tròn được đưa tới hai đầu trục của elip?

Câu trả lời: $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ và $v_2 = \tfrac{1}{\sqrt2}(1, -1)$, hai vectơ **vuông góc**, được đưa tới

$$
Av_1 = \tfrac{1}{\sqrt2}(3, 9) = 3\sqrt5\cdot\tfrac{1}{\sqrt{10}}(1, 3), \qquad Av_2 = \tfrac{1}{\sqrt2}(3, -1) = \sqrt5\cdot\tfrac{1}{\sqrt{10}}(3, -1),
$$

cũng là hai vectơ **vuông góc**. Như vậy $A$ biến một cặp hướng vuông góc thành một cặp hướng vuông góc, kéo dãn với hệ số $\sigma_1 = 3\sqrt5 \approx 6{,}71$ và $\sigma_2 = \sqrt5 \approx 2{,}24$.

## Phát biểu SVD

<div class="textbook-theorem" markdown="1">
**Định lý 1 (SVD).** Mọi ma trận thực $A$ cỡ $m \times n$ có hạng $r$ viết được dưới dạng

$$
A = U\Sigma V^T,
$$

với $U$ ($m \times m$) và $V$ ($n \times n$) trực giao, $\Sigma$ ($m \times n$) có các phần tử $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ ở vị trí $(i, i)$, còn lại bằng $0$. Các $\sigma_i$ là **giá trị kỳ dị**, các cột $v_i$ của $V$ và $u_i$ của $U$ là **vectơ kỳ dị phải** và **trái**, thoả

$$
Av_i = \sigma_iu_i \quad (i \le r), \qquad Av_i = 0 \quad (i > r).
$$
</div>

Chứng minh (và cách tính) ở Bài 11-02: $v_i$ là vectơ riêng của ma trận đối xứng $A^TA$, $\sigma_i^2$ là trị riêng của nó.

Viết theo cột–hàng, SVD là tổng các ma trận hạng 1:

$$
A = \sigma_1u_1v_1^T + \sigma_2u_2v_2^T + \dots + \sigma_ru_rv_r^T.
$$

## Ba bước: quay, co giãn, quay

Đọc $Ax = U(\Sigma(V^Tx))$ từ phải sang trái:

1. $V^Tx$: **quay** (hoặc phản xạ) để các hướng $v_1, \dots, v_n$ trùng với các trục toạ độ $e_1, \dots, e_n$.
2. $\Sigma$: **co giãn** dọc trục thứ $i$ với hệ số $\sigma_i$ (và xoá các trục $i > r$, đổi số chiều từ $n$ sang $m$).
3. $U$: **quay** các trục toạ độ $e_i$ về các hướng $u_i$.

Vì vậy ảnh của hình cầu đơn vị qua $A$ là một **elip** (ellipsoid) với các nửa trục $\sigma_1u_1, \dots, \sigma_ru_r$. Với ma trận hạng $1$, elip dẹt thành một đoạn thẳng.

So sánh với chéo hoá: $A = PDP^{-1}$ dùng **một** cơ sở (thường không trực giao) cho cả đầu vào và đầu ra, và không phải lúc nào cũng tồn tại. SVD dùng **hai** cơ sở trực chuẩn khác nhau, và luôn tồn tại, kể cả với ma trận chữ nhật.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$:

$$
A = \underbrace{\frac{1}{\sqrt{10}}\begin{bmatrix} 1 & 3 \\ 3 & -1 \end{bmatrix}}_{U}\underbrace{\begin{bmatrix} 3\sqrt5 & 0 \\ 0 & \sqrt5 \end{bmatrix}}_{\Sigma}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{V^T}.
$$

Kiểm tra: $\det A = 15 = \sigma_1\sigma_2 \cdot \det U \cdot \det V = 15 \cdot (-1)(-1)$. Elip ảnh có nửa trục dài $3\sqrt5$ theo hướng $(1, 3)$ và nửa trục ngắn $\sqrt5$ theo hướng $(3, -1)$.
</div>

## Những gì SVD cho biết ngay

- **Hạng**: $r$ = số giá trị kỳ dị khác $0$.
- **Chuẩn**: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sigma_1$, đạt tại $x = v_1$ (Bài tập 4, Bài 10-06). Kéo dãn nhỏ nhất (với ma trận vuông) là $\sigma_n$.
- **Bốn không gian con**: $u_1, \dots, u_r$ là cơ sở trực chuẩn của $\operatorname{Col}(A)$; $v_{r+1}, \dots, v_n$ là cơ sở trực chuẩn của $\operatorname{Null}(A)$; tương tự $v_1, \dots, v_r$ cho $\operatorname{Row}(A)$ và $u_{r+1}, \dots, u_m$ cho $\operatorname{Null}(A^T)$.
- **Định thức** (ma trận vuông): $\lvert\det A\rvert = \sigma_1\sigma_2\cdots\sigma_n$, diện tích (thể tích) của elip ảnh chia cho của hình tròn đơn vị.
- **Số điều kiện**: $\kappa(A) = \sigma_1/\sigma_n$ (Bài 08-05).

## Ứng dụng: biến dạng trong cơ học và đồ họa

Trong cơ học môi trường liên tục, gradient biến dạng $F$ tại một điểm cho biết một hình cầu vật chất nhỏ bị biến thành hình gì. SVD $F = U\Sigma V^T$ tách biến dạng thành phần xoay (không làm thay đổi vật liệu) và phần kéo dãn theo các **hướng chính** với hệ số $\sigma_i$; chỉ phần kéo dãn sinh ra ứng suất. Các bộ mô phỏng vật mềm trong đồ họa (vải, cơ thể nhân vật) tính SVD của từng phần tử ở mỗi khung hình để làm điều đó.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter11/svd.html?mode=geo&t=0" title="Minh hoạ: SVD là quay, giãn, quay" description="Kéo thanh bước để xem Vᵀ, Σ, U lần lượt biến đường tròn thành elip." height="640px" %}

### Video ngắn: SVD: từ hình tròn đến elip trong ba bước

{% include reel.html src="svd-three-steps.mp4" caption="A = [3 0; 4 5] = U Σ Vᵀ. Bước 1: Vᵀ quay −45°, đưa v₁, v₂ về hai trục toạ độ. Bước 2: Σ co giãn dọc hai trục với hệ số 3√5 và √5. Bước 3: U quay khoảng 71,6°, đưa hai trục elip về hướng u₁, u₂. Nửa trục của elip là các giá trị kỳ dị. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Viết SVD của $\begin{bmatrix} 3 & 0 \\ 0 & -2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\sigma_1 = 3$, $\sigma_2 = 2$. Chọn $V = I$, $\Sigma = \operatorname{diag}(3, 2)$, $U = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$: dấu trừ được đưa vào $U$ vì giá trị kỳ dị luôn không âm.

</details>

**Bài tập 2.** Viết SVD của ma trận hạng 1 $\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ dưới dạng $\sigma_1u_1v_1^T$. Ảnh của đường tròn đơn vị là gì?

<details>
<summary>Đáp án</summary>

$A = (2, 1)(1, 1)^T$, nên $\sigma_1 = \lVert(2, 1)\rVert\,\lVert(1, 1)\rVert = \sqrt{10}$, $u_1 = \tfrac{1}{\sqrt5}(2, 1)$, $v_1 = \tfrac{1}{\sqrt2}(1, 1)$, $\sigma_2 = 0$. Ảnh của đường tròn là đoạn thẳng từ $-\sqrt{10}\,u_1$ đến $\sqrt{10}\,u_1$.

</details>

**Bài tập 3.** Với $A$ đối xứng xác định dương, chứng minh SVD trùng với chéo hoá trực giao $A = Q\Lambda Q^T$. Nếu $A$ đối xứng nhưng có trị riêng âm thì sao?

<details>
<summary>Đáp án</summary>

Với $\lambda_i > 0$, chọn $U = V = Q$, $\Sigma = \Lambda$. Nếu có $\lambda_i < 0$: $\sigma_i = \lvert\lambda_i\rvert$, và lấy $u_i = -q_i$, $v_i = q_i$ (sau đó sắp xếp lại theo thứ tự giảm dần).

</details>

**Bài tập 4.** Chứng minh: với $A$ vuông, $\lvert\det A\rvert = \sigma_1\cdots\sigma_n$.

<details>
<summary>Đáp án</summary>

$\det A = \det U\det\Sigma\det V^T$, với $\det U, \det V = \pm1$ (ma trận trực giao), nên $\lvert\det A\rvert = \det\Sigma = \prod\sigma_i$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi ma trận: $A = U\Sigma V^T = \sum_{i \le r}\sigma_iu_iv_i^T$, với $U, V$ trực giao và $\sigma_1 \ge \dots \ge \sigma_r > 0$.
- $Av_i = \sigma_iu_i$: các hướng vuông góc $v_i$ đi tới các hướng vuông góc $u_i$.
- Hình học: quay, co giãn theo trục, quay; hình tròn đơn vị thành elip với nửa trục $\sigma_iu_i$.
- SVD cho ngay hạng, chuẩn $\sigma_1$, $\lvert\det A\rvert$, số điều kiện và cơ sở trực chuẩn của bốn không gian con.
</div>
