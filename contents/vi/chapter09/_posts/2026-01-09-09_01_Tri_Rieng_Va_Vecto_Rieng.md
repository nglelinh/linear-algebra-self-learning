---
layout: post
title: "Trị riêng và vectơ riêng"
chapter: '09'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Vectơ riêng là hướng được ánh xạ giữ nguyên, trị riêng là hệ số co giãn trên hướng đó: Av = λv."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa $Av = \lambda v$ và kiểm tra một vectơ cho trước có phải vectơ riêng không;
- tìm trị riêng, vectơ riêng của các phép biến đổi hình học (chiếu, phản xạ, quay, co giãn) bằng hình học, không cần tính;
- nhận ra $\lambda$ là trị riêng khi và chỉ khi $A - \lambda I$ suy biến.

</div>

## Ví dụ mở đầu

Xét $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ tác động lên các vectơ của mặt phẳng. Hầu hết vectơ bị xoay đi: $Ae_1 = (2, 1)$ không cùng phương với $e_1 = (1, 0)$. Nhưng có hai hướng đặc biệt:

$$
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Trên đường chéo $y = x$, $A$ chỉ kéo giãn gấp 3; trên đường $y = -x$, $A$ giữ nguyên. Biết hai hướng này là biết toàn bộ $A$: mọi vectơ là tổ hợp $c_1(1,1) + c_2(1,-1)$, và $A$ biến nó thành $3c_1(1,1) + c_2(1,-1)$. Chương này là về việc tìm những hướng như vậy.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Trị riêng, vectơ riêng).** Cho $A$ là ma trận vuông $n \times n$. Số $\lambda$ là một *trị riêng* của $A$ nếu tồn tại vectơ $v \ne 0$ sao cho

$$
Av = \lambda v.
$$

Khi đó $v$ là một *vectơ riêng* ứng với $\lambda$. Tổng quát hơn, định nghĩa giống hệt cho ánh xạ tuyến tính $T : V \to V$.
</div>

Điều kiện $v \ne 0$ là bắt buộc: $A0 = \lambda 0$ đúng với mọi $\lambda$. Nhưng $\lambda = 0$ được phép: $Av = 0v = 0$ với $v \ne 0$ nghĩa là $v \in \operatorname{Null} A$.

Nếu $v$ là vectơ riêng thì mọi $cv$ ($c \ne 0$) cũng là vectơ riêng với cùng $\lambda$: vectơ riêng là một *hướng* (đường thẳng qua gốc) chứ không phải một vectơ.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\lambda$ là trị riêng của $A$ khi và chỉ khi $A - \lambda I$ suy biến, khi và chỉ khi $\det(A - \lambda I) = 0$. Các vectơ riêng ứng với $\lambda$ là các vectơ khác $0$ của $\operatorname{Null}(A - \lambda I)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $Av = \lambda v \iff (A - \lambda I)v = 0$. Có $v \ne 0$ như vậy khi và chỉ khi $\operatorname{Null}(A - \lambda I) \ne \{0\}$, khi và chỉ khi $A - \lambda I$ không khả nghịch, khi và chỉ khi định thức bằng $0$ (Chương 04).
</div>

## Trị riêng của các phép biến đổi hình học

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- *Phép chiếu* $P$ lên đường thẳng $L$ trong $\mathbb{R}^2$: vectơ trên $L$ giữ nguyên ($\lambda = 1$), vectơ vuông góc với $L$ bị biến thành $0$ ($\lambda = 0$).
- *Phép phản xạ* qua $L$: vectơ trên $L$ giữ nguyên ($\lambda = 1$), vectơ vuông góc với $L$ đổi chiều ($\lambda = -1$).
- *Phép co giãn* $\begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix}$: $e_1$ với $\lambda = 3$, $e_2$ với $\lambda = \tfrac{1}{2}$.
- *Phép quay* $90^\circ$: mọi vectơ khác $0$ đều bị quay, không có trị riêng thực (sẽ có trị riêng phức $\pm i$, Bài 09-05).
- *Phép trượt* $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$: chỉ có trục $x$ giữ nguyên ($\lambda = 1$); mọi hướng khác bị nghiêng đi.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Trị riêng của một ma trận tam giác (trên hoặc dưới) là các phần tử trên đường chéo của nó.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $A - \lambda I$ cũng tam giác, với đường chéo $a_{ii} - \lambda$. Định thức của ma trận tam giác là tích đường chéo, nên $\det(A - \lambda I) = \prod_i (a_{ii} - \lambda)$, bằng $0$ đúng khi $\lambda$ là một $a_{ii}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Các vectơ riêng $v_1, \dots, v_k$ ứng với các trị riêng *phân biệt* $\lambda_1, \dots, \lambda_k$ thì độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử ngược lại và gọi $j$ là chỉ số nhỏ nhất sao cho $v_j$ là tổ hợp của $v_1, \dots, v_{j-1}$ (độc lập): $v_j = \sum_{i<j} c_i v_i$. Nhân với $A$: $\lambda_j v_j = \sum_{i<j} c_i \lambda_i v_i$. Trừ đi $\lambda_j$ lần đẳng thức đầu: $0 = \sum_{i<j} c_i(\lambda_i - \lambda_j)v_i$. Vì $v_1, \dots, v_{j-1}$ độc lập và $\lambda_i \ne \lambda_j$, mọi $c_i = 0$, nên $v_j = 0$, mâu thuẫn.
</div>

## Ứng dụng: PageRank

Google xếp hạng trang web bằng cách coi mạng là một ma trận $M$: phần tử $m_{ij}$ là xác suất một người lướt web đi từ trang $j$ sang trang $i$. Vectơ "độ quan trọng" $r$ của các trang thoả $Mr = r$: nó là vectơ riêng ứng với trị riêng $1$. Ma trận có hàng tỷ hàng, nhưng chỉ cần một vectơ riêng, tìm bằng phép lặp luỹ thừa (Bài 09-06). Chương 13 trình bày chi tiết.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig" title="Minh hoạ: trị riêng và vectơ riêng" description="Kéo x quanh đường tròn đơn vị: khi Ax cùng phương với x, đó là vectơ riêng." height="660px" %}

### Video ngắn: Hướng nào không bị xoay?

{% include reel.html src="eigen-directions.mp4" caption="24 vectơ đơn vị dưới tác động của A = [2 1; 1 2]: hầu hết bị xoay, chỉ hai hướng (1; 1) và (1; −1) giữ nguyên hướng, giãn 3 lần và 1 lần. Tìm trị riêng bằng det(A − λ I) = λ² − 4λ + 3 = 0. Phép trượt chỉ có một hướng riêng; phép quay 60° không có hướng riêng thực. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Kiểm tra $(1, 2)$ và $(1, -1)$ là vectơ riêng của $A = \begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ và tìm trị riêng tương ứng. Vectơ $(1, 0)$ có phải vectơ riêng không?

<details>
<summary>Đáp án</summary>

$A(1,2) = (5, 10) = 5(1, 2)$ và $A(1,-1) = (-1, 1) = -1 \cdot (1, -1)$: trị riêng $5$ và $-1$. $A(1,0) = (1, 4)$ không cùng phương với $(1, 0)$, nên không phải.

</details>

**Bài tập 2.** Không tính toán, tìm trị riêng và vectơ riêng của phép phản xạ qua mặt phẳng $z = 0$ trong $\mathbb{R}^3$.

<details>
<summary>Đáp án</summary>

Mọi vectơ trong mặt phẳng $z = 0$ giữ nguyên: $\lambda = 1$ với không gian riêng $\operatorname{span}\{e_1, e_2\}$. Trục $z$ đổi chiều: $\lambda = -1$ với vectơ riêng $e_3$.

</details>

**Bài tập 3.** Chứng minh: nếu $Av = \lambda v$ thì $A^2v = \lambda^2v$, và nếu $A$ khả nghịch thì $A^{-1}v = \lambda^{-1}v$.

<details>
<summary>Đáp án</summary>

$A^2v = A(\lambda v) = \lambda Av = \lambda^2 v$. Nếu $A$ khả nghịch thì $\lambda \ne 0$ (nếu không $Av = 0$ với $v \ne 0$); nhân $Av = \lambda v$ với $\lambda^{-1}A^{-1}$ được $\lambda^{-1}v = A^{-1}v$.

</details>

**Bài tập 4.** Chứng minh $A$ và $A^T$ có cùng trị riêng.

<details>
<summary>Đáp án</summary>

$\det(A^T - \lambda I) = \det((A - \lambda I)^T) = \det(A - \lambda I)$. (Vectơ riêng thì nói chung khác nhau.)

</details>

**Bài tập 5 (nâng cao).** Trên không gian các hàm khả vi vô hạn, tìm mọi "vectơ riêng" của phép đạo hàm $D(f) = f'$.

<details>
<summary>Đáp án</summary>

$f' = \lambda f$ có nghiệm $f(x) = ce^{\lambda x}$. Mọi số $\lambda$ đều là trị riêng, với vectơ riêng $e^{\lambda x}$. Đây là lý do hàm mũ xuất hiện khi giải phương trình vi phân tuyến tính (Bài 09-07).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$, $v \ne 0$: $v$ là hướng được giữ nguyên, $\lambda$ là hệ số co giãn (có thể âm hoặc bằng $0$).
- $\lambda$ là trị riêng $\iff$ $\det(A - \lambda I) = 0$; vectơ riêng là các vectơ khác $0$ của $\operatorname{Null}(A - \lambda I)$.
- Ma trận tam giác: trị riêng là đường chéo. Phép chiếu: $1, 0$; phản xạ: $1, -1$; quay: không có trị riêng thực.
- Vectơ riêng của các trị riêng phân biệt thì độc lập tuyến tính.
</div>
