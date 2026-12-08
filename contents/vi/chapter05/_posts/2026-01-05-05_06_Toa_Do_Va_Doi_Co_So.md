---
layout: post
title: "Toạ độ và đổi cơ sở"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Toạ độ của một vectơ trong một cơ sở, ma trận chuyển cơ sở và công thức đổi toạ độ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính toạ độ $[v]_B$ của một vectơ trong cơ sở $B$;
- lập ma trận chuyển cơ sở $P_{C \leftarrow B}$ và dùng nó để đổi toạ độ;
- giải thích vì sao $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$;
- áp dụng toạ độ cho không gian đa thức.

</div>

## Ví dụ mở đầu

Điểm $v = (5, 1)$ trên mặt phẳng. Trong lưới chuẩn, ta đi 5 bước theo $e_1$ và 1 bước theo $e_2$. Giờ vẽ một lưới khác, với hai vectơ $b_1 = (1, 1)$ và $b_2 = (1, -1)$ (lưới xoay $45^\circ$ và giãn ra). Để tới cùng điểm $v$ theo lưới mới, ta giải $c_1 (1, 1) + c_2 (1, -1) = (5, 1)$: $c_1 + c_2 = 5$, $c_1 - c_2 = 1$, nên $c_1 = 3$, $c_2 = 2$. Điểm không đổi, chỉ có cách ghi địa chỉ thay đổi: $(5, 1)$ trong lưới chuẩn, $(3, 2)$ trong lưới mới.

## Toạ độ

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Toạ độ).** Cho $B = \{b_1, \dots, b_n\}$ là một cơ sở có thứ tự của $V$. Với $v = c_1 b_1 + \dots + c_n b_n$ (biểu diễn duy nhất, Bài 5.3), vectơ

$$
[v]_B = (c_1, \dots, c_n) \in \mathbb{R}^n
$$

gọi là *toạ độ* của $v$ trong cơ sở $B$.
</div>

Trong $\mathbb{R}^n$, gọi $B$ cũng là ma trận có các cột $b_1, \dots, b_n$. Khi đó $v = B[v]_B$, nên $[v]_B = B^{-1} v$. Ma trận $B$ khả nghịch vì các cột là cơ sở.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Ánh xạ $v \mapsto [v]_B$ bảo toàn phép toán: $[u + v]_B = [u]_B + [v]_B$ và $[cv]_B = c[v]_B$. Họ $v_1, \dots, v_k$ độc lập trong $V$ khi và chỉ khi $[v_1]_B, \dots, [v_k]_B$ độc lập trong $\mathbb{R}^n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $u = \sum a_i b_i$, $v = \sum c_i b_i$ thì $u + v = \sum (a_i + c_i) b_i$ và $cv = \sum (c c_i) b_i$; theo tính duy nhất, đó là toạ độ của $u + v$ và $cv$. Từ đó $\sum x_j v_j = 0 \iff \sum x_j [v_j]_B = [0]_B = 0$, nên hai họ có cùng các quan hệ tuyến tính.
</div>

Định lý 1 cho phép chuyển mọi câu hỏi về không gian $n$ chiều bất kỳ (đa thức, ma trận) về $\mathbb{R}^n$ và khử Gauss.

## Ma trận chuyển cơ sở

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Đổi cơ sở).** Cho hai cơ sở $B = \{b_1, \dots, b_n\}$ và $C$ của $V$. Đặt

$$
P_{C \leftarrow B} = \big[\, [b_1]_C \ \ [b_2]_C \ \ \cdots \ \ [b_n]_C \,\big] .
$$

Khi đó $[v]_C = P_{C \leftarrow B}\, [v]_B$ với mọi $v$. Ma trận $P_{C \leftarrow B}$ khả nghịch và $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $[v]_B = (c_1, \dots, c_n)$ thì $v = \sum c_i b_i$, nên theo Định lý 1, $[v]_C = \sum c_i [b_i]_C = P_{C \leftarrow B} [v]_B$. Áp dụng hai lần: $[v]_B = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$ với mọi $v$, và $[v]_B$ chạy khắp $\mathbb{R}^n$, nên $P_{B \leftarrow C} P_{C \leftarrow B} = I$.
</div>

Trong $\mathbb{R}^n$: $v = B[v]_B = C[v]_C$, nên $P_{C \leftarrow B} = C^{-1} B$. Cách nhớ: cột của ma trận chuyển là *vectơ cơ sở cũ viết trong cơ sở mới*.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $B = \{(1, 1), (1, -1)\}$, $C = \{(1, 0), (1, 1)\}$. Viết các vectơ của $B$ theo $C$: $(1, 1) = 0 \cdot (1, 0) + 1 \cdot (1, 1)$ và $(1, -1) = 2(1, 0) - 1(1, 1)$. Vậy

$$
P_{C \leftarrow B} = \begin{bmatrix} 0 & 2 \\ 1 & -1 \end{bmatrix} .
$$

Với $v = (5, 1)$, $[v]_B = (3, 2)$ nên $[v]_C = (0 \cdot 3 + 2 \cdot 2,\ 3 - 2) = (4, 1)$. Kiểm tra: $4(1, 0) + 1(1, 1) = (5, 1)$. Chiều ngược lại: $P_{B \leftarrow C} = \begin{bmatrix} 1/2 & 1 \\ 1/2 & 0 \end{bmatrix}$, và nhân với $(4, 1)$ cho lại $(3, 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (cơ sở trực chuẩn).** $u_1 = \tfrac{1}{\sqrt2}(1, 1)$, $u_2 = \tfrac{1}{\sqrt2}(-1, 1)$ là cơ sở chuẩn xoay $45^\circ$. Ma trận $Q = [u_1\ u_2]$ có $Q^{-1} = Q^T$ (Bài 4.5, Ví dụ 2), nên $[v]_U = Q^T v = (u_1 \cdot v, u_2 \cdot v)$: toạ độ chỉ là các tích vô hướng. Với $v = (2, 0)$: $[v]_U = (\sqrt2, -\sqrt2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (đa thức).** Trong $P_2$, tìm toạ độ của $p(x) = 3 + 2x + x^2$ theo cơ sở $\{1,\ x - 1,\ (x - 1)^2\}$. Khai triển Taylor tại $x = 1$: $p(1) = 6$, $p'(1) = 4$, $p''(1)/2 = 1$, nên $p = 6 + 4(x - 1) + (x - 1)^2$ và toạ độ là $(6, 4, 1)$. Kiểm tra: $6 + 4x - 4 + x^2 - 2x + 1 = 3 + 2x + x^2$.
</div>

## Ứng dụng: hệ toạ độ trong robot và đồ hoạ

Một cánh tay robot có nhiều khớp, mỗi khớp mang một hệ toạ độ riêng. Camera thấy vật ở toạ độ $[v]_{\text{camera}}$; để điều khiển tay gắp, bộ điều khiển cần $[v]_{\text{đế}}$ và nhân với ma trận chuyển cơ sở (kèm một phép tịnh tiến). Trong đồ hoạ 3D, mỗi vật có "toạ độ địa phương"; các ma trận model, view chuyển chúng lần lượt sang toạ độ thế giới và toạ độ camera. Trong xử lý ảnh, đổi từ RGB sang YCbCr (độ sáng và hai thành phần màu) là một phép đổi cơ sở trong $\mathbb{R}^3$, giúp nén ảnh JPEG bỏ bớt thông tin màu mà mắt ít nhận ra.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords" title="Minh hoạ: toạ độ và đổi cơ sở trong ℝ²" description="Kéo b₁ = a, b₂ = b và điểm w; đọc toạ độ chính tắc và toạ độ theo cơ sở mới." height="640px" %}

### Video ngắn: Một điểm, hai bộ toạ độ

{% include reel.html src="change-of-basis.mp4" caption="Điểm x đứng yên; theo e₁, e₂ nó là (3; 3), theo b₁, b₂ nó là (2; 1). Kéo vectơ cơ sở thì toạ độ đổi theo, còn x = B [x]_B và [x]_B = B⁻¹ x. Bản im lặng." %}

## Bài tập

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

$P_{D \leftarrow C} P_{C \leftarrow B} [v]_B = P_{D \leftarrow C} [v]_C = [v]_D$ với mọi $v$, và ma trận được xác định bởi tác động lên mọi vectơ của $\mathbb{R}^n$.

</details>

**Bài tập 6 (cơ bản).** Trong $\mathbb{R}^2$, cho cơ sở $B = \{(1, 2), (3, 5)\}$. Tìm toạ độ $[v]_B$ của vectơ $v = (4, 7)$.

<details markdown="1">
<summary>Đáp án</summary>

Giải $c_1(1, 2) + c_2(3, 5) = (4, 7)$: từ $c_1 + 3c_2 = 4$ và $2c_1 + 5c_2 = 7$, suy ra $c_2 = 1$, $c_1 = 1$. Vậy $[v]_B = (1, 1)$.

</details>

**Bài tập 7 (cơ bản).** Cho cơ sở $B = \{(1, 0, 1), (0, 1, 1), (1, 1, 0)\}$ của $\mathbb{R}^3$. Viết $P_{E \leftarrow B}$ và $P_{B \leftarrow E}$ (với $E$ là cơ sở chính tắc), rồi tính $[(2, 4, 2)]_B$.

<details markdown="1">
<summary>Đáp án</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, nghịch đảo là $P_{B \leftarrow E} = \frac{1}{2}\begin{bmatrix} 1 & -1 & 1 \\ -1 & 1 & 1 \\ 1 & 1 & -1 \end{bmatrix}$. Nhân với $(2, 4, 2)$ được $[(2, 4, 2)]_B = (0, 2, 2)$ (kiểm tra: $2(0,1,1) + 2(1,1,0) = (2,4,2)$).

</details>

**Bài tập 8 (vận dụng).** Trong $P_2$, cho $B = \{1, 1 + t, 1 + t + t^2\}$ và $C = \{1, t, t^2\}$. Tìm $P_{C \leftarrow B}$, $P_{B \leftarrow C}$ và toạ độ $[3 - t + 2t^2]_B$.

<details markdown="1">
<summary>Đáp án</summary>

$P_{C \leftarrow B} = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$, nên $P_{B \leftarrow C} = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Với $[p]_C = (3, -1, 2)$, ta có $[p]_B = P_{B \leftarrow C}[p]_C = (4, -3, 2)$. Kiểm tra: $4(1) - 3(1 + t) + 2(1 + t + t^2) = 3 - t + 2t^2$.

</details>

**Bài tập 9 (vận dụng).** Một robot di chuyển trên mặt phẳng có hệ trục gắn trên thân gồm vectơ tiến $b_1 = (\tfrac{3}{5}, \tfrac{4}{5})$ và vectơ sang trái $b_2 = (-\tfrac{4}{5}, \tfrac{3}{5})$. Một vật cản ở toạ độ thế giới $p = (5, 5)$. Tìm toạ độ $[p]_B$ để biết vật cản ở phía trước bao nhiêu và lệch trái bao nhiêu theo góc nhìn robot.

<details markdown="1">
<summary>Đáp án</summary>

$P_{E \leftarrow B} = \begin{bmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{bmatrix}$ là ma trận trực giao nên $P_{B \leftarrow E} = P_{E \leftarrow B}^T = \begin{bmatrix} 3/5 & 4/5 \\ -4/5 & 3/5 \end{bmatrix}$. Do đó $[p]_B = (7, -1)$: vật cản cách $7$ đơn vị về phía trước và $1$ đơn vị về bên phải.

</details>

**Bài tập 10 (vận dụng).** Biết ma trận chuyển cơ sở giữa hai cơ sở $B = \{b_1, b_2\}$ và $C = \{c_1, c_2\}$ là $P_{C \leftarrow B} = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix}$. Hãy biểu diễn $b_1, b_2$ theo $c_1, c_2$, và tìm $[v]_B$ khi biết $[v]_C = (1, 5)$.

<details markdown="1">
<summary>Đáp án</summary>

Các cột của $P_{C \leftarrow B}$ là $[b_1]_C$ và $[b_2]_C$, nên $b_1 = 2c_1 - c_2$ và $b_2 = c_1 + 3c_2$. Đảo ma trận: $P_{B \leftarrow C} = \frac{1}{7}\begin{bmatrix} 3 & -1 \\ 1 & 2 \end{bmatrix}$. Nhân với $(1, 5)$ được $[v]_B = (-\tfrac{2}{7}, \tfrac{11}{7})$.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng với hai cơ sở bất kỳ $B, C$ của không gian vectơ $n$ chiều $V$, ma trận chuyển cơ sở $P_{C \leftarrow B}$ luôn khả nghịch và $(P_{C \leftarrow B})^{-1} = P_{B \leftarrow C}$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $v \in V$, $[v]_B = P_{B \leftarrow C} [v]_C = P_{B \leftarrow C} P_{C \leftarrow B} [v]_B$. Vì $[v]_B$ chạy khắp $\mathbb{R}^n$ khi $v$ chạy khắp $V$, suy ra $P_{B \leftarrow C} P_{C \leftarrow B} = I_n$. Tương tự $P_{C \leftarrow B} P_{B \leftarrow C} = I_n$, nên $P_{C \leftarrow B}$ khả nghịch với nghịch đảo là $P_{B \leftarrow C}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $[v]_B$: các hệ số khi viết $v$ theo cơ sở $B$; trong $\mathbb{R}^n$, $[v]_B = B^{-1} v$.
- $P_{C \leftarrow B}$ có cột là $[b_i]_C$; $[v]_C = P_{C \leftarrow B} [v]_B$; trong $\mathbb{R}^n$, $P_{C \leftarrow B} = C^{-1} B$.
- $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$; ma trận chuyển ghép được theo chuỗi.
- Toạ độ đưa mọi không gian $n$ chiều về $\mathbb{R}^n$.
</div>
