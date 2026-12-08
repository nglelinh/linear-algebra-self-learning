---
layout: post
title: "Ma trận trong các cơ sở khác nhau và ma trận đồng dạng"
chapter: '06'
order: 5
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Cùng một ánh xạ có các ma trận khác nhau trong các cơ sở khác nhau, liên hệ bởi B = P⁻¹AP; ma trận đồng dạng có cùng định thức, vết và hạng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính ma trận của một toán tử trong cơ sở mới bằng công thức $[T]_B = P^{-1} A P$;
- đi ngược lại: dựng ma trận chính tắc từ ma trận trong một cơ sở "tốt";
- chứng minh ma trận đồng dạng có cùng định thức, vết và hạng;
- giải thích vì sao chọn cơ sở hợp lý làm ma trận đơn giản hơn.

</div>

## Ví dụ mở đầu

Ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ làm gì với mặt phẳng? Nhìn các cột thì khó nói. Nhưng thử với hai vectơ đặc biệt: $A(1, 1) = (3, 3) = 3(1, 1)$ và $A(1, -1) = (1, -1)$. Vậy $A$ kéo giãn gấp 3 theo đường chéo $y = x$ và giữ nguyên đường chéo $y = -x$. Trong cơ sở $B = \{(1, 1), (1, -1)\}$, ánh xạ này chỉ là

$$
[T]_B = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Cùng một phép biến đổi, nhưng chọn đúng hệ trục thì ma trận gần như không còn gì để tính.

## Công thức đổi cơ sở cho toán tử

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Cho $T : \mathbb{R}^n \to \mathbb{R}^n$ có ma trận chính tắc $A$, và $B = \{b_1, \dots, b_n\}$ là một cơ sở. Đặt $P = [b_1\ \cdots\ b_n]$. Khi đó

$$
[T]_B = P^{-1} A P, \qquad A = P\, [T]_B\, P^{-1} .
$$

Tổng quát hơn, với toán tử $T$ trên $V$ và hai cơ sở $B, C$: $[T]_B = P^{-1} [T]_C P$ với $P = P_{C \leftarrow B}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $T = \operatorname{id} \circ T \circ \operatorname{id}$ và áp dụng Định lý 1 Bài 6.4 với các cơ sở $B \to C \to C \to B$:

$$
[T]_{B \leftarrow B} = [\operatorname{id}]_{B \leftarrow C}\, [T]_{C \leftarrow C}\, [\operatorname{id}]_{C \leftarrow B} = P_{B \leftarrow C}\, [T]_C\, P_{C \leftarrow B} = P^{-1} [T]_C P,
$$

vì $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$ (Bài 5.6). Với $C$ là cơ sở chuẩn, $P_{C \leftarrow B}$ là ma trận có cột $b_i$.
</div>

Đọc từ phải sang trái: $P$ đổi toạ độ theo $B$ sang toạ độ chuẩn, $A$ thực hiện phép biến đổi, $P^{-1}$ đổi về toạ độ theo $B$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận đồng dạng).** Hai ma trận vuông $A$, $A'$ cùng cấp gọi là *đồng dạng* nếu có $P$ khả nghịch với $A' = P^{-1} A P$.
</div>

Theo Định lý 1, hai ma trận đồng dạng là hai ma trận của *cùng một* toán tử trong hai cơ sở.

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Nếu $A$ và $A'$ đồng dạng thì $\det A' = \det A$, $\operatorname{tr} A' = \operatorname{tr} A$ và $\operatorname{rank} A' = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Định thức: Hệ quả 1 Bài 4.5. Vết: với mọi $X, Y$ cùng cấp, $\operatorname{tr}(XY) = \sum_{i,k} x_{ik} y_{ki} = \operatorname{tr}(YX)$; lấy $X = P^{-1}$, $Y = AP$ được $\operatorname{tr}(P^{-1}AP) = \operatorname{tr}(APP^{-1}) = \operatorname{tr} A$. Hạng: $A$ và $A'$ là ma trận của cùng một toán tử $T$, và hạng bằng $\dim \operatorname{im} T$, không phụ thuộc cơ sở.
</div>

Những đại lượng không đổi khi đổi cơ sở là thuộc tính của *phép biến đổi*, không phải của cách ghi toạ độ. Định thức là hệ số co giãn thể tích, nên đương nhiên không phụ thuộc hệ trục.

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A$ ở ví dụ mở đầu và $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:

$$
P^{-1} A P = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Kiểm tra Định lý 2: $\det = 3$ và $\operatorname{tr} = 4$ ở cả hai ma trận.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (phép chiếu lên đường thẳng).** Tìm ma trận chính tắc của phép chiếu vuông góc lên đường $y = 2x$. Chọn cơ sở tốt: $b_1 = (1, 2)$ nằm trên đường (giữ nguyên), $b_2 = (-2, 1)$ vuông góc với đường (bị đưa về 0). Vậy $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và, với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \tfrac15 \begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$:

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} .
$$

Kiểm tra: $A(1, 2) = (1, 2)$, $A(-2, 1) = (0, 0)$, $\det A = 0$, $\operatorname{tr} A = 1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (phép phản xạ).** Phản xạ qua cùng đường $y = 2x$: giữ $b_1$, đổi dấu $b_2$, nên $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ và

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix} .
$$

$\det A = -1$ (lật định hướng), $\operatorname{tr} A = 0$, đúng với $\operatorname{diag}(1, -1)$.
</div>

## Ứng dụng: chọn hệ trục phù hợp với bài toán

Kỹ sư phân tích ứng suất trong một tấm thép không dùng trục $x, y$ cố định, mà tìm các *trục chính*, nơi ma trận ứng suất có dạng đường chéo: theo các hướng đó vật liệu chỉ bị kéo hoặc nén, không bị cắt. Trong thống kê, PCA (Chương 11) chọn hệ trục theo các hướng dữ liệu biến thiên nhiều nhất. Cả hai đều là bài toán tìm cơ sở $B$ sao cho $P^{-1}AP$ là ma trận đường chéo, như ví dụ mở đầu. Các vectơ $(1, 1)$ và $(1, -1)$ ở đó gọi là *vectơ riêng*, các số 3 và 1 là *trị riêng*; Chương 9 dạy cách tìm chúng một cách hệ thống.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=similar" title="Minh hoạ: ma trận đồng dạng P⁻¹AP" description="Cùng một phép biến đổi viết trong cơ sở {p₁, p₂}; vết và định thức không đổi." height="660px" %}

### Video ngắn: Một phép biến đổi, hai hệ toạ độ: ma trận đồng dạng

{% include reel.html src="similar-matrices.mp4" caption="Hai khung đồng bộ: toạ độ chuẩn và toạ độ theo cơ sở B, công thức P⁻¹AP, chiếu, phản xạ, luỹ thừa A¹⁰, vết bằng nhau và trục chính của ứng suất." %}

## Bài tập

**Bài tập 1 (cơ bản).** Cho $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và $B = \{(1, 1), (1, -2)\}$. Tính $[T]_B = P^{-1}AP$.

<details>
<summary>Đáp án</summary>

$A(1, 1) = (5, 5)$, $A(1, -2) = (2, -4)$. Vậy $[T]_B = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Hai ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ và $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ có đồng dạng không?

<details>
<summary>Đáp án</summary>

Không: vết đều bằng 4 nhưng định thức là 3 và 4. (Ngoài ra $P^{-1}(2I)P = 2I$ với mọi $P$.)

</details>

**Bài tập 3 (vận dụng).** Tìm ma trận chính tắc của phép chiếu vuông góc lên đường $y = x$ và của phép phản xạ qua đường đó.

<details>
<summary>Đáp án</summary>

Chiếu: $\tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. Phản xạ: $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ (khớp Bài 6.2).

</details>

**Bài tập 4 (vận dụng).** Chứng minh: nếu $A' = P^{-1} A P$ thì $A'^k = P^{-1} A^k P$. Dùng Ví dụ 1 để tính $A^{5}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Các cặp $PP^{-1}$ ở giữa triệt tiêu. $A^5 = P \operatorname{diag}(243, 1) P^{-1} = \begin{bmatrix} 122 & 121 \\ 121 & 122 \end{bmatrix}$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh ma trận phép chiếu ở Ví dụ 2 thoả $A^2 = A$, còn ma trận phản xạ ở Ví dụ 3 thoả $A^2 = I$, chỉ bằng cách nhìn $[T]_B$.

<details>
<summary>Đáp án</summary>

$\operatorname{diag}(1, 0)^2 = \operatorname{diag}(1, 0)$ và $\operatorname{diag}(1, -1)^2 = I$; dùng Bài tập 4 với $k = 2$.

</details>

**Bài tập 6 (cơ bản).** Cho $A = \begin{bmatrix} 1 & 3 \\ 0 & 2 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$. Tính $B = P^{-1} A P$ và kiểm tra $\operatorname{tr}(B) = \operatorname{tr}(A)$, $\det(B) = \det(A)$.

<details markdown="1">
<summary>Đáp án</summary>

$P^{-1} = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix}$. Tính $P^{-1} A P = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 6 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$. Cả $A$ và $B$ đều có vết $3$ và định thức $2$.

</details>

**Bài tập 7 (cơ bản).** Hai ma trận $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ có đồng dạng không? Điều này cho thấy gì về vết và định thức?

<details markdown="1">
<summary>Đáp án</summary>

Không: với mọi ma trận khả nghịch $P$, $P^{-1} I P = I \ne A$. Dù $A$ và $B$ cùng vết $2$ và cùng định thức $1$, chúng không đồng dạng; vậy cùng vết và định thức chỉ là điều kiện cần, chưa đủ.

</details>

**Bài tập 8 (vận dụng).** Cho $T : \mathbb{R}^2 \to \mathbb{R}^2$ là phép phản xạ qua đường thẳng $y = 2x$. Dùng cơ sở thích hợp $B = \{(1, 2), (-2, 1)\}$ để viết $[T]_B$, rồi tính ma trận chính tắc $[T]_E = P [T]_B P^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

$T(1, 2) = (1, 2)$ và $T(-2, 1) = (2, -1) = -(-2, 1)$, nên $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$. Với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \frac{1}{5}\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$, ta được $[T]_E = \frac{1}{5}\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$.

</details>

**Bài tập 9 (vận dụng).** Biết $A = P D P^{-1}$ với $D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Tính $A$ và $A^4$ mà không nhân trực tiếp $A$ bốn lần.

<details markdown="1">
<summary>Đáp án</summary>

$P^{-1} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, nên $A = P D P^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Vì $D^4 = \operatorname{diag}(81, 1)$, ta có $A^4 = P D^4 P^{-1} = \begin{bmatrix} 41 & 40 \\ 40 & 41 \end{bmatrix}$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh rằng nếu $A$ và $B$ đồng dạng ($B = P^{-1} A P$) thì $A^T$ và $B^T$ cũng đồng dạng.

<details markdown="1">
<summary>Đáp án</summary>

Lấy chuyển vị hai vế của $B = P^{-1} A P$ được $B^T = P^T A^T (P^{-1})^T = (P^T) A^T (P^T)^{-1}$. Đặt $Q = (P^T)^{-1}$ (khả nghịch) thì $B^T = Q^{-1} A^T Q$, nên $A^T$ và $B^T$ đồng dạng.

</details>

**Bài tập 11 (nâng cao).** Chứng minh quan hệ đồng dạng trên $M_{n \times n}$ là một quan hệ tương đương (phản xạ, đối xứng, bắc cầu), và hai ma trận đồng dạng luôn có cùng hạng.

<details markdown="1">
<summary>Đáp án</summary>

Phản xạ: $A = I^{-1} A I$. Đối xứng: $B = P^{-1} A P \implies A = (P^{-1})^{-1} B P^{-1}$. Bắc cầu: $B = P^{-1} A P$ và $C = Q^{-1} B Q \implies C = (PQ)^{-1} A (PQ)$. Nếu $B = P^{-1} A P$, nhân với ma trận khả nghịch không đổi hạng nên $\operatorname{rank} B = \operatorname{rank}(P^{-1} A P) = \operatorname{rank} A$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trong cơ sở $B$ (cột của $P$): $[T]_B = P^{-1} A P$, và $A = P [T]_B P^{-1}$.
- Ma trận đồng dạng là ma trận của cùng một toán tử trong hai cơ sở; chúng có cùng định thức, vết, hạng.
- Chọn cơ sở phù hợp (hướng được giữ, hướng bị triệt tiêu) làm ma trận thành đường chéo; đây là ý tưởng của chéo hoá ở Chương 9.
</div>
