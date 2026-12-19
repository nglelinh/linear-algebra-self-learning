---
layout: post
title: "Các phép toán trên ma trận"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Cộng ma trận, nhân với số, tích ma trận với vector và cách viết hệ Ax = b, nhân hai ma trận và chuyển vị; khi nào các phép toán xác định và các tính chất cơ bản."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- cộng hai ma trận, nhân ma trận với một số, nhân hai ma trận và lấy chuyển vị;
- tính tích ma trận với vector $Ax$ theo cột và theo hàng, và viết một hệ phương trình của Chương 2 dưới dạng $Ax = b$;
- kiểm tra cỡ của hai ma trận để biết phép nhân có xác định không và kết quả có cỡ nào;
- dùng các tính chất kết hợp, phân phối của phép nhân ma trận, và giải thích vì sao phép nhân ma trận không giao hoán.

</div>

## 1. Bài toán mở đầu

Một lớp có ba sinh viên. Điểm chuyên cần, giữa kỳ, cuối kỳ của họ được ghi thành bảng

$$
G = \begin{bmatrix} 8 & 7 & 9 \\ 6 & 9 & 7 \\ 10 & 8 & 6 \end{bmatrix}
$$

(mỗi hàng là một sinh viên). Trọng số của ba cột điểm là $20\%$, $30\%$, $50\%$, ghi thành vector $w = (0.2, 0.3, 0.5)$. Điểm tổng kết của sinh viên thứ nhất là $8 \cdot 0.2 + 7 \cdot 0.3 + 9 \cdot 0.5 = 8.2$, tức tích vô hướng của hàng 1 với $w$. Làm vậy cho cả ba hàng chính là tính $Gw = (8.2,\ 7.4,\ 7.4)$.

Nếu khoa muốn thử thêm một cách tính điểm thứ hai với bộ trọng số mới $w_2 = (0.1, 0.4, 0.5)$, làm thế nào để tính điểm của cả ba sinh viên theo cả hai phương án chỉ trong một phép toán duy nhất?

**Câu hỏi:** Phép nhân giữa bảng số $G$ và bảng trọng số $W = [w_1 \ w_2]$ cần được định nghĩa như thế nào để mỗi phần tử kết quả mang đúng ý nghĩa điểm tổng kết, và phép toán mới này giữ lại hay đánh mất những tính chất đại số quen thuộc nào của số thực?

## 2. Trực giác và Khám phá

Nếu xem mỗi bảng số là một đối tượng đại số gọi là *ma trận*, thì các phép toán trên chúng chia làm hai nhóm rất khác nhau:

- **Nhóm "từng phần tử" (cộng và nhân với số):** Giống hệt phép toán trên vector ở Chương 1. Hai bảng cùng kích thước thì cộng từng ô tương ứng; nhân bảng với một số $c$ thì nhân mọi ô với $c$. Thực chất, một ma trận cỡ $m \times n$ khi cộng hay nhân với số chỉ là một vector dài có $mn$ thành phần.
- **Nhóm "tích hợp tuyến tính" (nhân ma trận với vector và nhân hai ma trận):** Khi tính $Gw$, ta không nhân từng ô mà lấy *tích vô hướng* giữa từng hàng của $G$ với cột $w$. Cũng có thể nhìn ngược lại: $Ax$ là tổ hợp tuyến tính các cột của $A$ với trọng số là các thành phần của $x$. Khi ghép nhiều vector $w_1, w_2$ thành ma trận $W$, phép nhân $GW$ thực chất là tính song song nhiều tích ma trận–vector $[Gw_1 \ Gw_2]$.

Vì tích $AB$ phụ thuộc vào ghép cặp hàng của $A$ với cột của $B$, kích thước phải khớp nhau theo quy tắc "số cột bên trái bằng số hàng bên phải": $(m \times n)(n \times p) = (m \times p)$. Cũng vì vai trò hàng (bên trái) và cột (bên phải) không đối xứng, $AB$ và $BA$ nói chung không bằng nhau, thậm chí có thể một tích xác định còn tích kia thì không.

### Minh họa tương tác

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=add" title="Minh hoạ: các phép toán trên ma trận" description="Sửa A, B; chọn A + B, k·A, Aᵀ hoặc A·B và di chuột vào ô kết quả." height="560px" %}

### Video ngắn: Phép toán ma trận — ghép hàng với cột

{% include reel.html src="la-0301-matrix-operations.mp4" caption="Quy tắc kích thước, tích vô hướng hàng-cột với C(2×3)·D(3×2), nhân ma trận với vector, phép chứng minh AB ≠ BA và bẫy đảo thứ tự chuyển vị (AB)ᵀ = BᵀAᵀ (3 phút 09 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận).** Một *ma trận cỡ $m \times n$* là bảng số có $m$ hàng và $n$ cột. Phần tử ở hàng $i$, cột $j$ của $A$ ký hiệu $a_{ij}$ hoặc $(A)_{ij}$. Hai ma trận bằng nhau khi cùng cỡ và mọi phần tử tương ứng bằng nhau. Ma trận cỡ $n \times n$ gọi là *ma trận vuông cấp $n$*.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cộng và nhân với số).** Với $A, B$ cùng cỡ $m \times n$ và số $c$:

$$
(A + B)_{ij} = a_{ij} + b_{ij}, \qquad (cA)_{ij} = c\, a_{ij}.
$$

Ma trận không $0$ có mọi phần tử bằng 0. *Ma trận đơn vị* $I_n$ là ma trận vuông cấp $n$ có các phần tử trên đường chéo chính bằng 1, các phần tử khác bằng 0.
</div>

Hai phép toán này làm theo từng phần tử, giống phép toán trên vector, nên chúng thoả đúng tám tính chất của Định lý 1, Bài 01-01.

Ở Chương 2, ma trận mở rộng $[A \mid b]$ chỉ là bảng ghi hệ số. Định nghĩa dưới đây biến vế trái của hệ phương trình thành một tích.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Tích ma trận với vector).** Cho ma trận $A$ cỡ $m \times n$ với các cột $a_1, \dots, a_n \in \mathbb{R}^m$ và $x \in \mathbb{R}^n$. Ta định nghĩa

$$
Ax = x_1 a_1 + x_2 a_2 + \cdots + x_n a_n .
$$
</div>

Thành phần thứ $i$ của $Ax$ là $a_{i1}x_1 + \cdots + a_{in}x_n$, tức tích vô hướng của hàng $i$ của $A$ với $x$. Vậy $Ax$ có hai cách tính: theo cột (tổ hợp các cột) và theo hàng (các tích vô hướng). Đây đúng là hai cách nhìn hệ phương trình ở [Bài 02-01]({{ site.baseurl }}/contents/vi/chapter02/02_01_He_Phuong_Trinh_Tuyen_Tinh/).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hệ phương trình là $Ax = b$).** Hệ có ma trận mở rộng $[A \mid b]$ chính là phương trình $Ax = b$: vector $x$ là nghiệm của hệ khi và chỉ khi $Ax = b$. Đặc biệt, hệ thuần nhất ở [Bài 02-05]({{ site.baseurl }}/contents/vi/chapter02/02_05_He_Thuan_Nhat_Va_Nghiem_Tong_Quat/) là $Ax = 0$, và $\operatorname{Nul} A = \{x : Ax = 0\}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Thành phần thứ $i$ của $Ax$ là vế trái của phương trình thứ $i$. Vậy $Ax = b$ khi và chỉ khi mọi phương trình đều đúng.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính tuyến tính).** Với mọi $x, y \in \mathbb{R}^n$ và số $c, d$: $A(cx + dy) = c\,Ax + d\,Ay$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo Định nghĩa 3, $A(cx + dy) = \sum_j (c x_j + d y_j) a_j = c \sum_j x_j a_j + d \sum_j y_j a_j$, dùng Định lý 1 của Bài 01-01.
</div>

Với cách viết mới, các kết quả của Chương 2 gọn hơn nhiều. Định lý 2 của Bài 02-01 (không có đúng hai nghiệm) chỉ còn một dòng: nếu $Au = Av = b$ thì $A\big((1 - t)u + tv\big) = (1 - t)b + tb = b$. Định lý 3 của Bài 02-05 thành: nếu $Ax_p = b$ thì mọi nghiệm của $Ax = b$ có dạng $x_p + x_h$ với $Ax_h = 0$. Từ đây về sau, khóa học viết hệ phương trình là $Ax = b$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Tích hai ma trận).** Cho $A$ cỡ $m \times n$ và $B$ cỡ $n \times p$. Tích $AB$ là ma trận cỡ $m \times p$ với

$$
(AB)_{ij} = a_{i1} b_{1j} + a_{i2} b_{2j} + \cdots + a_{in} b_{nj} = \sum_{k=1}^{n} a_{ik} b_{kj} .
$$

Nói cách khác, phần tử $(i, j)$ của $AB$ là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$.
</div>

Phép nhân chỉ xác định khi **số cột của $A$ bằng số hàng của $B$**. Quy tắc nhớ: $(m \times n)(n \times p) = (m \times p)$; hai số ở giữa phải bằng nhau và "triệt tiêu". Với $p = 1$, $B$ là một vector cột và $AB$ chính là tích ma trận với vector ở Định nghĩa 3. Hơn nữa, cột $j$ của $AB$ bằng $A$ nhân với cột $j$ của $B$: $AB = [A b_1 \ \cdots \ A b_p]$ (Bài 03-02 khai thác điều này).

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Tính chất của phép nhân).** Với các ma trận có cỡ phù hợp và số $c$:

1. $(AB)C = A(BC)$ (kết hợp);
2. $A(B + C) = AB + AC$ và $(A + B)C = AC + BC$ (phân phối);
3. $c(AB) = (cA)B = A(cB)$;
4. $I_m A = A = A I_n$ với $A$ cỡ $m \times n$.

Nói chung $AB \ne BA$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta chứng minh tính kết hợp; các tính chất còn lại kiểm tra trực tiếp từ định nghĩa. Phần tử $(i, l)$ của $(AB)C$ là

$$
\sum_{j} (AB)_{ij} c_{jl} = \sum_j \sum_k a_{ik} b_{kj} c_{jl},
$$

còn phần tử $(i, l)$ của $A(BC)$ là $\sum_k a_{ik} (BC)_{kl} = \sum_k \sum_j a_{ik} b_{kj} c_{jl}$. Hai tổng kép gồm cùng các số hạng, chỉ khác thứ tự cộng, nên bằng nhau.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.** Hai điều quen thuộc với số thực bị sai với ma trận:

- $AB = 0$ không kéo theo $A = 0$ hoặc $B = 0$. Ví dụ $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = 0$.
- $(A + B)^2 = A^2 + AB + BA + B^2$, khác $A^2 + 2AB + B^2$ khi $AB \ne BA$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 5 (Chuyển vị).** *Chuyển vị* của $A$ cỡ $m \times n$ là ma trận $A^T$ cỡ $n \times m$ với $(A^T)_{ij} = a_{ji}$: hàng của $A$ thành cột của $A^T$.
</div>

Tích vô hướng viết được bằng chuyển vị: $x \cdot y = x^T y$ khi $x, y$ là vector cột. Các tính chất của chuyển vị, trong đó có $(AB)^T = B^T A^T$, sẽ được trình bày ở Bài 03-05.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tích ma trận với vector).** Với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 0 & -1 \end{bmatrix}$ và $x = (2, -1)$: theo cột, $Ax = 2(1, 3, 0) - (2, 4, -1) = (0, 2, 1)$; theo hàng, $1\cdot 2 + 2 \cdot(-1) = 0$, $3 \cdot 2 + 4 \cdot (-1) = 2$, $0 \cdot 2 + (-1)(-1) = 1$. Hai cách cho cùng kết quả.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (nhân hai ma trận và chuyển vị).** Cho $C = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{bmatrix}$ (cỡ $2 \times 3$) và $D = \begin{bmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{bmatrix}$ (cỡ $3 \times 2$). Khi đó $CD$ có cỡ $2 \times 2$:

$$
CD = \begin{bmatrix} 1\cdot3 + 0\cdot2 + 2\cdot1 & 1\cdot1 + 0 + 0 \\ -3 + 6 + 1 & -1 + 3 + 0 \end{bmatrix} = \begin{bmatrix} 5 & 1 \\ 4 & 2 \end{bmatrix},
$$

còn $DC$ có cỡ $3 \times 3$:

$$
DC = \begin{bmatrix} 2 & 3 & 7 \\ 1 & 3 & 5 \\ 1 & 0 & 2 \end{bmatrix}.
$$

$CD$ và $DC$ thậm chí không cùng cỡ. Chuyển vị của $C$ là $C^T = \begin{bmatrix} 1 & -1 \\ 0 & 3 \\ 2 & 1 \end{bmatrix}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (không giao hoán).** Với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$:

$$
AB = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}, \qquad BA = \begin{bmatrix} 23 & 34 \\ 31 & 46 \end{bmatrix}.
$$

Hai ma trận vuông cùng cấp nhưng $AB \ne BA$. Bài 03-02 giải thích bằng hình học: nhân ma trận là làm hai phép biến đổi nối tiếp nhau, và thứ tự làm quan trọng.
</div>

## 5. Ứng dụng

Quay lại bài toán mở đầu: khoa thử hai cách tính điểm với $w_1 = (0.2, 0.3, 0.5)$ và $w_2 = (0.1, 0.4, 0.5)$. Ghép thành $W = [w_1 \ w_2]$ cỡ $3 \times 2$. Tích $GW$ cỡ $3 \times 2$ cho điểm của cả 3 sinh viên theo cả 2 cách trong một phép tính:

$$
GW = \begin{bmatrix} 8 & 7 & 9 \\ 6 & 9 & 7 \\ 10 & 8 & 6 \end{bmatrix} \begin{bmatrix} 0.2 & 0.1 \\ 0.3 & 0.4 \\ 0.5 & 0.5 \end{bmatrix} = \begin{bmatrix} 8.2 & 8.1 \\ 7.4 & 7.7 \\ 7.4 & 7.2 \end{bmatrix}.
$$

Trong khoa học dữ liệu và học máy, phép nhân ma trận xuất hiện ở quy mô lớn:

- **Hệ thống gợi ý phim:** Ma trận "người dùng × đặc điểm" (thích hành động bao nhiêu, thích hài bao nhiêu, ...) nhân với ma trận "đặc điểm × phim" cho ma trận "người dùng × phim" dự đoán mức yêu thích.
- **Mạng nơ-ron sâu:** Một lớp kết nối đầy đủ (fully connected layer) biến đổi một lô dữ liệu đầu vào $X$ bằng phép nhân ma trận $XW + b$ (xem khóa Học sâu, Chương 02).

## 6. Bài tập và mở rộng

**Tầng 1 — Nhận biết & Tính toán cơ bản.** Cho $A = \begin{bmatrix} 2 & -1 \\ 0 & 3 \\ 1 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 2 & 0 \\ -1 & 1 & 3 \end{bmatrix}$. Xác định cỡ của $AB$, $BA$, $A^T + B$ (nếu có) và tính các ma trận xác định.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $A$ cỡ $3 \times 2$, $B$ cỡ $2 \times 3$. Do đó $AB$ cỡ $3 \times 3$, $BA$ cỡ $2 \times 2$, và $A^T + B$ cỡ $2 \times 3$ đều xác định.
- $AB = \begin{bmatrix} 3 & 3 & -3 \\ -3 & 3 & 9 \\ -3 & 6 & 12 \end{bmatrix}$, $BA = \begin{bmatrix} 2 & 5 \\ 1 & 16 \end{bmatrix}$, $A^T + B = \begin{bmatrix} 3 & 2 & 1 \\ 0 & 4 & 7 \end{bmatrix}$.

</details>

**Tầng 2 — Hiểu bản chất & Giải thích.** Không nhân hết cả ma trận, chỉ từ ý nghĩa của tích ma trận với vector, hãy giải thích vì sao nếu hai cột của $A$ giống hệt nhau thì hệ $Ax = 0$ chắc chắn có nghiệm khác không, và viết ra một nghiệm như vậy.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Nếu cột $i$ và cột $j$ ($i \ne j$) của $A$ bằng nhau ($a_i = a_j$), ta chọn vector $x$ có $x_i = 1$, $x_j = -1$ và mọi thành phần khác bằng $0$. Theo Định nghĩa 3, $Ax = 1\cdot a_i + (-1)\cdot a_j = 0$, nhưng $x \ne 0$.

</details>

**Tầng 3 — Vận dụng tổng hợp.** Một nhà máy sản xuất 2 sản phẩm $P_1, P_2$ từ 3 nguyên liệu $M_1, M_2, M_3$. Ma trận định mức $R = \begin{bmatrix} 2 & 1 & 3 \\ 1 & 4 & 2 \end{bmatrix}$ ghi số đơn vị $M_j$ cho mỗi sản phẩm $P_i$. Giá đơn vị của $M_1, M_2, M_3$ tại hai nhà cung cấp $S_1, S_2$ cho bởi $C = \begin{bmatrix} 5 & 4 \\ 2 & 3 \\ 6 & 5 \end{bmatrix}$. Hãy viết biểu thức ma trận tính bảng chi phí nguyên liệu cho từng sản phẩm tại từng nhà cung cấp và tính cụ thể.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Tính $RC$ (cỡ $2 \times 2$, hàng là sản phẩm, cột là nhà cung cấp):
$$RC = \begin{bmatrix} 2(5)+1(2)+3(6) & 2(4)+1(3)+3(5) \\ 1(5)+4(2)+2(6) & 1(4)+4(3)+2(5) \end{bmatrix} = \begin{bmatrix} 30 & 26 \\ 25 & 26 \end{bmatrix}.$$
Nhà cung cấp $S_2$ rẻ hơn cho $P_1$ (26 so với 30), còn $S_1$ rẻ hơn một chút cho $P_2$ (25 so với 26).

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Chứng minh rằng với hai ma trận vuông $A, B$ cùng cấp $n$, đẳng thức $(A + B)(A - B) = A^2 - B^2$ đúng khi và chỉ khi $A$ và $B$ giao hoán ($AB = BA$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Dùng tính phân phối (Định lý 3):
$$(A + B)(A - B) = A^2 - AB + BA - B^2.$$
Biểu thức này bằng $A^2 - B^2$ khi và chỉ khi $-AB + BA = 0$, tức $AB = BA$.

</details>

**Tầng 5 — Mở rộng & Khám phá (Tự nghiên cứu).** Với ma trận $A$ cỡ $n \times n$, định nghĩa lũy thừa $A^k$ ($k \ge 1$) và viết một hàm Python kiểm tra xem một ma trận $A$ cho trước có phải là ma trận *lũy linh* (nilpotent, tức tồn tại $k \ge 1$ sao cho $A^k = 0$) hay không. Thử nghiệm với ma trận tam giác trên có đường chéo chính bằng $0$ và nêu dự đoán về giá trị nhỏ nhất của $k$.

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Với $C, D$ ở Ví dụ 2, tính $2C - D^T$.

<details>
<summary>Đáp án</summary>

$D^T = \begin{bmatrix} 3 & 2 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, nên $2C - D^T = \begin{bmatrix} -1 & -2 & 3 \\ -3 & 5 & 2 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** $A$ cỡ $2 \times 3$, $B$ cỡ $3 \times 4$, $C$ cỡ $4 \times 2$. Tích nào xác định và có cỡ bao nhiêu: $AB$, $BA$, $ABC$, $CA$, $BC$?

<details>
<summary>Đáp án</summary>

$AB$: $2 \times 4$. $BA$: không xác định. $ABC$: $2 \times 2$. $CA$: $4 \times 3$. $BC$: $3 \times 2$.

</details>

**Bài tập 3 (vận dụng).** Tìm mọi ma trận $X = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ giao hoán với $J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, tức $XJ = JX$.

<details>
<summary>Đáp án</summary>

$XJ = \begin{bmatrix} a & a + b \\ c & c + d \end{bmatrix}$, $JX = \begin{bmatrix} a + c & b + d \\ c & d \end{bmatrix}$. So sánh: $c = 0$, $a = d$. Vậy $X = \begin{bmatrix} a & b \\ 0 & a \end{bmatrix} = aI + bN$ với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.

</details>

**Bài tập 4 (vận dụng).** Tính $GW$ ở mục Ứng dụng. Sinh viên nào có lợi khi đổi sang cách tính mới?

<details>
<summary>Đáp án</summary>

Cột 1: $(8.2, 7.4, 7.4)$. Cột 2: $(0.8 + 2.8 + 4.5, \ 0.6 + 3.6 + 3.5, \ 1.0 + 3.2 + 3.0) = (8.1, 7.7, 7.2)$. Sinh viên thứ hai có lợi (điểm giữa kỳ cao).

</details>

**Bài tập 5 (nâng cao).** Cho $N = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$. Tính $N^2$, $N^3$. Suy ra $(I + N)^{k}$ với mọi $k \ge 2$.

<details>
<summary>Đáp án</summary>

$N^2$ chỉ có phần tử $(1, 3)$ bằng 1; $N^3 = 0$. Vì $I$ giao hoán với $N$, khai triển nhị thức dùng được: $(I + N)^k = I + kN + \binom{k}{2} N^2$.

</details>

**Bài tập 6 (cơ bản).** Cho $A = \begin{bmatrix} 1 & -2 & 3 \\ 0 & 4 & -1 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 1 \\ -1 & 0 \\ 3 & 2 \end{bmatrix}$. Tính $AB$ và $BA$ (nếu xác định).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $AB$ cỡ $2 \times 2$: $AB = \begin{bmatrix} 1(2)+(-2)(-1)+3(3) & 1(1)+(-2)(0)+3(2) \\ 0(2)+4(-1)+(-1)(3) & 0(1)+4(0)+(-1)(2) \end{bmatrix} = \begin{bmatrix} 13 & 7 \\ -7 & -2 \end{bmatrix}$.
- $BA$ cỡ $3 \times 3$: $BA = \begin{bmatrix} 2 & 0 & 5 \\ -1 & 2 & -3 \\ 3 & 2 & 7 \end{bmatrix}$.

</details>

**Bài tập 7 (cơ bản).** Tính tích ma trận với vector $Ax$ với $A = \begin{bmatrix} 2 & 0 & -1 \\ 1 & 3 & 2 \\ -1 & 1 & 4 \end{bmatrix}$ và $x = \begin{bmatrix} 1 \\ -2 \\ 3 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$Ax = 1\begin{bmatrix} 2 \\ 1 \\ -1 \end{bmatrix} - 2\begin{bmatrix} 0 \\ 3 \\ 1 \end{bmatrix} + 3\begin{bmatrix} -1 \\ 2 \\ 4 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \\ 9 \end{bmatrix}$.

</details>

**Bài tập 8 (vận dụng).** Cho $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & -4 \\ -1 & 2 \end{bmatrix}$. Tính $AB$ và $BA$. Từ đó rút ra nhận xét gì về phép nhân ma trận so với phép nhân số thực?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $AB = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$, trong khi $BA = \begin{bmatrix} -6 & -12 \\ 3 & 6 \end{bmatrix} \ne 0$.
- Nhận xét: (1) $AB = 0$ không suy ra được $A = 0$ hay $B = 0$; (2) phép nhân ma trận không giao hoán ($AB \ne BA$).

</details>

**Bài tập 9 (vận dụng).** Ma trận vuông $A$ thoả $A^2 = A$ gọi là ma trận luỹ đẳng. Kiểm tra $P = \begin{bmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix}$ có luỹ đẳng không. Tìm một ma trận đường chéo $2 \times 2$ khác $0$ và $I$ cũng luỹ đẳng.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $P^2 = \begin{bmatrix} 1/4+1/4 & 1/4+1/4 \\ 1/4+1/4 & 1/4+1/4 \end{bmatrix} = \begin{bmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix} = P$, nên $P$ luỹ đẳng.
- Ma trận đường chéo: $D = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ (hoặc $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$).

</details>

**Bài tập 10 (vận dụng).** Vết (trace) của ma trận vuông $A$ cỡ $n \times n$ là $\operatorname{tr}(A) = \sum_{i=1}^n a_{ii}$. Chứng minh với mọi $A$ cỡ $m \times n$ và $B$ cỡ $n \times m$, ta có $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$\operatorname{tr}(AB) = \sum_{i=1}^m (AB)_{ii} = \sum_{i=1}^m \sum_{j=1}^n a_{ij} b_{ji} = \sum_{j=1}^n \sum_{i=1}^m b_{ji} a_{ij} = \sum_{j=1}^n (BA)_{jj} = \operatorname{tr}(BA).$$

</details>

**Bài tập 11 (nâng cao).** Với $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, hãy tính $A^2, A^3$, dự đoán công thức $A^k$ với $k \ge 1$ nguyên dương và chứng minh bằng quy nạp.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$, dự đoán $A^k = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$.
Chứng minh quy nạp: đúng với $k = 1$. Giả sử đúng với $k$, khi đó:
$$A^{k+1} = A^k A = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & k + 1 \\ 0 & 1 \end{bmatrix}.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cộng và nhân với số làm theo từng phần tử.
- $Ax = x_1 a_1 + \cdots + x_n a_n$ (theo cột) và thành phần thứ $i$ là hàng $i$ nhân vô hướng với $x$; hệ $[A \mid b]$ của Chương 2 viết gọn là $Ax = b$.
- $(AB)_{ij}$ = hàng $i$ của $A$ nhân vô hướng với cột $j$ của $B$; cần $(m \times n)(n \times p)$.
- Phép nhân kết hợp, phân phối, có phần tử đơn vị $I$, nhưng không giao hoán, và $AB = 0$ không kéo theo $A = 0$ hay $B = 0$.
- Chuyển vị đổi hàng thành cột; $x \cdot y = x^T y$.
</div>
