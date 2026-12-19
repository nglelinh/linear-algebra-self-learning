---
layout: post
title: "Ma trận nghịch đảo"
chapter: '03'
order: 3
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Ma trận khả nghịch, công thức nghịch đảo 2×2, tính nghịch đảo bằng Gauss–Jordan, và các điều kiện tương đương với khả nghịch."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một ma trận vuông có khả nghịch hay không;
- tính nghịch đảo của ma trận $2 \times 2$ bằng công thức và của ma trận $n \times n$ bằng Gauss–Jordan trên $[A \mid I]$;
- dùng các tính chất $(AB)^{-1} = B^{-1}A^{-1}$ và $(A^T)^{-1} = (A^{-1})^T$;
- nêu và vận dụng các điều kiện tương đương với "$A$ khả nghịch".

</div>

## 1. Bài toán mở đầu

Phương trình số $3x = 6$ giải bằng cách nhân hai vế với $3^{-1}$. Với hệ $Ax = b$, ta muốn làm tương tự: tìm một ma trận $A^{-1}$ sao cho $A^{-1}A = I$, rồi suy ra ngay $x = A^{-1} b$.

Về hình học, $A$ biến đổi mặt phẳng, còn $A^{-1}$ là phép "chạy phim ngược" đưa mọi điểm về chỗ cũ. Tuy nhiên, nếu $A$ ép cả mặt phẳng xuống một đường thẳng, thì nhiều điểm bị dồn vào cùng một chỗ và không có cách nào chạy ngược lại được.

**Câu hỏi:** Điều kiện chính xác nào quyết định một ma trận vuông $A$ có thể "chạy phim ngược" (khả nghịch) hay không, làm sao tính $A^{-1}$ một cách hệ thống cho mọi cấp $n$, và tính khả nghịch liên hệ ra sao với hạng, độc lập tuyến tính và nghiệm của hệ $Ax = b$?

## 2. Trực giác và Khám phá

Hãy hình dung $A$ là một máy biến hình trong $\mathbb{R}^n$: nó nhận đầu vào $x$ và trả về đầu ra $y = Ax$. Ta muốn dựng một máy đảo ngược $A^{-1}$ nhận $y$ và khôi phục duy nhất $x$. Hai trở ngại có thể xảy ra:

- **Mất thông tin (nén chiều):** Hai điểm khác nhau $x_1 \ne x_2$ bị đưa tới cùng một ảnh $Ax_1 = Ax_2$, tức $A(x_1 - x_2) = 0$. Khi nhìn vào $y$, máy đảo ngược không biết nó xuất phát từ $x_1$ hay $x_2$.
- **Thiếu đầu ra:** Một số đích $b$ không bao giờ chạm tới được (hệ $Ax = b$ vô nghiệm).

Với ma trận vuông $n \times n$, định lý về hạng (Chương 2) cho thấy hai điều này đi liền với nhau: không mất thông tin ($\operatorname{Nul} A = \{0\}$, đủ $n$ chốt) tự động kéo theo chạm tới mọi điểm ($\operatorname{rank} A = n$). Khi đó, phép biến đổi hoàn toàn đảo ngược được. Để tìm $A^{-1}$, chỉ cần tìm từng cột $x_j$ sao cho $A x_j = e_j$, tức giải đồng thời $n$ hệ phương trình trên ma trận mở rộng $[A \mid I]$.

### Minh họa tương tác

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=inverse" title="Minh hoạ: ma trận nghịch đảo đưa lưới về chỗ cũ" description="Kéo t để thấy A⁻¹ đưa lưới của A về lưới ô vuông; thử ma trận suy biến." height="640px" %}

### Video ngắn: Nghịch đảo là chạy phim ngược

{% include reel.html src="inverse-rewind.mp4" caption="A kéo mọi điểm đi, A⁻¹ tua ngược từng điểm về chỗ cũ. Khi det A = 0, mặt phẳng bị ép thành một đường, nhiều điểm chồng lên nhau nên không thể chạy ngược. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận khả nghịch).** Ma trận vuông $A$ cấp $n$ gọi là *khả nghịch* nếu có ma trận $B$ cấp $n$ sao cho

$$
AB = BA = I_n .
$$

Khi đó $B$ gọi là *ma trận nghịch đảo* của $A$, ký hiệu $A^{-1}$. Ma trận không khả nghịch gọi là *suy biến*.
</div>

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Nghịch đảo, nếu có, là duy nhất.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $AB = BA = I$ và $AC = CA = I$ thì $B = BI = B(AC) = (BA)C = IC = C$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Nghịch đảo $2 \times 2$).** Ma trận $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ khả nghịch khi và chỉ khi $ad - bc \ne 0$, và khi đó

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nhân trực tiếp: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = (ad - bc) I$, và tương tự khi nhân theo thứ tự ngược lại. Nếu $ad - bc \ne 0$, chia cho nó được nghịch đảo. Nếu $ad - bc = 0$ thì hai cột $(a, c)$ và $(b, d)$ cùng phương (hoặc có một cột bằng 0), nên mọi $Ax$ nằm trên một đường thẳng qua gốc. Không có $B$ nào làm $AB = I$, vì cột $e_1, e_2$ của $I$ không cùng nằm trên một đường thẳng.
</div>

Số $ad - bc$ là *định thức* của $A$. Chương 04 mở rộng nó cho ma trận cấp $n$ và giải thích nó là tỷ lệ diện tích.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính chất của nghịch đảo).** Cho $A, B$ khả nghịch cùng cấp. Khi đó

1. $A^{-1}$ khả nghịch và $(A^{-1})^{-1} = A$;
2. $AB$ khả nghịch và $(AB)^{-1} = B^{-1} A^{-1}$;
3. $A^T$ khả nghịch và $(A^T)^{-1} = (A^{-1})^T$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Đẳng thức $AA^{-1} = A^{-1}A = I$ cũng nói rằng $A$ là nghịch đảo của $A^{-1}$. (2) $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AA^{-1} = I$, và tương tự $(B^{-1}A^{-1})(AB) = I$. (3) Dùng $(XY)^T = Y^T X^T$ (Bài 03-05): $A^T (A^{-1})^T = (A^{-1}A)^T = I^T = I$, và tương tự theo thứ tự kia.
</div>

Thứ tự đảo ngược ở (2) có lý do trực quan: mang tất rồi mang giày, thì muốn tháo phải tháo giày trước rồi mới tháo tất.

Để tính $A^{-1}$ cho cấp $n$ tổng quát, tìm $A^{-1}$ chính là giải $n$ hệ $A x_j = e_j$ cùng lúc (cột $j$ của $A^{-1}$ là $x_j$). Ta đặt cả $n$ vế phải cạnh nhau và khử một lần:

$$
[A \mid I] \ \xrightarrow{\text{Gauss–Jordan}}\ [I \mid A^{-1}].
$$

Nếu trong quá trình khử, phần bên trái xuất hiện một hàng toàn số 0 (tức $\operatorname{rank} A < n$), thì $A$ không khả nghịch.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Định lý về ma trận khả nghịch).** Với $A$ vuông cấp $n$, các mệnh đề sau tương đương:

1. $A$ khả nghịch;
2. $Ax = b$ có nghiệm duy nhất với mọi $b$;
3. $Ax = 0$ chỉ có nghiệm tầm thường;
4. $\operatorname{rank} A = n$;
5. dạng bậc thang rút gọn của $A$ là $I_n$;
6. các cột của $A$ độc lập tuyến tính;
7. các cột của $A$ sinh ra $\mathbb{R}^n$;
8. có ma trận $B$ với $BA = I$ (chỉ cần một phía).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) ⇒ (2): $x = A^{-1}b$ là nghiệm, và nếu $Ax = b$ thì nhân trái với $A^{-1}$ được $x = A^{-1}b$. (2) ⇒ (3): lấy $b = 0$. (3) ⇒ (4): theo Bài 02-04, không có biến tự do nên có $n$ chốt. (4) ⇔ (5): ma trận vuông có $n$ chốt thì dạng rút gọn là $I$. (5) ⇒ (1): Gauss–Jordan trên $[A \mid I]$ chạy tới $[I \mid X]$, nên $AX = I$; các phép biến đổi sơ cấp đảo ngược được (Bài 03-04 viết chúng thành ma trận $E_k$ với $E_k \cdots E_1 A = I$), suy ra $XA = I$ với $X = E_k \cdots E_1$. (3) ⇔ (6): $Ax = 0$ là $\sum x_j a_j = 0$, đúng định nghĩa độc lập tuyến tính. (4) ⇔ (7): $n$ chốt nghĩa là cột cuối của $[A \mid b]$ không bao giờ có chốt, tức mọi $b$ thuộc span các cột. (1) ⇒ (8) hiển nhiên; (8) ⇒ (3): nếu $Ax = 0$ thì $x = BAx = 0$.
</div>

Điều (8) nói rằng với ma trận vuông, nghịch đảo một phía tự động là nghịch đảo hai phía. Với ma trận không vuông thì không đúng.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (nghịch đảo $2 \times 2$).** $A = \begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$ có $ad - bc = 6 - 5 = 1$, nên $A^{-1} = \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. Giải $Ax = (1, 2)$: $x = A^{-1}(1, 2) = (3 - 2, -5 + 4) = (1, -1)$. Kiểm tra: $2 - 1 = 1$, $5 - 3 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (tính nghịch đảo bằng Gauss–Jordan).** Tìm nghịch đảo của $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{bmatrix}$.

$$
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 5 & 6 & 0 & 0 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 \to R_3 - 5R_1}
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 0 & -4 & -15 & -5 & 0 & 1 \end{array}\right]
\xrightarrow{R_3 \to R_3 + 4R_2}
\left[\begin{array}{rrr|rrr} 1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 4 & 0 & 1 & 0 \\ 0 & 0 & 1 & -5 & 4 & 1 \end{array}\right].
$$

Khử phía trên: $R_2 \to R_2 - 4R_3$ cho $(0, 1, 0 \mid 20, -15, -4)$; $R_1 \to R_1 - 3R_3$ cho $(1, 2, 0 \mid 16, -12, -3)$; rồi $R_1 \to R_1 - 2R_2$ cho $(1, 0, 0 \mid -24, 18, 5)$. Vậy

$$
A^{-1} = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}.
$$

Kiểm tra một phần tử: hàng 1 của $A$ nhân cột 1 của $A^{-1}$ là $-24 + 40 - 15 = 1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (suy biến).** $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ có $ad - bc = 0$. Khử $[A \mid I]$: $R_2 \to R_2 - 2R_1$ cho hàng $(0, 0 \mid -2, 1)$. Phần bên trái có hàng 0, nên không khả nghịch. Hình học: $A$ ép cả mặt phẳng lên đường thẳng $y = 2x$; hai điểm $(2, 0)$ và $(0, 1)$ cùng bị đưa tới $(2, 4)$.
</div>

## 5. Ứng dụng

Mật mã Hill (1929) mã hóa từng cặp chữ cái bằng một ma trận khả nghịch. Đánh số $A = 0, B = 1, \dots, Z = 25$ và làm mọi phép tính theo modulo 26. Chọn khóa $K = \begin{bmatrix} 3 & 3 \\ 2 & 5 \end{bmatrix}$.

- Mã hóa "HI" $= (7, 8)$: $K(7, 8) = (45, 54) \equiv (19, 2)$, tức "TC".
- Giải mã cần $K^{-1}$ modulo 26. Ở đây $ad - bc = 9$, và $9 \cdot 3 = 27 \equiv 1$, nên $9^{-1} \equiv 3$. Công thức của Định lý 1 cho $K^{-1} \equiv 3\begin{bmatrix} 5 & -3 \\ -2 & 3 \end{bmatrix} \equiv \begin{bmatrix} 15 & 17 \\ 20 & 9 \end{bmatrix}$.
- Kiểm tra: $K^{-1}(19, 2) = (319, 398) \equiv (7, 8)$, đúng "HI".

Khóa chỉ dùng được khi $ad - bc$ khả nghịch modulo 26, tức nguyên tố cùng nhau với 26. Mật mã Hill ngày nay không còn an toàn (biết vài cặp bản rõ–bản mã là giải được $K$ bằng một hệ tuyến tính), nhưng các thuật toán mã khối hiện đại như AES vẫn có một bước trộn bằng nhân ma trận khả nghịch.

## 6. Bài tập và mở rộng

**Tầng 1 — Nhận biết & Tính toán cơ bản.** Kiểm tra xem ma trận $A = \begin{bmatrix} 3 & 5 \\ 2 & 4 \end{bmatrix}$ có khả nghịch không; nếu có, hãy tính $A^{-1}$ và dùng nó giải hệ $Ax = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $ad - bc = 3\cdot 4 - 5\cdot 2 = 2 \ne 0$, nên $A$ khả nghịch.
- $A^{-1} = \dfrac{1}{2}\begin{bmatrix} 4 & -5 \\ -2 & 3 \end{bmatrix} = \begin{bmatrix} 2 & -5/2 \\ -1 & 3/2 \end{bmatrix}$.
- $x = A^{-1}\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} -3 \\ 2 \end{bmatrix}$.

</details>

**Tầng 2 — Hiểu bản chất & Giải thích.** Cho ma trận $A$ cỡ $3 \times 3$ có tổng các phần tử trên mỗi hàng đều bằng $0$. Không dùng định thức, hãy giải thích vì sao $A$ chắc chắn suy biến (không khả nghịch).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Gọi $v = (1, 1, 1)^T \ne 0$. Thành phần thứ $i$ của $Av$ là tổng các phần tử trên hàng $i$ của $A$, bằng $0$ với mọi $i$. Vậy $Av = 0$ có nghiệm không tầm thường $v \ne 0$. Theo Định lý 3 (điều 3), $A$ không khả nghịch.

</details>

**Tầng 3 — Vận dụng tổng hợp.** Trong mật mã Hill modulo 26, khóa $K = \begin{bmatrix} 5 & 2 \\ 3 & 3 \end{bmatrix}$ có dùng để mã hóa được không? Nếu có, tìm $K^{-1} \pmod{26}$ và giải mã bản mã "BC" $= (1, 2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $ad - bc = 5\cdot 3 - 2\cdot 3 = 9$, nguyên tố cùng nhau với $26$ (vì $\gcd(9, 26) = 1$, và $9 \cdot 3 = 27 \equiv 1 \pmod{26}$). Do đó $K$ khả nghịch modulo 26.
- $K^{-1} \equiv 3 \begin{bmatrix} 3 & -2 \\ -3 & 5 \end{bmatrix} = \begin{bmatrix} 9 & -6 \\ -9 & 15 \end{bmatrix} \equiv \begin{bmatrix} 9 & 20 \\ 17 & 15 \end{bmatrix} \pmod{26}$.
- Giải mã $(1, 2)$: $K^{-1}(1, 2)^T = (49, 47)^T \equiv (23, 21)^T$, tức "XV".

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Giả sử $A, B$ là hai ma trận vuông cấp $n$ sao cho tích $AB$ khả nghịch. Chứng minh rằng cả $A$ và $B$ đều phải khả nghịch.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Đặt $C = (AB)^{-1}$. Khi đó $(AB)C = I \implies A(BC) = I$, và $C(AB) = I \implies (CA)B = I$. Theo Định lý 3 (điều 8, nghịch đảo một phía cho ma trận vuông), từ $(CA)B = I$ suy ra $B$ khả nghịch, và từ $A(BC) = I$ (lấy chuyển vị hoặc nhân phải) suy ra $A$ khả nghịch (cụ thể $B^{-1} = CA$ và $A^{-1} = BC$).

</details>

**Tầng 5 — Mở rộng & Khám phá (Tự nghiên cứu).** Trong tính toán số, hai ma trận có cùng hạng $n$ nhưng độ "gần suy biến" khác nhau rất xa. Hãy viết đoạn mã Python với `numpy.linalg.cond` và `numpy.linalg.inv` cho ma trận Hilbert $H_n$ với $n = 3, 6, 10$ (trong đó $(H_n)_{ij} = \frac{1}{i+j-1}$), kiểm tra sai số $\|H_n H_n^{-1} - I\|$ và tìm hiểu khái niệm *chỉ số điều kiện* (condition number).

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tìm nghịch đảo của $\begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$ad - bc = 10$, nghịch đảo $\dfrac{1}{10}\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Tìm nghịch đảo của $\begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$ bằng Gauss–Jordan.

<details>
<summary>Đáp án</summary>

$\dfrac12 \begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & 1 \\ 1 & -1 & 1 \end{bmatrix}$.

</details>

**Bài tập 3 (vận dụng).** Chứng minh $(AB)^{-1} = B^{-1}A^{-1}$ và cho ví dụ $2 \times 2$ với $(AB)^{-1} \ne A^{-1}B^{-1}$.

<details>
<summary>Đáp án</summary>

Chứng minh như Định lý 2. Ví dụ $A = R$ (quay $90^\circ$), $B = S$ (trượt) ở Bài 03-02: $B^{-1}A^{-1} = S^{-1}R^{-1}$ và $A^{-1}B^{-1} = R^{-1}S^{-1}$ là nghịch đảo của $SR \ne RS$.

</details>

**Bài tập 4 (vận dụng).** Với giá trị nào của $k$ thì $\begin{bmatrix} 1 & k \\ k & 4 \end{bmatrix}$ suy biến? Giải thích hình học khi đó.

<details>
<summary>Đáp án</summary>

$4 - k^2 = 0$, tức $k = \pm 2$. Khi đó hai cột cùng phương và ma trận ép mặt phẳng lên một đường thẳng.

</details>

**Bài tập 5 (nâng cao).** Giả sử $A^2 - 3A + 2I = 0$. Chứng minh $A$ khả nghịch và viết $A^{-1}$ theo $A$ và $I$.

<details>
<summary>Đáp án</summary>

$A(3I - A) = 2I$, nên $A \cdot \tfrac12(3I - A) = I$. Theo Định lý 3 (điều 8, áp dụng cho một phía), $A^{-1} = \tfrac12 (3I - A)$.

</details>

**Bài tập rèn luyện thêm: Ma trận nghịch đảo (10 bài)**

1. Tìm nghịch đảo của $A = \begin{pmatrix} 3 & 7 \\ 2 & 5 \end{pmatrix}$.
2. Giải hệ $Ax = b$ bằng $x = A^{-1}b$ với $A$ ở bài 1 và $b = (1, 1)^T$.
3. Tìm điều kiện của $a, b$ để $\begin{pmatrix} a & b \\ -b & a \end{pmatrix}$ khả nghịch và viết công thức nghịch đảo.
4. Tìm nghịch đảo của $A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{pmatrix}$.
5. Cho $A = \begin{pmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 2 & 0 & 1 \end{pmatrix}$. Tìm $A^{-1}$ mà không cần khử Gauss đầy đủ.
6. Chứng minh nếu $A^2 - 3A + 2I = 0$ thì $A$ khả nghịch và biểu diễn $A^{-1}$ theo $A, I$.
7. Chứng minh $(A^T)^{-1} = (A^{-1})^T$.
8. Cho $A, B$ khả nghịch. Rút gọn $(A B^{-1} C)^{-1}$ (với $C$ khả nghịch).
9. Tìm ma trận $X$ thoả $\begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix} X = \begin{pmatrix} 3 & 1 \\ 4 & 2 \end{pmatrix}$.
10. Nếu $A$ cỡ $n\times n$ có một cột toàn số $0$, giải thích vì sao $A$ không thể có nghịch đảo.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $\begin{pmatrix} 5 & -7 \\ -2 & 3 \end{pmatrix}$.
2. $(-2, 1)^T$.
3. $a^2 + b^2 \ne 0$; $\dfrac{1}{a^2+b^2}\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$.
4. $\begin{pmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{pmatrix}$.
5. Đổi dấu phần tử dưới đường chéo: $\begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ -2 & 0 & 1 \end{pmatrix}$.
6. $A(3I - A) = 2I \implies A^{-1} = \tfrac{1}{2}(3I - A)$.
7. Lấy chuyển vị của $A A^{-1} = I$.
8. $C^{-1} B A^{-1}$.
9. $X = A^{-1} B = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$.
10. Với $e_j$ là vector đơn vị ứng với cột $0$, $A e_j = 0$ nên không đơn ánh.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $A^{-1}$ thoả $AA^{-1} = A^{-1}A = I$; nó duy nhất nếu có.
- Với $2 \times 2$: khả nghịch khi và chỉ khi $ad - bc \ne 0$, và có công thức tường minh.
- Tính $A^{-1}$ bằng Gauss–Jordan trên $[A \mid I]$.
- $(AB)^{-1} = B^{-1}A^{-1}$, $(A^T)^{-1} = (A^{-1})^T$.
- Khả nghịch ⇔ hạng $n$ ⇔ $Ax = 0$ chỉ có nghiệm $0$ ⇔ cột độc lập ⇔ cột sinh $\mathbb{R}^n$.
</div>
