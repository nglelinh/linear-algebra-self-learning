---
layout: post
title: "Phân tích thành phần chính (PCA)"
chapter: '11'
order: 5
lang: vi
categories:
- chapter11
lesson_type: required
excerpt: "Trừ trung bình, lấy SVD của ma trận dữ liệu: các vector kỳ dị phải là các hướng phương sai lớn nhất, σᵢ²/(n−1) là phương sai dọc mỗi hướng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện PCA: trừ trung bình, tính SVD (hoặc chéo hóa hiệp phương sai), chiếu dữ liệu lên $k$ thành phần chính;
- giải thích thành phần chính là hướng có phương sai lớn nhất và tính tỷ lệ phương sai giải thích;
- nhận biết khi nào cần chuẩn hóa các đặc trưng trước khi làm PCA.

</div>

## 1. Bài toán mở đầu

Cho bốn điểm dữ liệu trong mặt phẳng: $(3, 2)$, $(2, 3)$, $(0, -1)$, $(-1, 0)$. Chúng nằm gần đường thẳng hướng $(1, 1)$ đi qua tâm $(1, 1)$.

**Câu hỏi:** Nếu chỉ được giữ **một** con số cho mỗi điểm, ta nên giữ tọa độ theo hướng nào để mất ít thông tin nhất, và thuật toán SVD giúp tính hướng đó như thế nào?

## 2. Trực giác và Khám phá

Bài 10-06 đã trả lời: hướng giữ lại nhiều thông tin nhất là hướng có phương sai lớn nhất, chính là vector riêng ứng với trị riêng lớn nhất của ma trận hiệp phương sai. **PCA** (Principal Component Analysis) là quy trình đầy đủ dựa trên ý tưởng đó, và SVD là cách tính trực tiếp không cần lập ma trận hiệp phương sai.

**Quy trình PCA** cho $n$ điểm dữ liệu $x_1, \dots, x_n \in \mathbb{R}^d$:

1. **Trừ trung bình**: $\mu = \tfrac1n\sum x_j$; lập ma trận $X$ cỡ $n \times d$ có hàng thứ $j$ là $(x_j - \mu)^T$.
2. **Hiệp phương sai**: $C = \dfrac{1}{n - 1}X^TX$ (đối xứng, nửa xác định dương).
3. **SVD**: $X = U\Sigma V^T$. Khi đó $C = V\dfrac{\Sigma^T\Sigma}{n - 1}V^T$: các cột $v_1, \dots, v_d$ của $V$ là **thành phần chính**, và phương sai dọc $v_i$ là $\lambda_i = \dfrac{\sigma_i^2}{n - 1}$.
4. **Chiếu**: tọa độ mới (điểm số) là $Z_k = XV_k = U_k\Sigma_k$, cỡ $n \times k$.

**Chuẩn hóa:** PCA nhạy với đơn vị đo: một đặc trưng đo bằng mét và một đặc trưng đo bằng milimét sẽ cho kết quả rất khác. Khi các đặc trưng có đơn vị khác nhau, chia mỗi cột của $X$ cho độ lệch chuẩn của nó trước khi làm PCA (tương đương làm PCA trên ma trận tương quan).

{% include interactive-frame.html path="interactives/chapter11/pca.html" title="Minh hoạ: PCA với đám mây điểm" description="Kéo các điểm, xem trục chính PC1, PC2 và phần trăm phương sai giữ lại." height="660px" %}

### Video ngắn: PCA: hướng có phương sai lớn nhất

{% include reel.html src="pca-rotating-axis.mp4" caption="Bốn điểm (3; 2), (2; 3), (0; −1), (−1; 0), tâm μ = (1; 1). Quay một trục thử và đo phương sai của hình chiếu: lớn nhất bằng 6 ở 45°, theo v₁ = (1; 1)/√2; nhỏ nhất 2/3 ở 135°. v₁ giải thích 90% phương sai. Điểm số theo v₁: (3; 3; −3; −3)/√2. Bản im lặng." %}

### Video ngắn: PCA là vector riêng của ma trận hiệp phương sai

{% include reel.html src="pca-covariance-eigen.mp4" caption="200 điểm có ma trận hiệp phương sai Σ = [10 6; 6 5]. Quay trục thử: phương sai hình chiếu uᵀΣu lớn nhất bằng 14 ở 33,7° và nhỏ nhất bằng 1 ở hướng vuông góc. Σ biến đường tròn đơn vị thành elip; chỉ hai hướng (3; 2) và (2; −3) không bị lệch: đó là vector riêng. λ² − 15λ + 14 = 0 cho λ = 14 và 1, trục chính giữ 14/15 ≈ 93,3% phương sai. So sánh hồi quy y theo x (hệ số góc 0,6), x theo y (5/6) và trục chính (2/3). Đổi đơn vị y × 10 làm trục chính quay tới 83° (giữ 99,5%), nên cần chuẩn hóa. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Hướng đơn vị $u$ làm cực đại phương sai của các hình chiếu $\tfrac{1}{n-1}\sum_j((x_j - \mu)^Tu)^2 = u^TCu$ là $v_1$; trong các hướng vuông góc với $v_1, \dots, v_{k-1}$, hướng làm cực đại là $v_k$. Không gian $k$ chiều $\operatorname{span}(v_1, \dots, v_k)$ làm cực tiểu tổng bình phương khoảng cách từ các điểm (đã trừ trung bình) tới nó.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Phần đầu là Định lý 1 và 2 của Bài 10-06 áp dụng cho $C$. Phần sau: tổng bình phương khoảng cách tới không gian con $S$ là $\lVert X - XP_S \rVert_F^2$, với $XP_S$ có hạng $\le k$. Theo Eckart–Young (Bài 11-03), giá trị nhỏ nhất đạt khi $XP_S = X_k = XV_kV_k^T$, tức $S = \operatorname{span}(v_1, \dots, v_k)$.
</div>

Vì vậy PCA vừa là "hướng phương sai lớn nhất" vừa là "mặt phẳng khớp tốt nhất theo khoảng cách vuông góc", khác với hồi quy (Chương 08) chỉ đo khoảng cách theo phương thẳng đứng.

Tỷ lệ phương sai giải thích bởi $k$ thành phần đầu là $\dfrac{\sigma_1^2 + \dots + \sigma_k^2}{\sigma_1^2 + \dots + \sigma_d^2}$, đúng bằng tỷ lệ "năng lượng" của Bài 11-03. Chọn $k$ nhỏ nhất đạt ngưỡng (chẳng hạn $90\%$ hoặc $95\%$), hoặc theo khuỷu của đồ thị (scree plot).

<div class="textbook-statement" markdown="1">
**Ghi nhớ (hướng phương sai lớn nhất).** Hướng đơn vị $u$ làm cực đại phương sai của hình chiếu $u^TCu$ là vector riêng $v_1$ ứng với trị riêng lớn nhất $\lambda_1$ của ma trận hiệp phương sai $C$, và phương sai dọc hướng đó bằng đúng $\lambda_1$. Chỉ giữ $v_1$ thì tỷ lệ phương sai giữ lại là

$$
\frac{\lambda_1}{\lambda_1 + \lambda_2 + \dots + \lambda_d} = \frac{\lambda_1}{\operatorname{tr} C}.
$$

Ví dụ: $C = \begin{bmatrix} 10 & 6 \\ 6 & 5 \end{bmatrix}$ có $\lambda_1 = 14$, $\lambda_2 = 1$ (vết $15$, định thức $14$), nên $v_1 \parallel (3, 2)$ giữ $14/15 \approx 93{,}3\%$ phương sai.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (ví dụ mở đầu).** $\mu = (1, 1)$, và

$$
X = \begin{bmatrix} 2 & 1 \\ 1 & 2 \\ -1 & -2 \\ -2 & -1 \end{bmatrix}, \qquad X^TX = \begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}, \qquad C = \frac13\begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix}.
$$

$X^TX$ có trị riêng $18$ (hướng $(1, 1)$) và $2$ (hướng $(1, -1)$), nên $\sigma_1 = 3\sqrt2$, $\sigma_2 = \sqrt2$, phương sai $\lambda_1 = 6$, $\lambda_2 = \tfrac23$. Thành phần chính thứ nhất $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ giải thích $18/20 = 90\%$ phương sai. Điểm số theo $v_1$: $Xv_1 = \tfrac{1}{\sqrt2}(3, 3, -3, -3)$.
</div>

## 5. Ứng dụng

- **Trực quan hóa.** Chiếu dữ liệu nhiều chiều (ảnh, biểu hiện gen, embedding) lên hai thành phần chính đầu để vẽ trên mặt phẳng.
- **Khuôn mặt riêng (eigenfaces).** Mỗi ảnh khuôn mặt $64 \times 64$ là một vector trong $\mathbb{R}^{4096}$; vài chục thành phần chính đã đủ để nhận dạng và tái tạo khá tốt.
- **Phân tích dữ liệu bỏ phiếu đa chiều (Tòa án Tối cao Hoa Kỳ, 1994–2005).** Xét ma trận dữ liệu $A \in \mathbb{R}^{9 \times 911}$ ghi lại phiếu biểu quyết của $9$ thẩm phán trong $911$ vụ án ($+1$ nếu bỏ phiếu cùng đa số, $-1$ nếu thuộc thiểu số). Phân rã SVD của $A$ cho thấy chỉ hai thành phần kỳ dị đầu tiên ($\mathbf{u}_1, \mathbf{u}_2$) đã giải thích phần lớn cấu trúc dữ liệu: $\mathbf{u}_1$ đo mức độ đồng thuận chung (các vụ nhất trí cao), còn tọa độ trên $\mathbf{u}_2$ sắp xếp tự nhiên $9$ thẩm phán dọc theo một trục quan điểm một chiều (từ bảo thủ đến tự do) mà không cần bất kỳ nhãn chính trị nào từ trước.
- **Liên hệ học sâu.** PCA là một *autoencoder tuyến tính*: mã hóa $z = V_k^T(x - \mu)$, giải mã $\hat x = \mu + V_kz$, và Định lý 1 nói đây là cặp mã hóa–giải mã tuyến tính có sai số tái tạo nhỏ nhất (khóa Học sâu, Chương 12).

```python
import numpy as np
X = np.array([[3., 2.], [2., 3.], [0., -1.], [-1., 0.]])
Xc = X - X.mean(axis=0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print(Vt[0], s**2 / (s**2).sum())      # ±[0.707, 0.707], [0.9, 0.1]
```

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm trung bình mẫu $\mu$ và ma trận đã quy tâm $X$ cho ba điểm $(2, 4)$, $(4, 2)$, $(6, 6)$.

<details markdown="1">
<summary>Đáp án</summary>

Trung bình $\mu = \left(\frac{2+4+6}{3}, \frac{4+2+6}{3}\right) = (4, 4)$. Trừ $\mu$ khỏi từng điểm thu được ma trận quy tâm $X = \begin{bmatrix} -2 & 0 \\ 0 & -2 \\ 2 & 2 \end{bmatrix}$.

</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao trước khi chạy PCA ta bắt buộc phải trừ trung bình $\mu$ (quy tâm dữ liệu về gốc tọa độ)? Điều gì xảy ra nếu ta chạy SVD trực tiếp lên ma trận dữ liệu chưa trừ trung bình khi đám mây điểm nằm rất xa gốc tọa độ?

<details markdown="1">
<summary>Đáp án</summary>

Nếu không trừ trung bình, $v_1$ của SVD sẽ cố gắng tìm đường thẳng đi qua **gốc tọa độ** $(0, 0)$ gần đám mây điểm nhất, tức là hướng từ gốc tọa độ tới tâm $\mu$ của đám mây, chứ không phải hướng trải dài (phương sai lớn nhất) bên trong đám mây dữ liệu.

</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng các thành phần chính $v_1, \dots, v_d$ là trực giao nhau, và các biến mới (điểm số) $z_i = X v_i$ và $z_j = X v_j$ ($i \ne j$) không tương quan nhau (tức $z_i^T z_j = 0$).

<details markdown="1">
<summary>Đáp án</summary>

Vì $X = U \Sigma V^T$ và $V$ là ma trận trực giao, các cột $v_1, \dots, v_d$ trực chuẩn ($v_i^T v_j = 0$ khi $i \ne j$). Hơn nữa, $z_i = X v_i = \sigma_i u_i$ và $z_j = X v_j = \sigma_j u_j$. Vì $U$ trực giao nên $z_i^T z_j = \sigma_i \sigma_j u_i^T u_j = 0$ khi $i \ne j$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh đường thẳng hồi quy tuyến tính (tối thiểu hóa tổng bình phương sai số theo phương thẳng đứng $y$) và thành phần chính thứ nhất PC1 (tối thiểu hóa tổng bình phương khoảng cách vuông góc tới đường thẳng) trên cùng một tập điểm 2D $(x, y)$. Khi nào hai đường thẳng này khác nhau đáng kể?

<details markdown="1">
<summary>Đáp án</summary>

Hồi quy tuyến tính tối thiểu hóa $\sum (y_i - \hat y_i)^2$ theo phương thẳng đứng, coi $x$ là biến không có nhiễu và không đối xứng giữa $x, y$. PC1 tối thiểu hóa $\sum d_\perp(x_i, y_i)^2$ vuông góc với đường thẳng, hoàn toàn đối xứng giữa các trục (nhưng phụ thuộc tỷ lệ đơn vị đo). Khi dữ liệu có độ phân tán lớn và hai trục không chuẩn hóa giống nhau (hoặc khi hệ số góc không quá nhỏ), hai đường thẳng sẽ lệch nhau rõ rệt.

</details>

### Bậc 5: Khám phá mở rộng

5. Khi giảm chiều từ $d = 1000$ xuống $k = 50$ bằng PCA trước khi đưa dữ liệu vào một thuật toán phân loại, ta mất đi $5\%$ phương sai nhưng lại tăng tốc đáng kể và giảm hiện tượng quá khớp (overfitting). Hãy nêu một tình huống thực tế mà $5\%$ phương sai bị bỏ đi lại chính là thông tin quan trọng nhất để phân biệt hai lớp dữ liệu.

---

**Luyện tập thêm.**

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

**Bài tập 3.** Hai đặc trưng: chiều cao (m, phương sai $0{,}01$) và cân nặng (kg, phương sai $100$), tương quan $0{,}7$. PCA không chuẩn hóa cho thành phần chính thứ nhất gần như trùng hướng nào? Vì sao nên chuẩn hóa?

<details>
<summary>Đáp án</summary>

Gần như trùng trục cân nặng, vì phương sai cân nặng lớn hơn $10^4$ lần: kết quả phản ánh đơn vị đo chứ không phản ánh cấu trúc. Sau chuẩn hóa, ma trận tương quan $\begin{bmatrix} 1 & 0{,}7 \\ 0{,}7 & 1 \end{bmatrix}$ cho $v_1 = \tfrac{1}{\sqrt2}(1, 1)$ với tỷ lệ $85\%$.

</details>

**Bài tập 4 (lập trình).** Làm PCA trên bộ dữ liệu Iris ($150$ điểm, $4$ đặc trưng, đơn vị cm), vẽ tỷ lệ phương sai giải thích và hình chiếu lên hai thành phần đầu, tô màu theo loài.

<details>
<summary>Đáp án</summary>

Không chuẩn hóa, tỷ lệ phương sai giải thích xấp xỉ $92\%, 5\%, 2\%, 0{,}5\%$: hai thành phần đầu giữ khoảng $98\%$. Trên hình chiếu, loài *setosa* tách hẳn, hai loài còn lại chồng lên nhau một phần.

</details>

**Bài tập 5.** Thực hiện PCA cho bốn điểm đã quy tâm $(-2, -2)$, $(-1, 1)$, $(1, -1)$, $(2, 2)$: tính $X^T X$, hai thành phần chính và tỷ lệ phương sai giải thích của thành phần chính thứ nhất.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $X = \begin{bmatrix} -2 & -2 \\ -1 & 1 \\ 1 & -1 \\ 2 & 2 \end{bmatrix}$, suy ra $X^T X = \begin{bmatrix} 10 & 6 \\ 6 & 10 \end{bmatrix}$. Trị riêng là $\lambda_1 = 16$ với $v_1 = \frac{1}{\sqrt{2}}(1, 1)$ và $\lambda_2 = 4$ với $v_2 = \frac{1}{\sqrt{2}}(1, -1)$. Thành phần chính thứ nhất là $v_1 = \frac{1}{\sqrt{2}}(1, 1)$, giải thích $16 / (16 + 4) = 80\%$ tổng phương sai.

</details>

**Bài tập 6.** Một tập dữ liệu gồm $n = 10$ mẫu trong $\mathbb{R}^3$ sau khi trừ trung bình có ma trận $X$ với các giá trị kỳ dị $\sigma_1 = 6$, $\sigma_2 = 3$, $\sigma_3 = 1$. Tính phương sai mẫu dọc theo từng thành phần chính và tổng phương sai mẫu.

<details markdown="1">
<summary>Đáp án</summary>

Phương sai mẫu dọc theo thành phần chính thứ $i$ là $\lambda_i = \frac{\sigma_i^2}{n - 1} = \frac{\sigma_i^2}{9}$. Vậy $\lambda_1 = 36/9 = 4$, $\lambda_2 = 9/9 = 1$, $\lambda_3 = 1/9$. Tổng phương sai mẫu là $4 + 1 + 1/9 = 46/9 \approx 5{,}11$.

</details>

**Bài tập 7.** Cho hai đặc trưng có ma trận hiệp phương sai mẫu $C = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$. Tìm thành phần chính thứ nhất $v_1$ và tỷ lệ phần trăm phương sai nó giữ lại.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{tr} C = 7$, $\det C = 6$, nên trị riêng của $C$ là $\lambda_1 = 6$ và $\lambda_2 = 1$. Vector riêng đơn vị ứng với $\lambda_1 = 6$ là $v_1 = \frac{1}{\sqrt{5}}(2, 1)^T$. Tỷ lệ phương sai giữ lại là $6 / (6 + 1) = 6/7 \approx 85{,}7\%$.

</details>

**Bài tập 8.** Với $4$ điểm trong Bài tập 5, hãy tính tọa độ chiếu $1$ chiều $z = Xv_1$, điểm tái tạo $2$ chiều $\hat{X} = z v_1^T$ và tổng bình phương sai số tái tạo $\|X - \hat{X}\|_F^2$.

<details markdown="1">
<summary>Đáp án</summary>

Với $v_1 = \frac{1}{\sqrt{2}}(1, 1)^T$, ta có $z = Xv_1 = (-2\sqrt{2},\, 0,\, 0,\, 2\sqrt{2})^T$. Tái tạo $\hat{X} = zv_1^T$ cho bốn điểm $(-2, -2)$, $(0, 0)$, $(0, 0)$, $(2, 2)$. Sai số tái tạo $X - \hat{X}$ có các hàng $(0, 0)$, $(-1, 1)$, $(1, -1)$, $(0, 0)$, nên $\|X - \hat{X}\|_F^2 = 2 + 2 = 4 = \sigma_2^2$.

</details>

**Bài tập 9.** Giả sử trong một bộ dữ liệu có $2$ đặc trưng $(x_1, x_2)$ với phương sai bằng nhau, ta vô tình nhân bản thêm một cột giống hệt $x_1$ (thành $(x_1, x_2, x_1)$) mà không chuẩn hóa lại. Điều này ảnh hưởng thế nào đến tổng phương sai và hướng thành phần chính thứ nhất?

<details markdown="1">
<summary>Đáp án</summary>

Tổng phương sai tăng thêm đúng bằng $\operatorname{Var}(x_1)$, và hướng của $x_1$ bị khuếch đại trọng số lên gấp đôi trong $X^T X$, làm thành phần chính thứ nhất bị kéo lệch về phía $x_1$ (dù thực chất không có thông tin mới nào được thêm vào).

</details>

**Bài tập 10 (nâng cao).** Chứng minh rằng trong mọi vector đơn vị $v \in \mathbb{R}^d$, hướng tối đa hóa phương sai chiếu $\frac{1}{n-1}\|Xv\|_2^2$ chính là vector kỳ dị phải thứ nhất $v_1$ của ma trận dữ liệu đã quy tâm $X$, với giá trị lớn nhất bằng $\frac{\sigma_1^2}{n-1}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $X = U\Sigma V^T$. Vì $U$ trực giao và $V = [v_1\ \dots\ v_d]$ trực giao, đặt $c = V^T v$ thì $\|c\|_2 = \|v\|_2 = 1$ và
$$\|Xv\|_2^2 = \|U\Sigma V^T v\|_2^2 = \|\Sigma c\|_2^2 = \sum_{i=1}^r \sigma_i^2 c_i^2 \le \sigma_1^2 \sum_{i=1}^d c_i^2 = \sigma_1^2.$$
Dấu bằng đạt được khi $c = (\pm 1, 0, \dots, 0)^T$, tức $v = \pm v_1$, khi đó phương sai chiếu đạt cực đại $\frac{\sigma_1^2}{n-1}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- PCA: trừ trung bình, $X = U\Sigma V^T$; thành phần chính là các cột của $V$, phương sai là $\sigma_i^2/(n - 1)$.
- $v_1$ là hướng phương sai lớn nhất; $\operatorname{span}(v_1, \dots, v_k)$ là không gian $k$ chiều khớp tốt nhất theo khoảng cách vuông góc.
- Tỷ lệ phương sai giải thích $\sum_{i \le k}\sigma_i^2/\sum\sigma_i^2$; chuẩn hóa khi các đặc trưng có đơn vị khác nhau.
- PCA là autoencoder tuyến tính tối ưu.
</div>
