---
layout: post
title: "Tọa độ và đổi cơ sở"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Toạ độ của một vector trong một cơ sở, ma trận chuyển cơ sở và công thức đổi toạ độ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính tọa độ $[v]_B$ của một vector trong cơ sở $B$;
- lập ma trận chuyển cơ sở $P_{C \leftarrow B}$ và dùng nó để đổi tọa độ;
- giải thích vì sao $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$;
- áp dụng tọa độ cho không gian đa thức và bài toán chuyển hệ quy chiếu.

</div>

## 1. Bài toán mở đầu

Xét điểm $v = (5, 1)$ trên mặt phẳng. Trong lưới chuẩn $\{e_1, e_2\}$, ta đi $5$ bước theo $e_1$ và $1$ bước theo $e_2$. Giờ vẽ một lưới mới tạo bởi hai vector $b_1 = (1, 1)$ và $b_2 = (1, -1)$ (xoay $45^\circ$ và giãn ra). Để tới đúng điểm $v$ trên lưới mới, ta giải $c_1 (1, 1) + c_2 (1, -1) = (5, 1)$: hệ $c_1 + c_2 = 5$, $c_1 - c_2 = 1$ cho $c_1 = 3$, $c_2 = 2$. Điểm $v$ hoàn toàn đứng yên; chỉ có "địa chỉ" của nó thay đổi từ $(5, 1)$ sang $(3, 2)$.

**Câu hỏi:** Làm thế nào biểu diễn phép chuyển đổi giữa hai hệ tọa độ bất kỳ $B$ và $C$ của một không gian $n$ chiều $V$ bằng một phép nhân ma trận duy nhất, và phép ánh xạ $v \mapsto [v]_B$ có giúp đưa mọi không gian $n$ chiều trừu tượng về $\mathbb{R}^n$ hay không?

## 2. Trực giác và Khám phá

Khi chọn một cơ sở có thứ tự $B = \{b_1, \dots, b_n\}$ cho $V$, mỗi vector $v \in V$ chỉ có duy nhất một bộ hệ số $(c_1, \dots, c_n) \in \mathbb{R}^n$ sao cho $v = c_1 b_1 + \dots + c_n b_n$. Bộ hệ số đó — gọi là **tọa độ** $[v]_B$ — biến mọi bài toán cộng, nhân số hay kiểm tra độc lập tuyến tính trong $V$ (dù $V$ là không gian đa thức hay ma trận) thành bài toán tương ứng trên các cột số trong $\mathbb{R}^n$.

Khi đổi từ cơ sở $B$ sang cơ sở $C$, ta chỉ cần biết mỗi vector cơ sở cũ $b_j$ có tọa độ $[b_j]_C$ là gì trong cơ sở mới. Nhờ tính tuyến tính, tọa độ mới $[v]_C$ của mọi vector $v$ đơn giản là tổ hợp tuyến tính của các cột $[b_j]_C$ với trọng số $[v]_B$ — tức phép nhân ma trận $[v]_C = P_{C \leftarrow B} [v]_B$.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords" title="Minh hoạ: tọa độ và đổi cơ sở trong ℝ²" description="Kéo b₁ = a, b₂ = b và điểm w; đọc tọa độ chính tắc và tọa độ theo cơ sở mới." height="640px" %}

### Video ngắn: Một điểm, hai bộ tọa độ

{% include reel.html src="change-of-basis.mp4" caption="Điểm x đứng yên; theo e₁, e₂ nó là (3; 3), theo b₁, b₂ nó là (2; 1). Kéo vector cơ sở thì tọa độ đổi theo, còn x = B [x]_B và [x]_B = B⁻¹ x. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tọa độ).** Cho $B = \{b_1, \dots, b_n\}$ là một cơ sở có thứ tự của $V$. Với $v = c_1 b_1 + \dots + c_n b_n$ (biểu diễn duy nhất theo Bài 05-03), vector

$$
[v]_B = (c_1, \dots, c_n) \in \mathbb{R}^n
$$

gọi là *vector tọa độ* của $v$ trong cơ sở $B$.
</div>

Trong $\mathbb{R}^n$, gọi $B$ cũng là ma trận có các cột $b_1, \dots, b_n$. Khi đó $v = B[v]_B$, nên $[v]_B = B^{-1} v$. Ma trận $B$ khả nghịch vì các cột của nó lập thành một cơ sở.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bảo toàn cấu trúc tuyến tính).** Ánh xạ $v \mapsto [v]_B$ bảo toàn các phép toán vector:

$$
[u + v]_B = [u]_B + [v]_B, \qquad [cv]_B = c[v]_B.
$$

Họ $v_1, \dots, v_k$ độc lập tuyến tính trong $V$ khi và chỉ khi $[v_1]_B, \dots, [v_k]_B$ độc lập tuyến tính trong $\mathbb{R}^n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $u = \sum a_i b_i$ và $v = \sum c_i b_i$ thì $u + v = \sum (a_i + c_i) b_i$ và $cv = \sum (c c_i) b_i$; theo tính duy nhất của biểu diễn, đó chính là $[u + v]_B$ và $[cv]_B$. Từ đó $\sum x_j v_j = 0 \iff \sum x_j [v_j]_B = [0]_B = 0$, nên hai họ có cùng các quan hệ tuyến tính.
</div>

Định lý 1 cho phép chuyển mọi câu hỏi về không gian $n$ chiều bất kỳ (đa thức, ma trận) về $\mathbb{R}^n$ và dùng khử Gauss.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ma trận chuyển cơ sở).** Cho hai cơ sở $B = \{b_1, \dots, b_n\}$ và $C$ của $V$. Đặt

$$
P_{C \leftarrow B} = \big[\, [b_1]_C \ \ [b_2]_C \ \ \cdots \ \ [b_n]_C \,\big] .
$$

Khi đó $[v]_C = P_{C \leftarrow B}\, [v]_B$ với mọi $v \in V$. Ma trận $P_{C \leftarrow B}$ khả nghịch và $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $[v]_B = (c_1, \dots, c_n)$ thì $v = \sum c_i b_i$, nên theo Định lý 1, $[v]_C = \sum c_i [b_i]_C = P_{C \leftarrow B} [v]_B$. Áp dụng công thức này hai lần liên tiếp: $[v]_B = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$ với mọi $v \in V$. Vì $[v]_B$ chạy khắp $\mathbb{R}^n$, ta có $P_{B \leftarrow C} P_{C \leftarrow B} = I_n$ (và tương tự theo chiều ngược lại).
</div>

Trong $\mathbb{R}^n$: $v = B[v]_B = C[v]_C$, nên $P_{C \leftarrow B} = C^{-1} B$. Quy tắc dễ nhớ: các cột của $P_{C \leftarrow B}$ là *vector cơ sở cũ $B$ viết theo cơ sở mới $C$*.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đổi cơ sở trong $\mathbb{R}^2$).** Cho $B = \{(1, 1), (1, -1)\}$ và $C = \{(1, 0), (1, 1)\}$. Viết các vector của $B$ theo $C$: $(1, 1) = 0 \cdot (1, 0) + 1 \cdot (1, 1)$ và $(1, -1) = 2(1, 0) - 1(1, 1)$. Vậy

$$
P_{C \leftarrow B} = \begin{bmatrix} 0 & 2 \\ 1 & -1 \end{bmatrix} .
$$

Với $v = (5, 1)$, ta biết $[v]_B = (3, 2)$ nên $[v]_C = (0 \cdot 3 + 2 \cdot 2,\ 3 - 2) = (4, 1)$. Kiểm tra: $4(1, 0) + 1(1, 1) = (5, 1)$. Chiều ngược lại: $P_{B \leftarrow C} = \begin{bmatrix} 1/2 & 1 \\ 1/2 & 0 \end{bmatrix}$, nhân với $(4, 1)$ cho lại $(3, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cơ sở trực chuẩn).** Hai vector $u_1 = \tfrac{1}{\sqrt2}(1, 1)$, $u_2 = \tfrac{1}{\sqrt2}(-1, 1)$ lập thành cơ sở chuẩn xoay $45^\circ$. Ma trận $Q = [u_1\ u_2]$ có $Q^{-1} = Q^T$ (Bài 04-05, Ví dụ 2), nên $[v]_U = Q^T v = (u_1 \cdot v, u_2 \cdot v)$: tọa độ lúc này chỉ là các tích vô hướng. Với $v = (2, 0)$ ta được $[v]_U = (\sqrt2, -\sqrt2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tọa độ trong không gian đa thức).** Trong $P_2$, tìm tọa độ của $p(x) = 3 + 2x + x^2$ theo cơ sở $\{1,\ x - 1,\ (x - 1)^2\}$. Khai triển Taylor tại $x = 1$: $p(1) = 6$, $p'(1) = 4$, $p''(1)/2 = 1$, nên $p = 6 + 4(x - 1) + (x - 1)^2$ và tọa độ là $(6, 4, 1)$. Kiểm tra: $6 + 4x - 4 + x^2 - 2x + 1 = 3 + 2x + x^2$.
</div>

## 5. Ứng dụng

Trong kỹ thuật robot và đồ hoạ máy tính, phép đổi cơ sở xuất hiện liên tục:

- **Cánh tay robot:** Mỗi khớp của robot mang một hệ tọa độ riêng. Camera phát hiện vật thể ở tọa độ $[v]_{\text{camera}}$; để điều khiển tay gắp, bộ điều khiển phải nhân với ma trận chuyển cơ sở (kèm một phép tịnh tiến) để đổi sang $[v]_{\text{đế}}$.
- **Đồ hoạ 3D và xử lý ảnh:** Trong đồ hoạ 3D, mỗi vật có "tọa độ địa phương"; các ma trận `model` và `view` chuyển chúng lần lượt sang tọa độ thế giới và tọa độ camera. Trong nén ảnh JPEG, chuyển đổi không gian màu từ RGB sang YCbCr (độ sáng và hai thành phần màu) thực chất là một phép đổi cơ sở trong $\mathbb{R}^3$, giúp tách riêng thông tin màu mà mắt người ít nhạy cảm để nén mạnh hơn.

## 6. Bài tập và mở rộng

### Hệ thống bài tập 5 tầng

**Tầng 1 — Nhận diện & Kiểm tra nhanh.** Nếu $E$ là cơ sở chính tắc của $\mathbb{R}^n$ và $B = \{b_1, \dots, b_n\}$ là một cơ sở khác, các cột của ma trận chuyển $P_{E \leftarrow B}$ là gì?

<details markdown="1">
<summary>Đáp án</summary>

Vì tọa độ của mỗi vector $b_j$ trong cơ sở chính tắc $E$ chính là bản thân vector cột $b_j$, nên các cột của $P_{E \leftarrow B}$ chính là $b_1, \dots, b_n$ (tức $P_{E \leftarrow B} = B$).

</details>

**Tầng 2 — Tính toán & Kỹ thuật cơ bản.** Trong $\mathbb{R}^2$, cho $B = \{(1, 2), (2, 3)\}$ và $C = \{(1, 0), (1, 1)\}$. Tìm ma trận chuyển cơ sở $P_{C \leftarrow B}$ và tính $[v]_C$ biết $[v]_B = (2, -1)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Viết $B$ theo $C$:
- $(1, 2) = -1(1, 0) + 2(1, 1) \implies [(1, 2)]_C = (-1, 2)$.
- $(2, 3) = -1(1, 0) + 3(1, 1) \implies [(2, 3)]_C = (-1, 3)$.
Vậy $P_{C \leftarrow B} = \begin{bmatrix} -1 & -1 \\ 2 & 3 \end{bmatrix}$. Khi $[v]_B = (2, -1)$, ta có $[v]_C = P_{C \leftarrow B} \begin{bmatrix} 2 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix}$.

</details>

**Tầng 3 — Phân tích & Liên kết khái niệm.** Trong $P_2$, xét ba đa thức $p_1(x) = 1 + x$, $p_2(x) = x + x^2$, $p_3(x) = 1 + 2x + x^2$. Dùng Định lý 1 để chuyển bài toán về $\mathbb{R}^3$ và kiểm tra xem $\{p_1, p_2, p_3\}$ có lập thành một cơ sở của $P_2$ hay không.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Trong cơ sở chuẩn $E = \{1, x, x^2\}$ của $P_2$, ba đa thức có vector tọa độ lần lượt là $[p_1]_E = (1, 1, 0)$, $[p_2]_E = (0, 1, 1)$, $[p_3]_E = (1, 2, 1)$. Nhận thấy $[p_1]_E + [p_2]_E = (1, 2, 1) = [p_3]_E$, nên ba vector tọa độ phụ thuộc tuyến tính trong $\mathbb{R}^3$. Theo Định lý 1, $\{p_1, p_2, p_3\}$ phụ thuộc tuyến tính trong $P_2$ và không phải là cơ sở.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Cho $B$ là một cơ sở của không gian vector $n$ chiều $V$, và $W$ là một không gian con của $V$. Chứng minh rằng ảnh của $W$ qua ánh xạ tọa độ, tức $[W]_B = \{[w]_B : w \in W\}$, là một không gian con của $\mathbb{R}^n$ có cùng số chiều với $W$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Do $[0]_B = 0 \in [W]_B$ và theo Định lý 1, $a[u]_B + b[v]_B = [au + bv]_B \in [W]_B$ với mọi $u, v \in W$, nên $[W]_B$ là không gian con của $\mathbb{R}^n$. Hơn nữa, nếu $\{w_1, \dots, w_k\}$ là một cơ sở của $W$ thì theo Định lý 1, $\{[w_1]_B, \dots, [w_k]_B\}$ độc lập tuyến tính trong $\mathbb{R}^n$ và sinh ra $[W]_B$ (vì mọi $w = \sum c_i w_i$ có $[w]_B = \sum c_i [w_i]_B$). Do đó $\dim [W]_B = k = \dim W$.

</details>

**Tầng 5 — Khám phá & Mở rộng (Tự nghiên cứu).** Trong $\mathbb{R}^3$, xét phép biến đổi tuyến tính $T$ quay mọi vector quanh trục $z$ một góc $\theta$. Nếu ta đổi từ cơ sở chính tắc $E$ sang một cơ sở trực chuẩn mới $B = \{b_1, b_2, b_3\}$ trong đó $b_1, b_2$ nằm trên mặt phẳng $xy$ và $b_3 = e_3$, ma trận biểu diễn của $T$ thay đổi như thế nào theo công thức $P_{B \leftarrow E} A P_{E \leftarrow B}$? Điều gì xảy ra nếu $b_3$ không còn trùng $e_3$?

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tìm $[v]_B$ với $v = (7, 4)$, $B = \{(2, 1), (1, 1)\}$.

<details>
<summary>Đáp án</summary>

$2c_1 + c_2 = 7$, $c_1 + c_2 = 4$: $(3, 1)$.

</details>

**Bài tập 2 (cơ bản).** Biết $[v]_B = (2, -1)$ với $B$ ở Bài tập 1. Tìm $v$.

<details>
<summary>Đáp án</summary>

$2(2, 1) - (1, 1) = (3, 1)$.

</details>

**Bài tập 3 (vận dụng).** Với $B$ ở Bài tập 1 và $C = \{(1, 0), (1, 1)\}$, tính $P_{C \leftarrow B}$ và kiểm tra trên $v = (7, 4)$.

<details>
<summary>Đáp án</summary>

$(2, 1) = 1(1, 0) + 1(1, 1)$, $(1, 1) = 0(1, 0) + 1(1, 1)$, nên $P_{C \leftarrow B} = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$. $[v]_C = (3, 4)$, và $3(1, 0) + 4(1, 1) = (7, 4)$.

</details>

**Bài tập 4 (vận dụng).** Trong $P_2$, viết ma trận chuyển từ cơ sở $B = \{1, x - 1, (x - 1)^2\}$ sang cơ sở chuẩn $E = \{1, x, x^2\}$, và dùng nó kiểm tra Ví dụ 3.

<details>
<summary>Đáp án</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix}$. Nhân với $(6, 4, 1)$ được $(3, 2, 1)$.

</details>

**Bài tập 5 (nâng cao).** Cho ba cơ sở $B, C, D$. Chứng minh $P_{D \leftarrow B} = P_{D \leftarrow C}\, P_{C \leftarrow B}$.

<details>
<summary>Đáp án</summary>

$P_{D \leftarrow C} P_{C \leftarrow B} [v]_B = P_{D \leftarrow C} [v]_C = [v]_D$ với mọi $v$, và ma trận được xác định bởi tác động lên mọi vector của $\mathbb{R}^n$.

</details>

**Bài tập 6 (cơ bản).** Trong $\mathbb{R}^2$, cho cơ sở $B = \{(1, 2), (3, 5)\}$. Tìm tọa độ $[v]_B$ của vector $v = (4, 7)$.

<details markdown="1">
<summary>Đáp án</summary>

Giải $c_1(1, 2) + c_2(3, 5) = (4, 7)$: từ $c_1 + 3c_2 = 4$ và $2c_1 + 5c_2 = 7$, suy ra $c_2 = 1$, $c_1 = 1$. Vậy $[v]_B = (1, 1)$.

</details>

**Bài tập 7 (cơ bản).** Cho cơ sở $B = \{(1, 0, 1), (0, 1, 1), (1, 1, 0)\}$ của $\mathbb{R}^3$. Viết $P_{E \leftarrow B}$ và $P_{B \leftarrow E}$ (với $E$ là cơ sở chính tắc), rồi tính $[(2, 4, 2)]_B$.

<details markdown="1">
<summary>Đáp án</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, nghịch đảo là $P_{B \leftarrow E} = \frac{1}{2}\begin{bmatrix} 1 & -1 & 1 \\ -1 & 1 & 1 \\ 1 & 1 & -1 \end{bmatrix}$. Nhân với $(2, 4, 2)$ được $[(2, 4, 2)]_B = (0, 2, 2)$ (kiểm tra: $2(0,1,1) + 2(1,1,0) = (2,4,2)$).

</details>

**Bài tập 8 (vận dụng).** Trong $P_2$, cho $B = \{1, 1 + t, 1 + t + t^2\}$ và $C = \{1, t, t^2\}$. Tìm $P_{C \leftarrow B}$, $P_{B \leftarrow C}$ và tọa độ $[3 - t + 2t^2]_B$.

<details markdown="1">
<summary>Đáp án</summary>

$P_{C \leftarrow B} = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$, nên $P_{B \leftarrow C} = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Với $[p]_C = (3, -1, 2)$, ta có $[p]_B = P_{B \leftarrow C}[p]_C = (4, -3, 2)$. Kiểm tra: $4(1) - 3(1 + t) + 2(1 + t + t^2) = 3 - t + 2t^2$.

</details>

**Bài tập 9 (vận dụng).** Một robot di chuyển trên mặt phẳng có hệ trục gắn trên thân gồm vector tiến $b_1 = (\tfrac{3}{5}, \tfrac{4}{5})$ và vector sang trái $b_2 = (-\tfrac{4}{5}, \tfrac{3}{5})$. Một vật cản ở tọa độ thế giới $p = (5, 5)$. Tìm tọa độ $[p]_B$ để biết vật cản ở phía trước bao nhiêu và lệch trái bao nhiêu theo cách nhìn robot.

<details markdown="1">
<summary>Đáp án</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{bmatrix}$ là ma trận trực giao nên $P_{B \leftarrow E} = P_{E \leftarrow B}^T = \begin{bmatrix} 3/5 & 4/5 \\ -4/5 & 3/5 \end{bmatrix}$. Do đó $[p]_B = (7, -1)$: vật cản cách $7$ đơn vị về phía trước và $1$ đơn vị về bên phải.

</details>

**Bài tập 10 (vận dụng).** Biết ma trận chuyển cơ sở giữa hai cơ sở $B = \{b_1, b_2\}$ và $C = \{c_1, c_2\}$ là $P_{C \leftarrow B} = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix}$. Hãy biểu diễn $b_1, b_2$ theo $c_1, c_2$, và tìm $[v]_B$ khi biết $[v]_C = (1, 5)$.

<details markdown="1">
<summary>Đáp án</summary>

Các cột của $P_{C \leftarrow B}$ là $[b_1]_C$ và $[b_2]_C$, nên $b_1 = 2c_1 - c_2$ và $b_2 = c_1 + 3c_2$. Đảo ma trận: $P_{B \leftarrow C} = \frac{1}{7}\begin{bmatrix} 3 & -1 \\ 1 & 2 \end{bmatrix}$. Nhân với $(1, 5)$ được $[v]_B = (-\tfrac{2}{7}, \tfrac{11}{7})$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng với hai cơ sở bất kỳ $B, C$ của không gian vector $n$ chiều $V$, ma trận chuyển cơ sở $P_{C \leftarrow B}$ luôn khả nghịch và $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $v \in V$, $[v]_B = P_{B \leftarrow C} [v]_C = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$. Vì $[v]_B$ chạy khắp $\mathbb{R}^n$ khi $v$ chạy khắp $V$, suy ra $P_{B \leftarrow C} P_{C \leftarrow B} = I_n$. Tương tự $P_{C \leftarrow B} P_{B \leftarrow C} = I_n$, nên $P_{C \leftarrow B}$ khả nghịch với nghịch đảo là $P_{B \leftarrow C}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $[v]_B$: các hệ số khi viết $v$ theo cơ sở $B$; trong $\mathbb{R}^n$, $[v]_B = B^{-1} v$.
- $P_{C \leftarrow B}$ có cột là $[b_i]_C$, thoả $[v]_C = P_{C \leftarrow B} [v]_B$; trong $\mathbb{R}^n$, $P_{C \leftarrow B} = C^{-1} B$.
- $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$ và ma trận chuyển ghép được theo chuỗi: $P_{D \leftarrow B} = P_{D \leftarrow C} P_{C \leftarrow B}$.
- Ánh xạ tọa độ bảo toàn phép cộng, nhân số và độc lập tuyến tính, đưa mọi không gian $n$ chiều về $\mathbb{R}^n$.
</div>
