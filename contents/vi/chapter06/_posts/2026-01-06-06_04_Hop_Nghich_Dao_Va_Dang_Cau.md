---
layout: post
title: "Hợp, nghịch đảo và đẳng cấu"
chapter: '06'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Hợp hai ánh xạ ứng với tích ma trận, ánh xạ khả nghịch ứng với ma trận khả nghịch, và hai không gian đẳng cấu khi và chỉ khi cùng số chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính ma trận của hợp hai ánh xạ tuyến tính bằng tích ma trận;
- kiểm tra một ánh xạ tuyến tính có khả nghịch và tìm ánh xạ ngược;
- định nghĩa đẳng cấu và chứng minh hai không gian hữu hạn chiều đẳng cấu khi và chỉ khi cùng số chiều;
- dùng đẳng cấu toạ độ để chuyển bài toán về $\mathbb{R}^n$.

</div>

## Ví dụ mở đầu

Quay mặt phẳng góc $\alpha$ rồi quay tiếp góc $\beta$ thì được phép quay góc $\alpha + \beta$. Viết bằng ma trận:

$$
R_\beta R_\alpha = \begin{bmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{bmatrix} \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix} = \begin{bmatrix} \cos(\alpha + \beta) & -\sin(\alpha + \beta) \\ \sin(\alpha + \beta) & \cos(\alpha + \beta) \end{bmatrix} .
$$

So sánh phần tử góc trên trái: $\cos(\alpha + \beta) = \cos\beta\cos\alpha - \sin\beta\sin\alpha$. Công thức cộng lượng giác hoá ra chỉ là phép nhân hai ma trận quay. Và quay góc $-\alpha$ thì hoàn tác phép quay góc $\alpha$: $R_{-\alpha} = R_\alpha^{-1}$.

## Hợp của hai ánh xạ

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $T : U \to V$ và $S : V \to W$ tuyến tính thì $S \circ T$ tuyến tính, và với các cơ sở $B, C, D$ của $U, V, W$:

$$
[S \circ T]_{D \leftarrow B} = [S]_{D \leftarrow C}\, [T]_{C \leftarrow B} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $S(T(au + bv)) = S(aT(u) + bT(v)) = aS(T(u)) + bS(T(v))$. Với mọi $u$, theo Định lý 2 Bài 6.2: $[S(T(u))]_D = [S]_{D \leftarrow C} [T(u)]_C = [S]_{D \leftarrow C} [T]_{C \leftarrow B} [u]_B$. Ma trận của $S \circ T$ được xác định duy nhất bởi đẳng thức này với mọi $[u]_B$.
</div>

Đây là lý do phép nhân ma trận được định nghĩa như ở Bài 3.1: nó mã hoá phép hợp ánh xạ. Tính kết hợp $(AB)C = A(BC)$ cũng là hiển nhiên khi nhìn bằng hợp ánh xạ.

## Ánh xạ khả nghịch và đẳng cấu

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Ánh xạ tuyến tính $T : V \to W$ là *khả nghịch* nếu có ánh xạ $T^{-1} : W \to V$ với $T^{-1} \circ T = \operatorname{id}_V$ và $T \circ T^{-1} = \operatorname{id}_W$. Một ánh xạ tuyến tính khả nghịch gọi là một *đẳng cấu*. Nếu có đẳng cấu từ $V$ sang $W$, ta nói $V$ và $W$ *đẳng cấu*, viết $V \cong W$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.**

1. $T$ khả nghịch khi và chỉ khi $T$ là song ánh; khi đó $T^{-1}$ cũng tuyến tính.
2. Với $\dim V = \dim W = n$ và các cơ sở $B, C$: $T$ khả nghịch $\iff [T]_{C \leftarrow B}$ khả nghịch, và $[T^{-1}]_{B \leftarrow C} = ([T]_{C \leftarrow B})^{-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Song ánh thì có ánh xạ ngược (theo nghĩa tập hợp). Nó tuyến tính: với $w_1 = T(v_1)$, $w_2 = T(v_2)$, ta có $T(av_1 + bv_2) = aw_1 + bw_2$, nên $T^{-1}(aw_1 + bw_2) = av_1 + bv_2 = aT^{-1}(w_1) + bT^{-1}(w_2)$. (2) Nếu $T$ khả nghịch, theo Định lý 1, $[T^{-1}][T] = [\operatorname{id}_V]_{B \leftarrow B} = I$ và tương tự theo thứ tự kia. Ngược lại, nếu $A = [T]$ khả nghịch thì $\operatorname{Nul} A = \{0\}$, nên $\ker T = \{0\}$, $T$ đơn ánh, và theo Hệ quả 1 Bài 6.3 cũng toàn ánh.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Hai không gian vectơ hữu hạn chiều đẳng cấu khi và chỉ khi chúng có cùng số chiều. Đặc biệt, mọi không gian $n$ chiều đẳng cấu với $\mathbb{R}^n$ qua ánh xạ toạ độ $v \mapsto [v]_B$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $T : V \to W$ là đẳng cấu thì $\ker T = \{0\}$ và $\operatorname{im} T = W$, nên theo Định lý 2 Bài 6.3, $\dim V = 0 + \dim W$. Ngược lại, nếu $\dim V = \dim W = n$ với cơ sở $b_1, \dots, b_n$ và $c_1, \dots, c_n$, ánh xạ tuyến tính $T(b_i) = c_i$ (Định lý 2 Bài 6.1) có ma trận $I$ trong hai cơ sở này, nên khả nghịch.
</div>

Ý nghĩa: về mặt đại số tuyến tính, $P_3$, $M_{2 \times 2}$ và $\mathbb{R}^4$ là "cùng một không gian" với ba cách đặt tên khác nhau. Mọi câu hỏi về độc lập, span, cơ sở trên $P_3$ có thể giải bằng ma trận trong $\mathbb{R}^4$, như ta đã làm ở Bài 5.6 và 5.7.

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $T(x, y) = (x + y,\ x - y)$, ma trận $A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\det A = -2 \ne 0$. Nghịch đảo $A^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, tức $T^{-1}(u, v) = \big(\tfrac{u + v}{2}, \tfrac{u - v}{2}\big)$. Kiểm tra: $T^{-1}(T(3, 1)) = T^{-1}(4, 2) = (3, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $T : P_2 \to \mathbb{R}^3$, $T(p) = (p(0), p(1), p(2))$ là đẳng cấu (Bài tập 5, Bài 6.3). Ánh xạ ngược cho đa thức nội suy: $T^{-1}(a, b, c) = aL_0 + bL_1 + cL_2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (không khả nghịch).** Phép chiếu $P(x, y) = (x, 0)$ không khả nghịch: $\det = 0$, và về hình học, ta không thể biết một điểm trên trục $x$ đến từ điểm nào trên đường thẳng đứng đi qua nó. Hợp $P \circ P = P$: chiếu hai lần cũng như chiếu một lần.
</div>

## Ứng dụng: thao tác hoàn tác (undo) và mã hoá

Trong phần mềm chỉnh ảnh, các phép quay, lật, co giãn đều là đẳng cấu, nên có thể hoàn tác chính xác bằng ma trận nghịch đảo. Phép "làm phẳng" ảnh về một đường (phép chiếu) thì không: thông tin đã mất ở hạt nhân. Trong mật mã Hill (Bài 3.3, 4.3), khoá $K$ phải là một đẳng cấu trên $(\mathbb{Z}_{26})^n$ để người nhận giải mã được; khoá có $\det K$ không khả nghịch modulo 26 sẽ biến hai bản rõ khác nhau thành cùng một bản mã.

## Minh hoạ

<!-- TODO(Minh hoạ): PLAN.md không giao Minh hoạ riêng cho bài 4; có thể dùng matrix_transformations.html (bài 2) để áp dụng một ma trận rồi ma trận nghịch đảo của nó; kiểm tra không gọi polyfill.io. -->

Phần Minh hoạ cho bài này đang được chuẩn bị.

## Bài tập

**Bài tập 1 (cơ bản).** Cho $T(x, y) = (2x + y,\ x + y)$. Tìm $T^{-1}$.

<details>
<summary>Đáp án</summary>

$\det = 1$, $A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$: $T^{-1}(u, v) = (u - v,\ -u + 2v)$.

</details>

**Bài tập 2 (cơ bản).** Dùng $R_\alpha R_\alpha = R_{2\alpha}$ để suy ra công thức $\sin 2\alpha$ và $\cos 2\alpha$.

<details>
<summary>Đáp án</summary>

Bình phương ma trận quay: $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha$, $\sin 2\alpha = 2\sin\alpha\cos\alpha$.

</details>

**Bài tập 3 (vận dụng).** Các không gian nào đẳng cấu với nhau: $\mathbb{R}^6$, $P_5$, $M_{2 \times 3}$, các ma trận đối xứng $3 \times 3$, $P_6$?

<details>
<summary>Đáp án</summary>

Bốn không gian đầu đều có chiều 6, nên đẳng cấu với nhau. $P_6$ có chiều 7.

</details>

**Bài tập 4 (vận dụng).** Cho $T : P_2 \to P_2$, $T(p) = p + p'$. Chứng minh $T$ là đẳng cấu và tìm $T^{-1}(x^2)$.

<details>
<summary>Đáp án</summary>

Ma trận theo $\{1, x, x^2\}$: $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$, tam giác với đường chéo 1, khả nghịch. Giải $p + p' = x^2$: $p = x^2 - 2x + 2$.

</details>

**Bài tập 5 (nâng cao).** Cho $S, T$ là toán tử trên $V$ hữu hạn chiều với $S \circ T = \operatorname{id}$. Chứng minh $T \circ S = \operatorname{id}$. Điều này có đúng trên $F(\mathbb{R})$ hay không gian các đa thức (mọi bậc) không?

<details>
<summary>Đáp án</summary>

$S \circ T = \operatorname{id}$ cho $T$ đơn ánh, nên (cùng số chiều) $T$ là đẳng cấu, và $S = T^{-1}$. Trên không gian vô hạn chiều thì sai: với mọi đa thức, $D \circ J = \operatorname{id}$ với $J(p) = \int_0^x p$, nhưng $J \circ D \ne \operatorname{id}$ vì $J(D(1)) = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận của $S \circ T$ là $[S][T]$; phép nhân ma trận mã hoá phép hợp ánh xạ.
- $T$ khả nghịch $\iff$ song ánh $\iff$ (khi cùng số chiều) ma trận khả nghịch; $[T^{-1}] = [T]^{-1}$.
- $V \cong W \iff \dim V = \dim W$; mọi không gian $n$ chiều đẳng cấu với $\mathbb{R}^n$ qua toạ độ.
</div>
