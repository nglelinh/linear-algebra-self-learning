---
layout: post
title: "Ma trận sơ cấp và phân rã LU"
chapter: '03'
order: 4
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Mỗi phép biến đổi sơ cấp là nhân trái với một ma trận sơ cấp; khử Gauss cho A = LU, và PA = LU khi cần đổi hàng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết ma trận sơ cấp ứng với một phép biến đổi sơ cấp trên hàng, và nghịch đảo của nó;
- phân rã $A = LU$ bằng cách ghi lại các hệ số nhân của khử Gauss;
- giải $Ax = b$ bằng hai lần thế: $Ly = b$ rồi $Ux = y$;
- dùng $PA = LU$ khi khử cần đổi hàng.

</div>

## Ví dụ mở đầu

Một kỹ sư kết cấu phải tính độ võng của cùng một khung thép dưới 50 trường hợp tải trọng khác nhau. Mỗi trường hợp là một hệ $Ax = b_k$ với cùng ma trận $A$ (độ cứng của khung) và vế phải $b_k$ khác nhau. Khử Gauss 50 lần là lãng phí: phần tốn kém ($\approx n^3/3$ phép nhân) chỉ phụ thuộc $A$. Ta muốn khử $A$ một lần, *ghi lại* các bước, rồi áp dụng các bước đó cho từng $b_k$ với chi phí chỉ khoảng $n^2$. Bản ghi đó chính là phân rã $A = LU$.

## Ma trận sơ cấp

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận sơ cấp).** *Ma trận sơ cấp* là ma trận nhận được từ $I_n$ bằng đúng một phép biến đổi sơ cấp trên hàng.
</div>

Ví dụ với $n = 3$:

$$
E_{21}(-2) = \begin{bmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \ (R_2 \to R_2 - 2R_1), \qquad
P_{23} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix} \ (R_2 \leftrightarrow R_3).
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $E$ nhận được từ $I$ bằng một phép biến đổi sơ cấp, thì với mọi ma trận $A$ có $n$ hàng, $EA$ là ma trận nhận được từ $A$ bằng đúng phép biến đổi đó. Mọi ma trận sơ cấp đều khả nghịch, và nghịch đảo của nó là ma trận sơ cấp của phép ngược.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo cách nhìn hàng (Bài 3.2), hàng $i$ của $EA$ là tổ hợp các hàng của $A$ với hệ số lấy từ hàng $i$ của $E$. Với $E = E_{ij}(c)$, hàng $i$ của $E$ là $e_i^T + c\, e_j^T$, nên hàng $i$ của $EA$ là (hàng $i$) $+ c$ (hàng $j$) của $A$; các hàng khác của $E$ là hàng của $I$ nên giữ nguyên các hàng khác của $A$. Hai loại còn lại kiểm tra giống vậy. Gọi $E'$ là ma trận của phép ngược (Bổ đề 1, Bài 2.2); áp dụng phép rồi phép ngược cho $I$ được $I$, tức $E'E = I$, và tương tự $EE' = I$.
</div>

Ví dụ, $E_{21}(-2)^{-1} = E_{21}(2)$: trừ hai lần hàng 1 thì muốn hoàn tác phải cộng lại hai lần hàng 1.

## Phân rã LU

Khi khử Gauss *không cần đổi hàng*, ta chỉ dùng các phép $R_i \to R_i - \ell_{ij} R_j$ với $i > j$. Mỗi phép là nhân trái với $E_{ij}(-\ell_{ij})$, một ma trận tam giác dưới. Kết quả là

$$
E_k \cdots E_2 E_1 A = U ,
$$

với $U$ là ma trận *tam giác trên* (dạng bậc thang). Do đó $A = (E_1^{-1} E_2^{-1} \cdots E_k^{-1})\, U = LU$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Phân rã LU).** Nếu khử Gauss trên $A$ vuông cấp $n$ không cần đổi hàng, thì $A = LU$, trong đó $U$ là ma trận tam giác trên nhận được sau khử, và $L$ là ma trận tam giác dưới có đường chéo bằng 1 và phần tử $(i, j)$ với $i > j$ bằng đúng hệ số nhân $\ell_{ij}$ đã dùng.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (ý chính).** Ta vừa thấy $L = E_1^{-1} \cdots E_k^{-1}$, mỗi $E^{-1} = E_{ij}(+\ell_{ij})$. Các phép khử làm theo thứ tự cột $1, 2, \dots$; nhân các ma trận $E_{ij}(\ell_{ij})$ theo đúng thứ tự này thì mỗi hệ số $\ell_{ij}$ được đặt vào vị trí $(i, j)$ mà không bị trộn với nhau: khi nhân $E_{ij}(\ell)$ ở bên phải, nó chỉ cộng $\ell$ lần cột $i$ vào cột $j$, và cột $i$ của tích đang có lúc đó vẫn là $e_i$ (các cột $i > j$ chưa bị đụng tới). Kiểm tra trên ví dụ dưới đây.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$.

- $\ell_{21} = 4/2 = 2$: $R_2 \to R_2 - 2R_1$ cho $(0, -8, -2)$.
- $\ell_{31} = -2/2 = -1$: $R_3 \to R_3 + R_1$ cho $(0, 8, 3)$.
- $\ell_{32} = 8/(-8) = -1$: $R_3 \to R_3 + R_2$ cho $(0, 0, 1)$.

Vậy

$$
L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}.
$$

Nhân lại $LU$ được đúng $A$: ví dụ hàng 3 của $LU$ là $-1 \cdot (2, 1, 1) - 1 \cdot (0, -8, -2) + (0, 0, 1) = (-2, 7, 2)$.
</div>

### Giải hệ bằng LU

$Ax = b$ thành $L(Ux) = b$. Đặt $y = Ux$:

1. Giải $Ly = b$ bằng *thế xuôi* (từ trên xuống), vì $L$ tam giác dưới.
2. Giải $Ux = y$ bằng *thế ngược*.

Mỗi bước tốn khoảng $n^2/2$ phép nhân.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $A$ ở Ví dụ 1 và $b = (5, -2, 9)$. Thế xuôi: $y_1 = 5$; $2y_1 + y_2 = -2$ nên $y_2 = -12$; $-y_1 - y_2 + y_3 = 9$ nên $y_3 = 2$. Thế ngược với $U$: $x_3 = 2$; $-8x_2 - 2x_3 = -12$ nên $x_2 = 1$; $2x_1 + x_2 + x_3 = 5$ nên $x_1 = 1$. Nghiệm $x = (1, 1, 2)$.
</div>

## Khi cần đổi hàng: $PA = LU$

Nếu có lúc phần tử ở vị trí chốt bằng 0 (hoặc ta chọn chốt từng phần như Bài 2.6), ta phải đổi hàng. Gom tất cả các phép đổi hàng vào một *ma trận hoán vị* $P$ (một hoán vị các hàng của $I$) và làm chúng trước.

<div class="textbook-theorem" markdown="1">
**Định lý 3.** Với mọi ma trận vuông khả nghịch $A$, có ma trận hoán vị $P$ sao cho $PA = LU$, với $L$ tam giác dưới có đường chéo 1 và $U$ tam giác trên có đường chéo khác 0.
</div>

Ta công nhận định lý này; phần chứng minh là kiểm tra rằng có thể dời mọi phép đổi hàng lên đầu nếu đổi chỗ tương ứng các hệ số nhân đã ghi trong $L$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** $A = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 3 \\ 1 & 3 & 2 \end{bmatrix}$. Khử cột 1: hàng 2 thành $(0, 0, 1)$, hàng 3 thành $(0, 1, 1)$. Vị trí chốt $(2, 2)$ bằng 0, phải đổi hàng 2 và 3. Làm việc đổi đó trước với $P = P_{23}$:

$$
PA = \begin{bmatrix} 1 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}.
$$
</div>

## Ứng dụng: nhiều vế phải

Quay lại ví dụ mở đầu với $n = 1000$ và 50 trường hợp tải. Khử Gauss riêng cho từng trường hợp: $50 \times 3.3 \times 10^8 \approx 1.7 \times 10^{10}$ phép nhân. Phân rã LU một lần ($3.3 \times 10^8$) rồi 50 lần thế xuôi, thế ngược ($50 \times 10^6$): tổng khoảng $3.8 \times 10^8$, nhanh hơn khoảng 40 lần. Trong SciPy: `lu, piv = scipy.linalg.lu_factor(A)` một lần, rồi `scipy.linalg.lu_solve((lu, piv), b)` cho mỗi $b$. Cũng vì lý do này mà thư viện số không tính $A^{-1}$ để giải hệ: LU rẻ hơn và chính xác hơn.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/phan_ra_lu.html" title="Minh hoạ: phân rã LU từng bước" description="Mỗi bước khử ghi hệ số vào L; cuối cùng kiểm tra L·U = A." height="560px" %}

### Video ngắn: Phân rã LU: khử một lần, dùng nhiều lần

{% include reel.html src="lu-factorization.mp4" caption="Khử Gauss ghi hệ số nhân vào L, giải A·x = b bằng hai lần thế, và vì sao LU nhanh hơn khử lại từ đầu khoảng 43 lần với 50 vế phải." %}

## Bài tập

**Bài tập 1 (cơ bản).** Viết ma trận sơ cấp $3 \times 3$ cho phép $R_3 \to R_3 + 5R_1$ và nghịch đảo của nó.

<details>
<summary>Đáp án</summary>

$E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 5 & 0 & 1 \end{bmatrix}$, $E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -5 & 0 & 1 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Tìm phân rã LU của $\begin{bmatrix} 1 & 2 \\ 3 & 8 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$\ell_{21} = 3$: $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$, $U = \begin{bmatrix} 1 & 2 \\ 0 & 2 \end{bmatrix}$.

</details>

**Bài tập 3 (vận dụng).** Tìm phân rã LU của $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 1 \\ 0 & 1 & 3 \end{bmatrix}$, rồi dùng nó giải $Ax = (3, 8, 4)$.

<details>
<summary>Đáp án</summary>

$L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$, $U = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix}$. Thế xuôi: $y = (3, 2, 2)$. Thế ngược: $x_3 = 1$, $x_2 = 1$, $x_1 = 1$.

</details>

**Bài tập 4 (vận dụng).** Dùng lại $L, U$ ở Ví dụ 1 để giải $Ax = (2, -4, 7)$.

<details>
<summary>Đáp án</summary>

$y = (2, -8, 1)$; rồi $x_3 = 1$, $-8x_2 - 2 = -8$ nên $x_2 = 3/4$, $2x_1 + 3/4 + 1 = 2$ nên $x_1 = 1/8$. Vậy $x = (1/8, 3/4, 1)$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ không có phân rã $A = LU$ với $L$ tam giác dưới, $U$ tam giác trên, nhưng có $PA = LU$.

<details>
<summary>Đáp án</summary>

Nếu $A = LU$ thì $a_{11} = l_{11} u_{11} = 0$, nên $l_{11} = 0$ hoặc $u_{11} = 0$. Khi đó hàng 1 của $L$ hoặc cột 1 của $U$ bằng 0, kéo theo hàng 1 hoặc cột 1 của $A$ bằng 0, mâu thuẫn. Với $P = P_{12}$: $PA = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = I \cdot U$.

</details>

**Bài tập 6 (cơ bản).** Viết ma trận sơ cấp $E$ cỡ $3 \times 3$ cho hai phép biến đổi sau và tìm $E^{-1}$ của mỗi ma trận:
(a) $R_2 \to -4R_2$,
(b) $R_1 \leftrightarrow R_3$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

(a) $E = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, $E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1/4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$.
(b) $E = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}$, $E^{-1} = E$.

</details>

**Bài tập 7 (cơ bản).** Cho $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$ và $U = \begin{bmatrix} 2 & -1 \\ 0 & 5 \end{bmatrix}$. Giải hệ $LUx = \begin{bmatrix} 4 \\ 17 \end{bmatrix}$ qua hai bước thế xuôi $Ly = b$ và thế ngược $Ux = y$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Thế xuôi $Ly = b$: $y_1 = 4$, $3y_1 + y_2 = 17 \implies y_2 = 5$.
- Thế ngược $Ux = y$: $5x_2 = 5 \implies x_2 = 1$, $2x_1 - x_2 = 4 \implies x_1 = \tfrac52$.
Nghiệm: $x = (5/2, 1)^T$.

</details>

**Bài tập 8 (vận dụng).** Tìm phân rã $A = LU$ của $A = \begin{bmatrix} 2 & 4 & -2 \\ 4 & 9 & -3 \\ -2 & -3 & 7 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- $R_2 \to R_2 - 2R_1$ ($l_{21} = 2$), $R_3 \to R_3 + R_1$ ($l_{31} = -1$) cho $\begin{bmatrix} 2 & 4 & -2 \\ 0 & 1 & 1 \\ 0 & 1 & 5 \end{bmatrix}$.
- $R_3 \to R_3 - R_2$ ($l_{32} = 1$) cho $U = \begin{bmatrix} 2 & 4 & -2 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix}$, và $L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 1 & 1 \end{bmatrix}$.

</details>

**Bài tập 9 (vận dụng).** Tìm phân rã $PA = LU$ cho $A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & -1 & 3 \\ 2 & 0 & 1 \end{bmatrix}$ (chọn chốt theo độ lớn hoặc đổi hàng để tránh chốt $0$).

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Đổi $R_1 \leftrightarrow R_2$ ($P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$) được $PA = \begin{bmatrix} 1 & -1 & 3 \\ 0 & 2 & 1 \\ 2 & 0 & 1 \end{bmatrix}$.
Khử $R_3 \to R_3 - 2R_1$ ($l_{31} = 2$) được $\begin{bmatrix} 1 & -1 & 3 \\ 0 & 2 & 1 \\ 0 & 2 & -5 \end{bmatrix}$, rồi $R_3 \to R_3 - R_2$ ($l_{32} = 1$) cho:
$$L = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 1 & 1 \end{bmatrix},\quad U = \begin{bmatrix} 1 & -1 & 3 \\ 0 & 2 & 1 \\ 0 & 0 & -6 \end{bmatrix}.$$

</details>

**Bài tập 10 (vận dụng).** Giải thích vì sao khi giải $Ax = b_k$ cho $k = 1, \dots, 100$ với ma trận $A$ cỡ $n \times n$ cố định, dùng phân rã $LU$ (một lần $O(n^3)$ rồi $100$ lần thế xuôi–ngược $O(n^2)$) nhanh hơn nhiều so với khử Gauss độc lập $100$ lần.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Khử Gauss độc lập tốn $100 \times \tfrac23 n^3$ phép toán. Phân rã $LU$ chỉ tốn $\tfrac23 n^3$ một lần duy nhất, sau đó mỗi vế phải chỉ tốn $2n^2$ phép toán (thế xuôi và thế ngược), tổng cộng $\tfrac23 n^3 + 200n^2$, tiết kiệm gần $100$ lần khi $n$ lớn.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng nếu $A$ khả nghịch và có phân rã $A = LU$ (với $L$ tam giác dưới đơn vị, $U$ tam giác trên), thì phân rã $A = LU$ là **duy nhất**.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Giả sử $A = L_1 U_1 = L_2 U_2$. Vì $A$ khả nghịch nên $L_1, L_2, U_1, U_2$ đều khả nghịch. Suy ra $L_2^{-1} L_1 = U_2 U_1^{-1}$.
Vế trái là tích các ma trận tam giác dưới đơn vị nên là tam giác dưới đơn vị; vế phải là tích các ma trận tam giác trên nên là tam giác trên. Ma trận vừa tam giác dưới đơn vị vừa tam giác trên chỉ có thể là $I$. Do đó $L_1 = L_2$ và $U_1 = U_2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phép biến đổi sơ cấp trên hàng = nhân trái với ma trận sơ cấp; mọi ma trận sơ cấp khả nghịch.
- Khử Gauss không đổi hàng cho $A = LU$: $L$ ghi các hệ số nhân, $U$ là kết quả khử.
- Giải $Ax = b$: thế xuôi $Ly = b$, thế ngược $Ux = y$, mỗi bước khoảng $n^2/2$ phép nhân.
- Khi cần đổi hàng: $PA = LU$. Phân rã một lần, dùng cho nhiều vế phải.
</div>
