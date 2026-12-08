---
layout: post
title: "Tensor và hình dạng dữ liệu"
chapter: '14'
order: 5
lang: vi
categories:
- chapter14
lesson_type: optional
excerpt: "Trong học máy, tensor là mảng nhiều chiều có hình dạng (shape). Đọc hình dạng, đổi hình dạng, broadcasting và einsum là ngôn ngữ để viết mọi phép toán ma trận của các bài trước cho cả lô dữ liệu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- đọc hình dạng (shape) của tensor dữ liệu thường gặp: lô vectơ, lô ảnh, lô chuỗi token;
- dùng reshape, chuyển trục và broadcasting đúng cách;
- viết tích ma trận, tích vô hướng, vết và phép nhân theo lô bằng quy ước tổng Einstein (`einsum`);
- kiểm tra hình dạng của từng bước trong một phép tính attention.

</div>

## Ví dụ mở đầu

Lỗi thường gặp nhất khi lập trình học máy không phải công thức sai mà là **sai hình dạng**: "shapes (32, 784) and (128, 784) not aligned". Lỗi này thật ra là một câu hỏi đại số tuyến tính: tích $AB$ chỉ xác định khi số cột của $A$ bằng số hàng của $B$ (Bài 03-01). Ở đây $X$ có $32$ mẫu, mỗi mẫu $784$ đặc trưng, và $W$ có $128$ hàng, $784$ cột, nên phải viết $XW^T$, không phải $XW$ (Bài 14-03). Bài này hệ thống hoá cách nghĩ về hình dạng khi dữ liệu có nhiều hơn hai chiều.

## Tensor là mảng nhiều chiều

<div class="textbook-definition" markdown="1">
**Định nghĩa.** Trong học máy, một **tensor** cấp $p$ là một mảng số $T$ được đánh chỉ số bởi $p$ chỉ số $T_{i_1 i_2 \dots i_p}$, với $1 \le i_k \le n_k$. Bộ $(n_1, \dots, n_p)$ là **hình dạng** (shape) của nó, và mỗi chỉ số là một **trục** (axis). Số $0$ chiều là tensor cấp $0$, vectơ cấp $1$, ma trận cấp $2$.
</div>

(Trong vật lý và hình học vi phân, "tensor" còn mang nghĩa ánh xạ đa tuyến tính với quy tắc đổi toạ độ; ở đây ta chỉ dùng nghĩa mảng.)

| Dữ liệu | Hình dạng điển hình | Ý nghĩa các trục |
|---|---|---|
| Lô vectơ đặc trưng | $(N, d)$ | mẫu, đặc trưng (Bài 14-01) |
| Ảnh màu | $(3, H, W)$ | kênh màu, hàng, cột |
| Lô ảnh (PyTorch) | $(N, 3, H, W)$ | mẫu, kênh, hàng, cột |
| Lô câu đã nhúng | $(N, T, d)$ | mẫu, vị trí token, chiều embedding |
| Video | $(N, F, 3, H, W)$ | mẫu, khung hình, kênh, hàng, cột |

Một lô $32$ ảnh RGB $224 \times 224$ có hình dạng $(32, 3, 224, 224)$, gồm $32 \cdot 3 \cdot 224 \cdot 224 = 4\,816\,896$ số; với số thực 32 bit là khoảng $19{,}3$ MB.

## Đổi hình dạng và chuyển trục

**Reshape** sắp lại các phần tử theo thứ tự lưu trữ (theo hàng trong NumPy, PyTorch) thành một hình dạng mới có cùng tổng số phần tử. Ví dụ "làm phẳng" một lô ảnh $(N, 1, 28, 28)$ thành $(N, 784)$ để đưa vào một lớp kết nối đầy đủ. Đây chính là phép đẳng cấu $\mathbb{R}^{28 \times 28} \cong \mathbb{R}^{784}$ (Bài 06-04): cùng dữ liệu, cách đánh chỉ số khác.

**Chuyển trục** (transpose, permute) tổng quát hoá phép chuyển vị: đổi thứ tự các trục, chẳng hạn $(N, H, W, 3) \to (N, 3, H, W)$ khi chuyển giữa định dạng của TensorFlow và PyTorch. Reshape và chuyển trục **không** thay thế được nhau: reshape một ma trận $2 \times 3$ thành $3 \times 2$ khác với chuyển vị nó.

## Broadcasting

Khi cộng hai tensor khác hình dạng, NumPy và PyTorch **broadcast**: so hình dạng từ trục cuối lên, hai trục tương thích nếu bằng nhau hoặc một trong hai bằng $1$ (hoặc vắng mặt), và trục cỡ $1$ được lặp lại cho khớp.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 0 & 1 & 2 \\ 3 & 4 & 5 \end{bmatrix}$ hình dạng $(2, 3)$:

- $b = (10, 20, 30)$ hình dạng $(3,)$ được cộng vào **mỗi hàng**: $A + b = \begin{bmatrix} 10 & 21 & 32 \\ 13 & 24 & 35 \end{bmatrix}$. Đây là $XW^T + \mathbf{1}b^T$ của Bài 14-03.
- $c$ hình dạng $(2, 1)$ với giá trị $1, 2$ được cộng vào **mỗi cột**: $A + c = \begin{bmatrix} 1 & 2 & 3 \\ 5 & 6 & 7 \end{bmatrix}$.
- Cộng $A$ với vectơ hình dạng $(2,)$ báo lỗi, vì trục cuối $3 \ne 2$.
</div>

Về đại số, broadcasting là cách viết gọn tích ngoài với vectơ toàn số $1$: $A + \mathbf{1}b^T$ và $A + c\mathbf{1}^T$. Chuẩn hoá các hàng của $X$ trong Bài 14-01, `X / norms[:, None]`, cũng là broadcasting.

## Quy ước tổng Einstein

`einsum` mô tả một phép toán bằng tên các chỉ số: chỉ số xuất hiện ở đầu vào nhưng không có ở đầu ra thì được **lấy tổng**.

| Biểu thức | Công thức | Ý nghĩa |
|---|---|---|
| `'ij,j->i'` | $y_i = \sum_j A_{ij}x_j$ | $Ax$ |
| `'ij,jk->ik'` | $C_{ik} = \sum_j A_{ij}B_{jk}$ | $AB$ |
| `'i,i->'` | $\sum_i x_iy_i$ | $x^Ty$ |
| `'i,j->ij'` | $x_iy_j$ | tích ngoài $xy^T$ |
| `'ii->'` | $\sum_i A_{ii}$ | vết |
| `'ij,ij->'` | $\sum_{ij} A_{ij}B_{ij}$ | $\operatorname{tr}(A^TB)$, tích trong Frobenius |
| `'bij,bjk->bik'` | $C_{bik} = \sum_j A_{bij}B_{bjk}$ | nhân ma trận theo lô |

Ví dụ với $A$ của Ví dụ 1: `einsum('ij,j->i', A, [1,1,1])` cho tổng các hàng $(3, 12)$, và `einsum('ij,ij->', A, A)` cho $\lVert A \rVert_F^2 = 55$.

## Ứng dụng: kiểm tra hình dạng trong attention

Một lớp attention nhận $X$ hình dạng $(B, T, d)$: $B$ câu, mỗi câu $T$ token, mỗi token một vectơ $d$ chiều. Theo dõi hình dạng:

1. $Q = XW_Q$, $K = XW_K$, $V = XW_V$ với $W$ hình dạng $(d, d_k)$: mỗi tensor $(B, T, d_k)$. Phép nhân áp dụng cho trục cuối, broadcast theo $B, T$.
2. Điểm số $S$ = `einsum('btd,bsd->bts', Q, K)` $/\sqrt{d_k}$: hình dạng $(B, T, T)$, $S_{bts} = q_{bt}^Tk_{bs}$ là tích vô hướng (Bài 14-01).
3. Softmax theo trục cuối, rồi `einsum('bts,bsd->btd', A, V)`: trở lại $(B, T, d_k)$, mỗi đầu ra là tổ hợp lồi của các vectơ giá trị.

Với $B = 8$, $T = 1024$, tensor điểm số có $8 \cdot 1024^2 = 8\,388\,608$ phần tử cho **mỗi** đầu attention: chi phí bình phương theo độ dài chuỗi là lý do người ta tìm các biến thể attention hiệu quả hơn.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter14/tensor.html" title="Minh hoạ: tensor và hình dạng dữ liệu" description="Đổi kích thước, chọn phần tử, thớ hoặc lát cắt, xem vị trí trong bộ nhớ." height="760px" %}

## Bài tập

**Bài tập 1.** Một lô $16$ video, mỗi video $8$ khung hình RGB $112 \times 112$. Viết hình dạng theo quy ước PyTorch $(N, F, C, H, W)$ và số phần tử. Sau khi reshape thành $(N \cdot F, C, H, W)$ để xử lý từng khung hình, hình dạng là gì?

<details>
<summary>Đáp án</summary>

$(16, 8, 3, 112, 112)$, có $16 \cdot 8 \cdot 3 \cdot 112^2 = 4\,816\,896$ phần tử (trùng với lô 32 ảnh $224 \times 224$ vì $16 \cdot 8 \cdot 112^2 = 32 \cdot 224^2$). Sau reshape: $(128, 3, 112, 112)$.

</details>

**Bài tập 2.** Với $A$ hình dạng $(5, 1, 3)$ và $B$ hình dạng $(4, 3)$, $A + B$ có hình dạng gì? Còn $A + C$ với $C$ hình dạng $(5, 4)$?

<details>
<summary>Đáp án</summary>

So từ trục cuối: $(5, 1, 3)$ và $(\ , 4, 3)$ cho $(5, 4, 3)$. Với $C$: $(5, 1, 3)$ và $(\ , 5, 4)$, trục cuối $3 \ne 4$ nên báo lỗi.

</details>

**Bài tập 3.** Viết bằng `einsum`: (a) $x^TAy$; (b) ma trận Gram $XX^T$ (Bài 14-01); (c) với lô $X$ hình dạng $(B, N, d)$, ma trận Gram cho từng phần tử của lô.

<details>
<summary>Đáp án</summary>

(a) `einsum('i,ij,j->', x, A, y)`. (b) `einsum('id,jd->ij', X, X)`. (c) `einsum('bid,bjd->bij', X, X)`, hình dạng $(B, N, N)$.

</details>

**Bài tập 4.** Giải thích vì sao reshape một ma trận $2 \times 3$ thành $3 \times 2$ khác với chuyển vị, bằng ví dụ $A$ của Ví dụ 1.

<details>
<summary>Đáp án</summary>

Reshape đọc các phần tử theo hàng $0, 1, 2, 3, 4, 5$ rồi xếp lại: $\begin{bmatrix} 0 & 1 \\ 2 & 3 \\ 4 & 5 \end{bmatrix}$. Chuyển vị đổi vai hàng và cột: $A^T = \begin{bmatrix} 0 & 3 \\ 1 & 4 \\ 2 & 5 \end{bmatrix}$. Hai ma trận khác nhau.

</details>

## Bài tập tổng hợp Chương 14 (10 bài)

1. Tính độ tương tự cosin giữa hai vectơ đặc trưng $u = (1, 2, 2)$ và $v = (2, 1, -2)$.
2. Tại sao trong xử lý ngôn ngữ tự nhiên ta thường dùng độ tương tự cosin thay cho khoảng cách Euclid?
3. Một tầng tuyến tính trong mạng nơ-ron nhận đầu vào $x \in \mathbb{R}^{128}$ và trả ra $y \in \mathbb{R}^{64}$ ($y = Wx + b$). Tìm kích thước của $W$, $b$ và tổng số tham số học được.
4. Nếu một mạng 2 tầng không có hàm kích hoạt phi tuyến ($y = W_2(W_1 x)$), tại sao nó chỉ tương đương với 1 tầng duy nhất?
5. Trong phân rã ma trận hệ gợi ý $R \approx U V^T$ ($R$ cỡ $1000\times 500$, hạng ẩn $k = 20$), so sánh số phần tử của $R$ với tổng tham số của $U, V$.
6. Cho tensor ảnh màu kích thước `(32, 224, 224, 3)` (batch, height, width, channels). Tổng số phần tử là bao nhiêu?
7. Tính gradient của hàm mất mát bình phương $L(w) = \tfrac{1}{2}\lVert Xw - y\rVert^2$ theo $w$.
8. Viết công thức một bước cập nhật Gradient Descent cho bài 7 với tốc độ học $\eta$.
9. Trong cơ chế Self-Attention của Transformer, nếu $Q, K$ có cỡ $(T, d_k)$, tại sao $QK^T / \sqrt{d_k}$ có cỡ $T\times T$?
10. Giải thích vì sao chuẩn hóa dữ liệu (trừ trung bình, chia độ lệch chuẩn) giúp ma trận $X^T X$ có số điều kiện tốt hơn khi huấn luyện mô hình tuyến tính.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 14)</summary>

1. $\cos\theta = \dfrac{2 + 2 - 4}{3\cdot 3} = 0$ (hai vectơ trực giao).
2. Độ tương tự cosin bất biến với độ dài văn bản (chỉ đo góc giữa các hướng chủ đề).
3. $W$ cỡ $64\times 128$, $b$ cỡ $64$; tổng $64\cdot 128 + 64 = 8256$ tham số.
4. Tích hai phép biến đổi tuyến tính $W_2 W_1$ vẫn là một ma trận tuyến tính $W$.
5. $500\,000$ phần tử so với $(1000 + 500)\times 20 = 30\,000$ tham số.
6. $32 \times 224 \times 224 \times 3 = 4\,816\,896$.
7. $\nabla_w L = X^T(Xw - y)$.
8. $w_{\text{new}} = w - \eta X^T(Xw - y)$.
9. $(T \times d_k)(d_k \times T) = T \times T$, đo mức tương đồng giữa mọi cặp token.
10. Đưa các đặc trưng về cùng thang đo giúp các trị riêng của $X^T X$ đồng đều hơn, giảm $\kappa(X^T X)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tensor (theo nghĩa học máy) là mảng nhiều chiều; hình dạng cho biết ý nghĩa và cỡ của từng trục.
- Reshape giữ thứ tự lưu trữ, chuyển trục đổi vai các chỉ số; hai việc này khác nhau.
- Broadcasting so hình dạng từ trục cuối, lặp trục cỡ $1$; về đại số là cộng tích ngoài với $\mathbf{1}$.
- `einsum` biểu diễn mọi tích ma trận, tích vô hướng, vết và phép nhân theo lô; theo dõi hình dạng là cách kiểm tra nhanh mọi công thức.
</div>
