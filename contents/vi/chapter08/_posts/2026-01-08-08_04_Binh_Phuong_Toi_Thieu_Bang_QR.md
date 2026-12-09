---
layout: post
title: "Bình phương tối thiểu bằng QR"
chapter: '08'
order: 4
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Giải bình phương tối thiểu qua Rx = Qᵀb, tránh lập AᵀA; so sánh độ ổn định số với phương trình chuẩn."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải bài toán bình phương tối thiểu bằng phân rã $A = QR$ qua hệ tam giác trên $R\hat{x} = Q^T b$;
- giải thích vì sao lập $A^T A$ làm bình phương số điều kiện và mất gấp đôi số chữ số chính xác;
- chọn phương pháp phù hợp (phương trình chuẩn, QR, SVD/`lstsq`) cho một bài toán thực tế.

</div>

## 1. Bài toán mở đầu

Khớp đa thức bậc 14 vào 30 điểm cách đều trên $[0, 1]$, với dữ liệu được sinh đúng từ đa thức có mọi hệ số bằng $1$. Lý thuyết nói nghiệm bình phương tối thiểu phải là đúng các hệ số $1$ đó. Thế nhưng trên máy tính, giải phương trình chuẩn $A^T A \hat{x} = A^T b$ bằng NumPy cho các hệ số sai tới khoảng $5$ (hoàn toàn vô dụng), trong khi giải bằng phân rã QR cho sai số chỉ khoảng $10^{-6}$.

**Câu hỏi:** Cùng một bài toán, cùng một máy tính, vì sao phương trình chuẩn lại sụp đổ về độ chính xác số học, và phân rã $A = QR$ giải quyết vấn đề này như thế nào?

## 2. Trực giác và Khám phá

Độ nhạy của một hệ phương trình đối với sai số làm tròn được đo bằng *số điều kiện* $\kappa(A)$ (sẽ được định nghĩa chính xác qua giá trị kỳ dị ở Chương 11). Quy tắc thực hành trong số học dấu phẩy động 64-bit (có khoảng 16 chữ số chính xác): giải một hệ có số điều kiện $\kappa$ làm mất khoảng $\log_{10} \kappa$ chữ số chính xác.

Khi lập tích $A^T A$, ta đã **bình phương số điều kiện**: $\kappa(A^T A) = \kappa(A)^2$. Trong bài toán đa thức bậc 14 ở trên, $\kappa(A) \approx 3 \times 10^{10}$:
- Giải bằng QR làm việc trực tiếp trên $A$ và chỉ nhân với ma trận trực giao $Q^T$ (vốn bảo toàn độ dài và không khuếch đại sai số, Bài 07-07), nên mất khoảng $\log_{10}(3 \times 10^{10}) \approx 10$ chữ số, còn lại khoảng 6 chữ số đúng (sai số $\approx 10^{-6}$).
- Giải bằng phương trình chuẩn phải đối mặt với $\kappa(A^T A) \approx 10^{17}$, vượt quá giới hạn 16 chữ số của máy tính: mất *toàn bộ* chữ số chính xác!

Về mặt hình học, $QQ^T b$ là hình chiếu của $b$ lên $\operatorname{Col} A$, và $Q^T b$ chính là toạ độ của hình chiếu đó theo cơ sở trực chuẩn $q_1, \dots, q_n$. Hệ tam giác trên $R\hat{x} = Q^T b$ chỉ đơn giản là bước đổi toạ độ từ cơ sở trực chuẩn $Q$ về cơ sở các cột của $A$.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=qr" title="Minh hoạ: phương trình chuẩn hay QR" description="Làm tròn ít chữ số và tăng bậc: phương trình chuẩn mất chính xác nhanh hơn QR vì cond(AᵀA) = cond(A)²." height="680px" %}

### Video ngắn: Bình phương tối thiểu bằng phân rã QR

{% include reel.html
   src="la-0804-qr-least-squares.mp4"
   caption="Vì sao phương trình chuẩn bình phương chỉ số điều kiện κ(A) làm mất chữ số chính xác, cách phân rã QR rút gọn bài toán về Rx̂ = Qᵀb cùng sai số Pythagoras và mẹo dịch tâm dữ liệu." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bình phương tối thiểu bằng phân rã QR).** Cho $A$ cỡ $m \times n$ có các cột độc lập tuyến tính và $A = QR$ là phân rã QR của $A$ (Bài 07-06), trong đó $Q$ có các cột trực chuẩn và $R$ là ma trận tam giác trên khả nghịch. Nghiệm bình phương tối thiểu duy nhất của $Ax = b$ là nghiệm của hệ tam giác trên

$$
R\hat{x} = Q^T b.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Thay $A = QR$ vào phương trình chuẩn $A^T A \hat{x} = A^T b$: vì $Q^T Q = I_n$, ta có $A^T A = R^T Q^T Q R = R^T R$ và $A^T b = R^T Q^T b$. Phương trình chuẩn trở thành $R^T R \hat{x} = R^T Q^T b$. Vì các cột của $A$ độc lập tuyến tính nên $R$ khả nghịch (đường chéo dương), suy ra $R^T$ cũng khả nghịch. Nhân hai vế bên trái với $(R^T)^{-1}$ ta thu được $R\hat{x} = Q^T b$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Số điều kiện của $A^T A$, phát biểu; chứng minh ở Chương 11).** Với mọi ma trận $A$ có các cột độc lập tuyến tính,

$$
\kappa_2(A^T A) = \kappa_2(A)^2.
$$
</div>

**Chọn phương pháp nào trong thực tế?**
- **Phương trình chuẩn:** Nhanh nhất (lập $A^T A$ tốn khoảng $mn^2$ phép tính, sau đó giải hệ $n \times n$), đủ tốt khi các cột của $A$ "khá độc lập" ($\kappa(A)$ nhỏ, ví dụ dưới $10^4$). Phù hợp khi $m$ rất lớn và $n$ nhỏ.
- **QR (Householder):** Chậm hơn khoảng hai lần, nhưng ổn định; là lựa chọn mặc định của các thư viện thống kê.
- **SVD (`numpy.linalg.lstsq`):** Chậm nhất, nhưng xử lý được cả trường hợp các cột gần phụ thuộc hoặc phụ thuộc hoàn toàn (trả về nghiệm chuẩn nhỏ nhất, Chương 11).

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo giảm số điều kiện cho mọi phương pháp:** Chuẩn hoá dữ liệu (trừ trung bình và chia cho độ lệch chuẩn của từng cột) trước khi khớp. Với đa thức trên $[a, b]$, hãy đổi biến về $[-1, 1]$ (ví dụ $s = 2t - 1$ khi $t \in [0, 1]$) hoặc dùng đa thức trực giao (Legendre, Chebyshev) để giảm mạnh $\kappa(A)$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bằng QR và thế ngược).** Giải bài toán bình phương tối thiểu $Ax = b$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$ và $b = (1, 0, 0)^T$. Từ Bài tập 1, Bài 07-06, ta có

$$
q_1 = \frac{1}{\sqrt{2}}(1, 1, 0)^T, \quad q_2 = \frac{1}{\sqrt{6}}(1, -1, 2)^T, \quad R = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}.
$$

Tính $Q^T b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = \begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{6} \end{bmatrix}$. Thế ngược vào hệ $R\hat{x} = Q^T b$:

$$
\sqrt{\tfrac{3}{2}}\, \hat{x}_2 = \tfrac{1}{\sqrt{6}} \implies \hat{x}_2 = \tfrac{1}{3}, \qquad \sqrt{2}\, \hat{x}_1 + \tfrac{1}{\sqrt{2}} \cdot \tfrac{1}{3} = \tfrac{1}{\sqrt{2}} \implies \hat{x}_1 = \tfrac{1}{3}.
$$

Kiểm tra lại bằng phương trình chuẩn: $A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $A^T b = (1, 1)^T$, cũng cho nghiệm $\hat{x} = (\tfrac{1}{3}, \tfrac{1}{3})^T$. Hình chiếu là $A\hat{x} = \tfrac{1}{3}(2, 1, 1)^T$, khớp với Bài tập 2, Bài 07-06.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính sai số bình phương tối thiểu trực tiếp từ $Q^T b$).** Với dữ liệu ở Ví dụ 1, thay vì tính $A\hat{x}$ rồi trừ khỏi $b$, ta có thể dùng định lý Pythagore: vì $\lVert A\hat{x} \rVert^2 = \lVert Q(Q^T b) \rVert^2 = \lVert Q^T b \rVert^2$, nên

$$
\lVert b - A\hat{x} \rVert^2 = \lVert b \rVert^2 - \lVert Q^T b \rVert^2 = 1 - \left(\frac{1}{2} + \frac{1}{6}\right) = \frac{1}{3}.
$$
</div>

## 5. Ứng dụng

- **Lọc Kalman dạng căn bậc hai và bình phương tối thiểu đệ quy:** Trong định vị ô tô tự lái hay máy bay, dữ liệu cảm biến đến liên tục và nghiệm bình phương tối thiểu phải được cập nhật hàng trăm lần mỗi giây. Các bộ lọc Kalman dạng "căn bậc hai" cập nhật trực tiếp thừa số tam giác $R$ của phân rã QR thay vì ma trận $A^T A$, chính vì lý do ổn định số: khi chạy hàng giờ liền, sai số làm tròn tích luỹ trong $A^T A$ có thể làm ma trận mất tính xác định dương và khiến bộ lọc phân kỳ.
- **Thư viện thống kê và khoa học dữ liệu:** Hàm `lm()` trong R và lớp `LinearRegression` trong nhiều gói tính toán đều sử dụng phân rã QR (hoặc SVD) làm bộ giải mặc định thay cho phương trình chuẩn.

## 6. Bài tập và mở rộng

**Tầng 1 (Kiểm tra khái niệm).** Nếu một ma trận $A$ có số điều kiện $\kappa(A) = 10^6$, ước lượng số chữ số chính xác bị mất khi giải bình phương tối thiểu bằng QR và bằng phương trình chuẩn trên máy tính dấu phẩy động 64-bit (khoảng 16 chữ số).

<details markdown="1">
<summary>Đáp án</summary>

Với QR, ta mất khoảng $\log_{10}(10^6) = 6$ chữ số (còn lại khoảng $10$ chữ số đúng). Với phương trình chuẩn, $\kappa(A^T A) = 10^{12}$, nên mất khoảng $12$ chữ số (chỉ còn lại khoảng $4$ chữ số đúng).

</details>

**Tầng 2 (Tính toán cơ bản).** Cho phân rã $A = QR$ với $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \\ 0 & 0 \end{bmatrix}$ và $R = \begin{bmatrix} 2 & 4 \\ 0 & 3 \end{bmatrix}$. Giải bài toán bình phương tối thiểu $Ax \approx (5, 2, 7)^T$ bằng $R\hat{x} = Q^T b$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $Q^T b = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$. Thế ngược: $3\hat{x}_2 = 5 \implies \hat{x}_2 = \tfrac{5}{3}$, và $2\hat{x}_1 + 4\left(\tfrac{5}{3}\right) = 2 \implies 2\hat{x}_1 = -\tfrac{14}{3} \implies \hat{x}_1 = -\tfrac{7}{3}$. Vậy $\hat{x} = \left(-\tfrac{7}{3}, \tfrac{5}{3}\right)^T$.

</details>

**Tầng 3 (Vận dụng).** Khớp đường thẳng $y = a + bt$ tại $t = 500, 501, 502$ với $y = 2, 4, 5$. So sánh tính trực giao của hai cột trong ma trận thiết kế ban đầu $A$ với ma trận $A'$ sau khi dịch tâm $s = t - 501$.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận ban đầu $A = \begin{bmatrix} 1 & 500 \\ 1 & 501 \\ 1 & 502 \end{bmatrix}$ có hai cột gần như song song (số điều kiện rất lớn). Sau khi dịch tâm $s = t - 501$, ma trận mới $A' = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \end{bmatrix}$ có hai cột trực giao! Khi đó giải rất ổn định: $a' = \frac{2+4+5}{3} = \frac{11}{3}$, $b = \frac{-2 + 5}{2} = \frac{3}{2}$, suy ra $y = \frac{11}{3} + \frac{3}{2}(t - 501)$.

</details>

**Tầng 4 (Chứng minh và Phân tích).** Cho $A = QR$ với $Q$ cỡ $m \times n$ có các cột trực chuẩn và $R$ khả nghịch. Chứng minh rằng hình chiếu vuông góc lên $\operatorname{Col} A$ thoả $P = A(A^T A)^{-1} A^T = Q Q^T$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A^T A = (QR)^T (QR) = R^T Q^T Q R = R^T R$, nên $(A^T A)^{-1} = R^{-1} (R^T)^{-1}$. Do đó:

$$
P = QR \left(R^{-1} (R^T)^{-1}\right) R^T Q^T = Q (R R^{-1}) ((R^T)^{-1} R^T) Q^T = Q Q^T.
$$

</details>

**Tầng 5 (Mở rộng và Thách thức).** Trong phân rã *QR đầy đủ*, $Q_{\text{full}} = [Q \;\; Q_\perp]$ là ma trận vuông trực giao $m \times m$ và $\begin{bmatrix} R \\ 0 \end{bmatrix}$ cỡ $m \times n$. Chứng minh rằng $\lVert Ax - b \rVert^2 = \lVert Q_{\text{full}}^T (Ax - b) \rVert^2 = \lVert Rx - Q^T b \rVert^2 + \lVert Q_\perp^T b \rVert^2$, từ đó thấy ngay vì sao $R\hat{x} = Q^T b$ cực tiểu hoá sai số mà không cần đi qua phương trình chuẩn!

---

**Luyện tập thêm.**

**Bài tập 1.** Dùng phân rã QR của $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \\ 0 & 0 \end{bmatrix}$ để giải bình phương tối thiểu $Ax = (3, 9, 2)$.

<details>
<summary>Đáp án</summary>

$q_1 = (\tfrac35, \tfrac45, 0)$, $q_2 = (-\tfrac45, \tfrac35, 0)$, $R = \begin{bmatrix} 5 & 4 \\ 0 & 3 \end{bmatrix}$ (như Ví dụ 2, Bài 07-06). $Q^Tb = (9, 3)$, nên $\hat{x} = (1, 1)$. Phần dư $(0, 0, 2)$ vuông góc với mặt phẳng toạ độ $x_3 = 0$ chứa $\operatorname{Col} A$.

</details>

**Bài tập 2.** Chứng minh: nếu $A = QR$ thì sai số bình phương tối thiểu là $\lVert b \rVert^2 - \lVert Q^Tb \rVert^2$.

<details>
<summary>Đáp án</summary>

$A\hat{x} = QQ^Tb$ và $\lVert QQ^Tb \rVert = \lVert Q^Tb \rVert$ vì các cột của $Q$ trực chuẩn. Theo Pythagore, $\lVert b - A\hat{x} \rVert^2 = \lVert b \rVert^2 - \lVert A\hat{x} \rVert^2 = \lVert b \rVert^2 - \lVert Q^Tb \rVert^2$.

</details>

**Bài tập 3.** Với $A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix}$ (ma trận Läuchli), tính $A^TA$. Điều gì xảy ra trên máy khi $\varepsilon = 10^{-8}$?

<details>
<summary>Đáp án</summary>

$A^TA = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}$. Với $\varepsilon = 10^{-8}$, $\varepsilon^2 = 10^{-16}$ nhỏ hơn đơn vị làm tròn, nên máy lưu $1 + \varepsilon^2$ thành $1$, và $A^TA$ thành ma trận suy biến $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, dù các cột của $A$ độc lập. QR không gặp vấn đề này.

</details>

**Bài tập 4 (lập trình).** So sánh `numpy.linalg.lstsq`, phương trình chuẩn và QR trên ma trận Vandermonde $30 \times (d+1)$ với $t$ cách đều trên $[0, 1]$, $d = 5, 10, 14$, dữ liệu $b = A\mathbf{1}$. Đo $\max \lvert \hat{x} - \mathbf{1} \rvert$.

<details>
<summary>Đáp án</summary>

Với $d = 5$ cả ba gần đúng. Khi $d$ tăng, phương trình chuẩn hỏng trước (với $d = 14$, sai số cỡ $1$ trở lên vì $\kappa(A^TA) \approx 10^{17}$), còn QR và `lstsq` giữ sai số khoảng $10^{-6}$, đúng như $\kappa(A) \approx 3 \times 10^{10}$ dự đoán.

</details>

**Bài tập 5 (cơ bản).** Dùng phân rã QR của $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$ (với $q_1 = \frac{1}{\sqrt{2}}(1, 1, 0)^T$, $q_2 = \frac{1}{\sqrt{6}}(1, -1, 2)^T$, $R = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}$) để giải bình phương tối thiểu $Ax = (2, 0, 2)^T$ bằng $R\hat{x} = Q^T b$.

<details markdown="1">
<summary>Đáp án</summary>

$Q^T b = \begin{bmatrix} 2/\sqrt{2} \\ 6/\sqrt{6} \end{bmatrix} = \begin{bmatrix} \sqrt{2} \\ \sqrt{6} \end{bmatrix}$. Thế ngược: $\sqrt{\frac{3}{2}}\,\hat{x}_2 = \sqrt{6} \implies \hat{x}_2 = 2$; rồi $\sqrt{2}\,\hat{x}_1 + \frac{1}{\sqrt{2}}(2) = \sqrt{2} \implies \hat{x}_1 = 0$. Vậy $\hat{x} = (0, 2)^T$.

</details>

**Bài tập 6 (cơ bản).** Cho phân rã $A = QR$ với $Q = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 2 & -2 \\ 1 & 2 \end{bmatrix}$, $R = \begin{bmatrix} 3 & 3 \\ 0 & 3 \end{bmatrix}$ và $b = (3, 3, 6)^T$. Tìm $\hat{x}$ từ $R\hat{x} = Q^T b$ và tính sai số bình phương tối thiểu $\lVert b - A\hat{x} \rVert$.

<details markdown="1">
<summary>Đáp án</summary>

$Q^T b = \frac{1}{3}(18, 9)^T = (6, 3)^T$. Giải $3\hat{x}_2 = 3 \implies \hat{x}_2 = 1$ và $3\hat{x}_1 + 3(1) = 6 \implies \hat{x}_1 = 1$, nên $\hat{x} = (1, 1)^T$. Sai số: $\lVert b - A\hat{x} \rVert = \sqrt{\lVert b \rVert^2 - \lVert Q^T b \rVert^2} = \sqrt{54 - 45} = 3$.

</details>

**Bài tập 7 (vận dụng).** Cho $A = QR$ với $Q$ cỡ $m \times n$ có các cột trực chuẩn và $R$ cỡ $n \times n$ khả nghịch. Chứng minh phương trình chuẩn $A^T A \hat{x} = A^T b$ rút gọn trực tiếp thành $R\hat{x} = Q^T b$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $A = QR$ vào phương trình chuẩn: $R^T Q^T Q R \hat{x} = R^T Q^T b$. Vì $Q^T Q = I_n$, vế trái còn $R^T R \hat{x}$. Vì $R$ khả nghịch nên $R^T$ khả nghịch; nhân hai vế với $(R^T)^{-1}$ thu được $R\hat{x} = Q^T b$.

</details>

**Bài tập 8 (vận dụng).** Trong bình phương tối thiểu đệ quy (RLS), giả sử ta đã có $A_k = Q_k R_k$ và $c_k = Q_k^T b_k$. Khi nhận thêm một hàng mới $a_{k+1}^T$ và giá trị đo $b_{k+1}$, thuật toán chỉ ghép $\begin{bmatrix} R_k \\ a_{k+1}^T \end{bmatrix}$ rồi dùng phép quay trực giao đưa về dạng tam giác trên $R_{k+1}$. Giải thích vì sao cách này không cần lưu lại toàn bộ ma trận $A_k$ cũ.

<details markdown="1">
<summary>Đáp án</summary>

Mọi thông tin của $k$ phép đo cũ về hình chiếu và độ dài đã được tóm gọn trong ma trận tam giác $R_k$ cỡ $n \times n$ và vector $c_k$ độ dài $n$. Phép biến đổi trực giao bảo toàn chuẩn Euclid, nên cập nhật QR trên ma trận $(n+1) \times n$ cho đúng nghiệm tối thiểu mới mà bộ nhớ chỉ là $O(n^2)$ thay vì $O(kn)$.

</details>

**Bài tập 9 (vận dụng).** Xét bài toán khớp $y = a + bt$ tại $t = 1000, 1001, 1002$. Viết ma trận $A$ ban đầu và giải thích vì sao việc dịch tâm $t' = t - 1001$ làm giảm mạnh số điều kiện $\kappa(A)$ và tránh mất chữ số chính xác khi giải bằng phương trình chuẩn.

<details markdown="1">
<summary>Đáp án</summary>

Với $t = 1000, 1001, 1002$, hai cột của $A$ là $(1, 1, 1)^T$ và $(1000, 1001, 1002)^T$, gần như song song nên $\kappa(A) \approx 3 \times 10^6$ và $\kappa(A^T A) \approx 10^{13}$. Sau khi dịch tâm $t' = (-1, 0, 1)^T$, hai cột trực giao với chuẩn $\sqrt{3}$ và $\sqrt{2}$, nên $\kappa(A') = \sqrt{3/2} \approx 1{,}22$.

</details>

**Bài tập 10 (nâng cao).** Chứng minh rằng với mọi ma trận $A$ cỡ $m \times n$ có các cột độc lập tuyến tính thì $\kappa(A^T A) = \kappa(A)^2$, và giải thích vì sao với chuẩn dấu phẩy động 64-bit ($\epsilon_{\text{mach}} \approx 2{,}2 \times 10^{-16}$), QR xử lý được ma trận có $\kappa(A) \approx 10^8$ trong khi phương trình chuẩn thất bại hoàn toàn.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $A$ có các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n > 0$ thì $A^T A$ có trị riêng (cũng là giá trị kỳ dị) $\sigma_1^2 \ge \dots \ge \sigma_n^2 > 0$. Do đó $\kappa_2(A^T A) = \frac{\sigma_1^2}{\sigma_n^2} = \left(\frac{\sigma_1}{\sigma_n}\right)^2 = \kappa_2(A)^2$. Với $\kappa(A) \approx 10^8$, QR mất khoảng $8$ chữ số (còn $\approx 8$ chữ số đúng), còn phương trình chuẩn có $\kappa(A^T A) \approx 10^{16} \approx 1/\epsilon_{\text{mach}}$, mất toàn bộ $16$ chữ số chính xác.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Với $A = QR$, nghiệm bình phương tối thiểu thoả $R\hat{x} = Q^Tb$, giải bằng thế ngược; $Q^Tb$ là toạ độ của hình chiếu theo cơ sở trực chuẩn.
- $\kappa(A^TA) = \kappa(A)^2$: phương trình chuẩn mất gấp đôi số chữ số chính xác so với QR.
- Phương trình chuẩn nhanh, dùng khi $A$ có điều kiện tốt; QR là mặc định ổn định; SVD xử lý cột gần phụ thuộc.
- Chuẩn hoá dữ liệu và dùng cơ sở trực giao làm giảm số điều kiện.
</div>
