---
layout: post
title: "Phép biến đổi sơ cấp trên hàng"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Ba phép biến đổi sơ cấp trên hàng, vì sao chúng không làm đổi tập nghiệm, và ma trận tương đương hàng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện thành thạo ba phép biến đổi sơ cấp trên hàng của ma trận mở rộng $[A \mid b]$ và ghi đúng ký hiệu chuẩn;
- chứng minh ba phép biến đổi sơ cấp trên hàng không làm thay đổi tập nghiệm của hệ phương trình;
- tìm phép biến đổi ngược cho từng phép biến đổi và cho một dãy phép biến đổi;
- phân biệt phép biến đổi trên hàng hợp lệ với các phép biến đổi làm thay đổi tập nghiệm (như nhân hàng với 0 hay đổi cột).

</div>

## 1. Bài toán mở đầu

Khi giải hệ $x + y = 5$, $2x - y = 1$ ở phổ thông, ta thường thực hiện ba thao tác quen thuộc: đổi chỗ hai phương trình, nhân một phương trình với một số khác 0, hoặc cộng một bội của phương trình này vào phương trình khác. Chẳng hạn, lấy phương trình thứ hai trừ đi hai lần phương trình thứ nhất ta được $-3y = -9$, suy ra $y = 3$ rồi $x = 2$.

Tuy nhiên, nếu ta bất cẩn nhân một phương trình với 0, hay cộng hai phương trình *đồng thời* bằng các hàng cũ, hệ mới thu được có thể bỗng dưng sinh thêm vô số nghiệm giả.

**Câu hỏi:** Vì sao ba thao tác cơ bản nói trên luôn giữ nguyên hoàn toàn tập nghiệm (không làm mất nghiệm cũ, không sinh thêm nghiệm lạ), và từ đây làm sao ta thao tác trực tiếp trên bảng số $[A \mid b]$ thay vì chép lại toàn bộ hệ?

## 2. Trực giác và Khám phá

Theo cách nhìn theo hàng ở Bài 02-01, mỗi hàng của ma trận mở rộng $[A \mid b]$ biểu diễn một đường thẳng (trong $\mathbb{R}^2$) hoặc một mặt phẳng (trong $\mathbb{R}^3$). Khi thực hiện một phép biến đổi trên hàng, ta đang thay thế các đường thẳng cũ bằng các đường thẳng mới, nhưng *vẫn đi qua đúng giao điểm cũ*:

- **Đổi chỗ hai hàng ($R_i \leftrightarrow R_j$):** Chỉ thay đổi thứ tự viết các phương trình, không làm đổi một đường thẳng nào.
- **Nhân một hàng với số $c \ne 0$ ($R_i \to c R_i$):** Phương trình mới mô tả chính đường thẳng (hoặc mặt phẳng) cũ. Điều kiện $c \ne 0$ là bắt buộc: nhân với $0$ biến đường thẳng thành $0 = 0$ (cả mặt phẳng), làm tập nghiệm phình to ra.
- **Cộng bội của một hàng vào hàng khác ($R_i \to R_i + c R_j$):** Về hình học, đường thẳng mới là một đường thẳng khác *xoay quanh giao điểm cố định* của hai đường ban đầu. Sau khi biến đổi, hai đường mới cắt nhau vuông góc với các trục (như $x = 2$ và $y = 3$), giúp ta đọc ngay nghiệm.

Điểm chính khiến tập nghiệm bất biến là **tính khả nghịch**: mọi phép biến đổi sơ cấp đều có thể đi ngược lại được bằng một phép biến đổi cùng loại, nên không có thông tin nào bị mất đi.

### Video ngắn: 3 phép biến đổi sơ cấp trên hàng & Bảo toàn tập nghiệm

{% include reel.html src="la-0202-row-operations.mp4" caption="Video dài 3 phút 04 giây: Minh hoạ hình học đường thẳng xoay quanh giao điểm cố định khi khử hàng, biến đổi [A | b] về dạng đọc ngay ra nghiệm, tính khả nghịch của 3 phép biến đổi và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=swap" title="Minh hoạ: khử Gauss từng bước" description="Bấm ▶ để thực hiện từng phép biến đổi sơ cấp trên hàng, với phân số chính xác." height="680px" %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép biến đổi sơ cấp trên hàng).** Trên một ma trận, ba phép sau gọi là *phép biến đổi sơ cấp trên hàng*:

1. **Đổi chỗ** hai hàng $i$ và $j$, ký hiệu $R_i \leftrightarrow R_j$.
2. **Nhân** hàng $i$ với một hằng số $c \ne 0$, ký hiệu $R_i \to c R_i$.
3. **Cộng** vào hàng $i$ một bội $c$ của hàng $j$ ($j \ne i$), ký hiệu $R_i \to R_i + c R_j$.

Hai ma trận cùng cỡ gọi là *tương đương hàng* (ký hiệu $A \sim B$) nếu có thể biến ma trận này thành ma trận kia bằng một dãy hữu hạn phép biến đổi sơ cấp trên hàng.
</div>

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Mỗi phép đều có phép ngược).** Mỗi phép biến đổi sơ cấp trên hàng có thể đảo ngược bằng đúng một phép biến đổi sơ cấp cùng loại:

- $R_i \leftrightarrow R_j$ ngược với chính nó ($R_i \leftrightarrow R_j$);
- $R_i \to c R_i$ ($c \ne 0$) ngược với $R_i \to \tfrac1c R_i$;
- $R_i \to R_i + c R_j$ ($j \ne i$) ngược với $R_i \to R_i - c R_j$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hai trường hợp đầu là hiển nhiên. Với trường hợp thứ ba: phép $R_i \to R_i + cR_j$ giữ nguyên hàng $j$ không đổi, nên sau đó lấy hàng $i$ mới trừ đi $c$ lần hàng $j$ (vẫn giữ nguyên) sẽ khôi phục hàng $i$ về đúng giá trị ban đầu.
</div>

Từ Bổ đề 1, ta chứng minh được định lý trung tâm cho phép ta thoải mái biến đổi ma trận mở rộng $[A \mid b]$ mà không làm thay đổi tập nghiệm.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bảo toàn tập nghiệm).** Nếu hai ma trận mở rộng $[A \mid b]$ và $[A' \mid b']$ tương đương hàng thì hai hệ phương trình tuyến tính tương ứng có cùng tập nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bằng quy nạp theo số bước biến đổi, ta chỉ cần xét trường hợp biến đổi qua đúng một phép sơ cấp. Gọi $S$ là tập nghiệm của hệ cũ $[A \mid b]$ và $S'$ là tập nghiệm của hệ mới $[A' \mid b']$.

- *Chứng minh $S \subseteq S'$:* Lấy bất kỳ $x \in S$. Mỗi phương trình của hệ mới là một phương trình cũ (phép 1), hoặc $c$ lần một phương trình cũ (phép 2), hoặc tổng của phương trình $i$ với $c$ lần phương trình $j$ (phép 3). Vì $x$ thoả mọi phương trình cũ, nó cũng thoả mọi phương trình mới: chẳng hạn với phép 3, nếu $r_i \cdot x = b_i$ và $r_j \cdot x = b_j$ thì $(r_i + c r_j)\cdot x = b_i + c b_j$. Vậy $x \in S'$.
- *Chứng minh $S' \subseteq S$:* Theo Bổ đề 1, hệ cũ $[A \mid b]$ nhận được từ hệ mới $[A' \mid b']$ bằng một phép biến đổi sơ cấp trên hàng. Áp dụng lập luận vừa rồi theo chiều ngược lại, mọi $x \in S'$ đều thuộc $S$.

Vậy $S = S'$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.** Định lý 1 chỉ áp dụng cho phép biến đổi trên **hàng** của ma trận mở rộng. Phép biến đổi trên cột (ví dụ đổi chỗ hai cột hệ số của $A$) làm hoán đổi vai trò của các ẩn $x_i$ và $x_j$, nên làm thay đổi tập nghiệm nếu không ghi chú việc đổi tên ẩn; còn đổi cột vế phải $b$ với một cột của $A$ thì hoàn toàn phá hỏng hệ.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải hệ hoàn toàn trên ma trận mở rộng).** Hệ mở đầu $x + y = 5$, $2x - y = 1$ viết bằng ma trận mở rộng và khử từng bước:

$$
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 2 & -1 & 1 \end{array}\right]
\xrightarrow{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & -3 & -9 \end{array}\right]
\xrightarrow{R_2 \to -\frac13 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 2 \\ 0 & 1 & 3 \end{array}\right].
$$

Ma trận cuối đọc ngay ra nghiệm $x = 2$, $y = 3$. Theo cách nhìn hàng, mỗi bước thay hai đường thẳng bằng hai đường thẳng khác *cùng đi qua điểm $(2, 3)$*; bước cuối cùng cho hai đường $x = 2$ và $y = 3$, song song với hai trục tọa độ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cần đổi chỗ hàng).** Hệ $2y = 4$, $x + y = 3$ có hệ số của $x$ ở hàng đầu bằng 0. Ta đổi chỗ hai hàng trước để đưa hệ số khác 0 lên vị trí đầu:

$$
\left[\begin{array}{rr|r} 0 & 2 & 4 \\ 1 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \leftrightarrow R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 2 & 4 \end{array}\right]
\xrightarrow{R_2 \to \frac12 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 1 & 2 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 1 \\ 0 & 1 & 2 \end{array}\right],
$$

cho nghiệm duy nhất $x = 1$, $y = 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép biến đổi sai làm mất thông tin).** Từ hệ $x + y = 2$, $x - y = 0$ (có nghiệm duy nhất $(1, 1)$), nếu "nhân hàng 2 với 0" ta thu được hệ chỉ còn $x + y = 2$ và $0 = 0$, có vô số nghiệm như $(2, 0)$ hay $(0, 2)$. Đó là lý do phép loại 2 bắt buộc $c \ne 0$.
</div>

## 5. Ứng dụng

**Phân tích mạch điện và phần mềm giải hệ phương trình.** Trong kỹ thuật điện, định luật Kirchhoff về dòng điện tại các nút và điện áp trên các vòng khép kín tạo thành một hệ phương trình tuyến tính. Một vi mạch thực tế có thể chứa hàng nghìn đến hàng triệu ẩn (điện thế tại các nút). Các phần mềm mô phỏng mạch (như SPICE) không tìm mẹo giải riêng cho từng mạch mà lặp lại đúng ba phép biến đổi sơ cấp trên hàng theo một trình tự cố định (thuật toán khử Gauss ở Bài 02-03). Định lý 1 bảo đảm rằng dù phải thực hiện hàng triệu bước biến đổi, kết quả cuối cùng vẫn giữ nguyên tập nghiệm của mạch ban đầu (bỏ qua sai số làm tròn, xem Bài 02-06).

## 6. Bài tập và mở rộng

### Tầng 1: Cơ bản — Nhận biết & Tính toán trực tiếp

**Bài 01-01.** Cho ma trận mở rộng $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 2 & 1 & 11 \end{array}\right]$. Thực hiện lần lượt $R_2 \to R_2 - 2R_1$, sau đó $R_2 \to \tfrac15 R_2$, rồi $R_1 \to R_1 + 2R_2$, và đọc nghiệm của hệ.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $R_2 \to R_2 - 2R_1$: $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 0 & 5 & 5 \end{array}\right]$.
- $R_2 \to \tfrac15 R_2$: $\left[\begin{array}{rr|r} 1 & -2 & 3 \\ 0 & 1 & 1 \end{array}\right]$.
- $R_1 \to R_1 + 2R_2$: $\left[\begin{array}{rr|r} 1 & 0 & 5 \\ 0 & 1 & 1 \end{array}\right]$.
Nghiệm là $(x_1, x_2) = (5, 1)$.

</details>

**Bài 01-02.** Viết phép biến đổi ngược của mỗi phép biến đổi sơ cấp sau: (a) $R_1 \leftrightarrow R_3$; (b) $R_2 \to -4 R_2$; (c) $R_3 \to R_3 + \tfrac32 R_1$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

(a) $R_1 \leftrightarrow R_3$; (b) $R_2 \to -\tfrac14 R_2$; (c) $R_3 \to R_3 - \tfrac32 R_1$.

</details>

### Tầng 2: Thông hiểu — Kết nối khái niệm

**Bài 02-01.** Một bạn học sinh thực hiện dãy phép biến đổi gồm: bước 1 là $R_2 \to R_2 - 2R_1$, bước 2 là $R_1 \to 3R_1$, bước 3 là $R_1 \leftrightarrow R_2$. Hãy viết dãy phép biến đổi ngược đưa ma trận kết quả quay lại ma trận ban đầu (chú ý thứ tự).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Phải đảo ngược theo thứ tự từ cuối lên đầu:
1. $R_1 \leftrightarrow R_2$;
2. $R_1 \to \tfrac13 R_1$;
3. $R_2 \to R_2 + 2R_1$.

</details>

**Bài 02-02.** Giải thích ngắn gọn: nếu ta đổi chỗ hai cột của phần hệ số $A$ trong ma trận mở rộng $[A \mid b]$, tập nghiệm của hệ có giữ nguyên không? Nếu không, tập nghiệm thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Tập nghiệm không giữ nguyên. Đổi chỗ cột $j$ và cột $k$ của $A$ tương ứng với việc đổi tên ẩn $x_j$ và $x_k$. Mọi nghiệm $(x_1, \dots, x_j, \dots, x_k, \dots, x_n)$ của hệ cũ sẽ biến thành $(x_1, \dots, x_k, \dots, x_j, \dots, x_n)$ trong hệ mới.

</details>

### Tầng 3: Vận dụng — Giải quyết vấn đề

**Bài 03-01.** Chỉ dùng các phép biến đổi sơ cấp trên hàng trên ma trận mở rộng, hãy giải hệ:
$$
\begin{cases}
x + 2y - z = 3, \\
2x + 5y + z = 11, \\
-x - y + 4z = 3.
\end{cases}
$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ma trận mở rộng $\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 2 & 5 & 1 & 11 \\ -1 & -1 & 4 & 3 \end{array}\right]$.
- $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 + R_1$: $\left[\begin{array}{rrr|r} 1 & 2 & -1 & 3 \\ 0 & 1 & 3 & 5 \\ 0 & 1 & 3 & 6 \end{array}\right]$.
- $R_3 \to R_3 - R_2$: hàng 3 thành $(0, 0, 0 \mid 1)$, tương ứng phương trình $0 = 1$. Hệ **vô nghiệm**.

</details>

**Bài 03-02.** Tìm điều kiện của $k$ để hai ma trận $\begin{bmatrix} 1 & 3 \\ 2 & k \end{bmatrix}$ và $\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$ tương đương hàng với nhau.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thực hiện $R_2 \to R_2 - 2R_1$ trên ma trận đầu cho $\begin{bmatrix} 1 & 3 \\ 0 & k - 6 \end{bmatrix}$.
- Nếu $k \ne 6$: chia hàng 2 cho $k - 6$ sẽ thu được $\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$, nên hai ma trận tương đương hàng.
- Nếu $k = 6$: hàng 2 toàn số 0, mọi phép biến đổi hàng tiếp theo không thể làm hàng 2 khác 0, nên không tương đương hàng.
Vậy điều kiện là $k \ne 6$.

</details>

### Tầng 4: Phân tích & Chứng minh

**Bài 04-01.** Chứng minh rằng phép cộng một bội của hàng $j$ vào hàng $i$ ($R_i \to R_i + c R_j$ với $j \ne i$) bảo toàn tính chất: nếu hai ma trận $A$ và $B$ tương đương hàng và $A$ có một hàng toàn số $0$, liệu $B$ có nhất thiết phải có một hàng toàn số $0$ không? Giải thích hoặc chứng minh.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

**Không nhất thiết** theo nghĩa vị trí hàng cố định, nhưng **có** nếu xét theo tổng số hàng độc lập (hoặc thực chất $B$ không bắt buộc giữ nguyên hàng $0$ nếu ta cộng hàng khác $0$ vào hàng $0$: ví dụ $\begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix} \xrightarrow{R_2 \to R_2 + R_1} \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$ không còn hàng nào toàn số $0$ nữa!). Tuy nhiên, ở Bài 02-04 ta sẽ thấy hai ma trận tương đương hàng luôn có cùng *hạng*, nên từ $B$ ta luôn biến đổi hàng được về một ma trận có hàng toàn số $0$.

</details>

### Tầng 5: Mở rộng & Lập trình

**Bài 05-01.** Hãy viết ba hàm Python nhỏ `swap_rows(M, i, j)`, `scale_row(M, i, c)` (kiểm tra `c != 0`), và `add_row_multiple(M, i, j, c)` dùng `fractions.Fraction` (hoặc `numpy.ndarray` kiểu `float`) sao cho không làm thay đổi ma trận gốc (trả về bản sao hoặc kiểm soát rõ ràng). Thử nghiệm trên hệ của Bài 01-01 và viết hàm kiểm tra tính khả nghịch bằng cách áp dụng dãy phép biến đổi ngược để thu lại đúng ma trận ban đầu.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Áp dụng lần lượt $R_2 \to R_2 - 3R_1$ rồi $R_1 \leftrightarrow R_2$ cho $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Sau bước một: $\begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}$. Sau bước hai: $\begin{bmatrix} 0 & -2 \\ 1 & 2 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Tìm phép biến đổi ngược của dãy ở Bài tập 1 (theo đúng thứ tự).

<details>
<summary>Đáp án</summary>

Làm ngược từ cuối: $R_1 \leftrightarrow R_2$, rồi $R_2 \to R_2 + 3R_1$.

</details>

**Bài tập 3 (vận dụng).** Giải hệ $x + 2y = 4$, $3x + 5y = 7$ chỉ bằng phép biến đổi trên ma trận mở rộng, ghi rõ mỗi bước.

<details>
<summary>Đáp án</summary>

$R_2 \to R_2 - 3R_1$: hàng hai thành $(0, -1 \mid -5)$; $R_2 \to -R_2$: $(0, 1 \mid 5)$; $R_1 \to R_1 - 2R_2$: $(1, 0 \mid -6)$. Nghiệm $x = -6$, $y = 5$.

</details>

**Bài tập 4 (vận dụng).** Phép "$R_1 \to R_1 + R_2$ và đồng thời $R_2 \to R_2 + R_1$" (cả hai dùng hàng cũ) có giữ tập nghiệm không? Thử với $x + y = 1$, $-x - y = -1$.

<details>
<summary>Đáp án</summary>

Không nhất thiết. Ở ví dụ, cả hai hàng mới đều là $0 = 0$, tập nghiệm từ một đường thẳng thành cả mặt phẳng. Đây không phải một dãy phép biến đổi sơ cấp, vì bước thứ hai phải dùng hàng 1 *đã đổi*.

</details>

**Bài tập 5 (nâng cao).** Chứng minh phép đổi chỗ $R_1 \leftrightarrow R_2$ có thể thực hiện bằng các phép loại 2 và loại 3. (Gợi ý: $R_1 \to R_1 + R_2$, $R_2 \to R_2 - R_1$, ...)

<details>
<summary>Đáp án</summary>

Với hai hàng $u, v$: $R_1 \to R_1 + R_2$ cho $(u + v, v)$; $R_2 \to R_2 - R_1$ cho $(u + v, -u)$; $R_1 \to R_1 + R_2$ cho $(v, -u)$; $R_2 \to -R_2$ cho $(v, u)$.

</details>

**Bài tập 6 (cơ bản).** Cho ma trận $\begin{bmatrix} 2 & 4 & -2 \\ 1 & 3 & 5 \end{bmatrix}$. Thực hiện lần lượt $R_1 \to \tfrac12 R_1$, rồi $R_2 \to R_2 - R_1$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Sau $R_1 \to \tfrac12 R_1$: $\begin{bmatrix} 1 & 2 & -1 \\ 1 & 3 & 5 \end{bmatrix}$.
Sau $R_2 \to R_2 - R_1$: $\begin{bmatrix} 1 & 2 & -1 \\ 0 & 1 & 6 \end{bmatrix}$.

</details>

**Bài tập 7 (cơ bản).** Tìm phép biến đổi hàng sơ cấp biến $A = \begin{bmatrix} 1 & 3 \\ 4 & 10 \end{bmatrix}$ thành $B = \begin{bmatrix} 1 & 3 \\ 0 & -2 \end{bmatrix}$, rồi tìm phép biến đổi ngược biến $B$ thành $A$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Từ $A$ sang $B$: $R_2 \to R_2 - 4R_1$.
- Từ $B$ sang $A$: $R_2 \to R_2 + 4R_1$.

</details>

**Bài tập 8 (vận dụng).** Hai ma trận $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 7 \end{bmatrix}$ và $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$ có tương đương hàng với nhau không? Chứng minh.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Có. Từ ma trận đầu: $R_2 \to R_2 - 2R_1$ cho $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 1 \end{bmatrix}$, rồi $R_1 \to R_1 - 2R_2$ cho $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$.

</details>

**Bài tập 9 (vận dụng).** Giải thích vì sao phép $R_2 \to 0 \cdot R_2$ **không** phải là phép biến đổi sơ cấp trên hàng. Cho ví dụ hai hệ có tập nghiệm khác nhau nếu cho phép phép biến đổi này.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Phép loại 2 yêu cầu nhân hàng với hằng số $c \ne 0$ để phép biến đổi khả nghịch. Nếu nhân hàng với $0$, thông tin của phương trình bị xoá mất và không thể khôi phục. Ví dụ: hệ $x = 1, y = 2$ có nghiệm duy nhất $(1, 2)$, nhưng sau $R_2 \to 0 \cdot R_2$ thành $x = 1, 0 = 0$, có vô số nghiệm $(1, t)$.

</details>

**Bài tập 10 (vận dụng).** Dùng các phép biến đổi sơ cấp trên hàng để giải hệ:
$$\begin{cases} x + y + z = 6, \\ 2y + 5z = -4, \\ 2x + 5y - z = 27. \end{cases}$$

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Viết ma trận mở rộng $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 2 & 5 & -4 \\ 2 & 5 & -1 & 27 \end{array}\right]$.
- $R_3 \to R_3 - 2R_1$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 2 & 5 & -4 \\ 0 & 3 & -3 & 15 \end{array}\right]$.
- $R_3 \to \tfrac13 R_3$ rồi $R_2 \leftrightarrow R_3$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & 5 \\ 0 & 2 & 5 & -4 \end{array}\right]$.
- $R_3 \to R_3 - 2R_2$: $\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & 5 \\ 0 & 0 & 7 & -14 \end{array}\right]$.
Suy ra $z = -2$, $y = 5 + z = 3$, $x = 6 - y - z = 5$. Nghiệm là $(5, 3, -2)$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng quan hệ "tương đương hàng" ($A \sim B$ nếu biến đổi được $A$ thành $B$ bằng hữu hạn phép biến đổi sơ cấp trên hàng) là một quan hệ tương đương trên tập các ma trận cỡ $m \times n$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- **Phản xạ:** $A \sim A$ qua $0$ phép biến đổi (hoặc $R_1 \to 1 \cdot R_1$).
- **Đối xứng:** Mỗi phép biến đổi sơ cấp đều có phép ngược cùng là phép biến đổi sơ cấp; nếu $E_k \cdots E_1$ biến $A$ thành $B$, thì dãy nghịch đảo theo thứ tự ngược lại biến $B$ thành $A$.
- **Bắc cầu:** Nếu $A \to B$ qua $p$ phép và $B \to C$ qua $q$ phép, nối hai dãy lại ta biến $A \to C$ qua $p + q$ phép.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ba phép biến đổi sơ cấp trên hàng: đổi chỗ hai hàng ($R_i \leftrightarrow R_j$), nhân một hàng với số khác 0 ($R_i \to c R_i$, $c \ne 0$), cộng bội của một hàng vào hàng khác ($R_i \to R_i + c R_j$).
- Mỗi phép biến đổi sơ cấp đều có phép ngược cùng loại.
- Hai ma trận mở rộng tương đương hàng cho hai hệ phương trình có cùng tập nghiệm (Định lý 1).
- Phép nhân với $0$, phép biến đổi đồng thời dùng hàng cũ, hoặc phép biến đổi cột không bảo toàn tập nghiệm như trên.
</div>
