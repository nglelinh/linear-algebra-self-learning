---
layout: post
title: "Hạng và định lý hạng – số khuyết"
chapter: '05'
order: 5
owner: Nguyen Le Linh
lang: vi
categories:
- chapter05
lesson_type: required
excerpt: "rank A + dim Nul A = n: số chiều của không gian nghiệm, số chiều bốn không gian con, và hệ quả cho ma trận vuông."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và chứng minh định lý hạng – số khuyết $\operatorname{rank} A + \dim \operatorname{Nul} A = n$;
- suy ra số chiều của cả bốn không gian con cơ bản từ hạng;
- dùng định lý để biết số tham số của nghiệm mà không cần giải hệ;
- giải thích vì sao với ma trận vuông, "có nghiệm với mọi $b$" tương đương "nghiệm duy nhất".

</div>

## Ví dụ mở đầu

Ma trận

$$
A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 0 & 1 \end{bmatrix}
$$

biến $\mathbb{R}^3$ vào $\mathbb{R}^3$. Hàng 2 gấp đôi hàng 1, nên hạng bằng 2: không gian cột là một mặt phẳng, là mặt phẳng $b_2 = 2b_1$. Một không gian 3 chiều bị ép xuống một mặt phẳng 2 chiều, vậy "mất" một chiều. Chiều bị mất đi đâu? Nó là hạt nhân: đường thẳng qua $(-1, -1, 1)$, mọi điểm trên đó bị ép về gốc. Đếm: $2 + 1 = 3$.

## Định lý

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** *Hạng* của $A$ là $\operatorname{rank} A = \dim \operatorname{Col} A$. *Số khuyết* của $A$ là $\dim \operatorname{Nul} A$.
</div>

Theo Bài 5.4, hạng cũng bằng số cột chốt và bằng $\dim \operatorname{Row} A$, khớp với định nghĩa hạng ở Bài 2.4.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý hạng – số khuyết).** Với $A$ cỡ $m \times n$,

$$
\operatorname{rank} A + \dim \operatorname{Nul} A = n .
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khử $A$ về dạng bậc thang. Mỗi trong $n$ cột hoặc là cột chốt, hoặc ứng với một biến tự do. Số cột chốt là $\operatorname{rank} A$; số biến tự do là số nghiệm đặc biệt, bằng $\dim \operatorname{Nul} A$ theo Định lý 1 của Bài 5.4. Cộng lại được $n$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1 (Số chiều bốn không gian con).** Với $A$ cỡ $m \times n$ có hạng $r$:

$$
\dim \operatorname{Col} A = \dim \operatorname{Row} A = r, \qquad \dim \operatorname{Nul} A = n - r, \qquad \dim \operatorname{Nul} A^T = m - r .
$$

Đặc biệt $\operatorname{rank} A^T = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hai đẳng thức đầu là Bài 5.4. Áp dụng Định lý 1 cho $A^T$ cỡ $n \times m$: $\operatorname{rank} A^T + \dim \operatorname{Nul} A^T = m$, và $\operatorname{rank} A^T = \dim \operatorname{Col} A^T = \dim \operatorname{Row} A = r$.
</div>

Ý nghĩa hình học: hạt nhân đo số chiều bị "ép mất", ảnh đo số chiều còn lại, tổng luôn bằng số chiều ban đầu.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A$ ở ví dụ mở đầu, $r = 2$, $\dim \operatorname{Nul} A = 3 - 2 = 1$ và $\dim \operatorname{Nul} A^T = 3 - 2 = 1$: hạt nhân trái sinh bởi $(-2, 1, 0)$, ứng với "hàng 2 trừ hai lần hàng 1 bằng 0". Hệ $Ax = (1, 2, 5)$ có nghiệm vì $b_2 = 2b_1$; tập nghiệm là một đường thẳng song song với $(-1, -1, 1)$. Hệ $Ax = (1, 3, 0)$ vô nghiệm vì $b$ nằm ngoài mặt phẳng cột.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (không cần giải).** Ma trận $5 \times 7$ có hạng 3. Khi đó $Ax = 0$ có không gian nghiệm 4 chiều; $\operatorname{Col} A$ là không gian con 3 chiều của $\mathbb{R}^5$, nên $Ax = b$ không có nghiệm với mọi $b$; và $\dim \operatorname{Nul} A^T = 2$, tức có hai điều kiện độc lập để $Ax = b$ có nghiệm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (ma trận vuông).** Với $A$ vuông cấp $n$: $Ax = b$ có nghiệm với mọi $b$ $\iff \operatorname{rank} A = n \iff \dim \operatorname{Nul} A = 0 \iff$ nghiệm duy nhất. Hai tính chất "toàn ánh" và "đơn ánh" (Chương 6) trùng nhau cho ma trận vuông, đó là nội dung của Định lý 3 Bài 3.3 nhìn bằng số chiều.
</div>

## Ứng dụng: đếm số vòng độc lập trong mạng

Xét mạng có $n$ nút và $m$ dây nối, liên thông. Ma trận liên thuộc $A$ cỡ $m \times n$ (mỗi hàng có $-1$ ở nút đầu, $+1$ ở nút cuối). $Av = 0$ khi và chỉ khi điện thế bằng nhau tại hai đầu mọi dây, tức $v$ là hằng trên mạng liên thông, nên $\dim \operatorname{Nul} A = 1$ và $\operatorname{rank} A = n - 1$. Số vòng độc lập (Bài 5.4) là

$$
\dim \operatorname{Nul} A^T = m - (n - 1) = m - n + 1 .
$$

Ví dụ: hình vuông 4 nút, 4 cạnh, thêm một đường chéo: $5 - 4 + 1 = 2$ vòng độc lập, là hai tam giác. Vòng quanh cả hình vuông là tổng của hai vòng đó. Đây là công thức Euler cho đồ thị, và là số phương trình điện áp Kirchhoff độc lập cần viết khi giải mạch.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter05/cot_nhan_3d.html" title="Minh hoạ: hạng và định lý hạng – số khuyết" description="Chọn ma trận hạng 3, 2, 1, 0 và xem dim Col A + dim Nul A = 3." height="760px" %}

## Bài tập

**Bài tập 1 (cơ bản).** $A$ cỡ $4 \times 6$ có $\dim \operatorname{Nul} A = 3$. Tìm hạng và số chiều của bốn không gian con.

<details>
<summary>Đáp án</summary>

$r = 3$; $\dim \operatorname{Col} = \dim \operatorname{Row} = 3$, $\dim \operatorname{Nul} A = 3$, $\dim \operatorname{Nul} A^T = 1$.

</details>

**Bài tập 2 (cơ bản).** Có ma trận $3 \times 5$ nào có hạt nhân 1 chiều không?

<details>
<summary>Đáp án</summary>

Không: hạng tối đa 3, nên $\dim \operatorname{Nul} A \ge 5 - 3 = 2$.

</details>

**Bài tập 3 (vận dụng).** Cho $u \in \mathbb{R}^m$, $v \in \mathbb{R}^n$ khác 0. Tìm hạng của $A = uv^T$ và mô tả $\operatorname{Nul} A$.

<details>
<summary>Đáp án</summary>

Mọi cột là bội của $u$, nên $r = 1$. $Ax = u(v^T x) = 0 \iff v \cdot x = 0$: siêu phẳng vuông góc với $v$, chiều $n - 1$.

</details>

**Bài tập 4 (vận dụng).** Một hệ 10 phương trình, 12 ẩn có nghiệm tổng quát gồm đúng 2 tham số. Hệ có nghiệm với mọi vế phải không?

<details>
<summary>Đáp án</summary>

$\dim \operatorname{Nul} A = 2$ nên $r = 10 = m$, $\operatorname{Col} A = \mathbb{R}^{10}$: có nghiệm với mọi vế phải.

</details>

**Bài tập 5 (nâng cao).** Chứng minh $\operatorname{rank}(A^T A) = \operatorname{rank} A$.

<details>
<summary>Đáp án</summary>

Nếu $A^T A x = 0$ thì $x^T A^T A x = \lVert Ax \rVert^2 = 0$, nên $Ax = 0$. Vậy $\operatorname{Nul}(A^T A) = \operatorname{Nul} A$; hai ma trận cùng $n$ cột, nên cùng hạng theo Định lý 1.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\operatorname{rank} A + \dim \operatorname{Nul} A = n$ (số cột).
- Số chiều: $\operatorname{Col}$, $\operatorname{Row}$: $r$; $\operatorname{Nul} A$: $n - r$; $\operatorname{Nul} A^T$: $m - r$.
- Số tham số của nghiệm $= n - r$; số điều kiện có nghiệm $= m - r$.
- Với ma trận vuông, có nghiệm với mọi $b$ $\iff$ nghiệm duy nhất $\iff$ hạng đầy đủ.
</div>
