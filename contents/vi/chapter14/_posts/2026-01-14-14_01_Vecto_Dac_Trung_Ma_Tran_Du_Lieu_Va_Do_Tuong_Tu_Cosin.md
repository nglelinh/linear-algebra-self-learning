---
layout: post
title: "Vectơ đặc trưng, ma trận dữ liệu và độ tương tự cosin"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Biểu diễn n mẫu dữ liệu bằng ma trận X cỡ n × d; ma trận Gram XXᵀ chứa mọi tích vô hướng, và độ tương tự cosin so sánh hướng thay vì độ dài."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- biểu diễn dữ liệu bằng ma trận $X$ cỡ $n \times d$ (mỗi hàng là một mẫu, mỗi cột là một đặc trưng);
- tính ma trận Gram $XX^T$ và ma trận độ tương tự cosin của các mẫu;
- giải thích khi nào nên dùng cosin thay cho khoảng cách Euclid, và liên hệ với tìm kiếm bằng vectơ biểu diễn (embedding).

</div>

## Ví dụ mở đầu

Bốn văn bản ngắn được mô tả bằng số lần xuất hiện của ba từ "vectơ", "ma trận", "xác suất":

| Văn bản | vectơ | ma trận | xác suất |
|---|---|---|---|
| $a$ | $1$ | $2$ | $0$ |
| $b$ | $2$ | $4$ | $0$ |
| $c$ | $0$ | $1$ | $1$ |
| $d$ | $3$ | $0$ | $1$ |

Văn bản $b$ chính là $a$ viết dài gấp đôi. Theo khoảng cách Euclid, $\lVert a - b \rVert = \sqrt5 \approx 2{,}24$ nhưng $\lVert a - c \rVert = \sqrt3 \approx 1{,}73$: $c$ "gần" $a$ hơn $b$. Điều đó sai với trực giác về nội dung. Ta cần một thước đo chỉ quan tâm đến **hướng** của vectơ.

## Ma trận dữ liệu

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Với $n$ mẫu, mỗi mẫu là một **vectơ đặc trưng** $x_i \in \mathbb{R}^d$, **ma trận dữ liệu** là $X \in \mathbb{R}^{n \times d}$ có hàng thứ $i$ là $x_i^T$. Cột thứ $j$ của $X$ chứa giá trị của đặc trưng $j$ trên mọi mẫu.
</div>

Quy ước "hàng là mẫu" là chuẩn trong NumPy, pandas, scikit-learn và PyTorch. Nhiều phép toán trên toàn bộ dữ liệu trở thành một phép nhân ma trận:

- $Xw$ là vectơ gồm $n$ tích vô hướng $x_i^Tw$ (dự đoán của một mô hình tuyến tính trên mọi mẫu, Bài 14-02);
- $\tfrac1n\mathbf{1}^TX$ là vectơ trung bình của các đặc trưng;
- $X^TX$ (cỡ $d \times d$) so sánh các **đặc trưng**; sau khi trừ trung bình, chia $n - 1$ là ma trận hiệp phương sai (Bài 11-05);
- $XX^T$ (cỡ $n \times n$) so sánh các **mẫu**.

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Ma trận Gram** của các mẫu là $K = XX^T$, với $K_{ij} = x_i^Tx_j$.
</div>

$K$ đối xứng và nửa xác định dương (Bài 10-04), và $K_{ii} = \lVert x_i \rVert^2$. Khoảng cách Euclid cũng đọc được từ $K$: $\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}$.

## Độ tương tự cosin

<div class="textbook-definition" markdown="1">
**Định nghĩa.** **Độ tương tự cosin** của hai vectơ khác $0$ là

$$
\cos(x, y) = \frac{x^Ty}{\lVert x \rVert\,\lVert y \rVert} \in [-1, 1].
$$
</div>

Theo Bài 01-02, đây là cosin của góc giữa $x$ và $y$. Nó bằng $1$ khi hai vectơ cùng hướng, $0$ khi vuông góc, $-1$ khi ngược hướng, và **không đổi khi nhân một vectơ với số dương**. Nếu chuẩn hoá mỗi hàng của $X$ thành vectơ đơn vị (được $\hat X$), ma trận độ tương tự cosin chính là ma trận Gram $\hat X\hat X^T$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Với $X$ là bảng trên,

$$
XX^T = \begin{bmatrix} 5 & 10 & 2 & 3 \\ 10 & 20 & 4 & 6 \\ 2 & 4 & 2 & 1 \\ 3 & 6 & 1 & 10 \end{bmatrix}, \qquad \hat X\hat X^T \approx \begin{bmatrix} 1 & 1 & 0{,}632 & 0{,}424 \\ 1 & 1 & 0{,}632 & 0{,}424 \\ 0{,}632 & 0{,}632 & 1 & 0{,}224 \\ 0{,}424 & 0{,}424 & 0{,}224 & 1 \end{bmatrix}.
$$

Chẳng hạn $\cos(a, c) = \tfrac{2}{\sqrt5\sqrt2} = \tfrac{2}{\sqrt{10}} \approx 0{,}632$. Theo cosin, $b$ giống hệt $a$ (cosin bằng $1$), rồi tới $c$, cuối cùng là $d$. Thứ tự này khớp trực giác về nội dung.
</div>

**Liên hệ với khoảng cách.** Với vectơ đơn vị, $\lVert \hat x - \hat y \rVert^2 = 2 - 2\cos(x, y)$: trên mặt cầu đơn vị, xếp hạng theo cosin và theo khoảng cách Euclid là một. Vì vậy nhiều hệ thống chuẩn hoá embedding rồi dùng tích vô hướng.

## Ứng dụng: tìm kiếm ngữ nghĩa bằng embedding

Các mô hình ngôn ngữ hiện đại biến mỗi câu, đoạn văn hay ảnh thành một vectơ **embedding** $e \in \mathbb{R}^d$ (thường $d$ từ vài trăm đến vài nghìn), sao cho nội dung giống nhau cho vectơ gần cùng hướng. Tìm kiếm ngữ nghĩa (và hệ RAG cung cấp ngữ cảnh cho chatbot) làm như sau: lập ma trận $\hat E$ gồm embedding đã chuẩn hoá của mọi tài liệu, tính embedding $\hat q$ của câu hỏi, rồi lấy các tài liệu có giá trị lớn nhất trong vectơ $\hat E\hat q$, tức cosin lớn nhất. Một phép nhân ma trận–vectơ thay cho việc so khớp từ khoá. Cơ chế attention trong Transformer (khoá Học sâu, Chương 07) cũng dựa trên tích vô hướng giữa các vectơ truy vấn và khoá.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter14/cosin.html" title="Minh hoạ: độ tương tự cosin" description="Kéo các vectơ bài báo và truy vấn q, so sánh cosin với khoảng cách." height="640px" %}

### Video ngắn: Độ tương tự cosin giữa các vectơ biểu diễn

{% include reel.html src="cosine-embedding.mp4" caption="Văn bản a = (1; 2; 0), b = (2; 4; 0) = 2a, c = (0; 1; 1), d = (3; 0; 1). Theo khoảng cách Euclid, c gần a hơn b (√3 < √5), trái trực giác. Chuẩn hoá về mặt cầu đơn vị: a và b trùng nhau. Cosin: cos(a, b) = 1, cos(a, c) ≈ 0,63, cos(a, d) ≈ 0,42. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Với $X$ của Ví dụ 1, dùng ma trận Gram tính $\lVert c - d \rVert$.

<details>
<summary>Đáp án</summary>

$\lVert c - d \rVert^2 = K_{33} - 2K_{34} + K_{44} = 2 - 2 + 10 = 10$, nên $\lVert c - d \rVert = \sqrt{10}$. Kiểm tra trực tiếp: $c - d = (-3, 1, 0)$.

</details>

**Bài tập 2.** Chứng minh $\cos(x, y)$ không đổi khi thay $x$ bằng $tx$ với $t > 0$, và đổi dấu khi $t < 0$.

<details>
<summary>Đáp án</summary>

$\cos(tx, y) = \dfrac{t\,x^Ty}{\lvert t\rvert\,\lVert x \rVert\,\lVert y \rVert} = \operatorname{sign}(t)\cos(x, y)$.

</details>

**Bài tập 3.** Chứng minh với $x, y$ đơn vị, $\lVert x - y \rVert^2 = 2 - 2\cos(x, y)$. Suy ra: trong các vectơ đơn vị, vectơ gần $q$ nhất theo Euclid cũng là vectơ có cosin lớn nhất với $q$.

<details>
<summary>Đáp án</summary>

$\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2x^Ty + \lVert y \rVert^2 = 2 - 2x^Ty$, với $x^Ty = \cos(x, y)$. Hàm $c \mapsto 2 - 2c$ giảm, nên cực tiểu khoảng cách tương ứng cực đại cosin.

</details>

**Bài tập 4 (lập trình).** Với $X$ cỡ $n \times d$ trong NumPy, viết một dòng tính ma trận cosin $n \times n$, và một hàm trả về chỉ số $k$ mẫu giống vectơ truy vấn $q$ nhất.

<details>
<summary>Đáp án</summary>

`Xh = X / np.linalg.norm(X, axis=1, keepdims=True)`; `S = Xh @ Xh.T`. Với truy vấn: `s = Xh @ (q / np.linalg.norm(q))`, rồi `np.argsort(-s)[:k]`.

</details>

**Bài tập 5.** Cho ma trận dữ liệu $X = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 4 & 0 \\ 0 & 1 & 1 \end{bmatrix}$. Tính ma trận Gram $K = XX^T$ và ma trận tương đồng cosin $S = \hat{X}\hat{X}^T$. Cặp mẫu nào giống nhau nhất theo cosin?

<details markdown="1">
<summary>Đáp án</summary>

$$K = XX^T = \begin{bmatrix} 5 & 10 & 2 \\ 10 & 20 & 4 \\ 2 & 4 & 2 \end{bmatrix}.$$
Chuẩn các hàng lần lượt là $\sqrt{5}, 2\sqrt{5}, \sqrt{2}$, nên
$$S = \begin{bmatrix} 1 & 1 & 2/\sqrt{10} \\ 1 & 1 & 2/\sqrt{10} \\ 2/\sqrt{10} & 2/\sqrt{10} & 1 \end{bmatrix}.$$
Hai mẫu $1$ và $2$ giống nhau hoàn toàn theo hướng ($S_{12} = 1$) vì hàng $2$ gấp đôi hàng $1$.

</details>

**Bài tập 6.** Tính độ tương đồng cosin và khoảng cách Euclid giữa $x = (3, 4)$ và $y = (6, 8)$, rồi so sánh với $z = (4, -3)$. Giải thích vì sao $\cos(x, y) = 1$ dù $\|x - y\|_2 = 5$.

<details markdown="1">
<summary>Đáp án</summary>

- $\cos(x, y) = \frac{18 + 32}{5 \cdot 10} = 1$, còn $\|x - y\|_2 = \|(3, 4)\|_2 = 5$.
- $\cos(x, z) = \frac{12 - 12}{5 \cdot 5} = 0$, còn $\|x - z\|_2 = \|(-1, 7)\|_2 = \sqrt{50} = 5\sqrt{2}$.
Độ tương đồng cosin chỉ đo góc giữa hai vectơ nên không đổi khi nhân vectơ với hằng số dương, còn khoảng cách Euclid phụ thuộc cả vào độ dài.

</details>

**Bài tập 7.** Dùng ma trận Gram $K = XX^T$ ở Bài tập 5 để tính $\|x_1 - x_3\|_2^2$ và $\|x_2 - x_3\|_2^2$ theo công thức $K_{ii} - 2K_{ij} + K_{jj}$.

<details markdown="1">
<summary>Đáp án</summary>

- $\|x_1 - x_3\|_2^2 = K_{11} - 2K_{13} + K_{33} = 5 - 2(2) + 2 = 3$.
- $\|x_2 - x_3\|_2^2 = K_{22} - 2K_{23} + K_{33} = 20 - 2(4) + 2 = 14$.

</details>

**Bài tập 8.** Có ba tài liệu đã chuẩn hoá trong cơ sở dữ liệu: $\hat{e}_1 = (1, 0, 0)$, $\hat{e}_2 = (\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0)$, $\hat{e}_3 = (0, 0, 1)$. Với truy vấn $q = (3, 1, 2)$, hãy xếp hạng mức độ giống từ cao đến thấp mà không cần chuẩn hoá $q$, và giải thích vì sao vẫn đúng.

<details markdown="1">
<summary>Đáp án</summary>

Tính tích vô hướng $\hat{E}q$: $\hat{e}_1^T q = 3$, $\hat{e}_2^T q = \frac{4}{\sqrt{2}} = 2\sqrt{2} \approx 2{,}828$, $\hat{e}_3^T q = 2$. Vì mọi $\hat{e}_i$ đã có chuẩn $1$ và $\|q\|_2 > 0$ là hằng số chung cho cả ba phép so sánh, nên thứ tự $\hat{e}_i^T q$ trùng với thứ tự $\cos(\hat{e}_i, q)$: xếp hạng là $1 > 2 > 3$.

</details>

**Bài tập 9.** Chứng minh rằng với mọi $x, y \in \mathbb{R}^d \setminus \{0\}$, ta có $-1 \le \cos(x, y) \le 1$, và $\cos(x, y) = 1$ khi và chỉ khi $y = tx$ với $t > 0$.

<details markdown="1">
<summary>Đáp án</summary>

Theo bất đẳng thức Cauchy–Schwarz (Bài 07-02), $\lvert x^T y \rvert \le \|x\|_2 \|y\|_2$, chia hai vế cho $\|x\|_2 \|y\|_2 > 0$ được $-1 \le \cos(x, y) \le 1$. Dấu bằng $\cos(x, y) = 1$ xảy ra khi và chỉ khi $x^T y = \|x\|_2 \|y\|_2 > 0$, tức $x$ và $y$ cùng hướng ($y = tx$ với $t = \|y\|_2 / \|x\|_2 > 0$).

</details>

**Bài tập 10 (nâng cao).** Cho $X \in \mathbb{R}^{n \times d}$, ma trận Gram $K = XX^T$ và ma trận $C = X^T X$. Chứng minh $K$ và $C$ đều đối xứng nửa xác định dương và có cùng tập các trị riêng khác $0$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $u \in \mathbb{R}^n$, $u^T K u = \|X^T u\|_2^2 \ge 0$; với mọi $v \in \mathbb{R}^d$, $v^T C v = \|Xv\|_2^2 \ge 0$, nên cả hai đều đối xứng nửa xác định dương. Nếu $Cv = \lambda v$ với $\lambda \ne 0$ và $v \ne 0$, đặt $u = Xv$. Khi đó $u \ne 0$ (nếu $Xv = 0$ thì $\lambda v = X^T Xv = 0$, vô lý) và $Ku = X(X^T X v) = X(\lambda v) = \lambda u$. Ngược lại, từ $Ku = \lambda u$ suy ra $C(X^T u) = \lambda (X^T u)$. Do đó $K$ và $C$ có cùng các trị riêng dương.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận dữ liệu $X \in \mathbb{R}^{n \times d}$: hàng là mẫu, cột là đặc trưng.
- Ma trận Gram $XX^T$ chứa mọi tích vô hướng giữa các mẫu; $\lVert x_i - x_j \rVert^2 = K_{ii} - 2K_{ij} + K_{jj}$.
- Cosin $x^Ty/(\lVert x \rVert\lVert y \rVert)$ so sánh hướng, không phụ thuộc độ dài; với hàng đã chuẩn hoá, ma trận cosin là $\hat X\hat X^T$.
- Tìm kiếm bằng embedding: một phép nhân $\hat E\hat q$ rồi lấy các giá trị lớn nhất.
</div>
