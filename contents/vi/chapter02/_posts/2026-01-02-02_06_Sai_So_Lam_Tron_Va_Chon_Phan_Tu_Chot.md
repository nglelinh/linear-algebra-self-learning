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

- giải thích vì sao phần tử chốt rất nhỏ làm khử Gauss trên máy tính cho kết quả sai lệch hoàn toàn;
- thực hiện khử Gauss với chiến lược *chọn chốt từng phần* (partial pivoting) để giữ hệ số nhân $\lvert \ell_{ik} \rvert \le 1$;
- phân biệt lỗi do thuật toán (chọn chốt kém) với lỗi vốn có của bài toán (ma trận có số điều kiện $\kappa(A)$ lớn).

</div>

## 1. Bài toán mở đầu

Máy tính không thể lưu trữ chính xác mọi số thực. Kiểu số thực `float64` chuẩn IEEE 754 chỉ giữ khoảng $16$ chữ số có nghĩa; mọi phép cộng, trừ, nhân, chia đều bị làm tròn về số gần nhất biểu diễn được. Thông thường sai số này cực nhỏ và vô hại. Nhưng hãy thử giải hệ hai phương trình sau trong Python/NumPy:

$$
10^{-20} x + y = 1, \qquad x + y = 2 .
$$

Nghiệm đúng bằng đại số là $x = \dfrac{1}{1 - 10^{-20}} \approx 1$ và $y \approx 1$. Nếu chạy khử Gauss đúng theo thứ tự hàng đã viết (dùng phần tử chốt $10^{-20}$ ở hàng đầu) trên `float64`, máy tính trả về $x = 0$, $y = 1$ — sai hẳn $100\%$ ở ẩn $x$! Trái lại, chỉ cần đổi chỗ hai phương trình rồi mới khử, máy tính trả về ngay $x = 1$, $y = 1$. Cùng một thuật toán, cùng dữ liệu, chỉ khác thứ tự hai hàng mà một bên đúng tuyệt đối, một bên sai hoàn toàn.

**Câu hỏi:** Điều gì đã xảy ra bên trong phép tính dấu phẩy động khi chia cho một phần tử chốt quá nhỏ, làm sao chiến lược chọn chốt từng phần khắc phục được lỗi này, và khi nào thì ngay cả chọn chốt tốt nhất cũng không cứu nổi độ chính xác?

## 2. Trực giác và Khám phá

Để hiểu bản chất sự cố, hãy hình dung hiện tượng **"nuốt chữ số"** (catastrophic absorption) trong số học hữu hạn chữ số:

1. **Cộng số nhỏ vào số khổng lồ:** Nếu máy tính chỉ giữ $16$ chữ số có nghĩa, thì khi cộng $1$ vào $10^{20}$, chữ số $1$ nằm ở vị trí thập phân thứ $21$ nên bị cắt bỏ hoàn toàn: trong `float64`, phép tính `1e20 - 1` cho kết quả đúng bằng `1e20`.
2. **Phần tử chốt nhỏ tạo ra hệ số nhân khổng lồ:** Khi phần tử chốt $a_{kk}$ cực nhỏ còn phần tử cần khử $a_{ik}$ ở dưới có kích thước bình thường, hệ số nhân $\ell_{ik} = a_{ik} / a_{kk}$ trở nên khổng lồ (như $10^{20}$). Khi nhân hàng chốt với $10^{20}$ rồi trừ vào hàng dưới, các số cỡ $1$ ở hàng dưới bị "nuốt chửng" bởi số cỡ $10^{20}$, làm mất sạch thông tin ban đầu.
3. **Đổi hàng để khống chế hệ số nhân:** Nếu ta luôn chọn hàng có $\lvert a_{ik} \rvert$ **lớn nhất** trong cột đưa lên làm chốt, thì hệ số nhân luôn thoả $\lvert \ell_{ik} \rvert \le 1$. Không có con số nào bị phóng đại quá mức, và thông tin ở các hàng còn lại được bảo toàn.

### Video ngắn: Phần tử chốt nhỏ làm hỏng phép khử

{% include reel.html src="pivot-rounding.mp4" caption="Với 3 chữ số có nghĩa, khử bằng chốt 0,0001 làm hệ số nhân thành 10 000 và nghiệm x sai hẳn 1 đơn vị. Đổi hàng để chọn chốt lớn nhất thì nghiệm đúng trở lại. Bản im lặng." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=round" title="Minh hoạ: sai số làm tròn và chọn phần tử chốt" description="Làm tròn 3 chữ số với chốt 0,0001 cho nghiệm sai; bật “chọn phần tử chốt lớn nhất” để sửa." height="680px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số học dấu phẩy động và đơn vị làm tròn).** Trong số học dấu phẩy động với $t$ chữ số có nghĩa (cơ số 10), mỗi số thực $a$ được thay bằng số gần nhất $\operatorname{fl}(a)$ có dạng $\pm d_1.d_2\ldots d_t \times 10^e$ ($d_1 \ne 0$). Sai số làm tròn tương đối luôn thoả mãn:

$$
\lvert \operatorname{fl}(a) - a \rvert \le u\,\lvert a \rvert \qquad \text{với } u = \tfrac12 10^{1-t},
$$

trong đó $u$ gọi là *đơn vị làm tròn* (unit roundoff).
</div>

Với kiểu `float64` (cơ số 2, 53 bit phần định trị), đơn vị làm tròn là $u = 2^{-53} \approx 1.11 \times 10^{-16}$. Mọi phép tính số học cơ bản đều có thể gây ra sai số tương đối cỡ $u$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chọn chốt từng phần — Partial pivoting).** Ở mỗi bước khử cột $k$ của thuật toán khử Gauss, ta quét các hàng từ hàng $k$ trở xuống, tìm hàng có trị tuyệt đối $\lvert a_{ik} \rvert$ lớn nhất, đổi hàng đó lên vị trí hàng $k$, rồi mới thực hiện phép khử.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Giới hạn hệ số nhân).** Khi thực hiện khử Gauss với chọn chốt từng phần, mọi hệ số nhân $\ell_{ik} = \dfrac{a_{ik}}{a_{kk}}$ ($i > k$) đều thoả mãn $\lvert \ell_{ik} \rvert \le 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Sau bước đổi hàng, phần tử chốt $a_{kk}$ là phần tử có trị tuyệt đối lớn nhất trong cột $k$ từ hàng $k$ trở xuống, tức là $\lvert a_{kk} \rvert \ge \lvert a_{ik} \rvert$ với mọi $i > k$. Nếu $a_{kk} = 0$ thì cả cột từ hàng $k$ trở xuống đều bằng $0$ và ta chuyển sang cột tiếp theo; nếu $a_{kk} \ne 0$ thì chia hai vế cho $\lvert a_{kk} \rvert$ cho ngay $\lvert \ell_{ik} \rvert = \lvert a_{ik} / a_{kk} \rvert \le 1$.
</div>

Hệ số nhân bị chặn bởi $1$ bảo đảm mỗi bước khử không phóng đại sai số làm tròn lên quá mức. Trong thực tế tính toán khoa học, khử Gauss có chọn chốt từng phần ổn định số học trên hầu hết mọi ma trận thực tế; đây chính là thuật toán mặc định bên trong `numpy.linalg.solve` (thông qua thư viện LAPACK).

### Khi lỗi nằm ở bản thân bài toán: Số điều kiện

Chọn chốt từng phần chữa triệt để lỗi do *thuật toán*, nhưng không thể chữa được một bài toán vốn dĩ *nhạy cảm* (ill-conditioned). Về hình học, nếu hai đường thẳng gần như song song với nhau, một nhiễu động cực nhỏ ở vế phải $b$ (hoặc sai số làm tròn nhỏ ở hệ số) cũng làm giao điểm trượt đi một khoảng rất xa.

Mức độ nhạy cảm tự nhiên này được đo bằng *số điều kiện* $\kappa(A) \ge 1$ của ma trận hệ số $A$ (sẽ được định nghĩa chính xác ở Chương 11 thông qua các giá trị kỳ dị). Quy tắc thực nghiệm quan trọng: khi giải hệ $[A \mid b]$ trên số học `float64` (khoảng 16 chữ số chính xác), ta sẽ bị mất khoảng $\log_{10} \kappa(A)$ chữ số chính xác ở kết quả.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tay với 3 chữ số có nghĩa).** Xét hệ $0.0001\,x + y = 1$, $x + y = 2$ (nghiệm đúng là $x \approx 1.0001$, $y \approx 0.9999$). Giả sử máy tính làm tròn mọi kết quả trung gian về đúng $3$ chữ số có nghĩa ($u = 5 \times 10^{-3}$).

- *Không đổi hàng:* Phần tử chốt là $0.0001$, hệ số nhân $\ell = 1 / 0.0001 = 10^4$. Hàng hai trở thành:

$$
(1 - 10^4)\, y = 2 - 10^4 \quad\Longrightarrow\quad -1.00\times 10^4\, y = -1.00 \times 10^4 ,
$$

vì cả $-9999$ và $-9998$ đều bị làm tròn thành $-1.00 \times 10^4$ ở độ chính xác 3 chữ số. Từ đây $y = 1.00$, thay lên hàng một được $x = (1 - 1.00)/0.0001 = 0$! Thông tin số "$2$" ở vế phải phương trình hai đã bị xoá sổ hoàn toàn trong phép trừ với $10^4$.

- *Đổi hàng trước (chọn chốt từng phần):* Đổi hàng hai lên đầu để chốt là $1$, hệ số nhân lúc này chỉ là $\ell = 0.0001$. Hàng hai trở thành $(1 - 0.0001)\, y = 1 - 0.0002$, làm tròn thành $1.00\, y = 1.00$. Từ đó $y = 1.00$, và $x = 2 - 1.00 = 1.00$. Sai số chỉ nằm ở chữ số thứ tư—đúng giới hạn tối ưu của số học 3 chữ số!

Về mặt hình học, hai đường thẳng $0.0001x + y = 1$ và $x + y = 2$ cắt nhau rõ ràng dưới góc gần $45^\circ$. Bài toán rất tốt; sai hỏng hoàn toàn do thuật toán chọn phần tử chốt quá bé.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Minh hoạ chọn chốt từng phần).** Khử có chọn chốt từng phần cho ma trận mở rộng:

$$
\left[\begin{array}{rr|r} 1 & 2 & 3 \\ 3 & 1 & 4 \end{array}\right].
$$

Ở cột 1, vì $\lvert 3 \rvert > \lvert 1 \rvert$, ta đổi chỗ hai hàng để đưa $(3, 1 \mid 4)$ lên trên. Hệ số nhân là $\ell = 1/3$ ($\lvert \ell \rvert \le 1$): hàng hai mới thành $(0, \tfrac53 \mid \tfrac53)$. Thế ngược cho $y = 1$, $x = 1$. Khi tính tay với phân số chính xác ta không bắt buộc đổi hàng, nhưng hiểu rõ cơ chế này giúp ta làm chủ các thư viện tính toán số.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ma trận Hilbert — bài toán nhạy cảm).** Ma trận Hilbert $H$ kích thước $10 \times 10$ với các phần tử $H_{ij} = \dfrac{1}{i + j - 1}$ nổi tiếng có số điều kiện cực lớn: $\kappa(H) \approx 1.6 \times 10^{13}$. Chọn vế phải $b$ sao cho nghiệm đúng là $x = (1, \dots, 1)$ (tức $b_i$ là tổng hàng thứ $i$ của $H$), rồi giải bằng `numpy.linalg.solve` (đã có chọn chốt từng phần): sai số lớn nhất ở nghiệm thu được lên tới khoảng $2 \times 10^{-4}$. Đúng như quy tắc dự đoán, ta đã mất $\log_{10}(1.6 \times 10^{13}) \approx 13$ chữ số chính xác trong tổng số 16 chữ số của `float64`.
</div>

## 5. Ứng dụng

**Mô phỏng kỹ thuật và phương pháp phần tử hữu hạn.** Các phần mềm phân tích kết cấu (tính độ võng của cầu, khung nhà cao tầng, cánh máy bay) thường xuyên phải giải các hệ phương trình tuyến tính với hàng triệu ẩn. Kỹ sư tính toán cần nắm vững hai nguyên tắc chính từ bài học này: thứ nhất, các thư viện đại số tuyến tính chuẩn đều đã tích hợp chọn chốt để loại trừ lỗi do thuật toán; thứ hai, nếu kết quả mô phỏng vẫn dao động mạnh một cách bất thường khi dữ liệu đầu vào chỉ thay đổi rất ít, nguyên nhân nằm ở *mô hình vật lý* có số điều kiện $\kappa(A)$ quá lớn (chẳng hạn một cấu trúc gần như mất ổn định hoặc có thanh dầm liên kết lỏng lẻo), chứ không phải lỗi của máy tính.

**Chi phí tính toán ($O(n^3)$ FLOPs).** Bên cạnh độ chính xác dấu phẩy động, tốc độ tính toán cũng quyết định lựa chọn thuật toán. Để đưa một ma trận vuông $n \times n$ về dạng bậc thang rút gọn (RREF), số phép nhân/cộng cần thiết xấp xỉ $2n^3 + n^2$ (với $n$ lớn, chủ yếu do khoảng $n^2$ phép khử hàng, mỗi phép tốn $2n$ phép toán). Trong khi đó, khử Gauss xuôi kèm thế ngược chỉ tốn khoảng $\frac{2}{3}n^3$ phép toán — nhanh gấp ba lần so với tính RREF đầy đủ hay nghịch đảo ma trận $A^{-1}$ rồi mới nhân $A^{-1}\mathbf{b}$. Vì bậc tăng $n^3$, tăng kích thước hệ lên $10$ lần khiến thời gian giải tăng khoảng $1000$ lần.

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Trong số học dấu phẩy động làm tròn $3$ chữ số có nghĩa, hãy tính giá trị của:
(a) $\operatorname{fl}(500 + 0.24)$;
(b) $\operatorname{fl}(\operatorname{fl}(500 + 0.24) - 500)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

(a) $500.24$ làm tròn về 3 chữ số có nghĩa là $5.00 \times 10^2 = 500$.
(b) $\operatorname{fl}(500 - 500) = 0$. Toàn bộ thông tin $0.24$ đã bị mất.

</details>

**Bài 01-02.** Khi áp dụng chiến lược chọn chốt từng phần ở bước $k = 1$ cho ma trận $\begin{bmatrix} 2 & -1 & 4 \\ -9 & 3 & 1 \\ 6 & 5 & -2 \end{bmatrix}$, hàng nào được chọn đưa lên làm hàng chốt, và các hệ số nhân $\ell_{21}, \ell_{31}$ là bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ở cột 1, $\lvert -9 \rvert = 9$ lớn nhất, nên ta đổi **hàng 2** lên làm hàng 1: $\begin{bmatrix} -9 & 3 & 1 \\ 2 & -1 & 4 \\ 6 & 5 & -2 \end{bmatrix}$.
Các hệ số nhân: $\ell_{21} = \dfrac{2}{-9} = -\tfrac29$ và $\ell_{31} = \dfrac{6}{-9} = -\tfrac23$, đều thoả $\lvert \ell_{i1} \rvert \le 1$.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Một hệ phương trình $2 \times 2$ được giải trên máy tính `float64` (bằng thuật toán có chọn chốt từng phần) cho sai số ở nghiệm khoảng $10^{-5}$. Biết dữ liệu đầu vào chính xác ở mức $10^{-16}$, hãy ước lượng bậc độ lớn của số điều kiện $\kappa(A)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Trên `float64` có khoảng $16$ chữ số chính xác. Kết quả còn chính xác đến $10^{-5}$ nghĩa là đã mất khoảng $16 - 5 = 11$ chữ số. Do đó $\log_{10} \kappa(A) \approx 11$, tức $\kappa(A) \approx 10^{11}$.

</details>

**Bài 02-02.** Nếu nhân cả hai vế của phương trình đầu tiên trong hệ mở đầu $10^{-20} x + y = 1$, $x + y = 2$ với $10^{20}$ để được hệ mới $x + 10^{20} y = 10^{20}$, $x + y = 2$, liệu việc chọn chốt từng phần có còn chọn hàng 1 làm chốt không, và tại sao điều đó lại nguy hiểm nếu không chuẩn hóa tỷ lệ hàng (row scaling)?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ở cột 1 lúc này cả hai phần tử đều là $1$, nên chọn chốt từng phần thông thường không đổi hàng. Tuy nhiên ở hàng 1, số $10^{20}$ xuất hiện cùng số $1$, nên khi khử $R_2 \to R_2 - R_1$ ta phải tính $1 - 10^{20}$, vẫn làm mất thông tin số $1$ ở hàng 2 trong `float64`! Đây là lý do các thư viện thực tế còn dùng thêm kỹ thuật *cân bằng tỷ lệ hàng* (equilibration / scaled partial pivoting).

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Giải hệ sau trong số học $3$ chữ số có nghĩa theo hai cách (không đổi hàng và có chọn chốt từng phần), rồi so sánh với nghiệm đúng:
$$
\begin{cases}
0.002\,x + y = 1.00, \\
2.00\,x + 3.00\,y = 5.00.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nghiệm đúng: $y \approx 0.998$, $x \approx 1.003$.
- *Không đổi hàng:* $\ell = 2.00 / 0.002 = 1000$. Hàng 2 thành $(3 - 1000)y = 5 - 1000 \implies -997 y = -995$, làm tròn 3 chữ số thành $-997 \to -1.00 \times 10^3$ và $-995 \to -1.00 \times 10^3$, suy ra $y = 1.00$, rồi $x = (1.00 - 1.00)/0.002 = 0$ (sai hoàn toàn!).
- *Chọn chốt từng phần (đổi hàng):* $\ell = 0.002 / 2.00 = 0.001$. Hàng 2 thành $(1 - 0.003)y = 1 - 0.005 \implies 0.997 y = 0.995 \implies y \approx 0.998$, rồi $x = (5.00 - 3.00 \times 0.998)/2.00 = (5.00 - 2.99)/2.00 = 1.005 \approx 1.01$ (sát nghiệm đúng).

</details>

**Bài 03-02.** Dùng chọn chốt từng phần (tính chính xác bằng phân số) để giải hệ:
$$
\left[\begin{array}{rrr|r}
1 & 2 & 1 & 4 \\
-4 & 1 & 2 & -1 \\
2 & -3 & 1 & 0
\end{array}\right].
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Cột 1: $\lvert -4 \rvert$ lớn nhất, đổi $R_1 \leftrightarrow R_2$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 1 & 2 & 1 & 4 \\ 2 & -3 & 1 & 0 \end{array}\right]$.
- Khử với $\ell_{21} = -\tfrac14$, $\ell_{31} = -\tfrac12$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 0 & \tfrac94 & \tfrac32 & \tfrac{15}{4} \\ 0 & -\tfrac52 & 2 & -\tfrac12 \end{array}\right]$.
- Cột 2: $\lvert -\tfrac52 \rvert = 2.5 > \tfrac94 = 2.25$, đổi $R_2 \leftrightarrow R_3$: $\left[\begin{array}{rrr|r} -4 & 1 & 2 & -1 \\ 0 & -\tfrac52 & 2 & -\tfrac12 \\ 0 & \tfrac94 & \tfrac32 & \tfrac{15}{4} \end{array}\right]$.
- Khử với $\ell_{32} = -\tfrac{9}{10}$: hàng 3 thành $(0, 0, \tfrac{33}{10} \mid \tfrac{33}{10})$, suy ra $z = 1$, $y = 1$, $x = 1$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Giả sử trong quá trình khử Gauss không có sai số làm tròn, với một ma trận $A$ cỡ $n \times n$, định nghĩa hệ số tăng trưởng phần tử là $g = \dfrac{\max_{i,j,k} \lvert a_{ij}^{(k)} \rvert}{\max_{i,j} \lvert a_{ij} \rvert}$ (tỷ số giữa phần tử lớn nhất xuất hiện trong quá trình khử và phần tử lớn nhất ban đầu). Chứng minh rằng với chọn chốt từng phần, sau bước khử đầu tiên ($k = 1$), mọi phần tử mới đều thoả mãn $\lvert a_{ij}^{(1)} \rvert \le 2 \max_{p,q} \lvert a_{pq} \rvert$. (Và suy ra qua $n-1$ bước, $g \le 2^{n-1}$.)

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Gọi $M = \max_{p,q} \lvert a_{pq} \rvert$. Sau khi đổi hàng ở bước 1, ta có $\lvert \ell_{i1} \rvert \le 1$ với mọi $i > 1$. Với mỗi phần tử ở hàng $i > 1$, cột $j > 1$:
$$a_{ij}^{(1)} = a_{ij} - \ell_{i1} a_{1j}.$$
Áp dụng bất đẳng thức tam giác:
$$\lvert a_{ij}^{(1)} \rvert \le \lvert a_{ij} \rvert + \lvert \ell_{i1} \rvert \cdot \lvert a_{1j} \rvert \le M + 1 \cdot M = 2M.$$
Lặp lại lập luận này qua $n - 1$ bước khử, mỗi bước phần tử lớn nhất tăng tối đa gấp đôi, nên $g \le 2^{n-1}$. (Trong thực tế, $g$ hiếm khi vượt quá vài chục, dù về mặt lý thuyết cận trên là $2^{n-1}$.)

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Viết một đoạn mã Python thí nghiệm với ma trận Hilbert $H_n$ (`scipy.linalg.hilbert(n)`) cho $n = 2, 4, 6, 8, 10, 12$. Với mỗi $n$, đặt nghiệm đúng $x_{\text{true}} = \mathbf{1}$ (vector toàn 1), tính $b = H_n x_{\text{true}}$ (bằng tổng các hàng của $H_n$), giải $\hat{x}$ bằng `numpy.linalg.solve(H_n, b)`, rồi in ra bảng gồm $n$, $\kappa(H_n)$ (`numpy.linalg.cond(H_n)`), $\log_{10} \kappa(H_n)$ và sai số thực tế $\max_i \lvert \hat{x}_i - 1 \rvert$. Kiểm chứng quy tắc thực nghiệm mất khoảng $\log_{10} \kappa(H_n)$ chữ số chính xác.

**Luyện tập thêm.**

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

### Bài tập tổng hợp Chương 2 (10 bài)

1. Giải hệ $\begin{cases} 2x + y = 5 \\ x - 3y = -1 \end{cases}$ bằng phép khử Gauss.
2. Đưa ma trận $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ về dạng bậc thang rút gọn (RREF).
3. Tìm hạng của ma trận $A = \begin{pmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ 0 & 1 & 1 & -1 \end{pmatrix}$.
4. Giải hệ thuần nhất $[A \mid 0]$ với $A = \begin{pmatrix} 1 & -2 & 1 & 3 \\ 2 & -4 & 3 & 5 \end{pmatrix}$.
5. Tìm điều kiện của $m$ để hệ $\begin{cases} x + y + z = 1 \\ x + 2y + 3z = 2 \\ 2x + 3y + mz = 3 \end{cases}$ có nghiệm duy nhất.
6. Tìm $m$ để hệ ở bài 5 có vô số nghiệm và tìm nghiệm tổng quát khi đó.
7. Tìm $a, b, c$ để parabol $y = ax^2 + bx + c$ đi qua $(0, 1), (1, 3), (-1, 5)$.
8. Cân bằng phương trình hóa học $x_1 \text{Fe} + x_2 \text{O}_2 \to x_3 \text{Fe}_2\text{O}_3$ bằng hệ thuần nhất.
9. Giải hệ $\begin{cases} 10^{-4} x + y = 1 \\ x + y = 2 \end{cases}$ với có và không có chọn phần tử chốt một phần (3 chữ số có nghĩa).
10. Chứng minh nếu hệ $[A \mid b]$ có hai nghiệm phân biệt $x_1 \ne x_2$, thì nó có vô số nghiệm.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 2)</summary>

1. $(x, y) = (2, 1)$.
2. $\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix}$.
3. $\operatorname{rank}(A) = 2$.
4. $x = t_1(2, 1, 0, 0)^T + t_2(-4, 0, 1, 1)^T$.
5. $m \ne 4$.
6. $m = 4$: $(z, 1-2z, z)^T$ (kiểm tra: $y = 1 - 2z$, $x = z \implies x+y+z=1$, $x+2y+3z = 2$).
7. $a = 3, b = -1, c = 1$.
8. $(x_1, x_2, x_3) = (4, 3, 2)$.
9. Không đổi hàng làm mất chính xác $x$; đổi hàng cho $x \approx 1{,}00, y \approx 1{,}00$.
10. Mọi $(1-t)x_1 + t x_2$ ($t \in \mathbb{R}$) đều là nghiệm.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Máy tính làm tròn mọi phép tính với đơn vị làm tròn $u$; cộng một số nhỏ vào một số rất lớn có thể làm mất hoàn toàn số nhỏ.
- Phần tử chốt quá nhỏ dẫn tới hệ số nhân $\ell_{ik}$ khổng lồ, khuếch đại sai số làm tròn.
- Chọn chốt từng phần (đổi hàng có $\lvert a_{ik} \rvert$ lớn nhất lên làm chốt) đảm bảo $\lvert \ell_{ik} \rvert \le 1$ và là chuẩn mực trong các thư viện số.
- Ma trận có số điều kiện $\kappa(A)$ lớn vẫn cho nghiệm kém chính xác (mất khoảng $\log_{10}\kappa(A)$ chữ số trên `float64`); đó là bản chất nhạy cảm của bài toán.
</div>
