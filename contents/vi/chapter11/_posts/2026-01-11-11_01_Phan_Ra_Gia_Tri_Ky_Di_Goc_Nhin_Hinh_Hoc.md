---
layout: post
title: "Phân rã giá trị kỳ dị: cách nhìn hình học"
chapter: '11'
order: 1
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

## 1. Bài toán mở đầu

Ma trận $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ không đối xứng, nên không có cơ sở trực chuẩn gồm các vector riêng. Tuy nhiên, nếu ta tác động $A$ lên toàn bộ đường tròn đơn vị $\lVert x \rVert = 1$ trong $\mathbb{R}^2$, ảnh thu được là một hình elip. Một hình elip luôn có hai bán trục vuông góc nhau.

**Câu hỏi:** Những vector đơn vị vuông góc nào trên đường tròn đơn vị được $A$ đưa tới đúng hai đầu bán trục vuông góc của elip ảnh, và tổng quát hơn, mọi ma trận chữ nhật $A$ bất kỳ có thể tách thành phép quay và co giãn theo trục hay không?

## 2. Trực giác và Khám phá

Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, hai vector đơn vị vuông góc $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ và $v_2 = \tfrac{1}{\sqrt2}(1, -1)$ được đưa tới:

$$
Av_1 = \tfrac{1}{\sqrt2}(3, 9) = 3\sqrt5\cdot\tfrac{1}{\sqrt{10}}(1, 3), \qquad Av_2 = \tfrac{1}{\sqrt2}(3, -1) = \sqrt5\cdot\tfrac{1}{\sqrt{10}}(3, -1).
$$

Hai vector ảnh này cũng **vuông góc** nhau! Như vậy $A$ biến một cặp hướng vuông góc ở đầu vào thành một cặp hướng vuông góc ở đầu ra, đồng thời kéo dãn với hệ số $\sigma_1 = 3\sqrt5 \approx 6{,}71$ và $\sigma_2 = \sqrt5 \approx 2{,}24$.

Đọc $Ax = U(\Sigma(V^Tx))$ từ phải sang trái cho thấy hình học của mọi biến đổi tuyến tính:

1. **$V^Tx$ (quay/phản xạ ở miền nguồn):** xoay để các hướng đặc biệt $v_1, \dots, v_n$ trùng với các trục tọa độ chuẩn $e_1, \dots, e_n$.
2. **$\Sigma$ (co giãn theo trục):** kéo dãn dọc trục thứ $i$ với hệ số $\sigma_i$ (và xoá các trục $i > r$, đổi số chiều từ $n$ sang $m$).
3. **$U$ (quay/phản xạ ở miền đích):** xoay các trục tọa độ $e_i$ về các hướng đích $u_i$.

Vì vậy ảnh của hình cầu đơn vị qua $A$ luôn là một **elip** (ellipsoid) với các nửa trục $\sigma_1u_1, \dots, \sigma_ru_r$. Với ma trận hạng $1$, elip dẹt thành một đoạn thẳng.

So sánh với chéo hóa: $A = PDP^{-1}$ dùng **một** cơ sở (thường không trực giao) cho cả đầu vào và đầu ra, và không phải lúc nào cũng tồn tại. SVD dùng **hai** cơ sở trực chuẩn khác nhau, và luôn tồn tại, kể cả với ma trận chữ nhật.

{% include interactive-frame.html path="interactives/chapter11/svd.html?mode=geo&t=0" title="Minh hoạ: SVD là quay, giãn, quay" description="Kéo thanh bước để xem Vᵀ, Σ, U lần lượt biến đường tròn thành elip." height="640px" %}

### Video ngắn: SVD: từ hình tròn đến elip trong ba bước

{% include reel.html src="svd-three-steps.mp4" caption="A = [3 0; 4 5] = U Σ Vᵀ. Bước 1: Vᵀ quay −45°, đưa v₁, v₂ về hai trục tọa độ. Bước 2: Σ co giãn dọc hai trục với hệ số 3√5 và √5. Bước 3: U quay khoảng 71,6°, đưa hai trục elip về hướng u₁, u₂. Nửa trục của elip là các giá trị kỳ dị. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_svd.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Phân rã SVD A = UΣVᵀ biến đường tròn đơn vị thành hình elip qua 3 bước liên tiếp: xoay Vᵀ, co giãn theo các giá trị kỳ dị Σ, rồi xoay lần cuối bằng U." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (SVD).** Mọi ma trận thực $A$ cỡ $m \times n$ có hạng $r$ viết được dưới dạng

$$
A = U\Sigma V^T,
$$

với $U$ ($m \times m$) và $V$ ($n \times n$) trực giao, $\Sigma$ ($m \times n$) có các phần tử $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ ở vị trí $(i, i)$, còn lại bằng $0$. Các $\sigma_i$ là **giá trị kỳ dị**, các cột $v_i$ của $V$ và $u_i$ của $U$ là **vector kỳ dị phải** và **trái**, thoả

$$
Av_i = \sigma_iu_i \quad (i \le r), \qquad Av_i = 0 \quad (i > r).
$$
</div>

Chứng minh (và cách tính) ở Bài 11-02: $v_i$ là vector riêng của ma trận đối xứng $A^TA$, $\sigma_i^2$ là trị riêng của nó.

Viết theo cột–hàng, SVD là tổng các ma trận hạng $1$:

$$
A = \sigma_1u_1v_1^T + \sigma_2u_2v_2^T + \dots + \sigma_ru_rv_r^T.
$$

Từ SVD, ta đọc được ngay các bất biến quan trọng của ma trận:

- **Hạng**: $r$ = số giá trị kỳ dị khác $0$.
- **Chuẩn**: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sigma_1$, đạt tại $x = v_1$ (Bài tập 4, Bài 10-06). Kéo dãn nhỏ nhất (với ma trận vuông) là $\sigma_n$.
- **Bốn không gian con**: $u_1, \dots, u_r$ là cơ sở trực chuẩn của $\operatorname{Col}(A)$; $v_{r+1}, \dots, v_n$ là cơ sở trực chuẩn của $\operatorname{Null}(A)$; tương tự $v_1, \dots, v_r$ cho $\operatorname{Row}(A)$ và $u_{r+1}, \dots, u_m$ cho $\operatorname{Null}(A^T)$.
- **Định thức** (ma trận vuông): $\lvert\det A\rvert = \sigma_1\sigma_2\cdots\sigma_n$, diện tích (thể tích) của elip ảnh chia cho của hình tròn đơn vị.
- **Số điều kiện**: $\kappa(A) = \sigma_1/\sigma_n$ (Bài 08-05).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$:

$$
A = \underbrace{\frac{1}{\sqrt{10}}\begin{bmatrix} 1 & 3 \\ 3 & -1 \end{bmatrix}}_{U}\underbrace{\begin{bmatrix} 3\sqrt5 & 0 \\ 0 & \sqrt5 \end{bmatrix}}_{\Sigma}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{V^T}.
$$

Kiểm tra: $\det A = 15 = \sigma_1\sigma_2 \cdot \det U \cdot \det V = 15 \cdot (-1)(-1)$. Elip ảnh có nửa trục dài $3\sqrt5$ theo hướng $(1, 3)$ và nửa trục ngắn $\sqrt5$ theo hướng $(3, -1)$.
</div>

## 5. Ứng dụng

Trong **cơ học môi trường liên tục**, gradient biến dạng $F$ tại một điểm cho biết một hình cầu vật chất nhỏ bị biến thành hình gì. SVD $F = U\Sigma V^T$ tách biến dạng thành phần xoay (không làm thay đổi vật liệu) và phần kéo dãn theo các **hướng chính** với hệ số $\sigma_i$; chỉ phần kéo dãn sinh ra ứng suất. Các bộ mô phỏng vật mềm trong **đồ họa máy tính** (vải, cơ thể nhân vật) tính SVD của từng phần tử ở mỗi khung hình để tách phần quay cứng ra khỏi biến dạng đàn hồi.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm các giá trị kỳ dị $\sigma_1, \sigma_2$ và chuẩn phổ $\lVert A \rVert_2$ của ma trận đường chéo $A = \begin{bmatrix} -5 & 0 \\ 0 & 2 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Các giá trị kỳ dị là trị tuyệt đối của các phần tử đường chéo sắp giảm dần: $\sigma_1 = 5$, $\sigma_2 = 2$. Chuẩn phổ là $\lVert A \rVert_2 = \sigma_1 = 5$.

</details>

### Bậc 2: Hiểu khái niệm

2. Nếu $A$ là ma trận $4 \times 3$ có đúng hai giá trị kỳ dị khác $0$ ($\sigma_1 = 7, \sigma_2 = 3, \sigma_3 = 0$), thì số chiều của bốn không gian con $\operatorname{Col}(A)$, $\operatorname{Row}(A)$, $\operatorname{Null}(A)$ và $\operatorname{Null}(A^T)$ bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Hạng của $A$ là $r = 2$. Do đó $\dim \operatorname{Col}(A) = \dim \operatorname{Row}(A) = 2$, $\dim \operatorname{Null}(A) = n - r = 3 - 2 = 1$, và $\dim \operatorname{Null}(A^T) = m - r = 4 - 2 = 2$.

</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng với mọi ma trận trực giao $Q$ cỡ $n \times n$, mọi giá trị kỳ dị của $Q$ đều bằng $1$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có thể viết trực tiếp $Q = Q \cdot I_n \cdot I_n^T$. Vì $Q$ và $I_n$ đều trực giao và $\Sigma = I_n$ có các phần tử đường chéo dương sắp giảm dần đều bằng $1$, đây là một SVD của $Q$, suy ra $\sigma_1 = \dots = \sigma_n = 1$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh phân rã chéo hóa $A = PDP^{-1}$ và phân rã giá trị kỳ dị $A = U\Sigma V^T$ về: điều kiện tồn tại, cỡ ma trận áp dụng, tính trực giao của các cơ sở, và ý nghĩa hình học.

<details markdown="1">
<summary>Đáp án</summary>

Chéo hóa chỉ áp dụng cho ma trận vuông có đủ $n$ vector riêng độc lập tuyến tính (và $P$ thường không trực giao), dùng cùng một cơ sở cho cả đầu vào và đầu ra. SVD tồn tại cho **mọi** ma trận thực $m \times n$, luôn dùng **hai** cơ sở trực chuẩn ($V$ ở miền nguồn và $U$ ở miền đích), và luôn phân tích được biến đổi thành quay–co giãn–quay.

</details>

### Bậc 5: Khám phá mở rộng

5. Khi nhân một ma trận $A$ bất kỳ với một hệ số vô hướng $c \ne 0$, các giá trị kỳ dị và các vector kỳ dị trái, phải thay đổi như thế nào (đặc biệt xét khi $c < 0$)? Giải thích ý nghĩa hình học đối với elip ảnh.

---

**Luyện tập thêm.**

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

**Bài tập 3.** Với $A$ đối xứng xác định dương, chứng minh SVD trùng với chéo hóa trực giao $A = Q\Lambda Q^T$. Nếu $A$ đối xứng nhưng có trị riêng âm thì sao?

<details>
<summary>Đáp án</summary>

Với $\lambda_i > 0$, chọn $U = V = Q$, $\Sigma = \Lambda$. Nếu có $\lambda_i < 0$: $\sigma_i = \lvert\lambda_i\rvert$, và lấy $u_i = -q_i$, $v_i = q_i$ (sau đó sắp xếp lại theo thứ tự giảm dần).

</details>

**Bài tập 4.** Chứng minh: với $A$ vuông, $\lvert\det A\rvert = \sigma_1\cdots\sigma_n$.

<details>
<summary>Đáp án</summary>

$\det A = \det U\det\Sigma\det V^T$, với $\det U, \det V = \pm1$ (ma trận trực giao), nên $\lvert\det A\rvert = \det\Sigma = \prod\sigma_i$.

</details>

**Bài tập 5.** Viết phân rã SVD đầy đủ $A = U\Sigma V^T$ của $A = \begin{bmatrix} 0 & 4 \\ -3 & 0 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $Ae_2 = 4e_1$ và $Ae_1 = -3e_2$. Do đó $\sigma_1 = 4$, $\sigma_2 = 3$, các vector kỳ dị phải $v_1 = e_2 = (0, 1)$, $v_2 = e_1 = (1, 0)$ và các vector kỳ dị trái $u_1 = e_1 = (1, 0)$, $u_2 = -e_2 = (0, -1)$. Vậy
$$U = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \quad \Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}, \quad V = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.$$

</details>

**Bài tập 6.** Viết SVD của ma trận hạng $1$ là $A = \begin{bmatrix} 3 & 4 \\ 6 & 8 \end{bmatrix}$ dưới dạng $\sigma_1 u_1 v_1^T$, và mô tả ảnh của đường tròn đơn vị qua $A$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $A = \begin{bmatrix} 1 \\ 2 \end{bmatrix}\begin{bmatrix} 3 & 4 \end{bmatrix}$, suy ra $\sigma_1 = \sqrt{1^2+2^2}\,\sqrt{3^2+4^2} = 5\sqrt{5}$, $u_1 = \frac{1}{\sqrt{5}}(1, 2)^T$, $v_1 = \frac{1}{5}(3, 4)^T$, và $\sigma_2 = 0$. Ảnh của đường tròn đơn vị là đoạn thẳng nối $-5\sqrt{5}\,u_1$ đến $5\sqrt{5}\,u_1$, tức từ $(-5, -10)$ đến $(5, 10)$.

</details>

**Bài tập 7.** Một ma trận $A$ cỡ $3 \times 3$ có các giá trị kỳ dị là $\sigma_1 = 6$, $\sigma_2 = 2$, $\sigma_3 = 0$. Hãy tìm $\operatorname{rank}(A)$, chuẩn phổ $\|A\|_2$, chuẩn Frobenius $\|A\|_F$, và cho biết $A$ có khả nghịch không.

<details markdown="1">
<summary>Đáp án</summary>

- $\operatorname{rank}(A) = 2$ (số giá trị kỳ dị dương).
- $\|A\|_2 = \sigma_1 = 6$.
- $\|A\|_F = \sqrt{\sigma_1^2 + \sigma_2^2 + \sigma_3^2} = \sqrt{36 + 4 + 0} = \sqrt{40} = 2\sqrt{10}$.
- Vì $\sigma_3 = 0$, $\lvert\det A\rvert = \sigma_1\sigma_2\sigma_3 = 0$, nên $A$ không khả nghịch (suy biến).

</details>

**Bài tập 8.** Chứng minh rằng nếu $A = U\Sigma V^T$ là một SVD của $A$, thì $V\Sigma^T U^T$ là một SVD của $A^T$. Suy ra $A$ và $A^T$ có cùng các giá trị kỳ dị khác $0$.

<details markdown="1">
<summary>Đáp án</summary>

Lấy chuyển vị hai vế: $A^T = (U\Sigma V^T)^T = (V^T)^T \Sigma^T U^T = V \Sigma^T U^T$. Vì $V$ và $U$ là các ma trận trực giao, còn $\Sigma^T$ chỉ có các phần tử không âm trên đường chéo chính sắp giảm dần (chính là các $\sigma_i$ của $\Sigma$), đây chính là SVD của $A^T$.

</details>

**Bài tập 9.** Cho $Q_1 \in \mathbb{R}^{m \times m}$ và $Q_2 \in \mathbb{R}^{n \times n}$ là hai ma trận trực giao. Chứng minh $Q_1 A Q_2$ có cùng các giá trị kỳ dị với $A$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $A = U\Sigma V^T$ là SVD của $A$ thì $Q_1 A Q_2 = (Q_1 U)\Sigma(Q_2^T V)^T$. Vì tích hai ma trận trực giao là một ma trận trực giao, $Q_1 U$ và $Q_2^T V$ đều trực giao, nên đây là SVD của $Q_1 A Q_2$ với cùng ma trận $\Sigma$ (và cùng các giá trị kỳ dị).

</details>

**Bài tập 10 (nâng cao).** Dùng SVD $A = U\Sigma V^T$ để chứng minh $\|A\|_F^2 = \operatorname{tr}(A^T A) = \sum_{i=1}^r \sigma_i^2$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A^T A = (V\Sigma^T U^T)(U\Sigma V^T) = V(\Sigma^T \Sigma)V^T$. Vì vết bất biến dưới phép đồng dạng trực giao,
$$\|A\|_F^2 = \sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^T A) = \operatorname{tr}(V(\Sigma^T \Sigma)V^T) = \operatorname{tr}(\Sigma^T \Sigma) = \sum_{i=1}^r \sigma_i^2.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi ma trận: $A = U\Sigma V^T = \sum_{i \le r}\sigma_iu_iv_i^T$, với $U, V$ trực giao và $\sigma_1 \ge \dots \ge \sigma_r > 0$.
- $Av_i = \sigma_iu_i$: các hướng vuông góc $v_i$ đi tới các hướng vuông góc $u_i$.
- Hình học: quay, co giãn theo trục, quay; hình tròn đơn vị thành elip với nửa trục $\sigma_iu_i$.
- SVD cho ngay hạng, chuẩn $\sigma_1$, $\lvert\det A\rvert$, số điều kiện và cơ sở trực chuẩn của bốn không gian con.
</div>
