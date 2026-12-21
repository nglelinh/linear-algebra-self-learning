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
- chọn cách nhìn phù hợp cho từng câu hỏi về cấu trúc không gian cột, hàng hoặc hạng của tích;
- giải thích tích ma trận là hợp của hai phép biến đổi, và vì sao $AB \ne BA$ bằng hình học.

</div>

## 1. Bài toán mở đầu

Trên mặt phẳng, phép quay $90^\circ$ ngược chiều kim đồng hồ đưa $e_1 = (1, 0)$ tới $(0, 1)$ và $e_2 = (0, 1)$ tới $(-1, 0)$. Phép trượt ngang giữ $e_1$ và đẩy $e_2$ tới $(1, 1)$. Ghi ảnh của $e_1, e_2$ thành cột, ta có hai ma trận

$$
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}.
$$

Trượt trước rồi quay, hay quay trước rồi trượt: hình vuông đơn vị có rơi vào cùng một chỗ không? Tính bằng ma trận, $RS = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}$ còn $SR = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}$. Hai kết quả khác nhau.

**Câu hỏi:** Tại sao công thức nhân ma trận thoạt nhìn có vẻ máy móc lại tương ứng chính xác với việc thực hiện hai phép biến đổi nối tiếp nhau, và ngoài cách tính từng ô $(AB)_{ij}$, ta còn những cách nhìn nào khác giúp đọc ngay cấu trúc của tích $AB$?

## 2. Trực giác và Khám phá

Một phép nhân ma trận $AB$ thực chất chỉ là một tổng ba tầng $\sum_{k} a_{ik} b_{kj}$ được tổ chức lại theo bốn cách nhìn khác nhau, tùy vào việc bạn muốn đọc **từng ô**, **từng cột**, **từng hàng**, hay **cả ma trận dưới dạng tổng các lớp hạng 1**:

1. **Theo phần tử:** Lấy hàng $i$ của $A$ nhân vô hướng với cột $j$ của $B$. Tiện khi chỉ cần một vài ô cụ thể.
2. **Theo cột:** Mỗi cột của $AB$ là $A b_j$ — tổ hợp tuyến tính các cột của $A$. Cách nhìn này cho thấy ngay không gian cột của $AB$ luôn nằm trong không gian cột của $A$.
3. **Theo hàng:** Mỗi hàng của $AB$ là (hàng $i$ của $A$)$B$ — tổ hợp tuyến tính các hàng của $B$. Đây là lý do phép biến đổi sơ cấp trên hàng chính là nhân bên trái.
4. **Tổng các tích cột–hàng (tích ngoài):** Ghép cột $k$ của $A$ với hàng $k$ của $B$ thành một ma trận hạng $\le 1$, rồi cộng tất cả $n$ lớp lại.

Về mặt hình học, mỗi ma trận $A$ cỡ $m \times n$ định nghĩa một phép biến đổi $x \mapsto Ax$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$, trong đó cột $j$ của $A$ chính là ảnh của vector cơ sở $e_j$. Khi áp dụng $B$ trước rồi $A$ sau, vector $x$ biến thành $Bx$ rồi thành $A(Bx) = (AB)x$. Đọc từ phải sang trái: $B$ đứng bên phải nên tác động trước.

### Minh họa tương tác

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=mul" title="Minh hoạ: bốn cách nhìn phép nhân ma trận" description="Chọn cách nhìn: hàng · cột, theo cột, theo hàng, hay tổng các tích cột × hàng." height="560px" %}

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=compose" title="Minh hoạ: nhân ma trận là hợp hai phép biến đổi" description="Thực hiện B rồi A trên mặt phẳng; so sánh AB và BA." height="640px" %}

### Video ngắn: Nhân ma trận là hợp hai phép biến đổi

{% include reel.html src="composition-grid.mp4" caption="Trượt bằng A rồi quay bằng B cho đúng kết quả của một ma trận BA; đổi thứ tự thì lá cờ nằm chỗ khác, nên AB ≠ BA. Cột của BA là B nhân cột của A. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_matmul.mp4" caption="Video Living Textbook: Nhân ma trận như phép hợp ánh xạ (AB)x = A(Bx) theo thứ tự phải sang trái." %}

## 3. Định nghĩa và Kết quả chính

**Cách 1 (theo phần tử).** Đây là định nghĩa ở Bài 03-01: $(AB)_{ij}$ là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$. Dùng khi chỉ cần một vài phần tử, hoặc khi tính tay ma trận nhỏ.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Cách 2 — theo cột).** Nếu $B = [b_1 \ \cdots \ b_p]$ thì $AB = [A b_1 \ \cdots \ A b_p]$. Mỗi cột của $AB$ là một tổ hợp tuyến tính các cột của $A$, với hệ số lấy từ cột tương ứng của $B$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử thứ $i$ của cột $j$ của $AB$ là $\sum_k a_{ik} b_{kj}$, cũng là phần tử thứ $i$ của $A b_j$. Theo Định nghĩa 3 của Bài 03-01, $A b_j = \sum_k b_{kj} a_k$ là tổ hợp các cột $a_k$ của $A$.
</div>

Hệ quả: mọi cột của $AB$ nằm trong span các cột của $A$. Dùng cách này khi hỏi về *không gian cột*, hoặc khi giải nhiều hệ $Ax = b_j$ cùng lúc.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 2 (Cách 3 — theo hàng).** Hàng $i$ của $AB$ bằng (hàng $i$ của $A$) nhân $B$. Mỗi hàng của $AB$ là tổ hợp tuyến tính các hàng của $B$, với hệ số lấy từ hàng tương ứng của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử thứ $j$ của hàng $i$ của $AB$ là $\sum_k a_{ik} b_{kj}$. Đây là thành phần thứ $j$ của vector hàng $\sum_k a_{ik}\,(\text{hàng } k \text{ của } B)$.
</div>

Phép biến đổi sơ cấp trên hàng là phép nhân bên trái bằng một ma trận (Bài 03-04) chính vì cách nhìn này.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 3 (Cách 4 — tổng các tích cột–hàng / tích ngoài).** Gọi $a_k$ là cột $k$ của $A$ và $r_k$ là hàng $k$ của $B$. Khi đó

$$
AB = a_1 r_1 + a_2 r_2 + \cdots + a_n r_n ,
$$

trong đó mỗi $a_k r_k$ (cột nhân hàng) là một ma trận cỡ $m \times p$ có hạng tối đa 1.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần tử $(i, j)$ của $a_k r_k$ là $a_{ik} b_{kj}$. Cộng theo $k$ được $\sum_k a_{ik} b_{kj} = (AB)_{ij}$.
</div>

Cách nhìn này là nền của SVD ở Chương 11: một ma trận được viết thành tổng các ma trận hạng 1, và giữ lại vài số hạng lớn nhất là nén dữ liệu.

Mỗi ma trận $A$ cỡ $m \times n$ cho một phép biến đổi $x \mapsto Ax$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Cột $j$ của $A$ là ảnh của $e_j$ (vector có số 1 ở vị trí $j$): $A e_j = a_j$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tích là hợp các phép biến đổi).** Với mọi $x$, $(AB)x = A(Bx)$. Tức là áp dụng $AB$ cho $x$ giống hệt việc áp dụng $B$ trước, rồi $A$ sau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xem $x$ là ma trận một cột và dùng tính kết hợp (Định lý 3, Bài 03-01).
</div>

Chú ý thứ tự: trong $AB$, phép $B$ đứng bên phải nên được làm **trước**. Đọc từ phải sang trái, như khi viết hợp hàm $f(g(x))$.

## 4. Ví dụ minh họa và Tính toán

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

<div class="textbook-example" markdown="1">
**Ví dụ 2 (giải thích ví dụ mở đầu bằng hình).** $RS$ là trượt trước, quay sau. Hình vuông đơn vị bị trượt thành hình bình hành có đỉnh $(1, 0), (2, 1), (1, 1)$, rồi quay $90^\circ$: cột của $RS$ là $R(1, 0) = (0, 1)$ và $R(1, 1) = (-1, 1)$.

$SR$ là quay trước, trượt sau. Hình vuông quay thành hình vuông có cạnh $(0, 1)$ và $(-1, 0)$, rồi bị trượt ngang: $S(0, 1) = (1, 1)$ và $S(-1, 0) = (-1, 0)$. Hình bình hành cuối cùng nghiêng theo hướng khác. Hai phép không đổi chỗ được cho nhau, nên $RS \ne SR$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (quay hai lần).** Phép quay góc $\alpha$ có ma trận $R_\alpha = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}$. Quay $\beta$ rồi quay $\alpha$ là quay $\alpha + \beta$, nên $R_\alpha R_\beta = R_{\alpha+\beta}$. Nhân hai ma trận ra, so sánh phần tử $(1, 1)$:

$$
\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta).
$$

Công thức cộng lượng giác hóa ra là một phép nhân ma trận. Ở đây $R_\alpha R_\beta = R_\beta R_\alpha$: hai phép quay quanh cùng một gốc giao hoán với nhau.
</div>

## 5. Ứng dụng

- **Mạng nơ-ron và hàm kích hoạt phi tuyến:** Một mạng nơ-ron tuyến tính hai lớp tính $y = W_2 (W_1 x)$. Theo Định lý 1, nó tương đương với một lớp duy nhất có ma trận $W = W_2 W_1$. Vì vậy mạng sâu bắt buộc phải có hàm kích hoạt phi tuyến giữa các lớp; nếu không, thêm lớp không làm mô hình mạnh hơn.
- **Quy tắc dây chuyền và lan truyền ngược:** Khi huấn luyện mạng, đạo hàm của hợp các phép biến đổi là tích các ma trận Jacobi (quy tắc dây chuyền trong khóa Giải tích), và thư viện học sâu tính các tích đó theo đúng thứ tự từ phải sang trái hoặc ngược lại tuỳ chi phí tính toán.
- **Nén dữ liệu bằng tổng hạng 1 (Cách 4):** Một ảnh xám kích thước $1000 \times 1000$ có thể xấp xỉ bởi tổng của chỉ vài chục tích ngoài $a_k r_k$ thay vì lưu cả $10^6$ điểm ảnh (nền tảng của SVD ở Chương 11).

## 6. Bài tập và mở rộng

**Tầng 1 — Nhận biết & Tính toán cơ bản.** Cho $A = \begin{bmatrix} 1 & -1 \\ 2 & 0 \\ 0 & 3 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 4 \\ -1 & 3 \end{bmatrix}$. Dùng cách nhìn theo cột để tính cột 1 của $AB$, và dùng cách nhìn theo hàng để tính hàng 3 của $AB$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Cột 1 của $AB$: $2\begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} - 1\begin{bmatrix} -1 \\ 0 \\ 3 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \\ -3 \end{bmatrix}$.
- Hàng 3 của $AB$: $0\begin{bmatrix} 2 & 4 \end{bmatrix} + 3\begin{bmatrix} -1 & 3 \end{bmatrix} = \begin{bmatrix} -3 & 9 \end{bmatrix}$.

</details>

**Tầng 2 — Hiểu bản chất & Giải thích.** Cho $M = \begin{bmatrix} 2 & 4 & -6 \\ -1 & -2 & 3 \\ 3 & 6 & -9 \end{bmatrix}$. Không thực hiện khử Gauss, chỉ dùng Cách 4 (tổng các tích cột–hàng), hãy giải thích vì sao mọi ma trận $M$ có các cột tỷ lệ nhau đều có thể viết thành đúng một tích ngoài $u v^T$. Tìm một cặp $u, v$ như vậy.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Cột 2 bằng $2$ lần cột 1, cột 3 bằng $-3$ lần cột 1. Vậy $M$ được tạo từ một cột cơ sở $u = (2, -1, 3)^T$ nhân với hàng hệ số $v^T = (1, 2, -3)$:
$$M = \begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix}\begin{bmatrix} 1 & 2 & -3 \end{bmatrix}.$$

</details>

**Tầng 3 — Vận dụng tổng hợp.** Trên mặt phẳng $\mathbb{R}^2$, phép chiếu vuông góc lên trục $x$ có ma trận $P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và phép quay $90^\circ$ ngược chiều kim đồng hồ là $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Tính $PR$ và $RP$. Với vector $x = (2, 3)^T$, hãy tính $(PR)x$ và $(RP)x$ rồi giải thích ý nghĩa hình học của sự khác nhau đó.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $PR = \begin{bmatrix} 0 & -1 \\ 0 & 0 \end{bmatrix}$, nên $(PR)x = (-3, 0)^T$ (quay $(2, 3)$ thành $(-3, 2)$ rồi chiếu xuống trục $x$).
- $RP = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, nên $(RP)x = (0, 2)^T$ (chiếu $(2, 3)$ xuống trục $x$ thành $(2, 0)$ rồi quay $90^\circ$ thành $(0, 2)$).

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Giả sử $A$ cỡ $m \times n$, $B$ cỡ $n \times p$, và mọi hàng của $A$ đều trực giao với vector $v \in \mathbb{R}^n$? Khoan: giả sử $v \in \mathbb{R}^n$ thoả mãn $Av = 0$, và $B$ là ma trận sao cho mọi hàng của $B$ đều là bội của $v^T$ (tức $B = w v^T$ với $w \in \mathbb{R}^p$? Thực ra $B$ cỡ $n \times p$ nên $B = v w^T$). Chứng minh rằng $AB = 0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo Cách 2 (theo cột), cột $j$ của $B$ là $w_j v$, nên cột $j$ của $AB$ là $A(w_j v) = w_j (Av) = w_j \cdot 0 = 0$. Vì mọi cột của $AB$ đều bằng $0$, ta kết luận $AB = 0$.

</details>

**Tầng 5 — Mở rộng & Khám phá (Tự nghiên cứu).** Với tích của ba ma trận $A B C$, thứ tự ngoặc $(AB)C$ hay $A(BC)$ cho cùng một kết quả, nhưng số phép nhân số thực lại rất khác nhau nếu kích thước các ma trận chênh lệch lớn. Giả sử $A$ cỡ $10 \times 100$, $B$ cỡ $100 \times 5$, $C$ cỡ $5 \times 50$. Hãy tính số phép nhân vô hướng của $(AB)C$ so với $A(BC)$, rồi tìm hiểu thuật toán *Matrix Chain Multiplication* (quy hoạch động) để tối ưu thứ tự nhân chuỗi ma trận trong lan truyền ngược mạng nơ-ron.

---

**Luyện tập thêm.**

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

`A @ B` chạy trong vài mili giây, vòng lặp Python mất hàng chục giây. Thư viện BLAS sắp xếp phép tính theo khối để dùng bộ nhớ đệm, dùng lệnh vector của CPU và nhiều lõi; chi phí của vòng lặp Python nằm ở trình thông dịch, không ở phép nhân.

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
