---
layout: post
title: "Số nghiệm, biến tự do và hạng"
chapter: '02'
order: 4
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Từ dạng bậc thang đọc ra hạng, biến chốt, biến tự do, và kết luận hệ vô nghiệm, có nghiệm duy nhất hay vô số nghiệm."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- xác định hạng của một ma trận, các biến chốt và các biến tự do từ dạng bậc thang;
- dùng định lý Kronecker–Capelli để kết luận hệ vô nghiệm, có nghiệm duy nhất hay vô số nghiệm;
- viết nghiệm tổng quát bằng tham số khi hệ có vô số nghiệm;
- biện luận số nghiệm của hệ có tham số.

</div>

## Ví dụ mở đầu

Khử Gauss hệ $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ cho dạng bậc thang rút gọn

$$
\left[\begin{array}{rrr|r} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

Hàng cuối là $0 = 0$: luôn đúng, không cho thêm thông tin. Chỉ còn hai phương trình $x - 2z = -3$ và $y + z = 4$ cho ba ẩn. Ẩn $z$ không bị ràng buộc: chọn $z = t$ tuỳ ý thì $x = -3 + 2t$, $y = 4 - t$. Hệ có vô số nghiệm, nằm trên một đường thẳng trong $\mathbb{R}^3$. Bài này biến quan sát đó thành quy tắc tổng quát.

## Hạng, biến chốt và biến tự do

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hạng).** *Hạng* của ma trận $A$, ký hiệu $\operatorname{rank} A$, là số phần tử chốt trong một dạng bậc thang của $A$.
</div>

Theo Định lý 2 của Bài 2.3, vị trí các cột chốt không phụ thuộc cách khử, nên hạng được xác định rõ. Hạng không vượt quá số hàng và không vượt quá số cột, vì mỗi hàng và mỗi cột có nhiều nhất một phần tử chốt.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biến chốt, biến tự do).** Xét hệ có ma trận mở rộng $[A \mid b]$ và một dạng bậc thang của nó. Ẩn $x_j$ ứng với một cột chốt của $A$ gọi là *biến chốt* (biến cơ sở). Các ẩn còn lại gọi là *biến tự do*.
</div>

Ở ví dụ mở đầu, cột 1 và 2 là cột chốt nên $x, y$ là biến chốt; $z$ là biến tự do. Hạng của $A$ là 2.

## Định lý về số nghiệm

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Kronecker–Capelli).** Cho hệ $m$ phương trình, $n$ ẩn với ma trận mở rộng $[A \mid b]$ ($A$ cỡ $m \times n$).

1. Hệ có nghiệm khi và chỉ khi $\operatorname{rank} A = \operatorname{rank}\,[A \mid b]$, tức là cột cuối của dạng bậc thang không chứa phần tử chốt.
2. Khi hệ có nghiệm: nếu $\operatorname{rank} A = n$ thì nghiệm duy nhất; nếu $\operatorname{rank} A < n$ thì có vô số nghiệm, và nghiệm tổng quát có đúng $n - \operatorname{rank} A$ tham số.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Bài 2.2, ta có thể thay hệ bằng hệ ứng với dạng bậc thang rút gọn của $[A \mid b]$.

*Phần 1.* Nếu cột cuối có phần tử chốt, hàng chứa nó có dạng $(0, \dots, 0 \mid 1)$, tức phương trình $0 = 1$, nên hệ vô nghiệm. Khi đó $\operatorname{rank}[A \mid b] = \operatorname{rank} A + 1$. Nếu cột cuối không có chốt, hai hạng bằng nhau. Gán cho mỗi biến tự do một giá trị tuỳ ý; mỗi hàng khác 0 có dạng "biến chốt $+$ (tổ hợp các biến tự do) $=$ số", nên tính được biến chốt. Đó là một nghiệm.

*Phần 2.* Cũng từ dạng rút gọn: mọi nghiệm có được đúng theo cách vừa nêu, và các giá trị khác nhau của biến tự do cho các nghiệm khác nhau. Số biến tự do là $n - \operatorname{rank} A$. Nếu số này bằng 0 thì có đúng một nghiệm; nếu dương thì có vô số nghiệm.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1.** Hệ có ít phương trình hơn ẩn ($m < n$) thì hoặc vô nghiệm, hoặc có vô số nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\operatorname{rank} A \le m < n$, nên nếu có nghiệm thì có ít nhất một biến tự do.
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (hạng của ma trận $4 \times 5$).** Ma trận

$$
B = \begin{bmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & 0 & 2 & 6 \\ 1 & 2 & 1 & -1 & 5 \\ 3 & 6 & -1 & 5 & 7 \end{bmatrix}
$$

có dạng bậc thang rút gọn

$$
\begin{bmatrix} 1 & 2 & 0 & 1 & 3 \\ 0 & 0 & 1 & -2 & 2 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Có hai chốt (cột 1 và cột 3), nên $\operatorname{rank} B = 2$. Bốn hàng của $B$ chỉ "chứa" hai phương trình độc lập: chẳng hạn hàng 4 bằng hàng 1 cộng hàng 2.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (biện luận theo tham số).** Biện luận số nghiệm của hệ

$$
x + y + z = 1, \qquad x + 2y + m z = 2, \qquad 2x + 3y + 4z = m + 1 .
$$

Làm $R_2 \to R_2 - R_1$, $R_3 \to R_3 - 2R_1$, rồi $R_3 \to R_3 - R_2$:

$$
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 0 & 1 & m - 1 & 1 \\ 0 & 0 & 3 - m & m - 2 \end{array}\right].
$$

- Nếu $m \ne 3$: ba chốt, $\operatorname{rank} A = 3 = n$, nghiệm duy nhất với $z = \dfrac{m - 2}{3 - m}$. Ví dụ $m = 2$ cho $(x, y, z) = (0, 1, 0)$.
- Nếu $m = 3$: hàng cuối là $(0, 0, 0 \mid 1)$, tức $0 = 1$. Hệ vô nghiệm: $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$.

Hình học: khi $m = 3$, ba mặt phẳng đôi một cắt nhau theo ba đường thẳng song song, như ba mặt của một lăng trụ tam giác, và không có điểm chung.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Hệ mở đầu: $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 2 < 3$, nên vô số nghiệm với $3 - 2 = 1$ tham số:

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1).
$$

Đây là phương trình tham số của một đường thẳng (Bài 1.3): giao tuyến chung của ba mặt phẳng.
</div>

## Ứng dụng: điều khiển giao thông

Một vòng xoay có ba nút $A, B, C$. Xe vào nút $A$ 300 xe/giờ, ra khỏi nút $B$ 100 xe/giờ, ra khỏi nút $C$ 200 xe/giờ. Gọi $x_1$ là lưu lượng $A \to B$, $x_2$ là $B \to C$, $x_3$ là $A \to C$. Bảo toàn lưu lượng ở mỗi nút (vào bằng ra):

$$
A:\ x_1 + x_3 = 300, \qquad B:\ x_1 = x_2 + 100, \qquad C:\ x_2 + x_3 = 200 .
$$

Hạng của ma trận hệ số là 2 (phương trình $C$ là hệ quả của hai phương trình kia), nên có một biến tự do: $x_3 = t$, $x_1 = 300 - t$, $x_2 = 200 - t$. Kỹ sư giao thông có thể chọn $t$, ví dụ đóng đoạn $A \to C$ để sửa đường ($t = 0$), và biết ngay hai đoạn còn lại phải chịu 300 và 200 xe/giờ. Điều kiện $x_i \ge 0$ cho thêm $0 \le t \le 200$.

## Minh hoạ

### Video ngắn: Hạng ma trận (Rank), Biến tự do & Định lý 3 trường hợp số nghiệm

{% include reel.html src="la-0204-rank-solutions.mp4" caption="Video dài 3 phút 04 giây: Định lý Rouché–Capelli, sơ đồ 3 trường hợp 0 / 1 / ∞ nghiệm, ví dụ biểu diễn nghiệm tham số trên RREF 2×4, chứng minh vì sao không có đúng 2 nghiệm và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=inf" title="Minh hoạ: số nghiệm, biến tự do và hạng" description="Chọn ví dụ vô nghiệm, nghiệm duy nhất, vô số nghiệm; xem hạng và nghiệm tổng quát." height="680px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Tìm hạng của $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Hàng 2 bằng hai lần hàng 1; hàng 1 và hàng 3 không tỉ lệ. Hạng bằng 2.

</details>

**Bài tập 2 (cơ bản).** Một hệ 5 phương trình, 7 ẩn có nghiệm và ma trận hệ số có hạng 4. Nghiệm tổng quát có mấy tham số?

<details>
<summary>Đáp án</summary>

$7 - 4 = 3$ tham số.

</details>

**Bài tập 3 (vận dụng).** Biện luận theo $k$: $x + y + z = 1$, $x + 2y + 3z = 2$, $2x + 3y + 4z = k$.

<details>
<summary>Đáp án</summary>

Hàng 3 trừ hàng 1 và hàng 2 cho $0 = k - 3$. Nếu $k \ne 3$: vô nghiệm. Nếu $k = 3$: vô số nghiệm $(x, y, z) = (t, 1 - 2t, t)$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh: hệ $n$ phương trình, $n$ ẩn có nghiệm duy nhất với *một* vế phải $b$ thì có nghiệm duy nhất với *mọi* vế phải.

<details>
<summary>Đáp án</summary>

Nghiệm duy nhất kéo theo $\operatorname{rank} A = n$, tức mỗi hàng có một chốt. Khi đó cột cuối của $[A \mid b']$ không thể có chốt với bất kỳ $b'$ nào, và vẫn không có biến tự do.

</details>

**Bài tập 5 (nâng cao / lập trình).** Dùng `sympy.Matrix(...).rref()` để biện luận Ví dụ 2 với $m$ là ký hiệu. Vì sao SymPy có thể trả lời sai cho giá trị đặc biệt $m = 3$ nếu ta không cẩn thận?

<details>
<summary>Đáp án</summary>

Khi khử, SymPy có thể chia cho $3 - m$ mà không xét riêng trường hợp $3 - m = 0$, nên kết quả chỉ đúng với $m$ "tổng quát". Phải tự tách trường hợp: thay $m = 3$ vào rồi khử lại.

</details>

**Bài tập 6 (cơ bản).** Ma trận mở rộng của một hệ phương trình đã được đưa về dạng bậc thang rút gọn:
$$\left[\begin{array}{cccc|c} 1 & 0 & 2 & 0 & 3 \\ 0 & 1 & -1 & 0 & 4 \\ 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right].$$
Xác định hạng của ma trận hệ số, các biến chốt, các biến tự do, và viết nghiệm tổng quát.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Hạng $r = 3$; biến chốt là $x_1, x_2, x_4$; biến tự do là $x_3 = t \in \mathbb{R}$.
- Nghiệm tổng quát: $x_1 = 3 - 2t$, $x_2 = 4 + t$, $x_3 = t$, $x_4 = -2$.

</details>

**Bài tập 7 (cơ bản).** Một hệ gồm $4$ phương trình và $3$ ẩn có ma trận hệ số hạng $3$. Hỏi hệ có bao nhiêu biến tự do? Hệ luôn có nghiệm với mọi vế phải $b \in \mathbb{R}^4$ không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Số biến tự do là $n - r = 3 - 3 = 0$. Nếu hệ có nghiệm thì nghiệm là duy nhất. Tuy nhiên, vì số phương trình ($4$) lớn hơn hạng ($3$), luôn có một hàng toàn $0$ ở ma trận hệ số; nếu phần tử tương ứng ở cột vế phải khác $0$ thì hệ **vô nghiệm**. Vậy không phải mọi $b \in \mathbb{R}^4$ hệ đều có nghiệm.

</details>

**Bài tập 8 (vận dụng).** Tìm tất cả các giá trị của $a$ để ma trận $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & a \\ 3 & 6 & 3 \end{bmatrix}$ có hạng bằng $1$, và khi nào hạng bằng $2$?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử hàng: $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - 3R_1$ cho:
$$\begin{bmatrix} 1 & 2 & 1 \\ 0 & 0 & a - 2 \\ 0 & 0 & 0 \end{bmatrix}.$$
- Nếu $a = 2$: chỉ có $1$ hàng khác $0$, nên $\operatorname{rank}(A) = 1$.
- Nếu $a \ne 2$: có $2$ hàng khác $0$, nên $\operatorname{rank}(A) = 2$.

</details>

**Bài tập 9 (vận dụng).** Một hệ phương trình $3$ phương trình, $5$ ẩn có nghiệm. Số tham số tự do tối thiểu trong nghiệm tổng quát là bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì số hàng là $m = 3$, nên hạng $r \le 3$. Số biến tự do là $n - r = 5 - r \ge 5 - 3 = 2$. Vậy có **ít nhất $2$** tham số tự do.

</details>

**Bài tập 10 (vận dụng).** Biện luận số nghiệm của hệ theo $a, b$:
$$\begin{cases} x + y = 1, \\ 2x + ay = b. \end{cases}$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử $R_2 \to R_2 - 2R_1$ trên ma trận mở rộng cho $\left[\begin{array}{cc|c} 1 & 1 & 1 \\ 0 & a - 2 & b - 2 \end{array}\right]$.
- Nếu $a \ne 2$: có $2$ chốt ở phần hệ số, hệ có **nghiệm duy nhất**.
- Nếu $a = 2$ và $b \ne 2$: hàng $2$ là $[0\ 0 \mid b - 2]$ với $b - 2 \ne 0$, hệ **vô nghiệm**.
- Nếu $a = 2$ và $b = 2$: hạng $1 < 2$, hệ có **vô số nghiệm** ($1$ biến tự do).

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng $\operatorname{rank}(A) \le \min(m, n)$ với mọi ma trận $A$ cỡ $m \times n$. Khi $m < n$, hệ thuần nhất $Ax = 0$ có thể chỉ có nghiệm tầm thường $x = 0$ được không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Mỗi hàng chứa tối đa một phần tử chốt, nên $r \le m$; mỗi cột cũng chứa tối đa một phần tử chốt, nên $r \le n$. Vậy $r \le \min(m, n)$. Khi $m < n$, ta có $r \le m < n$, suy ra số biến tự do $n - r \ge 1$. Do đó $Ax = 0$ luôn có vô số nghiệm (không thể chỉ có $x = 0$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hạng là số phần tử chốt; biến chốt ứng với cột chốt, các ẩn còn lại là biến tự do.
- Có nghiệm khi và chỉ khi $\operatorname{rank} A = \operatorname{rank}[A \mid b]$.
- Khi có nghiệm: duy nhất nếu $\operatorname{rank} A = n$; vô số nếu $\operatorname{rank} A < n$, với $n - \operatorname{rank} A$ tham số.
- Ít phương trình hơn ẩn thì không bao giờ có nghiệm duy nhất.
</div>
