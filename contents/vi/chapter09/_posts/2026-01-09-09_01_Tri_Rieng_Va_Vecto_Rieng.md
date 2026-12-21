---
layout: post
title: "Trị riêng và vector riêng"
chapter: '09'
order: 1
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Vector riêng là hướng được ánh xạ giữ nguyên, trị riêng là hệ số co giãn trên hướng đó: Av = λv."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa $Av = \lambda v$ và kiểm tra một vector cho trước có phải vector riêng không;
- tìm trị riêng, vector riêng của các phép biến đổi hình học (chiếu, phản xạ, quay, co giãn) bằng hình học, không cần tính;
- nhận ra $\lambda$ là trị riêng khi và chỉ khi $A - \lambda I$ suy biến.

</div>

## 1. Bài toán mở đầu

Xét ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ tác động lên các vector của mặt phẳng $\mathbb{R}^2$. Hầu hết các vector đều bị xoay lệch khỏi phương ban đầu: chẳng hạn $Ae_1 = (2, 1)$ không cùng phương với $e_1 = (1, 0)$. Tuy nhiên, có hai hướng đặc biệt:

$$
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

**Câu hỏi:** Tại sao hai hướng $(1, 1)$ và $(1, -1)$ lại đặc biệt như vậy, và biết được hai hướng không bị xoay này giúp ta hiểu tác động của $A$ lên *mọi* vector trong mặt phẳng như thế nào?

Trên đường chéo $y = x$, $A$ chỉ kéo giãn gấp $3$; trên đường $y = -x$, $A$ giữ nguyên hoàn toàn. Biết hai hướng này là biết toàn bộ $A$: mọi vector $x \in \mathbb{R}^2$ đều viết được thành tổ hợp $c_1(1, 1) + c_2(1, -1)$, và $A$ biến nó thành $3c_1(1, 1) + c_2(1, -1)$ mà không cần nhân ma trận từng bước. Chương này nghiên cứu cách tìm và khai thác những hướng bất biến như vậy.

## 2. Trực giác và Khám phá

### Hướng không bị xoay dưới tác động của ma trận

Khi một ma trận $A$ biến đổi không gian, thông thường một vector $x$ vừa bị **đổi hướng** (quay đi một góc) vừa bị **đổi độ dài**. Một vector khác $0$ gọi là *vector riêng* nếu $Ax$ vẫn nằm trên đúng đường thẳng đi qua gốc tọa độ và $x$: phép biến đổi không làm xoay hướng đó, mà chỉ nhân nó với một hằng số $\lambda$:

- $\lambda > 1$: kéo dài ra trên cùng hướng;
- $0 < \lambda < 1$: co ngắn lại trên cùng hướng;
- $\lambda < 0$: lật ngược hướng và co giãn theo $|\lambda|$;
- $\lambda = 0$: ép vector đó về gốc tọa độ (thuộc không gian hạch $\operatorname{Null} A$).

### Tương tác: Trực quan hóa trị riêng và vector riêng

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig" title="Minh hoạ: trị riêng và vector riêng" description="Kéo x quanh đường tròn đơn vị: khi Ax cùng phương với x, đó là vector riêng." height="660px" %}

### Video ngắn: Hướng nào không bị xoay?

{% include reel.html src="eigen-directions.mp4" caption="24 vector đơn vị dưới tác động của A = [2 1; 1 2]: hầu hết bị xoay, chỉ hai hướng (1; 1) và (1; −1) giữ nguyên hướng, giãn 3 lần và 1 lần. Tìm trị riêng bằng det(A − λ I) = λ² − 4λ + 3 = 0. Phép trượt chỉ có một hướng riêng; phép quay 60° không có hướng riêng thực. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_eigenvalues.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Dưới phép biến đổi A, vectơ thường bị xoay lệch khỏi phương ban đầu, còn vectơ riêng giữ nguyên đường thẳng riêng và chỉ co giãn đúng theo hệ số λ." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Trị riêng, vector riêng).** Cho $A$ là ma trận vuông $n \times n$. Số $\lambda$ là một *trị riêng* của $A$ nếu tồn tại vector $v \ne 0$ sao cho

$$
Av = \lambda v.
$$

Khi đó $v$ là một *vector riêng* ứng với $\lambda$. Tổng quát hơn, định nghĩa giống hệt cho ánh xạ tuyến tính $T : V \to V$.
</div>

Điều kiện $v \ne 0$ là bắt buộc: $A0 = \lambda 0$ đúng với mọi $\lambda$. Nhưng $\lambda = 0$ được phép: $Av = 0v = 0$ với $v \ne 0$ nghĩa là $v \in \operatorname{Null} A$.

Nếu $v$ là vector riêng thì mọi $cv$ ($c \ne 0$) cũng là vector riêng với cùng $\lambda$: vector riêng là một *hướng* (đường thẳng qua gốc) chứ không phải một vector duy nhất.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\lambda$ là trị riêng của $A$ khi và chỉ khi $A - \lambda I$ suy biến, khi và chỉ khi $\det(A - \lambda I) = 0$. Các vector riêng ứng với $\lambda$ là các vector khác $0$ của $\operatorname{Null}(A - \lambda I)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $Av = \lambda v \iff (A - \lambda I)v = 0$. Có $v \ne 0$ như vậy khi và chỉ khi $\operatorname{Null}(A - \lambda I) \ne \{0\}$, khi và chỉ khi $A - \lambda I$ không khả nghịch, khi và chỉ khi định thức bằng $0$ (Chương 04).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Trị riêng của một ma trận tam giác (trên hoặc dưới) là các phần tử trên đường chéo của nó.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A - \lambda I$ cũng tam giác, với đường chéo $a_{ii} - \lambda$. Định thức của ma trận tam giác là tích đường chéo, nên $\det(A - \lambda I) = \prod_i (a_{ii} - \lambda)$, bằng $0$ đúng khi $\lambda$ là một $a_{ii}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Các vector riêng $v_1, \dots, v_k$ ứng với các trị riêng *phân biệt* $\lambda_1, \dots, \lambda_k$ thì độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử ngược lại và gọi $j$ là chỉ số nhỏ nhất sao cho $v_j$ là tổ hợp của $v_1, \dots, v_{j-1}$ (độc lập): $v_j = \sum_{i<j} c_i v_i$. Nhân với $A$: $\lambda_j v_j = \sum_{i<j} c_i \lambda_i v_i$. Trừ đi $\lambda_j$ lần đẳng thức đầu: $0 = \sum_{i<j} c_i(\lambda_i - \lambda_j)v_i$. Vì $v_1, \dots, v_{j-1}$ độc lập và $\lambda_i \ne \lambda_j$, mọi $c_i = 0$, nên $v_j = 0$, mâu thuẫn.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Nhận xét.** Định lý 3 cho thấy một ma trận $n \times n$ có tối đa $n$ trị riêng phân biệt, vì không thể có hơn $n$ vector độc lập tuyến tính trong $\mathbb{R}^n$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Trị riêng của các phép biến đổi hình học).**

- *Phép chiếu* $P$ lên đường thẳng $L$ trong $\mathbb{R}^2$: vector trên $L$ giữ nguyên ($\lambda = 1$), vector vuông góc với $L$ bị biến thành $0$ ($\lambda = 0$).
- *Phép phản xạ* qua $L$: vector trên $L$ giữ nguyên ($\lambda = 1$), vector vuông góc với $L$ đổi chiều ($\lambda = -1$).
- *Phép co giãn* $\begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix}$: $e_1$ với $\lambda = 3$, $e_2$ với $\lambda = \tfrac{1}{2}$.
- *Phép quay* $90^\circ$: mọi vector khác $0$ đều bị quay, không có trị riêng thực (sẽ có trị riêng phức $\pm i$, Bài 09-05).
- *Phép trượt* $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$: chỉ có trục $x$ giữ nguyên ($\lambda = 1$); mọi hướng khác bị nghiêng đi.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra và tính trị riêng từ ma trận tam giác).** Cho ma trận tam giác trên

$$
U = \begin{bmatrix} 4 & -2 & 5 \\ 0 & -1 & 3 \\ 0 & 0 & 2 \end{bmatrix}.
$$

Theo Định lý 2, các trị riêng của $U$ là $4, -1, 2$. Để kiểm tra vector $v = (2, 5, 0)$ có phải vector riêng của $U$ không, ta tính

$$
Uv = \begin{bmatrix} 4(2) - 2(5) + 5(0) \\ -1(5) + 3(0) \\ 0 \end{bmatrix} = \begin{bmatrix} -2 \\ -5 \\ 0 \end{bmatrix} = (-1)\begin{bmatrix} 2 \\ 5 \\ 0 \end{bmatrix},
$$

nên $v$ là vector riêng ứng với $\lambda = -1$.
</div>

## 5. Ứng dụng

**PageRank của Google.** Google xếp hạng trang web bằng cách coi mạng là một ma trận $M$: phần tử $m_{ij}$ là xác suất một người lướt web đi từ trang $j$ sang trang $i$. Vector "độ quan trọng" $r$ của các trang thoả $Mr = r$: nó là vector riêng ứng với trị riêng $1$. Ma trận có hàng tỷ hàng, nhưng chỉ cần một vector riêng, tìm bằng phép lặp lũy thừa (Bài 09-06). Chương 13 trình bày chi tiết.

**Dao động cơ học và trục chính.** Trong kỹ thuật cơ khí và kết cấu, các vector riêng của ma trận độ cứng mô tả những *mode dao động riêng* (hướng mà toàn bộ hệ dao động điều hòa cùng tần số mà không bị xoắn lệch pha), còn trị riêng cho biết bình phương tần số dao động riêng — yếu tố quyết định để tránh cộng hưởng phá huỷ công trình.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Kiểm tra xem vector nào trong các vector $u = (1, 1)$, $v = (2, -1)$, $w = (-3, 2)$ là vector riêng của ma trận $A = \begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$, và tìm trị riêng tương ứng.
2. Tìm tất cả trị riêng của ma trận tam giác dưới $L = \begin{bmatrix} -3 & 0 & 0 \\ 7 & 5 & 0 \\ 1 & -4 & 2 \end{bmatrix}$ và xác định một vector riêng ứng với $\lambda = 2$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. $Au = (6, 4)$ không cùng phương với $(1, 1)$ nên $u$ không phải vector riêng. $Av = (6, -1)$ không cùng phương với $(2, -1)$ nên $v$ không phải vector riêng. $Aw = (-6, 4) = 2(-3, 2)$ nên $w$ là vector riêng ứng với $\lambda = 2$.
2. Theo Định lý 2, các trị riêng là $-3, 5, 2$. Với $\lambda = 2$, giải $(L - 2I)x = 0$: hàng thứ ba cho $0 = 0$, ta chọn $x_3 = 1$, thay vào các hàng trên được $-5x_1 = 0 \implies x_1 = 0$ và $3x_2 = 0 \implies x_2 = 0$, nên $e_3 = (0, 0, 1)$ là một vector riêng.

</details>

### Bậc 2: Hiểu khái niệm

3. Tại sao trong Định nghĩa 1 ta bắt buộc $v \ne 0$, nhưng lại cho phép $\lambda = 0$?
4. Một phép biến đổi tuyến tính $T : \mathbb{R}^2 \to \mathbb{R}^2$ phản xạ mọi vector qua đường thẳng $y = x$. Không cần viết ma trận, hãy nêu hai hướng riêng độc lập tuyến tính và các trị riêng tương ứng của $T$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Nếu cho phép $v = 0$ thì $A \cdot 0 = \lambda \cdot 0$ đúng với mọi số $\lambda$, khiến khái niệm trị riêng mất hết ý nghĩa phân biệt các ma trận. Ngược lại, $\lambda = 0$ có ý nghĩa hình học rõ ràng: tồn tại vector $v \ne 0$ bị $A$ nén về $0$ ($Av = 0$), tức $A$ suy biến.
4. Đường thẳng $y = x$ là trục phản xạ nên mọi vector trên đó giữ nguyên: $v_1 = (1, 1)$ ứng với $\lambda_1 = 1$. Đường thẳng vuông góc $y = -x$ bị lật ngược chiều: $v_2 = (1, -1)$ ứng với $\lambda_2 = -1$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng nếu $\lambda$ là một trị riêng của $A$ và $A$ luỹ linh bậc $k$ (tức $A^k = 0$), thì bắt buộc $\lambda = 0$.
6. Cho $A$ là ma trận vuông $n \times n$ có tổng các phần tử trên mỗi hàng đều bằng $s$. Chứng minh rằng $s$ là một trị riêng của $A$ và tìm một vector riêng tương ứng.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Giả sử $Av = \lambda v$ với $v \ne 0$. Áp dụng $A$ liên tiếp $k$ lần được $A^k v = \lambda^k v$. Vì $A^k = 0$, ta có $\lambda^k v = 0$. Do $v \ne 0$, suy ra $\lambda^k = 0$, tức $\lambda = 0$.
6. Xét vector toàn số $1$: $\mathbf{1} = (1, 1, \dots, 1)^T \ne 0$. Phần tử thứ $i$ của $A\mathbf{1}$ là $\sum_{j=1}^n a_{ij} = s$, nên $A\mathbf{1} = s\mathbf{1}$. Vậy $s$ là trị riêng và $\mathbf{1}$ là vector riêng tương ứng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Bạn An nói: *"Nếu $v_1$ là vector riêng của $A$ ứng với $\lambda_1 = 2$ và $v_2$ là vector riêng của $A$ ứng với $\lambda_2 = 3$, thì $v_1 + v_2$ cũng là vector riêng của $A$ ứng với trị riêng $2 + 3 = 5$."* Nhận định này đúng hay sai? Hãy chứng minh hoặc đưa ra phản ví dụ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Nhận định của An **sai**. Ta có $A(v_1 + v_2) = Av_1 + Av_2 = 2v_1 + 3v_2$. Nếu $v_1 + v_2$ là vector riêng ứng với trị riêng $\mu$ nào đó thì $2v_1 + 3v_2 = \mu(v_1 + v_2) \implies (2 - \mu)v_1 + (3 - \mu)v_2 = 0$. Theo Định lý 3, $v_1, v_2$ độc lập tuyến tính (vì $2 \ne 3$), nên $2 - \mu = 0$ và $3 - \mu = 0$, vô lý! Tổng hai vector riêng chỉ là vector riêng khi chúng ứng với **cùng một** trị riêng.

</details>

### Bậc 5: Khám phá mở rộng

8. Xét ma trận $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và một phép quay $R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ với $\theta \in (0, \pi)$. Hãy tự khám phá xem: tích $R_\theta A$ có phải là một phép phản xạ không, và nó luôn có hai trị riêng thực $\pm 1$ bất kể góc $\theta$ bằng bao nhiêu không?

**Luyện tập thêm.**

**Bài tập 1.** Kiểm tra $(1, 2)$ và $(1, -1)$ là vector riêng của $A = \begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ và tìm trị riêng tương ứng. Vector $(1, 0)$ có phải vector riêng không?

<details>
<summary>Đáp án</summary>

$A(1,2) = (5, 10) = 5(1, 2)$ và $A(1,-1) = (-1, 1) = -1 \cdot (1, -1)$: trị riêng $5$ và $-1$. $A(1,0) = (1, 4)$ không cùng phương với $(1, 0)$, nên không phải.

</details>

**Bài tập 2.** Không tính toán, tìm trị riêng và vector riêng của phép phản xạ qua mặt phẳng $z = 0$ trong $\mathbb{R}^3$.

<details>
<summary>Đáp án</summary>

Mọi vector trong mặt phẳng $z = 0$ giữ nguyên: $\lambda = 1$ với không gian riêng $\operatorname{span}\{e_1, e_2\}$. Trục $z$ đổi chiều: $\lambda = -1$ với vector riêng $e_3$.

</details>

**Bài tập 3.** Chứng minh: nếu $Av = \lambda v$ thì $A^2v = \lambda^2v$, và nếu $A$ khả nghịch thì $A^{-1}v = \lambda^{-1}v$.

<details>
<summary>Đáp án</summary>

$A^2v = A(\lambda v) = \lambda Av = \lambda^2 v$. Nếu $A$ khả nghịch thì $\lambda \ne 0$ (nếu không $Av = 0$ với $v \ne 0$); nhân $Av = \lambda v$ với $\lambda^{-1}A^{-1}$ được $\lambda^{-1}v = A^{-1}v$.

</details>

**Bài tập 4.** Chứng minh $A$ và $A^T$ có cùng trị riêng.

<details>
<summary>Đáp án</summary>

$\det(A^T - \lambda I) = \det((A - \lambda I)^T) = \det(A - \lambda I)$. (Vector riêng thì nói chung khác nhau.)

</details>

**Bài tập 5 (nâng cao).** Trên không gian các hàm khả vi vô hạn, tìm mọi "vector riêng" của phép đạo hàm $D(f) = f'$.

<details>
<summary>Đáp án</summary>

$f' = \lambda f$ có nghiệm $f(x) = ce^{\lambda x}$. Mọi số $\lambda$ đều là trị riêng, với vector riêng $e^{\lambda x}$. Đây là lý do hàm mũ xuất hiện khi giải phương trình vi phân tuyến tính (Bài 09-07).

</details>

**Bài tập 6.** Kiểm tra các vector $(1, 1, 1)$, $(1, 0, 1)$ và $(2, 1, 0)$ xem vector nào là vector riêng của $A = \begin{bmatrix} 3 & -2 & 0 \\ 0 & 1 & 0 \\ 1 & -2 & 2 \end{bmatrix}$, và tìm trị riêng tương ứng.

<details markdown="1">
<summary>Đáp án</summary>

- $A(1, 1, 1) = (1, 1, 1) = 1 \cdot (1, 1, 1)$: là vector riêng với $\lambda = 1$.
- $A(1, 0, 1) = (3, 0, 3) = 3 \cdot (1, 0, 1)$: là vector riêng với $\lambda = 3$.
- $A(2, 1, 0) = (4, 1, 0)$ không cùng phương với $(2, 1, 0)$, nên không phải vector riêng.

</details>

**Bài tập 7.** Không cần tính định thức, tìm tất cả trị riêng và không gian riêng tương ứng của phép chiếu vuông góc $P$ lên đường thẳng $y = 2x$ trong $\mathbb{R}^2$.

<details markdown="1">
<summary>Đáp án</summary>

Mọi vector nằm trên đường thẳng $y = 2x$ được giữ nguyên: $\lambda = 1$ với không gian riêng $\operatorname{span}\{(1, 2)\}$. Mọi vector vuông góc với đường thẳng này bị chiếu thành $0$: $\lambda = 0$ với không gian riêng $\operatorname{span}\{(2, -1)\}$.

</details>

**Bài tập 8.** Chứng minh rằng nếu $v$ là vector riêng của $A$ ứng với trị riêng $\lambda$, thì với mọi đa thức $p(t) = c_0 + c_1 t + \dots + c_m t^m$, vector $v$ cũng là vector riêng của ma trận $p(A)$ ứng với trị riêng $p(\lambda)$.

<details markdown="1">
<summary>Đáp án</summary>

Bằng quy nạp, $A^k v = \lambda^k v$ với mọi $k \ge 0$ (với $A^0 = I$). Do đó
$$p(A)v = (c_0 I + c_1 A + \dots + c_m A^m)v = c_0 v + c_1 \lambda v + \dots + c_m \lambda^m v = p(\lambda)v.$$
Vì $v \ne 0$, $v$ là vector riêng của $p(A)$ với trị riêng $p(\lambda)$.

</details>

**Bài tập 9.** Chứng minh rằng nếu ma trận $A$ có một hàng hoặc một cột toàn số $0$ thì $\lambda = 0$ là một trị riêng của $A$. Cho một ví dụ ma trận $2 \times 2$ không có phần tử nào bằng $0$ nhưng vẫn nhận $\lambda = 0$ làm trị riêng.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $A$ có một hàng hoặc cột toàn $0$, thì $\det(A) = 0$, tức $A$ suy biến, nên tồn tại $v \ne 0$ sao cho $Av = 0 = 0 \cdot v$. Ví dụ $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ không có phần tử nào bằng $0$, nhưng $A(2, -1) = (0, 0)$ nên $\lambda = 0$ là trị riêng.

</details>

**Bài tập 10.** Chứng minh trực tiếp (không dùng quy nạp tổng quát) rằng hai vector riêng $v_1, v_2$ ứng với hai trị riêng phân biệt $\lambda_1 \ne \lambda_2$ thì độc lập tuyến tính.

<details markdown="1">
<summary>Đáp án</summary>

Giả sử $c_1 v_1 + c_2 v_2 = 0$. Nhân hai vế với $A$: $c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 = 0$. Nhân phương trình đầu với $\lambda_2$ rồi trừ đi: $c_1(\lambda_1 - \lambda_2)v_1 = 0$. Vì $\lambda_1 \ne \lambda_2$ và $v_1 \ne 0$, suy ra $c_1 = 0$, từ đó $c_2 v_2 = 0 \implies c_2 = 0$.

</details>

**Bài tập 11 (nâng cao).** Trên không gian $\mathcal{P}_2$ các đa thức bậc $\le 2$, xét toán tử tuyến tính $T(p)(x) = x p'(x)$. Tìm tất cả các trị riêng và đa thức riêng tương ứng của $T$.

<details markdown="1">
<summary>Đáp án</summary>

Với $p(x) = a_0 + a_1 x + a_2 x^2$, ta có $T(p)(x) = a_1 x + 2a_2 x^2$. Giải $T(p) = \lambda p$:
- $\lambda = 0$: $a_1 = a_2 = 0$, đa thức riêng là các hằng số khác $0$, $\operatorname{span}\{1\}$.
- $\lambda = 1$: $a_0 = a_2 = 0$, đa thức riêng $\operatorname{span}\{x\}$.
- $\lambda = 2$: $a_0 = a_1 = 0$, đa thức riêng $\operatorname{span}\{x^2\}$.
(Không còn trị riêng nào khác vì $\dim \mathcal{P}_2 = 3$.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$, $v \ne 0$: $v$ là hướng được giữ nguyên, $\lambda$ là hệ số co giãn (có thể âm hoặc bằng $0$).
- $\lambda$ là trị riêng $\iff$ $\det(A - \lambda I) = 0$; vector riêng là các vector khác $0$ của $\operatorname{Null}(A - \lambda I)$.
- Ma trận tam giác: trị riêng là đường chéo. Phép chiếu: $1, 0$; phản xạ: $1, -1$; quay: không có trị riêng thực.
- Vector riêng của các trị riêng phân biệt thì độc lập tuyến tính.
</div>
