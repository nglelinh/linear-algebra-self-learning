---
layout: post
title: "Không gian riêng và bội của trị riêng"
chapter: '09'
order: 3
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Không gian riêng Null(A − λI); bội đại số và bội hình học, và vì sao bội hình học không vượt quá bội đại số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tìm cơ sở của không gian riêng $E_\lambda = \operatorname{Null}(A - \lambda I)$;
- phân biệt bội đại số và bội hình học của một trị riêng;
- dùng bất đẳng thức $1 \le$ bội hình học $\le$ bội đại số để dự đoán số vectơ riêng độc lập.

</div>

## Ví dụ mở đầu

Hai ma trận

$$
A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}
$$

có cùng đa thức đặc trưng $(\lambda - 2)^2$, cùng trị riêng kép $\lambda = 2$. Nhưng $A = 2I$ kéo giãn *mọi* vectơ gấp đôi: mọi hướng đều là hướng riêng. Còn $B$ là phép trượt kèm co giãn, chỉ giữ nguyên trục $x$: $B - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có không gian không một chiều. Cùng "số lần lặp" trong đa thức đặc trưng, nhưng số hướng riêng khác nhau. Bài này đặt tên cho hai đại lượng đó.

## Không gian riêng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian riêng).** Với trị riêng $\lambda$ của $A$, *không gian riêng* là

$$
E_\lambda = \operatorname{Null}(A - \lambda I) = \{v : Av = \lambda v\}.
$$

Nó gồm mọi vectơ riêng ứng với $\lambda$ cùng vectơ $0$, và là một không gian con.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Bội đại số, bội hình học).** Với trị riêng $\lambda$ của $A$:

- *bội đại số* là số lần $\lambda$ là nghiệm của đa thức đặc trưng (số mũ của $(\lambda - \lambda_0)$ khi phân tích $p_A$);
- *bội hình học* là $\dim E_\lambda$, số vectơ riêng độc lập tuyến tính tối đa ứng với $\lambda$.
</div>

Ở ví dụ mở đầu, $\lambda = 2$ có bội đại số $2$ trong cả hai ma trận; bội hình học là $2$ với $A$ và $1$ với $B$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với mọi trị riêng $\lambda$: $1 \le \text{bội hình học} \le \text{bội đại số}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bội hình học $\ge 1$ vì $\lambda$ có ít nhất một vectơ riêng. Gọi $g = \dim E_\lambda$ và chọn cơ sở $v_1, \dots, v_g$ của $E_\lambda$, bổ sung thành cơ sở của $\mathbb{R}^n$ và đặt các vectơ đó làm cột của $P$. Khi đó $P^{-1}AP = \begin{bmatrix} \lambda I_g & * \\ 0 & C \end{bmatrix}$, vì $g$ cột đầu được $A$ biến thành $\lambda v_i$. Ma trận đồng dạng có cùng đa thức đặc trưng, và đa thức này là $(\lambda_0 - \lambda)^g \det(C - \lambda I)$ (với $\lambda_0$ là trị riêng đang xét), nên $(\lambda - \lambda_0)^g$ chia hết $p_A$: bội đại số ít nhất là $g$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Ví dụ 2, Bài 09-02), $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$.

- $\lambda = 1$, bội đại số $2$. $A - I$ là ma trận toàn số $1$, hạng 1, nên $\dim E_1 = 3 - 1 = 2$. Cơ sở: $(1, -1, 0)$, $(1, 0, -1)$. Bội hình học $2$.
- $\lambda = 4$, bội đại số $1$, nên bội hình học cũng là $1$: $E_4 = \operatorname{span}\{(1, 1, 1)\}$.

Tổng các bội hình học là $3$: $A$ có ba vectơ riêng độc lập, đủ làm một cơ sở của $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $C = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ (tam giác trên): trị riêng $3$ (bội đại số $2$) và $5$ (bội đại số $1$). $C - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ có hạng 2, nên $\dim E_3 = 1$, $E_3 = \operatorname{span}\{e_1\}$. Tổng các bội hình học chỉ là $2 < 3$: $C$ không có đủ ba vectơ riêng độc lập.
</div>

Hai ví dụ cho thấy một tiêu chí sẽ dùng ở Bài 09-04: ma trận có cơ sở gồm các vectơ riêng khi và chỉ khi với mọi trị riêng, bội hình học bằng bội đại số (và đa thức đặc trưng phân tích hoàn toàn).

## Ứng dụng: trạng thái suy biến trong cơ học lượng tử

Trong cơ học lượng tử, các mức năng lượng của một hệ là trị riêng của một toán tử (ma trận) đối xứng, gọi là Hamiltonian, và các trạng thái là vectơ riêng. Một mức năng lượng có bội hình học lớn hơn 1 gọi là *suy biến*: nhiều trạng thái độc lập có cùng năng lượng, thường do đối xứng của hệ (như $A$ ở Ví dụ 1 có đối xứng hoán vị ba toạ độ). Khi đặt hệ vào từ trường, đối xứng bị phá vỡ và mức suy biến tách thành nhiều mức gần nhau (hiệu ứng Zeeman), quan sát được bằng phổ kế.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=shear" title="Minh hoạ: không gian riêng và bội của trị riêng" description="So sánh 2I (mọi vectơ đều riêng) với phép trượt (λ kép nhưng chỉ một hướng riêng)." height="660px" %}

## Bài tập

**Bài tập 1.** Tìm các trị riêng, bội đại số, bội hình học và cơ sở các không gian riêng của $\begin{bmatrix} 5 & 0 & 0 \\ 0 & 5 & 0 \\ 1 & 0 & 5 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Tam giác dưới, trị riêng duy nhất $5$ với bội đại số $3$. $A - 5I$ chỉ có phần tử khác $0$ ở vị trí $(3, 1)$, hạng 1, nên $\dim E_5 = 2$, cơ sở $e_2$, $e_3$.

</details>

**Bài tập 2.** Với giá trị nào của $a$ thì $\begin{bmatrix} 1 & a \\ 0 & 1 \end{bmatrix}$ có bội hình học của $\lambda = 1$ bằng $2$?

<details>
<summary>Đáp án</summary>

Cần $A - I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ có hạng $0$, tức $a = 0$.

</details>

**Bài tập 3.** Cho phép chiếu $P$ lên một mặt phẳng $W$ trong $\mathbb{R}^3$. Tìm các không gian riêng và các bội.

<details>
<summary>Đáp án</summary>

$E_1 = W$ (bội $2$) và $E_0 = W^\perp$ (bội $1$). Bội đại số bằng bội hình học vì tổng các bội hình học đã là $3$.

</details>

**Bài tập 4 (nâng cao).** Chứng minh: nếu $AB = BA$ và $v \in E_\lambda(A)$ thì $Bv \in E_\lambda(A)$. (Không gian riêng của $A$ bất biến dưới $B$.)

<details>
<summary>Đáp án</summary>

$A(Bv) = B(Av) = B(\lambda v) = \lambda (Bv)$. Kết quả này là bước then chốt để chéo hoá đồng thời các ma trận giao hoán.

</details>

**Bài tập 5.** Tìm các trị riêng, bội đại số, bội hình học và cơ sở của các không gian riêng đối với $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

- $\lambda = 2$: bội đại số $2$. $A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ có hạng $2$, nên bội hình học $3 - 2 = 1$, cơ sở $E_2 = \operatorname{span}\{(1, 0, 0)\}$.
- $\lambda = 3$: bội đại số $1$, bội hình học $1$, cơ sở $E_3 = \operatorname{span}\{(0, 0, 1)\}$.

</details>

**Bài tập 6.** Cho $A = \begin{bmatrix} 4 & 1 & 0 \\ 0 & 4 & 1 \\ 0 & 0 & 4 \end{bmatrix}$. Tìm bội đại số, bội hình học và một cơ sở của không gian riêng $E_4$.

<details markdown="1">
<summary>Đáp án</summary>

$p_A(\lambda) = (4 - \lambda)^3$, nên $\lambda = 4$ có bội đại số $3$. Ma trận $A - 4I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng $2$, nên bội hình học là $3 - 2 = 1$, và $E_4 = \operatorname{span}\{(1, 0, 0)\}$.

</details>

**Bài tập 7.** Với những giá trị nào của $a, b \in \mathbb{R}$ thì ma trận $A = \begin{bmatrix} 2 & a & b \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ có bội hình học của $\lambda = 2$ bằng $3$? Khi nào bội hình học bằng $2$?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A - 2I = \begin{bmatrix} 0 & a & b \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$, với bội hình học $\dim E_2 = 3 - \operatorname{rank}(A - 2I)$.
- $\dim E_2 = 3 \iff \operatorname{rank}(A - 2I) = 0 \iff a = b = 0$.
- $\dim E_2 = 2 \iff \operatorname{rank}(A - 2I) = 1 \iff (a, b) \ne (0, 0)$.

</details>

**Bài tập 8.** Giả sử một ma trận $3 \times 3$ có hai trị riêng: $\lambda_1 = 1$ với bội đại số $2$, và $\lambda_2 = 4$ với bội đại số $1$. Các cặp giá trị $(\dim E_1, \dim E_4)$ nào có thể xảy ra?

<details markdown="1">
<summary>Đáp án</summary>

Vì $1 \le \text{bội hình học} \le \text{bội đại số}$, ta luôn có $\dim E_4 = 1$, còn $\dim E_1 \in \{1, 2\}$. Vậy hai khả năng có thể xảy ra là $(1, 1)$ (thiếu vectơ riêng) hoặc $(2, 1)$ (đủ $3$ vectơ riêng độc lập).

</details>

**Bài tập 9.** Chứng minh $E_\lambda(A)$ luôn là một không gian con của $\mathbb{R}^n$. Ngoài ra, nếu $A$ khả nghịch và $\lambda$ là trị riêng của $A$, chứng minh $E_\lambda(A) = E_{\lambda^{-1}}(A^{-1})$.

<details markdown="1">
<summary>Đáp án</summary>

$E_\lambda(A) = \operatorname{Null}(A - \lambda I)$ là không gian nghiệm thuần nhất của một ma trận nên luôn là không gian con. Nếu $A$ khả nghịch thì $\lambda \ne 0$, và với mọi $v$:
$$Av = \lambda v \iff \lambda^{-1} v = A^{-1} v \iff v \in E_{\lambda^{-1}}(A^{-1}).$$

</details>

**Bài tập 10 (nâng cao).** Cho ma trận $A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$. Không khai triển $\det(A - \lambda I)$, hãy tìm tất cả trị riêng, bội đại số, bội hình học và cơ sở từng không gian riêng.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận có hạng $1$, nên $\dim E_0 = \dim \operatorname{Null}(A) = 3 - 1 = 2$, với cơ sở $\{(1, -1, 0), (1, 0, -1)\}$. Mặt khác $A(1, 1, 1) = 3(1, 1, 1)$, nên $\lambda = 3$ là trị riêng với $(1, 1, 1) \in E_3$. Vì tổng các bội hình học đã đạt $\ge 2 + 1 = 3$, không còn trị riêng nào khác; cả hai trị riêng đều có bội hình học bằng bội đại số ($2$ cho $\lambda = 0$, $1$ cho $\lambda = 3$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Không gian riêng $E_\lambda = \operatorname{Null}(A - \lambda I)$ gồm các vectơ riêng của $\lambda$ và vectơ $0$.
- Bội đại số: số lần nghiệm trong $p_A$; bội hình học: $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
- $1 \le$ bội hình học $\le$ bội đại số; cùng đa thức đặc trưng không có nghĩa là cùng số hướng riêng.
- Đủ $n$ vectơ riêng độc lập khi và chỉ khi mọi bội hình học bằng bội đại số.
</div>
