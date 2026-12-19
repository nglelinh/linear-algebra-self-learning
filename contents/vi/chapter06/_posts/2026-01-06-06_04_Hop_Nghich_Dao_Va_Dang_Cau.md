---
layout: post
title: "Hợp, nghịch đảo và đẳng cấu"
chapter: '06'
order: 4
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
- dùng đẳng cấu tọa độ để chuyển bài toán về $\mathbb{R}^n$.

</div>

## 1. Bài toán mở đầu

Quay mặt phẳng góc $\alpha$ rồi quay tiếp góc $\beta$ thì được phép quay góc $\alpha + \beta$. Viết bằng ma trận:

$$
R_\beta R_\alpha = \begin{bmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{bmatrix} \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix} = \begin{bmatrix} \cos(\alpha + \beta) & -\sin(\alpha + \beta) \\ \sin(\alpha + \beta) & \cos(\alpha + \beta) \end{bmatrix} .
$$

So sánh phần tử góc trên trái: $\cos(\alpha + \beta) = \cos\beta\cos\alpha - \sin\beta\sin\alpha$. Công thức cộng lượng giác hóa ra chỉ là phép nhân hai ma trận quay. Và quay góc $-\alpha$ thì hoàn tác phép quay góc $\alpha$: $R_{-\alpha} = R_\alpha^{-1}$.

**Câu hỏi:** Phép hợp và phép nghịch đảo các ánh xạ tuyến tính liên hệ như thế nào với tích và nghịch đảo ma trận, và khi nào hai không gian vector tuy khác hình thức ($P_3$, $M_{2 \times 2}$, $\mathbb{R}^4$) nhưng thực chất "giống hệt nhau" về mặt cấu trúc đại số?

## 2. Trực giác và Khám phá

Khi ghép hai ánh xạ tuyến tính $T : U \to V$ rồi $S : V \to W$, ta đi qua hai bước liên tiếp: $u \mapsto T(u) \mapsto S(T(u))$. Ở mức độ tọa độ, mỗi bước là một phép nhân ma trận, nên thực hiện liên tiếp hai bước chính là nhân hai ma trận với nhau (phép làm trước đặt bên phải). Vì vậy phép nhân ma trận có tính kết hợp tự nhiên: ghép ba ánh xạ không phụ thuộc vào việc nhóm hai bước đầu hay hai bước cuối.

Nếu một phép biến đổi $T$ có thể "hoàn tác" hoàn toàn mà không mất thông tin (như phép quay, phép lật), thì quá trình đi ngược lại $T^{-1}$ cũng là một ánh xạ tuyến tính và tương ứng với ma trận nghịch đảo $A^{-1}$. Ngược lại, nếu $\det A = 0$, một phần không gian bị ép về $0$ nên không thể khôi phục được. Hãy kéo thanh trượt $t$ trong minh hoạ dưới đây để quan sát ma trận nghịch đảo đưa lưới biến dạng trở về ban đầu:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=inverse" title="Minh hoạ: ánh xạ ngược" description="Kéo t để A⁻¹ đưa lưới về chỗ cũ; với det A = 0 thì không có ánh xạ ngược." height="660px" %}

### Video ngắn: Hợp, nghịch đảo và đẳng cấu

{% include reel.html src="la-0604-composition-inverse-isomorphism.mp4" caption="Hợp hai phép quay tương ứng phép nhân ma trận, lưới biến dạng tua ngược hoàn hảo bằng A⁻¹, phép chiếu mất thông tin khi det = 0 và đẳng cấu giữa P₃, M₂ₓ₂, ℝ⁴ cùng số chiều (3 phút 04 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hợp của hai ánh xạ).** Nếu $T : U \to V$ và $S : V \to W$ tuyến tính thì $S \circ T$ tuyến tính, và với các cơ sở $B, C, D$ của $U, V, W$:

$$
[S \circ T]_{D \leftarrow B} = [S]_{D \leftarrow C}\, [T]_{C \leftarrow B} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $S(T(au + bv)) = S(aT(u) + bT(v)) = aS(T(u)) + bS(T(v))$. Với mọi $u$, theo Định lý 2 Bài 06-02: $[S(T(u))]_D = [S]_{D \leftarrow C} [T(u)]_C = [S]_{D \leftarrow C} [T]_{C \leftarrow B} [u]_B$. Ma trận của $S \circ T$ được xác định duy nhất bởi đẳng thức này với mọi $[u]_B$.
</div>

Đây là lý do phép nhân ma trận được định nghĩa như ở Bài 03-01: nó mã hóa phép hợp ánh xạ. Tính kết hợp $(AB)C = A(BC)$ cũng là hiển nhiên khi nhìn bằng hợp ánh xạ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ánh xạ khả nghịch và đẳng cấu).** Ánh xạ tuyến tính $T : V \to W$ là *khả nghịch* nếu có ánh xạ $T^{-1} : W \to V$ với $T^{-1} \circ T = \operatorname{id}_V$ và $T \circ T^{-1} = \operatorname{id}_W$. Một ánh xạ tuyến tính khả nghịch gọi là một *đẳng cấu*. Nếu có đẳng cấu từ $V$ sang $W$, ta nói $V$ và $W$ *đẳng cấu*, viết $V \cong W$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.**

1. $T$ khả nghịch khi và chỉ khi $T$ là song ánh; khi đó $T^{-1}$ cũng tuyến tính.
2. Với $\dim V = \dim W = n$ và các cơ sở $B, C$: $T$ khả nghịch $\iff [T]_{C \leftarrow B}$ khả nghịch, và $[T^{-1}]_{B \leftarrow C} = ([T]_{C \leftarrow B})^{-1}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Song ánh thì có ánh xạ ngược (theo nghĩa tập hợp). Nó tuyến tính: với $w_1 = T(v_1)$, $w_2 = T(v_2)$, ta có $T(av_1 + bv_2) = aw_1 + bw_2$, nên $T^{-1}(aw_1 + bw_2) = av_1 + bv_2 = aT^{-1}(w_1) + bT^{-1}(w_2)$. (2) Nếu $T$ khả nghịch, theo Định lý 1, $[T^{-1}][T] = [\operatorname{id}_V]_{B \leftarrow B} = I$ và tương tự theo thứ tự kia. Ngược lại, nếu $A = [T]$ khả nghịch thì $\operatorname{Nul} A = \{0\}$, nên $\ker T = \{0\}$, $T$ đơn ánh, và theo Hệ quả 1 Bài 06-03 cũng toàn ánh.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Hai không gian vector hữu hạn chiều đẳng cấu khi và chỉ khi chúng có cùng số chiều. Đặc biệt, mọi không gian $n$ chiều đẳng cấu với $\mathbb{R}^n$ qua ánh xạ tọa độ $v \mapsto [v]_B$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $T : V \to W$ là đẳng cấu thì $\ker T = \{0\}$ và $\operatorname{im} T = W$, nên theo Định lý 2 Bài 06-03, $\dim V = 0 + \dim W$. Ngược lại, nếu $\dim V = \dim W = n$ với cơ sở $b_1, \dots, b_n$ và $c_1, \dots, c_n$, ánh xạ tuyến tính $T(b_i) = c_i$ (Định lý 2 Bài 06-01) có ma trận $I$ trong hai cơ sở này, nên khả nghịch.
</div>

Ý nghĩa: về mặt đại số tuyến tính, $P_3$, $M_{2 \times 2}$ và $\mathbb{R}^4$ là "cùng một không gian" với ba cách đặt tên khác nhau. Mọi câu hỏi về độc lập, span, cơ sở trên $P_3$ có thể giải bằng ma trận trong $\mathbb{R}^4$, như ta đã làm ở Bài 05-06 và 5.7.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $T(x, y) = (x + y,\ x - y)$, ma trận $A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\det A = -2 \ne 0$. Nghịch đảo $A^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, tức $T^{-1}(u, v) = \big(\tfrac{u + v}{2}, \tfrac{u - v}{2}\big)$. Kiểm tra: $T^{-1}(T(3, 1)) = T^{-1}(4, 2) = (3, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** $T : P_2 \to \mathbb{R}^3$, $T(p) = (p(0), p(1), p(2))$ là đẳng cấu (Bài tập 5, Bài 06-03). Ánh xạ ngược cho đa thức nội suy: $T^{-1}(a, b, c) = aL_0 + bL_1 + cL_2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (không khả nghịch).** Phép chiếu $P(x, y) = (x, 0)$ không khả nghịch: $\det = 0$, và về hình học, ta không thể biết một điểm trên trục $x$ đến từ điểm nào trên đường thẳng đứng đi qua nó. Hợp $P \circ P = P$: chiếu hai lần cũng như chiếu một lần.
</div>

## 5. Ứng dụng

Trong phần mềm chỉnh ảnh, các phép quay, lật, co giãn đều là đẳng cấu, nên có thể hoàn tác chính xác bằng ma trận nghịch đảo. Phép "làm phẳng" ảnh về một đường (phép chiếu) thì không: thông tin đã mất ở hạt nhân. Trong mật mã Hill (Bài 03-03, 4.3), khóa $K$ phải là một đẳng cấu trên $(\mathbb{Z}_{26})^n$ để người nhận giải mã được; khóa có $\det K$ không khả nghịch modulo 26 sẽ biến hai bản rõ khác nhau thành cùng một bản mã.

## 6. Bài tập và mở rộng

**Bậc 1 — Nhận biết & Tính toán trực tiếp**

1. Cho $T(x, y) = (x - 2y, 3x + y)$ và $S(x, y) = (2x, x - y)$. Tìm ma trận của $S \circ T$ và kiểm tra bằng cách tính trực tiếp $S(T(x, y))$.
2. Kiểm tra ánh xạ $T : \mathbb{R}^2 \to \mathbb{R}^2$ cho bởi $T(x, y) = (5x - 2y, -2x + y)$ có khả nghịch không và viết công thức $T^{-1}(u, v)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $[S \circ T] = \begin{bmatrix} 2 & 0 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 1 & -2 \\ 3 & 1 \end{bmatrix} = \begin{bmatrix} 2 & -4 \\ -2 & -3 \end{bmatrix}$. Trực tiếp: $S(x - 2y, 3x + y) = (2x - 4y, -2x - 3y)$.
2. $\det A = 5 - 4 = 1 \ne 0$, nên khả nghịch; $A^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$, vậy $T^{-1}(u, v) = (u + 2v, 2u + 5v)$.

</details>

**Bậc 2 — Hiểu bản chất & Giải thích**

3. Không gian các ma trận đối xứng cỡ $2 \times 2$ và không gian đa thức $P_2$ có đẳng cấu với nhau không? Giải thích vì sao, đồng thời chỉ ra một đẳng cấu tường minh nếu có.

<details markdown="1">
<summary>Đáp án</summary>

Có, vì cả hai đều có số chiều $3$. Một đẳng cấu tường minh là $T\begin{pmatrix} a & b \\ b & c \end{pmatrix} = a + bx + cx^2$.

</details>

**Bậc 3 — Vận dụng & Kết nối**

4. Cho $T : P_1 \to \mathbb{R}^2$ xác định bởi $T(p) = (p(0) + p(1),\; p(1) - p(0))$. Chứng minh $T$ là một đẳng cấu và tìm $T^{-1}(6, 2)$.

<details markdown="1">
<summary>Đáp án</summary>

Với $p(x) = a + bx$, $T(p) = (2a + b,\ b)$. Ma trận theo cơ sở $\{1, x\}$ và cơ sở chuẩn là $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ có $\det = 2 \ne 0$, nên $T$ là đẳng cấu. Giải $(2a + b, b) = (6, 2)$ cho $b = 2, a = 2$, tức $T^{-1}(6, 2) = 2 + 2x$.

</details>

**Bậc 4 — Chứng minh & Phân tích**

5. Cho $T : V \to W$ và $S : W \to U$ là hai đẳng cấu giữa các không gian vector. Chứng minh $S \circ T : V \to U$ cũng là một đẳng cấu và $(S \circ T)^{-1} = T^{-1} \circ S^{-1}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$S \circ T$ tuyến tính theo Định lý 1. Kiểm tra trực tiếp: $(T^{-1} \circ S^{-1}) \circ (S \circ T) = T^{-1} \circ (S^{-1} \circ S) \circ T = T^{-1} \circ \operatorname{id}_W \circ T = \operatorname{id}_V$, và tương tự $(S \circ T) \circ (T^{-1} \circ S^{-1}) = \operatorname{id}_U$.

</details>

**Bậc 5 — Thử thách & Mở rộng**

6. Trên không gian vô hạn chiều $P$ (tất cả các đa thức mọi bậc), xét toán tử dịch chuyển phải $R(p)(x) = x\,p(x)$ và toán tử chia $L(a_0 + a_1 x + \dots + a_n x^n) = a_1 + a_2 x + \dots + a_n x^{n-1}$. Kiểm tra $L \circ R = \operatorname{id}_P$ nhưng $R \circ L \ne \operatorname{id}_P$. Vì sao điều này không mâu thuẫn với Bài tập 5 bên dưới?

**Luyện tập thêm.**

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

**Bài tập 6 (cơ bản).** Cho $T(x, y) = (3x - 2y,\; 4x - 3y)$. Kiểm tra $T$ có khả nghịch không và tìm $T^{-1}(u, v)$ nếu có.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận $A = \begin{bmatrix} 3 & -2 \\ 4 & -3 \end{bmatrix}$ có $\det A = -9 + 8 = -1 \ne 0$, nên khả nghịch. $A^{-1} = -\begin{bmatrix} -3 & 2 \\ -4 & 3 \end{bmatrix} = \begin{bmatrix} 3 & -2 \\ 4 & -3 \end{bmatrix} = A$. Vậy $T^{-1}(u, v) = (3u - 2v,\ 4u - 3v)$ (chính là $T$).

</details>

**Bài tập 7 (cơ bản).** Cho $T(x, y) = (2x, x + y)$ và $S(x, y) = (x - y, 3y)$. Tính $(S \circ T)(x, y)$ và $(T \circ S)(x, y)$ để kiểm chứng phép hợp không giao hoán.

<details markdown="1">
<summary>Đáp án</summary>

$(S \circ T)(x, y) = S(2x, x + y) = (x - y,\ 3x + 3y)$. $(T \circ S)(x, y) = T(x - y, 3y) = (2x - 2y,\ x + 2y)$. Hai ánh xạ khác nhau.

</details>

**Bài tập 8 (vận dụng).** Ánh xạ $T : P_2 \to \mathbb{R}^3$ cho bởi $T(p) = (p(-1),\, p(0),\, p(1))$ có phải là đẳng cấu không? Nếu có, hãy tìm $T^{-1}(2, 1, 4)$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $T(p) = (0, 0, 0)$ thì đa thức bậc $\le 2$ có $3$ nghiệm phân biệt $-1, 0, 1$, suy ra $p = 0$. Vì $\dim P_2 = \dim \mathbb{R}^3 = 3$, đơn ánh suy ra đẳng cấu. Giải $p(x) = a + bx + cx^2$ với $p(0) = 1 \implies a = 1$; $a - b + c = 2$ và $a + b + c = 4$ cho $b = 1, c = 2$. Vậy $T^{-1}(2, 1, 4) = 1 + x + 2x^2$.

</details>

**Bài tập 9 (vận dụng).** Trong trình chỉnh sửa đồ hoạ có tính năng hoàn tác (undo), một đối tượng chịu phép trượt ngang $H(x, y) = (x + 2y, y)$ rồi co giãn $S(x, y) = (3x, \tfrac{1}{2}y)$. Tìm ma trận của thao tác hoàn tác $(S \circ H)^{-1}$ và kiểm tra nó bằng $H^{-1} S^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

$S H = \begin{bmatrix} 3 & 0 \\ 0 & 1/2 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 3 & 6 \\ 0 & 1/2 \end{bmatrix}$, nghịch đảo là $\begin{bmatrix} 1/3 & -4 \\ 0 & 2 \end{bmatrix}$. Kiểm tra: $H^{-1}S^{-1} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1/3 & 0 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 1/3 & -4 \\ 0 & 2 \end{bmatrix}$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh $M_{2 \times 3}$ đẳng cấu với $P_5$ bằng cách chỉ ra một đẳng cấu tường minh $T : M_{2 \times 3} \to P_5$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $T\left(\begin{bmatrix} a_0 & a_1 & a_2 \\ a_3 & a_4 & a_5 \end{bmatrix}\right) = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + a_4 x^4 + a_5 x^5$. Đây là ánh xạ tuyến tính song ánh (mỗi đa thức bậc $\le 5$ xác định duy nhất $6$ hệ số của ma trận), nên là đẳng cấu.

</details>

**Bài tập 11 (nâng cao).** Cho $T : V \to W$ là một đẳng cấu giữa hai không gian vector. Chứng minh $T$ biến mọi cơ sở $\{v_1, \dots, v_n\}$ của $V$ thành một cơ sở $\{T(v_1), \dots, T(v_n)\}$ của $W$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $\sum c_i T(v_i) = \mathbf{0}$ thì $T(\sum c_i v_i) = \mathbf{0}$; vì $T$ đơn ánh nên $\sum c_i v_i = \mathbf{0}$, suy ra mọi $c_i = 0$ (độc lập tuyến tính). Với mọi $w \in W$, vì $T$ toàn ánh nên có $v = \sum d_i v_i \in V$ sao cho $T(v) = w$, tức $w = \sum d_i T(v_i)$ (tập sinh). Vậy ảnh là cơ sở của $W$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận của $S \circ T$ là $[S][T]$; phép nhân ma trận mã hóa phép hợp ánh xạ.
- $T$ khả nghịch $\iff$ song ánh $\iff$ (khi cùng số chiều) ma trận khả nghịch; $[T^{-1}] = [T]^{-1}$.
- $V \cong W \iff \dim V = \dim W$; mọi không gian $n$ chiều đẳng cấu với $\mathbb{R}^n$ qua tọa độ.
</div>
