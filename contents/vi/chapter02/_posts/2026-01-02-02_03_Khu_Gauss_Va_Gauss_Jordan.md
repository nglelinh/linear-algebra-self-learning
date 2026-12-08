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

- nhận biết ma trận dạng bậc thang và dạng bậc thang rút gọn, chỉ ra các phần tử chốt;
- đưa một ma trận về dạng bậc thang bằng khử Gauss, rồi giải hệ bằng thế ngược;
- đưa ma trận về dạng bậc thang rút gọn bằng Gauss–Jordan và đọc nghiệm trực tiếp;
- ước lượng số phép tính của khử Gauss.

</div>

## Ví dụ mở đầu

Giải hệ

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5 .
$$

Ý tưởng: dùng phương trình đầu để loại $x$ khỏi hai phương trình sau, rồi dùng phương trình hai mới để loại $y$ khỏi phương trình ba. Phương trình cuối chỉ còn $z$. Giải $z$, rồi lần ngược lên để có $y$ và $x$. Đây là *khử Gauss*. Bài này viết nó thành một thuật toán chạy được cho mọi hệ.

## Dạng bậc thang

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dạng bậc thang).** Một ma trận có *dạng bậc thang* (theo hàng) nếu:

1. các hàng toàn số 0 (nếu có) nằm dưới cùng;
2. trong mỗi hàng khác 0, phần tử khác 0 đầu tiên tính từ trái (gọi là *phần tử chốt*, hay *pivot*) nằm ở cột lệch sang phải so với phần tử chốt của hàng trên.

Cột chứa phần tử chốt gọi là *cột chốt*.
</div>

Nhìn bằng mắt: các phần tử chốt tạo thành bậc thang đi xuống từ trái sang phải, và mọi số nằm dưới mỗi bậc đều bằng 0.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Dạng bậc thang rút gọn).** Ma trận dạng bậc thang có *dạng bậc thang rút gọn* nếu thêm hai điều kiện:

3. mọi phần tử chốt bằng 1;
4. trong mỗi cột chốt, mọi phần tử khác (cả trên lẫn dưới phần tử chốt) bằng 0.
</div>

Ví dụ, trong các ma trận sau, ma trận đầu có dạng bậc thang, ma trận thứ hai có dạng bậc thang rút gọn:

$$
\begin{bmatrix} 2 & 1 & -1 & 8 \\ 0 & 3 & 5 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix}, \qquad
\begin{bmatrix} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

## Thuật toán khử Gauss

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Mọi ma trận đều tương đương hàng với một ma trận dạng bậc thang.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (chính là thuật toán).** Quy nạp theo số hàng. Nếu ma trận toàn số 0 thì nó đã có dạng bậc thang. Ngược lại:

1. Tìm cột khác 0 đầu tiên từ trái sang. Chọn một hàng có phần tử khác 0 ở cột này và đổi hàng đó lên đầu. Phần tử này là phần tử chốt $p$.
2. Với mỗi hàng $i$ bên dưới có phần tử $a$ ở cột chốt, làm $R_i \to R_i - \tfrac{a}{p} R_1$. Sau bước này mọi phần tử dưới $p$ bằng 0.
3. Bỏ hàng đầu ra, áp dụng giả thiết quy nạp cho ma trận con gồm các hàng còn lại. Các phép biến đổi trên ma trận con không đụng tới hàng đầu và không làm hỏng các số 0 đã tạo ở cột chốt, vì các hàng con đều có số 0 ở đó.

Ghép hàng đầu với ma trận con dạng bậc thang, ta được ma trận dạng bậc thang: phần tử chốt của các hàng con nằm ở cột lệch phải so với $p$.
</div>

Sau khi có dạng bậc thang, ta giải từ phương trình cuối lên, gọi là *thế ngược*.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hệ mở đầu:

$$
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right]
\xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 2R_2}
\left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right].
$$

Thế ngược: $-z = -3$ nên $z = 3$; $y - z = -1$ nên $y = 2$; $x + y + z = 6$ nên $x = 1$. Nghiệm $(1, 2, 3)$.

Hình học: ở mỗi bước, ba mặt phẳng được thay bằng ba mặt phẳng khác vẫn đi qua điểm $(1, 2, 3)$. Mặt phẳng cuối $z = 3$ nằm ngang, mặt phẳng thứ hai $y - z = -1$ song song với trục $x$.
</div>

## Gauss–Jordan

*Gauss–Jordan* đi tiếp từ dạng bậc thang: chia mỗi hàng cho phần tử chốt của nó để chốt bằng 1, rồi khử các phần tử *phía trên* mỗi phần tử chốt, làm từ phải sang trái. Kết quả là dạng bậc thang rút gọn, từ đó đọc ngay nghiệm mà không cần thế ngược.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tiếp tục Ví dụ 1. Làm $R_3 \to -R_3$ được hàng ba $(0, 0, 1 \mid 3)$. Rồi

$$
\xrightarrow[R_1 \to R_1 - R_3]{R_2 \to R_2 + R_3}
\left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right].
$$

Cột cuối là nghiệm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (phần tử chốt không bằng 1).** Hệ $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$. Khử với chốt $2$:

$$
\xrightarrow[R_3 \to R_3 + R_1]{R_2 \to R_2 + \frac32 R_1}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 2 & 1 & 5 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 4R_2}
\left[\begin{array}{rrr|r} 2 & 1 & -1 & 8 \\ 0 & \tfrac12 & \tfrac12 & 1 \\ 0 & 0 & -1 & 1 \end{array}\right].
$$

Thế ngược: $z = -1$; $\tfrac12 y - \tfrac12 = 1$ nên $y = 3$; $2x + 3 + 1 = 8$ nên $x = 2$. Nghiệm $(2, 3, -1)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính duy nhất của dạng bậc thang rút gọn).** Mỗi ma trận tương đương hàng với đúng một ma trận dạng bậc thang rút gọn.
</div>

Ta công nhận định lý này. (Ý chứng minh: hai ma trận rút gọn tương đương hàng thì có cùng tập nghiệm của hệ thuần nhất; từ tập nghiệm đó đọc ngược ra được vị trí chốt và các phần tử ngoài chốt.) Hệ quả quan trọng: vị trí các cột chốt chỉ phụ thuộc ma trận ban đầu, không phụ thuộc cách khử. Số cột chốt sẽ là *hạng* ở Bài 2.4. Riêng dạng bậc thang (chưa rút gọn) thì không duy nhất: nhân một hàng với 2 vẫn được dạng bậc thang.

## Số phép tính

Với hệ $n \times n$, bước khử ở cột đầu cần sửa $n - 1$ hàng, mỗi hàng khoảng $n$ phần tử: khoảng $n^2$ phép nhân. Cột thứ hai khoảng $(n-1)^2$, ... Tổng cộng khoảng

$$
n^2 + (n-1)^2 + \cdots + 1^2 \approx \frac{n^3}{3}
$$

phép nhân (và chừng ấy phép cộng), còn thế ngược chỉ cần khoảng $n^2/2$. Với $n = 1000$, khử Gauss cần khoảng $3 \times 10^8$ phép nhân, máy tính cá nhân làm trong chưa tới một giây. Gấp đôi $n$ thì thời gian gấp khoảng 8 lần.

## Ứng dụng: cân bằng phương trình phản ứng

Cân bằng $a\,\mathrm{C_3H_8} + b\,\mathrm{O_2} \to c\,\mathrm{CO_2} + d\,\mathrm{H_2O}$. Đếm từng nguyên tố ở hai vế:

$$
\text{C: } 3a = c, \qquad \text{H: } 8a = 2d, \qquad \text{O: } 2b = 2c + d .
$$

Đây là hệ thuần nhất 3 phương trình, 4 ẩn. Khử Gauss cho dạng rút gọn với $d$ là ẩn tự do: $a = d/4$, $b = 5d/4$, $c = 3d/4$. Chọn $d = 4$ để được số nguyên nhỏ nhất: $\mathrm{C_3H_8} + 5\,\mathrm{O_2} \to 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}$. Phần mềm hoá học cân bằng phương trình đúng theo cách này.

## Minh hoạ

### Video ngắn: Khử Gauss (REF) & Gauss–Jordan (RREF) từng bước trên ma trận 3×3

{% include reel.html src="la-0203-gauss-jordan.mp4" caption="Video dài 3 phút 09 giây: Phân biệt dạng bậc thang REF và rút gọn RREF, hoạt ảnh khử ma trận 3×3 từng bước, so sánh chi phí O(n³), chọn trụ bộ phận và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=u" title="Minh hoạ: khử Gauss và Gauss–Jordan" description="Khử xuôi tới dạng bậc thang, rồi tiếp tục tới dạng bậc thang rút gọn." height="680px" %}

## Bài tập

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

## Bài tập rèn luyện thêm: Khử Gauss & Gauss–Jordan (10 bài)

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
8. $I_1 = 3{,}4\text{ A}, I_2 = 0{,}8\text{ A}$? Kiểm tra: $I_3 = \tfrac{4}{3}I_2$, $I_1 = \tfrac{7}{3}I_2 \implies \tfrac{14}{3}I_2 + 4I_2 = 10 \implies I_2 = \tfrac{30}{26} = \tfrac{15}{13}$, $I_3 = \tfrac{20}{13}$, $I_1 = \tfrac{35}{13}$.
9. $2$ biến trụ ($x_1, x_3$), $3$ biến tự do ($x_2, x_4, x_5$).
10. Hàng tương ứng đọc là $0x_1 + \dots + 0x_n = 1$ (mâu thuẫn).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dạng bậc thang: chốt đi xuống từ trái sang phải, dưới chốt toàn 0. Dạng rút gọn: thêm chốt bằng 1 và cột chốt chỉ có một số khác 0.
- Khử Gauss đưa mọi ma trận về dạng bậc thang; thế ngược cho nghiệm.
- Gauss–Jordan cho dạng bậc thang rút gọn, duy nhất với mỗi ma trận; vị trí cột chốt không phụ thuộc cách khử.
- Khử Gauss cho hệ $n \times n$ tốn khoảng $n^3/3$ phép nhân.
</div>
