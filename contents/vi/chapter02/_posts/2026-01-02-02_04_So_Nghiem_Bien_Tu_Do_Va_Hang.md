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
- vận dụng định lý Kronecker–Capelli để kết luận hệ vô nghiệm, có nghiệm duy nhất hay vô số nghiệm;
- viết nghiệm tổng quát dưới dạng tham số khi hệ có vô số nghiệm;
- biện luận số nghiệm của hệ phương trình có chứa tham số.

</div>

## 1. Bài toán mở đầu

Sau khi thực hiện phép khử Gauss trên hệ $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$, ta thu được dạng bậc thang rút gọn:

$$
\left[\begin{array}{rrr|r} 1 & 0 & -2 & -3 \\ 0 & 1 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{array}\right].
$$

Hàng cuối cùng đọc là $0 = 0$: một đồng nhất thức luôn đúng và không cung cấp thêm ràng buộc nào. Thực chất chỉ còn hai phương trình $x - 2z = -3$ và $y + z = 4$ cho ba ẩn $(x, y, z)$. Ẩn $z$ hoàn toàn tự do: với mọi giá trị tuỳ ý $z = t \in \mathbb{R}$, ta tính ngay được $x = -3 + 2t$ và $y = 4 - t$. Tập nghiệm tạo thành một đường thẳng trong $\mathbb{R}^3$.

**Câu hỏi:** Chỉ bằng cách đếm số phần tử chốt trên dạng bậc thang của $A$ và của $[A \mid b]$, làm thế nào ta biết ngay lập tức một hệ bất kỳ là vô nghiệm, có nghiệm duy nhất, hay có vô số nghiệm phụ thuộc vào bao nhiêu tham số?

## 2. Trực giác và Khám phá

Hãy hình dung mỗi phương trình độc lập như một ràng buộc cắt giảm đi $1$ chiều tự do của không gian nghiệm:

- **Số ràng buộc thực sự (Hạng $\operatorname{rank} A$):** Một ma trận có thể có nhiều hàng, nhưng một số hàng chỉ là hệ quả của các hàng khác (như hàng cuối biến thành $0 = 0$ sau khi khử). Số hàng khác $0$ còn lại ở dạng bậc thang—cũng chính là số phần tử chốt—đo *số ràng buộc độc lập thực sự*.
- **Khi cột vế phải $b$ có chốt ($\operatorname{rank}[A \mid b] > \operatorname{rank} A$):** Điều này chỉ xảy ra khi xuất hiện hàng dạng $(0, \dots, 0 \mid 1)$, tức $0 = 1$. Hệ bị mâu thuẫn và **vô nghiệm**.
- **Khi hệ tương thích ($\operatorname{rank}[A \mid b] = \operatorname{rank} A = r$):** Ta có $r$ biến tương ứng với $r$ cột chốt (*biến chốt*) được xác định duy nhất một khi ta chọn giá trị cho $n - r$ ẩn còn lại (*biến tự do*).
  - Nếu $r = n$: không còn biến tự do nào ($n - r = 0$), mọi ẩn đều bị khóa chặt $\implies$ **nghiệm duy nhất**.
  - Nếu $r < n$: có $n - r \ge 1$ biến tự do tha hồ nhận giá trị tuỳ ý $\implies$ **vô số nghiệm** với đúng $n - r$ tham số.

### Video ngắn: Hạng ma trận (Rank), Biến tự do & Định lý 3 trường hợp số nghiệm

{% include reel.html src="la-0204-rank-solutions.mp4" caption="Video dài 3 phút 04 giây: Định lý Rouché–Capelli, sơ đồ 3 trường hợp 0 / 1 / ∞ nghiệm, ví dụ biểu diễn nghiệm tham số trên RREF 2×4, chứng minh vì sao không có đúng 2 nghiệm và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=inf" title="Minh hoạ: số nghiệm, biến tự do và hạng" description="Chọn ví dụ vô nghiệm, nghiệm duy nhất, vô số nghiệm; xem hạng và nghiệm tổng quát." height="680px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hạng của ma trận).** *Hạng* của ma trận $A$, ký hiệu $\operatorname{rank} A$, là số phần tử chốt (tức số hàng khác $0$) trong một dạng bậc thang của $A$.
</div>

Theo Định lý 2 của Bài 02-03, dạng bậc thang rút gọn là duy nhất nên vị trí các cột chốt không phụ thuộc vào cách khử. Do đó $\operatorname{rank} A$ được xác định hoàn toàn rõ ràng. Vì mỗi hàng và mỗi cột chứa tối đa một phần tử chốt, ta luôn có $\operatorname{rank} A \le \min(m, n)$ với ma trận $A$ cỡ $m \times n$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biến chốt và biến tự do).** Xét hệ có ma trận mở rộng $[A \mid b]$ và một dạng bậc thang của nó. Ẩn $x_j$ tương ứng với một cột chốt của phần hệ số $A$ gọi là *biến chốt* (hay *biến cơ sở*). Các ẩn còn lại (không ứng với cột chốt nào của $A$) gọi là *biến tự do*.
</div>

Ở bài toán mở đầu, cột $1$ và cột $2$ là cột chốt nên $x, y$ là biến chốt, $z$ là biến tự do, và $\operatorname{rank} A = 2$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Kronecker–Capelli / Rouché–Capelli).** Cho hệ $m$ phương trình tuyến tính $n$ ẩn với ma trận mở rộng $[A \mid b]$ ($A$ cỡ $m \times n$).

1. Hệ có nghiệm (tương thích) khi và chỉ khi $\operatorname{rank} A = \operatorname{rank}\,[A \mid b]$, tức là cột cuối cùng (cột vế phải $b$) của dạng bậc thang không chứa phần tử chốt.
2. Khi hệ có nghiệm:
   - nếu $\operatorname{rank} A = n$ thì hệ có nghiệm duy nhất;
   - nếu $\operatorname{rank} A < n$ thì hệ có vô số nghiệm, và nghiệm tổng quát phụ thuộc vào đúng $n - \operatorname{rank} A$ tham số tự do.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Bài 02-02, ta có thể thay hệ ban đầu bằng hệ tương ứng với dạng bậc thang rút gọn của $[A \mid b]$ mà không đổi tập nghiệm.

*Phần 1.* Nếu cột cuối $b$ có phần tử chốt, hàng chứa chốt đó có dạng $(0, \dots, 0 \mid 1)$, ứng với phương trình vô lý $0 = 1$, nên hệ vô nghiệm; lúc này $\operatorname{rank}[A \mid b] = \operatorname{rank} A + 1$. Ngược lại, nếu cột cuối không có chốt thì mọi chốt của $[A \mid b]$ đều nằm ở phần $A$, tức $\operatorname{rank}[A \mid b] = \operatorname{rank} A$. Gán cho mỗi biến tự do một giá trị tuỳ ý; khi đó mỗi hàng khác $0$ của dạng rút gọn có dạng "biến chốt $+$ (tổ hợp các biến tự do) $=$ hằng số", từ đó giải được duy nhất từng biến chốt. Vậy tồn tại ít nhất một nghiệm.

*Phần 2.* Cũng từ dạng bậc thang rút gọn: mọi nghiệm của hệ đều thu được bằng cách gán giá trị cho các biến tự do rồi giải các biến chốt, và hai bộ giá trị khác nhau của các biến tự do cho hai nghiệm khác nhau. Số biến tự do là $n - \operatorname{rank} A$. Nếu số này bằng $0$ (tức $\operatorname{rank} A = n$) thì chỉ có đúng một nghiệm; nếu $n - \operatorname{rank} A \ge 1$ thì có vô số nghiệm với đúng $n - \operatorname{rank} A$ tham số.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Hệ thiếu phương trình).** Một hệ phương trình tuyến tính có ít phương trình hơn số ẩn ($m < n$) thì hoặc vô nghiệm, hoặc có vô số nghiệm (không bao giờ có nghiệm duy nhất).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $\operatorname{rank} A \le m < n$, nếu hệ có nghiệm thì số biến tự do là $n - \operatorname{rank} A \ge n - m \ge 1$, nên hệ có vô số nghiệm.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính hạng ma trận $4 \times 5$).** Ma trận

$$
B = \begin{bmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & 0 & 2 & 6 \\ 1 & 2 & 1 & -1 & 5 \\ 3 & 6 & -1 & 5 & 7 \end{bmatrix}
$$

có dạng bậc thang rút gọn là

$$
\begin{bmatrix} 1 & 2 & 0 & 1 & 3 \\ 0 & 0 & 1 & -2 & 2 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Có đúng hai phần tử chốt (ở cột 1 và cột 3), nên $\operatorname{rank} B = 2$. Bốn hàng của $B$ thực chất chỉ chứa hai điều kiện độc lập: chẳng hạn hàng 4 chính là tổng của hàng 1 và hàng 2.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biện luận số nghiệm theo tham số).** Biện luận số nghiệm của hệ theo tham số $m$:

$$
x + y + z = 1, \qquad x + 2y + m z = 2, \qquad 2x + 3y + 4z = m + 1 .
$$

Thực hiện $R_2 \to R_2 - R_1$, $R_3 \to R_3 - 2R_1$, rồi $R_3 \to R_3 - R_2$:

$$
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 0 & 1 & m - 1 & 1 \\ 0 & 0 & 3 - m & m - 2 \end{array}\right].
$$

- **Nếu $m \ne 3$:** Phần hệ số có ba chốt, $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 3 = n$, nên hệ có **nghiệm duy nhất** với $z = \dfrac{m - 2}{3 - m}$. Chẳng hạn $m = 2$ cho $(x, y, z) = (0, 1, 0)$.
- **Nếu $m = 3$:** Hàng cuối trở thành $(0, 0, 0 \mid 1)$, tương ứng $0 = 1$. Lúc này $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$, nên hệ **vô nghiệm**.

Về hình học, khi $m = 3$, ba mặt phẳng đôi một cắt nhau theo ba đường thẳng song song, tạo thành ba mặt bên của một lăng trụ tam giác và không có điểm chung nào.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Viết nghiệm tham số).** Quay lại bài toán mở đầu: $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 2 < 3$, nên hệ có vô số nghiệm với $3 - 2 = 1$ tham số ($z = t$):

$$
(x, y, z) = (-3 + 2t,\, 4 - t,\, t) = (-3, 4, 0) + t\,(2, -1, 1), \qquad t \in \mathbb{R}.
$$

Đây chính là phương trình tham số của một đường thẳng trong $\mathbb{R}^3$ (Bài 01-03): giao tuyến chung của ba mặt phẳng.
</div>

## 5. Ứng dụng

**Điều khiển lưu lượng giao thông.** Một vòng xoay có ba nút giao $A, B, C$. Lưu lượng xe đi vào nút $A$ là 300 xe/giờ, đi ra khỏi nút $B$ là 100 xe/giờ, và đi ra khỏi nút $C$ là 200 xe/giờ. Gọi $x_1$ là lưu lượng trên đoạn $A \to B$, $x_2$ trên đoạn $B \to C$, và $x_3$ trên đoạn $A \to C$. Nguyên lý bảo toàn lưu lượng tại mỗi nút (tổng xe vào bằng tổng xe ra) cho hệ:

$$
A:\ x_1 + x_3 = 300, \qquad B:\ x_1 = x_2 + 100, \qquad C:\ x_2 + x_3 = 200 .
$$

Ma trận hệ số có hạng bằng $2$ (phương trình tại $C$ là hệ quả của hai phương trình tại $A$ và $B$), nên hệ có $3 - 2 = 1$ biến tự do: chọn $x_3 = t$ thì $x_1 = 300 - t$ và $x_2 = 200 - t$. Kỹ sư giao thông có thể chủ động chọn $t$—chẳng hạn đóng hẳn làn $A \to C$ để bảo trì ($t = 0$)—và biết ngay hai đoạn còn lại phải tải 300 và 200 xe/giờ. Điều kiện thực tế $x_i \ge 0$ cho thêm miền giới hạn $0 \le t \le 200$.

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Cho ma trận dạng bậc thang $U = \begin{bmatrix} 2 & -1 & 4 & 0 & 3 \\ 0 & 0 & 5 & 1 & -2 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix}$. Hãy xác định $\operatorname{rank} U$, các cột chốt, các biến chốt và các biến tự do nếu $U$ là ma trận hệ số của một hệ thuần nhất $[U \mid 0]$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Có $2$ hàng khác $0$, các chốt nằm ở cột $1$ (giá trị $2$) và cột $3$ (giá trị $5$). Vậy $\operatorname{rank} U = 2$.
- Biến chốt: $x_1, x_3$; biến tự do: $x_2, x_4, x_5$.

</details>

**Bài 01-02.** Một hệ gồm $6$ phương trình và $4$ ẩn có nghiệm, với ma trận hệ số hạng $4$. Hệ có bao nhiêu biến tự do và có bao nhiêu nghiệm?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Số biến tự do là $n - r = 4 - 4 = 0$. Vì hệ có nghiệm và không có biến tự do nào, hệ có **đúng một nghiệm (duy nhất)**.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Cho hệ $3$ phương trình $3$ ẩn có ma trận hệ số $A$ thoả $\operatorname{rank} A = 2$. Liệu hệ có thể có nghiệm duy nhất với một vế phải $b$ nào đó không? Hệ có thể vô nghiệm không? Giải thích.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Không bao giờ có nghiệm duy nhất: nếu hệ có nghiệm thì số biến tự do là $n - \operatorname{rank} A = 3 - 2 = 1 \ge 1$, nên chắc chắn có vô số nghiệm.
- Hệ hoàn toàn có thể vô nghiệm: vì $\operatorname{rank} A = 2 < 3$, dạng bậc thang của $A$ có một hàng toàn $0$; nếu phần tử tương ứng ở cột $b$ khác $0$ sau khi khử thì $\operatorname{rank}[A \mid b] = 3 > 2$, dẫn đến vô nghiệm.

</details>

**Bài 02-02.** Giải thích vì sao một ma trận kích thước $3 \times 5$ không thể có hạng bằng $4$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Mỗi hàng chứa tối đa một phần tử chốt. Vì ma trận chỉ có $3$ hàng nên số phần tử chốt tối đa là $3$, tức $\operatorname{rank} A \le \min(3, 5) = 3 < 4$.

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Biện luận số nghiệm theo tham số $k$ cho hệ:
$$
\begin{cases}
x + 2y + z = 2, \\
2x + 5y + 3z = 5, \\
x + 3y + kz = k.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ma trận mở rộng

$$
\left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 2 & 5 & 3 & 5 \\ 1 & 3 & k & k \end{array}\right] \xrightarrow[R_3 \to R_3 - R_1]{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & k-1 & k-2 \end{array}\right] \xrightarrow{R_3 \to R_3 - R_2} \left[\begin{array}{rrr|r} 1 & 2 & 1 & 2 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & k-2 & k-3 \end{array}\right].
$$

- Nếu $k \ne 2$: $\operatorname{rank} A = \operatorname{rank}[A \mid b] = 3$, hệ có **nghiệm duy nhất**.
- Nếu $k = 2$: hàng 3 thành $(0, 0, 0 \mid -1)$, nên $\operatorname{rank} A = 2 < 3 = \operatorname{rank}[A \mid b]$, hệ **vô nghiệm**.

</details>

**Bài 03-02.** Tìm tất cả các giá trị của $b_1, b_2, b_3$ sao cho hệ sau tương thích, và viết nghiệm tổng quát khi điều kiện đó thoả mãn:
$$
\begin{cases}
x_1 - 2x_2 + x_3 = b_1, \\
2x_1 - 4x_2 + 2x_3 = b_2, \\
-x_1 + 2x_2 - x_3 = b_3.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 + R_1$ cho

$$
\left[\begin{array}{rrr|r} 1 & -2 & 1 & b_1 \\ 0 & 0 & 0 & b_2 - 2b_1 \\ 0 & 0 & 0 & b_3 + b_1 \end{array}\right].
$$

- Điều kiện có nghiệm: $b_2 = 2b_1$ và $b_3 = -b_1$.
- Khi đó $\operatorname{rank} A = 1$, có $2$ biến tự do $x_2 = s$, $x_3 = t$, nghiệm tổng quát là $(b_1 + 2s - t,\, s,\, t)$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Cho $A$ là một ma trận cỡ $m \times n$ có $\operatorname{rank} A = m$. Chứng minh rằng hệ $[A \mid b]$ **luôn có nghiệm** với mọi vector vế phải $b \in \mathbb{R}^m$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì $\operatorname{rank} A = m$, ma trận $[A \mid b]$ có $m$ hàng nên $\operatorname{rank}[A \mid b] \le m$. Mặt khác, mọi phần tử chốt của $A$ vẫn là phần tử chốt của $[A \mid b]$ (hoặc nói cách khác $\operatorname{rank}[A \mid b] \ge \operatorname{rank} A = m$). Suy ra $\operatorname{rank}[A \mid b] = m = \operatorname{rank} A$ với mọi $b \in \mathbb{R}^m$. Theo Định lý 1 (Kronecker–Capelli), hệ luôn có nghiệm với mọi $b$.

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Trong Python, tạo một ma trận ngẫu nhiên $A$ cỡ $5 \times 3$ (hoặc một ma trận cỡ $4 \times 5$ có hạng $2$ bằng cách ghép các hàng là tổ hợp tuyến tính của 2 hàng đầu) và dùng `numpy.linalg.matrix_rank(A)` cùng `sympy.Matrix(A).rref()` để kiểm tra xem số phần tử chốt trong RREF có khớp đúng với `matrix_rank` hay không. Sau đó thử tạo một hệ có sai số rất nhỏ $10^{-15}$ ở hàng phụ thuộc và quan sát `matrix_rank` thay đổi thế nào khi chỉnh tham số ngưỡng `tol`.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tìm hạng của $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Hạng 2 bằng hai lần hàng 1; hàng 1 và hàng 3 không tỷ lệ. Hạng bằng 2.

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

Khử $R_2 \to R_2 - 2R_1$ trên ma trận mở rộng cho

$$
\left[\begin{array}{cc|c} 1 & 1 & 1 \\ 0 & a - 2 & b - 2 \end{array}\right].
$$

- Nếu $a \ne 2$: có $2$ chốt ở phần hệ số, hệ có **nghiệm duy nhất**.
- Nếu $a = 2$ và $b \ne 2$: hàng $2$ là $[0\ 0 \mid b - 2]$ với $b - 2 \ne 0$, hệ **vô nghiệm**.
- Nếu $a = 2$ và $b = 2$: hạng $1 < 2$, hệ có **vô số nghiệm** ($1$ biến tự do).

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng $\operatorname{rank}(A) \le \min(m, n)$ với mọi ma trận $A$ cỡ $m \times n$. Khi $m < n$, hệ thuần nhất $[A \mid 0]$ có thể chỉ có nghiệm tầm thường $x = 0$ được không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Mỗi hàng chứa tối đa một phần tử chốt, nên $r \le m$; mỗi cột cũng chứa tối đa một phần tử chốt, nên $r \le n$. Vậy $r \le \min(m, n)$. Khi $m < n$, ta có $r \le m < n$, suy ra số biến tự do $n - r \ge 1$. Do đó hệ $[A \mid 0]$ luôn có vô số nghiệm (không thể chỉ có $x = 0$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hạng $\operatorname{rank} A$ là số phần tử chốt; biến chốt ứng với cột chốt của $A$, các ẩn còn lại là biến tự do.
- Hệ $[A \mid b]$ có nghiệm khi và chỉ khi $\operatorname{rank} A = \operatorname{rank}[A \mid b]$.
- Khi có nghiệm: duy nhất nếu $\operatorname{rank} A = n$; vô số nếu $\operatorname{rank} A < n$, với đúng $n - \operatorname{rank} A$ tham số tự do.
- Hệ có ít phương trình hơn ẩn ($m < n$) không bao giờ có nghiệm duy nhất.
</div>
