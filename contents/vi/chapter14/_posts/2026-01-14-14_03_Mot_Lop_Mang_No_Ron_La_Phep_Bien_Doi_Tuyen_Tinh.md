---
layout: post
title: "Một lớp mạng nơ-ron là phép biến đổi tuyến tính"
chapter: '14'
order: 3
owner: Nguyen Le Linh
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

## Ví dụ mở đầu

Bài toán XOR: bốn điểm $(0, 0)$ và $(1, 1)$ có nhãn $0$, còn $(1, 0)$ và $(0, 1)$ có nhãn $1$. Không có đường thẳng nào tách hai nhóm này, nên mọi mô hình tuyến tính $w^Tx + c$ (với ngưỡng) đều thất bại. Ta sẽ thấy một mạng chỉ hai nơ-ron ẩn giải được nó, và rằng phần "phi tuyến" nhỏ xíu là điều kiện bắt buộc: thiếu nó, chồng bao nhiêu lớp cũng vô ích.

## Một lớp mạng

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Một **lớp kết nối đầy đủ** từ $\mathbb{R}^n$ sang $\mathbb{R}^m$ là ánh xạ

$$
x \mapsto \sigma(Wx + b), \qquad W \in \mathbb{R}^{m \times n},\ b \in \mathbb{R}^m,
$$

trong đó **hàm kích hoạt** $\sigma$ tác động lên từng thành phần, chẳng hạn $\operatorname{ReLU}(t) = \max(t, 0)$ hoặc $\tanh t$. Hàng $i$ của $W$ cùng với $b_i$ là trọng số của **nơ-ron** thứ $i$.
</div>

Phần $x \mapsto Wx + b$ là một phép biến đổi **afin**: phép biến đổi tuyến tính $W$ (Chương 06) rồi tịnh tiến $b$. Như Bài 12-01, có thể gộp nó thành một ma trận bằng toạ độ thuần nhất: $\begin{bmatrix} W & b \end{bmatrix}\begin{bmatrix} x \\ 1 \end{bmatrix}$. Lớp có $mn + m$ tham số; ví dụ một lớp từ ảnh $28 \times 28 = 784$ điểm ảnh sang $128$ nơ-ron có $784 \cdot 128 + 128 = 100\,480$ tham số.

**Dạng theo lô.** Với ma trận dữ liệu $X \in \mathbb{R}^{N \times n}$ (hàng là mẫu, Bài 14-01), cả lô được tính một lần: $H = \sigma(XW^T + \mathbf{1}b^T) \in \mathbb{R}^{N \times m}$. Thư viện như PyTorch lưu sẵn $W^T$ và cộng $b$ theo cơ chế broadcasting (Bài 14-05). Gần như toàn bộ thời gian chạy của mạng nơ-ron là các phép nhân ma trận như vậy.

## Không có hàm kích hoạt thì chồng lớp vô ích

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Hợp của các phép biến đổi afin là một phép biến đổi afin. Cụ thể, $W_2(W_1x + b_1) + b_2 = (W_2W_1)x + (W_2b_1 + b_2)$. Hơn nữa, nếu $W_1 \in \mathbb{R}^{k \times n}$ thì $\operatorname{rank}(W_2W_1) \le k$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đẳng thức có được bằng cách khai triển. Ảnh của $W_2W_1$ nằm trong ảnh của $W_2$ áp lên $\operatorname{Col}(W_1) \subseteq \mathbb{R}^k$, một không gian có chiều $\le k$, nên hạng $\le k$ (Bài 05-05). $\blacksquare$
</div>

Vậy mạng sâu mười lớp không có $\sigma$ vẫn chỉ biểu diễn được hàm afin, tức chỉ vẽ được biên quyết định thẳng; và một lớp ẩn hẹp $k$ nơ-ron còn ép hàm đó có hạng $\le k$ (ý tưởng của bộ tự mã hoá tuyến tính, tương đương PCA, Bài 11-05).

## Hàm kích hoạt bẻ cong không gian

Về hình học, $Wx + b$ biến lưới ô vuông thành lưới hình bình hành (Bài 06-06); ReLU rồi "gập" mọi toạ độ âm về $0$, ép các vùng của mặt phẳng lên các cạnh của góc phần tư dương. Hai thao tác xen kẽ, lặp lại qua nhiều lớp, làm biến dạng không gian đủ để các lớp dữ liệu trở nên tách được bằng một đường thẳng ở lớp cuối.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (XOR bằng hai nơ-ron ReLU).** Lấy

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

## Gradient theo ma trận trọng số

Huấn luyện mạng cần $\partial L/\partial W$. Với $z = Wx + b$ và $\delta = \partial L/\partial z \in \mathbb{R}^m$ (do lan truyền ngược từ các lớp sau), vì $z_i = \sum_j W_{ij}x_j + b_i$ nên $\partial L/\partial W_{ij} = \delta_i x_j$, tức

$$
\frac{\partial L}{\partial W} = \delta\, x^T, \qquad \frac{\partial L}{\partial b} = \delta, \qquad \frac{\partial L}{\partial x} = W^T\delta.
$$

Gradient theo $W$ là một **tích ngoài**, ma trận hạng $1$; với một lô, $\partial L/\partial W = \Delta^TX$ là tổng các tích ngoài. Lan truyền ngược qua lớp là nhân với **ma trận chuyển vị** $W^T$. Hai phép nhân ma trận này chiếm phần lớn chi phí huấn luyện.

## Ứng dụng: lớp chiếu trong Transformer

Trong một Transformer (khoá Học sâu, Chương 07), mỗi token là vectơ $x \in \mathbb{R}^d$ và được nhân với ba ma trận học được $W_Q, W_K, W_V$ để có các vectơ truy vấn, khoá và giá trị. Điểm chú ý giữa hai token là tích vô hướng $q_i^Tk_j$ (Bài 14-01), và đầu ra là tổ hợp tuyến tính của các vectơ giá trị. Các mô hình ngôn ngữ lớn có hàng tỉ tham số, nhưng phần lớn chúng nằm trong những ma trận $W$ như vậy; kỹ thuật tinh chỉnh LoRA chỉ học thêm một ma trận hạng thấp $\Delta W = BA$ (Bài 11-03) cho mỗi lớp.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter14/lop_no_ron.html" title="Minh hoạ: một lớp mạng nơ-ron bẻ cong mặt phẳng" description="Kéo W, b và chọn hàm kích hoạt để xem lưới biến đổi ra sao." height="660px" %}

### Video ngắn: Một lớp mạng nơ-ron bẻ cong lưới toạ độ

{% include reel.html src="layer-warps-grid.mp4" caption="XOR: hai điểm nhãn 0 và hai điểm nhãn 1, không đường thẳng nào tách được. Bước 1, phần afin x ↦ Wx + b với W = [1 1; 1 1], b = (0; −1): lưới bị ép dẹp về một đường vì W có hạng 1. Bước 2, ReLU = max(t, 0): không gian bị gập lại. Trong không gian ẩn h, đường thẳng h₁ − 2h₂ = 1/2 tách được hai nhãn. Bỏ ReLU thì chỉ còn phép afin. Bản im lặng." %}

## Bài tập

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

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Một lớp: $y = \sigma(Wx + b)$, phép biến đổi afin rồi hàm kích hoạt từng thành phần; theo lô, $\sigma(XW^T + \mathbf{1}b^T)$.
- Hợp các lớp afin vẫn afin: $(W_2W_1)x + (W_2b_1 + b_2)$; thiếu $\sigma$, mạng sâu không mạnh hơn một lớp.
- ReLU gập không gian; hai nơ-ron ReLU đủ giải XOR.
- $\partial L/\partial W = \delta x^T$ (tích ngoài), lan truyền ngược nhân với $W^T$.
</div>
