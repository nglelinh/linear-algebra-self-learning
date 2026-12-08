---
layout: post
title: "Sai số làm tròn và chọn phần tử chốt"
chapter: '02'
order: 6
lang: vi
categories:
- chapter02
lesson_type: optional
excerpt: "Vì sao khử Gauss trên máy tính phải chọn phần tử chốt có trị tuyệt đối lớn nhất; số thực dấu phẩy động và số điều kiện."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao phần tử chốt rất nhỏ làm khử Gauss trên máy cho kết quả sai;
- thực hiện khử Gauss với *chọn chốt từng phần* (partial pivoting);
- phân biệt lỗi do thuật toán (chọn chốt kém) với lỗi do bản thân bài toán (ma trận có số điều kiện lớn).

</div>

## Ví dụ mở đầu

Máy tính không lưu được mọi số thực. Kiểu `float64` giữ khoảng 16 chữ số có nghĩa; mọi phép tính đều được làm tròn về số gần nhất lưu được. Thường thì sai số này rất nhỏ. Nhưng thử hệ

$$
10^{-20} x + y = 1, \qquad x + y = 2 .
$$

Nghiệm đúng là $x = \dfrac{1}{1 - 10^{-20}} \approx 1$, $y \approx 1$. Khử Gauss theo đúng thứ tự (chốt $10^{-20}$) trên NumPy cho $x = 0$, $y = 1$. Đổi chỗ hai phương trình trước rồi mới khử thì được $x = 1$, $y = 1$. Cùng một thuật toán, chỉ khác thứ tự hàng, mà một đáp số sai hoàn toàn.

## Số thực dấu phẩy động

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Làm tròn với $t$ chữ số).** Trong số học dấu phẩy động với $t$ chữ số có nghĩa, mỗi số thực $a$ được thay bằng số gần nhất $\operatorname{fl}(a)$ có dạng $\pm d_1.d_2\ldots d_t \times 10^e$. Sai số tương đối thoả $\lvert \operatorname{fl}(a) - a \rvert \le u\,\lvert a \rvert$ với $u = \tfrac12 10^{1-t}$, gọi là *đơn vị làm tròn*.
</div>

Với `float64` (cơ số 2), $u \approx 1.1 \times 10^{-16}$. Hệ quả quan trọng: cộng một số nhỏ vào một số rất lớn có thể không làm đổi gì. Trong `float64`, $10^{20} - 1$ được làm tròn thành đúng $10^{20}$.

## Phân tích ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tính tay với 3 chữ số).** Hệ $0.0001\,x + y = 1$, $x + y = 2$; nghiệm đúng $x \approx 1.0001$, $y \approx 0.9999$. Làm tròn mọi kết quả trung gian về 3 chữ số có nghĩa.

*Không đổi hàng.* Hệ số nhân $\ell = 1 / 0.0001 = 10^4$. Hàng hai trở thành

$$
(1 - 10^4)\, y = 2 - 10^4 \quad\Longrightarrow\quad -1.00\times 10^4\, y = -1.00 \times 10^4 ,
$$

vì cả $-9999$ và $-9998$ đều làm tròn thành $-1.00 \times 10^4$. Vậy $y = 1$, rồi $x = (1 - y)/0.0001 = 0$. Thông tin "2" ở vế phải của phương trình hai đã bị nuốt mất trong phép trừ với $10^4$.

*Đổi hàng trước.* Chốt là $1$, hệ số nhân $\ell = 0.0001$. Hàng hai: $(1 - 0.0001)\, y = 1 - 0.0002$, làm tròn thành $1.00\, y = 1.00$. Vậy $y = 1$, $x = 2 - y = 1$. Sai số chỉ ở chữ số thứ tư, đúng mức độ chính xác của số học 3 chữ số.
</div>

Hình học: hai đường thẳng $0.0001x + y = 1$ và $x + y = 2$ cắt nhau rõ ràng, góc giữa chúng gần $45^\circ$. Bài toán không khó. Cái khó là do thuật toán chọn một phần tử chốt quá nhỏ, nên hệ số nhân quá lớn và làm khuếch đại sai số làm tròn.

## Chọn chốt từng phần

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chọn chốt từng phần).** Ở mỗi bước khử cột $k$, chọn trong các hàng từ $k$ trở xuống hàng có $\lvert a_{ik} \rvert$ lớn nhất, đổi hàng đó lên vị trí $k$, rồi mới khử.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Với chọn chốt từng phần, mọi hệ số nhân $\ell_{ik} = a_{ik}/a_{kk}$ thoả $\lvert \ell_{ik} \rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Sau khi đổi hàng, $\lvert a_{kk} \rvert \ge \lvert a_{ik} \rvert$ với mọi $i > k$, nên $\lvert a_{ik} / a_{kk} \rvert \le 1$.
</div>

Hệ số nhân bị chặn bởi 1 nghĩa là mỗi bước khử không phóng đại các số trong ma trận quá nhiều. Trong thực tế, khử Gauss có chọn chốt từng phần ổn định với gần như mọi ma trận gặp phải; nó là thuật toán chạy bên trong `numpy.linalg.solve` (qua thư viện LAPACK).

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Khử có chọn chốt cho ma trận mở rộng

$$
\left[\begin{array}{rr|r} 1 & 2 & 3 \\ 3 & 1 & 4 \end{array}\right].
$$

Ở cột 1, $\lvert 3 \rvert > \lvert 1 \rvert$, nên đổi hàng: $(3, 1 \mid 4)$ lên trên. Hệ số nhân $\ell = 1/3$: hàng hai thành $(0, \tfrac53 \mid \tfrac53)$. Thế ngược: $y = 1$, $x = 1$. Tính tay không cần chọn chốt, nhưng thói quen này giúp đọc hiểu mã nguồn thư viện.
</div>

## Khi lỗi nằm ở bài toán: số điều kiện

Chọn chốt chữa được lỗi do thuật toán. Nó không chữa được bài toán vốn nhạy cảm. Nếu hai đường thẳng gần như song song, một thay đổi nhỏ của vế phải làm giao điểm chạy rất xa. Mức độ nhạy này đo bằng *số điều kiện* $\kappa(A)$ của ma trận hệ số $A$, sẽ định nghĩa chính xác ở Chương 11 qua các giá trị kỳ dị. Quy tắc kinh nghiệm: giải hệ trên `float64` mất khoảng $\log_{10}\kappa(A)$ chữ số chính xác trong 16 chữ số.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (ma trận Hilbert).** Ma trận Hilbert $H_{ij} = \dfrac{1}{i + j - 1}$ cỡ $10 \times 10$ có $\kappa(H) \approx 1.6 \times 10^{13}$. Chọn vế phải $b$ để nghiệm đúng là $x = (1, \dots, 1)$, tức $b_i$ là tổng các phần tử ở hàng $i$ của $H$, rồi giải hệ bằng `numpy.linalg.solve` (có chọn chốt): sai số lớn nhất khoảng $2 \times 10^{-4}$. Mất khoảng 13 chữ số, đúng như dự đoán.
</div>

## Ứng dụng: mô phỏng kỹ thuật

Phần mềm phần tử hữu hạn (tính độ bền cầu, khung nhà, cánh máy bay) giải các hệ với hàng triệu ẩn. Kỹ sư cần biết hai điều từ bài này: thư viện đã chọn chốt để tránh lỗi thuật toán, và nếu kết quả vẫn dao động mạnh khi đổi dữ liệu rất ít, thì vấn đề nằm ở mô hình (số điều kiện lớn, ví dụ một thanh dầm gần như không được giữ), không phải ở máy tính.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=round" title="Minh hoạ: sai số làm tròn và chọn phần tử chốt" description="Làm tròn 3 chữ số với chốt 0,0001 cho nghiệm sai; bật “chọn phần tử chốt lớn nhất” để sửa." height="680px" %}

### Video ngắn: Phần tử chốt nhỏ làm hỏng phép khử

{% include reel.html src="pivot-rounding.mp4" caption="Với 3 chữ số có nghĩa, khử bằng chốt 0,0001 làm hệ số nhân thành 10 000 và nghiệm x sai hẳn 1 đơn vị. Đổi hàng để chọn chốt lớn nhất thì nghiệm đúng trở lại. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Trong số học 3 chữ số, tính $\operatorname{fl}(1000 + 0.4)$ và $\operatorname{fl}(\operatorname{fl}(1000 + 0.4) - 1000)$.

<details>
<summary>Đáp án</summary>

$1000.4$ làm tròn thành $1.00 \times 10^3$; hiệu bằng $0$. Phần $0.4$ đã mất.

</details>

**Bài tập 2 (cơ bản).** Với chọn chốt từng phần, hàng nào được chọn làm chốt ở cột 1 của ma trận có cột đầu $(2, -7, 5)$?

<details>
<summary>Đáp án</summary>

Hàng 2, vì $\lvert -7 \rvert$ lớn nhất.

</details>

**Bài tập 3 (vận dụng).** Giải $0.001\,x + y = 1$, $x - y = 0$ trong số học 3 chữ số, lần lượt không đổi hàng và có đổi hàng. So với nghiệm đúng $x = y = 1/1.001 \approx 0.999$.

<details>
<summary>Đáp án</summary>

Không đổi hàng: $\ell = 1000$, hàng hai $-1.00\times10^3\, y = -1.00 \times 10^3$, $y = 1$, $x = (1 - 1)/0.001 = 0$, sai hoàn toàn. Có đổi hàng: $\ell = 0.001$, hàng hai $1.00\, y = 1.00$, $y = 1$, $x = 1$, sai ở chữ số thứ ba.

</details>

**Bài tập 4 (vận dụng).** Giải thích vì sao trong Ví dụ 1 việc làm tròn ở hàng hai *không* gây hại khi đã đổi hàng, dù vẫn có làm tròn.

<details>
<summary>Đáp án</summary>

Hệ số nhân $0.0001$ nhỏ, nên hàng hai chỉ bị sửa một lượng rất nhỏ. Sai số làm tròn ở mức $10^{-3}$ của các số cỡ $1$, đúng bằng độ chính xác sẵn có; nó không bị khuếch đại.

</details>

**Bài tập 5 (nâng cao / lập trình).** Cài đặt khử Gauss có và không có chọn chốt trong khoảng 20 dòng NumPy. So sánh với `numpy.linalg.solve` trên hệ ở ví dụ mở đầu và trên ma trận Hilbert $8 \times 8$.

<details>
<summary>Đáp án</summary>

Không chọn chốt: hệ mở đầu cho $x = 0$. Có chọn chốt: $x = 1$, trùng `solve`. Với Hilbert $8 \times 8$ ($\kappa \approx 1.5 \times 10^{10}$) cả ba cách đều mất khoảng 10 chữ số: đó là giới hạn của bài toán, không phải của thuật toán.

</details>

## Bài tập tổng hợp Chương 2 (10 bài)

1. Giải hệ $\begin{cases} 2x + y = 5 \\ x - 3y = -1 \end{cases}$ bằng phép khử Gauss.
2. Đưa ma trận $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ về dạng bậc thang rút gọn (RREF).
3. Tìm hạng của ma trận $A = \begin{pmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ 0 & 1 & 1 & -1 \end{pmatrix}$.
4. Giải hệ thuần nhất $Ax = 0$ với $A = \begin{pmatrix} 1 & -2 & 1 & 3 \\ 2 & -4 & 3 & 5 \end{pmatrix}$.
5. Tìm điều kiện của $m$ để hệ $\begin{cases} x + y + z = 1 \\ x + 2y + 3z = 2 \\ 2x + 3y + mz = 3 \end{cases}$ có nghiệm duy nhất.
6. Tìm $m$ để hệ ở bài 5 có vô số nghiệm và tìm nghiệm tổng quát khi đó.
7. Tìm $a, b, c$ để parabol $y = ax^2 + bx + c$ đi qua $(0, 1), (1, 3), (-1, 5)$.
8. Cân bằng phương trình hóa học $x_1 \text{Fe} + x_2 \text{O}_2 \to x_3 \text{Fe}_2\text{O}_3$ bằng hệ thuần nhất.
9. Giải hệ $\begin{cases} 10^{-4} x + y = 1 \\ x + y = 2 \end{cases}$ với có và không có chọn phần tử chốt một phần (3 chữ số có nghĩa).
10. Chứng minh nếu $Ax = b$ có hai nghiệm phân biệt $x_1 \ne x_2$, thì nó có vô số nghiệm.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 2)</summary>

1. $(x, y) = (2, 1)$.
2. $\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix}$.
3. $\text{rank}(A) = 2$.
4. $x = t_1(2, 1, 0, 0)^T + t_2(-4, 0, 1, 1)^T$.
5. $m \ne 4$.
6. $m = 4$: $(z, 1-2z, z)^T$? Kiểm tra: $y = 1 - 2z$, $x = z \implies x+y+z=1$, $x+2y+3z = z+2-4z+3z=2$. Đúng!
7. $a = 3, b = -1, c = 1$.
8. $(x_1, x_2, x_3) = (4, 3, 2)$.
9. Không đổi hàng làm mất chính xác $x$; đổi hàng cho $x \approx 1{,}00, y \approx 1{,}00$.
10. Mọi $(1-t)x_1 + t x_2$ ($t \in \mathbb{R}$) đều là nghiệm.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Máy tính làm tròn mọi phép tính; cộng số nhỏ vào số rất lớn có thể làm mất số nhỏ.
- Chốt nhỏ cho hệ số nhân lớn, khuếch đại sai số làm tròn.
- Chọn chốt từng phần (đổi lên hàng có $\lvert a_{ik} \rvert$ lớn nhất) giữ $\lvert \ell_{ik} \rvert \le 1$ và là chuẩn trong mọi thư viện.
- Ma trận có số điều kiện lớn vẫn cho nghiệm kém chính xác; đó là tính chất của bài toán.
</div>
