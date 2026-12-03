---
layout: post
title: "Cơ sở và số chiều"
chapter: '05'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Cơ sở là hệ sinh độc lập tuyến tính; mọi cơ sở có cùng số phần tử, gọi là số chiều. Tìm cơ sở từ hệ sinh và từ hệ phương trình."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một họ vectơ có là cơ sở hay không;
- giải thích vì sao mọi cơ sở của cùng một không gian có cùng số phần tử;
- tìm cơ sở và số chiều của không gian con cho bởi hệ sinh, hoặc cho bởi hệ phương trình thuần nhất;
- rút gọn hệ sinh thành cơ sở và bổ sung họ độc lập thành cơ sở.

</div>

## Ví dụ mở đầu

Cho bốn vectơ trong $\mathbb{R}^3$:

$$
v_1 = (1, 2, 1),\quad v_2 = (2, 4, 2),\quad v_3 = (1, 0, 1),\quad v_4 = (0, 1, 0).
$$

Span của chúng là gì? Ta thấy ngay $v_2 = 2v_1$, và $v_4 = \tfrac12(v_1 - v_3)$. Vậy hai vectơ $v_1, v_3$ đã đủ sinh ra cả span, và chúng không cùng phương. Span là một mặt phẳng qua gốc: pháp tuyến $v_1 \times v_3 = (2, 0, -2)$, tức mặt phẳng $x = z$. Bốn vectơ ban đầu có hai vectơ thừa. Hai vectơ $v_1, v_3$ là một *cơ sở* của mặt phẳng, và con số 2 là *số chiều*.

## Cơ sở

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cơ sở).** Họ $\{b_1, \dots, b_n\}$ trong không gian vectơ $V$ là một *cơ sở* của $V$ nếu nó độc lập tuyến tính và sinh ra $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Biểu diễn duy nhất).** $\{b_1, \dots, b_n\}$ là cơ sở của $V$ khi và chỉ khi mỗi $v \in V$ viết được *duy nhất* dưới dạng $v = c_1 b_1 + \dots + c_n b_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** "Viết được" là tính sinh. Nếu $v = \sum c_i b_i = \sum d_i b_i$ thì $\sum (c_i - d_i) b_i = 0$; độc lập tuyến tính cho $c_i = d_i$. Ngược lại, nếu biểu diễn luôn duy nhất thì riêng $0 = \sum 0 \cdot b_i$ là biểu diễn duy nhất của 0, đó là độc lập tuyến tính.
</div>

Ví dụ: $\{e_1, \dots, e_n\}$ là *cơ sở chuẩn* của $\mathbb{R}^n$; $\{1, x, \dots, x^n\}$ là cơ sở của $P_n$; bốn ma trận $E_{11}, E_{12}, E_{21}, E_{22}$ (một số 1, còn lại 0) là cơ sở của $M_{2 \times 2}$.

## Số chiều

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Bổ đề thay thế).** Nếu $V$ được sinh bởi $m$ vectơ $w_1, \dots, w_m$ thì mọi họ độc lập tuyến tính trong $V$ có không quá $m$ vectơ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $u_1, \dots, u_k \in V$ với $k > m$. Mỗi $u_j = \sum_i a_{ij} w_i$. Lập ma trận $A = [a_{ij}]$ cỡ $m \times k$. Hệ thuần nhất $Ac = 0$ có nhiều ẩn hơn phương trình nên có nghiệm $c \ne 0$ (Bài 2.5). Khi đó

$$
\sum_j c_j u_j = \sum_j c_j \sum_i a_{ij} w_i = \sum_i \Big( \sum_j a_{ij} c_j \Big) w_i = \sum_i 0 \cdot w_i = 0,
$$

nên $u_1, \dots, u_k$ phụ thuộc tuyến tính.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Nếu $V$ có một cơ sở gồm $n$ vectơ thì mọi cơ sở của $V$ đều có đúng $n$ vectơ. Số $n$ gọi là *số chiều* của $V$, ký hiệu $\dim V$. Quy ước $\dim\{0\} = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho hai cơ sở có $n$ và $k$ vectơ. Cơ sở thứ hai độc lập và cơ sở thứ nhất sinh ra $V$, nên $k \le n$ theo Bổ đề 1. Đổi vai trò được $n \le k$.
</div>

Vậy $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$. Không gian $F(\mathbb{R})$ không có cơ sở hữu hạn: các hàm $1, x, x^2, \dots$ độc lập với số lượng bất kỳ. Ta gọi nó là *vô hạn chiều*.

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Cho $\dim V = n$.

1. Mọi hệ sinh của $V$ chứa một cơ sở (bỏ dần các vectơ là tổ hợp của các vectơ còn lại).
2. Mọi họ độc lập trong $V$ bổ sung được thành một cơ sở.
3. Một họ gồm đúng $n$ vectơ là cơ sở nếu nó độc lập, hoặc nếu nó sinh ra $V$; chỉ cần kiểm tra một điều kiện.
4. Nếu $W$ là không gian con của $V$ thì $\dim W \le n$, dấu bằng khi và chỉ khi $W = V$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Nếu hệ sinh phụ thuộc, có một vectơ là tổ hợp của các vectơ khác (Bài 1.5); bỏ nó đi span không đổi. Lặp lại tới khi độc lập. (2) Nếu họ độc lập $S$ chưa sinh ra $V$, lấy $v \notin \operatorname{span} S$; khi đó $S \cup \{v\}$ vẫn độc lập (nếu không, $v$ là tổ hợp của $S$). Theo Bổ đề 1 quá trình dừng sau không quá $n$ vectơ. (3) Họ độc lập $n$ vectơ: nếu bổ sung thêm được thì có cơ sở hơn $n$ vectơ, mâu thuẫn Định lý 2. Họ sinh $n$ vectơ: theo (1) chứa một cơ sở, cơ sở đó phải có $n$ vectơ, tức là chính nó. (4) Cơ sở của $W$ là họ độc lập trong $V$, nên có không quá $n$ vectơ; nếu đúng $n$ thì theo (3) nó là cơ sở của $V$, nên $W = V$.
</div>

## Tìm cơ sở trong thực hành

<div class="textbook-example" markdown="1">
**Ví dụ 1 (từ hệ sinh).** Với bốn vectơ ở ví dụ mở đầu, xếp chúng làm cột và khử:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 4 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{bmatrix} \to \begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 0 & -2 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Cột chốt là cột 1 và cột 3. Các *cột tương ứng của ma trận ban đầu*, $v_1$ và $v_3$, là một cơ sở của span; số chiều là 2. (Bài 5.4 giải thích vì sao lấy cột của ma trận ban đầu chứ không phải của dạng bậc thang.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (từ hệ phương trình).** Tìm cơ sở của $W = \{x \in \mathbb{R}^4 : x_1 + x_2 - x_3 = 0,\ x_2 + x_4 = 0\}$.

Ma trận đã ở dạng bậc thang, chốt ở cột 1 và 2, biến tự do $x_3 = s$, $x_4 = t$. Từ phương trình hai $x_2 = -t$, từ phương trình một $x_1 = s + t$:

$$
x = s\,(1, 0, 1, 0) + t\,(1, -1, 0, 1) .
$$

Hai vectơ này độc lập (nhìn thành phần 3 và 4), nên là cơ sở của $W$ và $\dim W = 2$: bốn ẩn trừ hai phương trình độc lập.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (bổ sung thành cơ sở).** Bổ sung $u = (1, 1, 0)$ thành cơ sở của $\mathbb{R}^3$. Thử thêm $e_1$: $\{u, e_1\}$ độc lập. Thêm $e_3$: $\det[u\ e_1\ e_3] = \begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{vmatrix} = -1 \ne 0$. Vậy $\{u, e_1, e_3\}$ là cơ sở; theo Định lý 3(3), không cần kiểm tra tính sinh.
</div>

## Ứng dụng: số bậc tự do

Số chiều là số tham số độc lập cần để mô tả một phần tử. Ma trận đối xứng $3 \times 3$ có 6 phần tử tự do (3 trên đường chéo, 3 phía trên), nên không gian của chúng có chiều 6, không phải 9. Trong cơ học, vị trí và hướng của một vật rắn mô tả bằng 6 số; trong xử lý ảnh, một phép biến đổi affine của mặt phẳng có 6 tham số. Khi một thuật toán cần "ước lượng mô hình", số chiều cho biết cần tối thiểu bao nhiêu phương trình (điểm đo) độc lập.

## Minh hoạ

<!-- TODO(Minh hoạ): tham khảo phần "Linear Independence and Basis" của interactive_math/linear-algebra/vector_illustration.html cho bài 3 (PLAN.md, Chương 05); nếu nhúng thì chép vào interactives/chapter05/, Việt hoá và kiểm tra không gọi polyfill.io. -->

Phần Minh hoạ cho bài này đang được chuẩn bị.

## Bài tập

**Bài tập 1 (cơ bản).** Tìm một cơ sở và số chiều của nghiệm của $x_1 - 2x_2 + x_3 - x_4 = 0$ trong $\mathbb{R}^4$.

<details>
<summary>Đáp án</summary>

$x_1 = 2x_2 - x_3 + x_4$: cơ sở $(2, 1, 0, 0)$, $(-1, 0, 1, 0)$, $(1, 0, 0, 1)$; số chiều 3.

</details>

**Bài tập 2 (cơ bản).** Họ $\{1 + x,\ 1 - x,\ x^2\}$ có là cơ sở của $P_2$ không?

<details>
<summary>Đáp án</summary>

Có. Ba vectơ trong không gian chiều 3; chúng độc lập vì $a(1 + x) + b(1 - x) + cx^2 = 0$ cho $a + b = 0$, $a - b = 0$, $c = 0$.

</details>

**Bài tập 3 (vận dụng).** Tìm số chiều của không gian các ma trận $3 \times 3$ đối xứng và của không gian các ma trận $3 \times 3$ phản đối xứng.

<details>
<summary>Đáp án</summary>

6 và 3. Tổng $6 + 3 = 9 = \dim M_{3 \times 3}$, khớp với phân tích $A = \tfrac12(A + A^T) + \tfrac12(A - A^T)$ ở Bài 3.5.

</details>

**Bài tập 4 (vận dụng).** Chứng minh $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$ (gợi ý: bắt đầu từ một cơ sở của $U \cap W$).

<details>
<summary>Đáp án</summary>

Lấy cơ sở $z_1, \dots, z_k$ của $U \cap W$, bổ sung thành cơ sở $z, u_1, \dots, u_p$ của $U$ và $z, w_1, \dots, w_q$ của $W$. Họ $z, u, w$ sinh ra $U + W$. Nếu $\sum a z + \sum b u + \sum c w = 0$ thì $\sum c w = -(\sum a z + \sum b u) \in U \cap W$, nên là tổ hợp của các $z$; độc lập của $z, w$ cho $c = 0$, rồi độc lập của $z, u$ cho $a = b = 0$. Vậy $\dim(U + W) = k + p + q$.

</details>

**Bài tập 5 (lập trình).** Dùng `sympy.Matrix(...).columnspace()` và `.nullspace()` kiểm tra Ví dụ 1 và Ví dụ 2.

<details>
<summary>Đáp án</summary>

`columnspace()` trả về $v_1, v_3$; `nullspace()` của $\begin{bmatrix} 1 & 1 & -1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$ trả về $(1, 0, 1, 0)$ và $(1, -1, 0, 1)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cơ sở = độc lập tuyến tính + sinh ra $V$; mỗi vectơ có biểu diễn duy nhất theo cơ sở.
- Mọi cơ sở có cùng số phần tử, gọi là $\dim V$. $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$.
- Hệ sinh rút gọn được thành cơ sở; họ độc lập bổ sung được thành cơ sở; với đúng $n$ vectơ chỉ cần kiểm tra một điều kiện.
- Từ hệ sinh: lấy các cột chốt của ma trận ban đầu. Từ hệ thuần nhất: mỗi biến tự do cho một vectơ cơ sở.
</div>
