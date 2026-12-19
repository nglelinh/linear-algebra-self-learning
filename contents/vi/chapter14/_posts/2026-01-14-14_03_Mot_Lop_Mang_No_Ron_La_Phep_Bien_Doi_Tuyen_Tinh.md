---
layout: post
title: "Một lớp mạng nơ-ron là phép biến đổi tuyến tính"
chapter: '14'
order: 3
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Một lớp mạng là y = σ(Wx + b): phép biến đổi afin rồi hàm kích hoạt. Không có σ, chồng bao nhiêu lớp vẫn chỉ là một ma trận; ReLU giúp mạng giải được bài XOR."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một lớp mạng nơ-ron $y = \sigma(Wx + b)$ và dạng theo lô $\sigma(XW^T + \mathbf{1}b^T)$, đếm số tham số;
- chứng minh rằng chồng các lớp tuyến tính (không có hàm kích hoạt) vẫn là một phép biến đổi afin;
- giải thích bằng hình học vai trò của hàm kích hoạt, qua ví dụ XOR;
- tính gradient của mất mát theo $W$ dưới dạng tích ngoài.

</div>

## 1. Bài toán mở đầu

Bài toán XOR: bốn điểm $(0, 0)$ và $(1, 1)$ có nhãn $0$, còn $(1, 0)$ và $(0, 1)$ có nhãn $1$. Không có đường thẳng nào tách được hai nhóm này, nên mọi mô hình tuyến tính $w^Tx + c$ (kèm ngưỡng) đều thất bại. Tuy nhiên, một mạng nơ-ron chỉ có **hai nơ-ron ẩn** lại giải được trọn vẹn bài toán này — miễn là ta giữ lại một hàm kích hoạt phi tuyến nhỏ bé.

**Câu hỏi:** Vì sao thiếu hàm kích hoạt phi tuyến thì dù chồng bao nhiêu lớp mạng cũng vô ích, và chính xác thì hàm kích hoạt như ReLU đã "bẻ cong" không gian như thế nào?

## 2. Trực giác và Khám phá

Về hình học, phần tuyến tính–afin $Wx + b$ biến lưới ô vuông thành lưới hình bình hành (Bài 06-06): nó chỉ có thể xoay, co giãn, trượt và dịch chuyển, chứ không bao giờ bẻ cong được một đường thẳng. Nếu ghép hai lớp afin liên tiếp mà không có hàm kích hoạt ở giữa, kết quả vẫn là một phép biến đổi afin duy nhất.

Hàm kích hoạt $\operatorname{ReLU}(t) = \max(t, 0)$ đóng vai trò như một thao tác "gập giấy": nó giữ nguyên phần dương và ép mọi tọa độ âm về $0$. Khi xen kẽ các phép biến đổi afin với các bước gập ReLU, không gian bị gấp lại nhiều lần cho đến khi hai nhóm điểm đan xen (như XOR) trở nên tách được bằng một đường thẳng ở lớp cuối.

{% include interactive-frame.html path="interactives/chapter14/lop_no_ron.html" title="Minh hoạ: một lớp mạng nơ-ron bẻ cong mặt phẳng" description="Kéo W, b và chọn hàm kích hoạt để xem lưới biến đổi ra sao." height="660px" %}

### Video ngắn: Một lớp mạng nơ-ron bẻ cong lưới tọa độ

{% include reel.html src="layer-warps-grid.mp4" caption="XOR: hai điểm nhãn 0 và hai điểm nhãn 1, không đường thẳng nào tách được. Bước 1, phần afin x ↦ Wx + b với W = [1 1; 1 1], b = (0; −1): lưới bị ép dẹp về một đường vì W có hạng 1. Bước 2, ReLU = max(t, 0): không gian bị gập lại. Trong không gian ẩn h, đường thẳng h₁ − 2h₂ = 1/2 tách được hai nhãn. Bỏ ReLU thì chỉ còn phép afin. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa (Một lớp kết nối đầy đủ).** Một **lớp kết nối đầy đủ** (fully connected layer) từ $\mathbb{R}^n$ sang $\mathbb{R}^m$ là ánh xạ

$$
x \mapsto \sigma(Wx + b), \qquad W \in \mathbb{R}^{m \times n},\ b \in \mathbb{R}^m,
$$

trong đó **hàm kích hoạt** $\sigma$ tác động lên từng thành phần, chẳng hạn $\operatorname{ReLU}(t) = \max(t, 0)$ hoặc $\tanh t$. Hàng $i$ của $W$ cùng với $b_i$ là trọng số của **nơ-ron** thứ $i$.
</div>

Phần $x \mapsto Wx + b$ là một phép biến đổi **afin** (tuyến tính $W$ theo Chương 06 rồi tịnh tiến $b$; có thể gộp thành $\begin{bmatrix} W & b \end{bmatrix}\begin{bmatrix} x \\ 1 \end{bmatrix}$ theo Bài 12-01). Lớp này có $mn + m$ tham số; ví dụ một lớp từ ảnh $28 \times 28 = 784$ điểm ảnh sang $128$ nơ-ron có $784 \cdot 128 + 128 = 100\,480$ tham số.

**Dạng theo lô.** Với ma trận dữ liệu $X \in \mathbb{R}^{N \times n}$ (hàng là mẫu, Bài 14-01), cả lô được tính một lần: $H = \sigma(XW^T + \mathbf{1}b^T) \in \mathbb{R}^{N \times m}$. Thư viện như PyTorch lưu sẵn $W^T$ và cộng $b$ theo cơ chế broadcasting (Bài 14-05).

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hợp các lớp afin).** Hợp của các phép biến đổi afin là một phép biến đổi afin:

$$
W_2(W_1x + b_1) + b_2 = (W_2W_1)x + (W_2b_1 + b_2).
$$

Hơn nữa, nếu $W_1 \in \mathbb{R}^{k \times n}$ thì $\operatorname{rank}(W_2W_1) \le k$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đẳng thức có được bằng cách khai triển trực tiếp. Ảnh của $W_2W_1$ nằm trong ảnh của $W_2$ áp lên $\operatorname{Col}(W_1) \subseteq \mathbb{R}^k$, một không gian có chiều $\le k$, nên $\operatorname{rank}(W_2W_1) \le k$ (Bài 05-05). $\blacksquare$
</div>

Vậy một mạng sâu mười lớp không có $\sigma$ vẫn chỉ biểu diễn được hàm afin, tức chỉ vẽ được biên quyết định thẳng; và một lớp ẩn hẹp $k$ nơ-ron còn ép hàm đó có hạng $\le k$ (ý tưởng của bộ tự mã hóa tuyến tính, tương đương PCA, Bài 11-05).

**Gradient theo ma trận trọng số.** Với $z = Wx + b$ và $\delta = \partial L/\partial z \in \mathbb{R}^m$ (truyền ngược từ các lớp sau), vì $z_i = \sum_j W_{ij}x_j + b_i$ nên:

$$
\frac{\partial L}{\partial W} = \delta\, x^T, \qquad \frac{\partial L}{\partial b} = \delta, \qquad \frac{\partial L}{\partial x} = W^T\delta.
$$

Gradient theo $W$ là một **tích ngoài** (ma trận hạng $\le 1$); với một lô, $\partial L/\partial W = \Delta^TX$ là tổng các tích ngoài. Lan truyền ngược qua lớp chính là nhân với **ma trận chuyển vị** $W^T$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bài toán XOR bằng hai nơ-ron ReLU).** Lấy

$$
W = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}, \quad b = \begin{bmatrix} 0 \\ -1 \end{bmatrix}, \quad h = \operatorname{ReLU}(Wx + b), \quad \hat y = h_1 - 2h_2.
$$

| $x$ | $Wx + b$ | $h$ | $\hat y$ |
|---|---|---|---|
| $(0, 0)$ | $(0, -1)$ | $(0, 0)$ | $0$ |
| $(1, 0)$ | $(1, 0)$ | $(1, 0)$ | $1$ |
| $(0, 1)$ | $(1, 0)$ | $(1, 0)$ | $1$ |
| $(1, 1)$ | $(2, 1)$ | $(2, 1)$ | $0$ |

Lớp ẩn đưa bốn điểm về ba điểm $(0, 0)$, $(1, 0)$, $(2, 1)$ trong không gian $h$, và ở đó đường thẳng $h_1 - 2h_2 = \tfrac12$ tách được hai nhãn. Bỏ ReLU thì $\hat y = (x_1 + x_2) - 2(x_1 + x_2 - 1) = 2 - x_1 - x_2$, cho $2, 1, 1, 0$: sai ở $(0, 0)$.
</div>

## 5. Ứng dụng

**Lớp chiếu trong Transformer.** Trong một Transformer (khóa Học sâu, Chương 07), mỗi token là vector $x \in \mathbb{R}^d$ được nhân với ba ma trận học được $W_Q, W_K, W_V$ để tạo các vector truy vấn, khóa và giá trị. Điểm chú ý giữa hai token là tích vô hướng $q_i^Tk_j$ (Bài 14-01), và đầu ra là tổ hợp tuyến tính của các vector giá trị. Các mô hình ngôn ngữ lớn có hàng tỉ tham số nằm chủ yếu trong các ma trận $W$ như vậy; kỹ thuật tinh chỉnh LoRA chỉ học thêm một ma trận hạng thấp $\Delta W = BA$ (Bài 11-03) cho mỗi lớp.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho lớp $y = \operatorname{ReLU}(Wx + b)$ với $W = \begin{bmatrix} 2 & -1 \\ 0 & 3 \end{bmatrix}$, $b = \begin{bmatrix} -1 \\ -4 \end{bmatrix}$, và $x = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$. Tính đầu ra $y$ và đếm số tham số của lớp này.

<details markdown="1">
<summary>Đáp án</summary>

$Wx + b = \begin{bmatrix} 2(1) - 1(1) - 1 \\ 0(1) + 3(1) - 4 \end{bmatrix} = \begin{bmatrix} 0 \\ -1 \end{bmatrix} \implies y = \operatorname{ReLU}(0, -1)^T = (0, 0)^T$. Số tham số là $2 \cdot 2 + 2 = 6$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Một mạng có kiến trúc $100 \xrightarrow{\text{tuyến tính}} 5 \xrightarrow{\text{tuyến tính}} 100$ (không có hàm kích hoạt). Biến đổi tổng hợp của mạng là một ma trận $M \in \mathbb{R}^{100 \times 100}$. Hạng tối đa của $M$ là bao nhiêu, và điều này liên hệ thế nào với phép nén dữ liệu?

<details markdown="1">
<summary>Đáp án</summary>

Theo Định lý 1, vì lớp giữa chỉ có $5$ nơ-ron nên $\operatorname{rank}(M) \le 5$. Đầu ra của mạng bị ép phải nằm trong một không gian con tối đa $5$ chiều của $\mathbb{R}^{100}$ — tương tự phép chiếu lên không gian con $5$ chiều trong PCA.

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng với một lô gồm $N$ mẫu xếp thành $X \in \mathbb{R}^{N \times n}$ và $Z = XW^T + \mathbf{1}b^T \in \mathbb{R}^{N \times m}$, nếu $\Delta = \frac{\partial L}{\partial Z} \in \mathbb{R}^{N \times m}$ thì gradient theo $W$ là $\frac{\partial L}{\partial W} = \Delta^T X$.

<details markdown="1">
<summary>Đáp án</summary>

Theo quy tắc dây chuyền, $\frac{\partial L}{\partial W_{ij}} = \sum_{k=1}^N \frac{\partial L}{\partial Z_{kj}} \frac{\partial Z_{kj}}{\partial W_{ij}}$. Vì $Z_{kj} = \sum_{r=1}^n X_{kr} W_{jr} + b_j$ (chú ý $W^T_{rj} = W_{jr}$), $\frac{\partial Z_{kj}}{\partial W_{ij}}$ khác $0$ chỉ khi $j = i$? Khoan: ở đây $Z_{ki} = \sum_r X_{kr} W_{ir} + b_i$, nên $\frac{\partial Z_{ki}}{\partial W_{ij}} = X_{kj}$, còn $\frac{\partial Z_{kl}}{\partial W_{ij}} = 0$ nếu $l \neq i$. Vậy
$$\frac{\partial L}{\partial W_{ij}} = \sum_{k=1}^N \Delta_{ki} X_{kj} = (\Delta^T X)_{ij}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** So sánh hàm kích hoạt $\operatorname{ReLU}(t) = \max(t, 0)$ với hàm tuyến tính $\sigma(t) = t$ và hàm $\tanh(t)$ về hai mặt: (a) tính phi tuyến để giải bài toán XOR, và (b) đạo hàm khi lan truyền ngược cho $t > 0$ và $t < 0$.

<details markdown="1">
<summary>Đáp án</summary>

- (a) $\sigma(t) = t$ là tuyến tính nên không thể giải XOR; cả $\operatorname{ReLU}$ và $\tanh$ đều phi tuyến và giải được XOR.
- (b) Với $t > 0$, đạo hàm của $\operatorname{ReLU}$ bằng $1$ (truyền nguyên vẹn gradient, không bị suy giảm qua nhiều lớp), trong khi $\tanh'(t) \to 0$ khi $|t|$ lớn (dễ gây triệt tiêu gradient). Ngược lại, với $t < 0$, đạo hàm $\operatorname{ReLU}$ bằng $0$ (có thể làm "chết nơ-ron" nếu luôn âm).

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Trong kỹ thuật tinh chỉnh LoRA (Low-Rank Adaptation), thay vì cập nhật toàn bộ ma trận trọng số lớn $W_0 \in \mathbb{R}^{4096 \times 4096}$, người ta giữ nguyên $W_0$ và chỉ học $W = W_0 + BA$ với $B \in \mathbb{R}^{4096 \times 8}$, $A \in \mathbb{R}^{8 \times 4096}$. Hãy tính tỷ lệ giảm số tham số cần huấn luyện và giải thích ý nghĩa của hạng $r = 8$.

---

**Luyện tập thêm.** Các bài tập dưới đây rèn luyện việc gộp lớp tuyến tính, đếm tham số, tính gradient và hiểu tác dụng của hàm kích hoạt.

**Bài tập 1.** Hai lớp tuyến tính $W_1 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$, $b_1 = (1, 0)$ và $W_2 = \begin{bmatrix} 1 & -1 \end{bmatrix}$, $b_2 = 3$. Viết hợp của chúng thành một lớp duy nhất.

<details>
<summary>Đáp án</summary>

$W_2W_1 = \begin{bmatrix} 1 & 1 \end{bmatrix}$, $W_2b_1 + b_2 = 1 + 3 = 4$. Hợp là $x \mapsto x_1 + x_2 + 4$.

</details>

**Bài tập 2.** Một mạng $784 \to 256 \to 64 \to 10$ (ba lớp kết nối đầy đủ có hệ số tự do) có bao nhiêu tham số? Nếu bỏ mọi hàm kích hoạt, hàm tương đương có hạng tối đa bao nhiêu?

<details>
<summary>Đáp án</summary>

$784 \cdot 256 + 256 = 200\,960$; $256 \cdot 64 + 64 = 16\,448$; $64 \cdot 10 + 10 = 650$; tổng $218\,058$. Không có kích hoạt, mạng là $x \mapsto W_3W_2W_1x + c$ với ma trận $10 \times 784$ hạng $\le \min(784, 256, 64, 10) = 10$ (ở đây giới hạn bởi số đầu ra).

</details>

**Bài tập 3.** Kiểm tra lại Ví dụ 1 với $\hat y = h_1 - 2h_2$ và cho biết vì sao không thể dùng $\sigma(t) = t$ (hàm đồng nhất) để giải XOR, dù chọn $W, b$ và lớp ra thế nào.

<details>
<summary>Đáp án</summary>

Bảng ở Ví dụ 1 cho $0, 1, 1, 0$. Với $\sigma$ đồng nhất, theo Định lý 1 mạng là hàm afin $f(x) = a^Tx + c$. Khi đó $f(0,0) + f(1,1) = 2c + a_1 + a_2 = f(1,0) + f(0,1)$, nên không thể có vế trái bằng $0 + 0$ và vế phải bằng $1 + 1$.

</details>

**Bài tập 4.** Với $L = \tfrac12\lVert Wx - t \rVert^2$, chứng minh $\partial L/\partial W = (Wx - t)x^T$ và giải thích vì sao một bước hạ gradient trên một mẫu chỉ thay đổi $W$ bằng một ma trận hạng $1$.

<details>
<summary>Đáp án</summary>

Ở đây $z = Wx$, $\delta = \partial L/\partial z = Wx - t$, nên $\partial L/\partial W = \delta x^T$. Bước cập nhật $W \leftarrow W - \eta\,\delta x^T$ cộng vào $W$ một tích ngoài $u v^T$, có hạng $\le 1$.

</details>

**Bài tập 5.** Tính đầu ra $y = \operatorname{ReLU}(Wx + b)$ với $W = \begin{bmatrix} 1 & -2 \\ -1 & 1 \\ 2 & 1 \end{bmatrix}$, $b = \begin{bmatrix} 1 \\ 0 \\ -3 \end{bmatrix}$ và $x = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

$Wx + b = \begin{bmatrix} 2 - 2 + 1 \\ -2 + 1 + 0 \\ 4 + 1 - 3 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}$. Áp dụng $\operatorname{ReLU}(t) = \max(0, t)$ theo từng thành phần được $y = (1, 0, 2)^T$.

</details>

**Bài tập 6.** Gộp ba lớp tuyến tính (không hệ số tự do, không hàm kích hoạt) $W_1 = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $W_2 = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$, $W_3 = \begin{bmatrix} 1 & 0 \end{bmatrix}$ thành một ma trận trọng số duy nhất $W_{\text{eff}} = W_3 W_2 W_1$.

<details markdown="1">
<summary>Đáp án</summary>

$W_2 W_1 = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$, nên $W_{\text{eff}} = W_3(W_2 W_1) = \begin{bmatrix} 2 & 1 \end{bmatrix}$. Mạng $3$ lớp này tương đương với hàm tuyến tính $x \mapsto 2x_1 + x_2$.

</details>

**Bài tập 7.** Một mạng $2$ lớp xử lý theo lô kích thước $B = 32$, chiều đầu vào $d = 128$, lớp ẩn $h = 64$, đầu ra $m = 10$ theo công thức $H = \operatorname{ReLU}(XW_1^T + \mathbf{1}b_1^T)$ và $Y = HW_2^T + \mathbf{1}b_2^T$. Nêu kích thước của từng ma trận/vector $X, W_1, b_1, H, W_2, b_2, Y$ và tổng số tham số học được.

<details markdown="1">
<summary>Đáp án</summary>

- Kích thước: $X: 32 \times 128$; $W_1: 64 \times 128$; $b_1: 64$; $H: 32 \times 64$; $W_2: 10 \times 64$; $b_2: 10$; $Y: 32 \times 10$.
- Tổng số tham số: $(64 \cdot 128 + 64) + (10 \cdot 64 + 10) = 8256 + 650 = 8906$.

</details>

**Bài tập 8.** Với một lớp tuyến tính $z = Wx + b$ và hàm mất mát $L(z)$, lan truyền ngược cho $\frac{\partial L}{\partial W} = \delta x^T$, $\frac{\partial L}{\partial b} = \delta$, $\frac{\partial L}{\partial x} = W^T \delta$, trong đó $\delta = \frac{\partial L}{\partial z}$. Kiểm tra sự tương thích kích thước của cả ba biểu thức khi $W \in \mathbb{R}^{m \times d}$, $x \in \mathbb{R}^d$, $\delta \in \mathbb{R}^m$.

<details markdown="1">
<summary>Đáp án</summary>

- $\delta x^T$: $(m \times 1)(1 \times d) = m \times d$, khớp đúng kích thước của $W$.
- $\delta$: $m \times 1$, khớp kích thước của $b$.
- $W^T \delta$: $(d \times m)(m \times 1) = d \times 1$, khớp kích thước của $x$.

</details>

**Bài tập 9.** Xét hàm $1$ chiều tạo bởi mạng ReLU $1$ lớp ẩn gồm $2$ nơ-ron: $f(x) = \operatorname{ReLU}(x) - 2\operatorname{ReLU}(x - 1)$. Viết biểu thức của $f(x)$ trên từng khoảng $x < 0$, $0 \le x < 1$, và $x \ge 1$; chỉ ra các điểm "gấp khúc" của không gian.

<details markdown="1">
<summary>Đáp án</summary>

- $x < 0$: $f(x) = 0$.
- $0 \le x < 1$: $f(x) = x$.
- $x \ge 1$: $f(x) = x - 2(x - 1) = 2 - x$.
Hai điểm gấp khúc là $x = 0$ và $x = 1$ (nơi đầu vào của từng nơ-ron ReLU bằng $0$), giúp mạng $1$ lớp ẩn tạo được hình tam giác không đơn điệu.

</details>

**Bài tập 10 (nâng cao).** Trong lan truyền ngược qua một lớp có $W \in \mathbb{R}^{m \times d}$ ($m \ge d$) với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_d > 0$, gradient truyền về lớp trước là $\nabla_x L = W^T \delta$. Chứng minh rằng nếu $\delta \in \operatorname{Col}(W)$ thì $\sigma_d \|\delta\|_2 \le \|W^T \delta\|_2 \le \sigma_1 \|\delta\|_2$, và giải thích vì sao qua $L$ lớp sâu, $\sigma_1 \ll 1$ hoặc $\sigma_1 \gg 1$ gây ra triệt tiêu hoặc bùng nổ gradient.

<details markdown="1">
<summary>Đáp án</summary>

Viết SVD $W = U\Sigma V^T$, nên $W^T = V\Sigma^T U^T$. Với $\delta \in \operatorname{Col}(W) = \operatorname{span}\{u_1, \dots, u_d\}$, đặt $c = U^T \delta$ thì $\|c\|_2 = \|\delta\|_2$ và chỉ $d$ thành phần đầu của $c$ khác $0$, do đó
$$\sigma_d^2 \|\delta\|_2^2 = \sigma_d^2 \sum_{i=1}^d c_i^2 \le \sum_{i=1}^d \sigma_i^2 c_i^2 = \|W^T \delta\|_2^2 \le \sigma_1^2 \sum_{i=1}^d c_i^2 = \sigma_1^2 \|\delta\|_2^2.$$
Qua $L$ lớp, chuẩn gradient nhân theo lũy thừa $\sigma^L$: nếu $\sigma_1 < 1$ thì $\sigma_1^L \to 0$ (triệt tiêu gradient), còn nếu $\sigma_1 > 1$ thì theo các hướng lớn $\sigma_1^L \to \infty$ (bùng nổ gradient).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Một lớp: $y = \sigma(Wx + b)$, phép biến đổi afin rồi hàm kích hoạt từng thành phần; theo lô, $\sigma(XW^T + \mathbf{1}b^T)$.
- Hợp các lớp afin vẫn afin: $(W_2W_1)x + (W_2b_1 + b_2)$; thiếu $\sigma$, mạng sâu không mạnh hơn một lớp.
- ReLU gập không gian; hai nơ-ron ReLU đủ giải XOR.
- $\partial L/\partial W = \delta x^T$ (tích ngoài), lan truyền ngược nhân với $W^T$.
</div>
