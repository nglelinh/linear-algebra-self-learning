---
layout: post
title: "Ánh xạ tuyến tính: định nghĩa và ví dụ"
chapter: '06'
order: 1
owner: Nguyen Le Linh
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
- tính $T(v)$ từ ảnh của các vectơ cơ sở.

</div>

## Ví dụ mở đầu

Phép quay mặt phẳng $90^\circ$ quanh gốc biến $(x, y)$ thành $(-y, x)$. Quay tổng hai vectơ cũng như quay từng vectơ rồi cộng: hình bình hành tạo bởi $u, v$ quay nguyên khối, nên đường chéo $u + v$ quay theo. Kéo dài một vectơ gấp đôi rồi quay cũng như quay rồi kéo dài. Lưới toạ độ sau khi quay vẫn là lưới: các đường thẳng song song và cách đều vẫn song song và cách đều.

Ngược lại, phép $f(x, y) = (x^2, y)$ bẻ cong lưới: đường thẳng đứng $x = 1$ và $x = 2$ đi tới $x = 1$ và $x = 4$, không còn cách đều. Bài này tách tính chất "giữ lưới" ra thành định nghĩa.

## Định nghĩa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ánh xạ tuyến tính).** Cho $V, W$ là các không gian vectơ. Ánh xạ $T : V \to W$ gọi là *tuyến tính* nếu với mọi $u, v \in V$ và mọi $c \in \mathbb{R}$:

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
**Chứng minh.** $T(0) = T(0 \cdot 0) = 0 \cdot T(0) = 0$ (Bài 5.1). $T(-v) = T((-1)v) = -T(v)$. Đẳng thức với $k$ vectơ chứng minh bằng quy nạp: $T(\sum_{i<k} c_i v_i + c_k v_k) = T(\sum_{i<k} c_i v_i) + c_k T(v_k)$. Chiều ngược lại: lấy $a = b = 1$ được điều kiện 1, lấy $b = 0$ được điều kiện 2.
</div>

"Ánh xạ tuyến tính biến tổ hợp tuyến tính thành tổ hợp tuyến tính với cùng hệ số" là cách nhớ ngắn nhất.

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (tuyến tính).**

- Mọi ma trận $A$ cỡ $m \times n$ cho ánh xạ $T(x) = Ax$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$: $A(u + v) = Au + Av$, $A(cv) = cAv$ (Bài 3.1).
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
- Định thức $\det : M_{2 \times 2} \to \mathbb{R}$: $\det(2I) = 4 \ne 2 \det I$. Định thức tuyến tính theo từng hàng (Bài 4.2) nhưng không tuyến tính theo cả ma trận.

Điều kiện $T(0) = 0$ là cần nhưng không đủ: $f$ và $g$ đều giữ gốc.
</div>

## Xác định bởi ảnh của cơ sở

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Cho $\{b_1, \dots, b_n\}$ là cơ sở của $V$ và $w_1, \dots, w_n$ là các vectơ bất kỳ của $W$. Có đúng một ánh xạ tuyến tính $T : V \to W$ với $T(b_i) = w_i$ với mọi $i$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** *Duy nhất:* mỗi $v = \sum c_i b_i$, nên theo Định lý 1 buộc phải có $T(v) = \sum c_i w_i$. *Tồn tại:* định nghĩa $T(v) = \sum c_i w_i$ với $(c_i) = [v]_B$. Vì $[u + v]_B = [u]_B + [v]_B$ và $[cv]_B = c[v]_B$ (Bài 5.6), $T$ tuyến tính, và $T(b_i) = w_i$ vì $[b_i]_B = e_i$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Ánh xạ tuyến tính $T : \mathbb{R}^2 \to \mathbb{R}^3$ có $T(1, 1) = (2, 0, 1)$ và $T(1, -1) = (0, 2, 1)$. Tính $T(5, 1)$.

Theo Bài 5.6, $(5, 1) = 3(1, 1) + 2(1, -1)$. Vậy

$$
T(5, 1) = 3(2, 0, 1) + 2(0, 2, 1) = (6, 4, 5) .
$$

Chỉ hai vectơ ảnh đã quyết định toàn bộ $T$ trên cả mặt phẳng.
</div>

## Ứng dụng: nguyên lý chồng chất

Một hệ vật lý tuyến tính (mạch RLC, dầm đàn hồi biến dạng nhỏ, bộ lọc âm thanh) là một ánh xạ tuyến tính từ "đầu vào" sang "đầu ra". Tính tuyến tính chính là *nguyên lý chồng chất*: đáp ứng với tổng hai tín hiệu bằng tổng hai đáp ứng; tăng gấp đôi lực thì độ võng tăng gấp đôi. Nhờ đó kỹ sư chỉ cần đo đáp ứng với vài tín hiệu cơ bản (một cơ sở, như các sóng sin hoặc xung đơn vị) rồi suy ra đáp ứng với mọi tín hiệu, đúng như Định lý 2. Khi hệ bị đẩy quá xa (dầm võng lớn, loa bị méo tiếng), tính tuyến tính mất đi; khi đó người ta xấp xỉ hệ gần một điểm làm việc bằng ma trận Jacobi (khoá Giải tích).

## Minh hoạ

<!-- TODO(Minh hoạ): nhúng interactive_math/linear-algebra/nonlinear_transformations.html (phép phi tuyến và ma trận Jacobi cục bộ) cho bài 1 để đối chiếu tuyến tính với phi tuyến, sau khi chép vào interactives/chapter06/ và Việt hoá; kiểm tra không gọi polyfill.io (PLAN.md, Chương 06). -->

Phần Minh hoạ cho bài này đang được chuẩn bị.

## Bài tập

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

Không: phải có $T(2, 2) = 2T(1, 1) = (2, 0)$. Định lý 2 cần các vectơ $b_i$ là cơ sở.

</details>

**Bài tập 5 (nâng cao).** Chứng minh: nếu $T$ tuyến tính và $v_1, \dots, v_k$ phụ thuộc tuyến tính thì $T(v_1), \dots, T(v_k)$ phụ thuộc tuyến tính. Điều ngược lại có đúng không?

<details>
<summary>Đáp án</summary>

Áp dụng $T$ vào một quan hệ $\sum c_i v_i = 0$ không tầm thường được $\sum c_i T(v_i) = 0$. Ngược lại sai: với $T = 0$, ảnh của mọi họ đều phụ thuộc.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $T$ tuyến tính khi $T(au + bv) = aT(u) + bT(v)$; khi đó $T(0) = 0$.
- Ví dụ: $x \mapsto Ax$, đạo hàm, tích phân, vết, chuyển vị. Phản ví dụ: tịnh tiến, bình phương, định thức.
- Một ánh xạ tuyến tính được xác định duy nhất bởi ảnh của một cơ sở, và các ảnh đó chọn tuỳ ý được.
</div>
