---
layout: post
title: "Chéo hoá ma trận"
chapter: '09'
order: 4
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "A = PDP⁻¹ khi A có n vectơ riêng độc lập; trong cơ sở vectơ riêng, A chỉ là co giãn theo từng trục."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- quyết định một ma trận có chéo hoá được không bằng các bội của trị riêng;
- viết $A = PDP^{-1}$ với $P$ là ma trận các vectơ riêng và $D$ là ma trận chéo các trị riêng;
- giải thích chéo hoá là đổi sang cơ sở vectơ riêng (Bài 06-05).

</div>

## Ví dụ mở đầu

Ma trận chéo là loại dễ nhất: $D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ chỉ kéo giãn trục $x$ gấp 5 và trục $y$ gấp 2; $D^{100}$ là $\operatorname{diag}(5^{100}, 2^{100})$. Ma trận $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ không chéo, nhưng có vectơ riêng $(1, 1)$ với $\lambda = 5$ và $(1, -2)$ với $\lambda = 2$ (Bài 09-02). Nếu ta dùng hai vectơ này làm hệ trục toạ độ, $A$ cũng chỉ kéo giãn trục thứ nhất gấp 5 và trục thứ hai gấp 2: *trong hệ toạ độ đúng*, $A$ chính là $D$.

## Định lý chéo hoá

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chéo hoá được).** Ma trận vuông $A$ là *chéo hoá được* nếu tồn tại ma trận khả nghịch $P$ và ma trận chéo $D$ sao cho

$$
A = PDP^{-1}, \quad\text{tương đương}\quad P^{-1}AP = D.
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Ma trận $A$ cỡ $n \times n$ chéo hoá được khi và chỉ khi $A$ có $n$ vectơ riêng độc lập tuyến tính. Khi đó, nếu $v_1, \dots, v_n$ là các vectơ riêng độc lập với trị riêng $\lambda_1, \dots, \lambda_n$, thì

$$
P = \begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix}, \qquad D = \operatorname{diag}(\lambda_1, \dots, \lambda_n).
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo cột, $AP = \begin{bmatrix} Av_1 & \cdots & Av_n \end{bmatrix}$ và $PD = \begin{bmatrix} \lambda_1 v_1 & \cdots & \lambda_n v_n \end{bmatrix}$. Vậy $AP = PD$ khi và chỉ khi mỗi cột $v_i$ của $P$ thoả $Av_i = \lambda_i v_i$. Nếu các cột độc lập thì $P$ khả nghịch và $A = PDP^{-1}$. Ngược lại, nếu $A = PDP^{-1}$ thì $AP = PD$, nên các cột của $P$ (khác $0$ vì $P$ khả nghịch) là vectơ riêng, và chúng độc lập.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1.**

1. Nếu $A$ có $n$ trị riêng phân biệt thì $A$ chéo hoá được.
2. Tổng quát, $A$ chéo hoá được (trên $\mathbb{R}$) khi và chỉ khi đa thức đặc trưng phân tích thành các nhân tử bậc nhất thực và với mọi trị riêng, bội hình học bằng bội đại số.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Theo Định lý 3 Bài 09-01, $n$ vectơ riêng của $n$ trị riêng phân biệt thì độc lập. (2) Ghép các cơ sở của mọi không gian riêng; họ thu được độc lập (mở rộng của Định lý 3 Bài 09-01) và có số phần tử bằng tổng các bội hình học. Tổng này bằng $n$ khi và chỉ khi mọi bội hình học bằng bội đại số và tổng các bội đại số bằng $n$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$:

$$
P = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \quad D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}, \quad P^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}.
$$

Kiểm tra $AP = PD$: $AP = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$ và $PD = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$. Thứ tự các cột của $P$ phải khớp với thứ tự các trị riêng trên đường chéo của $D$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Bài 09-03), trị riêng $1$ có bội đại số và hình học cùng bằng $2$, trị riêng $4$ có cả hai bội bằng $1$. Vậy $A$ chéo hoá được:

$$
P = \begin{bmatrix} 1 & 1 & 1 \\ 1 & -1 & 0 \\ 1 & 0 & -1 \end{bmatrix}, \qquad D = \operatorname{diag}(4, 1, 1).
$$

Ngược lại, phép trượt $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ và ma trận $C$ ở Ví dụ 2 Bài 09-03 không chéo hoá được: bội hình học nhỏ hơn bội đại số.
</div>

## Ý nghĩa: đổi sang cơ sở vectơ riêng

Theo Bài 06-05, $P^{-1}AP$ là ma trận của ánh xạ $x \mapsto Ax$ trong cơ sở gồm các cột của $P$. Chéo hoá nghĩa là tìm một cơ sở mà trong đó ánh xạ *tách rời* thành $n$ phép co giãn độc lập. Đọc $A = PDP^{-1}$ từ phải sang trái khi tác động lên $x$:

1. $P^{-1}x$: tính toạ độ của $x$ theo cơ sở vectơ riêng;
2. $D$: nhân toạ độ thứ $i$ với $\lambda_i$;
3. $P$: đổi về toạ độ chuẩn.

Đây là cách tư duy mạnh nhất của chương: mọi câu hỏi về $A$ (luỹ thừa, hàm mũ, hành vi dài hạn) trở thành câu hỏi về $n$ số $\lambda_i$.

## Ứng dụng: tách rời các biến

Hai loài cùng sống trong một hệ sinh thái có số lượng $x_k$, $y_k$ mỗi năm thay đổi theo $\begin{bmatrix} x_{k+1} \\ y_{k+1} \end{bmatrix} = A\begin{bmatrix} x_k \\ y_k \end{bmatrix}$, hai biến ràng buộc lẫn nhau. Đổi biến $\begin{bmatrix} u \\ w \end{bmatrix} = P^{-1}\begin{bmatrix} x \\ y \end{bmatrix}$ cho $u_{k+1} = \lambda_1 u_k$, $w_{k+1} = \lambda_2 w_k$: hai phương trình độc lập, giải ngay. Kỹ thuật "chuyển sang toạ độ riêng" này là cách giải tiêu chuẩn cho hệ dao động, mạch điện, và mô hình kinh tế tuyến tính (Bài 09-06, 09-07).

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=diag&preset=gen" title="Minh hoạ: chéo hoá A = PDP⁻¹ từng bước" description="Kéo thanh bước: P⁻¹ đổi sang toạ độ riêng, D kéo dãn, P đưa về." height="660px" %}

### Video ngắn: Chéo hoá: chọn trục để A chỉ còn kéo giãn

{% include reel.html src="diagonalization-eigenbasis.mp4" caption="A = P·D·P⁻¹ với A = [4 1; 2 3]: lưới dựng trên vectơ riêng, luỹ thừa A^k, tách biến, đếm hướng riêng và hệ x' = Ax." %}

## Bài tập

**Bài tập 1.** Chéo hoá $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Trị riêng $3$, $-1$ với vectơ riêng $(1, 1)$, $(1, -1)$ (Bài tập 1, Bài 09-02). $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $D = \operatorname{diag}(3, -1)$, $P^{-1} = \tfrac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$.

</details>

**Bài tập 2.** Chéo hoá $\begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Tam giác, trị riêng $1$ và $2$ phân biệt. $\lambda = 1$: $(1, 0)$; $\lambda = 2$: $(1, 1)$. $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $D = \operatorname{diag}(1, 2)$.

</details>

**Bài tập 3.** Ma trận nào chéo hoá được? (a) $\begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}$; (b) $\begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}$; (c) $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 0 & 6 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

(a) Có, đã chéo. (b) Không: $\lambda = 3$ bội đại số $2$, bội hình học $1$. (c) Có: ba trị riêng phân biệt $1, 4, 6$.

</details>

**Bài tập 4.** Tìm ma trận $A$ có trị riêng $2$ với vectơ riêng $(1, 1)$ và trị riêng $-1$ với vectơ riêng $(1, 2)$.

<details>
<summary>Đáp án</summary>

$A = PDP^{-1}$ với $P = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$, $D = \operatorname{diag}(2, -1)$, $P^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}$. Tính được $A = \begin{bmatrix} 5 & -3 \\ 6 & -4 \end{bmatrix}$. Kiểm tra: $A(1,1) = (2, 2)$, $A(1,2) = (-1, -2)$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh: nếu $A$ chéo hoá được và mọi trị riêng bằng $\lambda$ thì $A = \lambda I$.

<details>
<summary>Đáp án</summary>

$D = \lambda I$, nên $A = P(\lambda I)P^{-1} = \lambda PP^{-1} = \lambda I$. Hệ quả: một ma trận có trị riêng duy nhất mà khác $\lambda I$ (như phép trượt) thì không chéo hoá được.

</details>

## Bài tập rèn luyện thêm: Chéo hóa ma trận (10 bài)

1. Tìm đa thức đặc trưng và trị riêng của $A = \begin{pmatrix} 5 & -2 \\ 2 & 1 \end{pmatrix}$.
2. Ma trận ở bài 1 có chéo hóa được không? Vì sao?
3. Chéo hóa $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và tính $A^{2025}$.
4. Chéo hóa $A = \begin{pmatrix} 2 & 0 & 0 \\ 1 & 3 & 0 \\ 0 & 1 & 4 \end{pmatrix}$.
5. Cho $A$ có 3 trị riêng phân biệt $1, -2, 3$. Tính $\det(A)$, $\text{tr}(A)$ và $\det(A + I)$.
6. Tìm $a$ để ma trận $\begin{pmatrix} 1 & a \\ 0 & 1 \end{pmatrix}$ chéo hóa được.
7. Nếu $A$ khả nghịch và $Av = \lambda v$ ($v \ne 0$), chứng minh $v$ cũng là vectơ riêng của $A^{-1}$ ứng với $\lambda^{-1}$.
8. Chứng minh $A$ và $A^T$ có cùng đa thức đặc trưng.
9. Nếu $P^2 = P$ (ma trận chiếu), các trị riêng có thể có của $P$ là những số nào?
10. Chéo hóa $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}$ và tìm $\sqrt{A}$ (ma trận $B$ thoả $B^2 = A$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $(\lambda - 3)^2 = 0 \implies \lambda = 3$ (bội đại số $2$).
2. Không, vì $\dim N(A - 3I) = 1 < 2$.
3. $A^{2025} = A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ (vì $A^2 = I$).
4. Ba trị riêng phân biệt $2, 3, 4$ nên chéo hóa được.
5. $\det(A) = -6$, $\text{tr}(A) = 2$, $\det(A + I) = (2)(-1)(4) = -8$.
6. Chỉ khi $a = 0$.
7. Nhân $A^{-1}$ vào $Av = \lambda v$.
8. $\det(\lambda I - A^T) = \det((\lambda I - A)^T) = \det(\lambda I - A)$.
9. $\lambda^2 = \lambda \implies \lambda \in \{0, 1\}$.
10. $B = P\,\text{diag}(1, \sqrt{2}, \sqrt{3})\,P^{-1}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $A = PDP^{-1}$: cột của $P$ là vectơ riêng, đường chéo của $D$ là trị riêng theo cùng thứ tự; kiểm tra bằng $AP = PD$.
- Chéo hoá được $\iff$ có $n$ vectơ riêng độc lập $\iff$ mọi bội hình học bằng bội đại số (và $p_A$ phân tích hoàn toàn).
- $n$ trị riêng phân biệt thì chắc chắn chéo hoá được.
- Chéo hoá là đổi sang cơ sở vectơ riêng, nơi $A$ tách thành $n$ phép co giãn độc lập.
</div>
