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

- nhận ra khi nào các cột của $A$ gần phụ thuộc tuyến tính và vì sao nghiệm khi đó nhạy với nhiễu;
- phát biểu bài toán ridge $\min_x \lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ và giải nó bằng $(A^TA + \lambda I)x = A^Tb$;
- giải thích sự đánh đổi giữa sai lệch và độ ổn định khi chọn $\lambda$.

</div>

## Ví dụ mở đầu

Một mô hình dự báo dùng hai biến gần như trùng nhau, ví dụ nhiệt độ đo bởi hai cảm biến đặt cạnh nhau. Ma trận thiết kế

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & 1{,}001 \\ 1 & 0{,}999 \end{bmatrix}
$$

có hai cột gần bằng nhau. Với $b = (2;\ 2{,}001;\ 1{,}999)$, nghiệm bình phương tối thiểu là $\hat{x} = (1, 1)$, rất hợp lý. Thay đổi dữ liệu một phần nghìn, $b' = (2{,}001;\ 2{,}001;\ 1{,}998)$, nghiệm nhảy thành $\hat{x}' = (0{,}5;\ 1{,}5)$. Một thay đổi nhỏ cỡ nhiễu đo làm hệ số thay đổi $50\%$. Hệ số như vậy không thể tin được, dù cả hai đường khớp đều có sai số rất nhỏ.

## Vì sao nghiệm nhạy

Khi các cột của $A$ gần phụ thuộc, có một vectơ $z$ với $\lVert z \rVert = 1$ mà $\lVert Az \rVert$ rất nhỏ. Ở ví dụ trên, $z \approx \tfrac{1}{\sqrt{2}}(1, -1)$ và $Az = \tfrac{1}{\sqrt{2}}(0;\ -0{,}001;\ 0{,}001)$. Thêm $tz$ vào nghiệm gần như không đổi $Ax$, nên dữ liệu gần như không "phân biệt" được $\hat{x}$ và $\hat{x} + tz$. Một nhiễu nhỏ trong $b$ đủ để đẩy nghiệm đi xa theo hướng $z$. Về đại số, $A^TA = \begin{bmatrix} 3 & 3 \\ 3 & 3{,}000002 \end{bmatrix}$ có định thức chỉ $6 \times 10^{-6}$; số điều kiện của $A$ khoảng $2{,}4 \times 10^3$, nên nhiễu tương đối $10^{-3}$ trong $b$ có thể thành sai số tương đối cỡ $1$ trong $\hat{x}$.

## Hồi quy ridge

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hồi quy ridge).** Với $\lambda > 0$, *nghiệm ridge* của $Ax \approx b$ là vectơ $x_\lambda$ làm nhỏ nhất

$$
\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2.
$$
</div>

Số hạng $\lambda \lVert x \rVert^2$ "phạt" các nghiệm có chuẩn lớn: trong số các nghiệm gần như khớp dữ liệu như nhau, ta ưu tiên nghiệm nhỏ.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với mọi $\lambda > 0$, ma trận $A^TA + \lambda I$ khả nghịch và nghiệm ridge là duy nhất:

$$
x_\lambda = (A^TA + \lambda I)^{-1} A^Tb.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bài toán ridge là bình phương tối thiểu cho hệ mở rộng

$$
\begin{bmatrix} A \\ \sqrt{\lambda}\, I \end{bmatrix} x \approx \begin{bmatrix} b \\ 0 \end{bmatrix},
$$

vì bình phương chuẩn của phần dư là $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$. Ma trận mở rộng có các cột độc lập (khối $\sqrt{\lambda}\, I$ đã đảm bảo điều này), nên theo Bài 08-02 nghiệm duy nhất, và phương trình chuẩn là $(A^TA + \lambda I)x = A^Tb$. Cũng có thể thấy trực tiếp: $x^T(A^TA + \lambda I)x = \lVert Ax \rVert^2 + \lambda \lVert x \rVert^2 > 0$ với $x \ne 0$.
</div>

Hệ mở rộng trong chứng minh cũng là cách tính $x_\lambda$ ổn định: giải nó bằng QR (Bài 08-04) thay vì lập $A^TA + \lambda I$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Với $\lambda = 0{,}01$: dữ liệu $b$ cho $x_\lambda \approx (0{,}9983;\ 0{,}9983)$, dữ liệu $b'$ cho $x_\lambda \approx (0{,}9983;\ 0{,}9984)$. Hai nghiệm gần như trùng nhau: ridge đã loại bỏ độ nhạy. Cái giá là $x_\lambda$ hơi nhỏ hơn nghiệm "thật" $(1, 1)$ và phần dư lớn hơn một chút.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ridge co nghiệm).** Nếu các cột của $A$ trực chuẩn thì $x_\lambda = \dfrac{1}{1 + \lambda}\, \hat{x}$, với $\hat{x} = A^Tb$ là nghiệm bình phương tối thiểu.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A^TA = I$, nên $x_\lambda = ((1 + \lambda)I)^{-1} A^Tb = \tfrac{1}{1 + \lambda} A^Tb$.
</div>

Trường hợp tổng quát (Chương 11, qua SVD): ridge co mỗi thành phần của nghiệm theo hướng kỳ dị thứ $i$ bởi hệ số $\dfrac{\sigma_i^2}{\sigma_i^2 + \lambda}$. Hướng có $\sigma_i$ lớn (được dữ liệu xác định rõ) gần như không bị ảnh hưởng; hướng có $\sigma_i$ nhỏ (như $z$ ở trên) bị co mạnh về $0$. Ridge chỉ "tắt" đúng những hướng không đáng tin.

## Chọn $\lambda$

- $\lambda \to 0$: $x_\lambda$ tiến về nghiệm bình phương tối thiểu, khớp dữ liệu tốt nhất nhưng nhạy với nhiễu.
- $\lambda \to \infty$: $x_\lambda \to 0$, rất ổn định nhưng bỏ qua dữ liệu.

Đây là sự đánh đổi *sai lệch – phương sai*. Trong thực hành, $\lambda$ được chọn bằng *kiểm định chéo*: chia dữ liệu thành nhiều phần, khớp trên một số phần, đo sai số dự báo trên phần còn lại, và chọn $\lambda$ cho sai số nhỏ nhất. Nên chuẩn hoá các cột của $A$ trước, để mức phạt $\lambda \lVert x \rVert^2$ công bằng giữa các biến có đơn vị khác nhau.

## Ứng dụng: học máy và khôi phục ảnh

Trong học máy, ridge (còn gọi là *suy giảm trọng số*, weight decay, hay chính quy hoá $L^2$) là cách phổ biến nhất để chống quá khớp khi có nhiều đặc trưng hơn dữ liệu, kể cả khi huấn luyện mạng nơ-ron sâu. Trong xử lý ảnh, khôi phục ảnh bị nhoè là giải $Ax = b$ với $A$ là phép làm nhoè, một ma trận có rất nhiều giá trị kỳ dị gần $0$; nghiệm bình phương tối thiểu thuần tuý khuếch đại nhiễu thành các vệt sọc, còn chính quy hoá Tikhonov (tên gọi khác của ridge) cho ảnh rõ và sạch.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=ridge" title="Minh hoạ: số điều kiện và hồi quy ridge" description="Tăng λ: đường cong mượt hơn, hệ số nhỏ lại và AᵀA + λI dễ giải hơn." height="680px" %}

## Bài tập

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

## Bài tập tổng hợp Chương 8 (10 bài)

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
