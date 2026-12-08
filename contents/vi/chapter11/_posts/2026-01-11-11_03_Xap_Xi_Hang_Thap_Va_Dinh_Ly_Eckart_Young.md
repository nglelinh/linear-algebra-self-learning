---
layout: post
title: "Xấp xỉ hạng thấp và định lý Eckart–Young"
chapter: '11'
order: 3
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Giữ k số hạng lớn nhất của SVD cho xấp xỉ hạng k tốt nhất của A, với sai số đúng bằng các giá trị kỳ dị bị bỏ đi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- lập xấp xỉ hạng $k$: $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$;
- phát biểu định lý Eckart–Young và tính sai số $\lVert A - A_k \rVert$ theo chuẩn phổ và chuẩn Frobenius;
- chọn $k$ dựa trên tỷ lệ "năng lượng" $\sum_{i \le k}\sigma_i^2 / \sum\sigma_i^2$.

</div>

## Ví dụ mở đầu

Một bảng điểm $1000$ người dùng $\times$ $500$ bộ phim có $500\,000$ số. Nếu sở thích của người dùng chỉ phụ thuộc vào khoảng $20$ "yếu tố" (hành động, lãng mạn, hài...), bảng gần như là một ma trận hạng $20$, và chỉ cần $20 \cdot (1000 + 500) = 30\,000$ số để lưu. Câu hỏi: trong mọi ma trận hạng $k$, ma trận nào **gần** $A$ nhất? SVD trả lời trọn vẹn câu hỏi này.

## Xấp xỉ hạng $k$

SVD viết $A$ thành tổng các lớp hạng 1 xếp theo độ quan trọng giảm dần:

$$
A = \sigma_1u_1v_1^T + \sigma_2u_2v_2^T + \dots + \sigma_ru_rv_r^T.
$$

Giữ $k$ lớp đầu:

$$
A_k = \sigma_1u_1v_1^T + \dots + \sigma_ku_kv_k^T = U_k\Sigma_kV_k^T,
$$

với $U_k$, $V_k$ là $k$ cột đầu của $U$, $V$ và $\Sigma_k = \operatorname{diag}(\sigma_1, \dots, \sigma_k)$. Ma trận $A_k$ có hạng $k$, và lưu nó cần $k(m + n + 1)$ số thay vì $mn$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Eckart–Young–Mirsky).** Với mọi ma trận $B$ có hạng không quá $k$:

$$
\lVert A - B \rVert_2 \ge \lVert A - A_k \rVert_2 = \sigma_{k+1}, \qquad \lVert A - B \rVert_F \ge \lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_r^2}.
$$

Ở đây $\lVert M \rVert_2 = \max_{\lVert x \rVert = 1}\lVert Mx \rVert$ là chuẩn phổ.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (chuẩn phổ).** $A - A_k = \sum_{i > k}\sigma_iu_iv_i^T$ có giá trị kỳ dị lớn nhất $\sigma_{k+1}$, nên $\lVert A - A_k \rVert_2 = \sigma_{k+1}$. Cho $B$ hạng $\le k$; $\operatorname{Null}(B)$ có số chiều $\ge n - k$, còn $W = \operatorname{span}(v_1, \dots, v_{k+1})$ có số chiều $k + 1$. Tổng số chiều vượt $n$, nên có vectơ đơn vị $x \in \operatorname{Null}(B) \cap W$. Viết $x = \sum_{i \le k+1}c_iv_i$ với $\sum c_i^2 = 1$:

$$
\lVert (A - B)x \rVert^2 = \lVert Ax \rVert^2 = \sum_{i \le k+1}\sigma_i^2c_i^2 \ge \sigma_{k+1}^2.
$$

Vậy $\lVert A - B \rVert_2 \ge \sigma_{k+1}$. Chứng minh cho chuẩn Frobenius dùng ý tương tự cho từng giá trị kỳ dị; ta không trình bày ở đây.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ (Bài 11-01), $\sigma_1 = 3\sqrt5$, $u_1 = \tfrac{1}{\sqrt{10}}(1, 3)$, $v_1 = \tfrac{1}{\sqrt2}(1, 1)$:

$$
A_1 = 3\sqrt5\cdot\frac{1}{\sqrt{20}}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} = \frac32\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix}, \qquad A - A_1 = \frac12\begin{bmatrix} 3 & -3 \\ -1 & 1 \end{bmatrix}.
$$

Sai số $\lVert A - A_1 \rVert_F = \tfrac12\sqrt{9 + 9 + 1 + 1} = \sqrt5 = \sigma_2$. Phần "năng lượng" giữ lại: $\sigma_1^2/(\sigma_1^2 + \sigma_2^2) = 45/50 = 90\%$.
</div>

## Chọn $k$

Theo Định lý 1, sai số tương đối theo chuẩn Frobenius là

$$
\frac{\lVert A - A_k \rVert_F}{\lVert A \rVert_F} = \sqrt{\frac{\sigma_{k+1}^2 + \dots + \sigma_r^2}{\sigma_1^2 + \dots + \sigma_r^2}}.
$$

Trong thực hành, vẽ các $\sigma_i$ (thường theo thang log) và chọn $k$ ở "khuỷu", nơi đồ thị chuyển từ giảm nhanh sang phẳng; hoặc chọn $k$ nhỏ nhất giữ được, chẳng hạn, $95\%$ năng lượng. Dữ liệu thực thường có giá trị kỳ dị giảm nhanh, nên $k$ nhỏ đã đủ.

## Ứng dụng: hệ gợi ý và LoRA

- **Hệ gợi ý.** Bảng điểm người dùng $\times$ sản phẩm được xấp xỉ bằng ma trận hạng thấp $A_k = (U_k\Sigma_k^{1/2})(\Sigma_k^{1/2}V_k^T)$: mỗi người dùng và mỗi sản phẩm được gán một vectơ $k$ chiều, và điểm dự đoán là tích vô hướng của chúng. Cuộc thi Netflix Prize (2006–2009) phổ biến cách tiếp cận này (Chương 14).
- **Tinh chỉnh mô hình ngôn ngữ lớn (LoRA).** Thay vì cập nhật toàn bộ ma trận trọng số $W$ cỡ $d \times d$, ta chỉ học một cập nhật hạng thấp $\Delta W = BA$ với $B$ cỡ $d \times k$, $A$ cỡ $k \times d$, $k \ll d$. Ý tưởng dựa trên quan sát rằng các cập nhật hữu ích có giá trị kỳ dị giảm nhanh.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter11/svd.html?mode=low" title="Minh hoạ: xấp xỉ hạng 1" description="Giữ σ₁u₁v₁ᵀ: elip dẹt thành đoạn thẳng, sai số bằng σ₂." height="640px" %}

## Bài tập

**Bài tập 1.** Tìm xấp xỉ hạng 1 tốt nhất của $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}$ (Ví dụ 1, Bài 11-02) và sai số Frobenius.

<details>
<summary>Đáp án</summary>

$A_1 = \sqrt3\,u_1v_1^T = \sqrt3\cdot\tfrac{1}{\sqrt{12}}\begin{bmatrix} 2 & 2 \\ 1 & 1 \\ 1 & 1 \end{bmatrix} = \tfrac12\begin{bmatrix} 2 & 2 \\ 1 & 1 \\ 1 & 1 \end{bmatrix}$. Sai số $\lVert A - A_1 \rVert_F = \sigma_2 = 1$.

</details>

**Bài tập 2.** Một ảnh xám $1000 \times 800$ được xấp xỉ bằng $A_{50}$. Tỷ lệ số lượng số cần lưu so với ảnh gốc là bao nhiêu?

<details>
<summary>Đáp án</summary>

$50(1000 + 800 + 1) = 90\,050$ so với $800\,000$, khoảng $11{,}3\%$.

</details>

**Bài tập 3.** Các giá trị kỳ dị của $A$ là $10, 5, 2, 1, 0{,}5$. Tìm $k$ nhỏ nhất để $A_k$ giữ ít nhất $95\%$ năng lượng, và sai số tương đối Frobenius khi đó.

<details>
<summary>Đáp án</summary>

$\sum\sigma_i^2 = 100 + 25 + 4 + 1 + 0{,}25 = 130{,}25$. $k = 1$: $76{,}8\%$; $k = 2$: $125/130{,}25 \approx 96{,}0\%$. Vậy $k = 2$, sai số tương đối $\sqrt{5{,}25/130{,}25} \approx 0{,}20$.

</details>

**Bài tập 4.** Chứng minh: nếu $A$ vuông khả nghịch thì khoảng cách (chuẩn phổ) từ $A$ đến tập ma trận suy biến là $\sigma_n$.

<details>
<summary>Đáp án</summary>

Ma trận suy biến có hạng $\le n - 1$. Theo Định lý 1 với $k = n - 1$, khoảng cách nhỏ nhất là $\sigma_n$, đạt tại $A_{n-1}$. Hệ quả: $1/\kappa(A) = \sigma_n/\sigma_1$ là khoảng cách tương đối tới suy biến.

</details>

**Bài tập 5.** Cho $A = U\Sigma V^T$ với $U = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\Sigma = \begin{bmatrix} 5 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix}$, $V^T = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$. Tính xấp xỉ hạng $1$ tốt nhất $A_1$, cùng sai số $\|A - A_1\|_2$ và $\|A - A_1\|_F$.

<details markdown="1">
<summary>Đáp án</summary>

$A_1 = \sigma_1 u_1 v_1^T = 5 \cdot \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \end{bmatrix} = \frac{5}{\sqrt{2}}\begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix}$. Theo định lý Eckart–Young, $\|A - A_1\|_2 = \sigma_2 = 2$ và $\|A - A_1\|_F = \sigma_2 = 2$.

</details>

**Bài tập 6.** Một ảnh xám cỡ $2000 \times 1500$ được xấp xỉ bằng $A_k$. Tìm giá trị $k$ nguyên lớn nhất sao cho số lượng phần tử cần lưu $k(m + n + 1)$ nhỏ hơn nghiêm ngặt $20\%$ số phần tử của ảnh gốc.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số phần tử gốc là $2000 \times 1500 = 3\,000\,000$, nên $20\%$ là $600\,000$. Mỗi hạng $1$ cần $2000 + 1500 + 1 = 3501$ số. Ta cần $3501 k < 600\,000 \implies k < 171{,}38$. Vậy $k$ lớn nhất là $k = 171$.

</details>

**Bài tập 7.** Một ma trận $A$ có các giá trị kỳ dị $8, 4, 2, 1$. Tính sai số tương đối theo chuẩn phổ $\|A - A_k\|_2 / \|A\|_2$ và theo chuẩn Frobenius $\|A - A_k\|_F / \|A\|_F$ với $k = 1, 2, 3$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\|A\|_2 = 8$ và $\|A\|_F^2 = 64 + 16 + 4 + 1 = 85$.
- $k = 1$: chuẩn phổ $4/8 = 0{,}50$; chuẩn Frobenius $\sqrt{21/85} \approx 0{,}497$.
- $k = 2$: chuẩn phổ $2/8 = 0{,}25$; chuẩn Frobenius $\sqrt{5/85} = \frac{1}{\sqrt{17}} \approx 0{,}243$.
- $k = 3$: chuẩn phổ $1/8 = 0{,}125$; chuẩn Frobenius $\sqrt{1/85} \approx 0{,}108$.

</details>

**Bài tập 8.** Trong một hệ gợi ý, ma trận đánh giá người dùng–sản phẩm cỡ $5000 \times 1000$ được xấp xỉ bằng mô hình hạng $k = 20$ dạng $UV^T$ ($U$ cỡ $5000 \times 20$, $V$ cỡ $1000 \times 20$). So sánh số tham số cần lưu với ma trận đầy đủ.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận đầy đủ có $5000 \times 1000 = 5\,000\,000$ phần tử. Mô hình hạng $20$ chỉ lưu $20(5000 + 1000) = 120\,000$ tham số, tức chỉ bằng $120\,000 / 5\,000\,000 = 2{,}4\%$ (nén hơn $41$ lần).

</details>

**Bài tập 9.** Giải thích vì sao với mọi $k \ge 1$, xấp xỉ $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ có cùng chuẩn phổ $\|A_k\|_2 = \sigma_1$ như $A$, và trên không gian hàng của nó thì tỷ số $\sigma_1 / \sigma_k$ đo độ ổn định số (số điều kiện cắt cụt).

<details markdown="1">
<summary>Đáp án</summary>

Vì $A_k$ có các giá trị kỳ dị khác $0$ là $\sigma_1 \ge \dots \ge \sigma_k > 0$, nên $\|A_k\|_2 = \sigma_1 = \|A\|_2$. Trên không gian hàng $\operatorname{span}\{v_1, \dots, v_k\}$, phép biến đổi $A_k$ co giãn tối đa $\sigma_1$ và tối thiểu $\sigma_k$, nên số điều kiện hiệu dụng là $\sigma_1 / \sigma_k$ (nhỏ hơn nhiều so với $\sigma_1 / \sigma_r$ khi bỏ đi các giá trị kỳ dị nhiễu rất nhỏ).

</details>

**Bài tập 10 (nâng cao).** Cho $B$ là một ma trận cỡ $m \times n$ bất kỳ có $\operatorname{rank}(B) \le k < r$. Trình bày chứng minh cho bất đẳng thức Eckart–Young theo chuẩn phổ: $\|A - B\|_2 \ge \sigma_{k+1}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $\operatorname{rank}(B) \le k$, không gian nghiệm $\operatorname{Null}(B) \subset \mathbb{R}^n$ có số chiều $\dim \operatorname{Null}(B) \ge n - k$. Xét không gian con $W = \operatorname{span}\{v_1, \dots, v_{k+1}\}$ có số chiều $k + 1$. Vì $(n - k) + (k + 1) = n + 1 > n$, giao $\operatorname{Null}(B) \cap W$ chứa ít nhất một vectơ đơn vị $x$ ($\|x\|_2 = 1$). Khi đó $Bx = 0$ và $x = \sum_{i=1}^{k+1} c_i v_i$ với $\sum c_i^2 = 1$, nên
$$\|(A - B)x\|_2^2 = \|Ax\|_2^2 = \sum_{i=1}^{k+1} \sigma_i^2 c_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} c_i^2 = \sigma_{k+1}^2.$$
Do đó $\|A - B\|_2 \ge \|(A - B)x\|_2 \ge \sigma_{k+1}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$ là xấp xỉ hạng $k$; lưu cần $k(m + n + 1)$ số.
- Eckart–Young: $A_k$ tốt nhất trong mọi ma trận hạng $\le k$; $\lVert A - A_k \rVert_2 = \sigma_{k+1}$, $\lVert A - A_k \rVert_F = \sqrt{\sum_{i > k}\sigma_i^2}$.
- Chọn $k$ theo khuỷu của đồ thị $\sigma_i$ hoặc theo tỷ lệ năng lượng.
- Ứng dụng: hệ gợi ý, nén, LoRA.
</div>
