---
layout: post
title: "Không gian vector: định nghĩa và ví dụ"
chapter: '05'
order: 1
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Tám tiên đề của không gian vector, kiểm tra trên ℝⁿ, ma trận, đa thức và hàm số; vài hệ quả đầu tiên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa không gian vector với tám tiên đề và hai điều kiện đóng;
- kiểm tra các tiên đề trên những ví dụ quen thuộc: $\mathbb{R}^n$, ma trận, đa thức, hàm số;
- chỉ ra điều kiện đóng hoặc tiên đề bị vi phạm trong một phản ví dụ;
- chứng minh các hệ quả đầu tiên từ tiên đề như tính duy nhất của $0$, $0 \cdot v = 0$ và $(-1)v = -v$.

</div>

## 1. Bài toán mở đầu

Ở Chương 1, vector là bộ số $(x_1, \dots, x_n) \in \mathbb{R}^n$. Nhưng hãy xét hai đa thức bậc hai

$$
p(x) = 1 + 2x, \qquad q(x) = 3 - x + x^2,
$$

hoặc hai bức ảnh xám kích thước $480 \times 640$ biểu diễn bởi hai ma trận $A, B \in M_{480 \times 640}$. Ta vẫn cộng được hai đa thức ($p + q = 4 + x + x^2$) và nhân một đa thức với số thực ($2p = 2 + 4x$); tương tự, ta cộng và nhân số được với ma trận, âm thanh số hay hàm số liên tục.

**Câu hỏi:** Những quy tắc tối thiểu nào trên phép cộng và phép nhân với số đủ để toàn bộ bộ máy của đại số tuyến tính — từ tổ hợp tuyến tính, độc lập tuyến tính đến cơ sở và số chiều — hoạt động y hệt nhau cho mọi đối tượng từ $\mathbb{R}^n$ đến đa thức, ma trận và hàm số?

## 2. Trực giác và Khám phá

Nếu ghi các hệ số của $1, x, x^2$ theo thứ tự, thì $p(x) = 1 + 2x + 0x^2$ tương ứng với $(1, 2, 0)$ và $q(x) = 3 - x + x^2$ tương ứng với $(3, -1, 1)$. Khi đó:

- Cộng hai đa thức $p + q$ chính là cộng từng thành phần: $(1, 2, 0) + (3, -1, 1) = (4, 1, 1)$.
- Nhân $p$ với $2$ chính là nhân từng thành phần với $2$: $2(1, 2, 0) = (2, 4, 0)$.

Nhìn sâu hơn, mọi lập luận ở các chương trước về tổ hợp tuyến tính, không gian sinh ($\operatorname{span}$) hay độc lập tuyến tính đều không cần biết "vector" trông như mũi tên hay bảng số ra sao; chúng chỉ dùng hai phép toán $u + v$ và $cv$ cùng tám quy tắc đại số quen thuộc của số thực. Vì vậy, thay vì chứng minh lại từng định lý cho $\mathbb{R}^n$, rồi cho ma trận, rồi cho đa thức, rồi cho hàm số, ta rút gọn tám quy tắc đó thành một định nghĩa duy nhất: *không gian vector*.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter01/vecto_2d.html?mode=add" title="Minh hoạ: hai phép toán của không gian vector ℝ²" description="Phép cộng và phép nhân với số luôn cho kết quả nằm lại trong ℝ²; thử các thẻ u + v và k·u." height="620px" %}

### Video ngắn: Không gian vector — Vượt khỏi mũi tên

{% include reel.html src="la-0501-vector-spaces.mp4" caption="Từ đa thức đến bộ số, 4 không gian quen thuộc, hai điều kiện đóng và 8 tiên đề, hoạt ảnh 3 phản ví dụ trong 2D và không gian số dương (0, +∞) (3 phút 12 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian vector).** Một *không gian vector* (trên $\mathbb{R}$) là một tập khác rỗng $V$ cùng hai phép toán: phép cộng $u + v \in V$ và phép nhân với số $c\,v \in V$ (với $u, v \in V$, $c \in \mathbb{R}$), thoả mãn tám tiên đề sau với mọi $u, v, w \in V$ và mọi $a, b \in \mathbb{R}$:

1. $u + v = v + u$ (giao hoán);
2. $(u + v) + w = u + (v + w)$ (kết hợp);
3. có phần tử $0 \in V$ với $v + 0 = v$ (vector không);
4. với mỗi $v \in V$ có $-v \in V$ với $v + (-v) = 0$ (phần tử đối);
5. $1 \cdot v = v$;
6. $a(bv) = (ab)v$;
7. $a(u + v) = au + av$;
8. $(a + b)v = av + bv$.

Các phần tử của $V$ gọi là *vector*.
</div>

Điều kiện "$u + v \in V$ và $cv \in V$" gọi là *tính đóng*: cộng hai phần tử trong $V$ hay nhân với một số thực không đưa ta ra khỏi $V$. Khi kiểm tra một tập có là không gian vector hay không, tính đóng và sự tồn tại của vector $0$ thường là chỗ dễ sai nhất.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Các hệ quả đầu tiên).** Trong mọi không gian vector $V$:

1. vector $0$ là duy nhất, và mỗi $v \in V$ có đúng một phần tử đối;
2. $0 \cdot v = 0$ với mọi $v \in V$;
3. $c \cdot 0 = 0$ với mọi $c \in \mathbb{R}$;
4. $(-1) v = -v$ với mọi $v \in V$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Nếu $0$ và $0'$ đều là vector không thì $0 = 0 + 0' = 0'$ (dùng tiên đề 3 và 1). Nếu $w$ và $w'$ đều là đối của $v$ thì

$$
w = w + 0 = w + (v + w') = (w + v) + w' = 0 + w' = w'.
$$

(2) Theo tiên đề 8, $0 \cdot v = (0 + 0) v = 0 \cdot v + 0 \cdot v$. Cộng hai vế với $-(0 \cdot v)$ và dùng tiên đề 2, 3, 4 được $0 = 0 \cdot v$.

(3) Tương tự, $c \cdot 0 = c(0 + 0) = c \cdot 0 + c \cdot 0$ theo tiên đề 7; cộng hai vế với $-(c \cdot 0)$ cho $0 = c \cdot 0$.

(4) Ta có $v + (-1)v = 1 \cdot v + (-1) v = (1 - 1) v = 0 \cdot v = 0$, nên $(-1)v$ là một phần tử đối của $v$, và theo (1) nó chính là $-v$.
</div>

Các hệ quả này trông hiển nhiên với $\mathbb{R}^n$, nhưng với những không gian có phép toán phi chuẩn, chúng mang thông tin thực sự: chẳng hạn ở Ví dụ 3 bên dưới, $0 \odot x = x^0 = 1$ đúng là "vector không" của $V$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bốn không gian quen thuộc).**

- $\mathbb{R}^n$ với phép cộng và nhân số theo từng thành phần. Tám tiên đề suy ra trực tiếp từ tính chất của số thực (Bài 01-01).
- $M_{m \times n}$, tập các ma trận cỡ $m \times n$, với phép cộng ma trận và nhân số (Bài 03-01). Vector $0$ là ma trận không $O_{m \times n}$.
- $P_n$, tập các đa thức bậc không quá $n$ (kèm đa thức $0$). Tổng hai đa thức bậc $\le n$ vẫn có bậc $\le n$, và nhân số không làm tăng bậc, nên hai phép toán đóng.
- $F(\mathbb{R})$, tập mọi hàm $f : \mathbb{R} \to \mathbb{R}$, với $(f + g)(x) = f(x) + g(x)$ và $(cf)(x) = c f(x)$. Vector $0$ là hàm hằng $0$. Mỗi tiên đề kiểm tra tại từng điểm $x$, nên quy về số thực.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Các phản ví dụ).**

- Tập đa thức có bậc *đúng bằng* $2$ không phải không gian vector: $(x^2 + 1) + (-x^2) = 1$ có bậc $0$. Phép cộng không đóng, và tập cũng không chứa đa thức $0$.
- Nửa mặt phẳng $H = \{(x, y) : x \ge 0\}$ đóng với phép cộng nhưng không đóng với nhân số: $(-1)(1, 0) = (-1, 0) \notin H$. Tiên đề 4 cũng bị vi phạm vì $(1, 0)$ không có phần tử đối trong $H$.
- Đường thẳng $x + y = 1$ trong $\mathbb{R}^2$ không chứa $(0, 0)$, nên vi phạm tiên đề 3 (với phép toán thông thường).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép toán lạ nhưng vẫn tạo thành không gian vector).** Lấy $V = \{x \in \mathbb{R} : x > 0\}$ với "phép cộng" $x \oplus y = xy$ và "nhân số" $c \odot x = x^c$. Kiểm tra các điều kiện chính:

- Tính đóng: với $x, y > 0$ và $c \in \mathbb{R}$, cả $xy > 0$ và $x^c > 0$ đều thuộc $V$.
- Vector không là số $1$: $x \oplus 1 = x \cdot 1 = x$.
- Phần tử đối của $x$ là $1/x$: $x \oplus (1/x) = x \cdot (1/x) = 1$.
- Tiên đề 8: $(a + b) \odot x = x^{a+b} = x^a x^b = (a \odot x) \oplus (b \odot x)$.

Cả tám tiên đề đều đúng, nên $V$ là một không gian vector. Lý do sâu xa: hàm $\ln$ biến $\oplus$ thành phép cộng thường và $\odot$ thành phép nhân thường, nên $V$ "giống hệt" $\mathbb{R}$ (Chương 6 gọi là đẳng cấu).
</div>

## 5. Ứng dụng

Trong xử lý tín hiệu và thị giác máy tính, không gian vector cho phép dùng chung một ngôn ngữ toán học cho dữ liệu rất khác nhau:

- **Âm thanh số:** Một đoạn âm thanh dài 1 giây lấy mẫu 44 100 lần là một vector trong $\mathbb{R}^{44100}$. Trộn hai bản nhạc là cộng hai vector, còn chỉnh âm lượng là nhân với một hằng số.
- **Ảnh số:** Một ảnh xám $640 \times 480$ là một phần tử của $M_{480 \times 640}$. Hiệu ứng chuyển cảnh mờ dần (cross-fade) giữa hai ảnh $A$ và $B$ là tổ hợp tuyến tính $(1 - t) A + t B$ với $t$ chạy từ $0$ tới $1$. Vì $M_{480 \times 640}$ là không gian vector, mọi công cụ của các chương sau như cơ sở, phép chiếu và phân rã đều áp dụng được ngay — ví dụ nén ảnh bằng SVD ở Chương 11.

## 6. Bài tập và mở rộng

### Hệ thống bài tập 5 tầng

**Tầng 1 — Nhận diện & Kiểm tra nhanh.** Tập $W = \{(x, y) \in \mathbb{R}^2 : y = x^2\}$ với phép cộng và nhân số thông thường trên $\mathbb{R}^2$ có phải là không gian vector không? Nếu không, hãy chỉ ra một điều kiện bị vi phạm.

<details markdown="1">
<summary>Đáp án</summary>

Không. Tập $W$ không đóng với phép cộng: $(1, 1) \in W$ và $(-1, 1) \in W$, nhưng $(1, 1) + (-1, 1) = (0, 2) \notin W$ (vì $2 \ne 0^2$). Ngoài ra, $2(1, 1) = (2, 2) \notin W$.

</details>

**Tầng 2 — Tính toán & Kỹ thuật cơ bản.** Trong không gian đa thức $P_2$, cho $p(x) = 2 - x + 3x^2$ và $q(x) = -1 + 4x - x^2$. Tính $3p - 2q$ và tìm đa thức $r(x) \in P_2$ sao cho $p(x) + 2r(x) = q(x)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $3p(x) - 2q(x) = (6 - 3x + 9x^2) - (-2 + 8x - 2x^2) = 8 - 11x + 11x^2$.
- $r(x) = \tfrac{1}{2}(q(x) - p(x)) = \tfrac{1}{2}(-3 + 5x - 4x^2) = -\tfrac{3}{2} + \tfrac{5}{2}x - 2x^2$.

</details>

**Tầng 3 — Phân tích & Liên kết khái niệm.** Trong Ví dụ 3, với $V = (0, +\infty)$, $x \oplus y = xy$ và $c \odot x = x^c$, hãy giải phương trình vector $(2 \odot x) \oplus 3 = 12$ trong $V$, rồi đối chiếu với việc lấy $\ln$ hai vế.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo định nghĩa phép toán trong $V$, $(2 \odot x) \oplus 3 = 3x^2 = 12 \implies x^2 = 4 \implies x = 2$ (vì $x > 0$). Khi lấy $\ln$ hai vế, phương trình trở thành $2\ln x + \ln 3 = \ln 12$, cho $\ln x = \tfrac{1}{2}\ln 4 = \ln 2$, tương ứng với phép giải phương trình tuyến tính $2u + b = c$ trong $\mathbb{R}$.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Chứng minh luật giản ước cho phép cộng trong mọi không gian vector $V$: nếu $u + w = v + w$ thì $u = v$. Ghi rõ từng tiên đề được sử dụng.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo tiên đề 4, tồn tại $-w \in V$ sao cho $w + (-w) = 0$. Cộng $-w$ vào bên phải hai vế của $u + w = v + w$:
$$
(u + w) + (-w) = (v + w) + (-w).
$$
Dùng tiên đề 2 (kết hợp): $u + (w + (-w)) = v + (w + (-w))$, tức $u + 0 = v + 0$. Cuối cùng dùng tiên đề 3 (vector không) suy ra $u = v$.

</details>

**Tầng 5 — Khám phá & Mở rộng (Tự nghiên cứu).** Hãy thiết kế một phép cộng $\oplus$ và phép nhân $\odot$ trên tập $V = (-1, 1)$ biến $V$ thành một không gian vector trên $\mathbb{R}$ bằng cách dùng song ánh $\tanh : \mathbb{R} \to (-1, 1)$ (tức truyền phép toán từ $\mathbb{R}$ sang $(-1, 1)$). Viết công thức tường minh của $x \oplus y$ (gợi ý: công thức cộng hàm $\tanh$) và xác định "vector không" của không gian mới này.

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tập nào sau đây là không gian vector với phép toán thông thường? (a) $\{(x, y, z) : z = 0\}$; (b) $\{(x, y) : xy \ge 0\}$; (c) tập các ma trận $2 \times 2$ có vết bằng 0.

<details>
<summary>Đáp án</summary>

(a) Có. (b) Không: $(1, 0) + (0, -1) = (1, -1)$ có $xy < 0$. (c) Có: vết của tổng là tổng các vết, vết của $cA$ là $c$ lần vết.

</details>

**Bài tập 2 (cơ bản).** Trong $F(\mathbb{R})$, vector $-f$ là hàm nào? Tập các hàm liên tục có là không gian vector không?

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

**Bài tập 6 (cơ bản).** Tập nào sau đây là không gian vector với phép toán thông thường? (a) $\{(x, y) \in \mathbb{R}^2 : x + 2y = 0\}$; (b) $\{p \in P_3 : p(1) = 0\}$; (c) $\{p \in P_3 : p(1) = 1\}$.

<details markdown="1">
<summary>Đáp án</summary>

(a) Có: đóng với cộng và nhân vô hướng, chứa $(0, 0)$. (b) Có: nếu $p(1) = q(1) = 0$ thì $(p + q)(1) = 0$ và $(cp)(1) = 0$. (c) Không: không chứa đa thức $0$ (vì $0(1) = 0 \ne 1$).

</details>

**Bài tập 7 (cơ bản).** Trong $M_{2 \times 2}$, cho $A = \begin{bmatrix} 1 & -2 \\ 3 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 4 \\ -1 & 2 \end{bmatrix}$. Tính $2A - 3B$ và tìm ma trận $X \in M_{2 \times 2}$ sao cho $2A + X = B$.

<details markdown="1">
<summary>Đáp án</summary>

$2A - 3B = \begin{bmatrix} 2 & -4 \\ 6 & 0 \end{bmatrix} - \begin{bmatrix} 0 & 12 \\ -3 & 6 \end{bmatrix} = \begin{bmatrix} 2 & -16 \\ 9 & -6 \end{bmatrix}$. Với $X = B - 2A = \begin{bmatrix} -2 & 8 \\ -7 & 2 \end{bmatrix}$.

</details>

**Bài tập 8 (vận dụng).** Trên $\mathbb{R}^2$, định nghĩa phép cộng $(x_1, y_1) \oplus (x_2, y_2) = (x_1 + x_2 + 1,\ y_1 + y_2 - 2)$ và phép nhân $c \odot (x, y) = (cx + c - 1,\ cy - 2c + 2)$. Tìm vector không $\mathbf{0}_\oplus$, phần tử đối của $(3, -1)$, và kiểm tra $0 \odot (3, -1) = \mathbf{0}_\oplus$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $(x, y) \oplus (e_1, e_2) = (x, y)$ suy ra $e_1 + 1 = 0$ và $e_2 - 2 = 0$, nên $\mathbf{0}_\oplus = (-1, 2)$. Phần tử đối của $(3, -1)$ thoả $(3 + x' + 1,\ -1 + y' - 2) = (-1, 2)$, suy ra $(-5, 5)$. Kiểm tra: $0 \odot (3, -1) = (-1, 2) = \mathbf{0}_\oplus$.

</details>

**Bài tập 9 (vận dụng).** Hai ảnh xám $2 \times 2$ là $I_1 = \begin{bmatrix} 40 & 100 \\ 60 & 180 \end{bmatrix}$ và $I_2 = \begin{bmatrix} 120 & 80 \\ 200 & 60 \end{bmatrix}$ được trộn theo công thức $I = 0{,}25 I_1 + 0{,}75 I_2$ trong $\mathbb{R}^{2 \times 2}$. Tính $I$ và giải thích vì sao tập các ma trận có phần tử thuộc $[0, 255]$ không là không gian vector, còn $\mathbb{R}^{2 \times 2}$ thì có.

<details markdown="1">
<summary>Đáp án</summary>

$I = \begin{bmatrix} 10 & 25 \\ 15 & 45 \end{bmatrix} + \begin{bmatrix} 90 & 60 \\ 150 & 45 \end{bmatrix} = \begin{bmatrix} 100 & 85 \\ 165 & 90 \end{bmatrix}$. Tập ảnh có giá trị trong $[0, 255]$ không đóng với nhân vô hướng âm hoặc vô hướng lớn (ví dụ $2I_1$ vượt quá $255$, $-I_1$ âm), nên ta nhúng ảnh vào không gian vector $\mathbb{R}^{2 \times 2}$ rồi mới cắt ngưỡng sau cùng.

</details>

**Bài tập 10 (nâng cao).** Chỉ dùng tám tiên đề của không gian vector (và tính chất số thực $1 + (-1) = 0$), hãy chứng minh $(-1)v = -v$ với mọi $v \in V$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $v + (-1)v = 1 \cdot v + (-1)v = (1 + (-1))v = 0 \cdot v = \mathbf{0}$ (dùng tiên đề 5, 8 và hệ quả $0 \cdot v = \mathbf{0}$). Vì phần tử đối của $v$ là duy nhất, suy ra $(-1)v = -v$.

</details>

**Bài tập 11 (nâng cao).** Giả sử $V$ là một không gian vector trên $\mathbb{R}$ và tồn tại vector $v \ne \mathbf{0}$ trong $V$. Chứng minh $V$ phải chứa vô hạn vector phân biệt.

<details markdown="1">
<summary>Đáp án</summary>

Xét tập $\{cv : c \in \mathbb{R}\} \subseteq V$. Nếu $c_1 v = c_2 v$ với $c_1 \ne c_2$ thì $(c_1 - c_2)v = \mathbf{0}$. Nhân hai vế với $(c_1 - c_2)^{-1}$ cho $v = \mathbf{0}$, mâu thuẫn. Do đó các vector $cv$ đều phân biệt khi $c$ chạy khắp $\mathbb{R}$, nên $V$ vô hạn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Không gian vector là tập khác rỗng có phép cộng và phép nhân với số thực, đóng với cả hai phép toán và thoả mãn tám tiên đề.
- Các ví dụ chuẩn gồm $\mathbb{R}^n$, $M_{m \times n}$, $P_n$ và $F(\mathbb{R})$; phản ví dụ thường vi phạm tính đóng hoặc không chứa vector $0$.
- Từ tám tiên đề suy ra tính duy nhất của $0$ và $-v$, cùng các đẳng thức $0 \cdot v = 0$, $c \cdot 0 = 0$ và $(-1)v = -v$.
</div>
