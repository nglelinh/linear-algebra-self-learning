---
layout: post
title: "Bốn không gian con cơ bản"
chapter: '05'
order: 4
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "Không gian cột, không gian hàng, hạt nhân và hạt nhân trái của một ma trận: cách tìm cơ sở, số chiều và ý nghĩa của từng không gian."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa không gian cột, không gian hàng, hạt nhân và hạt nhân của $A^T$;
- tìm cơ sở của cả bốn không gian từ dạng bậc thang của $A$;
- giải thích vì sao $\dim \operatorname{Col} A = \dim \operatorname{Row} A$;
- dùng hạt nhân trái để viết điều kiện có nghiệm của $Ax = b$.

</div>

## Ví dụ mở đầu

Cho

$$
A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix} .
$$

Với vế phải $b$ nào thì $Ax = b$ có nghiệm? $Ax$ là tổ hợp các cột của $A$ (Bài 3.2), nên câu hỏi là: $b$ có thuộc span các cột không. Để ý hàng 3 bằng hàng 1 cộng hàng 2. Vậy với mọi $x$, thành phần thứ ba của $Ax$ bằng tổng hai thành phần đầu, và điều kiện cần là $b_3 = b_1 + b_2$. Bài này cho thấy đó cũng là điều kiện đủ, và cho cách tìm những điều kiện như vậy một cách hệ thống.

## Bốn không gian

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Cho $A$ cỡ $m \times n$.

- *Không gian cột* $\operatorname{Col} A$: span các cột của $A$, là không gian con của $\mathbb{R}^m$. Đó là tập các $b$ để $Ax = b$ có nghiệm.
- *Không gian hàng* $\operatorname{Row} A$: span các hàng của $A$ (xem như vectơ trong $\mathbb{R}^n$); $\operatorname{Row} A = \operatorname{Col} A^T$.
- *Hạt nhân* $\operatorname{Nul} A = \{x \in \mathbb{R}^n : Ax = 0\}$.
- *Hạt nhân trái* $\operatorname{Nul} A^T = \{y \in \mathbb{R}^m : A^T y = 0\}$, tức các $y$ với $y^T A = 0$.
</div>

Hai không gian nằm trong $\mathbb{R}^n$ (hàng và hạt nhân), hai không gian nằm trong $\mathbb{R}^m$ (cột và hạt nhân trái).

## Tìm cơ sở từ dạng bậc thang

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Nếu $A$ biến thành $U$ bằng các phép biến đổi hàng thì:

1. $\operatorname{Row} A = \operatorname{Row} U$;
2. $\operatorname{Nul} A = \operatorname{Nul} U$;
3. các cột của $A$ và các cột của $U$ có cùng quan hệ tuyến tính: $\sum c_j a_j = 0 \iff \sum c_j u_j = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Mỗi hàng mới là tổ hợp của các hàng cũ, nên $\operatorname{Row} U \subseteq \operatorname{Row} A$; các phép biến đổi đảo ngược được nên có chiều ngược lại. (2) Hệ tương đương có cùng tập nghiệm (Bài 2.2). (3) $\sum c_j a_j = 0$ nghĩa là $c \in \operatorname{Nul} A$, và $\sum c_j u_j = 0$ nghĩa là $c \in \operatorname{Nul} U$; dùng (2).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Gọi $U$ là dạng bậc thang của $A$, có $r$ cột chốt.

1. Các hàng khác 0 của $U$ là cơ sở của $\operatorname{Row} A$.
2. Các cột của $A$ (không phải của $U$) ở vị trí cột chốt là cơ sở của $\operatorname{Col} A$.
3. Các vectơ nghiệm đặc biệt (mỗi biến tự do cho một vectơ) là cơ sở của $\operatorname{Nul} A$.

Do đó $\dim \operatorname{Row} A = \dim \operatorname{Col} A = r = \operatorname{rank} A$, và $\dim \operatorname{Nul} A = n - r$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Các hàng khác 0 sinh ra $\operatorname{Row} U = \operatorname{Row} A$. Chúng độc lập: mỗi hàng có chốt ở một cột mà các hàng dưới đều bằng 0 ở đó, nên trong một tổ hợp bằng 0, hệ số của hàng trên cùng phải bằng 0, rồi tới hàng tiếp theo. (2) Trong $U$, các cột chốt độc lập và mọi cột khác là tổ hợp của chúng (đọc từ dạng bậc thang rút gọn). Theo Bổ đề 1(3), các quan hệ này giữ nguyên với cột của $A$. (3) Nghiệm tổng quát của $Ax = 0$ là tổ hợp của các nghiệm đặc biệt (Bài 2.5), và chúng độc lập vì nghiệm đặc biệt thứ $k$ có số 1 ở vị trí biến tự do thứ $k$, còn các nghiệm đặc biệt khác có số 0 ở đó.
</div>

Chú ý: các cột của $U$ thường *không* nằm trong $\operatorname{Col} A$. Phép biến đổi hàng làm thay đổi không gian cột, chỉ giữ nguyên quan hệ giữa các cột.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A$ ở ví dụ mở đầu, $R_2 - 2R_1$, $R_3 - 3R_1$, rồi $R_3 - R_2$:

$$
U = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Chốt ở cột 1 và 3, $r = 2$, biến tự do $x_2 = s$, $x_4 = t$.

- $\operatorname{Row} A$: cơ sở $(1, 2, 0, 1)$, $(0, 0, 1, 1)$. Chiều 2.
- $\operatorname{Col} A$: cột 1 và cột 3 của $A$, tức $(1, 2, 3)$ và $(0, 1, 1)$. Chiều 2: một mặt phẳng trong $\mathbb{R}^3$.
- $\operatorname{Nul} A$: $x_3 = -t$, $x_1 = -2s - t$, nên cơ sở $(-2, 1, 0, 0)$ và $(-1, 0, -1, 1)$. Chiều $4 - 2 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (hạt nhân trái).** Tìm $y$ với $A^T y = 0$. Quan hệ "hàng 3 = hàng 1 + hàng 2" viết là $-r_1 - r_2 + r_3 = 0$, tức $y = (-1, -1, 1)$. Vì $m - r = 3 - 2 = 1$ (Bài 5.5), đây là cơ sở của $\operatorname{Nul} A^T$.

Một cách tìm tổng quát: khử trên $[A \mid I]$; các hàng của phần bên phải đứng cạnh hàng 0 của $U$ cho cơ sở của $\operatorname{Nul} A^T$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (điều kiện có nghiệm).** Nếu $Ax = b$ thì $y^T b = y^T A x = 0$ với mọi $y \in \operatorname{Nul} A^T$. Với $y = (-1, -1, 1)$: $b_3 = b_1 + b_2$. Ngược lại, khử $[A \mid b]$ cho hàng cuối $[0\ 0\ 0\ 0 \mid b_3 - b_1 - b_2]$, nên điều kiện này cũng đủ. Ví dụ $b = (1, 1, 2)$ có nghiệm, $b' = (1, 1, 3)$ không. Về hình học: $\operatorname{Col} A$ là mặt phẳng $-b_1 - b_2 + b_3 = 0$ với pháp tuyến $y$.
</div>

## Ứng dụng: kiểm tra dữ liệu và định luật Kirchhoff

Trong một mạch điện, ma trận liên thuộc $A$ (hàng là dây, cột là nút) cho hiệu điện thế trên các dây: $e = Av$, với $v$ là điện thế tại các nút. Một vectơ hiệu điện thế đo được $e$ hợp lệ khi và chỉ khi $e \in \operatorname{Col} A$, tức $y^T e = 0$ với mọi $y \in \operatorname{Nul} A^T$. Mỗi $y$ như vậy ứng với một vòng kín trong mạch, và điều kiện $y^T e = 0$ chính là định luật Kirchhoff về điện áp: tổng hiệu điện thế quanh một vòng bằng 0. Hạt nhân trái cho ta đúng những "phép kiểm tra" mà dữ liệu phải thoả.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?show=row" title="Minh hoạ: bốn không gian con cơ bản (phần ℝ³)" description="Xoay hình: Row A vuông góc với Nul A; Col A là tập mọi Ax." height="760px" %}

### Video ngắn: Không gian cột: một mặt phẳng

{% include reel.html src="column-space-3d.mp4" caption="A có ba cột (1; 0; 1), (0; 1; 1), (1; 1; 2) nhưng cột ba = cột một + cột hai, nên mọi Ax nằm trên mặt phẳng z = x + y. b = (2; 1; 3) nằm trên đó nên Ax = b có nghiệm, b' = (1; 1; 0) thì không. Hạng 2, không gian null là đường t(1; 1; −1). Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Tìm cơ sở của bốn không gian con của $\begin{bmatrix} 1 & 3 \\ 2 & 6 \end{bmatrix}$ và vẽ chúng.

<details>
<summary>Đáp án</summary>

$\operatorname{Col}$: $(1, 2)$. $\operatorname{Row}$: $(1, 3)$. $\operatorname{Nul}$: $(-3, 1)$. $\operatorname{Nul} A^T$: $(-2, 1)$. Bốn đường thẳng qua gốc; $\operatorname{Nul} A \perp \operatorname{Row} A$ và $\operatorname{Nul} A^T \perp \operatorname{Col} A$.

</details>

**Bài tập 2 (cơ bản).** Với $A$ ở Ví dụ 1, kiểm tra $(1, 2, 3) \cdot (-1, -1, 1) = 0$ và $(1, 2, 0, 1) \cdot (-2, 1, 0, 0) = 0$. Bạn nhận xét gì?

<details>
<summary>Đáp án</summary>

Cả hai bằng 0. Mỗi vectơ của $\operatorname{Nul} A$ vuông góc với mọi hàng của $A$ (vì $Ax = 0$ nghĩa là từng hàng nhân vô hướng với $x$ bằng 0). Chương 7 phát triển điều này.

</details>

**Bài tập 3 (vận dụng).** Tìm điều kiện trên $b$ để hệ $x_1 + x_2 = b_1$, $x_2 + x_3 = b_2$, $x_1 - x_3 = b_3$ có nghiệm.

<details>
<summary>Đáp án</summary>

Hàng 1 trừ hàng 2 bằng hàng 3, nên $b_1 - b_2 - b_3 = 0$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh $\operatorname{Col}(AB) \subseteq \operatorname{Col} A$ và $\operatorname{Nul} B \subseteq \operatorname{Nul}(AB)$. Suy ra $\operatorname{rank}(AB) \le \operatorname{rank} A$.

<details>
<summary>Đáp án</summary>

$ABx = A(Bx)$ là tổ hợp các cột của $A$. Nếu $Bx = 0$ thì $ABx = 0$. Không gian con có chiều không quá không gian chứa nó (Định lý 3, Bài 5.3).

</details>

**Bài tập 5 (lập trình).** Dùng `A.columnspace()`, `A.rowspace()`, `A.nullspace()`, `A.T.nullspace()` của SymPy để kiểm tra Ví dụ 1 và 2.

<details>
<summary>Đáp án</summary>

SymPy trả về $(1, 2, 3)$, $(0, 1, 1)$; $(1, 2, 0, 1)$, $(0, 0, 1, 1)$; $(-2, 1, 0, 0)$, $(-1, 0, -1, 1)$; $(-1, -1, 1)$.

</details>

## Bài tập rèn luyện thêm: Bốn không gian con cơ bản (10 bài)

1. Tìm cơ sở cho cả $4$ không gian con $C(A), N(A), C(A^T), N(A^T)$ của $A = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$.
2. Thực hiện yêu cầu tương tự cho $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \\ 1 & 1 & 1 \end{pmatrix}$.
3. Kiểm chứng $N(A) \perp C(A^T)$ trên ma trận ở bài 1.
4. Một ma trận $A$ cỡ $4\times 6$ có $\dim N(A) = 4$. Tìm hạng $r$ và $\dim N(A^T)$.
5. Tìm ma trận $A$ sao cho $C(A)$ sinh bởi $(1, 2, 1)^T$ và $N(A)$ sinh bởi $(1, -1)^T$.
6. Giải thích vì sao một hệ $Ax = b$ có nghiệm khi và chỉ khi $b \perp N(A^T)$.
7. Cho $A = u v^T$ với $u \in \mathbb{R}^m \setminus \{0\}$, $v \in \mathbb{R}^n \setminus \{0\}$. Tìm số chiều của $4$ không gian con của $A$.
8. Chứng minh $\text{rank}(A^T A) = \text{rank}(A)$.
9. Nếu $C(A) = \mathbb{R}^3$ với $A$ cỡ $3\times 5$, hỏi $N(A^T)$ có những vectơ nào?
10. Với $A$ cỡ $m\times n$, chứng minh $\dim C(A) + \dim N(A) = n$ và $\dim C(A^T) + \dim N(A^T) = m$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $C(A)$: $(1, 3)^T$; $N(A)$: $(-2, 1)^T$; $C(A^T)$: $(1, 2)^T$; $N(A^T)$: $(-3, 1)^T$.
2. $r = 2$: $C(A)$ từ 2 cột đầu; $N(A)$: $(-2, 1, 1)^T$; $C(A^T)$ từ 2 hàng đầu; $N(A^T)$: $(-1, -1, 1)^T$.
3. $(-2, 1)\cdot(1, 2) = 0$.
4. $r = 2$, $\dim N(A^T) = 4 - 2 = 2$.
5. $A = \begin{pmatrix} 1 & 1 \\ 2 & 2 \\ 1 & 1 \end{pmatrix}$.
6. Định lý Fredholm: $C(A) = (N(A^T))^\perp$.
7. $r = 1 \implies \dim C(A) = \dim C(A^T) = 1$, $\dim N(A) = n-1$, $\dim N(A^T) = m-1$.
8. $A^T A x = 0 \iff \lVert Ax\rVert^2 = 0 \iff Ax = 0$, nên $N(A^T A) = N(A)$.
9. Chỉ có vectơ $\vec{0}$.
10. Đếm số cột có pivot và cột tự do của $A$ và $A^T$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Col} A, \operatorname{Nul} A^T \subseteq \mathbb{R}^m$; $\operatorname{Row} A, \operatorname{Nul} A \subseteq \mathbb{R}^n$.
- Hàng khác 0 của $U$: cơ sở của $\operatorname{Row} A$. Cột chốt *của $A$*: cơ sở của $\operatorname{Col} A$. Nghiệm đặc biệt: cơ sở của $\operatorname{Nul} A$.
- $\dim \operatorname{Col} A = \dim \operatorname{Row} A = \operatorname{rank} A$.
- $Ax = b$ có nghiệm $\iff y^T b = 0$ với mọi $y \in \operatorname{Nul} A^T$.
</div>
