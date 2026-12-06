---
layout: post
title: "Phân tích thành phần chính (PCA)"
chapter: '11'
order: 5
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Trừ trung bình, lấy SVD của ma trận dữ liệu: các vectơ kỳ dị phải là các hướng phương sai lớn nhất, σᵢ²/(n−1) là phương sai dọc mỗi hướng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện PCA: trừ trung bình, tính SVD (hoặc chéo hoá hiệp phương sai), chiếu dữ liệu lên $k$ thành phần chính;
- giải thích thành phần chính là hướng có phương sai lớn nhất và tính tỷ lệ phương sai giải thích;
- nhận biết khi nào cần chuẩn hoá các đặc trưng trước khi làm PCA.

</div>

## Ví dụ mở đầu

Bốn điểm dữ liệu trong mặt phẳng: $(3, 2)$, $(2, 3)$, $(0, -1)$, $(-1, 0)$. Chúng nằm gần đường thẳng hướng $(1, 1)$ qua tâm $(1, 1)$. Nếu chỉ được giữ **một** số cho mỗi điểm, nên giữ toạ độ theo hướng nào để mất ít thông tin nhất? Bài 10-06 đã trả lời: hướng có phương sai lớn nhất, là vectơ riêng lớn nhất của ma trận hiệp phương sai. PCA là quy trình đầy đủ dựa trên ý đó, và SVD là cách tính nó.

## Quy trình PCA

Cho $n$ điểm dữ liệu $x_1, \dots, x_n \in \mathbb{R}^d$.

1. **Trừ trung bình**: $\mu = \tfrac1n\sum x_j$; lập ma trận $X$ cỡ $n \times d$ có hàng thứ $j$ là $(x_j - \mu)^T$.
2. **Hiệp phương sai**: $C = \dfrac{1}{n - 1}X^TX$ (đối xứng, nửa xác định dương).
3. **SVD**: $X = U\Sigma V^T$. Khi đó $C = V\dfrac{\Sigma^T\Sigma}{n - 1}V^T$: các cột $v_1, \dots, v_d$ của $V$ là **thành phần chính**, và phương sai dọc $v_i$ là $\lambda_i = \dfrac{\sigma_i^2}{n - 1}$.
4. **Chiếu**: toạ độ mới (điểm số) là $Z_k = XV_k = U_k\Sigma_k$, cỡ $n \times k$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Hướng đơn vị $u$ làm cực đại phương sai của các hình chiếu $\tfrac{1}{n-1}\sum_j((x_j - \mu)^Tu)^2 = u^TCu$ là $v_1$; trong các hướng vuông góc với $v_1, \dots, v_{k-1}$, hướng làm cực đại là $v_k$. Không gian $k$ chiều $\operatorname{span}(v_1, \dots, v_k)$ làm cực tiểu tổng bình phương khoảng cách từ các điểm (đã trừ trung bình) tới nó.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần đầu là Định lý 1 và 2 của Bài 10-06 áp dụng cho $C$. Phần sau: tổng bình phương khoảng cách tới không gian con $S$ là $\lVert X - XP_S \rVert_F^2$, với $XP_S$ có hạng $\le k$. Theo Eckart–Young (Bài 11-03), giá trị nhỏ nhất đạt khi $XP_S = X_k = XV_kV_k^T$, tức $S = \operatorname{span}(v_1, \dots, v_k)$.
</div>

Vì vậy PCA vừa là "hướng phương sai lớn nhất" vừa là "mặt phẳng khớp tốt nhất theo khoảng cách vuông góc", khác với hồi quy (Chương 08) chỉ đo khoảng cách theo phương thẳng đứng.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** $\mu = (1, 1)$, và

$$
X = \begin{bmatrix} 2 & 1 \\ 1 & 2 \\ -1 & -2 \\ -2 & -1 \end{bmatrix}, \qquad X^TX = \begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}, \qquad C = \frac13\begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}.
$$

$X^TX$ có trị riêng $18$ (hướng $(1, 1)$) và $2$ (hướng $(1, -1)$), nên $\sigma_1 = 3\sqrt2$, $\sigma_2 = \sqrt2$, phương sai $\lambda_1 = 6$, $\lambda_2 = \tfrac23$. Thành phần chính thứ nhất $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ giải thích $18/20 = 90\%$ phương sai. Điểm số theo $v_1$: $Xv_1 = \tfrac{1}{\sqrt2}(3, 3, -3, -3)$.
</div>

## Tỷ lệ phương sai giải thích và chọn $k$

Tỷ lệ phương sai giải thích bởi $k$ thành phần đầu là $\dfrac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_d^2}$, đúng bằng tỷ lệ "năng lượng" của Bài 11-03. Chọn $k$ nhỏ nhất đạt ngưỡng (chẳng hạn $90\%$ hoặc $95\%$), hoặc theo khuỷu của đồ thị (scree plot).

<div class="textbook-statement" markdown="1">
**Ghi nhớ (hướng phương sai lớn nhất).** Hướng đơn vị $u$ làm cực đại phương sai của hình chiếu $u^TCu$ là vectơ riêng $v_1$ ứng với trị riêng lớn nhất $\lambda_1$ của ma trận hiệp phương sai $C$, và phương sai dọc hướng đó bằng đúng $\lambda_1$. Chỉ giữ $v_1$ thì tỷ lệ phương sai giữ lại là

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2 + \dots + \lambda_d} = \frac{\lambda_1}{\operatorname{tr} C}.
$$

Ví dụ: $C = \begin{bmatrix} 10 & 6 \\ 6 & 5 \end{bmatrix}$ có $\lambda_1 = 14$, $\lambda_2 = 1$ (vết $15$, định thức $14$), nên $v_1 \parallel (3, 2)$ giữ $14/15 \approx 93{,}3\%$ phương sai.
</div>

**Chuẩn hoá.** PCA nhạy với đơn vị đo: một đặc trưng đo bằng mét và một đặc trưng đo bằng milimét sẽ cho kết quả rất khác. Khi các đặc trưng có đơn vị khác nhau, chia mỗi cột của $X$ cho độ lệch chuẩn của nó trước khi làm PCA (tương đương làm PCA trên ma trận tương quan).

## Ứng dụng: giảm chiều và trực quan hoá

- **Trực quan hoá.** Chiếu dữ liệu nhiều chiều (ảnh, biểu hiện gen, embedding) lên hai thành phần chính đầu để vẽ trên mặt phẳng.
- **Khuôn mặt riêng (eigenfaces).** Mỗi ảnh khuôn mặt $64 \times 64$ là một vectơ trong $\mathbb{R}^{4096}$; vài chục thành phần chính đã đủ để nhận dạng và tái tạo khá tốt.
- **Liên hệ học sâu.** PCA là một *autoencoder tuyến tính*: mã hoá $z = V_k^T(x - \mu)$, giải mã $\hat x = \mu + V_kz$, và Định lý 1 nói đây là cặp mã hoá–giải mã tuyến tính có sai số tái tạo nhỏ nhất (khoá Học sâu, Chương 12).

```python
import numpy as np
X = np.array([[3., 2.], [2., 3.], [0., -1.], [-1., 0.]])
Xc = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print(Vt[0], s**2 / (s**2).sum())      # ±[0.707, 0.707], [0.9, 0.1]
```

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter11/pca.html" title="Minh hoạ: PCA với đám mây điểm" description="Kéo các điểm, xem trục chính PC1, PC2 và phần trăm phương sai giữ lại." height="660px" %}

### Video ngắn: PCA: hướng có phương sai lớn nhất

{% include reel.html src="pca-rotating-axis.mp4" caption="Bốn điểm (3; 2), (2; 3), (0; −1), (−1; 0), tâm μ = (1; 1). Quay một trục thử và đo phương sai của hình chiếu: lớn nhất bằng 6 ở 45°, theo v₁ = (1; 1)/√2; nhỏ nhất 2/3 ở 135°. v₁ giải thích 90% phương sai. Điểm số theo v₁: (3; 3; −3; −3)/√2. Bản im lặng." %}

### Video ngắn: PCA là vectơ riêng của ma trận hiệp phương sai

{% include reel.html src="pca-covariance-eigen.mp4" caption="200 điểm có ma trận hiệp phương sai Σ = [10 6; 6 5]. Quay trục thử: phương sai hình chiếu uᵀΣu lớn nhất bằng 14 ở 33,7° và nhỏ nhất bằng 1 ở hướng vuông góc. Σ biến đường tròn đơn vị thành elip; chỉ hai hướng (3; 2) và (2; −3) không bị lệch: đó là vectơ riêng. λ² − 15λ + 14 = 0 cho λ = 14 và 1, trục chính giữ 14/15 ≈ 93,3% phương sai. So sánh hồi quy y theo x (hệ số góc 0,6), x theo y (5/6) và trục chính (2/3). Đổi đơn vị y × 10 làm trục chính quay tới 83° (giữ 99,5%), nên cần chuẩn hoá. Bản im lặng." %}

## Bài tập

**Bài tập 1.** Làm PCA cho ba điểm $(1, 0)$, $(0, 1)$, $(2, 2)$: tìm trung bình, thành phần chính thứ nhất và tỷ lệ phương sai giải thích.

<details>
<summary>Đáp án</summary>

$\mu = (1, 1)$, $X = \begin{bmatrix} 0 & -1 \\ -1 & 0 \\ 1 & 1 \end{bmatrix}$, $X^TX = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ với trị riêng $3$ (hướng $(1, 1)$) và $1$ (hướng $(1, -1)$). $v_1 = \tfrac{1}{\sqrt2}(1, 1)$, giải thích $3/4 = 75\%$ phương sai.

</details>

**Bài tập 2.** Chứng minh tổng phương sai $\operatorname{tr} C = \sum_i\lambda_i$ không đổi khi xoay hệ trục, và bằng tổng phương sai của từng đặc trưng gốc.

<details>
<summary>Đáp án</summary>

$\operatorname{tr} C = \sum_i C_{ii}$ là tổng phương sai của từng đặc trưng. Vết bằng tổng trị riêng, và $\operatorname{tr}(Q^TCQ) = \operatorname{tr}(C)$ với mọi $Q$ trực giao.

</details>

**Bài tập 3.** Hai đặc trưng: chiều cao (m, phương sai $0{,}01$) và cân nặng (kg, phương sai $100$), tương quan $0{,}7$. PCA không chuẩn hoá cho thành phần chính thứ nhất gần như trùng hướng nào? Vì sao nên chuẩn hoá?

<details>
<summary>Đáp án</summary>

Gần như trùng trục cân nặng, vì phương sai cân nặng lớn hơn $10^4$ lần: kết quả phản ánh đơn vị đo chứ không phản ánh cấu trúc. Sau chuẩn hoá, ma trận tương quan $\begin{bmatrix} 1 & 0{,}7 \\ 0{,}7 & 1 \end{bmatrix}$ cho $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ với tỷ lệ $85\%$.

</details>

**Bài tập 4 (lập trình).** Làm PCA trên bộ dữ liệu Iris ($150$ điểm, $4$ đặc trưng, đơn vị cm), vẽ tỷ lệ phương sai giải thích và hình chiếu lên hai thành phần đầu, tô màu theo loài.

<details>
<summary>Đáp án</summary>

Không chuẩn hoá, tỷ lệ phương sai giải thích xấp xỉ $92\%, 5\%, 2\%, 0{,}5\%$: hai thành phần đầu giữ khoảng $98\%$. Trên hình chiếu, loài *setosa* tách hẳn, hai loài còn lại chồng lên nhau một phần.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- PCA: trừ trung bình, $X = U\Sigma V^T$; thành phần chính là các cột của $V$, phương sai là $\sigma_i^2/(n - 1)$.
- $v_1$ là hướng phương sai lớn nhất; $\operatorname{span}(v_1, \dots, v_k)$ là không gian $k$ chiều khớp tốt nhất theo khoảng cách vuông góc.
- Tỷ lệ phương sai giải thích $\sum_{i \le k}\sigma_i^2/\sum\sigma_i^2$; chuẩn hoá khi các đặc trưng có đơn vị khác nhau.
- PCA là autoencoder tuyến tính tối ưu.
</div>
