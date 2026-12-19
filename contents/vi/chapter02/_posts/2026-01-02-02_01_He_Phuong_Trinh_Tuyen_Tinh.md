---
layout: post
title: "Hệ phương trình tuyến tính: cách nhìn theo hàng và theo cột"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Ghi hệ bằng ma trận mở rộng; nghiệm là giao của các đường thẳng, mặt phẳng (theo hàng) hoặc là hệ số của một tổ hợp các cột (theo cột)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận hệ số và ma trận mở rộng $[A \mid b]$ của một hệ phương trình tuyến tính;
- giải thích nghiệm theo cách nhìn hàng: giao của các đường thẳng, mặt phẳng hoặc siêu phẳng;
- giải thích nghiệm theo cách nhìn cột: hệ số để tổ hợp tuyến tính các cột của $A$ thành vế phải $b$;
- nhận ra ba khả năng về số nghiệm của một hệ tuyến tính: vô nghiệm, đúng một nghiệm, hoặc vô số nghiệm.

</div>

## 1. Bài toán mở đầu

Một quán cà phê pha hai loại thức uống từ hai nguyên liệu chính: cà phê rang ($x$ phần) và sữa tươi ($y$ phần). Để đạt chuẩn hương vị và lượng caffein cho một đơn hàng đặc biệt, hai điều kiện sau phải cùng thoả mãn:

$$
\begin{aligned}
2x - y &= 1,\\
x + y &= 5.
\end{aligned}
$$

Cộng hai phương trình lại ta được $3x = 6$, suy ra $x = 2$ và $y = 3$. Ở phổ thông, ta quen coi đây là bài toán tìm giao điểm của hai đường thẳng. Nhưng còn một cách đọc hoàn toàn khác: nhìn theo *từng cột* hệ số, ta đang hỏi phải lấy bao nhiêu lần vector $(2, 1)$ và bao nhiêu lần vector $(-1, 1)$ để ghép đúng thành vector $(1, 5)$.

**Câu hỏi:** Hai cách nhìn "giao điểm của các đường thẳng/mặt phẳng" và "pha trộn các cột hệ số thành vế phải" liên hệ với nhau như thế nào, và tại sao một hệ phương trình tuyến tính không bao giờ có đúng hai nghiệm?

## 2. Trực giác và Khám phá

Để hiểu sâu một hệ phương trình tuyến tính, ta không vội đi ngay vào thuật toán giải (đó là nội dung của Bài 02-03) mà cần học cách *nhìn* hệ dưới hai góc độ bổ sung cho nhau:

1. **Cách nhìn theo hàng (Hình học giao điểm).** Mỗi phương trình là một ràng buộc. Với 2 ẩn, mỗi phương trình vẽ nên một đường thẳng trên mặt phẳng; với 3 ẩn, mỗi phương trình là một mặt phẳng trong không gian $\mathbb{R}^3$ (Bài 01-03). Nghiệm của hệ chính là tập hợp các điểm nằm đồng thời trên *tất cả* các đường thẳng hoặc mặt phẳng đó.
   - Ở bài toán mở đầu, đường thẳng $2x - y = 1$ đi qua $(0, -1)$ và $(1, 1)$ (dốc lên), còn đường thẳng $x + y = 5$ đi qua $(5, 0)$ và $(0, 5)$ (dốc xuống). Hai đường cắt nhau tại đúng một điểm $(2, 3)$.
   - Trong mặt phẳng, hai đường thẳng chỉ có ba vị trí tương đối: cắt nhau tại một điểm (một nghiệm), song song phân biệt (vô nghiệm), hoặc trùng nhau (vô số nghiệm).

2. **Cách nhìn theo cột (Tổ hợp tuyến tính).** Thay vì đọc ngang từng phương trình, ta gom các hệ số của cùng một ẩn thành một vector cột. Hệ mở đầu viết lại thành một *phương trình vector*:

$$
x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}.
$$

Câu hỏi bây giờ trở thành: cần lấy $x$ lần cột thứ nhất và $y$ lần cột thứ hai để tổ hợp thành vế phải $b = (1, 5)$? Đây chính là câu hỏi $b \in \operatorname{span}\{a_1, a_2\}$ của Bài 01-04. Với $x = 2$, $y = 3$, ta đi hai bước theo mũi tên $(2, 1)$ tới $(4, 2)$, rồi ba bước theo mũi tên $(-1, 1)$ để chạm đúng $(1, 5)$.

### Video ngắn: Một hệ phương trình, hai cách nhìn

{% include reel.html src="row-column-picture.mp4" caption="Cách nhìn hàng: hai đường thẳng cắt nhau tại nghiệm. Cách nhìn cột: ghép hai cột để được vế phải. Khi hai cột cùng phương, cả hai cách nhìn cùng suy biến. Bản im lặng." %}

{% include interactive-frame.html path="interactives/chapter02/hang_cot.html" title="Minh hoạ: cách nhìn theo hàng và theo cột" description="Sửa hệ 2 × 2, kéo b: giao điểm hai đường thẳng (trái) và cách pha hai cột thành b (phải)." height="640px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ phương trình tuyến tính và ma trận mở rộng).** Một *hệ $m$ phương trình tuyến tính $n$ ẩn* có dạng

$$
\begin{aligned}
a_{11} x_1 + a_{12} x_2 + \cdots + a_{1n} x_n &= b_1,\\
&\ \,\vdots\\
a_{m1} x_1 + a_{m2} x_2 + \cdots + a_{mn} x_n &= b_m,
\end{aligned}
$$

với các hệ số $a_{ij}$ và vế phải $b_i$ là số thực. Một *nghiệm* là một vector $x = (x_1, \dots, x_n) \in \mathbb{R}^n$ thoả mọi phương trình. *Tập nghiệm* là tập mọi nghiệm. Hệ gọi là *tương thích* nếu có ít nhất một nghiệm, và *vô nghiệm* (không tương thích) nếu tập nghiệm rỗng.

Bảng hệ số $A = [a_{ij}]$ cỡ $m \times n$ gọi là *ma trận hệ số*. Ghép thêm cột vế phải $b = (b_1, \dots, b_m)$ được *ma trận mở rộng* $[A \mid b]$. Khi nói "hệ $[A \mid b]$", ta chỉ hệ phương trình có ma trận mở rộng này.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi chú.** Ở Chương 2, ma trận chỉ là **bảng ghi hệ số** để làm phép biến đổi trên hàng. Ta chưa cộng hay nhân ma trận. Nhiều sách viết gọn hệ là $Ax = b$; cách viết này cần phép nhân ma trận với vector, sẽ học ở [Bài 03-01]({{ site.baseurl }}/contents/vi/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/).
</div>

Gọi $a_1, \dots, a_n \in \mathbb{R}^m$ là các cột của ma trận hệ số $A$ ($a_j$ chứa toàn bộ hệ số của ẩn $x_j$). Định lý sau khẳng định cách nhìn theo hàng và cách nhìn theo cột là hai mặt của cùng một phương trình.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hai cách nhìn là một).** Bộ số $(x_1, \dots, x_n)$ là nghiệm của hệ $[A \mid b]$ khi và chỉ khi nó thoả phương trình vector

$$
x_1 a_1 + x_2 a_2 + \cdots + x_n a_n = b .
$$

Do đó hệ $[A \mid b]$ tương thích khi và chỉ khi $b \in \operatorname{span}\{a_1, \dots, a_n\}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phép cộng vector và phép nhân vector với số thực hiện theo từng thành phần (Bài 01-01), nên thành phần thứ $i$ của vế trái $x_1 a_1 + \cdots + x_n a_n$ là $a_{i1}x_1 + a_{i2}x_2 + \cdots + a_{in}x_n$. Hai vector trong $\mathbb{R}^m$ bằng nhau khi và chỉ khi mọi thành phần tương ứng bằng nhau. So sánh thành phần thứ $i$ của hai vế ta thu được đúng phương trình thứ $i$ của hệ. Vậy hai điều kiện hoàn toàn trùng nhau.
</div>

Từ cấu trúc tuyến tính của các phương trình, ta rút ra một định lý nền tảng giải thích vì sao tập nghiệm không thể chỉ có đúng 2 hay 3 phần tử rời rạc.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Không có đúng hai nghiệm).** Nếu một hệ phương trình tuyến tính $[A \mid b]$ có hai nghiệm phân biệt thì nó có vô số nghiệm. Do đó mọi hệ tuyến tính chỉ có thể rơi vào đúng một trong ba trường hợp: vô nghiệm, có nghiệm duy nhất, hoặc có vô số nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $u \ne v$ đều là nghiệm của hệ $[A \mid b]$. Với mọi số thực $t \in \mathbb{R}$, xét vector $w = (1 - t)u + t v = u + t(v - u)$. Thay $w$ vào vế trái của phương trình thứ $i$:

$$
\sum_{j=1}^n a_{ij} w_j = (1 - t)\sum_{j=1}^n a_{ij} u_j + t \sum_{j=1}^n a_{ij} v_j = (1 - t) b_i + t b_i = b_i .
$$

Vậy $w$ thoả mọi phương trình của hệ với mọi $t \in \mathbb{R}$. Vì $v - u \ne 0$, các giá trị $t$ khác nhau cho các vector $w$ khác nhau. Về mặt hình học, toàn bộ đường thẳng đi qua $u$ và $v$ đều nằm trong tập nghiệm, nên hệ có vô số nghiệm.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Ma trận mở rộng).** Hệ ở bài toán mở đầu $2x - y = 1$, $x + y = 5$ có ma trận hệ số, vector vế phải và ma trận mở rộng là:

$$
A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad b = \begin{bmatrix} 1 \\ 5 \end{bmatrix}, \qquad [A \mid b] = \left[\begin{array}{rr|r} 2 & -1 & 1 \\ 1 & 1 & 5 \end{array}\right].
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hệ vô nghiệm theo cả hai cách nhìn).** Xét hệ $x + 2y = 3$, $2x + 4y = 5$.

- *Theo hàng:* Hai đường thẳng có cùng vector pháp tuyến hướng $(1, 2)$ nên song song; nhân phương trình đầu với 2 được $2x + 4y = 6 \ne 5$, chứng tỏ chúng không trùng nhau. Do đó không có giao điểm.
- *Theo cột:* Phương trình vector là $x\begin{bmatrix}1\\2\end{bmatrix} + y\begin{bmatrix}2\\4\end{bmatrix} = \begin{bmatrix}3\\5\end{bmatrix}$. Hai cột $(1, 2)$ và $(2, 4)$ cùng phương nên span của chúng chỉ là đường thẳng $y = 2x$ (tức $x_2 = 2x_1$). Vế phải $b = (3, 5)$ không nằm trên đường thẳng này ($5 \ne 2 \cdot 3$), nên hệ vô nghiệm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hệ ba ẩn trong $\mathbb{R}^3$).** Hệ

$$
x + y + z = 6, \qquad 2x + 3y + z = 11, \qquad x - y + 2z = 5
$$

có nghiệm $(1, 2, 3)$ (thay trực tiếp vào ba phương trình để kiểm tra).
- *Theo hàng:* Ba mặt phẳng trong không gian gặp nhau tại đúng một điểm, giống góc phòng nơi hai bức tường và sàn nhà giao nhau.
- *Theo cột:* Trọng số $(1, 2, 3)$ ghép ba vector cột thành vế phải:

$$
1\begin{bmatrix}1\\2\\1\end{bmatrix} + 2\begin{bmatrix}1\\3\\-1\end{bmatrix} + 3\begin{bmatrix}1\\1\\2\end{bmatrix} = \begin{bmatrix}6\\11\\5\end{bmatrix}.
$$
</div>

## 5. Ứng dụng

**Nội suy đa thức qua các điểm dữ liệu.** Tìm parabol $y = ax^2 + bx + c$ đi qua ba điểm $(1, 2)$, $(2, 3)$, $(3, 6)$. Thay lần lượt từng điểm vào phương trình parabol, ta nhận được một hệ ba phương trình tuyến tính với ba ẩn là các *hệ số* $a, b, c$:

$$
a + b + c = 2, \qquad 4a + 2b + c = 3, \qquad 9a + 3b + c = 6.
$$

Trừ phương trình đầu khỏi hai phương trình sau được $3a + b = 1$ và $8a + 2b = 4$ (tức $4a + b = 2$). Từ đó suy ra $a = 1$, $b = -2$, $c = 3$, và parabol cần tìm là $y = x^2 - 2x + 3$. Dù parabol là đường cong, hệ phương trình lại hoàn toàn tuyến tính theo các hệ số $a, b, c$. Đây là nền tảng của phép nội suy trong đồ hoạ máy tính và hồi quy tuyến tính trong học máy (Chương 08).

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Viết ma trận hệ số $A$, ma trận mở rộng $[A \mid b]$ và phương trình vector dạng $x_1 a_1 + \cdots + x_n a_n = b$ cho hệ:
$$
\begin{cases}
2x_1 - x_2 + 3x_3 = 4, \\
x_1 + 4x_3 = -1.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Ma trận hệ số: $A = \begin{bmatrix} 2 & -1 & 3 \\ 1 & 0 & 4 \end{bmatrix}$; ma trận mở rộng: $[A \mid b] = \left[\begin{array}{rrr|r} 2 & -1 & 3 & 4 \\ 1 & 0 & 4 & -1 \end{array}\right]$.
- Phương trình vector: $x_1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + x_2 \begin{bmatrix} -1 \\ 0 \end{bmatrix} + x_3 \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 4 \\ -1 \end{bmatrix}$.

</details>

**Bài 01-02.** Cho ma trận mở rộng $\left[\begin{array}{rr|r} 1 & -3 & 2 \\ 2 & 1 & 11 \end{array}\right]$. Viết lại thành hệ phương trình tuyến tính và kiểm tra xem $(x_1, x_2) = (5, 1)$ có phải là nghiệm hay không.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ là $x_1 - 3x_2 = 2$ và $2x_1 + x_2 = 11$. Thay $(5, 1)$ vào: $5 - 3(1) = 2$ và $2(5) + 1 = 11$. Cả hai đều đúng, nên $(5, 1)$ là nghiệm.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Cho $a_1 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}$ và $a_2 = \begin{bmatrix} -2 \\ -6 \end{bmatrix}$. Không cần giải phương trình, hãy giải thích bằng cách nhìn cột khi nào hệ $x_1 a_1 + x_2 a_2 = b$ có nghiệm với $b = (b_1, b_2) \in \mathbb{R}^2$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì $a_2 = -2a_1$, tập $\operatorname{span}\{a_1, a_2\}$ chính là đường thẳng đi qua gốc và $(1, 3)$, gồm các vector có dạng $(t, 3t)$. Do đó hệ có nghiệm khi và chỉ khi $b_2 = 3b_1$.

</details>

**Bài 02-02.** Ba mặt phẳng trong $\mathbb{R}^3$ có thể có tập nghiệm là những hình dạng nào? Hãy liệt kê theo Định lý 2 và giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Tập nghiệm chỉ có thể là: rỗng (vô nghiệm, ví dụ ba mặt phẳng song song hoặc tạo thành lăng trụ tam giác), đúng một điểm (nghiệm duy nhất), một đường thẳng (vô số nghiệm với 1 tham số), hoặc một mặt phẳng (vô số nghiệm khi cả ba phương trình tỷ lệ nhau). Không bao giờ chỉ có đúng 2 điểm.

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Một xưởng sản xuất ba hợp kim $A, B, C$ từ đồng và kẽm. Mỗi kg hợp kim $A$ chứa $0{,}6\text{ kg}$ đồng và $0{,}4\text{ kg}$ kẽm; hợp kim $B$ chứa $0{,}3\text{ kg}$ đồng và $0{,}7\text{ kg}$ kẽm. Cần lấy $x$ kg hợp kim $A$ và $y$ kg hợp kim $B$ để thu được hỗn hợp gồm $3{,}6\text{ kg}$ đồng và $4{,}4\text{ kg}$ kẽm. Hãy viết bài toán dưới dạng phương trình vector theo cột và tìm $(x, y)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Phương trình vector: $x\begin{bmatrix}0.6\\0.4\end{bmatrix} + y\begin{bmatrix}0.3\\0.7\end{bmatrix} = \begin{bmatrix}3.6\\4.4\end{bmatrix}$. Nhân 10 cho hệ $6x + 3y = 36$ (tức $2x + y = 12$) và $4x + 7y = 44$. Từ $y = 12 - 2x$ thay vào phương trình sau: $4x + 84 - 14x = 44 \implies 10x = 40 \implies x = 4$, suy ra $y = 4$.

</details>

**Bài 03-02.** Tìm tất cả các giá trị của $k$ sao cho hệ $2x - y = 4$, $-6x + 3y = k$ có nghiệm, và mô tả tập nghiệm theo cả cách nhìn hàng lẫn cách nhìn cột.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nhân phương trình đầu với $-3$ được $-6x + 3y = -12$. Do đó hệ có nghiệm khi và chỉ khi $k = -12$. Khi $k = -12$, theo hàng hai đường thẳng trùng nhau; theo cột $b = (4, -12)$ nằm trên đường thẳng sinh bởi hai cột $(2, -6)$ và $(-1, 3)$, nên có vô số nghiệm $(t, 2t - 4)$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Giả sử một hệ tuyến tính $[A \mid b]$ có hai nghiệm $u$ và $v$, trong khi $[A \mid b']$ là hệ thu được bằng cách giữ nguyên các cột của $A$ và thay vế phải bằng $b' = 2b$. Chứng minh rằng $u + v$ luôn là một nghiệm của hệ $[A \mid b']$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo Định lý 1, $u_1 a_1 + \cdots + u_n a_n = b$ và $v_1 a_1 + \cdots + v_n a_n = b$. Cộng hai phương trình vector này theo từng thành phần (sử dụng các tính chất của Chương 1), ta được:
$$(u_1 + v_1)a_1 + \cdots + (u_n + v_n)a_n = b + b = 2b = b'.$$
Vậy $u + v$ là nghiệm của $[A \mid b']$.

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Viết một đoạn mã Python nhỏ dùng `matplotlib` (hoặc tính toán bằng NumPy) để vẽ hai hình đặt cạnh nhau cho hệ $x + 2y = 5$, $3x - y = 1$: hình bên trái vẽ hai đường thẳng và giao điểm của chúng (cách nhìn hàng); hình bên phải vẽ các mũi tên cột $a_1 = (1, 3)$, $a_2 = (2, -1)$, vector $b = (5, 1)$ và minh hoạ phép cộng $x a_1 + y a_2 = b$ (cách nhìn cột). Thử thay đổi $b$ thành $(2, 6)$ và quan sát nghiệm thay đổi thế nào trên cả hai hình.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Viết ma trận hệ số và ma trận mở rộng của hệ $3x - z = 2$, $x + y + z = 0$.

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 3 & 0 & -1 \\ 1 & 1 & 1 \end{bmatrix}$, $[A \mid b] = \left[\begin{array}{rrr|r} 3 & 0 & -1 & 2 \\ 1 & 1 & 1 & 0 \end{array}\right]$.

</details>

**Bài tập 2 (cơ bản).** Viết hệ $x + 2y = 0$, $3x + 4y = 2$, $-y = 1$ dưới dạng phương trình vector theo cột. Hệ có nghiệm không?

<details>
<summary>Đáp án</summary>

$x(1, 3, 0) + y(2, 4, -1) = (0, 2, 1)$. Phương trình ba cho $y = -1$, phương trình một cho $x = 2$, và phương trình hai đúng: $6 - 4 = 2$. Vậy hệ có nghiệm $(2, -1)$, tức $(0, 2, 1) = 2(1, 3, 0) - (2, 4, -1)$ thuộc span hai cột.

</details>

**Bài tập 3 (vận dụng).** Với giá trị nào của $k$ thì hệ $x + 2y = 3$, $2x + 4y = k$ có nghiệm? Khi đó có bao nhiêu nghiệm? Giải thích theo cả hai cách nhìn.

<details>
<summary>Đáp án</summary>

$k = 6$, và khi đó có vô số nghiệm $x = 3 - 2t$, $y = t$. Theo hàng: hai đường thẳng trùng nhau. Theo cột: $b = (3, 6)$ nằm trên đường thẳng sinh bởi hai cột cùng phương.

</details>

**Bài tập 4 (vận dụng).** Tìm parabol $y = ax^2 + bx + c$ qua $(0, 1)$, $(1, 0)$, $(2, 3)$.

<details>
<summary>Đáp án</summary>

$c = 1$; $a + b = -1$; $4a + 2b = 2$. Suy ra $a = 2$, $b = -3$: $y = 2x^2 - 3x + 1$.

</details>

**Bài tập 5 (nâng cao).** Cho $u, v$ là hai nghiệm của hệ $[A \mid b]$. Chứng minh $(1 - t)u + tv$ là nghiệm với mọi $t$, nhưng $u + v$ không phải nghiệm nếu $b \ne 0$.

<details>
<summary>Đáp án</summary>

Phần đầu là chứng minh của Định lý 2. Với $u + v$: phương trình thứ $i$ cho $\sum_j a_{ij}(u_j + v_j) = b_i + b_i = 2b_i$. Vì $b \ne 0$ nên có $b_i \ne 0$, khi đó $2b_i \ne b_i$, nên $u + v$ không thoả phương trình thứ $i$.

</details>

**Bài tập 6 (cơ bản).** Chuyển ma trận mở rộng sau thành hệ phương trình tuyến tính:
$$\left[\begin{array}{ccc|c} 2 & -1 & 0 & 4 \\ 0 & 3 & 5 & -2 \\ 1 & 1 & -2 & 0 \end{array}\right].$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$\begin{cases} 2x_1 - x_2 = 4, \\ 3x_2 + 5x_3 = -2, \\ x_1 + x_2 - 2x_3 = 0. \end{cases}$$

</details>

**Bài tập 7 (cơ bản).** Viết phương trình vector $x_1 \begin{bmatrix} 1 \\ 2 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 0 \end{bmatrix}$ thành hệ phương trình tuyến tính và giải tìm $(x_1, x_2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ là $x_1 - 3x_2 = 7$ và $2x_1 + x_2 = 0$. Từ $x_2 = -2x_1$, thay vào phương trình đầu: $x_1 + 6x_1 = 7 \implies x_1 = 1$, $x_2 = -2$.

</details>

**Bài tập 8 (vận dụng).** Mô tả bằng hình học (theo cách nhìn theo hàng) tập nghiệm của hệ $x + y + z = 2$ và $2x + 2y + 2z = 5$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hai phương trình biểu diễn hai mặt phẳng song song phân biệt trong $\mathbb{R}^3$ (cùng vector pháp tuyến $(1, 1, 1)$ nhưng hằng số vế phải khác nhau sau khi rút gọn: $x + y + z = 2$ và $x + y + z = 2.5$). Chúng không cắt nhau nên hệ **vô nghiệm**.

</details>

**Bài tập 9 (vận dụng).** Tìm đường thẳng $y = ax + b$ đi qua hai điểm $(1, 3)$ và $(4, -3)$ bằng cách lập hệ phương trình cho $(a, b)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ: $a + b = 3$ và $4a + b = -3$. Trừ hai phương trình được $3a = -6 \implies a = -2$, suy ra $b = 5$. Đường thẳng là $y = -2x + 5$.

</details>

**Bài tập 10 (vận dụng).** Cho hệ $[A \mid b]$. Theo cách nhìn theo cột, khi nào hệ $[A \mid b]$ có nghiệm?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hệ $[A \mid b]$ có nghiệm khi và chỉ khi vector vế phải $b$ là một tổ hợp tuyến tính của các cột của $A$, tức $b \in \operatorname{span}\{a_1, \dots, a_n\}$.

</details>

**Bài tập 11 (nâng cao).** Tìm đa thức bậc ba $p(x) = ax^3 + bx^2 + cx + d$ đi qua bốn điểm $(0, 1)$, $(1, 2)$, $(-1, 0)$, $(2, 9)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thay $x = 0 \implies d = 1$. Với $x = 1$ và $x = -1$:
$a + b + c + 1 = 2 \implies a + b + c = 1$ và $-a + b - c + 1 = 0 \implies -a + b - c = -1$.
Cộng hai phương trình cho $2b = 0 \implies b = 0$, nên $a + c = 1$.
Thay $x = 2$: $8a + 4(0) + 2c + 1 = 9 \implies 4a + c = 4$.
Trừ $a + c = 1$ cho $3a = 3 \implies a = 1$, $c = 0$. Vậy $p(x) = x^3 + 1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ $m$ phương trình $n$ ẩn được ghi bằng ma trận mở rộng $[A \mid b]$, một bảng hệ số để làm phép biến đổi trên hàng.
- Theo hàng: nghiệm là giao của các đường thẳng hoặc mặt phẳng.
- Theo cột: hệ chính là phương trình vector $x_1 a_1 + \cdots + x_n a_n = b$, và hệ có nghiệm khi và chỉ khi $b$ thuộc span các cột.
- Cách viết gọn $Ax = b$ (tích ma trận với vector) học ở Bài 03-01.
- Một hệ tuyến tính chỉ có thể vô nghiệm, có đúng một nghiệm, hoặc có vô số nghiệm.
</div>
