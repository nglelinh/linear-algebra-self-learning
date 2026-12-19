---
layout: post
title: "Ma trận của ánh xạ tuyến tính"
chapter: '06'
order: 2
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Cột thứ j của ma trận là ảnh của vector cơ sở thứ j: ma trận chính tắc trên ℝⁿ và ma trận theo cặp cơ sở bất kỳ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận chính tắc của một ánh xạ tuyến tính $\mathbb{R}^n \to \mathbb{R}^m$ từ ảnh của $e_1, \dots, e_n$;
- viết ma trận của ánh xạ tuyến tính theo một cặp cơ sở bất kỳ;
- dùng ma trận để tính ảnh của một vector;
- đọc hình học của phép biến đổi từ các cột của ma trận.

</div>

## 1. Bài toán mở đầu

Phép quay $60^\circ$ biến $e_1 = (1, 0)$ thành $(\cos 60^\circ, \sin 60^\circ) = (\tfrac12, \tfrac{\sqrt3}{2})$ và $e_2 = (0, 1)$ thành $(-\sin 60^\circ, \cos 60^\circ) = (-\tfrac{\sqrt3}{2}, \tfrac12)$. Một vector bất kỳ $(x, y) = x e_1 + y e_2$ đi tới $x T(e_1) + y T(e_2)$ (Bài 06-01). Viết dưới dạng ma trận:

$$
T(x, y) = \begin{bmatrix} 1/2 & -\sqrt3/2 \\ \sqrt3/2 & 1/2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} .
$$

Hai cột của ma trận chính là hai vector ảnh $T(e_1)$, $T(e_2)$. Biết hai mũi tên đó đi đâu là biết cả lưới đi đâu.

**Câu hỏi:** Làm thế nào để biểu diễn mọi ánh xạ tuyến tính giữa hai không gian hữu hạn chiều bất kỳ—kể cả không gian đa thức hay ma trận—bằng một bảng số (ma trận) duy nhất, và đọc được ngay hình học của phép biến đổi từ các cột của bảng số đó?

## 2. Trực giác và Khám phá

Mỗi vector $x \in \mathbb{R}^n$ là tổ hợp tuyến tính $x = x_1 e_1 + \dots + x_n e_n$, nên ảnh $T(x) = x_1 T(e_1) + \dots + x_n T(e_n)$ chính là tổ hợp tuyến tính của các vector ảnh $T(e_j)$ với đúng các hệ số $x_j$. Khi xếp $T(e_1), \dots, T(e_n)$ thành các cột của ma trận $A$, phép nhân ma trận $Ax$ tự động thực hiện đúng tổ hợp đó.

Với các không gian trừu tượng $V, W$ không có cơ sở chuẩn sẵn, ta chỉ cần chọn cơ sở $B$ của $V$ và $C$ của $W$ để quy mọi vector về tọa độ $[v]_B$ và $[T(v)]_C$: ma trận $[T]_{C \leftarrow B}$ biến cột tọa độ đầu vào thành cột tọa độ đầu ra. Hãy kéo thử hai vector cơ sở $e_1, e_2$ và xem video dưới đây để thấy các cột ma trận điều khiển toàn bộ lưới như thế nào:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=map" title="Minh hoạ: ma trận của ánh xạ tuyến tính" description="Hai cột của ma trận là ảnh của e₁, e₂; chọn ma trận mẫu: co giãn, quay, trượt, đối xứng, chiếu." height="660px" %}

### Video ngắn: Ảnh của cơ sở cho ta các cột

{% include reel.html src="basis-images-columns.mp4" caption="Kéo e₁ thì cột 1 của ma trận đổi theo, kéo e₂ thì cột 2 đổi theo, cả lưới đi cùng: M = [T(e₁) T(e₂)]. Sau đó lần lượt quay 30°, phản xạ qua y = x, trượt ngang và chiếu lên trục x. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Ma trận chính tắc).** Mọi ánh xạ tuyến tính $T : \mathbb{R}^n \to \mathbb{R}^m$ có dạng $T(x) = Ax$ với đúng một ma trận $A$ cỡ $m \times n$, là

$$
A = \big[\, T(e_1) \ \ T(e_2) \ \ \cdots \ \ T(e_n) \,\big] .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $x = \sum x_j e_j$, $T(x) = \sum x_j T(e_j)$, và đây là $Ax$ theo cách nhìn "tổ hợp các cột" của Bài 03-02. Nếu $Bx = T(x)$ với mọi $x$ thì $Be_j = T(e_j)$, tức cột $j$ của $B$ trùng cột $j$ của $A$.
</div>

Với không gian bất kỳ, ta không có "tọa độ chuẩn", nên cần chọn cơ sở.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận theo cặp cơ sở).** Cho $T : V \to W$ tuyến tính, $B = \{b_1, \dots, b_n\}$ là cơ sở của $V$ và $C$ là cơ sở của $W$. *Ma trận của $T$ theo $B$ và $C$* là

$$
[T]_{C \leftarrow B} = \big[\, [T(b_1)]_C \ \ \cdots \ \ [T(b_n)]_C \,\big] .
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $[T(v)]_C = [T]_{C \leftarrow B}\, [v]_B$ với mọi $v \in V$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $[v]_B = (c_1, \dots, c_n)$ thì $T(v) = \sum c_j T(b_j)$, nên theo Định lý 1 Bài 05-06, $[T(v)]_C = \sum c_j [T(b_j)]_C$, chính là tích ma trận - vector ở vế phải.
</div>

Sơ đồ: đi từ $v$ sang $T(v)$ trong không gian gốc tương ứng với đi từ $[v]_B$ sang $[T(v)]_C$ bằng phép nhân ma trận. Ma trận chuyển cơ sở của Bài 05-06 là trường hợp riêng: $P_{C \leftarrow B} = [\operatorname{id}]_{C \leftarrow B}$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Phản xạ qua đường $y = x$ đổi chỗ hai tọa độ: $e_1 \mapsto e_2$, $e_2 \mapsto e_1$, nên ma trận là $F = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Phép "quay $60^\circ$ rồi phản xạ" có ma trận $FR$ (làm $R$ trước, nên $R$ đứng bên phải):

$$
FR = \begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix} .
$$

Định thức bằng $-1$: diện tích giữ nguyên, định hướng bị lật (Bài 04-05). Thực ra đây là phản xạ qua một đường thẳng khác (Bài 06-06).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $T$ ở Ví dụ 3 Bài 06-01 ($T(1, 1) = (2, 0, 1)$, $T(1, -1) = (0, 2, 1)$): $e_1 = \tfrac12[(1, 1) + (1, -1)]$ nên $T(e_1) = (1, 1, 1)$; $e_2 = \tfrac12[(1, 1) - (1, -1)]$ nên $T(e_2) = (1, -1, 0)$. Vậy

$$
A = \begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad A \begin{bmatrix} 5 \\ 1 \end{bmatrix} = \begin{bmatrix} 6 \\ 4 \\ 5 \end{bmatrix},
$$

khớp với kết quả của Bài 06-01.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $D : P_2 \to P_1$, $D(p) = p'$, với $B = \{1, x, x^2\}$, $C = \{1, x\}$. $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$:

$$
[D]_{C \leftarrow B} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix} .
$$

Với $p = 5 - 3x + 4x^2$: $[D]\,(5, -3, 4) = (-3, 8)$, tức $p' = -3 + 8x$. Ma trận cỡ $2 \times 3$ vì $\dim P_1 = 2$, $\dim P_2 = 3$.
</div>

## 5. Ứng dụng

Một trò chơi 2D vẽ hàng nghìn đỉnh của nhân vật mỗi khung hình. Muốn xoay, phóng to hay lật nhân vật, chương trình không tính lại từng đỉnh bằng công thức hình học, mà nhân mọi đỉnh với một ma trận $2 \times 2$. Ghép nhiều phép (quay rồi phóng to rồi lật) chỉ là nhân các ma trận trước một lần, rồi áp dụng ma trận tích cho mọi đỉnh. Card đồ hoạ được thiết kế để làm đúng việc này cực nhanh. Định lý 1 đảm bảo mọi phép biến đổi tuyến tính đều đưa được về dạng này, chỉ cần biết ảnh của $e_1, e_2$.

## 6. Bài tập và mở rộng

**Bậc 1 — Nhận biết & Tính toán trực tiếp**

1. Viết ma trận chính tắc của $T : \mathbb{R}^3 \to \mathbb{R}^3$ cho bởi $T(x, y, z) = (2x - y, y + 4z, -x + 3z)$.
2. Cho ánh xạ tuyến tính $T : \mathbb{R}^2 \to \mathbb{R}^2$ biến $e_1 \mapsto (3, -1)$ và $e_2 \mapsto (2, 5)$. Tính $T(-1, 2)$ bằng phép nhân ma trận.

<details markdown="1">
<summary>Đáp án</summary>

1. $A = \begin{bmatrix} 2 & -1 & 0 \\ 0 & 1 & 4 \\ -1 & 0 & 3 \end{bmatrix}$.
2. $A = \begin{bmatrix} 3 & 2 \\ -1 & 5 \end{bmatrix}$, $A \begin{bmatrix} -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}$.

</details>

**Bậc 2 — Hiểu bản chất & Giải thích**

3. Cho ma trận $A = \begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$. Dựa vào hai cột $T(e_1)$ và $T(e_2)$, hãy mô tả hình học của phép biến đổi $x \mapsto Ax$ trên mặt phẳng (góc quay, hệ số co giãn, định hướng).

<details markdown="1">
<summary>Đáp án</summary>

$e_1 = (1, 0) \mapsto (0, -2)$ và $e_2 = (0, 1) \mapsto (2, 0)$. Cả hai vector đều bị quay $-90^\circ$ (cùng chiều kim đồng hồ) và kéo dài gấp $2$ lần. $\det A = 4 > 0$, nên định hướng được giữ nguyên và diện tích tăng gấp $4$.

</details>

**Bậc 3 — Vận dụng & Kết nối**

4. Xét ánh xạ tích phân $J : P_1 \to P_2$ cho bởi $J(p)(x) = \int_0^x p(t)\,dt$. Tìm ma trận $[J]_{C \leftarrow B}$ với $B = \{1, x\}$ và $C = \{1, x, x^2\}$, rồi dùng ma trận đó để tính $\int_0^x (4 - 6t)\,dt$.

<details markdown="1">
<summary>Đáp án</summary>

$J(1) = x$ (tọa độ $(0, 1, 0)^T$ theo $C$) và $J(x) = \tfrac12 x^2$ (tọa độ $(0, 0, \tfrac12)^T$ theo $C$). Vậy $[J]_{C \leftarrow B} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \\ 0 & 1/2 \end{bmatrix}$. Nhân với $[4 - 6x]_B = \begin{bmatrix} 4 \\ -6 \end{bmatrix}$ cho $\begin{bmatrix} 0 \\ 4 \\ -3 \end{bmatrix}$, tức $4x - 3x^2$.

</details>

**Bậc 4 — Chứng minh & Phân tích**

5. Cho $T : V \to W$ tuyến tính, $B$ là cơ sở của $V$ ($\dim V = n$) và $C$ là cơ sở của $W$ ($\dim W = m$). Chứng minh ánh xạ $T \mapsto [T]_{C \leftarrow B}$ là một song ánh giữa tập các ánh xạ tuyến tính $\mathcal{L}(V, W)$ và tập các ma trận $M_{m \times n}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

*Đơn ánh:* nếu $[T]_{C \leftarrow B} = [S]_{C \leftarrow B}$ thì $[T(b_j)]_C = [S(b_j)]_C$ với mọi $j$, suy ra $T(b_j) = S(b_j)$, nên $T = S$ theo Định lý 2 Bài 06-01. *Toàn ánh:* với mọi ma trận $A \in M_{m \times n}$, đặt $w_j$ là vector trong $W$ có tọa độ $[w_j]_C$ bằng cột $j$ của $A$. Theo Định lý 2 Bài 06-01 tồn tại ánh xạ tuyến tính $T$ với $T(b_j) = w_j$, khi đó $[T]_{C \leftarrow B} = A$.

</details>

**Bậc 5 — Thử thách & Mở rộng**

6. Cho $T : P_2 \to P_2$ định nghĩa bởi $T(p)(x) = p(x + 1)$. Tìm ma trận $[T]_B$ theo cơ sở chuẩn $B = \{1, x, x^2\}$, từ đó dự đoán công thức của $T^k(p)(x) = p(x + k)$ dưới dạng lũy thừa ma trận $[T]_B^k$ và kiểm chứng với $k = 2$.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Viết ma trận chính tắc của $T(x, y, z) = (x - 2z,\ 3y + z)$.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} 1 & 0 & -2 \\ 0 & 3 & 1 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Viết ma trận của phép quay $60^\circ$ rồi phản xạ qua đường $y = x$, và của phép phản xạ trước rồi quay. Hai ma trận có bằng nhau không?

<details>
<summary>Đáp án</summary>

$FR = \begin{bmatrix} \sqrt3/2 & 1/2 \\ 1/2 & -\sqrt3/2 \end{bmatrix}$, $RF = \begin{bmatrix} -\sqrt3/2 & 1/2 \\ 1/2 & \sqrt3/2 \end{bmatrix}$. Khác nhau.

</details>

**Bài tập 3 (vận dụng).** Tìm ma trận của $T : M_{2 \times 2} \to M_{2 \times 2}$, $T(A) = A^T$, theo cơ sở $\{E_{11}, E_{12}, E_{21}, E_{22}\}$.

<details>
<summary>Đáp án</summary>

$E_{12} \leftrightarrow E_{21}$, $E_{11}, E_{22}$ giữ nguyên: $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$.

</details>

**Bài tập 4 (vận dụng).** Tìm ma trận của $I : P_2 \to \mathbb{R}$, $I(p) = \int_0^1 p(x)\,dx$, theo cơ sở $\{1, x, x^2\}$ và $\{1\}$. Tính $I(3 - 6x + x^2)$ bằng ma trận.

<details>
<summary>Đáp án</summary>

$[1\ \ \tfrac12\ \ \tfrac13]$. $3 - 3 + \tfrac13 = \tfrac13$.

</details>

**Bài tập 5 (lập trình).** Với Matplotlib, vẽ hình vuông đơn vị và ảnh của nó qua năm ma trận: quay $60^\circ$, phản xạ qua $y = x$, co giãn $\operatorname{diag}(2, \tfrac12)$, trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, chiếu lên trục $x$.

<details>
<summary>Đáp án</summary>

Lưu bốn đỉnh thành ma trận $2 \times 4$ `S`, vẽ `A @ S` cho từng `A`. Ảnh qua phép chiếu là đoạn $[0, 1]$ trên trục $x$ (diện tích 0, đúng với $\det = 0$).

</details>

**Bài tập 6 (cơ bản).** Viết ma trận chính tắc của $T(x_1, x_2, x_3) = (2x_1 - x_2 + 4x_3,\; x_2 - 3x_3,\; 5x_1)$ và tính $T(1, 2, -1)$ bằng phép nhân ma trận.

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 2 & -1 & 4 \\ 0 & 1 & -3 \\ 5 & 0 & 0 \end{bmatrix}$. Nhân với $(1, 2, -1)^T$ được $(-4, 5, 5)^T$.

</details>

**Bài tập 7 (cơ bản).** Tìm ma trận của toán tử đạo hàm $D : P_2 \to P_2$, $D(p) = p'$, theo cơ sở $B = \{1, x, x^2\}$ ở cả miền nguồn và miền đích.

<details markdown="1">
<summary>Đáp án</summary>

$D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$. Xếp tọa độ các ảnh thành cột theo cơ sở $B$: $[D]_B = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$.

</details>

**Bài tập 8 (vận dụng).** Tìm ma trận của $T : \mathbb{R}^2 \to \mathbb{R}^2$, $T(x, y) = (2x + y,\ x - y)$, theo cơ sở nguồn $B = \{(1, 1), (1, -1)\}$ và cơ sở đích $C = \{(1, 0), (0, 2)\}$.

<details markdown="1">
<summary>Đáp án</summary>

$T(1, 1) = (3, 0) = 3(1, 0) + 0(0, 2)$ và $T(1, -1) = (1, 2) = 1(1, 0) + 1(0, 2)$. Vậy $[T]_{C \leftarrow B} = \begin{bmatrix} 3 & 1 \\ 0 & 1 \end{bmatrix}$.

</details>

**Bài tập 9 (vận dụng).** Trong đồ hoạ 2D, viết ma trận $2 \times 2$ thực hiện phép co giãn theo trục $x$ hệ số $2$, theo trục $y$ hệ số $3$, rồi quay ngược chiều kim đồng hồ $90^\circ$. Áp dụng lên điểm $(1, 1)$.

<details markdown="1">
<summary>Đáp án</summary>

$R_{90^\circ} S = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix} = \begin{bmatrix} 0 & -3 \\ 2 & 0 \end{bmatrix}$. Ảnh của $(1, 1)$ là $(-3, 2)$.

</details>

**Bài tập 10 (vận dụng).** Xét ánh xạ vết $\operatorname{tr} : M_{2 \times 2} \to \mathbb{R}$, $\operatorname{tr}(A) = a_{11} + a_{22}$. Tìm ma trận của $\operatorname{tr}$ theo cơ sở $\{E_{11}, E_{12}, E_{21}, E_{22}\}$ và $\{1\}$.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr}(E_{11}) = 1$, $\operatorname{tr}(E_{12}) = 0$, $\operatorname{tr}(E_{21}) = 0$, $\operatorname{tr}(E_{22}) = 1$, nên ma trận là $[1\ \ 0\ \ 0\ \ 1]$.

</details>

**Bài tập 11 (nâng cao).** Cho $T : V \to W$ và $S : W \to U$ là các ánh xạ tuyến tính, với các cơ sở $B, C, D$ lần lượt của $V, W, U$. Chứng minh $[S \circ T]_{D \leftarrow B} = [S]_{D \leftarrow C}\,[T]_{C \leftarrow B}$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $v \in V$, theo định nghĩa ma trận của ánh xạ tuyến tính: $[(S \circ T)(v)]_D = [S(T(v))]_D = [S]_{D \leftarrow C}[T(v)]_C = [S]_{D \leftarrow C}[T]_{C \leftarrow B}[v]_B$. Vì đẳng thức đúng với mọi $[v]_B \in \mathbb{R}^{\dim V}$, hai ma trận bằng nhau.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ma trận chính tắc: cột $j$ là $T(e_j)$; $T(x) = Ax$.
- Theo cặp cơ sở $B, C$: cột $j$ của $[T]_{C \leftarrow B}$ là $[T(b_j)]_C$, và $[T(v)]_C = [T]_{C \leftarrow B} [v]_B$.
- Ghép phép biến đổi là nhân ma trận, phép làm trước đứng bên phải.
</div>
