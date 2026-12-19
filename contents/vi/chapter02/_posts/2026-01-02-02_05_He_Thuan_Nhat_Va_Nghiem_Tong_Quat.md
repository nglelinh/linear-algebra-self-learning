---
layout: post
title: "Hệ thuần nhất và nghiệm tổng quát"
chapter: '02'
order: 5
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Tập nghiệm của hệ thuần nhất là span của một số vector; nghiệm tổng quát của một hệ là một nghiệm riêng cộng nghiệm của hệ thuần nhất tương ứng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải hệ thuần nhất $[A \mid 0]$ (mọi vế phải bằng 0) và biểu diễn tập nghiệm $\operatorname{Nul} A$ thành $\operatorname{span}$ của các vector cụ thể;
- viết nghiệm tổng quát của một hệ tương thích $[A \mid b]$ dưới dạng $x_p + x_h$ (nghiệm riêng cộng nghiệm của hệ thuần nhất tương ứng);
- chứng minh hệ thuần nhất có nhiều ẩn hơn phương trình ($m < n$) luôn có nghiệm khác không;
- giải thích cấu trúc hình học của tập nghiệm: một không gian con qua gốc được tịnh tiến đi bởi một vector riêng.

</div>

## 1. Bài toán mở đầu

Ở Bài 02-04, hệ ba phương trình $x + 3y + z = 9$, $x + y - z = 1$, $3x + 11y + 5z = 35$ có nghiệm tổng quát:

$$
(x, y, z) = (-3, 4, 0) + t\,(2, -1, 1), \qquad t \in \mathbb{R}.
$$

Hãy thử thay phần hướng $v = (2, -1, 1)$ vào vế trái của ba phương trình trên: $2 - 3 + 1 = 0$, $2 - 1 - 1 = 0$, $6 - 11 + 5 = 0$. Vector $(2, -1, 1)$ là nghiệm của hệ có cùng vế trái nhưng *vế phải toàn bằng 0*. Trong khi đó, $(-3, 4, 0)$ là một nghiệm cụ thể của hệ ban đầu. Nghiệm tổng quát mang cấu trúc: *"một nghiệm riêng cộng với mọi nghiệm của hệ thuần nhất"*.

**Câu hỏi:** Tại sao tập nghiệm của hệ thuần nhất $[A \mid 0]$ luôn đóng với phép cộng và phép nhân vô hướng, và cấu trúc $x = x_p + x_h$ này có đúng cho mọi hệ phương trình tuyến tính bất kỳ hay không?

## 2. Trực giác và Khám phá

Để nhìn thấy bức tranh hình học, hãy tưởng tượng hai đường thẳng hoặc hai mặt phẳng:

1. **Hệ thuần nhất $[A \mid 0]$ luôn đi qua gốc $O$:** Khi vế phải bằng $0$, mọi phương trình đều thoả mãn tại $x = 0$ (*nghiệm tầm thường*). Về hình học, tập nghiệm $\operatorname{Nul} A$ là một điểm tại gốc, một đường thẳng qua gốc, hoặc một mặt phẳng qua gốc. Nếu $u$ và $v$ đều là nghiệm thì $u + v$ và $cu$ cũng là nghiệm.
2. **Hệ không thuần nhất $[A \mid b]$ chỉ là bản tịnh tiến:** Khi đổi vế phải từ $0$ thành $b$, các mặt phẳng song song dời đi khỏi gốc tọa độ. Nếu hệ có ít nhất một nghiệm $x_p$ (*nghiệm riêng*), thì mọi nghiệm $x$ khác đều cách $x_p$ một hiệu $x_h = x - x_p$ làm triệt tiêu vế trái—tức $x_h \in \operatorname{Nul} A$. Ngược lại, cộng thêm bất kỳ $x_h \in \operatorname{Nul} A$ nào vào $x_p$ đều không làm thay đổi vế trái nên vẫn ra đúng $b$.

Nói ngắn gọn: đổi vế phải $b$ chỉ làm **dời chỗ** tập nghiệm bằng một phép tịnh tiến theo $x_p$, chứ hoàn toàn không làm đổi hình dạng hay phương của nó.

### Video ngắn: Hệ thuần nhất & Cấu trúc nghiệm tổng quát x = xₚ + xₕ

{% include reel.html src="la-0205-homogeneous-general.mp4" caption="Video dài 3 phút 02 giây: Hình học phép tịnh tiến không gian hạch Null(A) theo nghiệm riêng xₚ, ví dụ tách x = xₚ + xₕ, liên hệ tới phương trình vi phân tuyến tính và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=hom" title="Minh hoạ: hệ thuần nhất và nghiệm tổng quát" description="Hệ thuần nhất luôn có nghiệm 0; nghiệm tổng quát = nghiệm riêng + tổ hợp các vector của Nul A." height="680px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ thuần nhất và không gian nghiệm).** Hệ phương trình tuyến tính có mọi vế phải bằng $0$, tức có ma trận mở rộng $[A \mid 0]$, gọi là *hệ thuần nhất*. Nó luôn có *nghiệm tầm thường* $x = 0$. Tập mọi nghiệm của hệ thuần nhất $[A \mid 0]$ gọi là *không gian nghiệm* hay *hạt nhân* (null space) của $A$, ký hiệu $\operatorname{Nul} A$.

Với một hệ $[A \mid b]$, hệ $[A \mid 0]$ (giữ nguyên các hệ số vế trái, thay toàn bộ vế phải bằng $0$) gọi là *hệ thuần nhất tương ứng* (hay *hệ thuần nhất liên kết*).
</div>

Để chứng minh gọn nhẹ mà không cần dùng đến phép nhân ma trận, ta ký hiệu $L_i(x) = a_{i1}x_1 + \cdots + a_{in}x_n$ là vế trái của phương trình thứ $i$. Nhờ tính chất phân phối của số thực, ta luôn có:
$$
L_i(u + v) = L_i(u) + L_i(v) \qquad \text{và} \qquad L_i(cu) = c\,L_i(u).
$$

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi chú.** Ở [Bài 03-01]({{ site.baseurl }}/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/), sau khi có tích ma trận với vector, hệ thuần nhất được viết gọn là $Ax = 0$ và hệ $[A \mid b]$ là $Ax = b$. Ở đây ta chỉ cần các phương trình.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất đóng của $\operatorname{Nul} A$).** Nếu $u, v \in \operatorname{Nul} A$ và $c \in \mathbb{R}$ là một số thực thì $u + v \in \operatorname{Nul} A$ và $c\,u \in \operatorname{Nul} A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $u, v \in \operatorname{Nul} A$, với mọi chỉ số phương trình $i \in \{1, \dots, m\}$ ta có $L_i(u) = 0$ và $L_i(v) = 0$. Do đó:
$$
L_i(u + v) = L_i(u) + L_i(v) = 0 + 0 = 0, \qquad L_i(cu) = c\,L_i(u) = c \cdot 0 = 0.
$$
Vậy cả $u + v$ và $cu$ đều thuộc $\operatorname{Nul} A$.
</div>

Như vậy $\operatorname{Nul} A$ chứa $0$ và đóng với cả hai phép toán vector: nó là một *không gian con* (sẽ học kỹ ở Chương 5). Thực tế, bằng cách đưa $A$ về dạng bậc thang rút gọn, biểu diễn mỗi biến chốt theo các biến tự do rồi tách riêng hệ số của từng biến tự do, ta luôn viết được $\operatorname{Nul} A$ thành $\operatorname{span}$ của đúng $n - \operatorname{rank} A$ vector độc lập tuyến tính.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hệ thuần nhất có nhiều ẩn hơn phương trình).** Một hệ thuần nhất $[A \mid 0]$ gồm $m$ phương trình và $n$ ẩn với $m < n$ luôn có nghiệm khác không (nghiệm không tầm thường).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hệ thuần nhất luôn có nghiệm (ít nhất có $x = 0$). Theo Hệ quả 1 của Bài 02-04, vì $m < n$ nên $\operatorname{rank} A \le m < n$, suy ra có ít nhất $n - \operatorname{rank} A \ge 1$ biến tự do. Chọn một biến tự do bằng $1$ và tất cả các biến tự do còn lại bằng $0$, ta tính được các biến chốt và thu được một nghiệm khác $0$.
</div>

Định lý 2 cũng hoàn thiện chứng minh của Định lý 3 ở Bài 01-05: $k > n$ vector trong $\mathbb{R}^n$ luôn phụ thuộc tuyến tính, bởi phương trình vector $c_1 v_1 + \cdots + c_k v_k = 0$ chính là một hệ thuần nhất $n$ phương trình với $k$ ẩn $(c_1, \dots, c_k)$.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Cấu trúc tập nghiệm của hệ tổng quát).** Giả sử $x_p$ là một nghiệm bất kỳ của hệ $[A \mid b]$ (gọi là *nghiệm riêng*). Khi đó tập nghiệm của hệ $[A \mid b]$ chính là

$$
\{\, x_p + x_h : x_h \in \operatorname{Nul} A \,\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**
- *Chiều thuận:* Nếu $x_h \in \operatorname{Nul} A$, thì với mọi phương trình $i$: $L_i(x_p + x_h) = L_i(x_p) + L_i(x_h) = b_i + 0 = b_i$, nên $x_p + x_h$ là nghiệm của $[A \mid b]$.
- *Chiều đảo:* Nếu $x$ là một nghiệm bất kỳ của $[A \mid b]$, đặt $x_h = x - x_p$. Khi đó với mọi $i$: $L_i(x_h) = L_i(x) - L_i(x_p) = b_i - b_i = 0$, chứng tỏ $x_h \in \operatorname{Nul} A$ và $x = x_p + x_h$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Viết $\operatorname{Nul} A$ thành $\operatorname{span}$).** Cho ma trận $A$ và dạng bậc thang rút gọn của nó:

$$
A = \begin{bmatrix} 1 & 2 & 1 & 1 \\ 2 & 4 & 3 & 4 \\ 1 & 2 & 2 & 3 \end{bmatrix}
\quad\longrightarrow\quad
\begin{bmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}.
$$

Cột chốt là cột 1 và cột 3; biến tự do là $x_2 = s$, $x_4 = t$. Từ hai hàng khác $0$ ta có $x_1 = -2s + t$ và $x_3 = -2t$. Tách theo $s$ và $t$:

$$
x = s \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 0 \\ -2 \\ 1 \end{bmatrix},
\qquad \operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, -2, 1)\}.
$$

Hai vector sinh này độc lập tuyến tính: nhìn vào vị trí 2 và vị trí 4, chỉ vector đầu có số $1$ ở thành phần 2, và chỉ vector sau có số $1$ ở thành phần 4. Không gian nghiệm là một "mặt phẳng" đi qua gốc tọa độ trong $\mathbb{R}^4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nghiệm tổng quát $x_p + x_h$).** Với ma trận $A$ ở Ví dụ 1 và vế phải $b = (3, 8, 5)$, dạng bậc thang rút gọn của $[A \mid b]$ có hai hàng khác $0$: $x_1 + 2x_2 - x_4 = 1$ và $x_3 + 2x_4 = 2$. Đặt tất cả biến tự do bằng $0$ ($s = t = 0$) ta thu được ngay một nghiệm riêng $x_p = (1, 0, 2, 0)$ (kiểm tra: $1 + 2 = 3$, $2 + 6 = 8$, $1 + 4 = 5$). Theo Định lý 3, nghiệm tổng quát là:

$$
x = (1, 0, 2, 0) + s\,(-2, 1, 0, 0) + t\,(1, 0, -2, 1), \qquad s, t \in \mathbb{R}.
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hình học của phép tịnh tiến).** Hệ thuần nhất $x + y + z = 0$, $x - y + 2z = 0$ biểu diễn hai mặt phẳng cùng đi qua gốc $O$. Chọn $z = t$: cộng hai phương trình được $2x + 3z = 0$, suy ra $x = -\tfrac32 t$, $y = \tfrac12 t$. Không gian nghiệm là đường thẳng $\operatorname{span}\{(-3, 1, 2)\}$ (giao tuyến đi qua gốc). Nếu đổi vế phải thành $b = (1, 0)$, giao tuyến sẽ tịnh tiến ra khỏi gốc (ví dụ qua $x_p = (\tfrac12, \tfrac12, 0)$) nhưng vẫn hoàn toàn song song với vector chỉ phương $(-3, 1, 2)$.
</div>

## 5. Ứng dụng

**Cấu trúc nghiệm trong phương trình vi phân tuyến tính.** Xét phương trình vi phân $y'' + y = 1$. Dễ thấy hàm hằng $y_p = 1$ là một nghiệm riêng. Trong khi đó, phương trình thuần nhất liên kết $y'' + y = 0$ có họ nghiệm $y_h = c_1 \cos t + c_2 \sin t$. Nghiệm tổng quát của phương trình ban đầu chính là:

$$
y = 1 + c_1 \cos t + c_2 \sin t .
$$

Cơ chế đằng sau giống hệt Định lý 3: toán tử vi phân $y \mapsto y'' + y$ có tính chất *tuyến tính* giống hệt các vế trái $L_i$, tức là bảo toàn phép cộng và phép nhân vô hướng. Trong kỹ thuật cơ học và điện tử, nghiệm thuần nhất $y_h$ mô tả dao động tự do nội tại của hệ thống, còn nghiệm riêng $y_p$ mô tả phản ứng ổn định dưới tác động của ngoại lực bên ngoài.

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Giải hệ thuần nhất $[A \mid 0]$ và viết $\operatorname{Nul} A$ dưới dạng $\operatorname{span}$ với:
$$
A = \begin{bmatrix} 1 & -3 & 2 & 0 \\ 0 & 0 & 1 & 4 \end{bmatrix}.
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thực hiện $R_1 \to R_1 - 2R_2$ để đưa về RREF: $\begin{bmatrix} 1 & -3 & 0 & -8 \\ 0 & 0 & 1 & 4 \end{bmatrix}$.
Biến chốt $x_1, x_3$; biến tự do $x_2 = s$, $x_4 = t$. Ta có $x_1 = 3s + 8t$ và $x_3 = -4t$.
Vậy $\operatorname{Nul} A = \operatorname{span}\{(3, 1, 0, 0),\ (8, 0, -4, 1)\}$.

</details>

**Bài 01-02.** Cho biết $x_p = (2, -1, 0)$ là một nghiệm riêng của hệ $[A \mid b]$ và $\operatorname{Nul} A = \operatorname{span}\{(1, 2, -1)\}$. Viết nghiệm tổng quát và tìm hai nghiệm khác của $[A \mid b]$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nghiệm tổng quát: $x = (2, -1, 0) + t(1, 2, -1)$ ($t \in \mathbb{R}$).
Với $t = 1$: $(3, 1, -1)$; với $t = -1$: $(1, -3, 1)$.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Một hệ thuần nhất $[A \mid 0]$ gồm $4$ phương trình và $6$ ẩn có dạng bậc thang rút gọn với đúng $3$ hàng khác $0$. Hỏi $\operatorname{Nul} A$ được sinh bởi bao nhiêu vector độc lập tuyến tính?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Số hàng khác $0$ là $\operatorname{rank} A = 3$. Số biến tự do là $n - \operatorname{rank} A = 6 - 3 = 3$. Do đó $\operatorname{Nul} A$ là $\operatorname{span}$ của đúng $3$ vector độc lập tuyến tính.

</details>

**Bài 02-02.** Giả sử tập nghiệm của hệ $[A \mid b]$ là một mặt phẳng đi qua điểm $(1, 0, 2)$ và không đi qua gốc tọa độ $(0, 0, 0)$ trong $\mathbb{R}^3$. Hỏi tập nghiệm $\operatorname{Nul} A$ của hệ thuần nhất tương ứng $[A \mid 0]$ là hình gì?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo Định lý 3, tập nghiệm của $[A \mid b]$ là bản tịnh tiến của $\operatorname{Nul} A$. Do đó $\operatorname{Nul} A$ là mặt phẳng **đi qua gốc tọa độ** $(0, 0, 0)$ và **song song** với mặt phẳng nghiệm của $[A \mid b]$.

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Giải hệ không thuần nhất sau và viết nghiệm tổng quát dưới dạng $x = x_p + x_h$:
$$
\begin{cases}
x_1 + 2x_2 - x_3 + 3x_4 = 2, \\
2x_1 + 4x_2 + x_3 + 9x_4 = 7.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ma trận mở rộng

$$
\left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 2 & 4 & 1 & 9 & 7 \end{array}\right] \xrightarrow{R_2 \to R_2 - 2R_1} \left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 0 & 0 & 3 & 3 & 3 \end{array}\right] \xrightarrow{R_2 \to \frac13 R_2} \left[\begin{array}{rrrr|r} 1 & 2 & -1 & 3 & 2 \\ 0 & 0 & 1 & 1 & 1 \end{array}\right] \xrightarrow{R_1 \to R_1 + R_2} \left[\begin{array}{rrrr|r} 1 & 2 & 0 & 4 & 3 \\ 0 & 0 & 1 & 1 & 1 \end{array}\right].
$$

Biến tự do $x_2 = s$, $x_4 = t$. Suy ra $x_1 = 3 - 2s - 4t$, $x_3 = 1 - t$.
Nghiệm tổng quát: $x = (3, 0, 1, 0) + s(-2, 1, 0, 0) + t(-4, 0, -1, 1)$.

</details>

**Bài 03-02.** Tìm điều kiện của $b = (b_1, b_2)$ để hệ $x_1 - 3x_2 + 2x_3 = b_1$, $-2x_1 + 6x_2 - 4x_3 = b_2$ có nghiệm, và kiểm tra bằng cách thay vào nghiệm tổng quát rằng hiệu hai nghiệm bất kỳ luôn nằm trong $\operatorname{Nul} A$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thực hiện $R_2 \to R_2 + 2R_1$ cho phương trình thứ hai là $0 = b_2 + 2b_1$, nên điều kiện có nghiệm là $b_2 = -2b_1$. Khi đó nghiệm tổng quát là $x = (b_1, 0, 0) + s(3, 1, 0) + t(-2, 0, 1)$. Hiệu của hai nghiệm ứng với $(s_1, t_1)$ và $(s_2, t_2)$ là $(s_1 - s_2)(3, 1, 0) + (t_1 - t_2)(-2, 0, 1) \in \operatorname{Nul} A$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Chứng minh rằng nếu $u$ và $v$ là hai nghiệm khác nhau của hệ không thuần nhất $[A \mid b]$ (với $b \ne 0$), thì tổ hợp tuyến tính $\alpha u + \beta v$ là một nghiệm của $[A \mid b]$ khi và chỉ khi $\alpha + \beta = 1$ (hoặc chứng minh điều kiện đủ $\alpha + \beta = 1$, và điều kiện cần khi $b \ne 0$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Với mọi phương trình $i \in \{1, \dots, m\}$:
$$L_i(\alpha u + \beta v) = \alpha L_i(u) + \beta L_i(v) = \alpha b_i + \beta b_i = (\alpha + \beta)b_i.$$
- Nếu $\alpha + \beta = 1$: $(\alpha + \beta)b_i = b_i$ với mọi $i$, nên $\alpha u + \beta v$ là nghiệm của $[A \mid b]$.
- Ngược lại, nếu $\alpha u + \beta v$ là nghiệm của $[A \mid b]$ và $b \ne 0$, tồn tại chỉ số $i$ sao cho $b_i \ne 0$. Khi đó $(\alpha + \beta)b_i = b_i \implies \alpha + \beta = 1$.

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Dùng `sympy.Matrix(A).nullspace()` trong Python để tính cơ sở cho $\operatorname{Nul} A$ với một ma trận $A$ cỡ $3 \times 5$ tự chọn có hạng bằng $2$, rồi tìm một nghiệm riêng $x_p$ cho hệ $[A \mid b]$ tương thích bằng `sympy.linsolve((A, b))`. Kiểm tra bằng code rằng với mọi giá trị ngẫu nhiên $(s, t, r) \in \mathbb{R}^3$, vector $x_p + s v_1 + t v_2 + r v_3$ đều thoả mãn hệ ban đầu với sai số bằng $0$ (dùng `Fraction` hoặc kiểm tra sai số số thực $< 10^{-12}$).

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Viết $\operatorname{Nul} A$ thành span với $A = \begin{bmatrix} 1 & -1 & 2 \\ 2 & -2 & 4 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Hạng 1, hai biến tự do $x_2 = s$, $x_3 = t$: $x_1 = s - 2t$. $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (-2, 0, 1)\}$, một mặt phẳng qua gốc.

</details>

**Bài tập 2 (cơ bản).** Biết $x_p = (1, 1)$ là một nghiệm của hệ $[A \mid b]$ và $\operatorname{Nul} A = \operatorname{span}\{(2, -1)\}$. Viết nghiệm tổng quát và chỉ ra một nghiệm khác.

<details>
<summary>Đáp án</summary>

$x = (1, 1) + t(2, -1)$. Với $t = 1$: $(3, 0)$.

</details>

**Bài tập 3 (vận dụng).** Giải hệ $x_1 + 2x_2 - x_3 = 4$, $2x_1 + 4x_2 + x_3 = 5$ và viết nghiệm dưới dạng $x_p + x_h$.

<details>
<summary>Đáp án</summary>

$R_2 \to R_2 - 2R_1$: $3x_3 = -3$, $x_3 = -1$. Khi đó $x_1 + 2x_2 = 3$. Với $x_2 = t$: $x = (3, 0, -1) + t(-2, 1, 0)$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh: nếu $x_1$ và $x_2$ là hai nghiệm của hệ $[A \mid b]$ thì $x_1 - x_2 \in \operatorname{Nul} A$, nhưng $x_1 + x_2$ là nghiệm của hệ $[A \mid 2b]$ chứ không phải của hệ $[A \mid b]$ (khi $b \ne 0$).

<details>
<summary>Đáp án</summary>

Với mọi $i$: $L_i(x_1 - x_2) = b_i - b_i = 0$ và $L_i(x_1 + x_2) = 2b_i$. Vì $b \ne 0$ nên có $b_i \ne 0$, và khi đó $2b_i \ne b_i$. Vì vậy tập nghiệm của hệ không thuần nhất không phải không gian con.

</details>

**Bài tập 5 (nâng cao / lập trình).** Dùng `sympy.Matrix(A).nullspace()` với $A$ ở Ví dụ 1. So kết quả với cơ sở tính tay. Sau đó dùng `scipy.linalg.null_space(A)` (số thực) và kiểm tra các cột kết quả cũng sinh ra cùng không gian.

<details>
<summary>Đáp án</summary>

SymPy trả về đúng $(-2, 1, 0, 0)$ và $(1, 0, -2, 1)$. SciPy trả về hai vector trực chuẩn khác (tính từ SVD, Chương 11). Mỗi vector của SciPy là tổ hợp tuyến tính của hai vector của SymPy và ngược lại; có thể kiểm tra bằng cách xem hạng của ma trận ghép bốn cột vẫn bằng 2.

</details>

**Bài tập 6 (cơ bản).** Tìm tập nghiệm của hệ thuần nhất $[A \mid 0]$ dưới dạng $\operatorname{span}$ với:
$$A = \begin{bmatrix} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \end{bmatrix}.$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

RREF của $A$ là $\begin{bmatrix} 1 & 2 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. Biến chốt $x_1$, biến tự do $x_2, x_3, x_4$. Ta có $x_1 = -2x_2 + x_3 - 3x_4$. Vậy:
$$\operatorname{Nul} A = \operatorname{span}\{(-2, 1, 0, 0),\ (1, 0, 1, 0),\ (-3, 0, 0, 1)\}.$$

</details>

**Bài tập 7 (cơ bản).** Cho $x_1 = (1, 2, 0)$ và $x_2 = (3, 1, -1)$ là hai nghiệm của hệ $[A \mid b]$. Hãy tìm một nghiệm khác $0$ của hệ thuần nhất $[A \mid 0]$ và tìm thêm một nghiệm của $[A \mid b]$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Hiệu hai nghiệm là nghiệm của hệ thuần nhất: $x_h = x_2 - x_1 = (2, -1, -1) \ne 0$ thuộc $\operatorname{Nul} A$.
- Một nghiệm khác của $[A \mid b]$ là $x_1 + 2x_h = (5, 0, -2)$ (hoặc $\tfrac12(x_1 + x_2) = (2, \tfrac32, -\tfrac12)$).

</details>

**Bài tập 8 (vận dụng).** Biết $x_p = (2, -1, 3)$ là một nghiệm riêng của $[A \mid b]$ và $\operatorname{Nul} A = \operatorname{span}\{(1, 1, 0), (0, -2, 1)\}$. Kiểm tra xem $y = (4, -3, 5)$ có phải là nghiệm của $[A \mid b]$ không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$y$ là nghiệm khi và chỉ khi $y - x_p \in \operatorname{Nul} A$. Ta có $y - x_p = (2, -2, 2)$. Thử viết:
$$c_1(1, 1, 0) + c_2(0, -2, 1) = (2, -2, 2) \implies c_1 = 2,\ c_2 = 2.$$
Kiểm tra thành phần thứ hai: $c_1 - 2c_2 = 2 - 4 = -2$, khớp! Vậy $y$ **là** nghiệm của $[A \mid b]$.

</details>

**Bài tập 9 (vận dụng).** Giải hệ không thuần nhất sau và viết nghiệm tổng quát dưới dạng $x_p + x_h$:
$$\begin{cases} x_1 - 2x_2 + x_3 = 3, \\ 2x_1 - 4x_2 + 5x_3 = 9. \end{cases}$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử trên ma trận mở rộng

$$
\left[\begin{array}{ccc|c} 1 & -2 & 1 & 3 \\ 2 & -4 & 5 & 9 \end{array}\right] \to \left[\begin{array}{ccc|c} 1 & -2 & 1 & 3 \\ 0 & 0 & 3 & 3 \end{array}\right] \to \left[\begin{array}{ccc|c} 1 & -2 & 0 & 2 \\ 0 & 0 & 1 & 1 \end{array}\right].
$$

Biến tự do $x_2 = t$, ta được $x_3 = 1$, $x_1 = 2 + 2t$. Vậy:
$$x = (2, 0, 1) + t(2, 1, 0),\quad t \in \mathbb{R}.$$

</details>

**Bài tập 10 (vận dụng).** So sánh cấu trúc nghiệm của phương trình vi phân $y'' - y = 2$ với hệ $[A \mid b]$: cho biết một nghiệm riêng $y_p$ và nghiệm tổng quát của phương trình thuần nhất $y'' - y = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Một nghiệm riêng hằng số là $y_p(t) = -2$. Phương trình thuần nhất $y'' - y = 0$ có nghiệm tổng quát $y_h(t) = c_1 e^t + c_2 e^{-t}$. Do tính tuyến tính của đạo hàm, nghiệm tổng quát của $y'' - y = 2$ là $y(t) = -2 + c_1 e^t + c_2 e^{-t}$, hoàn toàn tương tự cấu trúc $x = x_p + x_h$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng một hệ có nghiệm $[A \mid b]$ có **nghiệm duy nhất** khi và chỉ khi hệ thuần nhất liên kết $[A \mid 0]$ chỉ có nghiệm tầm thường $x = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Gọi $x_p$ là một nghiệm của $[A \mid b]$. Mọi nghiệm của $[A \mid b]$ đều có dạng $x_p + x_h$ với $x_h \in \operatorname{Nul} A$.
- Nếu $\operatorname{Nul} A = \{0\}$, thì $x_p + x_h = x_p$ là nghiệm duy nhất.
- Ngược lại, nếu $[A \mid b]$ có nghiệm duy nhất $x_p$, thì với mọi $x_h \in \operatorname{Nul} A$, $x_p + x_h$ cũng là nghiệm nên $x_p + x_h = x_p \implies x_h = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Nul} A$ là tập nghiệm của hệ thuần nhất $[A \mid 0]$; nó luôn chứa $0$, đóng với phép cộng và nhân vô hướng, và là $\operatorname{span}$ của $n - \operatorname{rank} A$ vector đọc ra từ dạng bậc thang rút gọn.
- Hệ thuần nhất có nhiều ẩn hơn phương trình ($m < n$) luôn có nghiệm khác không.
- Nghiệm tổng quát của hệ tương thích $[A \mid b]$ là $x_p + x_h$ với $x_h \in \operatorname{Nul} A$: tập nghiệm là $\operatorname{Nul} A$ tịnh tiến đi bởi $x_p$.
- Ở Bài 03-01, hai hệ này sẽ được viết gọn là $Ax = 0$ và $Ax = b$.
</div>
