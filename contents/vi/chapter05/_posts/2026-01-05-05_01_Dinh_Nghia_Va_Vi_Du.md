---
layout: post
title: "Không gian vectơ: định nghĩa và ví dụ"
chapter: '05'
order: 1
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tám tiên đề của không gian vectơ, kiểm tra trên ℝⁿ, ma trận, đa thức và hàm số; vài hệ quả đầu tiên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa không gian vectơ với tám tiên đề;
- kiểm tra các tiên đề trên những ví dụ quen thuộc: $\mathbb{R}^n$, ma trận, đa thức, hàm số;
- chỉ ra tiên đề bị vi phạm trong một phản ví dụ;
- chứng minh các hệ quả đơn giản như $0 \cdot v = 0$ và $(-1)v = -v$.

</div>

## Ví dụ mở đầu

Ở Chương 1, vectơ là bộ số $(x_1, \dots, x_n)$. Nhưng hãy xem hai đa thức $p(x) = 1 + 2x$ và $q(x) = 3 - x + x^2$. Ta cộng được: $p + q = 4 + x + x^2$. Ta nhân được với số: $2p = 2 + 4x$. Và các quy tắc tính toán y hệt như với vectơ trong $\mathbb{R}^3$: thực ra, ghi hệ số của $1, x, x^2$ thì $p \leftrightarrow (1, 2, 0)$, $q \leftrightarrow (3, -1, 1)$, và phép cộng đa thức chính là cộng từng thành phần.

Mọi điều ta đã học về tổ hợp tuyến tính, độc lập, span chỉ dùng hai phép toán này và vài quy tắc của chúng. Vậy nên ta tách các quy tắc ra thành định nghĩa, và áp dụng được cho đa thức, ma trận, hàm số, tín hiệu, ảnh số.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian vectơ).** Một *không gian vectơ* (trên $\mathbb{R}$) là một tập $V$ cùng hai phép toán: phép cộng $u + v \in V$ và phép nhân với số $c\,v \in V$ (với $u, v \in V$, $c \in \mathbb{R}$), thoả mãn tám tiên đề sau với mọi $u, v, w \in V$ và mọi $a, b \in \mathbb{R}$:

1. $u + v = v + u$;
2. $(u + v) + w = u + (v + w)$;
3. có phần tử $0 \in V$ với $v + 0 = v$;
4. với mỗi $v$ có $-v \in V$ với $v + (-v) = 0$;
5. $1 \cdot v = v$;
6. $a(bv) = (ab)v$;
7. $a(u + v) = au + av$;
8. $(a + b)v = av + bv$.

Các phần tử của $V$ gọi là *vectơ*.
</div>

Điều kiện "$u + v \in V$ và $cv \in V$" gọi là tính *đóng*: cộng hay nhân số không đưa ta ra khỏi $V$. Đây thường là chỗ cần kiểm tra nhất.

## Các ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (bốn không gian quen thuộc).**

- $\mathbb{R}^n$ với phép cộng và nhân số theo từng thành phần. Tám tiên đề suy ra từ tính chất của số thực (Bài 1.1).
- $M_{m \times n}$, tập các ma trận cỡ $m \times n$, với phép cộng ma trận và nhân số (Bài 3.1). Vectơ 0 là ma trận 0.
- $P_n$, tập các đa thức bậc không quá $n$. Tổng hai đa thức bậc $\le n$ vẫn có bậc $\le n$, nên phép cộng đóng.
- $F(\mathbb{R})$, tập mọi hàm $f : \mathbb{R} \to \mathbb{R}$, với $(f + g)(x) = f(x) + g(x)$ và $(cf)(x) = c f(x)$. Vectơ 0 là hàm hằng 0. Mỗi tiên đề kiểm tra tại từng điểm $x$, nên lại quy về số thực.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (phản ví dụ).**

- Tập đa thức có bậc *đúng bằng* 2 không phải không gian vectơ: $(x^2 + 1) + (-x^2) = 1$ có bậc 0. Phép cộng không đóng, và tập cũng không chứa đa thức 0.
- Nửa mặt phẳng $H = \{(x, y) : x \ge 0\}$ đóng với phép cộng nhưng không đóng với nhân số: $(-1)(1, 0) = (-1, 0) \notin H$. Tiên đề 4 bị vi phạm: $(1, 0)$ không có phần tử đối trong $H$.
- Đường thẳng $x + y = 1$ không chứa $(0, 0)$, nên không có vectơ 0 (với phép toán thông thường).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (phép toán lạ nhưng vẫn đúng).** Lấy $V = \{x \in \mathbb{R} : x > 0\}$ với "phép cộng" $x \oplus y = xy$ và "nhân số" $c \odot x = x^c$. Kiểm tra vài tiên đề:

- Vectơ 0 là số $1$: $x \oplus 1 = x$.
- Phần tử đối của $x$ là $1/x$: $x \oplus (1/x) = 1$.
- Tiên đề 8: $(a + b) \odot x = x^{a+b} = x^a x^b = (a \odot x) \oplus (b \odot x)$.

Cả tám tiên đề đều đúng, nên $V$ là một không gian vectơ. Lý do sâu xa: hàm $\ln$ biến $\oplus$ thành phép cộng thường và $\odot$ thành phép nhân thường, nên $V$ "giống hệt" $\mathbb{R}$ (Chương 6 gọi là đẳng cấu).
</div>

## Hệ quả đầu tiên

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Trong mọi không gian vectơ $V$:

1. vectơ 0 là duy nhất, và mỗi $v$ có đúng một phần tử đối;
2. $0 \cdot v = 0$ với mọi $v$;
3. $c \cdot 0 = 0$ với mọi $c$;
4. $(-1) v = -v$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Nếu $0$ và $0'$ đều là vectơ không thì $0 = 0 + 0' = 0'$. Nếu $w$ và $w'$ đều là đối của $v$ thì $w = w + (v + w') = (w + v) + w' = w'$.

(2) Theo tiên đề 8, $0 \cdot v = (0 + 0) v = 0 \cdot v + 0 \cdot v$. Cộng hai vế với $-(0 \cdot v)$ được $0 = 0 \cdot v$.

(3) Tương tự, $c \cdot 0 = c(0 + 0) = c \cdot 0 + c \cdot 0$ theo tiên đề 7.

(4) $v + (-1)v = 1 \cdot v + (-1) v = (1 - 1) v = 0 \cdot v = 0$, nên $(-1)v$ là đối của $v$, và theo (1) nó chính là $-v$.
</div>

Các hệ quả này trông hiển nhiên, nhưng ở Ví dụ 3 chúng có nội dung: $0 \odot x = x^0 = 1$ đúng là "vectơ không" của $V$.

## Ứng dụng: tín hiệu và ảnh số là vectơ

Một đoạn âm thanh 1 giây lấy mẫu 44 100 lần là một vectơ trong $\mathbb{R}^{44100}$. Trộn hai bản nhạc là cộng hai vectơ, chỉnh âm lượng là nhân với số. Một ảnh xám $640 \times 480$ là một phần tử của $M_{480 \times 640}$; làm mờ dần giữa hai ảnh (cross-fade) là tổ hợp $(1 - t) A + t B$ với $t$ chạy từ 0 tới 1. Vì đây là các không gian vectơ, mọi công cụ của các chương sau (cơ sở, chiếu, phân rã) dùng được ngay, ví dụ nén ảnh bằng SVD ở Chương 11.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=add" title="Minh hoạ: hai phép toán của không gian vectơ ℝ²" description="Phép cộng và phép nhân với số luôn cho kết quả nằm lại trong ℝ²; thử các thẻ u + v và k·u." height="620px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Tập nào sau đây là không gian vectơ với phép toán thông thường? (a) $\{(x, y, z) : z = 0\}$; (b) $\{(x, y) : xy \ge 0\}$; (c) tập các ma trận $2 \times 2$ có vết bằng 0.

<details>
<summary>Đáp án</summary>

(a) Có. (b) Không: $(1, 0) + (0, -1) = (1, -1)$ có $xy < 0$. (c) Có: vết của tổng là tổng các vết, vết của $cA$ là $c$ lần vết.

</details>

**Bài tập 2 (cơ bản).** Trong $F(\mathbb{R})$, vectơ $-f$ là hàm nào? Tập các hàm liên tục có là không gian vectơ không?

<details>
<summary>Đáp án</summary>

$(-f)(x) = -f(x)$. Có: tổng và bội của hàm liên tục là hàm liên tục, và hàm 0 liên tục.

</details>

**Bài tập 3 (vận dụng).** Kiểm tra đủ tám tiên đề cho Ví dụ 3.

<details>
<summary>Đáp án</summary>

Ví dụ: tiên đề 6: $a \odot (b \odot x) = (x^b)^a = x^{ab}$; tiên đề 7: $a \odot (x \oplus y) = (xy)^a = x^a y^a$; tiên đề 5: $x^1 = x$. Các tiên đề 1, 2 là tính giao hoán, kết hợp của phép nhân số dương.

</details>

**Bài tập 4 (vận dụng).** Trên $\mathbb{R}^2$ định nghĩa cộng thông thường nhưng $c \odot (x, y) = (cx, 0)$. Tiên đề nào sai?

<details>
<summary>Đáp án</summary>

Tiên đề 5: $1 \odot (x, y) = (x, 0) \ne (x, y)$ khi $y \ne 0$. Các tiên đề còn lại vẫn đúng, nên tiên đề 5 không thừa.

</details>

**Bài tập 5 (nâng cao).** Chứng minh: nếu $cv = 0$ thì $c = 0$ hoặc $v = 0$.

<details>
<summary>Đáp án</summary>

Nếu $c \ne 0$, nhân hai vế với $1/c$: $v = 1 \cdot v = (\tfrac1c c) v = \tfrac1c (cv) = \tfrac1c \cdot 0 = 0$, dùng tiên đề 5, 6 và Định lý 1(3).

</details>

**Bài tập 6 (cơ bản).** Tập nào sau đây là không gian vectơ với phép toán thông thường? (a) $\{(x, y) \in \mathbb{R}^2 : x + 2y = 0\}$; (b) $\{p \in P_3 : p(1) = 0\}$; (c) $\{p \in P_3 : p(1) = 1\}$.

<details markdown="1">
<summary>Đáp án</summary>

(a) Có: đóng với cộng và nhân vô hướng, chứa $(0, 0)$. (b) Có: nếu $p(1) = q(1) = 0$ thì $(p + q)(1) = 0$ và $(cp)(1) = 0$. (c) Không: không chứa đa thức $0$ (vì $0(1) = 0 \ne 1$).

</details>

**Bài tập 7 (cơ bản).** Trong $M_{2 \times 2}$, cho $A = \begin{bmatrix} 1 & -2 \\ 3 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 4 \\ -1 & 2 \end{bmatrix}$. Tính $2A - 3B$ và tìm ma trận $X \in M_{2 \times 2}$ sao cho $2A + X = B$.

<details markdown="1">
<summary>Đáp án</summary>

$2A - 3B = \begin{bmatrix} 2 & -4 \\ 6 & 0 \end{bmatrix} - \begin{bmatrix} 0 & 12 \\ -3 & 6 \end{bmatrix} = \begin{bmatrix} 2 & -16 \\ 9 & -6 \end{bmatrix}$. Với $X = B - 2A = \begin{bmatrix} -2 & 8 \\ -7 & 2 \end{bmatrix}$.

</details>

**Bài tập 8 (vận dụng).** Trên $\mathbb{R}^2$, định nghĩa phép cộng $(x_1, y_1) \oplus (x_2, y_2) = (x_1 + x_2 + 1,\ y_1 + y_2 - 2)$ và phép nhân $c \odot (x, y) = (cx + c - 1,\ cy - 2c + 2)$. Tìm vectơ không $\mathbf{0}_\oplus$, phần tử đối của $(3, -1)$, và kiểm tra $0 \odot (3, -1) = \mathbf{0}_\oplus$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $(x, y) \oplus (e_1, e_2) = (x, y)$ suy ra $e_1 + 1 = 0$ và $e_2 - 2 = 0$, nên $\mathbf{0}_\oplus = (-1, 2)$. Phần tử đối của $(3, -1)$ thoả $(3 + x' + 1,\ -1 + y' - 2) = (-1, 2)$, suy ra $(-5, 5)$. Kiểm tra: $0 \odot (3, -1) = (-1, 2) = \mathbf{0}_\oplus$.

</details>

**Bài tập 9 (vận dụng).** Hai ảnh xám $2 \times 2$ là $I_1 = \begin{bmatrix} 40 & 100 \\ 60 & 180 \end{bmatrix}$ và $I_2 = \begin{bmatrix} 120 & 80 \\ 200 & 60 \end{bmatrix}$ được trộn theo công thức $I = 0{,}25 I_1 + 0{,}75 I_2$ trong $\mathbb{R}^{2 \times 2}$. Tính $I$ và giải thích vì sao tập các ma trận có phần tử thuộc $[0, 255]$ không là không gian vectơ, còn $\mathbb{R}^{2 \times 2}$ thì có.

<details markdown="1">
<summary>Đáp án</summary>

$I = \begin{bmatrix} 10 & 25 \\ 15 & 45 \end{bmatrix} + \begin{bmatrix} 90 & 60 \\ 150 & 45 \end{bmatrix} = \begin{bmatrix} 100 & 85 \\ 165 & 90 \end{bmatrix}$. Tập ảnh có giá trị trong $[0, 255]$ không đóng với nhân vô hướng âm hoặc vô hướng lớn (ví dụ $2I_1$ vượt quá $255$, $-I_1$ âm), nên ta nhúng ảnh vào không gian vectơ $\mathbb{R}^{2 \times 2}$ rồi mới cắt ngưỡng sau cùng.

</details>

**Bài tập 10 (nâng cao).** Chỉ dùng tám tiên đề của không gian vectơ (và tính chất số thực $1 + (-1) = 0$), hãy chứng minh $(-1)v = -v$ với mọi $v \in V$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $v + (-1)v = 1 \cdot v + (-1)v = (1 + (-1))v = 0 \cdot v = \mathbf{0}$ (dùng tiên đề 5, 8 và hệ quả $0 \cdot v = \mathbf{0}$). Vì phần tử đối của $v$ là duy nhất, suy ra $(-1)v = -v$.

</details>

**Bài tập 11 (nâng cao).** Giả sử $V$ là một không gian vectơ trên $\mathbb{R}$ và tồn tại vectơ $v \ne \mathbf{0}$ trong $V$. Chứng minh $V$ phải chứa vô hạn vectơ phân biệt.

<details markdown="1">
<summary>Đáp án</summary>

Xét tập $\{cv : c \in \mathbb{R}\} \subseteq V$. Nếu $c_1 v = c_2 v$ với $c_1 \ne c_2$ thì $(c_1 - c_2)v = \mathbf{0}$. Nhân hai vế với $(c_1 - c_2)^{-1}$ cho $v = \mathbf{0}$, mâu thuẫn. Do đó các vectơ $cv$ đều phân biệt khi $c$ chạy khắp $\mathbb{R}$, nên $V$ vô hạn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Không gian vectơ là tập có phép cộng và nhân số, đóng, và thoả tám tiên đề.
- Ví dụ: $\mathbb{R}^n$, $M_{m \times n}$, $P_n$, $F(\mathbb{R})$; phản ví dụ thường vi phạm tính đóng hoặc thiếu vectơ 0.
- Từ tiên đề suy ra: vectơ 0 và phần tử đối là duy nhất, $0 \cdot v = 0$, $(-1)v = -v$.
</div>
