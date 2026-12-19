---
layout: post
title: "Cơ sở và số chiều"
chapter: '05'
order: 3
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Cơ sở là hệ sinh độc lập tuyến tính; mọi cơ sở có cùng số phần tử, gọi là số chiều. Tìm cơ sở từ hệ sinh và từ hệ phương trình."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một họ vector có là cơ sở hay không;
- giải thích vì sao mọi cơ sở của cùng một không gian có cùng số phần tử;
- tìm cơ sở và số chiều của không gian con cho bởi hệ sinh, hoặc cho bởi hệ phương trình thuần nhất;
- rút gọn hệ sinh thành cơ sở và bổ sung họ độc lập thành cơ sở.

</div>

## 1. Bài toán mở đầu

Cho bốn vector trong $\mathbb{R}^3$:

$$
v_1 = (1, 2, 1),\quad v_2 = (2, 4, 2),\quad v_3 = (1, 0, 1),\quad v_4 = (0, 1, 0).
$$

Ta thấy ngay $v_2 = 2v_1$ và $v_4 = \tfrac12(v_1 - v_3)$, nên hai vector $v_1, v_3$ đã đủ sinh ra cùng một không gian con (một mặt phẳng qua gốc với pháp tuyến $v_1 \times v_3 = (2, 0, -2)$, tức mặt phẳng $x = z$). Hai vector còn lại hoàn toàn thừa.

**Câu hỏi:** Một "hệ quy chiếu tối giản" cho một không gian vector $V$ cần hai tính chất gì để mọi vector trong $V$ đều biểu diễn được một cách duy nhất, và liệu một không gian có thể có hai hệ quy chiếu tối giản với số vector khác nhau hay không?

## 2. Trực giác và Khám phá

Để một họ vector đóng vai trò "hệ trục tọa độ" cho $V$:

- Nó phải **sinh ra $V$** (mọi điểm trong $V$ đều đi tới được).
- Nó phải **không có vector thừa**, tức **độc lập tuyến tính** (không có cách đi vòng để viết $0$ hay một vector theo hai cách khác nhau).

Nếu có thêm vector thừa, tọa độ không còn duy nhất; nếu thiếu vector, sẽ có điểm trong $V$ không biểu diễn được. Khi đạt đúng điểm cân bằng "vừa đủ sinh, vừa độc lập", ta thu được một *cơ sở*. Tính chất chính là dù chọn cơ sở nào, số lượng vector trong cơ sở luôn bất biến — đó chính là *số chiều* của không gian.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=coords" title="Minh hoạ: cơ sở và tọa độ duy nhất" description="Kéo a, b, w: khi {a, b} là cơ sở, w có đúng một cặp tọa độ; khi a, b cùng phương thì không." height="640px" %}

### Video ngắn: Cơ sở và số chiều — Hệ quy chiếu tối giản

{% include reel.html src="la-0503-basis-and-dimension.mp4" caption="Lưới cơ sở biến hình và tọa độ duy nhất, hai trường hợp thiếu sinh và dư vector, lọc 4 vector trong ℝ³ về cơ sở {v₁, v₃}, bậc tự do của ma trận đối xứng 3×3 và cánh tay robot 4 khớp (3 phút 04 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cơ sở).** Họ $\{b_1, \dots, b_n\}$ trong không gian vector $V$ là một *cơ sở* của $V$ nếu nó độc lập tuyến tính và sinh ra $V$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Biểu diễn duy nhất).** $\{b_1, \dots, b_n\}$ là cơ sở của $V$ khi và chỉ khi mỗi $v \in V$ viết được *duy nhất* dưới dạng $v = c_1 b_1 + \dots + c_n b_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** "Viết được" là tính sinh. Nếu $v = \sum c_i b_i = \sum d_i b_i$ thì $\sum (c_i - d_i) b_i = 0$; độc lập tuyến tính suy ra $c_i = d_i$. Ngược lại, nếu biểu diễn luôn duy nhất thì riêng $0 = \sum 0 \cdot b_i$ là biểu diễn duy nhất của $0$, chính là định nghĩa độc lập tuyến tính.
</div>

Các cơ sở chuẩn quen thuộc: $\{e_1, \dots, e_n\}$ của $\mathbb{R}^n$; $\{1, x, \dots, x^n\}$ của $P_n$; bốn ma trận $E_{11}, E_{12}, E_{21}, E_{22}$ (một vị trí bằng $1$, còn lại $0$) của $M_{2 \times 2}$.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Bổ đề thay thế).** Nếu $V$ được sinh bởi $m$ vector $w_1, \dots, w_m$ thì mọi họ độc lập tuyến tính trong $V$ có không quá $m$ vector.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $u_1, \dots, u_k \in V$ với $k > m$. Mỗi $u_j = \sum_i a_{ij} w_i$. Lập ma trận $A = [a_{ij}]$ cỡ $m \times k$. Hệ thuần nhất $Ac = 0$ có nhiều ẩn hơn phương trình nên có nghiệm $c \ne 0$ (Bài 02-05). Khi đó

$$
\sum_j c_j u_j = \sum_j c_j \sum_i a_{ij} w_i = \sum_i \Big( \sum_j a_{ij} c_j \Big) w_i = \sum_i 0 \cdot w_i = 0,
$$

nên $u_1, \dots, u_k$ phụ thuộc tuyến tính.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Số chiều).** Nếu $V$ có một cơ sở gồm $n$ vector thì mọi cơ sở của $V$ đều có đúng $n$ vector. Số $n$ gọi là *số chiều* của $V$, ký hiệu $\dim V$. Quy ước $\dim\{0\} = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho hai cơ sở có $n$ và $k$ vector. Cơ sở thứ hai độc lập và cơ sở thứ nhất sinh ra $V$, nên $k \le n$ theo Bổ đề 1. Đổi vai trò được $n \le k$, suy ra $k = n$.
</div>

Vậy $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$. Không gian $F(\mathbb{R})$ không có cơ sở hữu hạn: các hàm $1, x, x^2, \dots$ độc lập với số lượng bất kỳ, nên ta gọi nó là *vô hạn chiều*.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Rút gọn, bổ sung và kiểm tra một vế).** Cho $\dim V = n$.

1. Mọi hệ sinh của $V$ chứa một cơ sở (bỏ dần các vector là tổ hợp của các vector còn lại).
2. Mọi họ độc lập trong $V$ bổ sung được thành một cơ sở.
3. Một họ gồm đúng $n$ vector là cơ sở nếu nó độc lập, hoặc nếu nó sinh ra $V$; chỉ cần kiểm tra một điều kiện.
4. Nếu $W$ là không gian con của $V$ thì $\dim W \le n$, dấu bằng xảy ra khi và chỉ khi $W = V$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Nếu hệ sinh phụ thuộc, có một vector là tổ hợp của các vector khác (Bài 01-05); bỏ nó đi span không đổi. Lặp lại tới khi độc lập.

(2) Nếu họ độc lập $S$ chưa sinh ra $V$, lấy $v \notin \operatorname{span} S$; khi đó $S \cup \{v\}$ vẫn độc lập (nếu không, $v$ là tổ hợp của $S$). Theo Bổ đề 1 quá trình dừng sau không quá $n$ vector.

(3) Họ độc lập $n$ vector: nếu chưa sinh thì bổ sung thêm được thành cơ sở hơn $n$ vector, mâu thuẫn Định lý 2. Họ sinh $n$ vector: theo (1) chứa một cơ sở, cơ sở đó phải có $n$ vector, tức là chính nó.

(4) Cơ sở của $W$ là họ độc lập trong $V$, nên có không quá $n$ vector; nếu đúng $n$ thì theo (3) nó là cơ sở của $V$, nên $W = V$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Từ hệ sinh).** Với bốn vector ở bài toán mở đầu, xếp chúng làm cột và khử Gauss:

$$
\begin{bmatrix} 1 & 2 & 1 & 0 \\ 2 & 4 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{bmatrix} \to \begin{bmatrix} 1 & 2 & 1 & 0 \\ 0 & 0 & -2 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Cột chốt là cột $1$ và cột $3$. Các *cột tương ứng của ma trận ban đầu*, $v_1$ và $v_3$, là một cơ sở của $\operatorname{span}$; số chiều là $2$. (Bài 05-04 giải thích vì sao lấy cột của ma trận ban đầu chứ không phải của dạng bậc thang.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Từ hệ phương trình).** Tìm cơ sở của $W = \{x \in \mathbb{R}^4 : x_1 + x_2 - x_3 = 0,\ x_2 + x_4 = 0\}$.

Ma trận đã ở dạng bậc thang, chốt ở cột $1$ và $2$, biến tự do $x_3 = s$, $x_4 = t$. Từ phương trình hai có $x_2 = -t$, từ phương trình một có $x_1 = s + t$:

$$
x = s\,(1, 0, 1, 0) + t\,(1, -1, 0, 1) .
$$

Hai vector này độc lập (nhìn thành phần $3$ và $4$), nên là cơ sở của $W$ và $\dim W = 2$: bốn ẩn trừ hai phương trình độc lập.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bổ sung thành cơ sở).** Bổ sung $u = (1, 1, 0)$ thành cơ sở của $\mathbb{R}^3$. Thử thêm $e_1$: $\{u, e_1\}$ độc lập. Thêm $e_3$:

$$
\det[u\ e_1\ e_3] = \begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{vmatrix} = -1 \ne 0.
$$

Vậy $\{u, e_1, e_3\}$ là cơ sở của $\mathbb{R}^3$; theo Định lý 3(3), không cần kiểm tra tính sinh.
</div>

## 5. Ứng dụng

Số chiều chính là số **bậc tự do** — số tham số độc lập cần thiết để xác định hoàn toàn một phần tử:

- **Ma trận và hình học:** Ma trận đối xứng $3 \times 3$ có $6$ phần tử tự do ($3$ trên đường chéo, $3$ phía trên), nên không gian của chúng có chiều $6$, không phải $9$.
- **Cơ học và thị giác máy tính:** Vị trí và hướng của một vật rắn trong không gian 3D được mô tả bằng $6$ tham số; một phép biến đổi affine trên mặt phẳng cũng có $6$ tham số. Khi một thuật toán cần "ước lượng mô hình" từ dữ liệu đo, số chiều cho biết cần tối thiểu bao nhiêu phương trình độc lập.

## 6. Bài tập và mở rộng

### Hệ thống bài tập 5 tầng

**Tầng 1 — Nhận diện & Kiểm tra nhanh.** Trong $P_3$, cho $S = \{1, 1 + x, 1 + x + x^2\}$. Không cần tính toán dài, hãy cho biết $S$ có phải cơ sở của $P_3$ không và vì sao.

<details markdown="1">
<summary>Đáp án</summary>

Không. Vì $\dim P_3 = 4$ mà $S$ chỉ có $3$ vector, nên $S$ không thể sinh ra $P_3$ (theo Định lý 2, mọi cơ sở của $P_3$ đều phải có $4$ vector).

</details>

**Tầng 2 — Tính toán & Kỹ thuật cơ bản.** Tìm một cơ sở và số chiều của không gian con $W = \{x \in \mathbb{R}^4 : x_1 - x_2 + 2x_3 + x_4 = 0,\ 2x_1 - 2x_2 + 5x_3 + 3x_4 = 0\}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử Gauss ma trận hệ số:
$$
\begin{bmatrix} 1 & -1 & 2 & 1 \\ 2 & -2 & 5 & 3 \end{bmatrix} \to \begin{bmatrix} 1 & -1 & 2 & 1 \\ 0 & 0 & 1 & 1 \end{bmatrix} \to \begin{bmatrix} 1 & -1 & 0 & -1 \\ 0 & 0 & 1 & 1 \end{bmatrix}.
$$
Biến tự do $x_2 = s, x_4 = t$ cho $x_3 = -t$ và $x_1 = s + t$. Cơ sở của $W$ là $\{(1, 1, 0, 0), (1, 0, -1, 1)\}$ và $\dim W = 2$.

</details>

**Tầng 3 — Phân tích & Liên kết khái niệm.** Cho ba vector trong $\mathbb{R}^3$: $v_1 = (1, 0, 2)$, $v_2 = (0, 1, -1)$, $v_3 = (2, 3, k)$. Tìm $k$ để $\{v_1, v_2, v_3\}$ là cơ sở của $\mathbb{R}^3$, và cho biết $\dim(\operatorname{span}\{v_1, v_2, v_3\})$ trong trường hợp còn lại.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì có đúng $3$ vector trong $\mathbb{R}^3$ ($\dim \mathbb{R}^3 = 3$), theo Định lý 3(3) chúng là cơ sở khi và chỉ khi độc lập tuyến tính, tức $\det[v_1\ v_2\ v_3] \ne 0$. Tính định thức:
$$
\begin{vmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 2 & -1 & k \end{vmatrix} = 1(k + 3) + 2(0 - 2) = k - 1.
$$
Vậy họ là cơ sở khi $k \ne 1$. Khi $k = 1$, $v_3 = 2v_1 + 3v_2$, còn $v_1, v_2$ độc lập nên $\dim(\operatorname{span}\{v_1, v_2, v_3\}) = 2$.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Giả sử $\{v_1, v_2, v_3\}$ là một cơ sở của không gian vector $V$. Chứng minh rằng $\{v_1 + v_2,\ v_2 + v_3,\ v_3 + v_1\}$ cũng là một cơ sở của $V$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì $\dim V = 3$ và họ mới có đúng $3$ vector, theo Định lý 3(3) chỉ cần chứng minh tính độc lập tuyến tính. Giả sử
$$
c_1(v_1 + v_2) + c_2(v_2 + v_3) + c_3(v_3 + v_1) = 0 \implies (c_1 + c_3)v_1 + (c_1 + c_2)v_2 + (c_2 + c_3)v_3 = 0.
$$
Do $\{v_1, v_2, v_3\}$ độc lập, $c_1 + c_3 = 0$, $c_1 + c_2 = 0$, $c_2 + c_3 = 0$. Cộng ba phương trình được $2(c_1 + c_2 + c_3) = 0$, suy ra $c_1 = c_2 = c_3 = 0$.

</details>

**Tầng 5 — Khám phá & Mở rộng (Tự nghiên cứu).** Với số nguyên $n \ge 1$, xét không gian con $W = \{A \in M_{n \times n} : \operatorname{tr}(A) = 0\}$ gồm các ma trận vuông có vết bằng $0$, và không gian con $S = \{A \in M_{n \times n} : A^T = A\}$ gồm các ma trận đối xứng. Hãy tính $\dim W$, $\dim S$, $\dim(W \cap S)$ và $\dim(W + S)$ theo $n$.

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tìm một cơ sở và số chiều của nghiệm của $x_1 - 2x_2 + x_3 - x_4 = 0$ trong $\mathbb{R}^4$.

<details>
<summary>Đáp án</summary>

$x_1 = 2x_2 - x_3 + x_4$: cơ sở $(2, 1, 0, 0)$, $(-1, 0, 1, 0)$, $(1, 0, 0, 1)$; số chiều 3.

</details>

**Bài tập 2 (cơ bản).** Họ $\{1 + x,\ 1 - x,\ x^2\}$ có là cơ sở của $P_2$ không?

<details>
<summary>Đáp án</summary>

Có. Ba vector trong không gian chiều 3; chúng độc lập vì $a(1 + x) + b(1 - x) + cx^2 = 0$ cho $a + b = 0$, $a - b = 0$, $c = 0$.

</details>

**Bài tập 3 (vận dụng).** Tìm số chiều của không gian các ma trận $3 \times 3$ đối xứng và của không gian các ma trận $3 \times 3$ phản đối xứng.

<details>
<summary>Đáp án</summary>

6 và 3. Tổng $6 + 3 = 9 = \dim M_{3 \times 3}$, khớp với phân tích $A = \tfrac12(A + A^T) + \tfrac12(A - A^T)$ ở Bài 03-05.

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

**Bài tập 6 (cơ bản).** Ba vector $v_1 = (1, 2, -1)$, $v_2 = (2, 5, 0)$, $v_3 = (0, 1, 2)$ có lập thành một cơ sở của $\mathbb{R}^3$ không?

<details markdown="1">
<summary>Đáp án</summary>

Không. Lập ma trận $[v_1\ v_2\ v_3] = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ -1 & 0 & 2 \end{bmatrix}$ và khử Gauss: hàng 2 trừ $2$ lần hàng 1 được $(0, 1, 1)$, hàng 3 cộng hàng 1 được $(0, 2, 2)$, tỷ lệ nhau. Định thức bằng $0$ nên ba vector phụ thuộc tuyến tính ($2v_1 - v_2 + v_3 = 0$).

</details>

**Bài tập 7 (cơ bản).** Tìm một cơ sở và số chiều của $W = \operatorname{span}\{(1, 1, 0, 1), (2, 0, 1, -1), (0, 2, -1, 3), (1, -1, 1, -2)\}$.

<details markdown="1">
<summary>Đáp án</summary>

Xếp 4 vector thành các cột của $A$ và khử Gauss: cột 1 và cột 2 có chốt, cột 3 bằng cột 1 trừ cột 2 (cũng đúng với tọa độ: $(1,1,0,1) - (2,0,1,-1) = (-1, 1, -1, 2)$? Kiểm tra lại: $2v_1 - v_2 = (0, 2, -1, 3) = v_3$, và $v_2 - v_1 = (1, -1, 1, -2) = v_4$). Vậy $\dim W = 2$, một cơ sở là $\{(1, 1, 0, 1), (2, 0, 1, -1)\}$.

</details>

**Bài tập 8 (vận dụng).** Bổ sung họ độc lập tuyến tính $\{(1, 1, 0, 0), (0, 1, 1, 0)\}$ thành một cơ sở của $\mathbb{R}^4$.

<details markdown="1">
<summary>Đáp án</summary>

Thêm $e_3 = (0, 0, 1, 0)$ và $e_4 = (0, 0, 0, 1)$ (hoặc $e_1, e_4$). Kiểm tra ma trận $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$ là tam giác dưới có đường chéo toàn $1$, nên 4 vector độc lập tuyến tính và lập thành cơ sở của $\mathbb{R}^4$.

</details>

**Bài tập 9 (vận dụng).** Tìm số chiều và chỉ ra một cơ sở của không gian con $W = \{A \in M_{2 \times 2} : \operatorname{tr}(A) = 0 \text{ và } A = A^T\}$.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ thoả $A = A^T$ cho $b = c$, và $\operatorname{tr}(A) = 0$ cho $d = -a$. Vậy $A = a\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} + b\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Số chiều là $2$, cơ sở gồm $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ và $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.

</details>

**Bài tập 10 (vận dụng).** Một cánh tay robot có 4 khớp quay với dịch chuyển góc nhỏ $(\Delta\theta_1, \Delta\theta_2, \Delta\theta_3, \Delta\theta_4) \in \mathbb{R}^4$. Yêu cầu đầu kẹp di chuyển trên một đường thẳng cố định áp đặt $2$ ràng buộc tuyến tính độc lập lên các $\Delta\theta_i$. Robot còn bao nhiêu bậc tự do? Giải thích bằng khái niệm số chiều.

<details markdown="1">
<summary>Đáp án</summary>

Không gian các dịch chuyển thoả mãn $2$ ràng buộc tuyến tính độc lập là hạt nhân của một ma trận $2 \times 4$ có hạng $2$, nên có số chiều $4 - 2 = 2$. Vậy robot còn $2$ bậc tự do.

</details>

**Bài tập 11 (nâng cao).** Cho $\dim V = n$ và $U, W$ là hai không gian con của $V$ sao cho $\dim U + \dim W > n$. Chứng minh $U \cap W \ne \{\mathbf{0}\}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $U + W \subseteq V$ nên $\dim(U + W) \le n$. Theo công thức chiều ở Bài tập 4: $\dim(U \cap W) = \dim U + \dim W - \dim(U + W) \ge \dim U + \dim W - n > 0$. Vì số chiều lớn hơn $0$, $U \cap W$ phải chứa ít nhất một vector khác $\mathbf{0}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cơ sở = độc lập tuyến tính + sinh ra $V$; mỗi vector có biểu diễn duy nhất theo cơ sở.
- Mọi cơ sở có cùng số phần tử, gọi là $\dim V$. $\dim \mathbb{R}^n = n$, $\dim P_n = n + 1$, $\dim M_{m \times n} = mn$.
- Hệ sinh rút gọn được thành cơ sở; họ độc lập bổ sung được thành cơ sở; với đúng $n = \dim V$ vector chỉ cần kiểm tra một điều kiện.
- Từ hệ sinh: lấy các cột chốt của ma trận ban đầu. Từ hệ thuần nhất: mỗi biến tự do cho một vector cơ sở.
</div>
