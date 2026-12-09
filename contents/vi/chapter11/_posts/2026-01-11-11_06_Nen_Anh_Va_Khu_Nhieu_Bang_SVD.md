---
layout: post
title: "Nén ảnh và khử nhiễu bằng SVD"
chapter: '11'
order: 6
lang: vi
categories:
- chapter11
lesson_type: optional
excerpt: "Nén một ảnh xám bằng k giá trị kỳ dị lớn nhất, đánh giá dung lượng và sai số theo k; cắt bỏ các giá trị kỳ dị nhỏ để khử nhiễu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- nén một ảnh xám bằng xấp xỉ hạng $k$ và tính tỷ lệ nén;
- đánh giá sai số tái tạo theo $k$ từ các giá trị kỳ dị;
- giải thích vì sao cắt bỏ các giá trị kỳ dị nhỏ giúp khử nhiễu, và chọn ngưỡng cắt.

</div>

Đây là bài **tùy chọn**, chủ yếu là thực hành lập trình trên kết quả của Bài 11-03.

## 1. Bài toán mở đầu

Một ảnh xám $512 \times 512$ là một ma trận $A$ gồm $262\,144$ con số (độ sáng từ $0$ đến $255$). Ảnh tự nhiên có cấu trúc: các vùng trơn, các cạnh, các mẫu lặp lại. Vì vậy giá trị kỳ dị của $A$ giảm rất nhanh, và xấp xỉ hạng thấp $A_k$ (Bài 11-03) với $k$ vài chục đã nhìn khá giống ảnh gốc. Hơn nữa, nếu ảnh bị nhiễm nhiễu ngẫu nhiên $\tilde A = A + E$, việc giữ lại chỉ $k$ giá trị kỳ dị lớn nhất còn giúp loại bỏ nhiễu.

**Câu hỏi:** Ta có thể nén một ảnh xám bao nhiêu mà vẫn giữ được chất lượng chấp nhận được, và tại sao việc cắt bỏ các giá trị kỳ dị nhỏ lại đồng thời giúp khử nhiễu?

## 2. Trực giác và Khám phá

**Nén ảnh bằng SVD:** Lưu $A_k = \sum_{i \le k}\sigma_iu_iv_i^T$ cần $k$ giá trị kỳ dị, $k$ vector $u_i \in \mathbb{R}^m$ và $k$ vector $v_i \in \mathbb{R}^n$:

$$
\text{tỷ lệ lưu trữ} = \frac{k(m + n + 1)}{mn}.
$$

Với $m = n = 512$, $k = 50$: $50 \cdot 1025 = 51\,250$ số, khoảng $19{,}6\%$ ảnh gốc. Nén chỉ có lợi khi $k(m + n + 1) < mn$, tức $k < 255{,}75$ ở đây.

**Khử nhiễu bằng cắt cụt:** Giả sử ta quan sát $\tilde A = A + E$, với $A$ là ảnh sạch (hạng thấp hoặc gần hạng thấp) và $E$ là nhiễu ngẫu nhiên độc lập, độ lệch chuẩn $s$ ở mỗi điểm ảnh. Hai sự thật cốt lõi:

- Nhiễu **không có cấu trúc**: năng lượng của $E$ trải đều trên mọi hướng, nên mọi giá trị kỳ dị của $E$ cùng cỡ nhau. Lý thuyết ma trận ngẫu nhiên cho biết giá trị kỳ dị lớn nhất của $E$ (cỡ $m \times n$) xấp xỉ $s(\sqrt m + \sqrt n)$.
- Tín hiệu **có cấu trúc**: năng lượng của $A$ tập trung ở vài giá trị kỳ dị lớn.

Vậy các giá trị kỳ dị của $\tilde A$ lớn hơn hẳn $s(\sqrt m + \sqrt n)$ chủ yếu là tín hiệu; các giá trị dưới ngưỡng đó chủ yếu là nhiễu. **Cắt cụt**, tức chỉ giữ $\tilde A_k$ với $\sigma_k$ trên ngưỡng, bỏ đi phần lớn nhiễu mà giữ lại phần lớn tín hiệu.

{% include interactive-frame.html path="interactives/chapter11/nen_anh.html" title="Minh hoạ: nén ảnh và khử nhiễu bằng SVD" description="Kéo k để giữ k giá trị kỳ dị lớn nhất, thêm nhiễu để thấy SVD khử nhiễu." height="600px" %}

### Video ngắn: Nén ảnh và khử nhiễu bằng cắt cụt SVD

{% include reel.html
   src="la-1106-svd-image-compression-denoising.mp4"
   caption="Tỷ lệ nén ảnh xám bằng hạng k, cơ chế tách tín hiệu có cấu trúc khỏi nhiễu trắng phẳng dưới ngưỡng s(√m + √n), tách nền video giám sát và chọn ngưỡng k tối ưu." %}

## 3. Định nghĩa và Kết quả chính

Theo định lý Eckart–Young (Bài 11-03), sai số tương đối khi nén ảnh bằng $A_k$ là:

$$
\frac{\lVert A - A_k \rVert_F}{\lVert A \rVert_F} = \sqrt{\frac{\sum_{i > k}\sigma_i^2}{\sum_i\sigma_i^2}}.
$$

<div class="textbook-theorem" markdown="1">
**Nhận xét (sai số sau cắt cụt).** Nếu $A$ có hạng $k$, thì $\lVert \tilde A_k - A \rVert_F \le 2\sqrt{2k}\,\lVert E \rVert_2$ (dùng Eckart–Young và bất đẳng thức tam giác). Trong khi đó $\lVert \tilde A - A \rVert_F = \lVert E \rVert_F$, cỡ $s\sqrt{mn}$. Với $k$ nhỏ, $\sqrt{k}\,\lVert E \rVert_2 \approx s\sqrt k(\sqrt m + \sqrt n)$ nhỏ hơn rất nhiều.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo.** $\tilde A_k - A$ có hạng $\le 2k$, nên $\lVert \tilde A_k - A \rVert_F \le \sqrt{2k}\,\lVert \tilde A_k - A \rVert_2$. Mà $\lVert \tilde A_k - A \rVert_2 \le \lVert \tilde A_k - \tilde A \rVert_2 + \lVert \tilde A - A \rVert_2 = \sigma_{k+1}(\tilde A) + \lVert E \rVert_2 \le 2\lVert E \rVert_2$, vì theo Eckart–Young $\sigma_{k+1}(\tilde A) \le \lVert \tilde A - A \rVert_2$ ($A$ có hạng $k$).
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (đọc phổ giá trị kỳ dị).** Giả sử một ảnh có $\sigma_i \approx 10^4 \cdot i^{-1}$ với $i = 1, \dots, 512$. Tổng $\sum\sigma_i^2 \approx 10^8 \cdot \sum i^{-2} \approx 10^8 \cdot 1{,}64$, còn phần bị bỏ khi $k = 50$ là $\sum_{i > 50}\sigma_i^2 \approx 10^8 \cdot 0{,}018$ (gần $\tfrac{1}{50}$). Sai số tương đối $\approx\sqrt{0{,}018/1{,}64} \approx 10\%$. Phổ giảm càng nhanh (ảnh càng trơn), sai số càng nhỏ với cùng $k$.
</div>

## 5. Ứng dụng

- **Nén ảnh và trọng số mạng nơ-ron.** Trong thực tế, JPEG nén tốt hơn SVD nhiều (dùng biến đổi cosin rời rạc trên từng khối $8 \times 8$ và mã hoá entropy). Tuy vậy, SVD vẫn là nền tảng của nén trong các bối cảnh ma trận lớn như trọng số mạng nơ-ron và dữ liệu khoa học.
- **Tách nền trong video giám sát.** Xếp mỗi khung hình của một camera cố định thành một cột của ma trận. Nền tĩnh gần như giống nhau ở mọi khung, nên phần nền là xấp xỉ hạng rất thấp (thường hạng $1$ đến $3$); phần dư $\tilde A - \tilde A_k$ chứa người và xe di chuyển.
- **Khử nhiễu ảnh hiển vi điện tử, MRI, dữ liệu phổ.** Các phương pháp như ngưỡng cứng tối ưu của Gavish và Donoho (2014) chọn ngưỡng cắt tự động từ kích thước ma trận và mức nhiễu ước lượng.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Một ảnh xám $800 \times 600$ được xấp xỉ bằng $A_{40}$. Tính tỷ lệ lưu trữ $\frac{k(m+n+1)}{mn}$ so với ảnh gốc.

<details markdown="1">
<summary>Đáp án</summary>

Số tham số lưu giữ là $40 \times (800 + 600 + 1) = 40 \times 1401 = 56\,040$. Ảnh gốc có $800 \times 600 = 480\,000$ điểm ảnh. Tỷ lệ lưu trữ là $56\,040 / 480\,000 \approx 11{,}68\%$.

</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao ảnh tự nhiên (phong cảnh, chân dung) nén được tốt bằng SVD, trong khi một bức ảnh toàn nhiễu trắng ngẫu nhiên (tivi mất sóng) lại hầu như không nén được bằng SVD?

<details markdown="1">
<summary>Đáp án</summary>

Ảnh tự nhiên có cấu trúc mạnh (vùng màu đều, cạnh sắc, kết cấu lặp), nên các cột và hàng tương quan cao và các giá trị kỳ dị giảm rất nhanh — chỉ cần vài chục $\sigma_i$ đầu tiên là giữ được $>95\%$ năng lượng. Ngược lại, nhiễu trắng có các phần tử độc lập nhau, năng lượng trải đều trên mọi hướng, nên mọi $\sigma_i$ đều xấp xỉ bằng nhau và không thể cắt bỏ mà không mất lượng lớn năng lượng.

</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh điều kiện để nén bằng $A_k$ có lợi về dung lượng lưu trữ là $k < \frac{mn}{m + n + 1}$. Với ảnh vuông $n \times n$, ngưỡng này xấp xỉ bao nhiêu phần trăm của $n$?

<details markdown="1">
<summary>Đáp án</summary>

Nén chỉ tiết kiệm bộ nhớ khi $k(m + n + 1) < mn \iff k < \frac{mn}{m + n + 1}$. Với ảnh vuông $m = n$, ngưỡng là $\frac{n^2}{2n + 1} \approx \frac{n}{2}$, tức phải giữ ít hơn $50\%$ số giá trị kỳ dị thì mới có lợi về dung lượng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. Khi khử nhiễu một ảnh $\tilde A = A + E$ bằng cách cắt cụt SVD ở hạng $k$, điều gì xảy ra nếu ta chọn $k$ **quá nhỏ** so với ngưỡng nhiễu $s(\sqrt{m} + \sqrt{n})$, và điều gì xảy ra nếu ta chọn $k$ **quá lớn**?

<details markdown="1">
<summary>Đáp án</summary>

Nếu chọn $k$ quá nhỏ, ta cắt nhầm cả các giá trị kỳ dị mang tín hiệu của $A$, làm ảnh tái tạo bị mờ nhòe và mất chi tiết cạnh sắc (underfitting / bias lớn). Nếu chọn $k$ quá lớn, ta giữ lại các giá trị kỳ dị nằm dưới ngưỡng $s(\sqrt{m} + \sqrt{n})$, đưa nhiễu ngẫu nhiên $E$ quay trở lại ảnh (overfitting / variance lớn).

</details>

### Bậc 5: Khám phá mở rộng

5. Trong bài toán tách nền video giám sát (xếp mỗi khung hình $m$ điểm ảnh thành một cột của ma trận $A$ cỡ $m \times T$), điều gì xảy ra nếu chiếc camera giám sát bị rung lắc nhẹ hoặc ánh sáng ngoài trời thay đổi chậm theo thời gian? Hạng của phần nền có còn bằng $1$ nữa không?

---

**Luyện tập thêm.**

**Bài tập 1.** Với ảnh $1200 \times 800$, $k$ lớn nhất là bao nhiêu để nén còn có lợi? Với $k = 100$, tỷ lệ lưu trữ là bao nhiêu?

<details>
<summary>Đáp án</summary>

$k(2001) < 960\,000$, tức $k \le 479$. Với $k = 100$: $200\,100/960\,000 \approx 20{,}8\%$.

</details>

**Bài tập 2.** Ảnh có các giá trị kỳ dị (đã làm tròn) $\sigma_1 = 100$, $\sigma_2 = 40$, $\sigma_3 = 20$, các giá trị còn lại có tổng bình phương $100$. Tính sai số tương đối của $A_1$, $A_2$, $A_3$.

<details>
<summary>Đáp án</summary>

$\sum\sigma_i^2 = 10\,000 + 1600 + 400 + 100 = 12\,100$, $\lVert A \rVert_F = 110$. $A_1$: $\sqrt{2100}/110 \approx 0{,}42$; $A_2$: $\sqrt{500}/110 \approx 0{,}20$; $A_3$: $\sqrt{100}/110 \approx 0{,}09$.

</details>

**Bài tập 3.** Một ma trận nhiễu $E$ cỡ $400 \times 400$ có các phần tử độc lập, độ lệch chuẩn $s = 2$. Ước lượng $\lVert E \rVert_F$ và $\lVert E \rVert_2$.

<details>
<summary>Đáp án</summary>

$\lVert E \rVert_F^2 \approx 160\,000 \cdot 4$, nên $\lVert E \rVert_F \approx 800$. $\lVert E \rVert_2 \approx 2(\sqrt{400} + \sqrt{400}) = 80$. Năng lượng nhiễu trải trên $400$ hướng, mỗi hướng chỉ khoảng $\sigma_i \le 80$.

</details>

**Bài tập 4 (lập trình).** Lấy một ảnh xám bất kỳ (hoặc dựng ảnh tổng hợp gồm vài hình chữ nhật và một gradient), cộng nhiễu Gauss, rồi so sánh sai số $\lVert \tilde A_k - A \rVert_F$ theo $k$. Giá trị $k$ tốt nhất có gần số giá trị kỳ dị của $\tilde A$ vượt ngưỡng $s(\sqrt m + \sqrt n)$ không?

<details>
<summary>Đáp án</summary>

Dùng `U, s_, Vt = np.linalg.svd(At, full_matrices=False)` và `Ak = (U[:, :k] * s_[:k]) @ Vt[:k]`. Sai số giảm khi $k$ tăng tới khoảng số giá trị kỳ dị vượt ngưỡng, rồi tăng trở lại vì bắt đầu đưa nhiễu vào. Với ảnh tổng hợp hạng thấp, $k$ tốt nhất thường trùng hoặc rất gần số giá trị vượt ngưỡng.

</details>

**Bài tập tổng hợp Chương 11 (10 bài)**

1. Tìm các giá trị kỳ dị của $A = \begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$.
2. Tìm phân rã SVD đầy đủ của $A = \begin{pmatrix} 3 & 4 \end{pmatrix}$.
3. Tính SVD rút gọn của ma trận hạng $1$: $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$.
4. Tìm xấp xỉ hạng $1$ tốt nhất (theo chuẩn Frobenius) của $A = \text{diag}(5, 2, 0.5)$ và tính sai số xấp xỉ.
5. Tính giả nghịch đảo Moore–Penrose $A^+$ của $A = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$.
6. Dùng SVD giải nghiệm chuẩn tối thiểu của hệ $x + 2y = 5$.
7. Chứng minh các giá trị kỳ dị khác $0$ của $A$ bằng căn bậc hai các trị riêng dương của $A^T A$.
8. Chứng minh $\lVert A\rVert_F^2 = \sum_i \sigma_i^2$.
9. Một ảnh cỡ $1000\times 1000$ được nén bằng SVD giữ lại $k = 50$ thành phần đầu. Tỷ lệ số tham số lưu giữ là bao nhiêu?
10. Giải thích mối liên hệ giữa ma trận hiệp phương sai $\tfrac{1}{n-1} X^T X$ trong PCA và các vector kỳ dị phải $V$ của ma trận dữ liệu đã quy tâm $X$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 11)</summary>

1. $\sigma_1 = 3, \sigma_2 = 2$.
2. $U = (1)$, $\Sigma = (5, 0)$, $V = \begin{pmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{pmatrix}$.
3. $\sigma_1 = 5$, $u_1 = \tfrac{1}{\sqrt{5}}(1, 2)^T$, $v_1 = \tfrac{1}{\sqrt{5}}(1, 2)^T$.
4. $\text{diag}(5, 0, 0)$; sai số Frobenius $\sqrt{2^2 + 0{,}5^2} = \sqrt{4{,}25}$.
5. $A^+ = \tfrac{1}{25}(3, 4)$.
6. $x = 1, y = 2$ (hình chiếu của gốc lên đường thẳng).
7. Từ $A^T A = V \Sigma^T \Sigma V^T$.
8. Do chuẩn Frobenius bất biến dưới phép nhân ma trận trực giao $U, V^T$.
9. $50(1000 + 1000 + 1) / 10^6 \approx 10\%$.
10. Các cột của $V$ chính là các vector riêng trực chuẩn của $X^T X$ (các trục chính PCA).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nén: lưu $A_k$ cần $k(m + n + 1)$ số; sai số tương đối $\sqrt{\sum_{i > k}\sigma_i^2/\sum\sigma_i^2}$.
- Ảnh tự nhiên có phổ giá trị kỳ dị giảm nhanh, nên $k$ nhỏ đã đủ.
- Nhiễu trải đều trên mọi hướng, giá trị kỳ dị lớn nhất cỡ $s(\sqrt m + \sqrt n)$; tín hiệu tập trung ở vài hướng.
- Khử nhiễu: giữ các giá trị kỳ dị vượt ngưỡng nhiễu, bỏ phần còn lại.
</div>
