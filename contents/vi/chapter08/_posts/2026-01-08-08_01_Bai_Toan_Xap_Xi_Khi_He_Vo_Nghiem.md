---
layout: post
title: "Bài toán xấp xỉ khi hệ vô nghiệm"
chapter: '08'
order: 1
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Khi Ax = b vô nghiệm, tìm x làm ‖Ax − b‖ nhỏ nhất; nghiệm là hình chiếu của b lên không gian cột."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao hệ có nhiều phương trình hơn ẩn thường vô nghiệm;
- phát biểu bài toán bình phương tối thiểu $\min_x \lVert Ax - b \rVert$ và đọc nó theo hai cách: theo dữ liệu và theo hình học;
- nhận ra $A\hat{x}$ là hình chiếu của $b$ lên $\operatorname{Col} A$ và phần dư vuông góc với $\operatorname{Col} A$.

</div>

## Ví dụ mở đầu

Một cảm biến đo nhiệt độ của một vật đang nguội tại ba thời điểm: $t = 0, 1, 2$ (phút), được $6$, $0$, $0$ (độ, so với nhiệt độ phòng). Ta muốn mô tả dữ liệu bằng một đường thẳng $y = C + Dt$. Ba điểm $(0, 6)$, $(1, 0)$, $(2, 0)$ không thẳng hàng, nên không có đường thẳng nào đi qua cả ba. Viết thành hệ phương trình:

$$
\begin{aligned}
C + 0D &= 6 \\
C + 1D &= 0 \\
C + 2D &= 0
\end{aligned}
\qquad\Longleftrightarrow\qquad
\begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix}.
$$

Hai phương trình đầu cho $C = 6$, $D = -6$, nhưng khi đó phương trình thứ ba thành $-6 = 0$. Hệ vô nghiệm. Đo đạc luôn có nhiễu, nên đây là tình huống thường gặp chứ không phải ngoại lệ. Câu hỏi đúng không phải "nghiệm là gì" mà là "đường thẳng nào *tốt nhất*".

## Bài toán bình phương tối thiểu

Với $A$ cỡ $m \times n$ và $b \in \mathbb{R}^m$, hệ $Ax = b$ có nghiệm khi và chỉ khi $b \in \operatorname{Col} A$ (Chương 05). Khi $m > n$, $\operatorname{Col} A$ là không gian con có số chiều tối đa $n < m$, một "lát mỏng" trong $\mathbb{R}^m$, nên một $b$ ngẫu nhiên hầu như không bao giờ nằm trong đó.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nghiệm bình phương tối thiểu).** Cho $A$ cỡ $m \times n$ và $b \in \mathbb{R}^m$. Một *nghiệm bình phương tối thiểu* của $Ax = b$ là vectơ $\hat{x} \in \mathbb{R}^n$ sao cho

$$
\lVert A\hat{x} - b \rVert \le \lVert Ax - b \rVert \quad \text{với mọi } x \in \mathbb{R}^n.
$$

Vectơ $r = b - A\hat{x}$ là *phần dư*, và $\lVert r \rVert$ là *sai số bình phương tối thiểu*.
</div>

Tên gọi đến từ việc $\lVert Ax - b \rVert^2 = \sum_{i=1}^m \left((Ax)_i - b_i\right)^2$ là tổng bình phương các sai lệch: ta tìm $x$ làm tổng bình phương này nhỏ nhất.

## Hai cách nhìn

**Cách nhìn theo dữ liệu** (trong mặt phẳng $(t, y)$). Với đường thẳng $y = C + Dt$, sai lệch tại điểm thứ $i$ là $e_i = b_i - (C + Dt_i)$, khoảng cách theo phương thẳng đứng từ điểm dữ liệu đến đường thẳng. Bài toán: chọn đường thẳng làm $e_1^2 + e_2^2 + e_3^2$ nhỏ nhất. Hình học: tổng diện tích các hình vuông dựng trên các đoạn sai lệch là nhỏ nhất.

**Cách nhìn theo hình học** (trong $\mathbb{R}^m$, ở đây $\mathbb{R}^3$). Khi $x = (C, D)$ chạy khắp $\mathbb{R}^2$, $Ax = C(1,1,1) + D(0,1,2)$ chạy khắp mặt phẳng $\operatorname{Col} A$. Bài toán: tìm điểm của mặt phẳng này gần $b = (6, 0, 0)$ nhất. Theo định lý xấp xỉ tốt nhất (Bài 07-04), đó là hình chiếu vuông góc.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** $\hat{x}$ là nghiệm bình phương tối thiểu của $Ax = b$ khi và chỉ khi $A\hat{x} = \operatorname{proj}_{\operatorname{Col} A} b$, khi và chỉ khi phần dư $b - A\hat{x}$ vuông góc với mọi cột của $A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tập các giá trị $Ax$ là $\operatorname{Col} A$. Theo định lý xấp xỉ tốt nhất, điểm duy nhất của $\operatorname{Col} A$ gần $b$ nhất là $\hat{b} = \operatorname{proj}_{\operatorname{Col} A} b$; vậy $\hat{x}$ tối ưu khi và chỉ khi $A\hat{x} = \hat{b}$. Theo phân rã trực giao, $A\hat{x} = \hat{b}$ khi và chỉ khi $b - A\hat{x} \in (\operatorname{Col} A)^\perp$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** Đây đúng là bài toán ta đã giải ở Ví dụ 2, Bài 07-04: hình chiếu của $b = (6, 0, 0)$ lên $\operatorname{Col} A$ là $\hat{b} = (5, 2, -1) = 5(1,1,1) - 3(0,1,2)$. Vậy $\hat{C} = 5$, $\hat{D} = -3$, và đường thẳng tốt nhất là

$$
y = 5 - 3t.
$$

Phần dư $r = (1, -2, 1)$: đường thẳng thấp hơn điểm đầu $1$, cao hơn điểm giữa $2$, thấp hơn điểm cuối $1$. Tổng bình phương sai lệch $1 + 4 + 1 = 6$, và không đường thẳng nào làm tốt hơn.
</div>

Hai cách nhìn mô tả cùng một bài toán: ba sai lệch $e_1, e_2, e_3$ trong mặt phẳng dữ liệu chính là ba thành phần của vectơ phần dư $r$ trong $\mathbb{R}^3$. Tổng diện tích các hình vuông nhỏ nhất tương đương với độ dài $\lVert r \rVert$ nhỏ nhất, xảy ra khi $r$ vuông góc với mặt phẳng.

## Ứng dụng: định vị GPS

Máy thu GPS đo khoảng cách đến bốn vệ tinh trở lên để tìm bốn ẩn (ba toạ độ và sai lệch đồng hồ). Sau khi tuyến tính hoá, mỗi vệ tinh cho một phương trình tuyến tính. Với 8 đến 12 vệ tinh nhìn thấy cùng lúc, ta có hệ 8 đến 12 phương trình, 4 ẩn, và do nhiễu nên vô nghiệm. Máy thu giải bài toán bình phương tối thiểu nhiều lần mỗi giây; càng nhiều vệ tinh, nhiễu càng được "trung bình hoá" và vị trí càng chính xác.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=col" title="Minh hoạ: hình chiếu trong không gian cột và đường thẳng khớp" description="Kéo ba điểm: đường thẳng khớp (trái) và hình chiếu của b lên Col A trong ℝ³ (phải) thay đổi cùng nhau." height="640px" %}

### Video ngắn: Bình phương tối thiểu: đường thẳng và hình chiếu

{% include reel.html src="least-squares-two-views.mp4" caption="Bốn điểm (0; 1), (1; 2), (2; 2), (3; 4). Bình phương khoảng hở dọc thành hình vuông; trượt đường thẳng cho tổng diện tích nhỏ nhất, được y = 0,9 + 0,9 t. Nhìn theo vectơ: bốn số y thành b trong R⁴, mỗi đường thẳng là một điểm Ax trên mặt phẳng C(A), gần nhất khi phần dư vuông góc với mặt phẳng: AᵀA x̂ = Aᵀb. Một điểm ngoại lai kéo cả đường đi. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Viết hệ $Ax = b$ (chưa giải) cho bài toán khớp đường thẳng $y = C + Dt$ qua bốn điểm $(-1, 1)$, $(0, 1)$, $(1, 2)$, $(2, 4)$. Hệ có nghiệm không?

<details>
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, $b = (1, 1, 2, 4)$. Hai phương trình đầu cho $D = 0$, $C = 1$, nhưng phương trình thứ ba cho $1 = 2$: vô nghiệm.

</details>

**Bài tập 2.** Với $A = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$ và $b = (b_1, b_2, b_3)$, tìm nghiệm bình phương tối thiểu của $Ax = b$. Giải thích bằng thống kê.

<details>
<summary>Đáp án</summary>

Chiếu $b$ lên $a = (1,1,1)$: $\hat{x} = \dfrac{a \cdot b}{a \cdot a} = \dfrac{b_1 + b_2 + b_3}{3}$, trung bình cộng. Khớp một hằng số vào dữ liệu theo bình phương tối thiểu cho giá trị trung bình.

</details>

**Bài tập 3.** Chứng minh: nếu $b \in \operatorname{Col} A$ thì mọi nghiệm bình phương tối thiểu đều là nghiệm đúng của $Ax = b$.

<details>
<summary>Đáp án</summary>

Khi $b \in \operatorname{Col} A$, hình chiếu của $b$ lên $\operatorname{Col} A$ là chính $b$, nên theo Định lý 1, $A\hat{x} = b$. Sai số bình phương tối thiểu bằng $0$.

</details>

**Bài tập 4.** Với Ví dụ 1, kiểm tra trực tiếp rằng đường thẳng $y = 5 - 3t$ tốt hơn đường $y = 4 - 3t$ và $y = 6 - 4t$.

<details>
<summary>Đáp án</summary>

$y = 4 - 3t$: sai lệch $(2, -1, 2)$, tổng bình phương $9$. $y = 6 - 4t$: sai lệch $(0, -2, 2)$, tổng bình phương $8$. Cả hai lớn hơn $6$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh: nếu $\hat{x}$ là nghiệm bình phương tối thiểu thì $\lVert b \rVert^2 = \lVert A\hat{x} \rVert^2 + \lVert b - A\hat{x} \rVert^2$. Kiểm tra với Ví dụ 1.

<details>
<summary>Đáp án</summary>

$A\hat{x} \in \operatorname{Col} A$ và $b - A\hat{x} \perp \operatorname{Col} A$, nên theo Pythagore. Kiểm tra: $\lVert (6,0,0) \rVert^2 = 36$, $\lVert (5, 2, -1) \rVert^2 = 30$, $\lVert (1, -2, 1) \rVert^2 = 6$, và $30 + 6 = 36$.

</details>

**Bài tập 6 (cơ bản).** Tìm nghiệm bình phương tối thiểu $\hat{x}$ của hệ vô nghiệm $x_1 = 2$, $x_1 = 4$, $x_1 = 9$ (tức $A = [1, 1, 1]^T$, $b = (2, 4, 9)^T$), rồi tính vectơ phần dư $r = b - A\hat{x}$ và $\lVert r \rVert^2$.

<details markdown="1">
<summary>Đáp án</summary>

$\hat{x} = \frac{2 + 4 + 9}{3} = 5$. Phần dư $r = (2, 4, 9) - (5, 5, 5) = (-3, -1, 4)$, và $\lVert r \rVert^2 = 9 + 1 + 16 = 26$.

</details>

**Bài tập 7 (cơ bản).** Lập hệ $Ax = b$ cho bài toán khớp đường thẳng $y = C + Dt$ qua bốn điểm $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 4)$, và kiểm tra $b \notin \operatorname{Col} A$ (hệ vô nghiệm).

<details markdown="1">
<summary>Đáp án</summary>

$A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}$, $b = (1, 3, 4, 4)^T$. Hai phương trình đầu cho $C = 1$, $D = 2$, nhưng phương trình thứ ba cho $1 + 2(2) = 5 \ne 4$, nên hệ vô nghiệm và $b \notin \operatorname{Col} A$.

</details>

**Bài tập 8 (vận dụng).** Cho $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$ và $b = (1, 1, 4)^T$. Kiểm tra trực tiếp rằng với $\hat{x} = (\tfrac{1}{2}, \tfrac{3}{2})^T$, phần dư $b - A\hat{x}$ vuông góc với $\operatorname{Col} A$, từ đó kết luận $\hat{x}$ là nghiệm bình phương tối thiểu.

<details markdown="1">
<summary>Đáp án</summary>

$A\hat{x} = (\tfrac{1}{2}, 2, \tfrac{7}{2})^T$, nên phần dư $r = b - A\hat{x} = (\tfrac{1}{2}, -1, \tfrac{1}{2})^T$. Tích vô hướng với cột 1 của $A$ là $\tfrac{1}{2} - 1 + \tfrac{1}{2} = 0$, với cột 2 là $0 - 1 + 2(\tfrac{1}{2}) = 0$. Do $r \perp \operatorname{Col} A$, $\hat{x}$ chính là nghiệm bình phương tối thiểu.

</details>

**Bài tập 9 (vận dụng).** Trong bài toán định vị 1D, ba trạm phát tại $x_1 = 0$, $x_2 = 10$, $x_3 = 20$ đo được khoảng cách tới máy thu ở vị trí $p \in (0, 20)$ lần lượt là $4$, $5$ và $15$ (cho các phương trình $p \approx 4$, $10 - p \approx 5$, $20 - p \approx 15$). Viết dưới dạng $Ap = b$ và tìm ước lượng bình phương tối thiểu $\hat{p}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết lại thành $p = 4$, $-p = -5$, $-p = -5$, tức $A = [1, -1, -1]^T$ và $b = (4, -5, -5)^T$. Khi đó $\hat{p} = \frac{A^T b}{A^T A} = \frac{4 + 5 + 5}{3} = \frac{14}{3} \approx 4{,}67$.

</details>

**Bài tập 10 (vận dụng).** Giả sử $A$ cỡ $m \times n$ có $\operatorname{rank} A < n$ (các cột phụ thuộc tuyến tính). Giải thích vì sao nghiệm bình phương tối thiểu $\hat{x}$ không duy nhất, dù hình chiếu $\hat{b} = A\hat{x}$ lên $\operatorname{Col} A$ vẫn duy nhất.

<details markdown="1">
<summary>Đáp án</summary>

Hình chiếu vuông góc $\hat{b}$ của $b$ lên không gian con $\operatorname{Col} A$ luôn duy nhất. Tuy nhiên, vì $\operatorname{Nul} A \ne \{0\}$, nếu $\hat{x}$ thoả $A\hat{x} = \hat{b}$ thì với mọi $z \in \operatorname{Nul} A$, $\hat{x} + z$ cũng cho $A(\hat{x} + z) = \hat{b}$, nên có vô số nghiệm bình phương tối thiểu.

</details>

**Bài tập 11 (nâng cao).** Chứng minh rằng nếu $\hat{x}$ thoả $A^T(b - A\hat{x}) = 0$ thì với mọi $x \in \mathbb{R}^n$, $\lVert b - Ax \rVert^2 = \lVert b - A\hat{x} \rVert^2 + \lVert A(\hat{x} - x) \rVert^2$, và suy ra $\hat{x}$ cực tiểu hoá $\lVert b - Ax \rVert$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $b - Ax = (b - A\hat{x}) + A(\hat{x} - x)$. Tích vô hướng hai số hạng là $(b - A\hat{x})^T A(\hat{x} - x) = (A^T(b - A\hat{x}))^T (\hat{x} - x) = 0$. Theo định lý Pythagore, $\lVert b - Ax \rVert^2 = \lVert b - A\hat{x} \rVert^2 + \lVert A(\hat{x} - x) \rVert^2 \ge \lVert b - A\hat{x} \rVert^2$ với mọi $x$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ có nhiều phương trình hơn ẩn thường vô nghiệm vì $\operatorname{Col} A$ là một lát mỏng trong $\mathbb{R}^m$.
- Bình phương tối thiểu: tìm $\hat{x}$ làm $\lVert Ax - b \rVert^2$ (tổng bình phương sai lệch) nhỏ nhất.
- $A\hat{x}$ là hình chiếu của $b$ lên $\operatorname{Col} A$; phần dư $b - A\hat{x}$ vuông góc với mọi cột của $A$.
- Hai cách nhìn: các hình vuông sai lệch trong mặt phẳng dữ liệu, và vectơ phần dư vuông góc trong $\mathbb{R}^m$.
</div>
