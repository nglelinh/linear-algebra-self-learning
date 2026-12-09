---
layout: post
title: "Điều kiện số và hồi quy ridge"
chapter: '08'
order: 5
lang: vi
categories:
- chapter08
lesson_type: optional
excerpt: "Khi AᵀA gần suy biến, nghiệm bình phương tối thiểu nhạy với nhiễu; ridge thêm λI để ổn định nghiệm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- nhận ra khi nào các cột của $A$ gần phụ thuộc tuyến tính và vì sao nghiệm bình phương tối thiểu khi đó nhạy với nhiễu;
- phát biểu bài toán hồi quy ridge $\min_x \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ và giải nó bằng $(A^T A + \lambda I)x = A^T b$ (hoặc QR mở rộng);
- giải thích sự đánh đổi giữa sai lệch (bias) và phương sai/độ ổn định khi chọn tham số $\lambda$.

</div>

## 1. Bài toán mở đầu

Một mô hình dự báo dùng hai biến gần như trùng nhau, ví dụ nhiệt độ đo bởi hai cảm biến đặt cạnh nhau. Ma trận thiết kế

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & 1{,}001 \\ 1 & 0{,}999 \end{bmatrix}
$$

có hai cột gần bằng nhau. Với $b = (2;\ 2{,}001;\ 1{,}999)^T$, nghiệm bình phương tối thiểu là $\hat{x} = (1, 1)^T$, rất hợp lý. Thế nhưng chỉ cần thay đổi dữ liệu một phần nghìn, $b' = (2{,}001;\ 2{,}001;\ 1{,}998)^T$, nghiệm nhảy vọt thành $\hat{x}' = (0{,}5;\ 1{,}5)^T$. Một thay đổi nhỏ cỡ nhiễu đo làm các hệ số thay đổi tới $50\%$!

**Câu hỏi:** Vì sao một nhiễu nhỏ trong $b$ lại khiến $\hat{x}$ dao động dữ dội dù đường khớp vẫn sát dữ liệu, và làm thế nào ổn định nghiệm để các hệ số trở nên đáng tin cậy?

## 2. Trực giác và Khám phá

Khi các cột của $A$ gần phụ thuộc tuyến tính, tồn tại một vector đơn vị $z$ ($\lVert z \rVert = 1$) sao cho $\lVert Az \rVert$ rất nhỏ. Ở ví dụ mở đầu, $z \approx \tfrac{1}{\sqrt{2}}(1, -1)^T$ và $Az = \tfrac{1}{\sqrt{2}}(0;\ -0{,}001;\ 0{,}001)^T$. Cộng thêm $tz$ vào nghiệm gần như không làm thay đổi $Ax$, nên dữ liệu hầu như không "phân biệt" được $\hat{x}$ với $\hat{x} + tz$. Chỉ một nhiễu nhỏ trong $b$ theo hướng $Az$ cũng đủ đẩy nghiệm đi rất xa theo hướng $z$. Về mặt đại số, $A^T A = \begin{bmatrix} 3 & 3 \\ 3 & 3{,}000002 \end{bmatrix}$ có định thức chỉ $6 \times 10^{-6}$; số điều kiện $\kappa(A) \approx 2{,}4 \times 10^3$, nên nhiễu tương đối $10^{-3}$ trong $b$ khuếch đại thành sai số tương đối cỡ $1$ trong $\hat{x}$.

Để chữa bệnh này, **hồi quy ridge** thêm một số hạng phạt $\lambda \lVert x \rVert^2$ ($\lambda > 0$) vào hàm mục tiêu: trong số các nghiệm khớp dữ liệu gần như nhau, ta ưu tiên nghiệm có chuẩn $\lVert x \rVert$ nhỏ. Nhờ vậy, thành phần không đáng tin theo hướng $z$ bị co mạnh về $0$, còn các hướng được dữ liệu xác định rõ gần như được giữ nguyên.

Khi chọn $\lambda$:
- $\lambda \to 0$: $x_\lambda$ tiến về nghiệm bình phương tối thiểu, khớp dữ liệu tốt nhất nhưng nhạy với nhiễu;
- $\lambda \to \infty$: $x_\lambda \to 0$, rất ổn định nhưng bỏ qua dữ liệu.

Đây chính là sự đánh đổi *sai lệch – phương sai* (bias–variance trade-off). Trong thực hành, $\lambda$ được chọn bằng *kiểm định chéo* (cross-validation), và các cột của $A$ nên được chuẩn hoá trước để mức phạt $\lambda \lVert x \rVert^2$ công bằng giữa các biến có đơn vị khác nhau.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=ridge" title="Minh hoạ: số điều kiện và hồi quy ridge" description="Tăng λ: đường cong mượt hơn, hệ số nhỏ lại và AᵀA + λI dễ giải hơn." height="680px" %}

### Video ngắn: Chỉ số điều kiện và hồi quy Ridge

{% include reel.html
   src="la-0805-condition-number-ridge.mp4"
   caption="Trực giác đa cộng tuyến làm nghiệm OLS nhảy vọt vì nhiễu nhỏ, hình học vòng tròn L² cắt elip sai số trong hồi quy Ridge và cơ chế bộ lọc σ²/(σ² + λ) ổn định hệ phương trình." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hồi quy ridge).** Với tham số chính quy hoá $\lambda > 0$, *nghiệm ridge* của $Ax \approx b$ là vector $x_\lambda \in \mathbb{R}^n$ cực tiểu hoá

$$
\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tồn tại và duy nhất của nghiệm ridge).** Với mọi ma trận $A$ cỡ $m \times n$ (kể cả khi các cột phụ thuộc tuyến tính hoặc $m < n$) và mọi $\lambda > 0$, ma trận $A^T A + \lambda I$ luôn khả nghịch và nghiệm ridge là duy nhất:

$$
x_\lambda = (A^T A + \lambda I)^{-1} A^T b.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bài toán ridge tương đương với bài toán bình phương tối thiểu thông thường cho hệ mở rộng

$$
\begin{bmatrix} A \\ \sqrt{\lambda}\, I_n \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix},
$$

vì bình phương chuẩn của phần dư đúng bằng $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$. Ma trận mở rộng có các cột luôn độc lập tuyến tính (khối $\sqrt{\lambda}\, I_n$ ở dưới đảm bảo điều này với mọi $\lambda > 0$), nên theo Định lý 2 Bài 08-02 nghiệm là duy nhất, và phương trình chuẩn của hệ mở rộng là $(A^T A + \lambda I)x = A^T b$. Cũng có thể kiểm tra trực tiếp: với mọi $x \ne 0$, $x^T(A^T A + \lambda I)x = \lVert Ax \rVert^2 + \lambda \lVert x \rVert^2 > 0$, nên $A^T A + \lambda I$ xác định dương và khả nghịch.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hiệu ứng co nghiệm của ridge).** Nếu các cột của $A$ trực chuẩn ($A^T A = I$), thì $x_\lambda = \dfrac{1}{1 + \lambda}\, \hat{x}$, với $\hat{x} = A^T b$ là nghiệm bình phương tối thiểu thông thường.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $A^T A = I$, ta có $x_\lambda = (I + \lambda I)^{-1} A^T b = \dfrac{1}{1 + \lambda} A^T b = \dfrac{1}{1 + \lambda}\hat{x}$.
</div>

Tổng quát hơn (sẽ chứng minh qua SVD ở Chương 11), ridge nhân thành phần của nghiệm theo hướng kỳ dị thứ $i$ với hệ số lọc $\dfrac{\sigma_i^2}{\sigma_i^2 + \lambda}$: các hướng có $\sigma_i$ lớn (được dữ liệu xác định tốt) có hệ số gần $1$, còn các hướng có $\sigma_i$ nhỏ (như $z$ ở trên) bị co mạnh về $0$.

<div class="content-box insight-box textbook-block" markdown="1">
**Cách tính $x_\lambda$ ổn định số học:** Hệ mở rộng $\begin{bmatrix} A \\ \sqrt{\lambda}\, I \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix}$ trong chứng minh Định lý 1 có thể giải trực tiếp bằng phân rã QR (Bài 08-04) để tránh bình phương số điều kiện khi lập $A^T A + \lambda I$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Ổn định hoá bài toán mở đầu).** Xét lại $A = \begin{bmatrix} 1 & 1 \\ 1 & 1{,}001 \\ 1 & 0{,}999 \end{bmatrix}$ với $\lambda = 0{,}01$:
- Với dữ liệu $b = (2;\ 2{,}001;\ 1{,}999)^T$, giải $(A^T A + 0{,}01 I) x_\lambda = A^T b$ cho $x_\lambda \approx (0{,}9983;\ 0{,}9983)^T$.
- Với dữ liệu nhiễu $b' = (2{,}001;\ 2{,}001;\ 1{,}998)^T$, giải $(A^T A + 0{,}01 I) x_\lambda = A^T b'$ cho $x_\lambda \approx (0{,}9983;\ 0{,}9984)^T$.

Hai nghiệm gần như trùng khít nhau: hồi quy ridge đã loại bỏ hoàn toàn sự nhạy cảm với nhiễu! Cái giá phải trả là $x_\lambda$ hơi co nhỏ hơn nghiệm "thật" $(1, 1)^T$ một chút và phần dư tăng nhẹ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khi các cột phụ thuộc hoàn toàn).** Cho $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ và $b = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$. Ở đây $\operatorname{rank} A = 1 < 2$, nên bình phương tối thiểu thông thường có vô số nghiệm $\hat{x}_1 + \hat{x}_2 = 3$. Với ridge $\lambda = 1$, ta giải

$$
(A^T A + I) x_\lambda = \left(\begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} + \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\right) x_\lambda = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} x_\lambda = \begin{bmatrix} 6 \\ 6 \end{bmatrix},
$$

thu được nghiệm duy nhất $x_\lambda = \left(\tfrac{6}{5}, \tfrac{6}{5}\right)^T = (1{,}2;\ 1{,}2)^T$: ridge tự động chia đều trọng số cho hai cột giống hệt nhau để giữ chuẩn $\lVert x \rVert$ nhỏ nhất.
</div>

## 5. Ứng dụng

- **Học máy và mạng nơ-ron sâu:** Trong học máy, hồi quy ridge (còn gọi là *suy giảm trọng số* — weight decay, hay chính quy hoá $L^2$) là phương pháp phổ biến nhất để chống quá khớp khi số đặc trưng lớn hoặc có đa cộng tuyến, kể cả khi huấn luyện các mạng nơ-ron sâu.
- **Khôi phục ảnh và bài toán ngược (Tikhonov):** Khôi phục một bức ảnh bị nhoè tương đương với giải $Ax = b$ trong đó $A$ là toán tử làm nhoè, một ma trận có rất nhiều giá trị kỳ dị gần $0$. Nghiệm bình phương tối thiểu thuần tuý khuếch đại nhiễu cảm biến thành các vệt sọc gắt trên ảnh, trong khi chính quy hoá Tikhonov (tên gọi khác của ridge) cho ra bức ảnh sắc nét và sạch nhiễu.

## 6. Bài tập và mở rộng

**Tầng 1 (Kiểm tra khái niệm).** Cho $A$ cỡ $3 \times 5$ (ít phương trình hơn ẩn). Hệ phương trình chuẩn $A^T A x = A^T b$ có nghiệm duy nhất không? Còn hệ ridge $(A^T A + \lambda I_5) x = A^T b$ với $\lambda > 0$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Với $A$ cỡ $3 \times 5$, $\operatorname{rank}(A^T A) \le 3 < 5$, nên $A^T A$ suy biến và phương trình chuẩn có **vô số nghiệm**. Ngược lại, theo Định lý 1, với mọi $\lambda > 0$, $A^T A + \lambda I_5$ luôn khả nghịch nên nghiệm ridge **tồn tại duy nhất**.

</details>

**Tầng 2 (Tính toán cơ bản).** Tính nghiệm ridge $x_\lambda$ với $A = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, $b = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$, và $\lambda = 1$.

<details markdown="1">
<summary>Đáp án</summary>

$A^T A + \lambda I = \begin{bmatrix} 1 + 1 & 0 \\ 0 & 4 + 1 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$ và $A^T b = \begin{bmatrix} 4 \\ 10 \end{bmatrix}$. Do đó $x_\lambda = (4/2, 10/5)^T = (2, 2)^T$.

</details>

**Tầng 3 (Vận dụng).** Hai cảm biến đo gần giống nhau cho ma trận $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ và $b = (4, 6)^T$. Giải hệ ridge với $\lambda = 2$, và cho biết khi $\lambda \to 0^+$, nghiệm $x_\lambda$ hội tụ về vector nào trong tập vô số nghiệm bình phương tối thiểu?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A^T A + \lambda I = \begin{bmatrix} 2 + \lambda & 2 \\ 2 & 2 + \lambda \end{bmatrix}$ và $A^T b = \begin{bmatrix} 10 \\ 10 \end{bmatrix}$. Với $\lambda = 2$, $(4 + 2) x_1 = 10 \implies x_2 = (5/3, 5/3)^T$. Tổng quát, $x_\lambda = \left(\frac{10}{4 + \lambda}, \frac{10}{4 + \lambda}\right)^T$. Khi $\lambda \to 0^+$, $x_\lambda \to (2{,}5;\ 2{,}5)^T$ — chính là nghiệm có chuẩn Euclid nhỏ nhất trong tập nghiệm $x_1 + x_2 = 5$.

</details>

**Tầng 4 (Chứng minh và Phân tích).** Chứng minh rằng với mọi $\lambda > 0$, nghiệm ridge $x_\lambda$ thoả $\lVert x_\lambda \rVert \le \lVert \hat{x} \rVert$, trong đó $\hat{x}$ là nghiệm bình phương tối thiểu bất kỳ của $Ax = b$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $x_\lambda$ cực tiểu hoá $J(x) = \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$, ta có $J(x_\lambda) \le J(\hat{x})$, tức là

$$
\lVert A x_\lambda - b \rVert^2 + \lambda \lVert x_\lambda \rVert^2 \le \lVert A\hat{x} - b \rVert^2 + \lambda \lVert \hat{x} \rVert^2.
$$

Vì $\hat{x}$ cực tiểu hoá $\lVert Ax - b \rVert^2$, ta có $\lVert A x_\lambda - b \rVert^2 \ge \lVert A\hat{x} - b \rVert^2$. Trừ hai bất đẳng thức (và chia cho $\lambda > 0$) thu được $\lVert x_\lambda \rVert^2 \le \lVert \hat{x} \rVert^2$, tức $\lVert x_\lambda \rVert \le \lVert \hat{x} \rVert$.

</details>

**Tầng 5 (Mở rộng và Thách thức).** Hồi quy *Lasso* thay số hạng phạt $L^2$ ($\lambda \lVert x \rVert_2^2$) bằng số hạng phạt $L^1$ ($\lambda \lVert x \rVert_1 = \lambda \sum \lvert x_j \rvert$). Vì sao nghiệm ridge thường làm tất cả các hệ số nhỏ đi nhưng khác $0$, trong khi Lasso có xu hướng đưa một số hệ số về đúng $0$ (chọn lọc đặc trưng)?

---

**Luyện tập thêm.**

**Bài tập 1.** Tính nghiệm ridge với $A = I_2$, $b = (2, 4)$, $\lambda = 1$. Giải thích bằng Định lý 2.

<details>
<summary>Đáp án</summary>

$(I + I)x = b$ cho $x_\lambda = (1, 2)$, đúng bằng $\tfrac{1}{1 + 1}\hat{x}$ với $\hat{x} = (2, 4)$.

</details>

**Bài tập 2.** Với $A = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ và $b = (b_1, b_2)$, tìm $x_\lambda$. Điều gì xảy ra khi $\lambda \to 0$ và $\lambda \to \infty$?

<details>
<summary>Đáp án</summary>

$A^TA = 2$, $A^Tb = b_1 + b_2$, nên $x_\lambda = \dfrac{b_1 + b_2}{2 + \lambda}$. Khi $\lambda \to 0$ được trung bình $\tfrac{b_1 + b_2}{2}$; khi $\lambda \to \infty$, $x_\lambda \to 0$.

</details>

**Bài tập 3.** Chứng minh $\lVert x_\lambda \rVert$ giảm khi $\lambda$ tăng trong trường hợp các cột của $A$ trực chuẩn.

<details>
<summary>Đáp án</summary>

Theo Định lý 2, $\lVert x_\lambda \rVert = \dfrac{\lVert \hat{x} \rVert}{1 + \lambda}$, hàm giảm theo $\lambda$. (Kết luận đúng cho mọi $A$, chứng minh qua SVD ở Chương 11.)

</details>

**Bài tập 4.** Chứng minh ridge với $A$ có các cột *phụ thuộc* tuyến tính vẫn cho nghiệm duy nhất, và nghiệm đó nằm trong $\operatorname{Row} A$.

<details>
<summary>Đáp án</summary>

Định lý 1 không cần giả thiết độc lập, nên nghiệm duy nhất. Từ $(A^TA + \lambda I)x_\lambda = A^Tb$ được $x_\lambda = \tfrac{1}{\lambda}A^T(b - Ax_\lambda)$, là tổ hợp các cột của $A^T$, tức thuộc $\operatorname{Row} A$.

</details>

**Bài tập 5 (lập trình).** Với ví dụ mở đầu, vẽ hai thành phần của $x_\lambda$ theo $\lambda$ trên thang log từ $10^{-8}$ đến $10^{2}$ cho cả $b$ và $b'$. Từ khoảng $\lambda$ nào hai đường gần trùng nhau?

<details>
<summary>Đáp án</summary>

Với $\lambda$ rất nhỏ, nghiệm của $b'$ ở gần $(0{,}5;\ 1{,}5)$. Hai nghiệm bắt đầu gần nhau khi $\lambda$ đạt cỡ bình phương giá trị kỳ dị nhỏ của $A$ (khoảng $10^{-6}$), và gần trùng nhau từ khoảng $\lambda \approx 10^{-4}$. Khi $\lambda$ vượt quá cỡ $1$, cả hai bắt đầu co rõ về $0$.

</details>

### Bài tập tổng hợp Chương 8 (10 bài)

1. Cho $A = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$ và $b = \begin{pmatrix} 1 \\ 3 \\ 5 \end{pmatrix}$. Giải phương trình chuẩn $A^T A \hat{x} = A^T b$.
2. Tìm đường thẳng bình phương tối thiểu $y = ax + b$ khớp nhất với $(0, 0), (1, 2), (2, 2)$.
3. Tìm ma trận chiếu vuông góc $P = A(A^T A)^{-1}A^T$ lên cột của $A = (1, 2, 2)^T$.
4. Kiểm chứng các tính chất của ma trận chiếu: $P^2 = P$ và $P^T = P$.
5. Tính phần dư $e = b - A\hat{x}$ trong bài 1 và kiểm tra $A^T e = 0$.
6. Tại sao khi $A$ gần suy biến, giải $(A^T A)\hat{x} = A^T b$ kém ổn định hơn giải bằng phân rã $A = QR$?
7. Tính số điều kiện $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$ của $A = \begin{pmatrix} 10 & 0 \\ 0 & 0{,}1 \end{pmatrix}$.
8. Viết nghiệm đóng của hồi quy Ridge: $\min_x \lVert Ax - b\rVert^2 + \lambda \lVert x\rVert^2$ ($\lambda > 0$).
9. Chứng minh $A^T A + \lambda I$ luôn khả nghịch với mọi $\lambda > 0$ và mọi ma trận $A$.
10. Khớp parabol $y = c_0 + c_1 x + c_2 x^2$ với 4 điểm $(-1, 2), (0, 1), (1, 2), (2, 5)$ bằng ma trận thiết kế $A$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 8)</summary>

1. $3\hat{x} = 9 \implies \hat{x} = 3$.
2. $y = x + \tfrac{1}{3}$.
3. $P = \tfrac{1}{9}\begin{pmatrix} 1 & 2 & 2 \\ 2 & 4 & 4 \\ 2 & 4 & 4 \end{pmatrix}$.
4. Kiểm tra trực tiếp $P^T = P$ và $P^2 = P$.
5. $e = (-2, 0, 2)^T \implies A^T e = -2 + 0 + 2 = 0$.
6. Vì $\kappa(A^T A) = \kappa(A)^2$, bình phương số điều kiện.
7. $\kappa_2(A) = 10 / 0{,}1 = 100$.
8. $\hat{x}_{\text{ridge}} = (A^T A + \lambda I)^{-1} A^T b$.
9. Với $x \ne 0$: $x^T(A^T A + \lambda I)x = \lVert Ax\rVert^2 + \lambda\lVert x\rVert^2 > 0$.
10. Đường cong $y = 1 + x^2$ khớp chính xác cả 4 điểm!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cột gần phụ thuộc làm $A^TA$ gần suy biến; nghiệm bình phương tối thiểu khi đó nhạy với nhiễu theo hướng $z$ có $\lVert Az \rVert$ nhỏ.
- Ridge: $\min \lVert Ax - b \rVert^2 + \lambda\lVert x \rVert^2$, nghiệm $x_\lambda = (A^TA + \lambda I)^{-1}A^Tb$, luôn duy nhất.
- Ridge là bình phương tối thiểu cho hệ mở rộng $\begin{bmatrix} A \\ \sqrt{\lambda} I \end{bmatrix}$; nó co mạnh các hướng không đáng tin, giữ các hướng được dữ liệu xác định rõ.
- Chọn $\lambda$ bằng kiểm định chéo; chuẩn hoá các cột trước khi dùng ridge.
</div>
