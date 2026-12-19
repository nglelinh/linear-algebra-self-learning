---
layout: post
title: "Nén ảnh JPEG và Biến đổi Cosin rời rạc"
chapter: '05'
order: 8
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Ứng dụng đổi cơ sở vào nén ảnh JPEG: chuyển hệ màu RGB sang YCbCr, biến đổi cosin rời rạc (DCT) trên khối 8×8, lượng tử hóa và so sánh với nén ảnh bằng SVD."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- biểu diễn phép chuyển đổi giữa hai mô hình màu $RGB$ và $YC_bC_r$ như một phép đổi cơ sở trong $\mathbb{R}^3$;
- giải thích ý nghĩa trực quan của cơ sở Biến đổi Cosin rời rạc (DCT) theo tần số biến thiên chậm đến nhanh;
- tính các hệ số DCT một chiều và hai chiều trên khối điểm ảnh, áp dụng lượng tử hóa để nén dữ liệu và đánh giá sai số tái tạo;
- so sánh cơ chế nén ảnh dựa trên cơ sở cố định của JPEG (DCT) với nén ảnh dựa trên dữ liệu của SVD (Bài 11-06).

</div>

Đây là bài **tùy chọn**, minh họa cách toàn bộ lý thuyết **tọa độ và đổi cơ sở** (Bài 05-06) vận hành trực tiếp trong chuẩn nén ảnh JPEG phổ biến hằng ngày.

## 1. Bài toán mở đầu

Một bức ảnh chụp bằng điện thoại có độ phân giải $1440 \times 1468$ điểm ảnh (pixel). Mỗi điểm ảnh cần $3$ byte để lưu ba kênh màu Đỏ ($R$), Lục ($G$), Lam ($B$), mỗi kênh là một số nguyên từ $0$ đến $255$. Tổng dung lượng ảnh thô là

$$
3 \times 1440 \times 1468 = 6\,341\,760 \text{ byte} \approx 6{,}34\,\text{MB}.
$$

Nếu lưu hoặc gửi hàng trăm bức ảnh như vậy ở dạng thô, bộ nhớ và băng thông sẽ nhanh chóng cạn kiệt. Thế nhưng khi lưu bức ảnh hẻm núi sa mạc đó ở định dạng **JPEG**, dung lượng chỉ còn $467\,359$ byte — tức khoảng $7\%$ kích thước ban đầu — mà mắt thường hầu như không nhận ra sự khác biệt. Vì sao có thể vứt bỏ tới $93\%$ dữ liệu mà bức ảnh vẫn sắc nét? Bí mật nằm ở hai phép **đổi cơ sở** liên tiếp: một phép trong $\mathbb{R}^3$ để tách độ sáng khỏi màu sắc, và một phép trong $\mathbb{R}^8$ để gom năng lượng tín hiệu vào một vài tọa độ tần số thấp.

**Câu hỏi:** Làm thế nào một phép đổi cơ sở trong $\mathbb{R}^3$ và một phép đổi cơ sở trong $\mathbb{R}^8$ giúp phát hiện sự dư thừa trong ảnh tự nhiên, cho phép làm tròn và bỏ qua phần lớn tọa độ mà vẫn tái tạo được bức ảnh trung thực?

## 2. Trực giác và Khám phá

Ảnh tự nhiên chứa rất nhiều **sự dư thừa không gian và thị giác**:

1. **Dư thừa thị giác giữa các kênh màu:** Trong hệ $RGB$, ba kênh $R, G, B$ đều mang thông tin độ sáng lẫn màu sắc, và thay đổi mạnh cùng lúc. Nhưng mắt người nhạy cảm với *độ sáng* (luminance) gấp nhiều lần so với *sắc độ* (chrominance — mức độ ngả xanh lam hay ngả đỏ). Nếu đổi sang một cơ sở mới trong $\mathbb{R}^3$ có một trục là độ sáng thuần túy và hai trục còn lại là sắc độ, ta có thể nén mạnh hai trục sắc độ mà người xem không phát hiện ra.
2. **Dư thừa không gian trong từng khối $8 \times 8$:** Chia ảnh thành các ô vuông nhỏ $8 \times 8$ điểm ảnh. Trên phần lớn các ô (ví dụ mảng tường đá cam hay bầu trời xanh), độ sáng thay đổi rất êm từ điểm này sang điểm kế tiếp. Nếu biểu diễn $8$ giá trị độ sáng của một cột dưới dạng tổ hợp tuyến tính của các vector dao động từ chậm đến nhanh (hằng số, nửa chu kỳ cosin, một chu kỳ cosin, ..., dao động nhanh nhất), thì hệ số của vector hằng số sẽ bằng đúng **trung bình cộng**, các hệ số dao động chậm có độ lớn đáng kể, còn các hệ số dao động nhanh gần như bằng $0$.

Khi ta **lượng tử hóa** — làm tròn các hệ số về số nguyên và gán những hệ số có trị tuyệt đối nhỏ về $0$ — phần lớn bảng $8 \times 8$ biến thành số $0$. Ta chỉ cần lưu vài hệ số khác $0$ là đủ tái tạo lại khối ảnh rất sát bản gốc.

{% include reel.html src="la-0508-jpeg-dct.mp4" caption="Đổi cơ sở màu RGB sang YCbCr, biến đổi cosin rời rạc DCT trực giao trên khối 8×8, lượng tử hóa và so sánh với SVD." %}

## 3. Định nghĩa và Kết quả chính

### Đổi cơ sở màu $RGB \leftrightarrow YC_bC_r$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mô hình màu $RGB$ và $YC_bC_r$).** Mỗi màu kỹ thuật số là một vector trong $\mathbb{R}^3$:
- Trong cơ sở chính tắc, tọa độ là $\begin{bmatrix} R \\ G \\ B \end{bmatrix}$ với $R, G, B \in [0, 255]$.
- Xét cơ sở $\mathcal{B} = \{v_1, v_2, v_3\}$ của $\mathbb{R}^3$ gồm:

$$
v_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}, \qquad
v_2 = \begin{bmatrix} 0 \\ -0{,}34413 \\ 1{,}77200 \end{bmatrix}, \qquad
v_3 = \begin{bmatrix} 1{,}40200 \\ -0{,}71414 \\ 0 \end{bmatrix}.
$$

Tọa độ của màu trong cơ sở $\mathcal{B}$ được ký hiệu là $\begin{bmatrix} R \\ G \\ B \end{bmatrix}_{\mathcal{B}} = \begin{bmatrix} Y \\ C_b \\ C_r \end{bmatrix}$, trong đó $Y \in [0, 255]$ là **độ sáng** (luminance), còn $C_b, C_r \in [-127{,}5,\, 127{,}5]$ lần lượt là **sắc độ lam** (blue chrominance) và **sắc độ đỏ** (red chrominance).
</div>

Theo công thức đổi tọa độ (Bài 05-06), ma trận chuyển từ tọa độ $YC_bC_r$ sang $RGB$ là $P_{\mathcal{B}} = [v_1 \;\; v_2 \;\; v_3]$, và ma trận chuyển từ $RGB$ sang $YC_bC_r$ là nghịch đảo $P_{\mathcal{B}}^{-1}$:

$$
P_{\mathcal{B}} = \begin{bmatrix} 1 & 0 & 1{,}40200 \\ 1 & -0{,}34413 & -0{,}71414 \\ 1 & 1{,}77200 & 0 \end{bmatrix}, \qquad
P_{\mathcal{B}}^{-1} \approx \begin{bmatrix} 0{,}29900 & 0{,}58700 & 0{,}11400 \\ -0{,}16874 & -0{,}33126 & 0{,}50000 \\ 0{,}50000 & -0{,}41869 & -0{,}08131 \end{bmatrix}.
$$

Chú ý hàng đầu của $P_{\mathcal{B}}^{-1}$: $Y = 0{,}299R + 0{,}587G + 0{,}114B$. Trọng số của kênh Lục ($G$) lớn nhất vì mắt người nhạy với ánh sáng lục nhất, và tổng ba trọng số đúng bằng $1$ (nên màu trắng $R=G=B=255$ cho $Y=255, C_b=C_r=0$).

### Cơ sở Biến đổi Cosin rời rạc (DCT)

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cơ sở DCT một chiều).** Trên $\mathbb{R}^8$ (đánh chỉ số thành phần $i = 0, 1, \dots, 7$), **cơ sở Biến đổi Cosin rời rạc (DCT)** $\mathcal{C} = \{w_0, w_1, \dots, w_7\}$ được xác định bởi

$$
(w_j)_i = \cos\!\left(\frac{(2i + 1)j\pi}{16}\right), \qquad i, j \in \{0, 1, \dots, 7\}.
$$

Cho vector $x \in \mathbb{R}^8$, vector tọa độ $f = [x]_{\mathcal{C}} = (F_0, F_1, \dots, F_7)^T$ gọi là các **hệ số DCT** (hoặc hệ số Fourier rời rạc) của $x$, thỏa mãn $x = P f$ và $f = P^{-1} x$, với $P = [w_0 \;\; w_1 \;\; \cdots \;\; w_7]$.
</div>

Một tính chất đại số then chốt giúp tính $P^{-1}$ cực nhanh mà không cần khử Gauss:

<div class="textbook-theorem" markdown="1">
> *Nhắc nhanh (đọc trước khi học kỹ hơn ở Chương 07):* Hai vector được gọi là **trực giao** khi tích vô hướng của chúng bằng $0$ (tức vuông góc với nhau, như ở Bài 01-02); khi mỗi vector đều có độ dài $1$, ta gọi đó là **cơ sở trực chuẩn**. Chứng minh tổng quát và quy trình xây dựng cơ sở trực chuẩn sẽ được học đầy đủ ở Chương 07.

**Định lý 1 (Tính trực giao của cơ sở DCT).** Các vector cơ sở $w_0, w_1, \dots, w_7$ đôi một trực giao trong $\mathbb{R}^8$, và

$$
P^T P = \operatorname{diag}(8, 4, 4, 4, 4, 4, 4, 4).
$$

Do đó $P$ khả nghịch với $P^{-1} = D^{-1} P^T$, trong đó $D = \operatorname{diag}(8, 4, 4, 4, 4, 4, 4, 4)$. Cụ thể:

$$
F_0 = \frac{1}{8}\sum_{i=0}^{7} x_i, \qquad F_j = \frac{1}{4}\sum_{i=0}^{7} x_i \cos\!\left(\frac{(2i+1)j\pi}{16}\right) \quad (j \ge 1).
$$
</div>

Hệ số $F_0$ (gọi là hệ số DC) chính là **trung bình cộng** của $8$ giá trị; các hệ số $F_1, \dots, F_7$ (hệ số AC) đo biên độ dao động ở các tần số tăng dần.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (DCT hai chiều và Lượng tử hóa).** Cho ma trận khối $8 \times 8$ là $X$ (ví dụ kênh độ sáng $Y$).
1. **DCT 2D:** Áp dụng $P^{-1}$ lên từng cột của $X$ rồi áp dụng $P^{-1}$ lên từng hàng của kết quả thu được ma trận hệ số $8 \times 8$:

$$
F = P^{-1} X (P^{-1})^T, \qquad X = P F P^T.
$$

2. **Lượng tử hóa (Quantization):** Làm tròn các phần tử $F_{uv}$ về số nguyên (hoặc chia cho bước lượng tử $Q_{uv}$ rồi làm tròn) và đặt bằng $0$ mọi hệ số có $\lvert F_{uv} \rvert$ nhỏ hơn ngưỡng chất lượng $\tau$. Quá trình này tạo ra ma trận $\widehat{F}$ thưa (nhiều số $0$), và khối tái tạo là $\widehat{X} = P \widehat{F} P^T$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đổi cơ sở màu $RGB \leftrightarrow YC_bC_r$).**
1. Tìm tọa độ $YC_bC_r$ của màu **đỏ thuần** $(R, G, B) = (255, 0, 0)$ và **trắng thuần** $(255, 255, 255)$.
   Nhân $P_{\mathcal{B}}^{-1}$ với $(255, 0, 0)^T$:

$$
\begin{bmatrix} Y \\ C_b \\ C_r \end{bmatrix}
= \begin{bmatrix} 0{,}29900 \times 255 \\ -0{,}16874 \times 255 \\ 0{,}50000 \times 255 \end{bmatrix}
\approx \begin{bmatrix} 76{,}25 \\ -43{,}03 \\ 127{,}50 \end{bmatrix}.
$$

   Với màu trắng $(255, 255, 255)^T = 255\,v_1$, vì $v_1$ chính là vector đầu tiên của cơ sở $\mathcal{B}$, ta có ngay $(Y, C_b, C_r) = (255, 0, 0)$.

2. Ngược lại, từ $(Y, C_b, C_r) = (128, 60, 0)$, tìm màu $RGB$ tương ứng:

$$
\begin{bmatrix} R \\ G \\ B \end{bmatrix}
= 128\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + 60\begin{bmatrix} 0 \\ -0{,}34413 \\ 1{,}77200 \end{bmatrix}
= \begin{bmatrix} 128{,}00 \\ 107{,}35 \\ 234{,}32 \end{bmatrix}.
$$

   Kiểm tra: nhân $P_{\mathcal{B}}^{-1}$ vào $(128,\, 107{,}352,\, 234{,}320)^T$ cho lại $(128{,}00;\, 60{,}00;\, 0{,}00)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (DCT 1D tính tay trên khối 4 điểm và trên cột ảnh 8 điểm).**
1. **Tính tay trên $\mathbb{R}^4$:** Xét $4$ điểm độ sáng biến thiên nhẹ $x = (100, 102, 98, 100)^T$. Cơ sở DCT trên $\mathbb{R}^4$ có $(w_j)_i = \cos\big(\tfrac{(2i+1)j\pi}{8}\big)$ ($i, j = 0,1,2,3$) và $P_4^T P_4 = \operatorname{diag}(4, 2, 2, 2)$.
   - $F_0 = \frac{1}{4}(100 + 102 + 98 + 100) = 100$.
   - Với $\theta = \frac{\pi}{8}$, $w_1 = (\cos\tfrac{\pi}{8},\, \cos\tfrac{3\pi}{8},\, -\cos\tfrac{3\pi}{8},\, -\cos\tfrac{\pi}{8})^T$:

$$
F_1 = \frac{1}{2}\big((100 - 100)\cos\tfrac{\pi}{8} + (102 - 98)\cos\tfrac{3\pi}{8}\big) = 2\cos\tfrac{3\pi}{8} \approx 0{,}7654.
$$

   - Tương tự $F_2 = \frac{1}{2}(100 - 102 - 98 + 100)\cos\tfrac{\pi}{4} = 0$, và $F_3 = 2\cos\tfrac{9\pi}{8} = -2\cos\tfrac{\pi}{8} \approx -1{,}8478$.
   Nếu chỉ giữ $F_0, F_1$ và đặt $F_2 = F_3 = 0$, vector tái tạo $\hat{x} = 100 w_0 + 0{,}7654 w_1 \approx (100{,}71;\, 100{,}29;\, 99{,}71;\, 99{,}29)^T$ lệch tối đa $1{,}71$ đơn vị.

2. **Trên cột đầu tiên của khối $8 \times 8$ thực tế (ảnh hẻm núi):** Lấy cột độ sáng

$$
x = (176, 181, 165, 139, 131, 131, 140, 150)^T.
$$

   Nhân $f = P^{-1} x$ cho:

$$
f \approx (151{,}625;\; 20{,}010;\; 15{,}326;\; -6{,}043;\; -3{,}712;\; -3{,}121;\; -0{,}417;\; 0{,}679)^T.
$$

   Chú ý $F_0 = 151{,}625$ đúng bằng trung bình cộng của $8$ phần tử trong $x$, và các hệ số giảm nhanh về $0$ khi tần số tăng. Làm tròn về số nguyên và gán $F_6 = F_7 = 0$ được $\hat{f} = (152, 20, 15, -6, -4, -3, 0, 0)^T$. Tính $\hat{x} = P\hat{f}$:

$$
\hat{x} \approx (175{,}99;\; 181{,}31;\; 165{,}50;\; 140{,}05;\; 130{,}57;\; 132{,}68;\; 139{,}83;\; 150{,}07)^T.
$$

   Sai số từng phần tử $x - \hat{x}$ chỉ từ $-1{,}68$ đến $0{,}43$ trên thang $0\text{--}255$ — mắt người hoàn toàn không phân biệt được.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (DCT 2D và Lượng tử hóa trên khối $8 \times 8$).**
Áp dụng $F = P^{-1} X (P^{-1})^T$ lên toàn bộ khối độ sáng $8 \times 8$ của ảnh hẻm núi rồi làm tròn về số nguyên, ta thu được ma trận:

$$
F_{\text{round}} = \begin{bmatrix}
161 & -4 & -5 & -2 & 0 & 1 & 1 & 0 \\
3 & 15 & 4 & 1 & -2 & 0 & 0 & 0 \\
4 & 7 & 2 & 3 & 1 & 0 & 0 & 0 \\
-2 & -4 & -2 & 0 & 1 & 1 & 1 & 0 \\
-1 & -1 & -1 & -1 & 0 & 1 & 0 & 0 \\
-1 & -2 & 0 & -1 & 0 & 0 & 0 & 0 \\
0 & -1 & 0 & 1 & 0 & -1 & 0 & 1 \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0
\end{bmatrix}.
$$

- **Chất lượng cao (ngưỡng $\tau = 2$, đặt các hệ số $\lvert F_{uv} \rvert < 2$ về $0$):** Chỉ còn **$12$ hệ số khác $0$** trên $64$ (tập trung ở góc trên-trái, tần số thấp), tương ứng tỷ lệ lưu trữ $12/64 = 18{,}75\%$. Sai số tái tạo $X - \widehat{X}$ trên toàn khối nằm trong khoảng $[-7, +5]$.
- **Chất lượng thấp (ngưỡng $\tau = 4$, đặt các hệ số $\lvert F_{uv} \rvert < 4$ về $0$):** Chỉ còn **$5$ hệ số khác $0$** ($161, -4, -5, 15, 7$), tức chỉ giữ $5/64 \approx 7{,}81\%$ dữ liệu. Khi đó sai số tái tạo tăng lên tới $[-15, +14]$ và nếu nén quá mạnh sẽ bắt đầu lộ viền ô vuông $8 \times 8$ (blocking artifacts).
</div>

## 5. Ứng dụng

Nhờ cơ chế đổi cơ sở và cắt cụt hệ số nhỏ, JPEG trở thành chuẩn nén ảnh phổ biến nhất trên web và thiết bị di động. Tuy nhiên, nếu so sánh **nén ảnh bằng JPEG (DCT)** với **nén ảnh bằng phân rã giá trị kỳ dị SVD** (Bài 11-06), ta thấy hai triết lý đại số tuyến tính rất khác nhau:

| Tiêu chí | JPEG (Đổi cơ sở DCT) | Nén ảnh bằng SVD (Bài 11-06) |
|---|---|---|
| **Cơ sở biểu diễn** | Cơ sở **cố định** (hàm cosin), độc lập với bức ảnh | Cơ sở **thích nghi theo dữ liệu** ($u_i, v_i$ riêng cho từng ảnh) |
| **Chi phí lưu cơ sở** | **Không tốn** bộ nhớ lưu cơ sở (bên giải mã đã biết sẵn $P$) | Phải lưu cả $k$ cặp vector kỳ dị ($k(m + n + 1)$ số) |
| **Phạm vi xử lý** | Cục bộ trên từng khối $8 \times 8$ ($\mathbb{R}^8$), tính cực nhanh | Toàn cục trên cả ma trận ảnh $m \times n$, tốn công tính SVD |
| **Tính chất tối ưu** | Tối ưu cho ảnh tự nhiên biến thiên êm từng vùng nhỏ | Tối ưu nhất theo chuẩn Frobenius cho xấp xỉ hạng $k$ (Eckart–Young) |
| **Ứng dụng thực tế** | Ảnh chụp, video (MPEG/H.264), âm thanh (MP3/AAC) | Nén trọng số mạng nơ-ron, khử nhiễu, tách nền video |

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Sử dụng ma trận $P_{\mathcal{B}}$ và $P_{\mathcal{B}}^{-1}$ ở Mục 3, hãy chuyển màu lam thuần $(R, G, B) = (0, 0, 255)$ sang tọa độ $(Y, C_b, C_r)$ và chuyển $(Y, C_b, C_r) = (128, 0, 60)$ về lại $(R, G, B)$.

<details markdown="1">
<summary>Đáp án</summary>

- Với $(0, 0, 255)^T$: $Y = 0{,}114 \times 255 = 29{,}07$, $C_b = 0{,}5 \times 255 = 127{,}50$, $C_r = -0{,}08131 \times 255 \approx -20{,}73$.
- Với $(128, 0, 60)^T$: $R = 128 + 60(1{,}40200) = 212{,}12$, $G = 128 + 60(-0{,}71414) \approx 85{,}15$, $B = 128$.

</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao trong hệ $YC_bC_r$, khi giữ $C_b = C_r = 0$ và chỉ thay đổi $Y$ từ $0$ đến $255$, ta luôn thu được các sắc thái của màu xám (từ đen đến trắng)?

<details markdown="1">
<summary>Đáp án</summary>

Vì khi $C_b = C_r = 0$, ta có $(R, G, B)^T = Y v_1 = (Y, Y, Y)^T$. Ba kênh Đỏ, Lục, Lam luôn bằng nhau nên tạo ra các mức xám trung tính từ đen $(0,0,0)$ đến trắng $(255,255,255)$.

</details>

### Bậc 3: Vận dụng và phân tích

3. Một vector độ sáng $x = (103, 94, 91, 92, 103, 105, 105, 108)^T$ có các hệ số DCT làm tròn là $\hat{f} = (100, -6, 4, 4, 2, -1, 1, 1)^T$.
   a) Dùng công thức $F_0 = \frac{1}{8}\sum x_i$ để kiểm tra lại $F_0$ trước khi làm tròn.
   b) Nếu áp dụng ngưỡng $\tau = 5$ (gán mọi hệ số có $\lvert F_j \rvert < 5$ về $0$), còn lại bao nhiêu hệ số khác $0$ và tỷ lệ dữ liệu giữ lại là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

a) Tổng các thành phần của $x$ là $103 + 94 + 91 + 92 + 103 + 105 + 105 + 108 = 801$, nên $F_0 = 801/8 = 100{,}125$, làm tròn đúng bằng $100$.
b) Với ngưỡng $\tau = 5$, chỉ có $F_0 = 100$ và $F_1 = -6$ thỏa $\lvert F_j \rvert \ge 5$, nên chỉ còn $2$ hệ số khác $0$ trên $8$ (tỷ lệ lưu trữ $2/8 = 25\%$).

</details>

### Bậc 4: Chứng minh và lập luận chặt chẽ

4. Chứng minh rằng với ma trận $P_4$ của cơ sở DCT trên $\mathbb{R}^4$ (Định nghĩa 2 với mẫu số $8$ thay cho $16$), hai cột đầu tiên $w_0 = (1, 1, 1, 1)^T$ và $w_1$ trực giao với nhau, và chứng minh $w_0 \cdot w_0 = 4$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $w_0 \cdot w_0 = 1^2 + 1^2 + 1^2 + 1^2 = 4$. Với $w_1 = \big(\cos\tfrac{\pi}{8},\, \cos\tfrac{3\pi}{8},\, \cos\tfrac{5\pi}{8},\, \cos\tfrac{7\pi}{8}\big)^T$, do $\cos(\pi - \alpha) = -\cos\alpha$, ta có $\cos\tfrac{7\pi}{8} = -\cos\tfrac{\pi}{8}$ và $\cos\tfrac{5\pi}{8} = -\cos\tfrac{3\pi}{8}$. Do đó:

$$
w_0 \cdot w_1 = \cos\tfrac{\pi}{8} + \cos\tfrac{3\pi}{8} - \cos\tfrac{3\pi}{8} - \cos\tfrac{\pi}{8} = 0.
$$

Vậy $w_0 \perp w_1$.

</details>

### Bậc 5: Khám phá và mở rộng

5. (Tự nghiên cứu) Nếu một khối ảnh $8 \times 8$ chứa một cạnh sắc nét đột ngột (nửa trái hoàn toàn đen $Y = 0$, nửa phải hoàn toàn trắng $Y = 255$), chuyện gì xảy ra với các hệ số DCT tần số cao? Khi cắt bỏ chúng, hiệu ứng thị giác gì sẽ xuất hiện quanh cạnh đó (hiện tượng Gibbs / ringing)?

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tính tọa độ $(Y, C_b, C_r)$ của màu lục thuần $(0, 255, 0)$ và kiểm tra tổng ba hệ số hàng đầu của $P_{\mathcal{B}}^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân cột giữa của $P_{\mathcal{B}}^{-1}$ với $255$: $Y = 0{,}58700 \times 255 \approx 149{,}69$, $C_b = -0{,}33126 \times 255 \approx -84{,}47$, $C_r = -0{,}41869 \times 255 \approx -106{,}77$. Tổng hàng đầu: $0{,}29900 + 0{,}58700 + 0{,}11400 = 1$.

</details>

**Bài tập 2 (vận dụng).** Một khối $8 \times 8$ có ma trận hệ số DCT làm tròn giống Ví dụ 3. Nếu đặt ngưỡng $\tau = 3$ (gán mọi phần tử có $\lvert F_{uv} \rvert < 3$ về $0$), còn bao nhiêu hệ số khác $0$ và tỷ lệ dữ liệu giữ lại là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Đếm các phần tử trong $F_{\text{round}}$ có $\lvert F_{uv} \rvert \ge 3$: hàng 0 có $161, -4, -5$ ($3$ số); hàng 1 có $3, 15, 4$ ($3$ số); hàng 2 có $4, 7, 3$ ($3$ số); hàng 3 có $-4$ ($1$ số); các hàng còn lại không có. Tổng cộng còn $10$ hệ số khác $0$, tỷ lệ giữ lại $10/64 \approx 15{,}63\%$.

</details>

**Bài tập 3 (nâng cao).** Giải thích vì sao trong Định nghĩa 3, phép biến đổi DCT 2D được viết là $F = P^{-1} X (P^{-1})^T$ (lưu ý vị trí chuyển vị ở thừa số bên phải) và kiểm tra rằng phép tái tạo là $X = P F P^T$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân $P^{-1} X$ biến đổi từng cột của $X$. Để biến đổi từng hàng của $Y = P^{-1} X$, ta chuyển vị $Y^T$, nhân $P^{-1}$ từ bên trái rồi chuyển vị lại: $\big(P^{-1} Y^T\big)^T = Y (P^{-1})^T = P^{-1} X (P^{-1})^T$. Khi tái tạo: $P F P^T = P (P^{-1} X (P^{-1})^T) P^T = (P P^{-1}) X (P (P^{-1}))^T = I X I^T = X$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đổi cơ sở màu ($RGB \to YC_bC_r$):** Tách độ sáng $Y$ (nhạy cảm nhất với mắt người) khỏi hai kênh sắc độ $C_b, C_r$ bằng phép đổi cơ sở trong $\mathbb{R}^3$.
- **Cơ sở DCT trên $\mathbb{R}^8$:** Gồm $8$ vector cosin trực giao đôi một ($P^T P = \operatorname{diag}(8,4,\dots,4)$) biến thiên từ hằng số (tính trung bình $F_0$) đến dao động nhanh.
- **Nén JPEG:** Chia ảnh thành các khối $8 \times 8$, áp dụng DCT 2D $F = P^{-1} X (P^{-1})^T$, lượng tử hóa và đặt các hệ số nhỏ về $0$ để giảm mạnh dung lượng lưu trữ.
- **JPEG vs. SVD:** JPEG dùng cơ sở cố định trên khối $8 \times 8$ nên không tốn bộ nhớ lưu cơ sở và rất nhanh, còn SVD (Bài 11-06) dùng cơ sở tối ưu riêng cho từng ma trận ảnh.
</div>
