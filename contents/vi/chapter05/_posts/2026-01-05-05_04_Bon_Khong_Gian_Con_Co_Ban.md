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

## 1. Bài toán mở đầu

Xét ma trận

$$
A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \\ 3 & 6 & 1 & 4 \end{bmatrix} .
$$

Với vế phải $b = (b_1, b_2, b_3)^T$ nào thì phương trình $Ax = b$ có nghiệm? Ta biết $Ax$ là tổ hợp tuyến tính các cột của $A$ (Bài 03-02), nên câu hỏi tương đương với việc $b$ có nằm trong $\operatorname{span}$ các cột của $A$ hay không. Quan sát nhanh thấy hàng $3$ của $A$ đúng bằng hàng $1$ cộng hàng $2$. Do đó với mọi $x$, thành phần thứ ba của $Ax$ luôn bằng tổng hai thành phần đầu, kéo theo điều kiện cần $b_3 = b_1 + b_2$.

**Câu hỏi:** Điều kiện $b_3 = b_1 + b_2$ có đồng thời là điều kiện đủ để $Ax = b$ có nghiệm hay không, và làm thế nào để đọc trực tiếp từ dạng bậc thang của $A$ toàn bộ cấu trúc nghiệm (trong $\mathbb{R}^n$) lẫn điều kiện có nghiệm (trong $\mathbb{R}^m$)?

## 2. Trực giác và Khám phá

Mỗi ma trận $A$ cỡ $m \times n$ tự nhiên sinh ra **bốn không gian con** — hai không gian nằm trong không gian đầu vào $\mathbb{R}^n$, và hai không gian nằm trong không gian đầu ra $\mathbb{R}^m$:

- Trong $\mathbb{R}^n$: **không gian hàng** $\operatorname{Row} A$ chứa các tổ hợp hàng (các tổ hợp đóng góp vào đầu ra), còn **hạt nhân** $\operatorname{Nul} A$ chứa mọi vector $x$ bị $A$ triệt tiêu về $0$.
- Trong $\mathbb{R}^m$: **không gian cột** $\operatorname{Col} A$ chứa mọi vế phải $b$ mà $Ax = b$ giải được, còn **hạt nhân trái** $\operatorname{Nul} A^T$ chứa mọi ràng buộc $y$ mà các thành phần của $Ax$ phải thoả ($y^T b = 0$).

Khi khử Gauss $A \to U$, các phép biến đổi hàng giữ nguyên $\operatorname{Row} A$ và $\operatorname{Nul} A$, đồng thời bảo toàn mọi quan hệ tuyến tính giữa các cột (dù làm đổi chính các cột). Nhờ đó chỉ một lần khử Gauss đã cho cơ sở của cả ba không gian $\operatorname{Row} A$, $\operatorname{Col} A$, $\operatorname{Nul} A$ — và khử trên $[A \mid I]$ cho nốt $\operatorname{Nul} A^T$.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html?show=row" title="Minh hoạ: bốn không gian con cơ bản (phần ℝ³)" description="Xoay hình: Row A vuông góc với Nul A; Col A là tập mọi Ax." height="760px" %}

### Video ngắn: Không gian cột: một mặt phẳng

{% include reel.html src="column-space-3d.mp4" caption="A có ba cột (1; 0; 1), (0; 1; 1), (1; 1; 2) nhưng cột ba = cột một + cột hai, nên mọi Ax nằm trên mặt phẳng z = x + y. b = (2; 1; 3) nằm trên đó nên Ax = b có nghiệm, b' = (1; 1; 0) thì không. Hạng 2, không gian null là đường t(1; 1; −1). Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bốn không gian con cơ bản).** Cho $A$ cỡ $m \times n$.

- *Không gian cột* $\operatorname{Col} A$: $\operatorname{span}$ các cột của $A$, là không gian con của $\mathbb{R}^m$. Đó là tập các $b$ để $Ax = b$ có nghiệm.
- *Không gian hàng* $\operatorname{Row} A$: $\operatorname{span}$ các hàng của $A$ (xem như vector trong $\mathbb{R}^n$); $\operatorname{Row} A = \operatorname{Col} A^T$.
- *Hạt nhân* $\operatorname{Nul} A = \{x \in \mathbb{R}^n : Ax = 0\}$, là không gian con của $\mathbb{R}^n$.
- *Hạt nhân trái* $\operatorname{Nul} A^T = \{y \in \mathbb{R}^m : A^T y = 0\}$, tức các $y \in \mathbb{R}^m$ với $y^T A = 0$.
</div>

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Bất biến qua phép biến đổi hàng).** Nếu $A$ biến thành $U$ bằng các phép biến đổi hàng thì:

1. $\operatorname{Row} A = \operatorname{Row} U$;
2. $\operatorname{Nul} A = \operatorname{Nul} U$;
3. các cột của $A$ và các cột của $U$ có cùng quan hệ tuyến tính: $\sum c_j a_j = 0 \iff \sum c_j u_j = 0$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Mỗi hàng mới là tổ hợp của các hàng cũ, nên $\operatorname{Row} U \subseteq \operatorname{Row} A$; các phép biến đổi đảo ngược được nên có chiều ngược lại.

(2) Hệ tương đương có cùng tập nghiệm (Bài 02-02).

(3) $\sum c_j a_j = 0$ nghĩa là $c \in \operatorname{Nul} A$, và $\sum c_j u_j = 0$ nghĩa là $c \in \operatorname{Nul} U$; áp dụng (2).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Cơ sở từ dạng bậc thang).** Gọi $U$ là dạng bậc thang của $A$, có $r$ cột chốt.

1. Các hàng khác $0$ của $U$ là cơ sở của $\operatorname{Row} A$.
2. Các cột của $A$ (không phải của $U$) ở vị trí cột chốt là cơ sở của $\operatorname{Col} A$.
3. Các vector nghiệm đặc biệt (mỗi biến tự do cho một vector) là cơ sở của $\operatorname{Nul} A$.

Do đó $\dim \operatorname{Row} A = \dim \operatorname{Col} A = r = \operatorname{rank} A$, và $\dim \operatorname{Nul} A = n - r$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Các hàng khác $0$ sinh ra $\operatorname{Row} U = \operatorname{Row} A$. Chúng độc lập: mỗi hàng có chốt ở một cột mà các hàng dưới đều bằng $0$ ở đó, nên trong một tổ hợp bằng $0$, hệ số của hàng trên cùng phải bằng $0$, rồi lần lượt tới các hàng tiếp theo.

(2) Trong $U$, các cột chốt độc lập và mọi cột khác là tổ hợp của chúng (đọc từ dạng bậc thang rút gọn). Theo Bổ đề 1(3), các quan hệ này giữ nguyên với cột của $A$.

(3) Nghiệm tổng quát của $Ax = 0$ là tổ hợp của các nghiệm đặc biệt (Bài 02-05), và chúng độc lập vì nghiệm đặc biệt thứ $k$ có số $1$ ở vị trí biến tự do thứ $k$, còn các nghiệm đặc biệt khác có số $0$ ở đó.
</div>

Chú ý: các cột của $U$ thường *không* nằm trong $\operatorname{Col} A$. Phép biến đổi hàng làm thay đổi không gian cột, chỉ giữ nguyên quan hệ giữa các cột.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm cơ sở của $\operatorname{Row} A$, $\operatorname{Col} A$, $\operatorname{Nul} A$).** Với $A$ ở bài toán mở đầu, thực hiện $R_2 - 2R_1$, $R_3 - 3R_1$, rồi $R_3 - R_2$:

$$
U = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Chốt ở cột $1$ và $3$, $r = 2$, biến tự do $x_2 = s$, $x_4 = t$.

- $\operatorname{Row} A$: cơ sở $(1, 2, 0, 1)$, $(0, 0, 1, 1)$. Số chiều $2$.
- $\operatorname{Col} A$: cột $1$ và cột $3$ của $A$, tức $(1, 2, 3)$ và $(0, 1, 1)$. Số chiều $2$: một mặt phẳng trong $\mathbb{R}^3$.
- $\operatorname{Nul} A$: $x_3 = -t$, $x_1 = -2s - t$, nên cơ sở là $(-2, 1, 0, 0)$ và $(-1, 0, -1, 1)$. Số chiều $4 - 2 = 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hạt nhân trái).** Tìm $y$ với $A^T y = 0$. Quan hệ "hàng $3$ = hàng $1$ + hàng $2$" viết là $-r_1 - r_2 + r_3 = 0$, tức $y = (-1, -1, 1)$. Vì $m - r = 3 - 2 = 1$ (Bài 05-05), đây là cơ sở của $\operatorname{Nul} A^T$.

Một cách tìm tổng quát: khử trên $[A \mid I]$; các hàng của phần bên phải đứng cạnh hàng $0$ của $U$ cho cơ sở của $\operatorname{Nul} A^T$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Điều kiện có nghiệm).** Nếu $Ax = b$ thì $y^T b = y^T A x = 0$ với mọi $y \in \operatorname{Nul} A^T$. Với $y = (-1, -1, 1)$ ta được $b_3 = b_1 + b_2$. Ngược lại, khử $[A \mid b]$ cho hàng cuối $[0\ 0\ 0\ 0 \mid b_3 - b_1 - b_2]$, nên điều kiện này cũng đủ. Chẳng hạn $b = (1, 1, 2)$ có nghiệm, còn $b' = (1, 1, 3)$ thì vô nghiệm. Về hình học: $\operatorname{Col} A$ là mặt phẳng $-b_1 - b_2 + b_3 = 0$ với pháp tuyến $y$.
</div>

## 5. Ứng dụng

Trong một mạch điện, ma trận liên thuộc $A$ (hàng là dây dẫn, cột là nút) cho hiệu điện thế trên các dây theo điện thế tại các nút: $e = Av$. Một vector hiệu điện thế đo được $e$ hợp lệ khi và chỉ khi $e \in \operatorname{Col} A$, tức $y^T e = 0$ với mọi $y \in \operatorname{Nul} A^T$.

Mỗi vector $y \in \operatorname{Nul} A^T$ tương ứng với một vòng kín trong mạch, và điều kiện $y^T e = 0$ chính là **định luật Kirchhoff về điện áp**: tổng hiệu điện thế quanh một vòng kín bằng $0$. Như vậy hạt nhân trái cho ta đúng những "phép kiểm tra nhất quán" mà dữ liệu đo phải thoả mãn.

## 6. Bài tập và mở rộng

### Hệ thống bài tập 5 tầng

**Tầng 1 — Nhận diện & Kiểm tra nhanh.** Cho ma trận $A$ cỡ $3 \times 5$. Không gian con nào trong bốn không gian cơ bản nằm trong $\mathbb{R}^3$ và không gian nào nằm trong $\mathbb{R}^5$?

<details markdown="1">
<summary>Đáp án</summary>

- $\operatorname{Col} A$ và $\operatorname{Nul} A^T$ nằm trong $\mathbb{R}^3$.
- $\operatorname{Row} A$ và $\operatorname{Nul} A$ nằm trong $\mathbb{R}^5$.

</details>

**Tầng 2 — Tính toán & Kỹ thuật cơ bản.** Tìm cơ sở và số chiều của cả bốn không gian con cơ bản của ma trận $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 0 & 1 & 1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử Gauss $[A \mid I]$: đổi chỗ hàng $2$ và $3$ sau khi khử $R_2 - 2R_1$:
$$
U = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix}.
$$
- Chốt ở cột $1, 2$ ($r = 2$): cơ sở $\operatorname{Row} A$ là $\{(1, 2, 1), (0, 1, 1)\}$; cơ sở $\operatorname{Col} A$ là $\{(1, 2, 0), (2, 4, 1)\}$ (cột $1, 2$ của $A$).
- Biến tự do $x_3 = t$: $x_2 = -t$, $x_1 = t$, nên cơ sở $\operatorname{Nul} A$ là $\{(1, -1, 1)\}$.
- Hàng $2$ của $A$ gấp đôi hàng $1$: $-2r_1 + r_2 = 0$, nên cơ sở $\operatorname{Nul} A^T$ là $\{(-2, 1, 0)\}$.

</details>

**Tầng 3 — Phân tích & Liên kết khái niệm.** Hãy giải thích bằng một ví dụ $2 \times 2$ cụ thể vì sao ta phải lấy các cột chốt của ma trận ban đầu $A$ làm cơ sở cho $\operatorname{Col} A$, chứ không được lấy các cột chốt của dạng bậc thang $U$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Xét $A = \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix}$. Phép biến đổi $R_2 - R_1$ cho $U = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$. Cột chốt của $A$ là $(1, 1)^T$, sinh ra đường thẳng $y = x$ ($\operatorname{Col} A$); còn cột chốt của $U$ là $(1, 0)^T$, sinh ra trục $x$ ($\ne \operatorname{Col} A$). Phép biến đổi hàng làm thay đổi không gian cột.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Chứng minh rằng mọi vector $x \in \operatorname{Nul} A$ đều trực giao (tích vô hướng bằng $0$) với mọi vector $r \in \operatorname{Row} A$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Gọi các hàng của $A$ là $r_1^T, \dots, r_m^T$. Vì $x \in \operatorname{Nul} A$, ta có $Ax = 0$, nghĩa là $r_i \cdot x = 0$ với mọi $i = 1, \dots, m$. Mọi vector $r \in \operatorname{Row} A$ đều có dạng $r = \sum_{i=1}^m c_i r_i$, nên $r \cdot x = \sum_{i=1}^m c_i (r_i \cdot x) = 0$.

</details>

**Tầng 5 — Khám phá & Mở rộng (Tự nghiên cứu).** Cho ma trận $A \in M_{m \times n}$ và giả sử ta biết cơ sở của cả bốn không gian con. Hãy thiết lập thuật toán dựa trên $[A \mid I]$ để đồng thời đọc ra dạng bậc thang rút gọn $R$ của $A$ và ma trận khả nghịch $E$ thoả $EA = R$, rồi giải thích vì sao $m - r$ hàng cuối của $E$ luôn lập thành một cơ sở của $\operatorname{Nul} A^T$.

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Tìm cơ sở của bốn không gian con của $\begin{bmatrix} 1 & 3 \\ 2 & 6 \end{bmatrix}$ và vẽ chúng.

<details>
<summary>Đáp án</summary>

$\operatorname{Col}$: $(1, 2)$. $\operatorname{Row}$: $(1, 3)$. $\operatorname{Nul}$: $(-3, 1)$. $\operatorname{Nul} A^T$: $(-2, 1)$. Bốn đường thẳng qua gốc; $\operatorname{Nul} A \perp \operatorname{Row} A$ và $\operatorname{Nul} A^T \perp \operatorname{Col} A$.

</details>

**Bài tập 2 (cơ bản).** Với $A$ ở Ví dụ 1, kiểm tra $(1, 2, 3) \cdot (-1, -1, 1) = 0$ và $(1, 2, 0, 1) \cdot (-2, 1, 0, 0) = 0$. Bạn nhận xét gì?

<details>
<summary>Đáp án</summary>

Cả hai bằng 0. Mỗi vector của $\operatorname{Nul} A$ vuông góc với mọi hàng của $A$ (vì $Ax = 0$ nghĩa là từng hàng nhân vô hướng với $x$ bằng 0). Chương 7 phát triển điều này.

</details>

**Bài tập 3 (vận dụng).** Tìm điều kiện trên $b$ để hệ $x_1 + x_2 = b_1$, $x_2 + x_3 = b_2$, $x_1 - x_3 = b_3$ có nghiệm.

<details>
<summary>Đáp án</summary>

Hàng 1 trừ hàng 2 bằng hàng 3, nên $b_1 - b_2 - b_3 = 0$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh $\operatorname{Col}(AB) \subseteq \operatorname{Col} A$ và $\operatorname{Nul} B \subseteq \operatorname{Nul}(AB)$. Suy ra $\operatorname{rank}(AB) \le \operatorname{rank} A$.

<details>
<summary>Đáp án</summary>

$ABx = A(Bx)$ là tổ hợp các cột của $A$. Nếu $Bx = 0$ thì $ABx = 0$. Không gian con có chiều không quá không gian chứa nó (Định lý 3, Bài 05-03).

</details>

**Bài tập 5 (lập trình).** Dùng `A.columnspace()`, `A.rowspace()`, `A.nullspace()`, `A.T.nullspace()` của SymPy để kiểm tra Ví dụ 1 và 2.

<details>
<summary>Đáp án</summary>

SymPy trả về $(1, 2, 3)$, $(0, 1, 1)$; $(1, 2, 0, 1)$, $(0, 0, 1, 1)$; $(-2, 1, 0, 0)$, $(-1, 0, -1, 1)$; $(-1, -1, 1)$.

</details>

### Bài tập rèn luyện thêm: Bốn không gian con cơ bản (10 bài)

1. Tìm cơ sở cho cả $4$ không gian con $C(A), N(A), C(A^T), N(A^T)$ của $A = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$.
2. Thực hiện yêu cầu tương tự cho $A = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \\ 1 & 1 & 1 \end{pmatrix}$.
3. Kiểm chứng $N(A) \perp C(A^T)$ trên ma trận ở bài 1.
4. Một ma trận $A$ cỡ $4\times 6$ có $\dim N(A) = 4$. Tìm hạng $r$ và $\dim N(A^T)$.
5. Tìm ma trận $A$ sao cho $C(A)$ sinh bởi $(1, 2, 1)^T$ và $N(A)$ sinh bởi $(1, -1)^T$.
6. Giải thích vì sao một hệ $Ax = b$ có nghiệm khi và chỉ khi $b \perp N(A^T)$.
7. Cho $A = u v^T$ với $u \in \mathbb{R}^m \setminus \{0\}$, $v \in \mathbb{R}^n \setminus \{0\}$. Tìm số chiều của $4$ không gian con của $A$.
8. Chứng minh $\text{rank}(A^T A) = \text{rank}(A)$.
9. Nếu $C(A) = \mathbb{R}^3$ với $A$ cỡ $3\times 5$, hỏi $N(A^T)$ có những vector nào?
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
9. Chỉ có vector $\vec{0}$.
10. Đếm số cột có pivot và cột tự do của $A$ và $A^T$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{Col} A, \operatorname{Nul} A^T \subseteq \mathbb{R}^m$; $\operatorname{Row} A, \operatorname{Nul} A \subseteq \mathbb{R}^n$.
- Hàng khác $0$ của $U$ là cơ sở của $\operatorname{Row} A$; cột chốt *của $A$* là cơ sở của $\operatorname{Col} A$; các nghiệm đặc biệt là cơ sở của $\operatorname{Nul} A$.
- $\dim \operatorname{Col} A = \dim \operatorname{Row} A = \operatorname{rank} A$.
- $Ax = b$ có nghiệm $\iff y^T b = 0$ với mọi $y \in \operatorname{Nul} A^T$.
</div>
