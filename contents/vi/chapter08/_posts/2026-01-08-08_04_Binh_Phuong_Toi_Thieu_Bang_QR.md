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

- giải bài toán bình phương tối thiểu bằng phân rã $A = QR$ qua hệ tam giác $R\hat{x} = Q^Tb$;
- giải thích vì sao lập $A^TA$ làm bình phương số điều kiện và mất chữ số chính xác;
- chọn phương pháp phù hợp (phương trình chuẩn, QR, `lstsq`) cho một bài toán thực tế.

</div>

## Ví dụ mở đầu

Khớp đa thức bậc 14 vào 30 điểm cách đều trên $[0, 1]$, với dữ liệu được sinh đúng từ đa thức có mọi hệ số bằng $1$. Lý thuyết nói nghiệm bình phương tối thiểu phải là đúng các hệ số đó. Trên máy, giải phương trình chuẩn bằng NumPy cho các hệ số sai tới khoảng $5$, tức là vô dụng; giải bằng QR cho sai số khoảng $10^{-6}$. Cùng một bài toán, cùng một máy, hai kết quả rất khác. Bài này giải thích vì sao.

## Bình phương tối thiểu bằng QR

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $A$ cỡ $m \times n$ có các cột độc lập tuyến tính và $A = QR$ là phân rã QR (Bài 07-06). Nghiệm bình phương tối thiểu duy nhất của $Ax = b$ là nghiệm của hệ tam giác trên

$$
R\hat{x} = Q^Tb.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Thay $A = QR$ vào phương trình chuẩn: $A^TA = R^TQ^TQR = R^TR$ và $A^Tb = R^TQ^Tb$. Phương trình chuẩn thành $R^TR\hat{x} = R^TQ^Tb$. Vì $R$ khả nghịch (đường chéo dương), nhân trái với $(R^T)^{-1}$ được $R\hat{x} = Q^Tb$.
</div>

Ý nghĩa hình học: $QQ^Tb$ là hình chiếu của $b$ lên $\operatorname{Col} A$, và $Q^Tb$ là toạ độ của hình chiếu đó theo cơ sở trực chuẩn $q_1, \dots, q_n$. Hệ $R\hat{x} = Q^Tb$ chỉ đổi toạ độ từ cơ sở $q$ sang cơ sở các cột của $A$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải bình phương tối thiểu $Ax = b$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$, $b = (1, 0, 0)$. Theo Bài tập 1, Bài 07-06: $q_1 = \tfrac{1}{\sqrt{2}}(1, 1, 0)$, $q_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$, $R = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}$. Ta có $Q^Tb = \left(\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{6}}\right)$. Thế ngược:

$$
\sqrt{\tfrac{3}{2}}\, x_2 = \tfrac{1}{\sqrt{6}} \Rightarrow x_2 = \tfrac{1}{3}, \qquad \sqrt{2}\, x_1 + \tfrac{1}{\sqrt{2}} \cdot \tfrac{1}{3} = \tfrac{1}{\sqrt{2}} \Rightarrow x_1 = \tfrac{1}{3}.
$$

Kiểm tra bằng phương trình chuẩn: $A^TA = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, $A^Tb = (1, 1)$, nghiệm $(\tfrac13, \tfrac13)$. Hình chiếu $A\hat{x} = \tfrac{1}{3}(2, 1, 1)$, khớp với Bài tập 2, Bài 07-06.
</div>

## Vì sao phương trình chuẩn kém ổn định

Độ nhạy của một hệ với sai số được đo bằng *số điều kiện* $\kappa(A)$ (định nghĩa chính xác qua giá trị kỳ dị ở Chương 11). Quy tắc thực hành: giải một hệ có số điều kiện $\kappa$ bằng số thực dấu phẩy động (khoảng 16 chữ số) mất khoảng $\log_{10}\kappa$ chữ số chính xác.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (phát biểu, chứng minh ở Chương 11).** Với $A$ có các cột độc lập tuyến tính, $\kappa(A^TA) = \kappa(A)^2$.
</div>

Lập $A^TA$ *bình phương* số điều kiện. Trong ví dụ mở đầu, $\kappa(A) \approx 3 \times 10^{10}$: giải bằng QR mất khoảng 10 chữ số, còn lại khoảng 6, khớp với sai số $10^{-6}$. Nhưng $\kappa(A^TA) \approx 10^{17}$, vượt quá 16 chữ số mà máy có: phương trình chuẩn mất *mọi* chữ số chính xác. QR làm việc trực tiếp với $A$ và chỉ nhân với ma trận trực giao, vốn không khuếch đại sai số (Bài 07-07).

## Chọn phương pháp nào

- **Phương trình chuẩn**: nhanh nhất (lập $A^TA$ tốn khoảng $mn^2$ phép tính, sau đó chỉ giải hệ $n \times n$), đủ tốt khi các cột của $A$ "khá độc lập" ($\kappa(A)$ nhỏ, ví dụ dưới $10^4$). Phù hợp khi $m$ rất lớn và $n$ nhỏ.
- **QR (Householder)**: chậm hơn khoảng hai lần, nhưng ổn định; là lựa chọn mặc định của các thư viện thống kê.
- **SVD** (`numpy.linalg.lstsq`): chậm nhất, nhưng xử lý được cả trường hợp các cột gần phụ thuộc hoặc phụ thuộc (trả về nghiệm chuẩn nhỏ nhất, Chương 11).

Một biện pháp đơn giản giúp mọi phương pháp: chuẩn hoá dữ liệu (trừ trung bình, chia độ lệch chuẩn từng cột) trước khi khớp. Với đa thức, thay $t \in [0, 1]$ bằng $s = 2t - 1 \in [-1, 1]$ hoặc dùng đa thức trực giao (Legendre, Chebyshev) làm giảm mạnh $\kappa(A)$.

## Ứng dụng: lọc Kalman và bình phương tối thiểu đệ quy

Trong định vị ô tô tự lái hay máy bay, dữ liệu đến liên tục và nghiệm bình phương tối thiểu phải được cập nhật hàng trăm lần mỗi giây. Các bộ lọc Kalman dạng "căn bậc hai" cập nhật trực tiếp thừa số $R$ của phân rã QR thay vì ma trận $A^TA$, chính vì lý do ổn định ở trên: chạy hàng giờ liền, sai số làm tròn trong $A^TA$ có thể làm ma trận mất tính xác định dương và bộ lọc phân kỳ.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=qr" title="Minh hoạ: phương trình chuẩn hay QR" description="Làm tròn ít chữ số và tăng bậc: phương trình chuẩn mất chính xác nhanh hơn QR vì cond(AᵀA) = cond(A)²." height="680px" %}

## Bài tập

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

Mọi thông tin của $k$ phép đo cũ về hình chiếu và độ dài đã được tóm gọn trong ma trận tam giác $R_k$ cỡ $n \times n$ và vectơ $c_k$ độ dài $n$. Phép biến đổi trực giao bảo toàn chuẩn Euclid, nên cập nhật QR trên ma trận $(n+1) \times n$ cho đúng nghiệm tối thiểu mới mà bộ nhớ chỉ là $O(n^2)$ thay vì $O(kn)$.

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
