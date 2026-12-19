---
layout: post
title: "Phân cụm k-means và Hình học tích vô hướng"
chapter: '14'
order: 6
lang: vi
categories:
- chapter14
lesson_type: optional
excerpt: "Phân cụm k-means xem các điểm dữ liệu là vector trong ℝᵈ, dùng khoảng cách Euclid và hình học tích vô hướng để cực tiểu hóa tổng bình phương khoảng cách trong cụm (WCSS)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- biểu diễn bài toán phân cụm bằng các vector dữ liệu trong $\mathbb{R}^d$ và khai triển khoảng cách Euclid bình phương qua tích vô hướng;
- phát biểu hàm mục tiêu tổng bình phương khoảng cách trong cụm (WCSS / inertia) và chứng minh trung bình cộng (tâm cụm) là điểm đại diện tối ưu;
- thực hiện thuật toán $k$-means bằng tay qua các vòng gán cụm và cập nhật tâm cụm, giải thích hội tụ đơn điệu, nhạy cảm với khởi tạo và phương pháp khuỷu tay chọn $k$;
- vận dụng $k$-means vào nén màu ảnh, phân nhóm khách hàng và kết hợp với PCA cho dữ liệu nhiều chiều.

</div>

## 1. Bài toán mở đầu

Một phòng khám lưu hồ sơ của nhiều bệnh nhân gồm các chỉ số như đường huyết, cholesterol, huyết áp và chỉ số khối cơ thể, nhưng **chưa có nhãn chẩn đoán** cho từng người. Khi vẽ dữ liệu lên đồ thị, các điểm không phân bố hỗn loạn mà có xu hướng tụ thành từng nhóm gần nhau. Nếu một bệnh nhân mới rơi vào nhóm có đặc trưng rủi ro cao, bác sĩ có thể ưu tiên tầm soát sớm hơn.

Tương tự trong dữ liệu khách hàng hay cảm biến, khi số chiều $d$ lớn (hàng chục hoặc hàng trăm đặc trưng), ta không thể nhìn bằng mắt thường để khoanh vùng các nhóm.

| Điểm | $x_1$ | $x_2$ |
|---|---|---|
| $v_1$ | $-2$ | $1$ |
| $v_2$ | $1$ | $1$ |
| $v_3$ | $1$ | $2$ |
| $v_4$ | $3$ | $2$ |

**Câu hỏi:** Làm thế nào tách một tập các vector dữ liệu chưa gắn nhãn thành $k$ cụm tự nhiên chỉ dựa trên hình học khoảng cách và tích vô hướng, và làm sao đánh giá xem một cách phân cụm có tốt hay không?

## 2. Trực giác và Khám phá

Khi coi mỗi mẫu dữ liệu là một vector $x_i \in \mathbb{R}^d$, khoảng cách giữa hai điểm $x$ và $y$ chính là độ dài của hiệu hai vector:

$$
\lVert x - y \rVert = \sqrt{(x - y)^T(x - y)}.
$$

Bài toán phân cụm $k$-means xoay quanh hai ý tưởng luân phiên rất tự nhiên:

1. **Khi đã biết $k$ tâm cụm $\mu_1, \dots, \mu_k$:** mỗi điểm dữ liệu $x_i$ nên thuộc về tâm cụm gần nó nhất. Về mặt hình học, điều này chia không gian $\mathbb{R}^d$ thành $k$ vùng (gọi là các *ô Voronoi*) ngăn cách bởi các siêu phẳng trung trực — mà phương trình của chúng chính là điều kiện tích vô hướng $(\mu_j - \mu_\ell)^T x = \text{hằng số}$.
2. **Khi đã biết các cụm $C_1, \dots, C_k$:** điểm đại diện tốt nhất cho cụm $C_j$ phải nằm ở "trung tâm" của cụm. Trung bình cộng các vector trong cụm — gọi là **tâm cụm** (*centroid*) — đóng vai trò như trọng tâm vật lý và chính là điểm làm cực tiểu tổng bình phương khoảng cách tới mọi điểm trong cụm.

Nếu lặp đi lặp lại hai bước này (gán cụm theo tâm, rồi cập nhật tâm theo cụm), các cụm sẽ ngày càng chặt chẽ hơn cho tới khi không còn điểm nào đổi cụm nữa. Tuy nhiên, kết quả cuối cùng có thể phụ thuộc vào vị trí $k$ tâm khởi tạo ban đầu, và việc chọn số cụm $k$ cần cân bằng giữa độ gọn của cụm và tính đơn giản của mô hình (khi $k$ tăng đến $n$, mỗi điểm thành một cụm riêng thì sai số bằng $0$ nhưng vô nghĩa).

{% include reel.html src="la-1406-kmeans-dot.mp4" caption="Hình học tích vô hướng của phân cụm k-means, chứng minh tâm cụm tối ưu, chạy tay 2 vòng lặp, WCSS và đồ thị khuỷu tay." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tâm cụm và hàm mục tiêu WCSS / Inertia).** Cho $n$ vector dữ liệu $x_1, \dots, x_n \in \mathbb{R}^d$ được chia thành $k$ cụm rời nhau $C_1, \dots, C_k$ (mỗi cụm khác rỗng). **Tâm cụm** (*centroid*) của cụm $C_j$ là vector trung bình

$$
\mu_j = \frac{1}{\lvert C_j \rvert} \sum_{x_i \in C_j} x_i.
$$

**Tổng bình phương khoảng cách trong cụm** (*within-cluster sum of squares*, viết tắt là **WCSS**, còn gọi là **inertia**) là hàm mục tiêu

$$
J(C_1, \dots, C_k; \mu_1, \dots, \mu_k) = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2.
$$
</div>

Lưu ý rằng một số tài liệu (chẳng hạn *Understanding Linear Algebra*) chuẩn hóa hàm mục tiêu bằng cách chia cho $n$, tức là xét $\frac{1}{n} J$, biểu thị **trung bình bình phương khoảng cách** từ mỗi điểm đến tâm cụm của nó. Vì $n$ là hằng số cố định của tập dữ liệu, cực tiểu hóa $J$ và cực tiểu hóa $\frac{1}{n} J$ là hoàn toàn tương đương.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Hình học tích vô hướng của phép gán cụm và tính tối ưu của tâm cụm).**
1. **Quy tắc gán cụm qua tích vô hướng:** Với các tâm $\mu_1, \dots, \mu_k$ cố định, việc chọn $j$ sao cho $\lVert x_i - \mu_j \rVert^2$ nhỏ nhất tương đương với việc chọn $j$ cực tiểu hóa $\lVert \mu_j \rVert^2 - 2\mu_j^T x_i$. Ranh giới giữa hai cụm $j$ và $\ell$ là siêu phẳng $(\mu_j - \mu_\ell)^T x = \tfrac{1}{2}(\lVert \mu_j \rVert^2 - \lVert \mu_\ell \rVert^2)$.
2. **Tính tối ưu duy nhất của tâm cụm:** Với một cụm $C_j$ cố định và tâm $\mu_j = \tfrac{1}{\lvert C_j \rvert} \sum_{x_i \in C_j} x_i$, mọi vector $c \in \mathbb{R}^d$ đều thoả mãn

$$
\sum_{x_i \in C_j} \lVert x_i - c \rVert^2 = \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2 + \lvert C_j \rvert \lVert \mu_j - c \rVert^2.
$$

Do đó, $c = \mu_j$ là vector **duy nhất** làm cực tiểu tổng bình phương khoảng cách đến các điểm trong $C_j$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**
1. Khai triển bình phương chuẩn theo tích vô hướng:

$$
\lVert x_i - \mu_j \rVert^2 = (x_i - \mu_j)^T(x_i - \mu_j) = \lVert x_i \rVert^2 - 2\mu_j^T x_i + \lVert \mu_j \rVert^2.
$$

Vì $\lVert x_i \rVert^2$ không phụ thuộc vào $j$, cực tiểu hóa theo $j$ chỉ còn phụ thuộc vào $\lVert \mu_j \rVert^2 - 2\mu_j^T x_i$. Cho $\lVert x - \mu_j \rVert^2 = \lVert x - \mu_\ell \rVert^2$ ta thu được $2(\mu_j - \mu_\ell)^T x = \lVert \mu_j \rVert^2 - \lVert \mu_\ell \rVert^2$, đúng là phương trình siêu phẳng vuông góc với $\mu_j - \mu_\ell$ đi qua trung điểm của $\mu_j$ và $\mu_\ell$.

2. Viết $x_i - c = (x_i - \mu_j) + (\mu_j - c)$ rồi khai triển tích vô hướng:

$$
\sum_{x_i \in C_j} \lVert x_i - c \rVert^2 = \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2 + 2(\mu_j - c)^T \sum_{x_i \in C_j} (x_i - \mu_j) + \sum_{x_i \in C_j} \lVert \mu_j - c \rVert^2.
$$

Theo định nghĩa tâm cụm, $\sum_{x_i \in C_j} (x_i - \mu_j) = \sum_{x_i \in C_j} x_i - \lvert C_j \rvert \mu_j = 0$, nên số hạng chéo triệt tiêu hoàn toàn. Ta được đẳng thức cần chứng minh; vế phải nhỏ nhất khi và chỉ khi $\lVert \mu_j - c \rVert^2 = 0$, tức $c = \mu_j$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Thuật toán $k$-means / Lloyd).** Cho tập dữ liệu $\{x_1, \dots, x_n\} \subset \mathbb{R}^d$ và số cụm $k \ge 1$:
- **Khởi tạo:** Chọn $k$ tâm ban đầu $c_1^{(0)}, \dots, c_k^{(0)}$ (thường lấy ngẫu nhiên $k$ điểm trong dữ liệu hoặc dùng khởi tạo $k$-means++).
- **Lặp cho $t = 1, 2, \dots$ cho đến khi các cụm không còn thay đổi:**
  1. **Bước gán cụm:** Với mỗi $i = 1, \dots, n$, gán $x_i$ vào cụm $C_j^{(t)}$ có tâm $c_j^{(t-1)}$ gần $x_i$ nhất (theo khoảng cách Euclid).
  2. **Bước cập nhật tâm cụm:** Với mỗi $j = 1, \dots, k$, đặt $c_j^{(t)} = \frac{1}{\lvert C_j^{(t)} \rvert} \sum_{x_i \in C_j^{(t)}} x_i$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính đơn điệu và dừng hữu hạn).** Qua mỗi bước gán cụm và mỗi bước cập nhật tâm cụm, hàm mục tiêu $J$ **không bao giờ tăng**. Vì chỉ có hữu hạn cách phân hoạch $n$ điểm vào $k$ cụm, thuật toán $k$-means luôn dừng sau hữu hạn bước.
</div>

Tuy nhiên, bài toán tìm phân hoạch đạt $J$ nhỏ nhất toàn cục là NP-khó; $k$-means chỉ đảm bảo hội tụ tới một **cực tiểu địa phương** phụ thuộc vào khởi tạo. Do đó trong thực tế người ta thường chạy thuật toán nhiều lần với các khởi tạo khác nhau (hoặc dùng $k$-means++) rồi giữ lại phân cụm có $J$ nhỏ nhất. Để chọn $k$, ta vẽ **đồ thị khuỷu tay** (*elbow plot*) biểu diễn $J_{\min}(k)$ theo $k$: tại giá trị $k$ mà đường cong gập góc ("khuỷu tay"), việc tăng thêm $k$ không còn làm giảm $J$ đáng kể nữa.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tay 2 vòng lặp $k$-means).** Xét $4$ điểm trong $\mathbb{R}^2$ từ bảng mở đầu:

$$
v_1 = \begin{bmatrix} -2 \\ 1 \end{bmatrix}, \quad v_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \quad v_3 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad v_4 = \begin{bmatrix} 3 \\ 2 \end{bmatrix},
$$

với $k = 2$ và hai tâm khởi tạo $c_1^{(0)} = v_2 = (1, 1)^T$, $c_2^{(0)} = v_3 = (1, 2)^T$.

- **Vòng lặp 1 — Bước gán cụm:** Tính bình phương khoảng cách tới $c_1^{(0)}$ và $c_2^{(0)}$:
  - $v_1$: $\lVert v_1 - c_1^{(0)} \rVert^2 = (-3)^2 + 0^2 = 9$, $\lVert v_1 - c_2^{(0)} \rVert^2 = (-3)^2 + (-1)^2 = 10 \implies v_1 \in C_1^{(1)}$.
  - $v_2$: $\lVert v_2 - c_1^{(0)} \rVert^2 = 0 < 1 \implies v_2 \in C_1^{(1)}$.
  - $v_3$: $\lVert v_3 - c_2^{(0)} \rVert^2 = 0 < 1 \implies v_3 \in C_2^{(1)}$.
  - $v_4$: $\lVert v_4 - c_1^{(0)} \rVert^2 = 2^2 + 1^2 = 5$, $\lVert v_4 - c_2^{(0)} \rVert^2 = 2^2 + 0^2 = 4 \implies v_4 \in C_2^{(1)}$.
  Vậy $C_1^{(1)} = \{v_1, v_2\}$ và $C_2^{(1)} = \{v_3, v_4\}$.

- **Vòng lặp 1 — Bước cập nhật tâm cụm:**

$$
c_1^{(1)} = \frac{1}{2}(v_1 + v_2) = \begin{bmatrix} -1/2 \\ 1 \end{bmatrix}, \qquad c_2^{(1)} = \frac{1}{2}(v_3 + v_4) = \begin{bmatrix} 2 \\ 2 \end{bmatrix}.
$$

- **Vòng lặp 2 — Bước gán cụm:** Tính lại bình phương khoảng cách tới $c_1^{(1)}$ và $c_2^{(1)}$:
  - $v_1$: $\lVert v_1 - c_1^{(1)} \rVert^2 = (-3/2)^2 + 0^2 = 2{,}25 < 17 = \lVert v_1 - c_2^{(1)} \rVert^2 \implies v_1 \in C_1^{(2)}$.
  - $v_2$: $\lVert v_2 - c_1^{(1)} \rVert^2 = (3/2)^2 + 0^2 = 2{,}25$, còn $\lVert v_2 - c_2^{(1)} \rVert^2 = (-1)^2 + (-1)^2 = 2 \implies v_2 \in C_2^{(2)}$ ($v_2$ chuyển sang cụm $2$).
  - $v_3$: $\lVert v_3 - c_1^{(1)} \rVert^2 = 3{,}25 > 1 = \lVert v_3 - c_2^{(1)} \rVert^2 \implies v_3 \in C_2^{(2)}$.
  - $v_4$: $\lVert v_4 - c_1^{(1)} \rVert^2 = 13{,}25 > 1 = \lVert v_4 - c_2^{(1)} \rVert^2 \implies v_4 \in C_2^{(2)}$.
  Vậy $C_1^{(2)} = \{v_1\}$ và $C_2^{(2)} = \{v_2, v_3, v_4\}$.

- **Vòng lặp 2 — Bước cập nhật tâm cụm:**

$$
c_1^{(2)} = v_1 = \begin{bmatrix} -2 \\ 1 \end{bmatrix}, \qquad c_2^{(2)} = \frac{1}{3}(v_2 + v_3 + v_4) = \begin{bmatrix} 5/3 \\ 5/3 \end{bmatrix}.
$$

Kiểm tra nhanh ở vòng 3: $\lVert v_2 - c_2^{(2)} \rVert^2 = \tfrac{8}{9} < 9 = \lVert v_2 - c_1^{(2)} \rVert^2$, và $v_3, v_4$ cũng gần $c_2^{(2)}$ hơn nhiều, nên các cụm không đổi nữa — thuật toán hội tụ!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (So sánh hai phân cụm bằng hàm mục tiêu).** Với phân cụm vừa tìm được $C_1 = \{v_1\}, C_2 = \{v_2, v_3, v_4\}$ có tâm $(-2, 1)^T$ và $(5/3, 5/3)^T$:

$$
J = 0 + \left(\frac{4}{9} + \frac{4}{9}\right) + \left(\frac{4}{9} + \frac{1}{9}\right) + \left(\frac{16}{9} + \frac{1}{9}\right) = \frac{30}{9} = \frac{10}{3} \approx 3{,}33, \qquad \frac{J}{4} = \frac{5}{6} \approx 0{,}83.
$$

Nếu ta khởi tạo khác đi với $c_1^{(0)} = v_3$ và $c_2^{(0)} = v_4$, thuật toán hội tụ về phân cụm $C_1' = \{v_1, v_2, v_3\}$ (tâm $(0, 4/3)^T$) và $C_2' = \{v_4\}$ (tâm $(3, 2)^T$), có hàm mục tiêu:

$$
J' = \left(4 + \frac{1}{9}\right) + \left(1 + \frac{1}{9}\right) + \left(1 + \frac{4}{9}\right) + 0 = \frac{60}{9} = \frac{20}{3} \approx 6{,}67, \qquad \frac{J'}{4} = \frac{5}{3} \approx 1{,}67.
$$

Vì $J < J'$, phân cụm thứ nhất gom nhóm ba điểm $(1,1), (1,2), (3,2)$ và tách riêng điểm xa $(-2,1)$ là phân cụm chặt chẽ hơn.
</div>

## 5. Ứng dụng

- **Nén màu ảnh (Color Quantization):** Mỗi điểm ảnh (pixel) của một bức ảnh màu là một vector trong $\mathbb{R}^3$ gồm $3$ kênh $(R, G, B)$. Một ảnh có thể chứa hàng triệu màu khác nhau. Khi chạy $k$-means trên tập các vector điểm ảnh (chẳng hạn với $k = 16$ hoặc $k = 32$) và thay mỗi điểm ảnh bằng tâm cụm gần nhất của nó, ta nén bảng màu xuống chỉ còn $k$ màu đại diện mà mắt thường vẫn nhận diện rõ nội dung bức ảnh.
- **Phân nhóm khách hàng (Customer Segmentation):** Mỗi khách hàng được biểu diễn bởi vector đặc trưng như tần suất mua hàng, giá trị đơn trung bình và số ngày kể từ lần mua gần nhất (RFM). Phân cụm $k$-means giúp tự động tách khách hàng thành các nhóm hành vi (khách trung thành, khách mới, khách có nguy cơ rời bỏ) để thiết kế chiến dịch phù hợp.
- **Kết hợp với PCA cho dữ liệu nhiều chiều:** Khi số chiều $d$ rất lớn (như vector từ vựng hay ảnh thô), việc tính khoảng cách trong $\mathbb{R}^d$ vừa tốn thời gian vừa dễ nhiễu. Người ta thường dùng **PCA** (Chương 13) chiếu dữ liệu xuống $r \ll d$ thành phần chính trước rồi mới chạy $k$-means. Vì phép chiếu trực giao giữ phần lớn phương sai và loại bỏ nhiễu ở các chiều nhỏ, $k$-means chạy nhanh hơn và cho cụm ổn định hơn.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho cụm gồm ba vector $u_1 = (2, 0, 1)^T$, $u_2 = (4, 3, -1)^T$, $u_3 = (0, 3, 3)^T$. Tính tâm cụm $\mu$ và tổng bình phương khoảng cách $\sum_{i=1}^3 \lVert u_i - \mu \rVert^2$.

<details markdown="1">
<summary>Đáp án</summary>

Tâm cụm: $\mu = \frac{1}{3}(u_1 + u_2 + u_3) = (2, 2, 1)^T$.
Bình phương khoảng cách đến $\mu$:
- $\lVert u_1 - \mu \rVert^2 = 0^2 + (-2)^2 + 0^2 = 4$.
- $\lVert u_2 - \mu \rVert^2 = 2^2 + 1^2 + (-2)^2 = 9$.
- $\lVert u_3 - \mu \rVert^2 = (-2)^2 + 1^2 + 2^2 = 9$.
Tổng: $4 + 9 + 9 = 22$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Tại sao khi tăng số cụm $k$ từ $1$ đến $n$ (số điểm dữ liệu), hàm mục tiêu $J_{\min}(k)$ luôn giảm đơn điệu và đạt $0$ tại $k = n$? Vì sao ta không chọn $k = n$?

<details markdown="1">
<summary>Đáp án</summary>

Khi thêm một tâm cụm mới, ta luôn có thể tách một điểm ra làm cụm riêng (giảm đóng góp của điểm đó về $0$) mà giữ nguyên các cụm khác, nên $J_{\min}(k+1) \le J_{\min}(k)$. Tại $k = n$, mỗi điểm là tâm của chính nó nên $J_{\min}(n) = 0$. Tuy nhiên $k = n$ không còn tóm tắt hay gom nhóm cấu trúc dữ liệu, làm mất hoàn toàn mục đích phân cụm.

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng tổng bình phương khoảng cách tới tâm cụm $\mu_j$ có thể viết lại qua trung bình của mọi bình phương khoảng cách đôi một trong cụm:

$$
\sum_{x \in C_j} \lVert x - \mu_j \rVert^2 = \frac{1}{2\lvert C_j \rvert} \sum_{x \in C_j} \sum_{y \in C_j} \lVert x - y \rVert^2.
$$

<details markdown="1">
<summary>Đáp án</summary>

Đặt $m = \lvert C_j \rvert$. Khai triển vế phải:

$$
\sum_{x \in C_j} \sum_{y \in C_j} (\lVert x \rVert^2 - 2x^T y + \lVert y \rVert^2) = 2m \sum_{x \in C_j} \lVert x \rVert^2 - 2 \left(\sum_{x \in C_j} x\right)^T \left(\sum_{y \in C_j} y\right) = 2m \sum_{x \in C_j} \lVert x \rVert^2 - 2m^2 \lVert \mu_j \rVert^2.
$$

Chia cho $2m$ thu được $\sum_{x \in C_j} \lVert x \rVert^2 - m \lVert \mu_j \rVert^2 = \sum_{x \in C_j} \lVert x - \mu_j \rVert^2$ (vì $\sum (x - \mu_j)^T \mu_j = 0$).

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** Giả sử dữ liệu khách hàng có hai đặc trưng: tuổi (từ $18$ đến $70$) và thu nhập năm tính bằng đồng (từ $10^8$ đến $10^9$). Điều gì xảy ra nếu chạy $k$-means trực tiếp bằng khoảng cách Euclid mà không chuẩn hóa (standardize) các đặc trưng trước?

<details markdown="1">
<summary>Đáp án</summary>

Chênh lệch theo trục thu nhập cỡ $10^8$ áp đảo hoàn toàn chênh lệch tuổi (cỡ $10^1$), khiến $\lVert x - \mu \rVert^2$ gần như chỉ đo khoảng cách theo thu nhập và bỏ qua thông tin tuổi. Do đó, trước khi chạy $k$-means trên các đặc trưng khác đơn vị đo, ta cần chuẩn hóa (ví dụ đưa mỗi cột về trung bình $0$ và độ lệch chuẩn $1$).

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Nếu mọi điểm dữ liệu được chuẩn hóa về độ dài $1$ ($\lVert x_i \rVert = 1$) và mỗi tâm cụm sau khi cập nhật cũng được chuẩn hóa về độ dài $1$, thuật toán **spherical $k$-means** ra đời. Dựa trên công thức $\lVert \hat{x} - \hat{\mu} \rVert^2 = 2 - 2\hat{x}^T \hat{\mu}$, hãy phân tích bước gán cụm và bước cập nhật tâm của thuật toán này tương ứng với việc cực đại hóa đại lượng nào, và nó phù hợp với loại dữ liệu nào (ví dụ văn bản hay embedding)?

---

**Luyện tập thêm.** Các bài tập sau giúp rèn luyện tính tay $k$-means, phân tích ranh giới Voronoi và cài đặt bằng NumPy.

**Bài tập 1.** Thực hiện $1$ vòng lặp $k$-means (gán cụm và cập nhật tâm) cho $4$ điểm $x_1 = (0, 0)^T$, $x_2 = (0, 2)^T$, $x_3 = (4, 0)^T$, $x_4 = (4, 2)^T$ với $k = 2$ và tâm khởi tạo $c_1^{(0)} = (0, 1)^T$, $c_2^{(0)} = (3, 1)^T$. Thuật toán đã hội tụ chưa?

<details markdown="1">
<summary>Đáp án</summary>

- Gán cụm: $x_1, x_2$ gần $c_1^{(0)}$ hơn (bình phương khoảng cách $1 < 10$), còn $x_3, x_4$ gần $c_2^{(0)}$ hơn ($2 < 17$). Vậy $C_1 = \{x_1, x_2\}$, $C_2 = \{x_3, x_4\}$.
- Cập nhật tâm: $c_1^{(1)} = (0, 1)^T$, $c_2^{(1)} = (4, 1)^T$.
- Kiểm tra vòng tiếp theo: các cụm vẫn giữ nguyên $C_1 = \{x_1, x_2\}$ và $C_2 = \{x_3, x_4\}$, nên thuật toán đã hội tụ với $J = 1 + 1 + 1 + 1 = 4$.

</details>

**Bài tập 2.** Tìm phương trình siêu phẳng (đường thẳng trong $\mathbb{R}^2$) phân chia ranh giới Voronoi giữa hai tâm cụm $\mu_1 = (1, 3)^T$ và $\mu_2 = (5, 1)^T$.

<details markdown="1">
<summary>Đáp án</summary>

Dùng Định lý 1: $(\mu_1 - \mu_2)^T x = \frac{1}{2}(\lVert \mu_1 \rVert^2 - \lVert \mu_2 \rVert^2)$.
Ta có $\mu_1 - \mu_2 = (-4, 2)^T$, $\lVert \mu_1 \rVert^2 = 10$, $\lVert \mu_2 \rVert^2 = 26$, nên $-4x_1 + 2x_2 = \frac{1}{2}(10 - 26) = -8$, hay $2x_1 - x_2 = 4$.

</details>

**Bài tập 3.** Cho $4$ điểm ở Ví dụ 1, tính hàm mục tiêu $J$ nếu gộp cả $4$ điểm vào một cụm duy nhất ($k = 1$). So sánh với $J(2) = 10/3$ và $J(4) = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Khi $k = 1$, tâm cụm là $\mu = \frac{1}{4}(v_1 + v_2 + v_3 + v_4) = (3/4, 3/2)^T$.
Bình phương khoảng cách tới $\mu$:
- $\lVert v_1 - \mu \rVert^2 = (-11/4)^2 + (-1/2)^2 = 121/16 + 4/16 = 125/16$.
- $\lVert v_2 - \mu \rVert^2 = (1/4)^2 + (-1/2)^2 = 5/16$.
- $\lVert v_3 - \mu \rVert^2 = (1/4)^2 + (1/2)^2 = 5/16$.
- $\lVert v_4 - \mu \rVert^2 = (9/4)^2 + (1/2)^2 = 85/16$.
Tổng $J(1) = \frac{220}{16} = 13{,}75$. Ta thấy $J(1) = 13{,}75$ giảm mạnh xuống $J(2) = 3{,}33$ rồi xuống $J(4) = 0$.

</details>

**Bài tập 4 (lập trình).** Viết một đoạn mã NumPy ngắn tính ma trận bình phương khoảng cách cỡ $n \times k$ giữa ma trận dữ liệu $X \in \mathbb{R}^{n \times d}$ và ma trận tâm cụm $M \in \mathbb{R}^{k \times d}$ bằng khai triển tích vô hướng (không dùng vòng lặp), sau đó gán nhãn cụm cho mỗi mẫu.

<details markdown="1">
<summary>Đáp án</summary>

Dùng $\lVert x_i - \mu_j \rVert^2 = \lVert x_i \rVert^2 + \lVert \mu_j \rVert^2 - 2x_i^T\mu_j$:
```python
x_sq = np.sum(X ** 2, axis=1, keepdims=True)   # (n, 1)
m_sq = np.sum(M ** 2, axis=1, keepdims=True).T # (1, k)
dist_sq = x_sq + m_sq - 2 * (X @ M.T)          # (n, k)
labels = np.argmin(dist_sq, axis=1)            # (n,)
```

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khoảng cách bình phương trong $k$-means khai triển trực tiếp qua tích vô hướng: $\lVert x - \mu \rVert^2 = \lVert x \rVert^2 - 2\mu^T x + \lVert \mu \rVert^2$, chia không gian thành các ô Voronoi ngăn cách bởi siêu phẳng trung trực.
- Tâm cụm (trung bình cộng $\mu_j = \frac{1}{\lvert C_j \rvert}\sum_{x_i \in C_j} x_i$) là điểm đại diện duy nhất cực tiểu hóa tổng bình phương khoảng cách trong cụm (WCSS / inertia).
- Thuật toán $k$-means lặp luân phiên **gán cụm** và **cập nhật tâm cụm**; hàm mục tiêu giảm đơn điệu và dừng sau hữu hạn bước, nhưng kết quả phụ thuộc khởi tạo nên cần chạy nhiều lần (hoặc dùng $k$-means++) và chọn $k$ theo phương pháp khuỷu tay.
</div>
