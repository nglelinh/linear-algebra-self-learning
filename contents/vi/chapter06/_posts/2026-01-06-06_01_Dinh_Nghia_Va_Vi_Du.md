---
layout: post
title: "Ánh xạ tuyến tính: định nghĩa và ví dụ"
chapter: '06'
order: 1
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Ánh xạ bảo toàn phép cộng và phép nhân số; ví dụ tuyến tính và phi tuyến; ánh xạ tuyến tính được xác định bởi ảnh của một cơ sở."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa ánh xạ tuyến tính và kiểm tra một ánh xạ có tuyến tính không;
- đưa ví dụ ánh xạ tuyến tính trên $\mathbb{R}^n$, đa thức, ma trận và các ví dụ phi tuyến;
- dùng tính chất $T(0) = 0$ để loại nhanh ánh xạ không tuyến tính;
- tính $T(v)$ từ ảnh của các vector cơ sở.

</div>

## 1. Bài toán mở đầu

Phép quay mặt phẳng $90^\circ$ quanh gốc biến $(x, y)$ thành $(-y, x)$. Quay tổng hai vector cũng như quay từng vector rồi cộng: hình bình hành tạo bởi $u, v$ quay nguyên khối, nên đường chéo $u + v$ quay theo. Kéo dài một vector gấp đôi rồi quay cũng như quay rồi kéo dài. Lưới tọa độ sau khi quay vẫn là lưới: các đường thẳng song song và cách đều vẫn song song và cách đều.

Ngược lại, phép $f(x, y) = (x^2, y)$ bẻ cong lưới: đường thẳng đứng $x = 1$ và $x = 2$ đi tới $x = 1$ và $x = 4$, không còn cách đều.

**Câu hỏi:** Điều kiện đại số nào nắm bắt chính xác tính chất "giữ lưới thẳng, song song và cách đều" này, để ta có thể phân biệt ngay một ánh xạ tuyến tính với một ánh xạ phi tuyến và xác định toàn bộ ánh xạ chỉ từ vài vector mẫu?

## 2. Trực giác và Khám phá

Để một phép biến đổi $T$ giữ nguyên cấu trúc lưới của không gian vector, nó phải tôn trọng hai phép toán tạo nên lưới: phép cộng (quy tắc hình bình hành) và phép nhân vô hướng (kéo giãn theo tỷ lệ). Khi $T(u + v) = T(u) + T(v)$ và $T(cv) = c\,T(v)$, mọi đường thẳng đi qua gốc được biến thành đường thẳng (hoặc co về gốc), mọi hình bình hành biến thành hình bình hành, và các vạch chia cách đều trên trục vẫn cách đều nhau sau phép biến đổi.

Ngược lại, nếu $T$ làm dịch chuyển gốc tọa độ ($T(0) \ne 0$) hoặc làm cong tỷ lệ (như $x \mapsto x^2$), quy tắc hình bình hành hoặc tính đồng nhất sẽ bị phá vỡ ngay. Hãy thử nghiệm trực tiếp trên lưới tọa độ dưới đây:

{% include interactive-frame.html path="interactives/chapter06/tuyen_tinh_hay_khong.html" title="Minh hoạ: ánh xạ tuyến tính và phi tuyến" description="Chọn T, kéo u, v để kiểm tra T(u + v) = T(u) + T(v); xem ma trận Jacobi của ánh xạ phi tuyến." height="660px" %}

### Video ngắn: Ánh xạ tuyến tính — Giữ nguyên lưới không gian

{% include reel.html src="la-0601-linear-maps-intro.mp4" caption="Phép quay 90° bảo toàn lưới và hình bình hành, phép tịnh tiến và bẻ cong phi tuyến (x², y), xác định toàn bộ ánh xạ từ ảnh của cơ sở, nguyên lý chồng chất sóng và kiểm chứng phép gập T(x, y) = (x, |y|) (3 phút 04 giây, có thuyết minh và phụ đề tiếng Việt)." %}

{% include living-textbook.html src="living_textbook_linear_transform.mp4" caption="Video Living Textbook (16:9, có thuyết minh tiếng Việt): Ánh xạ tuyến tính được xác định trọn vẹn từ ảnh của hai vectơ cơ sở chuẩn T(e₁), T(e₂) và biến lưới song song thành lưới song song cách đều." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ánh xạ tuyến tính).** Cho $V, W$ là các không gian vector. Ánh xạ $T : V \to W$ gọi là *tuyến tính* nếu với mọi $u, v \in V$ và mọi $c \in \mathbb{R}$:

1. $T(u + v) = T(u) + T(v)$;
2. $T(cv) = c\,T(v)$.

Khi $V = W$, $T$ còn gọi là một *toán tử tuyến tính* (hay phép biến đổi tuyến tính) trên $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $T$ tuyến tính thì $T(0) = 0$, $T(-v) = -T(v)$, và

$$
T(c_1 v_1 + \dots + c_k v_k) = c_1 T(v_1) + \dots + c_k T(v_k) .
$$

Ngược lại, nếu $T(au + bv) = aT(u) + bT(v)$ với mọi $a, b, u, v$ thì $T$ tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $T(0) = T(0 \cdot 0) = 0 \cdot T(0) = 0$ (Bài 05-01). $T(-v) = T((-1)v) = -T(v)$. Đẳng thức với $k$ vector chứng minh bằng quy nạp: $T(\sum_{i<k} c_i v_i + c_k v_k) = T(\sum_{i<k} c_i v_i) + c_k T(v_k)$. Chiều ngược lại: lấy $a = b = 1$ được điều kiện 1, lấy $b = 0$ được điều kiện 2.
</div>

"Ánh xạ tuyến tính biến tổ hợp tuyến tính thành tổ hợp tuyến tính với cùng hệ số" là cách nhớ ngắn nhất.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Xác định bởi ảnh của cơ sở).** Cho $\{b_1, \dots, b_n\}$ là cơ sở của $V$ và $w_1, \dots, w_n$ là các vector bất kỳ của $W$. Có đúng một ánh xạ tuyến tính $T : V \to W$ với $T(b_i) = w_i$ với mọi $i$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** *Duy nhất:* mỗi $v = \sum c_i b_i$, nên theo Định lý 1 buộc phải có $T(v) = \sum c_i w_i$. *Tồn tại:* định nghĩa $T(v) = \sum c_i w_i$ với $(c_i) = [v]_B$. Vì $[u + v]_B = [u]_B + [v]_B$ và $[cv]_B = c[v]_B$ (Bài 05-06), $T$ tuyến tính, và $T(b_i) = w_i$ vì $[b_i]_B = e_i$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tuyến tính).**

- Mọi ma trận $A$ cỡ $m \times n$ cho ánh xạ $T(x) = Ax$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$: $A(u + v) = Au + Av$, $A(cv) = cAv$ (Bài 03-01).
- Đạo hàm $D : P_3 \to P_2$, $D(p) = p'$.
- Tích phân $I : P_2 \to \mathbb{R}$, $I(p) = \int_0^1 p(x)\,dx$.
- Vết $\operatorname{tr} : M_{n \times n} \to \mathbb{R}$ và chuyển vị $A \mapsto A^T$ trên $M_{m \times n}$.
- Phép tính giá trị $p \mapsto p(2)$ từ $P_n$ vào $\mathbb{R}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (không tuyến tính).**

- Tịnh tiến $T(x, y) = (x + 1, y)$: $T(0, 0) = (1, 0) \ne 0$. Loại ngay.
- $f(x, y) = (x^2, y)$: $f(0) = 0$ nhưng $f(2 \cdot (1, 0)) = (4, 0) \ne 2 f(1, 0) = (2, 0)$.
- $g(x, y) = (xy, x)$: $g(1, 1) + g(1, 1) = (2, 2)$ nhưng $g(2, 2) = (4, 2)$.
- Định thức $\det : M_{2 \times 2} \to \mathbb{R}$: $\det(2I) = 4 \ne 2 \det I$. Định thức tuyến tính theo từng hàng (Bài 04-02) nhưng không tuyến tính theo cả ma trận.

Điều kiện $T(0) = 0$ là cần nhưng không đủ: $f$ và $g$ đều giữ gốc.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (tính $T(v)$ từ ảnh của cơ sở).** Ánh xạ tuyến tính $T : \mathbb{R}^2 \to \mathbb{R}^3$ có $T(1, 1) = (2, 0, 1)$ và $T(1, -1) = (0, 2, 1)$. Tính $T(5, 1)$.

Theo Bài 05-06, $(5, 1) = 3(1, 1) + 2(1, -1)$. Vậy

$$
T(5, 1) = 3(2, 0, 1) + 2(0, 2, 1) = (6, 4, 5) .
$$

Chỉ hai vector ảnh đã quyết định toàn bộ $T$ trên cả mặt phẳng.
</div>

## 5. Ứng dụng

Một hệ vật lý tuyến tính (mạch RLC, dầm đàn hồi biến dạng nhỏ, bộ lọc âm thanh) là một ánh xạ tuyến tính từ "đầu vào" sang "đầu ra". Tính tuyến tính chính là *nguyên lý chồng chất*: đáp ứng với tổng hai tín hiệu bằng tổng hai đáp ứng; tăng gấp đôi lực thì độ võng tăng gấp đôi. Nhờ đó kỹ sư chỉ cần đo đáp ứng với vài tín hiệu cơ bản (một cơ sở, như các sóng sin hoặc xung đơn vị) rồi suy ra đáp ứng với mọi tín hiệu, đúng như Định lý 2. Khi hệ bị đẩy quá xa (dầm võng lớn, loa bị méo tiếng), tính tuyến tính mất đi; khi đó người ta xấp xỉ hệ gần một điểm làm việc bằng ma trận Jacobi (khóa Giải tích).

## 6. Bài tập và mở rộng

**Bậc 1 — Nhận biết & Tính toán trực tiếp**

1. Kiểm tra ánh xạ $T : \mathbb{R}^3 \to \mathbb{R}^2$ cho bởi $T(x, y, z) = (3x - y, 2z + x)$ có tuyến tính không, và tính $T(2, -1, 4)$.
2. Biết $T : \mathbb{R}^2 \to \mathbb{R}^2$ tuyến tính thoả $T(1, 0) = (2, -3)$ và $T(0, 1) = (1, 4)$. Tính $T(-3, 2)$.

<details markdown="1">
<summary>Đáp án</summary>

1. $T$ tuyến tính vì $T(x, y, z) = \begin{bmatrix} 3 & -1 & 0 \\ 1 & 0 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \end{bmatrix}$. $T(2, -1, 4) = (7, 10)$.
2. $T(-3, 2) = -3T(1, 0) + 2T(0, 1) = (-6 + 2,\, 9 + 8) = (-4, 17)$.

</details>

**Bậc 2 — Hiểu bản chất & Giải thích**

3. Giải thích vì sao phép chiếu $T(x, y) = (x, |y|)$ thoả mãn $T(0, 0) = (0, 0)$ và $T(c(x, y)) = c\,T(x, y)$ với mọi $c \ge 0$, nhưng vẫn không phải là ánh xạ tuyến tính.

<details markdown="1">
<summary>Đáp án</summary>

Với $c = -1$ và $v = (0, 1)$, $T(-v) = T(0, -1) = (0, 1) \ne -T(0, 1) = (0, -1)$. Hơn nữa, $T((0, 1) + (0, -1)) = (0, 0) \ne T(0, 1) + T(0, -1) = (0, 2)$.

</details>

**Bậc 3 — Vận dụng & Kết nối**

4. Cho $T : P_2 \to \mathbb{R}^2$ tuyến tính với $T(1) = (1, 2)$, $T(x) = (0, -1)$, $T(x^2) = (3, 1)$. Tính $T(4 - 2x + x^2)$ và tìm một đa thức $p \in P_2$ sao cho $T(p) = (0, 0)$ với $p \ne 0$.

<details markdown="1">
<summary>Đáp án</summary>

$T(4 - 2x + x^2) = 4(1, 2) - 2(0, -1) + (3, 1) = (7, 11)$. Đặt $p = a + bx + cx^2$, $T(p) = (a + 3c, 2a - b + c) = (0, 0)$. Chọn $c = 1 \implies a = -3, b = -5$, tức $p(x) = -3 - 5x + x^2$.

</details>

**Bậc 4 — Chứng minh & Phân tích**

5. Cho $T : V \to W$ là ánh xạ tuyến tính. Chứng minh rằng nếu $S \subseteq V$ là một không gian con của $V$ thì ảnh $T(S) = \{T(s) : s \in S\}$ là một không gian con của $W$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

$0_V \in S \implies 0_W = T(0_V) \in T(S)$. Với mọi $w_1, w_2 \in T(S)$ và $a, b \in \mathbb{R}$, tồn tại $s_1, s_2 \in S$ sao cho $w_1 = T(s_1)$, $w_2 = T(s_2)$. Khi đó $aw_1 + bw_2 = aT(s_1) + bT(s_2) = T(as_1 + bs_2) \in T(S)$ vì $as_1 + bs_2 \in S$.

</details>

**Bậc 5 — Thử thách & Mở rộng**

6. Tập hợp tất cả các ánh xạ tuyến tính từ $\mathbb{R}^2$ vào $\mathbb{R}^3$, ký hiệu $\mathcal{L}(\mathbb{R}^2, \mathbb{R}^3)$, có lập thành một không gian vector với phép cộng từng điểm $(T + S)(v) = T(v) + S(v)$ và phép nhân vô hướng $(cT)(v) = c\,T(v)$ không? Nếu có, hãy dự đoán số chiều và tìm một cơ sở của nó.

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Ánh xạ nào tuyến tính? (a) $T(x, y) = (2x - y, 3y)$; (b) $T(x, y) = (x, y + 2)$; (c) $T(x, y) = (\lvert x \rvert, y)$; (d) $T(x, y, z) = x + y + z$.

<details>
<summary>Đáp án</summary>

(a) Có. (b) Không, $T(0) \ne 0$. (c) Không: $T(-1, 0) = (1, 0) \ne -T(1, 0)$. (d) Có.

</details>

**Bài tập 2 (cơ bản).** Chứng minh $T(p) = p(0) + p'(0)$ là ánh xạ tuyến tính từ $P_2$ vào $\mathbb{R}$.

<details>
<summary>Đáp án</summary>

$(ap + bq)(0) = ap(0) + bq(0)$ và $(ap + bq)'(0) = ap'(0) + bq'(0)$; cộng lại.

</details>

**Bài tập 3 (vận dụng).** $T : \mathbb{R}^2 \to \mathbb{R}^2$ tuyến tính, $T(1, 2) = (3, 1)$, $T(0, 1) = (1, 1)$. Tìm $T(1, 0)$ và $T(x, y)$.

<details>
<summary>Đáp án</summary>

$(1, 0) = (1, 2) - 2(0, 1)$, nên $T(1, 0) = (1, -1)$. $T(x, y) = xT(1,0) + yT(0,1) = (x + y,\ -x + y)$.

</details>

**Bài tập 4 (vận dụng).** Có ánh xạ tuyến tính $T : \mathbb{R}^2 \to \mathbb{R}^2$ nào với $T(1, 1) = (1, 0)$, $T(2, 2) = (0, 1)$ không?

<details>
<summary>Đáp án</summary>

Không: phải có $T(2, 2) = 2T(1, 1) = (2, 0)$. Định lý 2 cần các vector $b_i$ là cơ sở.

</details>

**Bài tập 5 (nâng cao).** Chứng minh: nếu $T$ tuyến tính và $v_1, \dots, v_k$ phụ thuộc tuyến tính thì $T(v_1), \dots, T(v_k)$ phụ thuộc tuyến tính. Điều ngược lại có đúng không?

<details>
<summary>Đáp án</summary>

Áp dụng $T$ vào một quan hệ $\sum c_i v_i = 0$ không tầm thường được $\sum c_i T(v_i) = 0$. Ngược lại sai: với $T = 0$, ảnh của mọi họ đều phụ thuộc.

</details>

**Bài tập 6 (cơ bản).** Ánh xạ nào sau đây là tuyến tính? (a) $T(x, y) = (x + 2y,\ 3x - y)$; (b) $S(x, y) = (xy,\ x + y)$; (c) $R : M_{2 \times 2} \to M_{2 \times 2}$ cho bởi $R(A) = A + A^T$.

<details markdown="1">
<summary>Đáp án</summary>

(a) Tuyến tính. (b) Không: $S(2, 2) = (4, 4) \ne 2S(1, 1) = (2, 4)$. (c) Tuyến tính: $(cA + B) + (cA + B)^T = c(A + A^T) + (B + B^T)$.

</details>

**Bài tập 7 (cơ bản).** Xét ánh xạ $T : P_2 \to P_2$ cho bởi $T(p)(x) = p(x + 1) - p(x)$. Chứng minh $T$ tuyến tính và tính $T(1)$, $T(x)$, $T(x^2)$.

<details markdown="1">
<summary>Đáp án</summary>

$T(ap + bq)(x) = (ap + bq)(x + 1) - (ap + bq)(x) = aT(p)(x) + bT(q)(x)$, nên $T$ tuyến tính. Ta có $T(1) = 0$, $T(x) = (x + 1) - x = 1$, $T(x^2) = (x + 1)^2 - x^2 = 2x + 1$.

</details>

**Bài tập 8 (vận dụng).** Cho $T : \mathbb{R}^3 \to \mathbb{R}^2$ là ánh xạ tuyến tính thoả $T(1, 0, 1) = (2, -1)$, $T(0, 1, 1) = (1, 3)$, $T(0, 0, 1) = (0, 2)$. Tìm công thức của $T(x, y, z)$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $e_3 = (0, 0, 1)$, $e_1 = (1, 0, 1) - e_3$, $e_2 = (0, 1, 1) - e_3$. Do đó $T(e_3) = (0, 2)$, $T(e_1) = (2, -3)$, $T(e_2) = (1, 1)$. Suy ra $T(x, y, z) = x(2, -3) + y(1, 1) + z(0, 2) = (2x + y,\ -3x + y + 2z)$.

</details>

**Bài tập 9 (vận dụng).** Trong một mạch điện tuyến tính (nguyên lý chồng chất), tín hiệu vào $u_1$ cho đầu ra $y_1 = (2, 4, -2)$ và $u_2$ cho đầu ra $y_2 = (-1, 3, 5)$. Đầu vào $3u_1 - 2u_2$ cho đầu ra nào? Vì sao mạch chỉnh lưu $y = \max(u, 0)$ không thoả nguyên lý chồng chất?

<details markdown="1">
<summary>Đáp án</summary>

Theo tính tuyến tính, đầu ra là $3y_1 - 2y_2 = (6 + 2,\ 12 - 6,\ -6 - 10) = (8, 6, -16)$. Mạch chỉnh lưu không thoả tính đồng nhất với số âm: với $u = 1$, $\max(-u, 0) = 0 \ne -\max(u, 0) = -1$.

</details>

**Bài tập 10 (vận dụng).** Cho $T : \mathbb{R}^n \to \mathbb{R}$ là một phiếm hàm tuyến tính. Chứng minh tồn tại duy nhất vector $a \in \mathbb{R}^n$ sao cho $T(x) = a \cdot x$ với mọi $x \in \mathbb{R}^n$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $a_i = T(e_i)$ và $a = (a_1, \dots, a_n)$. Với mọi $x = \sum_{i=1}^n x_i e_i$, tính tuyến tính cho $T(x) = \sum_{i=1}^n x_i T(e_i) = \sum_{i=1}^n a_i x_i = a \cdot x$. Nếu $a \cdot x = a' \cdot x$ với mọi $x$, chọn $x = e_i$ suy ra $a_i = a'_i$, nên $a$ duy nhất.

</details>

**Bài tập 11 (nâng cao).** Chứng minh ánh xạ $T : V \to W$ là tuyến tính khi và chỉ khi $T(cu + v) = cT(u) + T(v)$ với mọi $u, v \in V$ và mọi vô hướng $c \in \mathbb{R}$.

<details markdown="1">
<summary>Đáp án</summary>

Chiều thuận hiển nhiên vì $T(cu + v) = T(cu) + T(v) = cT(u) + T(v)$. Chiều đảo: chọn $c = 1$ được $T(u + v) = T(u) + T(v)$; chọn $v = \mathbf{0}$ (trước hết với $c = 0, u = v = \mathbf{0}$ suy ra $T(\mathbf{0}) = T(\mathbf{0}) + T(\mathbf{0}) \implies T(\mathbf{0}) = \mathbf{0}$) được $T(cu) = cT(u)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $T$ tuyến tính khi $T(au + bv) = aT(u) + bT(v)$; khi đó $T(0) = 0$.
- Ví dụ: $x \mapsto Ax$, đạo hàm, tích phân, vết, chuyển vị. Phản ví dụ: tịnh tiến, bình phương, định thức.
- Một ánh xạ tuyến tính được xác định duy nhất bởi ảnh của một cơ sở, và các ảnh đó chọn tuỳ ý được.
</div>
