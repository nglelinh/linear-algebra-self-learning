---
layout: post
title: "Nhân ma trận nhanh: thuật toán Strassen"
chapter: '03'
order: 6
lang: vi
categories:
- chapter03
lesson_type: optional
excerpt: "Nhân hai ma trận 2×2 chỉ với 7 phép nhân, áp dụng đệ quy theo khối để nhân hai ma trận n×n với khoảng n^2.81 phép nhân."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- đếm số phép nhân của cách nhân ma trận theo định nghĩa;
- kiểm tra bảy công thức Strassen cho tích hai ma trận $2 \times 2$;
- giải thích vì sao áp dụng đệ quy theo khối cho độ phức tạp $O(n^{\log_2 7}) \approx O(n^{2.81})$;
- biết khi nào thuật toán nhân nhanh có lợi trong thực tế.

</div>

## 1. Bài toán mở đầu

Nhân hai ma trận $n \times n$ theo định nghĩa cần $n$ phép nhân cho mỗi phần tử, tức $n^3$ phép nhân tất cả. Với $n = 2$ là 8 phép nhân. Năm 1969, Volker Strassen tìm ra cách chỉ dùng 7 phép nhân (đổi lại bằng thêm phép cộng). Bớt một phép nhân trong tám nghe có vẻ nhỏ, nhưng vì các "số" trong công thức có thể là cả một khối ma trận, khoản tiết kiệm nhân lên ở mỗi tầng đệ quy. Với $n = 4096$, cách thường cần khoảng $6.9 \times 10^{10}$ phép nhân, Strassen đệ quy hết cỡ chỉ cần khoảng $1.4 \times 10^{10}$.

**Câu hỏi:** Làm thế nào chỉ dùng 7 phép nhân (thay vì 8) để tính được cả 4 phần tử của tích hai ma trận $2 \times 2$ mà không cần tính giao hoán, và vì sao bớt được 1 phép nhân ở cấp $2 \times 2$ lại làm giảm hẳn số mũ độ phức tạp từ $3$ xuống $\log_2 7 \approx 2.81$?

## 2. Trực giác và Khám phá

Với hai ma trận $n \times n$, phép cộng tốn $O(n^2)$ phép tính, còn phép nhân tốn $O(n^3)$ — đắt hơn hẳn khi $n$ lớn. Ý chính của Strassen là *đánh đổi*: chấp nhận thêm một số phép cộng/trừ $O(n^2)$ rẻ tiền để giảm số phép nhân khối đệ quy từ 8 xuống 7.

Khi chia ma trận cỡ $n = 2^k$ thành 4 khối cỡ $n/2 \times n/2$:

- Cách truyền thống tạo 8 bài toán con cỡ $n/2$, cho độ phức tạp $8^k = (2^k)^3 = n^3$.
- Thuật toán Strassen chỉ tạo 7 bài toán con cỡ $n/2$, nên ở tầng sâu $k$ tổng số phép nhân khối chỉ là $7^k = (2^k)^{\log_2 7} = n^{\log_2 7} \approx n^{2.807}$.

Điều kiện sống còn để đệ quy theo khối hoạt động là các công thức của Strassen **không bao giờ được đổi chỗ** thứ tự $a_{ij} b_{kl}$ thành $b_{kl} a_{ij}$, vì phép nhân ma trận không giao hoán!

### Minh họa tương tác

{% include interactive-frame.html path="interactives/chapter03/strassen.html" title="Minh hoạ: thuật toán Strassen" description="Bảy phép nhân khối thay cho tám, và so sánh số phép tính theo n." height="760px" %}

{% include interactive-frame.html path="interactives/chapter03/cannon.html" title="Minh hoạ: thuật toán Cannon nhân ma trận song song" description="Các khối của A dịch trái, khối của B dịch lên trên lưới bộ xử lý." height="760px" %}

### Video ngắn: Thuật toán Strassen — 7 phép nhân thay vì 8

{% include reel.html src="la-0306-strassen-fast-matmul.mp4" caption="So sánh độ phức tạp n³ và n^(log₂ 7), tính từng bước 7 tích phụ M₁ đến M₇ trên ví dụ cụ thể và lưu ý thực tế về điểm cắt lai trong thư viện BLAS/AI (3 phút 05 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

Cho $A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$, $B = \begin{bmatrix} b_{11} & b_{12} \\ b_{21} & b_{22} \end{bmatrix}$. Đặt bảy tích trung gian:

$$
\begin{aligned}
M_1 &= (a_{11} + a_{22})(b_{11} + b_{22}), & M_2 &= (a_{21} + a_{22})\, b_{11},\\
M_3 &= a_{11}(b_{12} - b_{22}), & M_4 &= a_{22}(b_{21} - b_{11}),\\
M_5 &= (a_{11} + a_{12})\, b_{22}, & M_6 &= (a_{21} - a_{11})(b_{11} + b_{12}),\\
M_7 &= (a_{12} - a_{22})(b_{21} + b_{22}).
\end{aligned}
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Strassen).** Với các $M_i$ như trên, $C = AB$ có

$$
c_{11} = M_1 + M_4 - M_5 + M_7, \quad c_{12} = M_3 + M_5, \quad c_{21} = M_2 + M_4, \quad c_{22} = M_1 - M_2 + M_3 + M_6 .
$$

Công thức chỉ dùng phép cộng, trừ và phép nhân, không dùng tính giao hoán của phép nhân, nên đúng cả khi các $a_{ij}, b_{ij}$ là các khối ma trận.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khai triển, giữ thứ tự "phần tử của $A$ đứng trước phần tử của $B$" trong mọi tích. Ví dụ với $c_{12}$: $M_3 + M_5 = a_{11}b_{12} - a_{11}b_{22} + a_{11}b_{22} + a_{12}b_{22} = a_{11}b_{12} + a_{12}b_{22}$, đúng bằng phần tử $(1, 2)$ của $AB$. Với $c_{11}$:

$$
M_1 + M_4 - M_5 + M_7 = (a_{11}b_{11} + a_{11}b_{22} + a_{22}b_{11} + a_{22}b_{22}) + (a_{22}b_{21} - a_{22}b_{11}) - (a_{11}b_{22} + a_{12}b_{22}) + (a_{12}b_{21} + a_{12}b_{22} - a_{22}b_{21} - a_{22}b_{22}),
$$

rút gọn còn $a_{11}b_{11} + a_{12}b_{21}$. Hai phần tử còn lại làm tương tự. Trong mọi bước ta không đổi chỗ hai thừa số của một tích, nên lập luận vẫn đúng khi các phần tử là ma trận.
</div>

Với $n = 2^k$, chia $A, B$ thành bốn khối $n/2 \times n/2$ (Bài 03-05) và áp dụng Định lý 1: cần 7 tích khối cỡ $n/2$ và 18 phép cộng/trừ khối. Mỗi tích khối lại được tính bằng chính cách này.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Độ phức tạp của Strassen).** Thuật toán Strassen đệ quy tới cỡ $1 \times 1$ dùng đúng $7^k = n^{\log_2 7}$ phép nhân số để nhân hai ma trận $n \times n$ với $n = 2^k$. Tổng số phép tính (kể cả phép cộng) là $O(n^{\log_2 7})$, với $\log_2 7 \approx 2.807$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Gọi $T(n)$ là số phép nhân. Ta có $T(1) = 1$ và $T(n) = 7\,T(n/2)$, nên $T(2^k) = 7^k$. Vì $7^k = (2^k)^{\log_2 7} = n^{\log_2 7}$, ta có kết quả về phép nhân. Phép cộng: gọi $S(n)$ là tổng số phép tính, $S(n) = 7 S(n/2) + 18 (n/2)^2$. Mở rộng ra,

$$
S(n) = 7^k S(1) + \tfrac{18}{4} n^2 \left(1 + \tfrac74 + \left(\tfrac74\right)^2 + \cdots + \left(\tfrac74\right)^{k-1}\right).
$$

Tổng cấp số nhân bằng $\tfrac{(7/4)^k - 1}{3/4} < \tfrac43 (7/4)^k$, và $n^2 (7/4)^k = 4^k (7/4)^k = 7^k$. Vậy $S(n) \le 7^k + 6 \cdot 7^k = 7 \cdot 7^k = O(n^{\log_2 7})$.
</div>

Nếu $n$ không là lũy thừa của 2, ta thêm hàng, cột số 0 cho đủ; cỡ tăng không quá gấp đôi nên độ phức tạp tiệm cận không đổi.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tính tay với công thức Strassen).** $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$:

$$
M_1 = 5 \cdot 13 = 65,\ M_2 = 7 \cdot 5 = 35,\ M_3 = 1 \cdot (-2) = -2,\ M_4 = 4 \cdot 2 = 8,\ M_5 = 3 \cdot 8 = 24,\ M_6 = 2 \cdot 11 = 22,\ M_7 = (-2) \cdot 15 = -30.
$$

Khi đó $c_{11} = 65 + 8 - 24 - 30 = 19$, $c_{12} = -2 + 24 = 22$, $c_{21} = 35 + 8 = 43$, $c_{22} = 65 - 35 - 2 + 22 = 50$. Khớp với $AB$ ở Bài 03-02.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (đếm cụ thể).** Với $n = 4$: cách thường $4^3 = 64$ phép nhân; Strassen $7^2 = 49$. Với $n = 1024 = 2^{10}$: $2^{30} \approx 1.07 \times 10^9$ so với $7^{10} \approx 2.8 \times 10^8$, ít hơn khoảng 3.8 lần.
</div>

## 5. Ứng dụng

- **Thực tế tính toán lai (hybrid):** Trong thực tế, thư viện chỉ đệ quy Strassen tới một ngưỡng cỡ nào đó (thường vài trăm), rồi chuyển sang cách thường đã tối ưu cho bộ nhớ đệm, vì ở cỡ nhỏ chi phí 18 phép cộng khối và việc cấp phát bộ nhớ lớn hơn khoản tiết kiệm phép nhân. Strassen cũng kém ổn định số hơn một chút do các phép trừ.
- **Học sâu và phần cứng song song:** Nhân ma trận nhanh là lõi của học sâu: huấn luyện một mô hình ngôn ngữ lớn phần lớn là nhân các ma trận khổng lồ. Trên máy tính song song, thuật toán Cannon (nhân ma trận trên lưới bộ xử lý) giải quyết bài toán truyền thông giữa các khối.
- **Kỷ lục lý thuyết và AlphaTensor:** Câu hỏi "cần tối thiểu bao nhiêu phép nhân" vẫn là bài toán mở. Số mũ lý thuyết tốt nhất hiện biết là khoảng $2.37$, nhưng các thuật toán đó chỉ có lợi với ma trận lớn tới mức phi thực tế. Năm 2022, hệ thống AlphaTensor của DeepMind tìm bằng học tăng cường một cách nhân hai ma trận $4 \times 4$ với 47 phép nhân trong số học modulo 2, ít hơn 49 của Strassen hai tầng.

### Video ngắn: Nhân nhanh ma trận lớn — Từ Strassen, số mũ $\omega$ đến thực tế GPU

{% include reel.html src="la-0306-large-matmul-omega-gpu.mp4" caption="Toàn cảnh phép nhân nhanh ma trận lớn: từ bức tường O(n³) và đột phá Strassen, cuộc đua hạ số mũ ω (1969–2024) cùng AlphaTensor đến thực tế chia ô Tiling, SRAM/Cache và Tensor Cores trên GPU (3 phút 35 giây, thuyết minh tiếng Việt)." %}

## 6. Bài tập và mở rộng

**Tầng 1 — Nhận biết & Tính toán cơ bản.** Tính tất cả các tích trung gian $M_1, \dots, M_7$ của Strassen cho $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & -1 \\ 2 & 4 \end{bmatrix}$, rồi suy ra $C = AB$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $M_1 = (2+3)(1+4) = 25$, $M_2 = (0+3)\cdot 1 = 3$, $M_3 = 2(-1-4) = -10$, $M_4 = 3(2-1) = 3$, $M_5 = (2+1)\cdot 4 = 12$, $M_6 = (0-2)(1-1) = 0$, $M_7 = (1-3)(2+4) = -12$.
- $c_{11} = 25 + 3 - 12 - 12 = 4$, $c_{12} = -10 + 12 = 2$, $c_{21} = 3 + 3 = 6$, $c_{22} = 25 - 3 - 10 + 0 = 12$.
- Kết quả $C = \begin{bmatrix} 4 & 2 \\ 6 & 12 \end{bmatrix}$.

</details>

**Tầng 2 — Hiểu bản chất & Giải thích.** Nếu ai đó viết nhầm $M_3 = (b_{12} - b_{22}) a_{11}$ thay vì $a_{11}(b_{12} - b_{22})$ trong công thức Strassen, sai sót này có ảnh hưởng gì khi áp dụng cho ma trận $2 \times 2$ các số thực không, và có ảnh hưởng gì khi áp dụng đệ quy cho các khối ma trận $n/2 \times n/2$?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Với các số thực ($1 \times 1$), phép nhân giao hoán nên kết quả vẫn đúng. Tuy nhiên, với các khối ma trận ($n/2 \times n/2$), phép nhân không giao hoán nên $(B_{12} - B_{22})A_{11} \ne A_{11}(B_{12} - B_{22})$, dẫn đến thuật toán đệ quy cho kết quả **sai** (thậm chí không nhân được nếu các khối không vuông).

</details>

**Tầng 3 — Vận dụng tổng hợp.** Giả sử một thư viện chạy thuật toán Strassen đệ quy dừng ở ngưỡng khối $m = 128$ (tức là ở cỡ $128 \times 128$ trở xuống thì nhân bằng cách thông thường $m^3$). Hãy tính tổng số phép nhân vô hướng cần dùng khi nhân hai ma trận cỡ $1024 \times 1024$ bằng thuật toán lai này, và so sánh với $1024^3$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Từ $1024 = 2^3 \cdot 128$, ta thực hiện $3$ tầng đệ quy Strassen để đưa về $7^3 = 343$ bài toán con cỡ $128 \times 128$.
Tổng số phép nhân vô hướng: $343 \times 128^3 = 343 \times 2\,097\,152 = 719\,323\,136 \approx 7.19 \times 10^8$.
So với cách thường $1024^3 \approx 1.074 \times 10^9$, thuật toán lai tiết kiệm khoảng $33\%$ số phép nhân.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Kiểm chứng bằng biến đổi đại số không giao hoán rằng $c_{22} = M_1 - M_2 + M_3 + M_6$ thực sự bằng $a_{21}b_{12} + a_{22}b_{22}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khai triển từng số hạng (giữ nguyên thứ tự $a$ trước $b$):
- $M_1 = a_{11}b_{11} + a_{11}b_{22} + a_{22}b_{11} + a_{22}b_{22}$
- $-M_2 = -a_{21}b_{11} - a_{22}b_{11}$
- $M_3 = a_{11}b_{12} - a_{11}b_{22}$
- $M_6 = a_{21}b_{11} + a_{21}b_{12} - a_{11}b_{11} - a_{11}b_{12}$
Cộng tất cả lại, các cặp $a_{11}b_{11}, a_{11}b_{22}, a_{22}b_{11}, a_{21}b_{11}, a_{11}b_{12}$ triệt tiêu hết, chỉ còn $a_{21}b_{12} + a_{22}b_{22}$.

</details>

**Tầng 5 — Mở rộng & Khám phá (Tự nghiên cứu).** Nếu ta phát hiện một thuật toán nhân hai ma trận $3 \times 3$ chỉ dùng $21$ phép nhân (thay vì $3^3 = 27$), độ phức tạp tiệm cận của thuật toán đệ quy tương ứng sẽ là $O(n^{\log_3 21})$. Hãy tính $\log_3 21$ và so sánh với $\log_2 7$ của Strassen. (Gợi ý: năm 1976, Laderman tìm ra thuật toán cho $3 \times 3$ với $23$ phép nhân — độ phức tạp đó tốt hơn hay kém hơn Strassen?)

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Dùng công thức Strassen tính $\begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ và so với cách thường.

<details>
<summary>Đáp án</summary>

$M_1 = 2 \cdot 5 = 10$, $M_2 = 3 \cdot 3 = 9$, $M_3 = 1 \cdot (-1) = -1$, $M_4 = 1 \cdot (-3) = -3$, $M_5 = 1 \cdot 2 = 2$, $M_6 = 1 \cdot 4 = 4$, $M_7 = (-1) \cdot 2 = -2$. Khi đó $C = \begin{bmatrix} 3 & 1 \\ 6 & 4 \end{bmatrix}$, khớp với cách thường.

</details>

**Bài tập 2 (cơ bản).** Kiểm tra công thức $c_{21} = M_2 + M_4$ bằng khai triển.

<details>
<summary>Đáp án</summary>

$M_2 + M_4 = a_{21}b_{11} + a_{22}b_{11} + a_{22}b_{21} - a_{22}b_{11} = a_{21}b_{11} + a_{22}b_{21}$.

</details>

**Bài tập 3 (vận dụng).** Với $n = 2^k$, tìm $k$ nhỏ nhất để Strassen đệ quy hết cỡ dùng ít hơn một nửa số phép nhân của cách thường.

<details>
<summary>Đáp án</summary>

Cần $(7/8)^k < 1/2$, tức $k > \ln 2 / \ln(8/7) \approx 5.19$. Vậy $k = 6$, $n = 64$.

</details>

**Bài tập 4 (vận dụng).** Một biến thể (Winograd) dùng 7 phép nhân và 15 phép cộng khối thay vì 18. Viết lại hệ thức truy hồi và cho biết số mũ có đổi không.

<details>
<summary>Đáp án</summary>

$S(n) = 7S(n/2) + 15(n/2)^2$. Số mũ vẫn là $\log_2 7$; chỉ hằng số đứng trước thay đổi.

</details>

**Bài tập 5 (nâng cao / lập trình).** Cài đặt Strassen đệ quy trong NumPy, dừng đệ quy ở cỡ $m$ và dùng `@` cho khối nhỏ. Đo thời gian với $n = 1024$ cho $m = 32, 64, 128, 256$ và so với `A @ B`.

<details>
<summary>Đáp án</summary>

Kết quả phụ thuộc máy, nhưng thường cài đặt Python chậm hơn `A @ B` thuần với mọi $m$, vì BLAS đã rất tối ưu và việc tạo các khối tạm tốn thời gian. Sai số làm tròn của Strassen thường lớn hơn một chút so với `A @ B`, do có thêm các phép trừ.

</details>

**Bài tập tổng hợp Chương 3 (10 bài)**

1. Cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 1 \\ -1 & 2 \end{pmatrix}$. Tính $AB$ và $BA$.
2. Tìm tất cả ma trận $X$ cỡ $2\times 2$ giao hoán được với $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
3. Tính $A^n$ với $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
4. Tìm ma trận nghịch đảo $A^{-1}$ của $A = \begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix}$.
5. Dùng phương pháp Gauss–Jordan tìm nghịch đảo của $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix}$.
6. Tìm phân rã $A = LU$ cho $A = \begin{pmatrix} 2 & 3 \\ 4 & 9 \end{pmatrix}$.
7. Chứng minh $(AB)^T = B^T A^T$ và $(AB)^{-1} = B^{-1} A^{-1}$ (khi $A, B$ khả nghịch).
8. Nếu $A$ phản đối xứng ($A^T = -A$), chứng minh các phần tử đường chéo chính của $A$ đều bằng $0$.
9. Cho ma trận khối $M = \begin{pmatrix} A & 0 \\ 0 & B \end{pmatrix}$ với $A, B$ khả nghịch. Viết $M^{-1}$.
10. So sánh số phép nhân vô hướng khi nhân hai ma trận $4\times 4$ bằng cách thông thường và thuật toán Strassen ($1$ bước đệ quy).

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 3)</summary>

1. $AB = \begin{pmatrix} -2 & 5 \\ -4 & 11 \end{pmatrix}$, $BA = \begin{pmatrix} 3 & 4 \\ 5 & 6 \end{pmatrix}$.
2. $X = \begin{pmatrix} a & b \\ 0 & a \end{pmatrix}$.
3. $\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.
4. $\begin{pmatrix} 3 & -5 \\ -1 & 2 \end{pmatrix}$.
5. $\tfrac{1}{2}\begin{pmatrix} 1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & 1 & 1 \end{pmatrix}$.
6. $L = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$, $U = \begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$.
7. Kiểm tra $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = I$.
8. $a_{ii} = -a_{ii} \implies a_{ii} = 0$.
9. $\begin{pmatrix} A^{-1} & 0 \\ 0 & B^{-1} \end{pmatrix}$.
10. Thông thường $4^3 = 64$; Strassen $1$ bước: $7 \times 2^3 = 56$ (hoặc $7^2 = 49$ nếu đệ quy 2 bước).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhân theo định nghĩa: $n^3$ phép nhân.
- Strassen: 7 phép nhân cho tích $2 \times 2$, công thức không dùng tính giao hoán nên áp dụng được cho khối.
- Đệ quy theo khối cho $n^{\log_2 7} \approx n^{2.81}$ phép nhân và cùng bậc cho tổng số phép tính.
- Thực tế chỉ có lợi với ma trận lớn; thư viện kết hợp Strassen với cách thường.
</div>
