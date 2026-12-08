---
layout: post
title: "Nhân ma trận: bốn cách nhìn"
chapter: '03'
order: 2
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Tính AB theo phần tử, theo cột, theo hàng và theo tổng các tích cột–hàng; nhân ma trận là hợp các phép biến đổi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính $AB$ theo bốn cách: phần tử, cột, hàng, tổng các tích cột–hàng;
- chọn cách nhìn phù hợp cho từng câu hỏi;
- giải thích tích ma trận là hợp của hai phép biến đổi, và vì sao $AB \ne BA$ bằng hình học.

</div>

## Ví dụ mở đầu

Trên mặt phẳng, phép quay $90^\circ$ ngược chiều kim đồng hồ đưa $e_1 = (1, 0)$ tới $(0, 1)$ và $e_2 = (0, 1)$ tới $(-1, 0)$. Phép trượt ngang giữ $e_1$ và đẩy $e_2$ tới $(1, 1)$. Ghi ảnh của $e_1, e_2$ thành cột, ta có hai ma trận

$$
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}.
$$

Trượt trước rồi quay, hay quay trước rồi trượt: hình vuông đơn vị có rơi vào cùng một chỗ không? Tính bằng ma trận, $RS = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}$ còn $SR = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$. Hai kết quả khác nhau. Bài này giải thích vì sao tích ma trận lại là "làm phép này rồi làm phép kia".

## Cách 1: theo phần tử

Đây là định nghĩa ở Bài 3.1: $(AB)_{ij}$ là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$. Dùng khi chỉ cần một vài phần tử, hoặc khi tính tay ma trận nhỏ.

## Cách 2: theo cột

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Cột của tích).** Nếu $B = [b_1 \ \cdots \ b_p]$ thì $AB = [A b_1 \ \cdots \ A b_p]$. Mỗi cột của $AB$ là một tổ hợp tuyến tính các cột của $A$, với hệ số lấy từ cột tương ứng của $B$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử thứ $i$ của cột $j$ của $AB$ là $\sum_k a_{ik} b_{kj}$, cũng là phần tử thứ $i$ của $A b_j$. Theo Định nghĩa 3 của Bài 3.1, $A b_j = \sum_k b_{kj} a_k$ là tổ hợp các cột $a_k$ của $A$.
</div>

Hệ quả: mọi cột của $AB$ nằm trong span các cột của $A$. Dùng cách này khi hỏi về *không gian cột*, hoặc khi giải nhiều hệ $Ax = b_j$ cùng lúc.

## Cách 3: theo hàng

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2 (Hàng của tích).** Hàng $i$ của $AB$ bằng (hàng $i$ của $A$) nhân $B$. Mỗi hàng của $AB$ là tổ hợp tuyến tính các hàng của $B$, với hệ số lấy từ hàng tương ứng của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử thứ $j$ của hàng $i$ của $AB$ là $\sum_k a_{ik} b_{kj}$. Đây là thành phần thứ $j$ của vectơ hàng $\sum_k a_{ik}\,(\text{hàng } k \text{ của } B)$.
</div>

Phép biến đổi sơ cấp trên hàng là phép nhân bên trái bằng một ma trận (Bài 3.4) chính vì cách nhìn này.

## Cách 4: tổng các tích cột–hàng

<div class="textbook-theorem" markdown="1">
**Mệnh đề 3 (Tích ngoài).** Gọi $a_k$ là cột $k$ của $A$ và $r_k$ là hàng $k$ của $B$. Khi đó

$$
AB = a_1 r_1 + a_2 r_2 + \cdots + a_n r_n ,
$$

trong đó mỗi $a_k r_k$ (cột nhân hàng) là một ma trận cỡ $m \times p$ có hạng tối đa 1.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử $(i, j)$ của $a_k r_k$ là $a_{ik} b_{kj}$. Cộng theo $k$ được $\sum_k a_{ik} b_{kj} = (AB)_{ij}$.
</div>

Cách nhìn này là nền của SVD ở Chương 11: một ma trận được viết thành tổng các ma trận hạng 1, và giữ lại vài số hạng lớn nhất là nén dữ liệu.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (bốn cách cho cùng một tích).** $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$.

- Phần tử: $(AB)_{11} = 1\cdot5 + 2\cdot7 = 19$, $(AB)_{12} = 22$, $(AB)_{21} = 43$, $(AB)_{22} = 50$.
- Cột: cột 1 của $AB$ là $5(1, 3) + 7(2, 4) = (19, 43)$.
- Hàng: hàng 2 của $AB$ là $3(5, 6) + 4(7, 8) = (43, 50)$.
- Cột–hàng:

$$
\begin{bmatrix} 1 \\ 3 \end{bmatrix}\begin{bmatrix} 5 & 6 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix}\begin{bmatrix} 7 & 8 \end{bmatrix} = \begin{bmatrix} 5 & 6 \\ 15 & 18 \end{bmatrix} + \begin{bmatrix} 14 & 16 \\ 28 & 32 \end{bmatrix} = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}.
$$
</div>

## Nhân ma trận là hợp các phép biến đổi

Mỗi ma trận $A$ cỡ $m \times n$ cho một phép biến đổi $x \mapsto Ax$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Cột $j$ của $A$ là ảnh của $e_j$ (vectơ có số 1 ở vị trí $j$): $A e_j = a_j$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích là hợp).** Với mọi $x$, $(AB)x = A(Bx)$. Tức là áp dụng $AB$ cho $x$ giống hệt việc áp dụng $B$ trước, rồi $A$ sau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xem $x$ là ma trận một cột và dùng tính kết hợp (Định lý 1, Bài 3.1).
</div>

Chú ý thứ tự: trong $AB$, phép $B$ đứng bên phải nên được làm **trước**. Đọc từ phải sang trái, như khi viết hợp hàm $f(g(x))$.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (giải thích ví dụ mở đầu bằng hình).** $RS$ là trượt trước, quay sau. Hình vuông đơn vị bị trượt thành hình bình hành có đỉnh $(1, 0), (2, 1), (1, 1)$, rồi quay $90^\circ$: cột của $RS$ là $R(1, 0) = (0, 1)$ và $R(1, 1) = (-1, 1)$.

$SR$ là quay trước, trượt sau. Hình vuông quay thành hình vuông có cạnh $(0, 1)$ và $(-1, 0)$, rồi bị trượt ngang: $S(0, 1) = (1, 1)$ và $S(-1, 0) = (-1, 0)$. Hình bình hành cuối cùng nghiêng theo hướng khác. Hai phép không đổi chỗ được cho nhau, nên $RS \ne SR$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (quay hai lần).** Phép quay góc $\alpha$ có ma trận $R_\alpha = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}$. Quay $\beta$ rồi quay $\alpha$ là quay $\alpha + \beta$, nên $R_\alpha R_\beta = R_{\alpha+\beta}$. Nhân hai ma trận ra, so sánh phần tử $(1, 1)$:

$$
\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta).
$$

Công thức cộng lượng giác hoá ra là một phép nhân ma trận. Ở đây $R_\alpha R_\beta = R_\beta R_\alpha$: hai phép quay quanh cùng một gốc giao hoán với nhau.
</div>

## Ứng dụng: mạng nơ-ron và quy tắc dây chuyền

Một mạng nơ-ron tuyến tính hai lớp tính $y = W_2 (W_1 x)$. Theo Định lý 1, nó tương đương với một lớp duy nhất có ma trận $W = W_2 W_1$. Vì vậy mạng sâu cần hàm kích hoạt phi tuyến giữa các lớp; nếu không, thêm lớp không làm mô hình mạnh hơn. Khi huấn luyện, đạo hàm của hợp các phép biến đổi là tích các ma trận Jacobi (quy tắc dây chuyền trong khoá Giải tích), và thư viện học sâu tính các tích đó theo đúng thứ tự từ phải sang trái hoặc ngược lại tuỳ chi phí.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=mul" title="Minh hoạ: bốn cách nhìn phép nhân ma trận" description="Chọn cách nhìn: hàng · cột, theo cột, theo hàng, hay tổng các tích cột × hàng." height="560px" %}

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=compose" title="Minh hoạ: nhân ma trận là hợp hai phép biến đổi" description="Thực hiện B rồi A trên mặt phẳng; so sánh AB và BA." height="640px" %}

### Video ngắn: Nhân ma trận là hợp hai phép biến đổi

{% include reel.html src="composition-grid.mp4" caption="Trượt bằng A rồi quay bằng B cho đúng kết quả của một ma trận BA; đổi thứ tự thì lá cờ nằm chỗ khác, nên AB ≠ BA. Cột của BA là B nhân cột của A. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Tính cột 2 của $AB$ với $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 3 \\ 2 & 0 \\ 0 & 1 \end{bmatrix}$ chỉ bằng cách nhìn theo cột.

<details>
<summary>Đáp án</summary>

$3(1, 0) + 0(0, 1) + 1(2, -1) = (5, -1)$.

</details>

**Bài tập 2 (cơ bản).** Viết $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$ thành tích một cột với một hàng.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} 2 \\ 3 \end{bmatrix}\begin{bmatrix} 1 & 2 \end{bmatrix}$. Ma trận có hạng 1.

</details>

**Bài tập 3 (vận dụng).** Phép phản xạ qua trục $x$ là $F = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$. Tính $FR$ và $RF$ với $R$ là phép quay $90^\circ$. Mỗi tích là phép biến đổi hình học nào?

<details>
<summary>Đáp án</summary>

$FR = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$: phản xạ qua đường $y = -x$. $RF = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$: phản xạ qua đường $y = x$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh: nếu $B$ có một cột bằng 0 thì $AB$ có cột đó bằng 0; nếu $A$ có một hàng bằng 0 thì $AB$ có hàng đó bằng 0.

<details>
<summary>Đáp án</summary>

Theo cột: cột $j$ của $AB$ là $A b_j = A\,0 = 0$. Theo hàng: hàng $i$ của $AB$ là (hàng $i$ của $A$)$B = 0 B = 0$.

</details>

**Bài tập 5 (nâng cao / lập trình).** Với hai ma trận ngẫu nhiên cỡ $500 \times 500$ trong NumPy, so sánh thời gian của `A @ B` với một vòng lặp Python ba tầng theo định nghĩa. Vì sao chênh lệch lớn như vậy dù số phép nhân bằng nhau?

<details>
<summary>Đáp án</summary>

`A @ B` chạy trong vài mili giây, vòng lặp Python mất hàng chục giây. Thư viện BLAS sắp xếp phép tính theo khối để dùng bộ nhớ đệm, dùng lệnh vectơ của CPU và nhiều lõi; chi phí của vòng lặp Python nằm ở trình thông dịch, không ở phép nhân.

</details>

**Bài tập 6 (cơ bản).** Cho $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & -1 \\ 1 & 3 \end{bmatrix}$. Hãy viết lại $AB$ dưới dạng tổng của $2$ ma trận hạng $1$ (cách nhìn 4: tổng các tích cột–hàng).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$AB = \begin{bmatrix} 1 \\ 3 \end{bmatrix}\begin{bmatrix} 2 & -1 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix}\begin{bmatrix} 1 & 3 \end{bmatrix} = \begin{bmatrix} 2 & -1 \\ 6 & -3 \end{bmatrix} + \begin{bmatrix} 2 & 6 \\ 4 & 12 \end{bmatrix} = \begin{bmatrix} 4 & 5 \\ 10 & 9 \end{bmatrix}.$$

</details>

**Bài tập 7 (cơ bản).** Dùng cách nhìn theo hàng (Cách 3) để tính hàng thứ nhất của $AB$ với $A = \begin{bmatrix} 2 & -1 & 3 \\ 0 & 4 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 0 \\ -2 & 5 \\ 3 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Hàng 1 của $AB$ là tổ hợp tuyến tính các hàng của $B$ theo hệ số hàng 1 của $A$:
$$2\begin{bmatrix} 1 & 0 \end{bmatrix} - 1\begin{bmatrix} -2 & 5 \end{bmatrix} + 3\begin{bmatrix} 3 & 1 \end{bmatrix} = \begin{bmatrix} 13 & -2 \end{bmatrix}.$$

</details>

**Bài tập 8 (vận dụng).** Cho $E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -3 & 0 & 1 \end{bmatrix}$ và $A$ là ma trận $3 \times 4$ bất kỳ có các hàng $r_1, r_2, r_3$. Dùng cách nhìn theo hàng để mô tả các hàng của $EA$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Các hàng của $EA$ là tổ hợp tuyến tính của các hàng của $A$: hàng 1 là $r_1$, hàng 2 là $r_2$, hàng 3 là $r_3 - 3r_1$. Nhân bên trái với $E$ tương ứng với phép biến đổi hàng $R_3 \to R_3 - 3R_1$.

</details>

**Bài tập 9 (vận dụng).** Cho $A$ là ma trận $m \times n$ và $D = \operatorname{diag}(d_1, \dots, d_n)$. Dùng cách nhìn theo cột và theo hàng để mô tả sự khác biệt giữa $AD$ và $DA$ (khi $m = n$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Trong $AD$, cột $j$ của $A$ được nhân với $d_j$.
- Trong $DA$, hàng $i$ của $A$ được nhân với $d_i$.

</details>

**Bài tập 10 (vận dụng).** Giải thích bằng Cách 2 (theo cột) vì sao tích $AB$ thoả mãn: mọi cột của $AB$ đều là tổ hợp tuyến tính của các cột của $A$. Từ đó suy ra $\operatorname{rank}(AB) \le \operatorname{rank}(A)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Cột $j$ của $AB$ là $A b_j = \sum_{k} b_{kj} a_k$, tức tổ hợp tuyến tính của các cột của $A$. Do đó không gian cột của $AB$ nằm gọn trong không gian cột của $A$, suy ra $\operatorname{rank}(AB) \le \operatorname{rank}(A)$.

</details>

**Bài tập 11 (nâng cao).** Cho $u \in \mathbb{R}^m$ và $v \in \mathbb{R}^n$ khác $0$. Chứng minh rằng với ma trận tích ngoài $M = u v^T$ (cỡ $m \times n$), mọi ma trận tích $M^2$ (khi $m = n$) đều thoả $M^2 = (v^T u) M$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Áp dụng tính kết hợp của phép nhân ma trận:
$$M^2 = (u v^T)(u v^T) = u (v^T u) v^T.$$
Vì $v^T u$ là một số vô hướng ($1 \times 1$), ta có thể đưa ra trước:
$$M^2 = (v^T u)(u v^T) = (v^T u) M.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phần tử: hàng nhân cột. Cột: $AB = [Ab_1 \cdots Ab_p]$. Hàng: hàng của $AB$ là tổ hợp các hàng của $B$. Cột–hàng: $AB = \sum_k a_k r_k$, tổng các ma trận hạng 1.
- Cột $j$ của $A$ là ảnh của $e_j$.
- $(AB)x = A(Bx)$: tích là hợp, làm $B$ trước rồi $A$; thứ tự quan trọng nên $AB \ne BA$ nói chung.
</div>
