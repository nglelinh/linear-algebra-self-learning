---
layout: post
title: "Khử Gauss và Gauss–Jordan"
chapter: '02'
order: 3
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Dạng bậc thang, phần tử chốt, dạng bậc thang rút gọn; thuật toán khử Gauss, thế ngược và Gauss–Jordan."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- nhận biết ma trận dạng bậc thang (REF) và dạng bậc thang rút gọn (RREF), chỉ ra các phần tử chốt và cột chốt;
- đưa một ma trận bất kỳ về dạng bậc thang bằng thuật toán khử Gauss, rồi giải hệ bằng thế ngược;
- đưa ma trận về dạng bậc thang rút gọn bằng thuật toán Gauss–Jordan và đọc nghiệm trực tiếp;
- ước lượng độ phức tạp tính toán $\approx n^3/3$ phép nhân của khử Gauss.

</div>

## 1. Bài toán mở đầu

Xét hệ ba phương trình ba ẩn quen thuộc:

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5 .
$$

Ý tưởng tự nhiên là dùng phương trình đầu tiên để khử $x$ khỏi hai phương trình sau, rồi dùng phương trình thứ hai mới thu được để khử $y$ khỏi phương trình thứ ba. Lúc này, phương trình cuối cùng chỉ còn duy nhất ẩn $z$. Ta giải ra $z$, sau đó lần ngược từ dưới lên để tìm $y$ và $x$.

Đó chính là tinh thần của phép *khử Gauss*. Nhưng nếu làm một cách tuỳ hứng, ta dễ rơi vào vòng lặp vô tận (khử cột này lại làm hỏng số 0 ở cột trước).

**Câu hỏi:** Ta cần biến đổi ma trận mở rộng $[A \mid b]$ về hình dạng chuẩn tắc nào, theo thứ tự nào để thuật toán luôn dừng sau hữu hạn bước cho mọi hệ kích thước bất kỳ, và chi phí tính toán tăng nhanh ra sao khi số ẩn $n$ lên tới hàng nghìn?

## 2. Trực giác và Khám phá

Để thuật toán chạy có hệ thống mà không bao giờ phá hỏng kết quả của bước trước, ta cần một mục tiêu hình học rõ ràng trên bảng số: tạo ra một **"bậc thang" các số 0** ở góc dưới bên trái.

1. **Dạng bậc thang (REF — Row Echelon Form):** Các phần tử khác 0 đầu tiên trên mỗi hàng (gọi là *phần tử chốt*, hay *pivot*) xếp thành một cầu thang đi xuống từ trái sang phải. Toàn bộ vùng dưới cầu thang là số 0, và các hàng toàn số 0 (nếu có) bị đẩy xuống đáy. Khi ở dạng bậc thang, phương trình cuối chỉ chứa ít ẩn nhất nên ta giải ngược từ dưới lên (*thế ngược*).
2. **Dạng bậc thang rút gọn (RREF — Reduced Row Echelon Form):** Nếu ta đi thêm một bước nữa—chia mỗi hàng cho phần tử chốt của nó để chốt bằng $1$, rồi khử sạch cả các số *phía trên* mỗi chốt (đi từ phải sang trái)—thì mỗi cột chốt chỉ còn đúng một số $1$. Lúc này không cần thế ngược nữa: nghiệm hiện ra ngay trên cột cuối.

Điểm đáng chú ý là dù hai người có chọn thứ tự đổi hàng hay nhân hàng khác nhau để đi tới dạng bậc thang, thì khi khử tiếp về **dạng bậc thang rút gọn**, cả hai chắc chắn thu được **cùng một ma trận duy nhất**.

### Video ngắn: Khử Gauss (REF) & Gauss–Jordan (RREF) từng bước trên ma trận 3×3

{% include reel.html src="la-0203-gauss-jordan.mp4" caption="Video dài 3 phút 09 giây: Phân biệt dạng bậc thang REF và rút gọn RREF, hoạt ảnh khử ma trận 3×3 từng bước, so sánh chi phí O(n³), chọn trụ bộ phận và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=u" title="Minh hoạ: khử Gauss và Gauss–Jordan" description="Khử xuôi tới dạng bậc thang, rồi tiếp tục tới dạng bậc thang rút gọn." height="680px" %}

{% include living-textbook.html src="living_textbook_gauss.mp4" caption="Video Living Textbook: Khử Gauss — phép biến đổi hàng xoay đường thẳng quanh đúng giao điểm nghiệm." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dạng bậc thang).** Một ma trận có *dạng bậc thang* (theo hàng) nếu:

1. tất cả các hàng toàn số 0 (nếu có) nằm ở dưới cùng;
2. trong mỗi hàng khác 0, phần tử khác 0 đầu tiên tính từ trái (gọi là *phần tử chốt*, hay *pivot*) nằm ở cột lệch hẳn sang phải so với phần tử chốt của hàng ngay phía trên.

Cột chứa phần tử chốt gọi là *cột chốt*.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Dạng bậc thang rút gọn).** Một ma trận dạng bậc thang có *dạng bậc thang rút gọn* nếu thoả thêm hai điều kiện:

3. mọi phần tử chốt đều bằng $1$;
4. trong mỗi cột chốt, mọi phần tử khác (cả phía trên lẫn phía dưới phần tử chốt) đều bằng $0$.
</div>

Ví dụ, trong hai ma trận sau, ma trận đầu có dạng bậc thang (chốt là $2$ và $3$ và $4$), còn ma trận thứ hai có dạng bậc thang rút gọn:

$$
\begin{bmatrix} 2 & 1 & -1 & 8 \\ 0 & 3 & 5 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix}, \qquad
\begin{bmatrix} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Sự tồn tại của dạng bậc thang — Thuật toán khử Gauss).** Mọi ma trận đều tương đương hàng với một ma trận dạng bậc thang.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (chính là thuật toán).** Ta chứng minh bằng quy nạp theo số hàng $m$. Nếu ma trận toàn số 0 thì nó đã ở dạng bậc thang. Ngược lại:

1. Tìm cột khác 0 đầu tiên tính từ trái sang. Chọn một hàng có phần tử khác 0 ở cột này và đổi hàng đó lên đầu. Phần tử khác 0 ở vị trí đầu hàng mới chính là phần tử chốt $p$.
2. Với mỗi hàng $i$ bên dưới có phần tử $a$ ở cột chốt, thực hiện $R_i \to R_i - \tfrac{a}{p} R_1$. Sau bước này, mọi phần tử nằm dưới $p$ trong cột chốt đều bằng $0$.
3. Tạm gác hàng đầu sang một bên, áp dụng giả thiết quy nạp cho ma trận con gồm $m - 1$ hàng còn lại. Các phép biến đổi hàng trên ma trận con không đụng tới hàng đầu và không làm hỏng các số $0$ đã tạo ở cột chốt (vì mọi hàng con đều có số $0$ tại cột đó).

Ghép hàng đầu với ma trận con đã có dạng bậc thang, ta thu được ma trận dạng bậc thang: phần tử chốt của các hàng bên dưới chắc chắn nằm ở cột lệch sang phải so với $p$.
</div>

Sau khi đưa $[A \mid b]$ về dạng bậc thang, quá trình giải lần lượt từ phương trình khác $0$ cuối cùng trở lên gọi là *thế ngược*. Còn thuật toán *Gauss–Jordan* tiếp tục từ dạng bậc thang: chia mỗi hàng khác $0$ cho phần tử chốt của nó để đưa chốt về $1$, rồi khử các phần tử *phía trên* mỗi phần tử chốt theo thứ tự từ phải sang trái để thu được dạng bậc thang rút gọn.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính duy nhất của dạng bậc thang rút gọn).** Mỗi ma trận tương đương hàng với đúng một ma trận dạng bậc thang rút gọn duy nhất.
</div>

Ta công nhận định lý này. (Ý tưởng chứng minh: hai ma trận rút gọn tương đương hàng có cùng tập nghiệm cho hệ thuần nhất $[A \mid 0]$; từ tập nghiệm đó đọc ngược ra được duy nhất vị trí các cột chốt và các phần tử ngoài chốt.) Hệ quả cực kỳ quan trọng: vị trí các cột chốt chỉ phụ thuộc vào ma trận ban đầu, không phụ thuộc vào cách khử. Số cột chốt chính là *hạng* của ma trận ở Bài 02-04. Ngược lại, dạng bậc thang (chưa rút gọn) thì *không* duy nhất: nhân một hàng với $2$ vẫn cho ra một dạng bậc thang hợp lệ.

### Chi phí tính toán của khử Gauss

Với hệ $n$ phương trình $n$ ẩn, bước khử cột đầu tiên cần cập nhật $n - 1$ hàng, mỗi hàng khoảng $n$ phần tử, tốn khoảng $n^2$ phép nhân. Cột thứ hai tốn khoảng $(n-1)^2$ phép nhân, cứ thế giảm dần. Tổng số phép nhân (và tương đương số phép cộng) ở pha khử xuôi là:

$$
n^2 + (n-1)^2 + \cdots + 1^2 = \frac{n(n+1)(2n+1)}{6} \approx \frac{n^3}{3},
$$

trong khi pha thế ngược chỉ cần khoảng $n^2/2$ phép tính. Với $n = 1000$, khử Gauss cần khoảng $3{,}3 \times 10^8$ phép nhân (máy tính cá nhân xử lý trong chưa tới một giây). Nếu tăng kích thước $n$ lên gấp đôi, thời gian chạy tăng khoảng $2^3 = 8$ lần.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khử Gauss và thế ngược).** Giải hệ mở đầu $x + y + z = 6$, $2x + 3y + z = 11$, $x - y + 2z = 5$:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right]
\xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 2R_2}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right].
$$

Thế ngược: $-z = -3 \implies z = 3$; tiếp theo $y - z = -1 \implies y = 2$; cuối cùng $x + y + z = 6 \implies x = 1$. Nghiệm là $(1, 2, 3)$. Về hình học, ở mỗi bước, ba mặt phẳng được thay bằng ba mặt phẳng khác vẫn đi qua $(1, 2, 3)$, cho tới khi mặt phẳng cuối $z = 3$ nằm ngang và mặt phẳng thứ hai $y - z = -1$ song song với trục $x$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tiếp tục bằng Gauss–Jordan).** Lấy kết quả dạng bậc thang ở Ví dụ 1. Thực hiện $R_3 \to -R_3$ để hàng ba thành $(0, 0, 1 \mid 3)$, rồi khử ngược từ phải sang trái:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow[R_1 \to R_1 - R_3]{R_2 \to R_2 + R_3}
\left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right].
$$

Cột cuối cùng cho thẳng nghiệm $(1, 2, 3)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phần tử chốt khác 1).** Giải hệ $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$. Dùng phần tử chốt đầu tiên là $2$:

$$
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right]
\xrightarrow[R_3 \to R_3 + R_1]{R_2 \to R_2 + \frac32 R_1}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 2 & 1 & 5 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 4R_2}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right].
$$

Thế ngược: $z = -1$; $\tfrac12 y - \tfrac12 = 1 \implies y = 3$; $2x + 3 + 1 = 8 \implies x = 2$. Nghiệm là $(2, 3, -1)$.
</div>

## 5. Ứng dụng

**Cân bằng phương trình phản ứng hóa học.** Cân bằng phản ứng đốt cháy propan: $a\,\mathrm{C_3H_8} + b\,\mathrm{O_2} \to c\,\mathrm{CO_2} + d\,\mathrm{H_2O}$. Bảo toàn số nguyên tử của từng nguyên tố ở hai vế cho ta một hệ phương trình tuyến tính thuần nhất gồm 3 phương trình và 4 ẩn $(a, b, c, d)$:

$$
\text{C: } 3a - c = 0, \qquad \text{H: } 8a - 2d = 0, \qquad \text{O: } 2b - 2c - d = 0 .
$$

Đưa ma trận hệ số về dạng bậc thang rút gọn với $d$ là biến tự do, ta thu được $a = \tfrac14 d$, $b = \tfrac54 d$, $c = \tfrac34 d$. Chọn $d = 4$ để thu được bộ số nguyên dương nhỏ nhất: $\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$. Các phần mềm hóa học chuyên dụng cân bằng phản ứng phức tạp theo đúng quy trình này.

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Trong các ma trận sau, ma trận nào ở dạng bậc thang (REF), ma trận nào ở dạng bậc thang rút gọn (RREF), và ma trận nào không thuộc cả hai? Chỉ rõ các phần tử chốt.
$$
M_1 = \begin{bmatrix} 1 & 2 & 0 & 5 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \quad
M_2 = \begin{bmatrix} 1 & 0 & 3 \\ 0 & 2 & 4 \\ 0 & 0 & 1 \end{bmatrix}, \quad
M_3 = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 3 \end{bmatrix}.
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $M_1$: Dạng bậc thang rút gọn (RREF), các chốt bằng $1$ nằm ở cột $1$ và cột $3$, mọi phần tử khác trên cột chốt đều bằng $0$.
- $M_2$: Dạng bậc thang (REF) nhưng chưa rút gọn (chốt hàng 2 là $2 \ne 1$, và phía trên chốt cột 3 còn các số $3, 4 \ne 0$).
- $M_3$: Không phải dạng bậc thang (có hàng toàn $0$ nằm phía trên hàng khác $0$).

</details>

**Bài 01-02.** Đưa ma trận mở rộng $\left[\begin{array}{rr|r} 2 & 4 & 10 \\ 1 & -1 & 2 \end{array}\right]$ về dạng bậc thang rồi giải bằng thế ngược.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thực hiện $R_2 \to R_2 - \tfrac12 R_1$ (hoặc đổi chỗ $R_1 \leftrightarrow R_2$ trước để tránh phân số):

$$
\left[\begin{array}{rr|r} 1 & -1 & 2 \\ 2 & 4 & 10 \end{array}\right] \xrightarrow{R_2 \to R_2 - 2R_1} \left[\begin{array}{rr|r} 1 & -1 & 2 \\ 0 & 6 & 6 \end{array}\right].
$$

Thế ngược: $6y = 6 \implies y = 1$, $x - 1 = 2 \implies x = 3$.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Cho ma trận $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 8 \end{bmatrix}$. Tìm hai ma trận dạng bậc thang (REF) *khác nhau* cùng tương đương hàng với $A$, rồi kiểm tra rằng cả hai đều đưa về *cùng một* dạng bậc thang rút gọn (RREF).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Cách 1: $R_2 \to R_2 - 2R_1$ cho REF thứ nhất $U_1 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \end{bmatrix}$.
- Cách 2: Tiếp tục $R_2 \to 3R_2$ cho REF thứ hai $U_2 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 3 & 6 \end{bmatrix}$.
Cả $U_1$ và $U_2$ khi đưa về RREF đều cho duy nhất $\begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{bmatrix}$.

</details>

**Bài 02-02.** Một máy chủ mất $0{,}2\text{ giây}$ để giải một hệ $1000 \times 1000$ bằng khử Gauss. Ước lượng thời gian để giải một hệ $3000 \times 3000$ bằng cùng thuật toán.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì số phép tính xấp xỉ $\tfrac13 n^3$, khi kích thước $n$ tăng gấp $3$ lần thì chi phí tăng khoảng $3^3 = 27$ lần. Thời gian ước lượng khoảng $0{,}2 \times 27 = 5{,}4\text{ giây}$.

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Giải hệ sau bằng thuật toán Gauss–Jordan:
$$
\begin{cases}
x_1 + 2x_2 - x_3 = 3, \\
2x_1 + 5x_2 + x_3 = 10, \\
x_1 + 3x_2 + 2x_3 = 7.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử xuôi:

$$
\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 2 & 5 & 1 & 10 \\ 1 & 3 & 2 & 7 \end{array}\right] \xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 4 \\ 0 & 1 & 3 & 4 \end{array}\right] \xrightarrow{R_3 \to R_3 - R_2} \left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

Khử ngược ($R_1 \to R_1 - 2R_2$):

$$
\left[\begin{array}{rrr|r} 1 & 0 & -7 & -5 \\ 0 & 1 & 3 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

Nghiệm tổng quát: $x_3 = t$, $x_2 = 4 - 3t$, $x_1 = -5 + 7t$ ($t \in \mathbb{R}$).

</details>

**Bài 03-02.** Cân bằng phương trình phản ứng $a\,\mathrm{FeS_2} + b\,\mathrm{O_2} \to c\,\mathrm{Fe_2O_3} + d\,\mathrm{SO_2}$ bằng cách lập hệ phương trình và khử Gauss.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ bảo toàn nguyên tố: Fe: $a = 2c$; S: $2a = d$; O: $2b = 3c + 2d$.
Đặt $c = t$: $a = 2t$, $d = 4t$, $2b = 3t + 8t = 11t \implies b = \tfrac{11}{2}t$. Chọn $t = 2$ được $(a, b, c, d) = (4, 11, 2, 8)$:
$4\,\mathrm{FeS_2} + 11\,\mathrm{O_2} \to 2\,\mathrm{Fe_2O_3} + 8\,\mathrm{SO_2}$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Chứng minh rằng trong pha *thế ngược* cho một hệ $n \times n$ đã có dạng bậc thang (với $n$ phần tử chốt khác $0$ trên đường chéo chính), tổng số phép cộng/trừ và phép nhân/chia cần thực hiện là đúng $n^2$ (hoặc $\approx n^2/2$ phép nhân/chia và $\approx n^2/2$ phép cộng/trừ).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ở hàng cuối (hàng $n$), ta cần $1$ phép chia ($x_n = b_n / u_{nn}$). Ở hàng $n - 1$, ta cần $1$ phép nhân, $1$ phép trừ và $1$ phép chia. Tổng quát ở hàng $i$ ($i = n, n-1, \dots, 1$), đã biết $n - i$ ẩn sau, nên cần $n - i$ phép nhân, $n - i$ phép trừ và $1$ phép chia. Tổng số phép nhân/chia là $\sum_{k=0}^{n-1} (k + 1) = \frac{n(n+1)}{2} \approx \frac{n^2}{2}$, và tổng số phép trừ là $\sum_{k=0}^{n-1} k = \frac{n(n-1)}{2} \approx \frac{n^2}{2}$.

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Viết một hàm Python `gauss_solve_count(A, b)` tự cài đặt khử Gauss và thế ngược trên mảng NumPy, đồng thời đếm chính xác tổng số phép nhân/chia thực tế mà hàm thực hiện cho kích thước $n \in \{10, 50, 100, 200\}$. Vẽ đồ thị log-log giữa thời gian chạy (hoặc số phép tính) theo $n$ để kiểm chứng độ dốc xấp xỉ $3$ (tức $O(n^3)$).

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Giải bằng Gauss–Jordan: $x - 2y + z = 0$, $2y - 8z = 8$, $5x - 5z = 10$.

<details>
<summary>Đáp án</summary>

$(x, y, z) = (1, 0, -1)$.

</details>

**Bài tập 2 (cơ bản).** Ma trận nào có dạng bậc thang, dạng bậc thang rút gọn? $\begin{bmatrix} 1 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 3 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Ma trận đầu có dạng bậc thang nhưng chưa rút gọn (số 2 nằm trên chốt ở cột 3). Ma trận thứ hai không có dạng bậc thang. Ma trận thứ ba có dạng bậc thang rút gọn.

</details>

**Bài tập 3 (vận dụng).** Cân bằng phương trình $a\,\mathrm{Al} + b\,\mathrm{O_2} \to c\,\mathrm{Al_2O_3}$.

<details>
<summary>Đáp án</summary>

Al: $a = 2c$; O: $2b = 3c$. Với $c = 2$: $a = 4$, $b = 3$, tức $4\,\mathrm{Al} + 3\,\mathrm{O_2} \to 2\,\mathrm{Al_2O_3}$.

</details>

**Bài tập 4 (vận dụng).** Đếm chính xác số phép nhân và chia trong bước khử (chưa kể thế ngược) cho ma trận mở rộng $3 \times 4$ tổng quát, nếu không bỏ qua phép nào.

<details>
<summary>Đáp án</summary>

Cột 1: 2 hàng, mỗi hàng 1 phép chia để tìm hệ số và 3 phép nhân: 8. Cột 2: 1 hàng, 1 phép chia và 2 phép nhân: 3. Tổng 11.

</details>

**Bài tập 5 (nâng cao / lập trình).** Viết hàm Python `rref(M)` dùng `fractions.Fraction` để đưa một ma trận về dạng bậc thang rút gọn. Kiểm tra với Ví dụ 1 và so với `sympy.Matrix(...).rref()`.

<details>
<summary>Đáp án</summary>

Hàm duyệt từng cột, tìm hàng chốt từ dòng hiện tại trở xuống, đổi chỗ, chia hàng cho chốt, rồi khử cột đó ở *mọi* hàng khác. Với Ví dụ 1 phải được ma trận có cột cuối $(1, 2, 3)$ và các cột chốt $(0, 1, 2)$, khớp với SymPy.

</details>

### Bài tập rèn luyện thêm: Khử Gauss & Gauss–Jordan (10 bài)

1. Giải hệ $\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases}$ bằng khử Gauss.
2. Giải hệ $\begin{cases} x + 2y - z = 1 \\ 2x + 4y - 2z = 3 \end{cases}$.
3. Tìm nghiệm tổng quát của $\begin{cases} x_1 + 2x_2 - x_3 + x_4 = 2 \\ 2x_1 + 4x_2 - x_3 + 3x_4 = 5 \end{cases}$.
4. Tìm điều kiện giữa $b_1, b_2, b_3$ để $\begin{cases} x + 2y = b_1 \\ 2x + 4y = b_2 \\ 3x + 6y = b_3 \end{cases}$ có nghiệm.
5. Giải hệ thuần nhất $\begin{cases} x - 2y + 3z = 0 \\ 2x - 4y + 6z = 0 \end{cases}$.
6. Tìm $k$ để hệ $\begin{cases} x + ky = 1 \\ kx + y = 1 \end{cases}$ vô nghiệm.
7. Tìm $k$ để hệ ở bài 6 có vô số nghiệm.
8. Cho dòng điện tại hai nút thỏa $\begin{cases} I_1 - I_2 - I_3 = 0 \\ 2I_1 + 4I_2 = 10 \\ 4I_2 - 3I_3 = 0 \end{cases}$. Giải tìm $I_1, I_2, I_3$.
9. Đếm số biến trụ (pivot) và biến tự do của ma trận $\begin{pmatrix} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & -1 & 4 \\ 0 & 0 & 0 & 0 & 0 \end{pmatrix}$.
10. Chứng minh nếu ma trận mở rộng $[A \mid b]$ có cột chốt nằm ở cột cuối $b$, thì hệ vô nghiệm.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $(1, 2, 3)$.
2. Vô nghiệm (hàng 2 cho $0 = 1$).
3. $(1 - 2x_2 - 2x_4, x_2, -1 + x_4, x_4)^T$.
4. $b_2 = 2b_1$ và $b_3 = 3b_1$.
5. $y(2, 1, 0)^T + z(-3, 0, 1)^T$.
6. $k = -1$.
7. $k = 1$.
8. $I_3 = \tfrac{4}{3}I_2$, $I_1 = \tfrac{7}{3}I_2 \implies \tfrac{14}{3}I_2 + 4I_2 = 10 \implies I_2 = \tfrac{30}{26} = \tfrac{15}{13}$, $I_3 = \tfrac{20}{13}$, $I_1 = \tfrac{35}{13}$.
9. $2$ biến trụ ($x_1, x_3$), $3$ biến tự do ($x_2, x_4, x_5$).
10. Hàng tương ứng đọc là $0x_1 + \dots + 0x_n = 1$ (mâu thuẫn).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dạng bậc thang (REF): chốt đi xuống từ trái sang phải, dưới chốt toàn 0. Dạng bậc thang rút gọn (RREF): thêm điều kiện chốt bằng 1 và cột chốt chỉ có một số khác 0.
- Khử Gauss đưa mọi ma trận về dạng bậc thang; thế ngược cho nghiệm.
- Gauss–Jordan cho dạng bậc thang rút gọn, duy nhất với mỗi ma trận; vị trí cột chốt không phụ thuộc cách khử.
- Khử Gauss cho hệ $n \times n$ tốn khoảng $n^3/3$ phép nhân (và $n^2/2$ ở pha thế ngược).
</div>
