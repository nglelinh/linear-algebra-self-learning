---
layout: post
title: "Thương Rayleigh và cực trị có ràng buộc"
chapter: '10'
order: 6
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Trên mặt cầu đơn vị, dạng toàn phương xᵀAx đạt cực đại bằng trị riêng lớn nhất và cực tiểu bằng trị riêng nhỏ nhất, tại các vector riêng tương ứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa thương Rayleigh $R(x) = \dfrac{x^TAx}{x^Tx}$ và chứng minh $\lambda_{\min} \le R(x) \le \lambda_{\max}$;
- tìm cực đại, cực tiểu của $x^TAx$ trên $\lVert x \rVert = 1$ và điểm đạt cực trị;
- mở rộng cho ràng buộc trực giao: trị riêng thứ hai là cực đại trên phần bù trực giao của vector riêng thứ nhất.

</div>

## 1. Bài toán mở đầu

Trong các vector đơn vị $(x, y)$ trên đường tròn $x^2 + y^2 = 1$, vector nào làm dạng toàn phương $q(x, y) = 5x^2 + 4xy + 2y^2$ đạt giá trị lớn nhất? Về hình học, ta đang tìm điểm trên đường tròn đơn vị mà tại đó mặt $z = q(x, y)$ cao nhất. Bài 10-03 cho biết trong hệ trục chính, $q = 6y_1^2 + y_2^2$. Vì $y_1^2 + y_2^2 = 1$, ta viết được $q = 1 + 5y_1^2$: giá trị lớn nhất bằng $6$ khi $y_1 = \pm 1$, tức $x = \pm\tfrac{1}{\sqrt5}(2, 1)$, và nhỏ nhất bằng $1$ tại $\pm\tfrac{1}{\sqrt5}(1, -2)$. Các cực trị này trùng khít với hai trị riêng của $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$.

**Câu hỏi:** Kết quả "cực trị trên mặt cầu đơn vị đúng bằng trị riêng lớn nhất và nhỏ nhất" có đúng với mọi ma trận đối xứng $n \times n$ không, và nếu ta áp đặt thêm ràng buộc trực giao với các vector riêng trước đó thì các trị riêng tiếp theo sẽ đóng vai trò gì?

Đó chính là nội dung của **thương Rayleigh** và **định lý Courant–Fischer**, liên kết trực tiếp giữa trị riêng và bài toán tối ưu có ràng buộc (như PCA).

## 2. Trực giác và Khám phá

### Trung bình có trọng số của các trị riêng

Khi $x$ di chuyển trên mặt cầu đơn vị $\lVert x \rVert = 1$, biểu diễn $x$ trong cơ sở trực chuẩn vector riêng $q_1, \dots, q_n$ dưới dạng $x = \sum_{i=1}^n y_i q_i$ (tức $y = Q^Tx$). Khi đó $\sum_{i=1}^n y_i^2 = 1$, và dạng toàn phương trở thành

$$
x^T A x = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \dots + \lambda_n y_n^2.
$$

Vì các trọng số $y_i^2 \ge 0$ có tổng bằng $1$, $x^T A x$ chẳng qua là một **trung bình có trọng số** của các trị riêng $\lambda_1, \dots, \lambda_n$! Một trung bình không bao giờ vượt quá số lớn nhất ($\lambda_1$) và không bao giờ thấp hơn số nhỏ nhất ($\lambda_n$). Muốn đạt cực đại $\lambda_1$, ta dồn toàn bộ trọng số vào $y_1^2 = 1$ (tức $x = \pm q_1$). Còn nếu bị cấm dùng hướng $q_1$ (ràng buộc $x \perp q_1$, tức $y_1 = 0$), ta buộc phải dồn trọng số vào trị riêng lớn thứ hai $\lambda_2$!

### Tương tác: Thương Rayleigh trên đường tròn đơn vị

{% include interactive-frame.html path="interactives/chapter10/dang_toan_phuong.html?mode=ray" title="Minh hoạ: Thương Rayleigh trên đường tròn đơn vị" description="Kéo x trên đường tròn, xem R(x) nằm giữa hai trị riêng" height="640px" %}

### Video ngắn: Thương Rayleigh và cực trị có ràng buộc trực giao

{% include reel.html
   src="la-1006-rayleigh-quotient.mp4"
   caption="Quét vector đơn vị trên đường tròn để thấy R(x) là trung bình có trọng số của các trị riêng, ràng buộc trực giao x ⊥ q₁, hội tụ bậc hai ε² trong PCA và bẫy ma trận không đối xứng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thương Rayleigh).** Với $A$ đối xứng thực và $x \neq 0$, **thương Rayleigh** là

$$
R(x) = \frac{x^TAx}{x^Tx}.
$$
</div>

Chú ý rằng $R(cx) = R(x)$ với mọi $c \neq 0$, nên chỉ cần xét các vector đơn vị $\lVert x \rVert = 1$; khi đó $R(x) = x^TAx$. Nếu $Ax = \lambda x$ thì $R(x) = \lambda$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý Rayleigh).** Cho $A$ đối xứng với trị riêng $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ và cơ sở trực chuẩn vector riêng $q_1, \dots, q_n$. Khi đó

$$
\lambda_n \le R(x) \le \lambda_1 \quad\text{với mọi } x \neq 0,
$$

$\max_{\lVert x \rVert = 1} x^TAx = \lambda_1$ đạt tại $x = q_1$, và $\min_{\lVert x \rVert = 1} x^TAx = \lambda_n$ đạt tại $x = q_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $\lVert x \rVert = 1$, đặt $y = Q^Tx$, ta có $\lVert y \rVert = 1$ và $x^TAx = \sum\lambda_iy_i^2$. Vì $\sum y_i^2 = 1$, tổng này là trung bình có trọng số không âm của các $\lambda_i$, nên nằm giữa $\lambda_n$ và $\lambda_1$. Giá trị $\lambda_1$ đạt khi $y = e_1$, tức $x = q_1$; tương tự cho $\lambda_n$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhìn từ phương pháp nhân tử Lagrange.** Cực trị của $x^TAx$ với ràng buộc $x^Tx = 1$ thoả $\nabla(x^TAx) = \mu\nabla(x^Tx)$, tức $2Ax = 2\mu x$: điểm dừng chính là vector riêng, và giá trị tại đó là $x^TAx = \mu$. Trị riêng lớn nhất cho cực đại, trị riêng nhỏ nhất cho cực tiểu.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cực trị với ràng buộc trực giao).** Với các ký hiệu trên,

$$
\lambda_2 = \max\{x^TAx : \lVert x \rVert = 1,\ x \perp q_1\},
$$

đạt tại $x = q_2$. Tổng quát, $\lambda_k$ là cực đại của $x^TAx$ trên các vector đơn vị trực giao với $q_1, \dots, q_{k-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $x \perp q_1$ thì $y_1 = q_1^Tx = 0$, nên $x^TAx = \sum_{i \ge 2}\lambda_iy_i^2 \le \lambda_2\sum_{i \ge 2}y_i^2 = \lambda_2$, đạt tại $y = e_2$ (tức $x = q_2$). Lập luận tương tự bằng quy nạp cho $\lambda_k$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm cực đại, cực tiểu của $q(x, y, z) = 2(x^2 + y^2 + z^2 + xy + yz + zx)$ trên mặt cầu đơn vị $x^2 + y^2 + z^2 = 1$.

Ma trận đối xứng của $q$ là $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ có các trị riêng $\lambda_1 = 4$ và $\lambda_2 = \lambda_3 = 1$ (Ví dụ 2, Bài 10-01).

Do đó, trên mặt cầu đơn vị:
- Giá trị lớn nhất là $\max q = 4$, đạt tại $\pm\tfrac{1}{\sqrt3}(1, 1, 1)$.
- Giá trị nhỏ nhất là $\min q = 1$, đạt tại mọi vector đơn vị nằm trong mặt phẳng $x + y + z = 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cực trị với ràng buộc trực giao).** Với $A = \begin{bmatrix} 4 & 1 & 0 \\ 1 & 4 & 0 \\ 0 & 0 & 2 \end{bmatrix}$, ta có các trị riêng $\lambda_1 = 5$ với $q_1 = \tfrac{1}{\sqrt2}(1, 1, 0)^T$, $\lambda_2 = 3$ với $q_2 = \tfrac{1}{\sqrt2}(1, -1, 0)^T$, và $\lambda_3 = 2$ với $q_3 = (0, 0, 1)^T$.

Nếu cực đại hoá $x^T A x$ với $\lVert x \rVert = 1$ và $x \perp q_1$ (tức $x_1 + x_2 = 0$), theo Định lý 2 giá trị lớn nhất bằng $\lambda_2 = 3$, đạt tại $x = \pm q_2 = \pm\tfrac{1}{\sqrt2}(1, -1, 0)^T$.
</div>

## 5. Ứng dụng

Cho dữ liệu đã trừ trung bình với ma trận hiệp phương sai $C$. Chiếu mọi điểm dữ liệu lên hướng đơn vị $u$; phương sai của các hình chiếu là $u^TCu$. Hướng giữ được nhiều "thông tin" (phương sai lớn nhất) nhất là nghiệm của bài toán $\max_{\lVert u \rVert = 1} u^TCu$: theo Định lý 1, đó là vector riêng ứng với trị riêng lớn nhất của $C$. Theo Định lý 2, hướng tốt thứ hai (trực giao với hướng thứ nhất) là vector riêng thứ hai. Đó chính là các **thành phần chính** của PCA (Chương 11).

Thương Rayleigh còn là công cụ ước lượng trị riêng cực mạnh trong giải tích số: nếu $x$ gần một vector riêng với sai số $\varepsilon$ thì $R(x)$ gần trị riêng tương ứng với sai số chỉ cỡ $\varepsilon^2$ (bậc hai!). Phép lặp luỹ thừa kết hợp thương Rayleigh hội tụ rất nhanh.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tính thương Rayleigh $R(x)$ của $A = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ tại $x = (1, 0)^T$ và $x = (2, 0.9)^T$, rồi so sánh với $\lambda_{\max} = 5$ và $\lambda_{\min} = 0$.
2. Tìm $\max_{\lVert x \rVert = 1} x^T A x$ và $\min_{\lVert x \rVert = 1} x^T A x$ với $A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$, đồng thời chỉ ra các vector đơn vị đạt cực trị.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Tại $x = (1, 0)^T$: $R(x) = \frac{4}{1} = 4$. Tại $x = (2, 0.9)^T$: $x^T A x = 4(4) + 4(2)(0.9) + 0.81 = 24.01$, $x^T x = 4.81$, nên $R(x) = \frac{24.01}{4.81} \approx 4.9917$, rất sát $\lambda_{\max} = 5$ vì $(2, 0.9)$ gần với vector riêng $(2, 1)$.
2. $\operatorname{tr} A = 2$, $\det A = -8 \implies \lambda_1 = 4$ (hướng $(1, 1)$) và $\lambda_2 = -2$ (hướng $(1, -1)$). Cực đại là $4$ tại $\pm\tfrac{1}{\sqrt2}(1, 1)^T$; cực tiểu là $-2$ tại $\pm\tfrac{1}{\sqrt2}(1, -1)^T$.

</details>

### Bậc 2: Hiểu khái niệm

3. Giả sử ma trận đối xứng $A$ cỡ $3 \times 3$ có các trị riêng $\lambda_1 = 7$, $\lambda_2 = 3$, $\lambda_3 = -1$. Liệu có tồn tại vector $x \neq 0$ sao cho $R(x) = 8$ hoặc $R(x) = 0$ không? Giải thích.
4. Tại sao trong bài toán PCA, khi đã tìm được thành phần chính thứ nhất $q_1$, ta lại thêm ràng buộc $u \perp q_1$ để tìm thành phần chính thứ hai $q_2$?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Không tồn tại $x$ để $R(x) = 8$ vì Định lý 1 khẳng định $-1 \le R(x) \le 7$ với mọi $x \neq 0$. Ngược lại, **có** tồn tại $x \neq 0$ để $R(x) = 0$ (vì $0$ nằm giữa $-1$ và $7$): ví dụ chọn $x = \sqrt{1}\,q_1 + \sqrt{7}\,q_3$ để $7y_1^2 - y_3^2 = 0$.
4. Nếu không có ràng buộc $u \perp q_1$, bài toán $\max_{\lVert u \rVert = 1} u^T C u$ sẽ lại trả về chính $q_1$ (không cho thông tin mới). Ràng buộc trực giao $u \perp q_1$ ép hướng mới hoàn toàn không tương quan với hướng thứ nhất và thu được phương sai tối đa còn lại $\lambda_2$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $A$ đối xứng thực với trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ và $q_1$ là vector riêng đơn vị ứng với $\lambda_1$. Giả sử $x = q_1 + \varepsilon v$ với $v \perp q_1$ và $\lVert v \rVert = 1$. Chứng minh rằng $R(x) = \lambda_1 - \mathcal{O}(\varepsilon^2)$, tức sai số của thương Rayleigh chỉ cỡ bình phương sai số $\varepsilon$ của vector riêng.
6. Chứng minh bất đẳng thức vết cho ma trận đối xứng $A$ cỡ $n \times n$: nếu $U$ là ma trận $n \times k$ có các cột trực chuẩn ($U^T U = I_k$), thì $\operatorname{tr}(U^T A U) \le \lambda_1 + \dots + \lambda_k$ (bất đẳng thức Ky Fan).

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Vì $q_1 \perp v$, ta có $x^T x = 1 + \varepsilon^2$. Mặt khác $q_1^T A v = \lambda_1 q_1^T v = 0$, nên $x^T A x = q_1^T A q_1 + 2\varepsilon q_1^T A v + \varepsilon^2 v^T A v = \lambda_1 + \varepsilon^2 R(v)$. Do đó
   $$R(x) = \frac{\lambda_1 + \varepsilon^2 R(v)}{1 + \varepsilon^2} = \lambda_1 - \frac{\varepsilon^2(\lambda_1 - R(v))}{1 + \varepsilon^2},$$
   sai khác với $\lambda_1$ một lượng tỷ lệ với $\varepsilon^2$.
6. Trường hợp $k = 1$ chính là $u_1^T A u_1 \le \lambda_1$. Tổng quát, viết $U = \begin{bmatrix} u_1 & \dots & u_k \end{bmatrix}$ với $\sum_{j=1}^k u_j u_j^T \preceq I_n$ (hoặc chiếu lên cơ sở riêng $q_i$: đặt $w_i = \sum_{j=1}^k (q_i^T u_j)^2 \in [0, 1]$ với $\sum_{i=1}^n w_i = k$). Khi đó $\operatorname{tr}(U^T A U) = \sum_{i=1}^n \lambda_i w_i \le \sum_{i=1}^k \lambda_i$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một hàm $f(x) = x^T A x$ với $A$ đối xứng thực luôn có giá trị lớn nhất trên mặt cầu đơn vị $\lVert x \rVert = 1$ bằng $\lambda_{\max}(A)$. Điều gì xảy ra nếu $A$ **không đối xứng**, chẳng hạn $A = \begin{bmatrix} 0 & 4 \\ 0 & 0 \end{bmatrix}$? Hãy tính $\lambda_{\max}(A)$ và $\max_{\lVert x \rVert = 1} x^T A x$ để thấy vì sao giả thiết đối xứng trong Định lý 1 là bắt buộc.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Với $A = \begin{bmatrix} 0 & 4 \\ 0 & 0 \end{bmatrix}$, cả hai trị riêng đều bằng $0$ ($\lambda_{\max} = 0$). Nhưng $x^T A x = 4x_1 x_2$: chọn $x = \tfrac{1}{\sqrt2}(1, 1)^T$ (có $\lVert x \rVert = 1$) cho $x^T A x = 2 > 0 = \lambda_{\max}$! Nguyên nhân là $x^T A x = x^T \left(\frac{A + A^T}{2}\right) x$, nên cực trị của $x^T A x$ thực chất bằng trị riêng của **phần đối xứng** $\frac{A + A^T}{2} = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}$ (có trị riêng $\pm 2$), chứ không phải của $A$.

</details>

### Bậc 5: Khám phá mở rộng

8. Định lý 2 tìm $\lambda_k$ bằng cách cực đại hoá $R(x)$ trên phần bù trực giao của $q_1, \dots, q_{k-1}$. Nếu ta không biết trước các vector riêng $q_1, \dots, q_{k-1}$, làm thế nào để đặc trưng hoá $\lambda_k$ chỉ bằng không gian con (Định lý Min-Max Courant–Fischer: $\lambda_k = \max_{\dim V = k} \min_{x \in V \setminus \{0\}} R(x)$)? Hãy thử kiểm chứng công thức này trên một ma trận chéo $3 \times 3$ với $k = 2$.

**Luyện tập thêm.**

**Bài tập 1.** Tìm $\max x^TAx$ và $\min x^TAx$ với $\lVert x \rVert = 1$, $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, và các điểm đạt cực trị.

<details>
<summary>Đáp án</summary>

Trị riêng $4$ (hướng $(1, 1)$) và $2$ (hướng $(1, -1)$). Cực đại $4$ tại $\pm\tfrac{1}{\sqrt2}(1, 1)$, cực tiểu $2$ tại $\pm\tfrac{1}{\sqrt2}(1, -1)$.

</details>

**Bài tập 2.** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, tính $R(x)$ tại $x = (1, 0)$ và $x = (1; 0{,}9)$. So sánh với trị riêng lớn nhất.

<details>
<summary>Đáp án</summary>

$R(1, 0) = 2$. Với $x = (1; 0{,}9)$: $x^TAx = 2 + 1{,}8 + 1{,}62 = 5{,}42$, $x^Tx = 1{,}81$, $R \approx 2{,}9945$. Trị riêng lớn nhất là $3$; $x$ đã gần $(1, 1)$ nên $R$ rất gần $3$.

</details>

**Bài tập 3.** Chứng minh: với $A$ đối xứng, $\lambda_{\max} \ge a_{ii} \ge \lambda_{\min}$ với mọi $i$.

<details>
<summary>Đáp án</summary>

$a_{ii} = e_i^TAe_i = R(e_i)$, nằm giữa $\lambda_{\min}$ và $\lambda_{\max}$ theo Định lý 1.

</details>

**Bài tập 4.** Chứng minh: $\max_{\lVert x \rVert = 1}\lVert Ax \rVert = \sqrt{\lambda_{\max}(A^TA)}$ với mọi ma trận $A$.

<details>
<summary>Đáp án</summary>

$\lVert Ax \rVert^2 = x^T(A^TA)x$, với $A^TA$ đối xứng nửa xác định dương. Theo Định lý 1, cực đại trên $\lVert x \rVert = 1$ là $\lambda_{\max}(A^TA)$; lấy căn. Số này là giá trị kỳ dị lớn nhất của $A$ (Chương 11).

</details>

**Bài tập tổng hợp Chương 10 (10 bài)**

1. Chéo hóa trực giao $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ dưới dạng $Q \Lambda Q^T$.
2. Chéo hóa trực giao $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$.
3. Viết ma trận đối xứng $A$ của dạng toàn phương $q(x, y) = 3x^2 - 4xy + 5y^2$.
4. Đưa đường cong $5x^2 + 4xy + 5y^2 = 9$ về dạng chính tắc và nhận dạng hình học.
5. Dùng tiêu chuẩn Sylvester kiểm tra tính xác định dương của $A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$.
6. Tìm $c$ để $A = \begin{pmatrix} 1 & 2 \\ 2 & c \end{pmatrix}$ xác định dương.
7. Tìm phân rã Cholesky $A = L L^T$ cho $A = \begin{pmatrix} 4 & 2 \\ 2 & 10 \end{pmatrix}$.
8. Tìm giá trị lớn nhất và nhỏ nhất của thương số Rayleigh $R(x) = \dfrac{x^T A x}{x^T x}$ với $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$.
9. Chứng minh với mọi ma trận đối xứng thực $A$, hai vector riêng ứng với hai trị riêng phân biệt luôn trực giao.
10. Chứng minh nếu $A$ xác định dương thì mọi trị riêng của $A$ đều dương và $A$ khả nghịch.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 10)</summary>

1. $\Lambda = \text{diag}(3, 1)$, $Q = \tfrac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
2. $\Lambda = \text{diag}(5, 0)$, $Q = \tfrac{1}{\sqrt{5}}\begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$.
3. $A = \begin{pmatrix} 3 & -2 \\ -2 & 5 \end{pmatrix}$.
4. Trị riêng $7, 3 \implies 7u^2 + 3v^2 = 9$ (hình elip).
5. Định thức con chính: $\Delta_1 = 2 > 0, \Delta_2 = 3 > 0, \Delta_3 = 4 > 0$: xác định dương.
6. $c > 4$.
7. $L = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$.
8. $\min = \lambda_{\min} = 2$, $\max = \lambda_{\max} = 4$.
9. $\lambda_1 (v_1\cdot v_2) = (Av_1)\cdot v_2 = v_1\cdot(Av_2) = \lambda_2(v_1\cdot v_2)$.
10. $v^T A v = \lambda \lVert v\rVert^2 > 0 \implies \lambda > 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Thương Rayleigh $R(x) = x^TAx / x^Tx$ thoả $\lambda_{\min} \le R(x) \le \lambda_{\max}$.
- Trên mặt cầu đơn vị: cực đại $\lambda_{\max}$ tại vector riêng $q_1$, cực tiểu $\lambda_{\min}$ tại $q_n$; điểm dừng (Lagrange) là các vector riêng.
- $\lambda_k$ là cực đại trên các vector đơn vị trực giao với $q_1, \dots, q_{k-1}$.
- Ứng dụng: hướng phương sai lớn nhất (PCA), ước lượng trị riêng.
</div>
