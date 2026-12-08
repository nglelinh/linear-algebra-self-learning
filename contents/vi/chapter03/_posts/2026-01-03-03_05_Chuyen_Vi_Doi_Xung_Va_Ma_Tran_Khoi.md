---
layout: post
title: "Chuyển vị, ma trận đối xứng và ma trận khối"
chapter: '03'
order: 5
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Tính chất của chuyển vị, (AB)ᵀ = BᵀAᵀ, ma trận đối xứng và AᵀA, nhân ma trận theo khối."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dùng các tính chất của chuyển vị, đặc biệt $(AB)^T = B^T A^T$;
- nhận biết ma trận đối xứng và chứng minh $A^T A$, $AA^T$ luôn đối xứng;
- chia ma trận thành khối và nhân theo khối như nhân ma trận số;
- dùng $A^T A$ để tính tất cả các tích vô hướng giữa các cột dữ liệu.

</div>

## Ví dụ mở đầu

Bốn sinh viên được đo hai đặc trưng (đã chuẩn hoá): số giờ tự học và số bài tập đã nộp. Ghi thành ma trận dữ liệu $X$ cỡ $4 \times 2$, mỗi cột là một đặc trưng:

$$
X = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ 1 & 0 \\ 2 & 1 \end{bmatrix}.
$$

Muốn biết hai đặc trưng "đi cùng nhau" đến mức nào, ta tính tích vô hướng của hai cột: $1\cdot2 + 0\cdot1 + 1\cdot0 + 2\cdot1 = 4$. Cùng với độ dài bình phương của mỗi cột ($6$ và $6$), cả ba số nằm gọn trong một tích:

$$
X^T X = \begin{bmatrix} 6 & 4 \\ 4 & 6 \end{bmatrix}.
$$

Ma trận này đối xứng qua đường chéo. Bài này giải thích vì sao, và vì sao $X^T X$ xuất hiện khắp nơi trong thống kê và học máy.

## Các tính chất của chuyển vị

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với các ma trận có cỡ phù hợp và số $c$:

1. $(A^T)^T = A$;
2. $(A + B)^T = A^T + B^T$ và $(cA)^T = c A^T$;
3. $(AB)^T = B^T A^T$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) và (2) suy ra trực tiếp từ định nghĩa $(A^T)_{ij} = a_{ji}$. Với (3), cho $A$ cỡ $m \times n$, $B$ cỡ $n \times p$. Phần tử $(i, j)$ của $(AB)^T$ là phần tử $(j, i)$ của $AB$, tức $\sum_k a_{jk} b_{ki}$. Phần tử $(i, j)$ của $B^T A^T$ là $\sum_k (B^T)_{ik} (A^T)_{kj} = \sum_k b_{ki} a_{jk}$. Hai tổng bằng nhau.
</div>

Chú ý thứ tự đảo ngược, giống như $(AB)^{-1} = B^{-1}A^{-1}$. Với ba ma trận, $(ABC)^T = C^T B^T A^T$.

Tích vô hướng và chuyển vị liên hệ qua một đẳng thức hay dùng: với $x \in \mathbb{R}^n$, $y \in \mathbb{R}^m$ và $A$ cỡ $m \times n$,

$$
(Ax) \cdot y = (Ax)^T y = x^T A^T y = x \cdot (A^T y).
$$

Đẳng thức này là cách định nghĩa chuyển vị "không cần toạ độ", và sẽ dùng nhiều ở Chương 07 và 10.

## Ma trận đối xứng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận đối xứng, phản đối xứng).** Ma trận vuông $A$ gọi là *đối xứng* nếu $A^T = A$, tức $a_{ij} = a_{ji}$ với mọi $i, j$. $A$ gọi là *phản đối xứng* nếu $A^T = -A$.
</div>

Ma trận đối xứng giống như ảnh soi gương qua đường chéo chính. Ví dụ ma trận khoảng cách giữa các thành phố (khoảng cách từ $i$ tới $j$ bằng từ $j$ tới $i$), ma trận kề của đồ thị vô hướng, ma trận hiệp phương sai.

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Với mọi ma trận $A$ cỡ $m \times n$, các ma trận $A^T A$ (cấp $n$) và $A A^T$ (cấp $m$) đều đối xứng. Hơn nữa phần tử $(i, j)$ của $A^T A$ là tích vô hướng của cột $i$ với cột $j$ của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $(A^T A)^T = A^T (A^T)^T = A^T A$ theo Định lý 1. Tương tự cho $AA^T$. Phần tử $(i, j)$ của $A^T A$ là hàng $i$ của $A^T$ (tức cột $i$ của $A$) nhân vô hướng với cột $j$ của $A$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Mọi ma trận vuông $A$ viết được duy nhất thành tổng một ma trận đối xứng và một ma trận phản đối xứng:

$$
A = \underbrace{\tfrac12 (A + A^T)}_{\text{đối xứng}} + \underbrace{\tfrac12 (A - A^T)}_{\text{phản đối xứng}} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Kiểm tra trực tiếp bằng Định lý 1 rằng hai số hạng có tính chất như ghi. Nếu $A = S + K = S' + K'$ với $S, S'$ đối xứng và $K, K'$ phản đối xứng, thì $S - S' = K' - K$ vừa đối xứng vừa phản đối xứng, nên bằng chính đối của nó, tức bằng $0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $A = \begin{bmatrix} 1 & 4 \\ 2 & 3 \end{bmatrix}$ có phần đối xứng $\begin{bmatrix} 1 & 3 \\ 3 & 3 \end{bmatrix}$ và phần phản đối xứng $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Phần phản đối xứng là phép quay $90^\circ$ theo chiều kim đồng hồ; nó không đóng góp gì vào $x^T A x$, vì $x^T K x$ là một số bằng chuyển vị của chính nó $x^T K^T x = -x^T K x$, nên bằng 0. Điều này quan trọng cho dạng toàn phương ở Chương 10.
</div>

## Ma trận khối

Một ma trận lớn có thể chia thành các *khối* bằng các đường kẻ ngang và dọc. Nếu cách chia cột của $A$ khớp với cách chia hàng của $B$, thì nhân $AB$ theo khối giống hệt nhân ma trận số, chỉ cần giữ thứ tự trong mỗi tích khối:

$$
\begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix}
\begin{bmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{bmatrix}
= \begin{bmatrix} A_{11}B_{11} + A_{12}B_{21} & A_{11}B_{12} + A_{12}B_{22} \\ A_{21}B_{11} + A_{22}B_{21} & A_{21}B_{12} + A_{22}B_{22} \end{bmatrix}.
$$

Lý do: phần tử $(i, j)$ của $AB$ là $\sum_k a_{ik} b_{kj}$; tách tổng theo $k$ thành các đoạn ứng với khối cột của $A$, mỗi đoạn là một phần tử của một tích khối.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Cho $A = \begin{bmatrix} A_{11} & I \\ 0 & 2I \end{bmatrix}$ và $B = \begin{bmatrix} I & 0 \\ C & I \end{bmatrix}$ với các khối $2 \times 2$, $A_{11} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \\ 2 & 0 \end{bmatrix}$. Nhân theo khối:

$$
AB = \begin{bmatrix} A_{11} + C & I \\ 2C & 2I \end{bmatrix} = \begin{bmatrix} 2 & 3 & 1 & 0 \\ 5 & 4 & 0 & 1 \\ 2 & 2 & 2 & 0 \\ 4 & 0 & 0 & 2 \end{bmatrix}.
$$

Ta chỉ cần cộng hai ma trận $2 \times 2$ và nhân $C$ với 2, thay vì 64 phép nhân số.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (nghịch đảo khối chéo).** Nếu $M = \begin{bmatrix} A & 0 \\ 0 & D \end{bmatrix}$ với $A, D$ vuông khả nghịch thì $M^{-1} = \begin{bmatrix} A^{-1} & 0 \\ 0 & D^{-1} \end{bmatrix}$: nhân theo khối được $I$. Ví dụ $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$ và $\begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1/3 & 0 \\ -1/3 & 1 \end{bmatrix}$ cho ngay nghịch đảo của ma trận $4 \times 4$ ghép chéo từ hai khối này.
</div>

## Ứng dụng: ma trận Gram và hiệp phương sai

Trong học máy, ma trận dữ liệu $X$ có $m$ hàng (mẫu) và $n$ cột (đặc trưng). Ma trận $X^T X$ cỡ $n \times n$ gọi là *ma trận Gram* của các cột. Nếu mỗi cột đã trừ đi trung bình của nó, thì $\tfrac{1}{m-1} X^T X$ là *ma trận hiệp phương sai*: phần tử chéo là phương sai của mỗi đặc trưng, phần tử ngoài chéo là hiệp phương sai giữa hai đặc trưng. Nó đối xứng theo Định lý 2. Hồi quy tuyến tính (Chương 08) giải hệ $X^T X\, \beta = X^T y$, và PCA (Chương 11) tìm các hướng riêng của ma trận hiệp phương sai.

Ma trận khối cũng là cách các thư viện nhân ma trận lớn: chia thành khối vừa bộ nhớ đệm của CPU, hoặc chia cho nhiều máy tính, mỗi máy nhân một số tích khối.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/phep_toan_ma_tran.html?mode=T" title="Minh hoạ: chuyển vị và ma trận đối xứng" description="Bấm một ô của A để xem nó đi đâu trong Aᵀ; thẻ A + Aᵀ cho một ma trận đối xứng." height="560px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Với $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}$, kiểm tra $(AB)^T = B^T A^T$ và $(AB)^T \ne A^T B^T$.

<details>
<summary>Đáp án</summary>

$AB = \begin{bmatrix} 5 & 2 \\ 1 & 1 \end{bmatrix}$, $(AB)^T = \begin{bmatrix} 5 & 1 \\ 2 & 1 \end{bmatrix} = B^T A^T$. Còn $A^T B^T = \begin{bmatrix} 3 & 1 \\ 6 & 3 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Tìm $a, b, c$ để $\begin{bmatrix} 1 & a & 3 \\ 2 & 4 & b \\ c & 5 & 6 \end{bmatrix}$ đối xứng.

<details>
<summary>Đáp án</summary>

$a = 2$, $b = 5$, $c = 3$.

</details>

**Bài tập 3 (vận dụng).** Chứng minh: nếu $A, B$ đối xứng cùng cấp thì $AB$ đối xứng khi và chỉ khi $AB = BA$.

<details>
<summary>Đáp án</summary>

$(AB)^T = B^T A^T = BA$. Vậy $(AB)^T = AB$ khi và chỉ khi $BA = AB$.

</details>

**Bài tập 4 (vận dụng).** Tính $XX^T$ với $X$ ở ví dụ mở đầu. Phần tử $(i, j)$ của nó có nghĩa gì?

<details>
<summary>Đáp án</summary>

$XX^T = \begin{bmatrix} 5 & 2 & 1 & 4 \\ 2 & 1 & 0 & 1 \\ 1 & 0 & 1 & 2 \\ 4 & 1 & 2 & 5 \end{bmatrix}$. Phần tử $(i, j)$ là tích vô hướng của sinh viên $i$ và sinh viên $j$ (hai hàng), đo mức giống nhau giữa hai sinh viên.

</details>

**Bài tập 5 (nâng cao).** Cho $M = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ với $A, D$ vuông khả nghịch. Tìm $M^{-1}$ dạng khối.

<details>
<summary>Đáp án</summary>

$M^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} B D^{-1} \\ 0 & D^{-1} \end{bmatrix}$. Kiểm tra bằng nhân khối: khối $(1, 2)$ của $MM^{-1}$ là $-AA^{-1}BD^{-1} + BD^{-1} = 0$.

</details>

**Bài tập 6 (cơ bản).** Cho $A = \begin{bmatrix} 1 & 2 \\ -1 & 3 \\ 0 & 4 \end{bmatrix}$. Tính $A^T A$ và $A A^T$, và kiểm tra rằng cả hai đều là ma trận đối xứng.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$A^T A = \begin{bmatrix} 2 & -1 \\ -1 & 29 \end{bmatrix},\quad A A^T = \begin{bmatrix} 5 & 5 & 8 \\ 5 & 10 & 12 \\ 8 & 12 & 16 \end{bmatrix}.$$
Cả hai đều thoả $M^T = M$ (vì $(A^T A)^T = A^T (A^T)^T = A^T A$ và $(A A^T)^T = A A^T$).

</details>

**Bài tập 7 (cơ bản).** Ma trận vuông $K$ thoả $K^T = -K$ được gọi là ma trận phản đối xứng. Cho ví dụ một ma trận phản đối xứng $3 \times 3$ khác $0$, và chứng minh mọi phần tử trên đường chéo chính của $K$ phải bằng $0$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ví dụ: $K = \begin{bmatrix} 0 & 2 & -1 \\ -2 & 0 & 5 \\ 1 & -5 & 0 \end{bmatrix}$.
Chứng minh: $(K^T)_{ii} = k_{ii}$, mà $K^T = -K$ nên $k_{ii} = -k_{ii} \implies 2k_{ii} = 0 \implies k_{ii} = 0$.

</details>

**Bài tập 8 (vận dụng).** Dùng nhân ma trận theo khối để tính tích $\begin{bmatrix} I_2 & A \\ 0 & I_2 \end{bmatrix} \begin{bmatrix} I_2 & B \\ 0 & I_2 \end{bmatrix}$ với $A, B$ là các ma trận $2 \times 2$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$$\begin{bmatrix} I_2 & A \\ 0 & I_2 \end{bmatrix} \begin{bmatrix} I_2 & B \\ 0 & I_2 \end{bmatrix} = \begin{bmatrix} I_2^2 + A \cdot 0 & I_2 B + A I_2 \\ 0 \cdot I_2 + I_2 \cdot 0 & 0 \cdot B + I_2^2 \end{bmatrix} = \begin{bmatrix} I_2 & A + B \\ 0 & I_2 \end{bmatrix}.$$

</details>

**Bài tập 9 (vận dụng).** Chứng minh rằng nếu $A$ khả nghịch thì $A^T$ cũng khả nghịch và $(A^T)^{-1} = (A^{-1})^T$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Lấy chuyển vị hai vế của $A A^{-1} = I$ và $A^{-1} A = I$:
$$(A^{-1})^T A^T = I^T = I,\quad A^T (A^{-1})^T = I^T = I.$$
Theo định nghĩa nghịch đảo, $A^T$ khả nghịch và $(A^T)^{-1} = (A^{-1})^T$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh rằng mọi ma trận vuông $A$ bất kỳ đều viết được một cách duy nhất dưới dạng tổng $A = S + K$, trong đó $S$ đối xứng ($S^T = S$) và $K$ phản đối xứng ($K^T = -K$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Đặt $S = \tfrac12(A + A^T)$ và $K = \tfrac12(A - A^T)$. Dễ thấy $S^T = S$, $K^T = -K$, và $S + K = A$.
Tính duy nhất: nếu $A = S_1 + K_1$ thì $A^T = S_1 - K_1$, suy ra $S_1 = \tfrac12(A + A^T) = S$ và $K_1 = \tfrac12(A - A^T) = K$.

</details>

**Bài tập 11 (nâng cao).** Cho ma trận khối $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ với $A$ vuông khả nghịch. Biết rằng có thể khử khối $C$ bằng phép nhân khối:
$$\begin{bmatrix} I & 0 \\ -CA^{-1} & I \end{bmatrix} \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & S \end{bmatrix}.$$
Tìm biểu thức của khối $S$ (gọi là phần bù Schur của $A$ trong $M$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Thực hiện phép nhân khối:
- Khối $(2, 1)$: $-CA^{-1}A + C = 0$.
- Khối $(2, 2)$: $S = -CA^{-1}B + D = D - C A^{-1} B$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $(AB)^T = B^T A^T$; $(Ax)\cdot y = x \cdot (A^T y)$.
- Ma trận đối xứng: $A^T = A$. $A^TA$ và $AA^T$ luôn đối xứng; $A^TA$ chứa mọi tích vô hướng giữa các cột của $A$.
- Mọi ma trận vuông = phần đối xứng + phần phản đối xứng.
- Nhân theo khối như nhân số, giữ thứ tự trong mỗi tích khối.
</div>
