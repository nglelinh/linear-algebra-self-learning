---
layout: post
title: "Chéo hoá trực giao"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "A = QΛQᵀ với Q trực giao; phân tích phổ A = Σ λᵢ qᵢqᵢᵀ và hàm của ma trận đối xứng như Aᵏ, A⁻¹, √A."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chéo hoá trực giao ma trận đối xứng: $A = Q\Lambda Q^T$;
- viết phân tích phổ $A = \sum\lambda_iq_iq_i^T$ thành tổng các phép chiếu;
- tính $A^k$, $A^{-1}$ và $\sqrt{A}$ của ma trận đối xứng.

</div>

## 1. Bài toán mở đầu

Chéo hoá thông thường $A = PDP^{-1}$ (Bài 09-04) đòi hỏi phải tính ma trận nghịch đảo $P^{-1}$—một bước tốn công và dễ mất chính xác số khi $n$ lớn. Với ma trận đối xứng, định lý phổ (Bài 10-01) cho phép ta chọn $P = Q$ có các cột trực chuẩn, khi đó $Q^{-1} = Q^T$: nghịch đảo đến "miễn phí".

Chẳng hạn với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, ta có $q_1 = \tfrac{1}{\sqrt2}(1, 1)$ (trị riêng $3$) và $q_2 = \tfrac{1}{\sqrt2}(1, -1)$ (trị riêng $1$), nên

$$
A = \underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\underbrace{\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}}_{Q^T}.
$$

**Câu hỏi:** Phép phân tích $A = Q\Lambda Q^T$ còn viết lại được thành tổng các ma trận hạng $1$ như thế nào, và tại sao nó giúp ta tính các hàm ma trận như $A^k$, $A^{-1}$, $\sqrt{A}$ hay $e^{tA}$ chỉ bằng cách áp dụng hàm lên từng trị riêng?

Khi nhân $Q\Lambda Q^T$ theo cột–hàng, ta tách được tác động của $A$ thành những phép chiếu vuông góc độc lập lên từng trục chính. Nhờ các trục này vuông góc đôi một, mọi phép nhân ma trận lặp lại đều triệt tiêu các tích chéo.

## 2. Trực giác và Khám phá

### Xoay, kéo dãn, rồi xoay ngược lại

Phép nhân $Ax = Q(\Lambda (Q^T x))$ gồm ba bước hình học rõ ràng:

1. **$Q^T x$ (xoay về hệ trục chính):** đổi toạ độ của $x$ sang cơ sở trực chuẩn $q_1, \dots, q_n$.
2. **$\Lambda(Q^T x)$ (kéo dãn độc lập):** nhân toạ độ thứ $i$ với $\lambda_i$ mà không làm xáo trộn các trục khác.
3. **$Q(\dots)$ (xoay trả về hệ toạ độ ban đầu):** đưa kết quả về hệ trục chuẩn.

Còn nếu nhìn theo từng thành phần, $A = \sum_{i=1}^n \lambda_i q_i q_i^T$: để tính $Ax$, ta chiếu $x$ lên từng trục chính $q_i$ (được $q_i q_i^T x$), kéo dãn mỗi hình chiếu theo hệ số $\lambda_i$, rồi cộng tất cả lại. Vì $q_i \perp q_j$ nên các phép chiếu $P_i = q_i q_i^T$ thoả mãn $P_i^2 = P_i$ và $P_i P_j = 0$ khi $i \neq j$. Nhờ tính chất triệt tiêu chéo này, mọi hàm $f$ tác động lên $A$ chỉ đơn giản là tác động lên từng $\lambda_i$.

### Tương tác: Chéo hoá trực giao

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=sym" title="Minh hoạ: chéo hoá trực giao A = QΛQᵀ" description="Với A đối xứng, P là phép quay (trực giao): quay về trục chính, kéo dãn theo Λ, quay lại." height="660px" %}

### Video ngắn: Chéo hoá trực giao và phân tích phổ

{% include reel.html
   src="la-1002-orthogonal-diagonalization.mp4"
   caption="Ba bước xoay – kéo dãn – xoay trả về của A = QΛQᵀ, phân tích phổ thành tổng các phép chiếu hạng một, tính nhanh Aᵏ, A⁻¹, √A và ứng dụng làm trắng dữ liệu ZCA." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chéo hoá trực giao).** Ma trận $A \in \mathbb{R}^{n \times n}$ **chéo hoá trực giao được** nếu tồn tại ma trận trực giao $Q$ ($Q^TQ = I$) và ma trận đường chéo $\Lambda$ sao cho

$$
A = Q\Lambda Q^T.
$$
</div>

Theo định lý phổ (Bài 10-01), $A$ chéo hoá trực giao được khi và chỉ khi $A$ đối xứng. Quy trình thực hành gồm ba bước:

1. Tìm các trị riêng (thực) của $A$.
2. Với mỗi trị riêng, tìm cơ sở của không gian riêng rồi trực chuẩn hoá bằng Gram–Schmidt.
3. Ghép các vector đơn vị thành cột của $Q$, trị riêng tương ứng thành đường chéo của $\Lambda$.

Nhân ra $Q\Lambda Q^T$ theo cột–hàng ta thu được dạng phân tích phổ:

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân tích phổ).** Nếu $A$ đối xứng với cơ sở trực chuẩn vector riêng $q_1, \dots, q_n$ và trị riêng $\lambda_1, \dots, \lambda_n$ thì

$$
A = \lambda_1q_1q_1^T + \lambda_2q_2q_2^T + \dots + \lambda_nq_nq_n^T.
$$

Mỗi $q_iq_i^T$ là phép chiếu vuông góc lên đường thẳng $\operatorname{span}(q_i)$ (Bài 07-04).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $Q = \begin{bmatrix} q_1 & \dots & q_n \end{bmatrix}$ và $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó $Q\Lambda = \begin{bmatrix} \lambda_1 q_1 & \dots & \lambda_n q_n \end{bmatrix}$. Nhân với $Q^T$ có các hàng là $q_1^T, \dots, q_n^T$ theo quy tắc cột–hàng cho ngay $A = Q\Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T$.
</div>

Vì $P_i = q_iq_i^T$ là các phép chiếu trực giao lẫn nhau ($P_i P_j = 0$ khi $i \neq j$ và $P_i^2 = P_i$), ta có $A^k = \sum_{i=1}^n \lambda_i^k q_iq_i^T$. Tổng quát hơn:

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hàm của ma trận đối xứng).** Với $A = Q\Lambda Q^T$ và hàm số $f$ xác định tại mọi trị riêng $\lambda_i$ của $A$, ta định nghĩa

$$
f(A) = Q\,f(\Lambda)\,Q^T = \sum_{i=1}^n f(\lambda_i)\,q_iq_i^T.
$$
</div>

Các trường hợp thường gặp:

- $A^{-1} = \sum \lambda_i^{-1} q_i q_i^T$ khi mọi $\lambda_i \neq 0$.
- $\sqrt{A} = \sum \sqrt{\lambda_i}\,q_i q_i^T$ khi mọi $\lambda_i \ge 0$; đây là ma trận đối xứng duy nhất có trị riêng không âm và bình phương bằng $A$.
- $e^{tA} = \sum e^{t\lambda_i} q_i q_i^T$ (Bài 09-07).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân tích phổ).** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, ta có $q_1 = \tfrac{1}{\sqrt2}(1, 1)^T$ ($\lambda_1 = 3$) và $q_2 = \tfrac{1}{\sqrt2}(1, -1)^T$ ($\lambda_2 = 1$). Các ma trận chiếu hạng $1$ là

$$
q_1q_1^T = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}, \qquad q_2q_2^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}.
$$

Do đó phân tích phổ của $A$ là $3q_1q_1^T + 1\cdot q_2q_2^T = \tfrac{1}{2}\begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix} = A$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Luỹ thừa và căn bậc hai ma trận).** Vẫn với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, áp dụng $f(A) = \sum f(\lambda_i) q_i q_i^T$:

$$
A^k = \frac{3^k}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad \sqrt{A} = \frac{1}{2}\begin{bmatrix} \sqrt3 + 1 & \sqrt3 - 1 \\ \sqrt3 - 1 & \sqrt3 + 1 \end{bmatrix}.
$$

Kiểm tra: phần tử $(1,1)$ của $(\sqrt A)^2$ là $\tfrac14\big[(\sqrt3 + 1)^2 + (\sqrt3 - 1)^2\big] = \tfrac14 \cdot 8 = 2$, phần tử $(1,2)$ là $\tfrac14 \cdot 2(\sqrt3 + 1)(\sqrt3 - 1) = 1$, đúng bằng $A$.
</div>

## 5. Ứng dụng

Trong học máy, dữ liệu có ma trận hiệp phương sai $C$ (đối xứng, trị riêng dương) thường được **làm trắng** (whitening) trước khi huấn luyện: thay mỗi điểm dữ liệu $x$ đã trừ trung bình bằng $C^{-1/2}x$, trong đó

$$
C^{-1/2} = \sum_{i=1}^n \lambda_i^{-1/2} q_i q_i^T.
$$

Dữ liệu mới có hiệp phương sai $C^{-1/2} C C^{-1/2} = I$: các đặc trưng không còn tương quan và đều có phương sai bằng $1$. Về mặt hình học, phép làm trắng xoay dữ liệu về các trục chính, co mỗi trục theo nghịch đảo độ lệch chuẩn $1/\sqrt{\lambda_i}$, rồi xoay trả lại về hệ trục ban đầu (ZCA whitening).

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Chéo hoá trực giao ma trận $A = \begin{bmatrix} 3 & 4 \\ 4 & -3 \end{bmatrix}$ thành $Q\Lambda Q^T$ và viết phân tích phổ của $A$.
2. Dùng phân tích phổ của $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ (có $\lambda_1 = 6$, $\lambda_2 = 1$) để tính $A^{-1}$ và $A^2$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $\operatorname{tr} A = 0$, $\det A = -25 \implies \lambda_1 = 5, \lambda_2 = -5$. Với $\lambda_1 = 5$: $(A - 5I)v = 0 \implies q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$. Với $\lambda_2 = -5$: $q_2 = \frac{1}{\sqrt{5}}(-1, 2)^T$. Vậy $Q = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $\Lambda = \operatorname{diag}(5, -5)$, và $A = 5q_1q_1^T - 5q_2q_2^T$.
2. Với $q_1 = \frac{1}{\sqrt{5}}(2, 1)^T$ và $q_2 = \frac{1}{\sqrt{5}}(1, -2)^T$:
   $A^{-1} = \frac{1}{6}q_1q_1^T + q_2q_2^T = \frac{1}{30}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac{1}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$.
   $A^2 = 36 q_1q_1^T + q_2q_2^T = \frac{1}{5}\begin{bmatrix} 145 & 70 \\ 70 & 40 \end{bmatrix} = \begin{bmatrix} 29 & 14 \\ 14 & 8 \end{bmatrix}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Trong phân tích phổ $A = \sum_{i=1}^n \lambda_i q_i q_i^T$, tại sao tổng các ma trận chiếu $\sum_{i=1}^n q_i q_i^T$ luôn bằng ma trận đơn vị $I$?
4. Ma trận đối xứng $A$ phải thoả mãn điều kiện gì về trị riêng để tồn tại căn bậc hai đối xứng $\sqrt{A}$ (với các phần tử thực), và để $A^{-1}$ tồn tại?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Vì $q_1, \dots, q_n$ là cơ sở trực chuẩn của $\mathbb{R}^n$, $Q$ trực giao nên $\sum_{i=1}^n q_i q_i^T = Q I Q^T = Q Q^T = I$. Mọi vector $x$ bằng tổng các hình chiếu của nó lên các trục trực chuẩn.
4. Để $\sqrt{A}$ có phần tử thực, mọi trị riêng của $A$ phải không âm ($\lambda_i \ge 0$). Để $A^{-1}$ tồn tại, mọi trị riêng của $A$ phải khác $0$ ($\lambda_i \neq 0$).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $A = Q\Lambda Q^T$ là ma trận đối xứng và $p(t) = c_0 + c_1 t + \dots + c_m t^m$ là một đa thức bất kỳ. Chứng minh rằng $p(A) = c_0 I + c_1 A + \dots + c_m A^m$ đúng bằng $Q\,p(\Lambda)\,Q^T = \sum_{i=1}^n p(\lambda_i) q_i q_i^T$.
6. Chứng minh rằng nếu $A$ đối xứng có mọi trị riêng $\lambda_i \ge 0$, thì ma trận $B = \sum_{i=1}^n \sqrt{\lambda_i}\,q_i q_i^T$ là ma trận đối xứng có trị riêng không âm duy nhất thoả mãn $B^2 = A$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Vì $A^k = Q\Lambda^k Q^T$ với mọi $k \ge 0$ (kể cả $A^0 = I = Q I Q^T$), ta có $p(A) = \sum_{k=0}^m c_k Q\Lambda^k Q^T = Q\left(\sum_{k=0}^m c_k \Lambda^k\right)Q^T = Q\,p(\Lambda)\,Q^T = \sum_{i=1}^n p(\lambda_i)q_i q_i^T$.
6. Dễ thấy $B^T = B$, các trị riêng của $B$ là $\sqrt{\lambda_i} \ge 0$, và $B^2 = \sum_i \lambda_i q_i q_i^T = A$. Nếu $C$ cũng đối xứng có trị riêng $\mu_j \ge 0$ và $C^2 = A$, thì mọi không gian riêng của $C$ ứng với $\mu_j$ là không gian con của không gian riêng của $A$ ứng với $\lambda = \mu_j^2$; vì $\mu_j \ge 0$ xác định duy nhất $\mu_j = \sqrt{\lambda}$ trên không gian riêng đó, suy ra $C = B$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. So sánh hai cách phân tích làm trắng dữ liệu cho ma trận hiệp phương sai $C = Q\Lambda Q^T$: **PCA whitening** dùng $W_{\text{PCA}} = \Lambda^{-1/2} Q^T$ và **ZCA whitening** dùng $W_{\text{ZCA}} = Q\Lambda^{-1/2} Q^T$. Cả hai có đều cho ma trận hiệp phương sai $I$ sau khi biến đổi không, và tại sao ZCA thường được ưu tiên khi dữ liệu là ảnh?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Cả hai đều cho hiệp phương sai bằng $I$: $W_{\text{PCA}} C W_{\text{PCA}}^T = \Lambda^{-1/2} Q^T (Q\Lambda Q^T) Q \Lambda^{-1/2} = I$, và $W_{\text{ZCA}} C W_{\text{ZCA}}^T = Q \Lambda^{-1/2} \Lambda \Lambda^{-1/2} Q^T = I$. Tuy nhiên, $W_{\text{PCA}}$ giữ dữ liệu trong hệ trục chính đã xoay, làm các điểm ảnh bị trộn lẫn mất cấu trúc không gian; còn $W_{\text{ZCA}}$ xoay trả lại về hệ toạ độ ban đầu ($Q$ ở bên trái), nên dữ liệu làm trắng vẫn gần với ảnh gốc nhất theo chuẩn bình phương trung bình.

</details>

### Bậc 5: Khám phá mở rộng

8. Với một ma trận thực đối xứng $A$ có trị riêng âm (ví dụ $\lambda = -1$), ta không thể lấy $\sqrt{A}$ thực, nhưng liệu hàm $\cos(A)$ hay $\sin(A)$ có định nghĩa được qua phân tích phổ không? Hãy kiểm tra xem $\cos^2(A) + \sin^2(A) = I$ có còn đúng với mọi ma trận đối xứng $A$ không.

**Luyện tập thêm.**

**Bài tập 1.** Chéo hoá trực giao $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ và viết phân tích phổ.

<details>
<summary>Đáp án</summary>

$\lambda = 6$ với $q_1 = \tfrac{1}{\sqrt5}(2, 1)$, $\lambda = 1$ với $q_2 = \tfrac{1}{\sqrt5}(1, -2)$. $Q = \tfrac{1}{\sqrt5}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}$, $\Lambda = \operatorname{diag}(6, 1)$, $A = \tfrac65\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \tfrac15\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}$.

</details>

**Bài tập 2.** Dùng phân tích phổ tính $A^{-1}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$A^{-1} = \tfrac13 q_1q_1^T + q_2q_2^T = \tfrac16\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \tfrac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

</details>

**Bài tập 3.** Chéo hoá trực giao $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Ví dụ 2, Bài 10-01) và tính $A^k$.

<details>
<summary>Đáp án</summary>

Với $P_1 = \tfrac13\mathbf{1}\mathbf{1}^T$ (chiếu lên $\mathbf{1}$) và $P_2 = I - P_1$ (chiếu lên mặt phẳng): $A = 4P_1 + P_2$, nên $A^k = 4^kP_1 + P_2 = I + \tfrac{4^k - 1}{3}\mathbf{1}\mathbf{1}^T$.

</details>

**Bài tập 4.** Chứng minh: nếu $A$ đối xứng và $A^2 = A$ thì $A$ là phép chiếu vuông góc lên $\operatorname{Col}(A)$.

<details>
<summary>Đáp án</summary>

Trị riêng thoả $\lambda^2 = \lambda$, nên $\lambda \in \{0, 1\}$. Phân tích phổ cho $A = \sum_{\lambda_i = 1}q_iq_i^T$, là phép chiếu vuông góc lên không gian sinh bởi các $q_i$ ứng với $1$, chính là $\operatorname{Col}(A)$.

</details>

**Bài tập 5.** Chéo hoá trực giao $A = \begin{bmatrix} 7 & 2 \\ 2 & 4 \end{bmatrix}$ dưới dạng $A = Q\Lambda Q^T$ và viết phân tích phổ.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} A = 11$, $\det A = 24$, nên trị riêng là $\lambda_1 = 8$ với $q_1 = \frac{1}{\sqrt{5}}(2, 1)$ và $\lambda_2 = 3$ với $q_2 = \frac{1}{\sqrt{5}}(-1, 2)$. Vậy
$$Q = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \quad \Lambda = \operatorname{diag}(8, 3), \quad A = \frac{8}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac{3}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}.$$

</details>

**Bài tập 6.** Tính căn bậc hai đối xứng xác định dương $\sqrt{A}$ của $A = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ sao cho $(\sqrt{A})^2 = A$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng là $\lambda_1 = 9$ với $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ và $\lambda_2 = 1$ với $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Do đó
$$\sqrt{A} = Q\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}Q^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}.$$
Kiểm tra: $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}^2 = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$.

</details>

**Bài tập 7.** Dùng chéo hoá trực giao để tính $e^{tA}$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng $\lambda_1 = 2$ với $q_1 = \frac{1}{\sqrt{2}}(1, 1)$ và $\lambda_2 = 0$ với $q_2 = \frac{1}{\sqrt{2}}(-1, 1)$. Khi đó
$$e^{tA} = e^{2t}q_1 q_1^T + e^0 q_2 q_2^T = \frac{e^{2t}}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} e^{2t}+1 & e^{2t}-1 \\ e^{2t}-1 & e^{2t}+1 \end{bmatrix}.$$

</details>

**Bài tập 8.** Chéo hoá trực giao ma trận $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$\det(A - \lambda I) = (2 - \lambda)\left[(1 - \lambda)^2 - 1\right] = -\lambda(2 - \lambda)^2$, nên $\lambda = 2$ (bội $2$) và $\lambda = 0$ (bội $1$).
- $E_2$: cơ sở trực chuẩn $\left\{(0, 1, 0),\, \frac{1}{\sqrt{2}}(1, 0, 1)\right\}$.
- $E_0$: cơ sở trực chuẩn $\left\{\frac{1}{\sqrt{2}}(-1, 0, 1)\right\}$.
Vậy $Q = \begin{bmatrix} 0 & 1/\sqrt{2} & -1/\sqrt{2} \\ 1 & 0 & 0 \\ 0 & 1/\sqrt{2} & 1/\sqrt{2} \end{bmatrix}$ và $\Lambda = \operatorname{diag}(2, 2, 0)$.

</details>

**Bài tập 9.** Chứng minh rằng nếu $A$ chéo hoá trực giao được thành $A = Q\Lambda Q^T$, thì $\sum_{i,j} a_{ij}^2 = \operatorname{tr}(A^2) = \sum_{i=1}^n \lambda_i^2$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A$ đối xứng, $\operatorname{tr}(A^2) = \operatorname{tr}(A^T A) = \sum_{i,j} a_{ij}^2$. Mặt khác $A^2 = Q\Lambda^2 Q^T$, và vết bất biến dưới phép đồng dạng nên $\operatorname{tr}(A^2) = \operatorname{tr}(Q\Lambda^2 Q^T) = \operatorname{tr}(\Lambda^2) = \sum_{i=1}^n \lambda_i^2$.

</details>

**Bài tập 10 (nâng cao).** Cho ma trận hiệp phương sai $C$ đối xứng có các trị riêng dương $\lambda_1, \dots, \lambda_n > 0$ và phân tích phổ $C = \sum_{i=1}^n \lambda_i q_i q_i^T$. Chứng minh ma trận làm trắng $W = C^{-1/2} = \sum_{i=1}^n \lambda_i^{-1/2} q_i q_i^T$ thoả mãn $W^T C W = I$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $C = Q\Lambda Q^T$ và $W = Q\Lambda^{-1/2}Q^T$. Vì $W$ đối xứng nên $W^T = W$, suy ra
$$W^T C W = (Q\Lambda^{-1/2}Q^T)(Q\Lambda Q^T)(Q\Lambda^{-1/2}Q^T) = Q\Lambda^{-1/2}\Lambda\Lambda^{-1/2}Q^T = QQ^T = I.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận đối xứng: $A = Q\Lambda Q^T$, $Q^{-1} = Q^T$.
- Phân tích phổ: $A = \sum\lambda_iq_iq_i^T$, tổng các phép chiếu lên trục chính có trọng số.
- $f(A) = Qf(\Lambda)Q^T$: $A^k$, $A^{-1}$, $\sqrt A$, $e^{tA}$.
- Ứng dụng: làm trắng dữ liệu bằng $C^{-1/2}$.
</div>
