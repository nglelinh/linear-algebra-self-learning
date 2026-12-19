---
layout: post
title: "Hệ gợi ý bằng phân rã ma trận"
chapter: '14'
order: 4
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Ma trận đánh giá người dùng × sản phẩm thường gần hạng thấp: R ≈ UVᵀ. Học U, V từ các ô đã biết bằng bình phương tối thiểu xen kẽ, rồi dùng tích u_iᵀv_j để đoán các ô còn trống."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô hình hóa ma trận đánh giá bằng phân rã hạng thấp $R \approx UV^T$ và giải thích ý nghĩa các vector ẩn;
- dùng giả thiết hạng thấp để điền ô thiếu trong ví dụ nhỏ;
- viết bài toán tối ưu trên các ô đã quan sát và thuật toán bình phương tối thiểu xen kẽ (ALS), nhận ra mỗi bước là một bài hồi quy ridge;
- liên hệ với SVD rút gọn và định lý Eckart–Young.

</div>

## 1. Bài toán mở đầu

Bốn người dùng chấm điểm bốn bộ phim (thang $1$–$5$; dấu ? là chưa xem):

| | Phim 1 | Phim 2 | Phim 3 | Phim 4 |
|---|---|---|---|---|
| An | $5$ | $4$ | $1$ | ? |
| Bình | ? | $2$ | $5$ | $4$ |
| Chi | $3$ | $3$ | $3$ | $3$ |
| Dũng | $4{,}2$ | $3{,}6$ | ? | $2{,}4$ |

Ta có nên gợi ý Phim 3 cho Dũng không? Nếu các ô hoàn toàn độc lập với nhau thì không thể đoán. Nhưng sở thích của con người có cấu trúc ẩn: Phim 1, 2 nghiêng về hành động, Phim 3, 4 nghiêng về tình cảm; An thích hành động, Bình thích tình cảm. Nếu mỗi người dùng và mỗi bộ phim được mô tả bởi **chỉ vài con số ẩn**, cả ma trận đánh giá sẽ có **hạng thấp**, cho phép điền chính xác những ô còn trống.

**Câu hỏi:** Làm thế nào học các vector ẩn $u_i, v_j$ khi phần lớn các ô trong ma trận đánh giá bị khuyết, và bài toán này liên hệ thế nào với hồi quy ridge và SVD?

## 2. Trực giác và Khám phá

Hãy tưởng tượng $k$ "sở thích tiềm ẩn" (như hành động, tình cảm, hài hước). Mỗi bộ phim $j$ mang một hồ sơ $v_j \in \mathbb{R}^k$ cho biết bộ phim đậm chất từng thể loại đến mức nào; mỗi người dùng $i$ mang một hồ sơ $u_i \in \mathbb{R}^k$ đo mức độ yêu thích tương ứng. Khi đó điểm đánh giá dự đoán $\hat r_{ij} = u_i^T v_j$ chính là tích vô hướng đo độ khớp giữa sở thích và nội dung.

Do $R \approx UV^T$ có tới $(m + n)k$ ẩn số nhân với nhau nên hàm mất mát không lồi đồng thời theo $(U, V)$. Tuy nhiên, nếu giữ cố định $V$ và chỉ cập nhật $U$, bài toán lập tức trở thành $m$ bài toán bình phương tối thiểu độc lập (thực chất là hồi quy ridge)! Thuật toán **bình phương tối thiểu xen kẽ (ALS)** chỉ việc luân phiên cố định $V$ giải $U$, rồi cố định $U$ giải $V$.

{% include interactive-frame.html path="interactives/chapter14/goi_y.html" title="Minh hoạ: hệ gợi ý bằng phân rã ma trận" description="Bấm vào ô để sửa điểm, kéo hạng k và λ, xem các ô trống được dự đoán." height="820px" %}

### Video ngắn: Hệ gợi ý bằng phân rã ma trận

{% include reel.html src="la-1404-matrix-factorization-recsys.mp4" caption="Không gian gu ẩn 2 chiều, thuật toán luân phiên ALS, điều chuẩn L2 và quy mô Netflix Prize." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa (Mô hình nhân tố ẩn).** Với ma trận đánh giá $R \in \mathbb{R}^{m \times n}$ ($m$ người dùng, $n$ sản phẩm), một **mô hình nhân tố ẩn** hạng $k$ gán cho người dùng $i$ vector $u_i \in \mathbb{R}^k$ và sản phẩm $j$ vector $v_j \in \mathbb{R}^k$, rồi dự đoán

$$
\hat r_{ij} = u_i^Tv_j, \qquad \text{tức } \hat R = UV^T,\ U \in \mathbb{R}^{m \times k},\ V \in \mathbb{R}^{n \times k}.
$$
</div>

Ma trận $UV^T$ luôn có hạng $\le k$ (Bài 14-03, Định lý 1). Mô hình chỉ cần $(m + n)k$ tham số thay vì $mn$ ô, nhỏ hơn rất nhiều khi $k \ll m, n$.

**Học từ dữ liệu thiếu.** Gọi $\Omega$ là tập các ô đã quan sát. Ta cực tiểu hóa:

$$
\min_{U, V}\ \sum_{(i, j) \in \Omega} \left(r_{ij} - u_i^Tv_j\right)^2 + \lambda\left(\lVert U \rVert_F^2 + \lVert V \rVert_F^2\right).
$$

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Một bước ALS).** Cố định $V$. Với người dùng $i$, gọi $V_i$ là ma trận gồm các hàng $v_j^T$ của những sản phẩm $i$ đã chấm, và $r_i$ là vector điểm tương ứng. Khi đó $u_i$ tối ưu là nghiệm duy nhất (với $\lambda > 0$) của bài hồi quy ridge

$$
(V_i^TV_i + \lambda I)\,u_i = V_i^Tr_i.
$$

Tương tự cho mỗi $v_j$ khi cố định $U$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Khi $V$ cố định, hàm mục tiêu tách thành tổng các hạng tử độc lập theo từng $u_i$: $\lVert V_iu_i - r_i \rVert^2 + \lambda\lVert u_i \rVert^2$ (cộng hằng số). Đây là hồi quy ridge với ma trận thiết kế $V_i$; đặt gradient bằng $0$ cho phương trình trên (Bài 14-02, Bài tập 3), và ma trận $V_i^TV_i + \lambda I$ xác định dương khi $\lambda > 0$ nên nghiệm duy nhất. $\blacksquare$
</div>

**Liên hệ với SVD.** Nếu mọi ô đều biết và $\lambda = 0$, bài toán là $\min \lVert R - UV^T \rVert_F$ với hạng $\le k$; theo định lý Eckart–Young (Bài 11-03), nghiệm là SVD rút gọn $R_k = U_k\Sigma_kV_k^T$ (chẳng hạn chọn $U = U_k\Sigma_k^{1/2}$, $V = V_k\Sigma_k^{1/2}$).

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bảng đầy đủ từ ví dụ mở đầu).** Bảng điểm bốn phim được sinh từ $k = 2$ nhân tố (hành động, tình cảm):

$$
U = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 0{,}5 & 0{,}5 \\ 0{,}8 & 0{,}2 \end{bmatrix}, \quad
V = \begin{bmatrix} 5 & 1 \\ 4 & 2 \\ 1 & 5 \\ 2 & 4 \end{bmatrix}, \quad
UV^T = \begin{bmatrix} 5 & 4 & 1 & 2 \\ 1 & 2 & 5 & 4 \\ 3 & 3 & 3 & 3 \\ 4{,}2 & 3{,}6 & 1{,}8 & 2{,}4 \end{bmatrix}.
$$

Ma trận này có hạng $2$ (giá trị kỳ dị khác $0$ là $\approx 12{,}04$ và $4{,}75$). Các ô còn trống được dự đoán là An–Phim 4: $2$; Bình–Phim 1: $1$; Dũng–Phim 3: $1{,}8$. Không nên gợi ý Phim 3 cho Dũng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Người dùng mới).** Biết $V$ như trên, một người mới chấm Phim 1 là $5$ và Phim 3 là $2$. Tìm $u$ sao cho $5u_1 + u_2 = 5$ và $u_1 + 5u_2 = 2$:

$$
\begin{bmatrix} 5 & 1 \\ 1 & 5 \end{bmatrix} u = \begin{bmatrix} 5 \\ 2 \end{bmatrix} \implies u = \tfrac1{24}\begin{bmatrix} 23 \\ 5 \end{bmatrix} \approx (0{,}958;\ 0{,}208).
$$

Dự đoán Phim 2: $4 \cdot \tfrac{23}{24} + 2 \cdot \tfrac{5}{24} = 4{,}25$; Phim 4: $2 \cdot \tfrac{23}{24} + 4 \cdot \tfrac{5}{24} = 2{,}75$. Khi người dùng chấm nhiều phim hơn $k$, hệ trở thành bài bình phương tối thiểu (Chương 08).
</div>

## 5. Ứng dụng

**Giải thưởng Netflix.** Năm 2006 Netflix công bố khoảng 100 triệu đánh giá của 480 nghìn người dùng cho 17 nghìn phim (chỉ khoảng 1% số ô được biết) và treo giải một triệu đô la cho ai giảm được 10% sai số dự đoán. Các đội dẫn đầu đều dựa vào phân rã ma trận như trên (cộng thêm hệ số lệch cho từng người, từng phim và yếu tố thời gian); đội thắng năm 2009 kết hợp hàng trăm mô hình mà lõi là các nhân tố ẩn. Ngày nay, các "embedding" người dùng và sản phẩm trong hệ gợi ý thương mại vẫn là hậu duệ trực tiếp của $u_i$ và $v_j$.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho $U = \begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$ và $V = \begin{bmatrix} 2 & 1 \\ 0 & 4 \end{bmatrix}$. Tính ma trận dự đoán $\hat R = UV^T$.

<details markdown="1">
<summary>Đáp án</summary>

$$\hat R = \begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 1 & 4 \end{bmatrix} = \begin{bmatrix} 4 & 8 \\ 6 & 0 \end{bmatrix}.$$

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Tại sao trong thực tế, khi $m = 100\,000$ người dùng và $n = 20\,000$ sản phẩm, việc đặt $k = 50$ lại giúp tránh ghi nhớ nhiễu (overfitting) so với việc học một ma trận đầy đủ hạng cao?

<details markdown="1">
<summary>Đáp án</summary>

Ma trận đầy đủ có $2 \times 10^9$ ô tự do — nhiều hơn hẳn số đánh giá đã quan sát (thường chỉ $\sim 1\%$ là $2 \times 10^7$ ô), nên dễ khớp luôn nhiễu ngẫu nhiên. Với $k = 50$, mô hình chỉ có $(100\,000 + 20\,000) \times 50 = 6 \times 10^6$ tham số, buộc phải tìm các cấu trúc sở thích chung mang tính khái quát.

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng với mỗi bước của thuật toán ALS, giá trị của hàm mục tiêu $J(U, V) = \sum_{(i,j)\in\Omega}(r_{ij} - u_i^T v_j)^2 + \lambda(\|U\|_F^2 + \|V\|_F^2)$ **không bao giờ tăng**.

<details markdown="1">
<summary>Đáp án</summary>

Ở bước cập nhật $U$ (giữ cố định $V$), mỗi $u_i^{\text{new}}$ là cực tiểu toàn cục của hàm lồi theo riêng $u_i$, nên $J(U^{\text{new}}, V) \le J(U^{\text{old}}, V)$. Tương tự, ở bước cập nhật $V$ (giữ cố định $U^{\text{new}}$), $J(U^{\text{new}}, V^{\text{new}}) \le J(U^{\text{new}}, V)$. Vì $J \ge 0$ bị chặn dưới và giảm đơn điệu nên dãy giá trị $J$ chắc chắn hội tụ.

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** So sánh hai cách huấn luyện phân rã ma trận trên tập dữ liệu thưa khổng lồ: **ALS** và **SGD** (hạ gradient ngẫu nhiên trên từng ô $(i, j) \in \Omega$). Cách nào dễ chạy song song theo từng người dùng hơn, và cách nào nhẹ bộ nhớ hơn cho mỗi bước?

<details markdown="1">
<summary>Đáp án</summary>

- **ALS** cho phép tính độc lập mọi $u_i$ trên nhiều CPU/máy song song hoàn toàn khi $V$ cố định, và thường hội tụ sau ít vòng lặp lớn hơn, nhưng cần giải hệ $k \times k$ cho từng người dùng.
- **SGD** nhẹ hơn ở mỗi bước cập nhật (chỉ tốn $O(k)$ phép tính cho một ô $(i, j)$), dễ triển khai cho dữ liệu streaming, nhưng khó song song hóa khi nhiều ô chạm chung một hàng/cột và nhạy cảm với bước học $\eta$.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Trong thực tế, một số người dùng chấm điểm rất "khắt khe" (trung bình $2{,}5$) còn một số người khác rất "dễ tính" (trung bình $4{,}5$). Làm thế nào sửa công thức dự đoán $\hat r_{ij} = u_i^T v_j$ bằng cách thêm hệ số thiên lệch $\mu + b_i + c_j$ để phân rã ma trận tập trung vào *sở thích tương đối* thay vì mức chấm trung bình?

---

**Luyện tập thêm.** Các bài tập dưới đây rèn luyện kỹ năng suy luận ma trận hạng thấp, giải phương trình ALS và phân tích ảnh hưởng của hiệu chỉnh $\lambda$.

**Bài tập 1.** Trong ví dụ mở đầu, giả sử hai hàng An, Bình đã biết đầy đủ ($5, 4, 1, 2$ và $1, 2, 5, 4$) và ma trận có hạng $2$. Không dùng $U, V$, chỉ từ hai cột đầu của Dũng, hãy suy ra ô Dũng–Phim 3.

<details>
<summary>Đáp án</summary>

Hai hàng An, Bình độc lập nên mọi hàng khác là tổ hợp của chúng: Dũng $= a \cdot$ An $+ b \cdot$ Bình. Từ $5a + b = 4{,}2$ và $4a + 2b = 3{,}6$ được $a = 0{,}8$, $b = 0{,}2$. Ô cần tìm $= 0{,}8 \cdot 1 + 0{,}2 \cdot 5 = 1{,}8$; kiểm tra cột 4: $0{,}8 \cdot 2 + 0{,}2 \cdot 4 = 2{,}4$ đúng.

</details>

**Bài tập 2.** Phân rã $R = UV^T$ không duy nhất. Chứng minh rằng với mọi ma trận khả nghịch $A \in \mathbb{R}^{k \times k}$, cặp $(UA, VA^{-T})$ cho cùng $R$. Điều đó nói gì về việc "đặt tên" cho các nhân tố ẩn?

<details>
<summary>Đáp án</summary>

$(UA)(VA^{-T})^T = UAA^{-1}V^T = UV^T$. Các nhân tố chỉ được xác định đến một phép đổi cơ sở trong $\mathbb{R}^k$ (Bài 05-06), nên trục "hành động/tình cảm" không tự xuất hiện; ta chỉ có thể diễn giải chúng sau khi chọn một cơ sở thuận tiện (hiệu chỉnh $\lambda$ giảm bớt nhưng không loại hết sự tự do này).

</details>

**Bài tập 3.** Với $V$ của Ví dụ 1 và $\lambda = 1$, một người dùng chỉ chấm Phim 1 là $5$. Tính $u$ theo Định lý 1 và dự đoán điểm Phim 3. So với trường hợp $\lambda = 0$, vì sao cần $\lambda > 0$ ở đây?

<details>
<summary>Đáp án</summary>

$V_i = \begin{bmatrix} 5 & 1 \end{bmatrix}$, $V_i^TV_i + I = \begin{bmatrix} 26 & 5 \\ 5 & 2 \end{bmatrix}$, $V_i^Tr_i = (25, 5)$. Giải được $u = \tfrac{1}{27}(25, 5) \approx (0{,}926;\ 0{,}185)$. Dự đoán Phim 3: $(25 + 25)/27 \approx 1{,}85$. Với $\lambda = 0$, $V_i^TV_i$ hạng $1$ nên có vô số $u$ khớp đúng một điểm; $\lambda > 0$ phạt chuẩn của $u$ nên nghiệm duy nhất (và co về $0$ theo hướng thiếu thông tin).

</details>

**Bài tập 4 (lập trình).** Tải bộ dữ liệu MovieLens 100K, giữ lại 20% đánh giá làm tập kiểm tra. Điền ô thiếu trong tập huấn luyện bằng trung bình của từng phim, dùng `numpy.linalg.svd` lấy xấp xỉ hạng $k$ và đo RMSE trên tập kiểm tra với $k = 2, 5, 10, 20, 50$.

<details>
<summary>Đáp án</summary>

Gợi ý: `U, s, Vt = np.linalg.svd(R_filled, full_matrices=False)`; `Rk = U[:, :k] * s[:k] @ Vt[:k]`; RMSE $= \sqrt{\operatorname{mean}((R_k[i, j] - r_{ij})^2)}$ trên các ô kiểm tra. RMSE thường giảm rồi tăng lại khi $k$ lớn (quá khớp vào giá trị điền), với $k$ tốt nhất khoảng vài đến vài chục; ALS có hiệu chỉnh thường cho kết quả tốt hơn.

</details>

**Bài tập 5.** Cho ma trận người dùng $U = \begin{bmatrix} 2 & 1 \\ 0 & 3 \\ 1 & 2 \end{bmatrix}$ và ma trận sản phẩm $V = \begin{bmatrix} 1 & 0 \\ 2 & 1 \\ 0 & 2 \end{bmatrix}$. Tính ma trận dự đoán điểm đánh giá $\hat{R} = UV^T$.

<details markdown="1">
<summary>Đáp án</summary>

$$\hat{R} = \begin{bmatrix} 2 & 1 \\ 0 & 3 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 2 \end{bmatrix} = \begin{bmatrix} 2 & 5 & 2 \\ 0 & 3 & 6 \\ 1 & 4 & 4 \end{bmatrix}.$$

</details>

**Bài tập 6.** Một ma trận đánh giá cỡ $10\,000 \times 2\,000$ chỉ quan sát được $1\%$ số ô (tức $200\,000$ đánh giá). Nếu dùng phân rã hạng $k = 15$ dạng $\hat{R} = UV^T$, mô hình có tổng cộng bao nhiêu tham số và tỷ lệ số quan sát trên mỗi tham số là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

$U$ có $10\,000 \times 15 = 150\,000$ tham số và $V$ có $2\,000 \times 15 = 30\,000$ tham số, tổng cộng $180\,000$ tham số. Tỷ lệ số đánh giá quan sát trên mỗi tham số là $200\,000 / 180\,000 \approx 1{,}11$ (khá sát ngưỡng quá khớp, nên hiệu chỉnh $\lambda > 0$ rất cần thiết).

</details>

**Bài tập 7.** Giả sử người dùng $i$ chỉ đánh giá hai phim $1$ và $2$ với ma trận đặc trưng phim $V_i = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, điểm đánh giá $r_i = \begin{bmatrix} 4 \\ 3 \end{bmatrix}$ và hệ số hiệu chỉnh $\lambda = 1$. Giải phương trình ALS $(V_i^T V_i + \lambda I)u_i = V_i^T r_i$ để tìm $u_i$.

<details markdown="1">
<summary>Đáp án</summary>

$V_i^T V_i + I = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$, và $V_i^T r_i = \begin{bmatrix} 8 \\ 3 \end{bmatrix}$. Suy ra $u_i = \left(\frac{8}{5},\, \frac{3}{2}\right)^T = (1{,}6;\ 1{,}5)^T$.

</details>

**Bài tập 8.** So sánh nghiệm $u_i$ ở Bài tập 7 ($\lambda = 1$) với trường hợp không hiệu chỉnh ($\lambda = 0$). Tọa độ nào bị co về $0$ mạnh hơn, và vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Khi $\lambda = 0$, $(V_i^T V_i)u_i = V_i^T r_i$ cho $u_i = (2, 3)^T$. Với $\lambda = 1$:
- Tọa độ thứ nhất giảm từ $2$ xuống $1{,}6$ (giữ $80\% = \frac{4}{4+1}$).
- Tọa độ thứ hai giảm từ $3$ xuống $1{,}5$ (chỉ giữ $50\% = \frac{1}{1+1}$).
Tọa độ thứ hai bị co mạnh hơn vì dữ liệu dọc theo trục thứ hai yếu hơn ($1$ so với $4$ trong $V_i^T V_i$), nên hiệu chỉnh $\lambda$ kéo các hướng ít thông tin về $0$ mạnh hơn.

</details>

**Bài tập 9.** Giả sử một bộ phim mới $j$ vừa được thêm vào hệ thống và chưa có bất kỳ đánh giá nào (vấn đề *cold start*). Phương trình cập nhật ALS có hiệu chỉnh $(U_j^T U_j + \lambda I)v_j = U_j^T r_{\cdot j}$ cho kết quả $v_j$ bằng bao nhiêu khi $\lambda > 0$?

<details markdown="1">
<summary>Đáp án</summary>

Vì chưa có đánh giá nào, $U_j$ và $r_{\cdot j}$ rỗng nên $U_j^T U_j = 0$ và $U_j^T r_{\cdot j} = 0$. Phương trình trở thành $\lambda I v_j = 0 \implies v_j = 0$ (vector không), nên mọi dự đoán cho phim mới mặc định bằng $0$ (hoặc bằng trung bình toàn cục nếu mô hình có tách phần thiên lệch).

</details>

**Bài tập 10 (nâng cao).** Tính gradient theo $u_i$ của hàm mục tiêu có hiệu chỉnh
$$J(u_i) = \frac{1}{2}\|V_i u_i - r_i\|_2^2 + \frac{\lambda}{2}\|u_i\|_2^2,$$
cho $\nabla_{u_i} J = 0$ để chứng minh nghiệm tối ưu thoả $(V_i^T V_i + \lambda I)u_i = V_i^T r_i$, và giải thích vì sao ma trận hệ số luôn xác định dương với mọi $\lambda > 0$.

<details markdown="1">
<summary>Đáp án</summary>

Khai triển $J(u_i) = \frac{1}{2}(u_i^T V_i^T V_i u_i - 2 r_i^T V_i u_i + r_i^T r_i) + \frac{\lambda}{2}u_i^T u_i$. Lấy gradient theo $u_i$:
$$\nabla_{u_i} J = V_i^T V_i u_i - V_i^T r_i + \lambda u_i = (V_i^T V_i + \lambda I)u_i - V_i^T r_i = 0.$$
Với mọi $x \ne 0$ và $\lambda > 0$, ta có $x^T(V_i^T V_i + \lambda I)x = \|V_i x\|_2^2 + \lambda \|x\|_2^2 > 0$, nên ma trận hệ số luôn đối xứng xác định dương và phương trình luôn có nghiệm duy nhất.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ gợi ý giả thiết ma trận đánh giá gần hạng thấp: $\hat r_{ij} = u_i^Tv_j$, $\hat R = UV^T$.
- Hạng thấp cho phép điền ô thiếu: hàng mới là tổ hợp tuyến tính của các hàng cũ.
- Huấn luyện trên các ô đã biết; ALS xen kẽ các bài hồi quy ridge nhỏ $(V_i^TV_i + \lambda I)u_i = V_i^Tr_i$.
- Dữ liệu đầy đủ, $\lambda = 0$: nghiệm là SVD rút gọn (Eckart–Young).
</div>
