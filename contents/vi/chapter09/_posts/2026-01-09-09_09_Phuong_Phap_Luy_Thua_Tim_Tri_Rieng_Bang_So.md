---
layout: post
title: "Tìm trị riêng bằng số: Phương pháp lũy thừa"
chapter: '09'
order: 9
lang: vi
categories:
- chapter09
lesson_type: optional
excerpt: "Xấp xỉ trị riêng và vector riêng của ma trận lớn bằng phép nhân lặp: phương pháp lũy thừa, lũy thừa nghịch đảo, dịch chuyển và thương Rayleigh."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao việc giải $\det(A - \lambda I) = 0$ bất khả thi về mặt tính toán và số học đối với ma trận lớn;
- thực hiện phương pháp lũy thừa (Power Method) để tìm trị riêng trội và vector riêng tương ứng, đồng thời nêu điều kiện hội tụ;
- dùng thương Rayleigh để tăng độ chính xác khi ước lượng trị riêng từ vector riêng xấp xỉ;
- áp dụng phương pháp lũy thừa nghịch đảo (Inverse Power Method) và phương pháp lũy thừa nghịch đảo dịch chuyển (Shifted Inverse Power Method) để tìm trị riêng nhỏ nhất hoặc gần một giá trị $\sigma$ cho trước.

</div>

Đây là bài **tùy chọn**: các chương sau không dùng trực tiếp, nhưng đây là cầu nối thiết yếu giữa đại số tuyến tính lý thuyết và tính toán khoa học trên ma trận kích thước lớn.

## 1. Bài toán mở đầu

Trong Bài 09-02, ta tìm trị riêng của ma trận vuông $A$ bằng cách giải phương trình đa thức đặc trưng $\det(A - \lambda I) = 0$, rồi tìm không gian nghiệm $\operatorname{nul}(A - \lambda I)$ để lấy vector riêng. Với ma trận $2 \times 2$ hay $3 \times 3$, cách này rất gọn; nhưng hãy hình dung ma trận $A$ cỡ $10\,000 \times 10\,000$ (chẳng hạn ma trận độ cứng trong phân tích kết cấu cầu, hoặc ma trận liên kết web trong thuật toán xếp hạng tìm kiếm). Việc khai triển định thức bậc $10\,000$ và tìm nghiệm đa thức bậc $10\,000$ vừa tốn chi phí khổng lồ, vừa mất ổn định số học nghiêm trọng (sai số làm tròn nhỏ ở hệ số làm lệch mạnh nghiệm đa thức, và khử Gauss trên ma trận suy biến $A - \lambda I$ dễ thất bại khi $\lambda$ chỉ là số gần đúng).

Thay vì giải phương trình đa thức, ta thử một ý tưởng hoàn toàn khác trên ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ với vector xuất phát $\vec{x}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, tính lặp $\vec{x}_{k+1} = A\vec{x}_k$:

$$
\vec{x}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \quad \vec{x}_2 = \begin{bmatrix} 5 \\ 4 \end{bmatrix}, \quad \vec{x}_3 = \begin{bmatrix} 14 \\ 13 \end{bmatrix}, \quad \vec{x}_4 = \begin{bmatrix} 41 \\ 40 \end{bmatrix}.
$$

Quan sát tỷ số hai tọa độ của $\vec{x}_k$: $\frac{2}{1}, \frac{5}{4}, \frac{14}{13}, \frac{41}{40}$ — chúng tiến rất nhanh về $1$, tức hướng của $\vec{x}_k$ đang hội tụ về vector riêng $\vec{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ ứng với trị riêng $\lambda_1 = 3$!

**Câu hỏi:** Tại sao phép nhân lặp $A^k\vec{x}_0$ lại tự động "lọc" ra đúng vector riêng ứng với trị riêng lớn nhất, và làm thế nào để ta khống chế độ dài vector khỏi tràn số cũng như tìm được *tất cả* các trị riêng khác chứ không chỉ trị riêng lớn nhất?

## 2. Trực giác và Khám phá

### Vì sao lũy thừa $A^k$ làm nổi bật trị riêng trội?

Giả sử ma trận $A$ cỡ $n \times n$ có cơ sở gồm $n$ vector riêng $\vec{v}_1, \vec{v}_2, \dots, \vec{v}_n$ tương ứng với các trị riêng sắp theo giá trị tuyệt đối giảm dần:

$$
\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert.
$$

Ta gọi $\lambda_1$ là **trị riêng trội** (dominant eigenvalue). Khai triển vector xuất phát $\vec{x}_0$ theo cơ sở vector riêng:

$$
\vec{x}_0 = c_1\vec{v}_1 + c_2\vec{v}_2 + \dots + c_n\vec{v}_n.
$$

Khi nhân $A$ liên tiếp $k$ lần, mỗi thành phần $\vec{v}_i$ chỉ bị nhân thêm $\lambda_i^k$:

$$
\vec{x}_k = A^k\vec{x}_0 = c_1\lambda_1^k\vec{v}_1 + c_2\lambda_2^k\vec{v}_2 + \dots + c_n\lambda_n^k\vec{v}_n = \lambda_1^k \left[ c_1\vec{v}_1 + c_2\left(\frac{\lambda_2}{\lambda_1}\right)^k\vec{v}_2 + \dots + c_n\left(\frac{\lambda_n}{\lambda_1}\right)^k\vec{v}_n \right].
$$

Vì $\lvert \lambda_1 \rvert > \lvert \lambda_i \rvert$ với mọi $i \ge 2$, nên $\lvert \lambda_i / \lambda_1 \rvert < 1$ và $\left(\lambda_i / \lambda_1\right)^k \to 0$ khi $k \to \infty$. Miễn là thành phần ban đầu $c_1 \neq 0$, mọi thành phần dọc theo $\vec{v}_2, \dots, \vec{v}_n$ đều bị dập tắt theo cấp số nhân, chỉ còn lại hướng của $\vec{v}_1$.

### Chuẩn hóa để tránh tràn số và đọc ra trị riêng

Trong thực tế máy tính, $\lambda_1^k$ sẽ nhanh chóng gây tràn số (overflow nếu $\lvert \lambda_1 \rvert > 1$) hoặc triệt tiêu về $0$ (underflow nếu $\lvert \lambda_1 \rvert < 1$). Do đó ở mỗi bước, ta chia vector cho một hằng số chuẩn hóa. Một cách rất tiện khi tính tay (chuẩn $\ell_\infty$) là lấy $m_k$ là **tọa độ có giá trị tuyệt đối lớn nhất** của $\vec{y}_k = A\overline{\vec{x}}_{k-1}$, rồi đặt:

$$
\overline{\vec{x}}_k = \frac{1}{m_k}\vec{y}_k.
$$

Khi $\overline{\vec{x}}_{k-1}$ đã tiến gần đến vector riêng chuẩn hóa $\overline{\vec{v}}_1$ (có thành phần lớn nhất bằng $1$), thì $A\overline{\vec{x}}_{k-1} \approx \lambda_1 \overline{\vec{v}}_1$, nên thành phần lớn nhất $m_k$ của $A\overline{\vec{x}}_{k-1}$ chính là xấp xỉ của $\lambda_1$!

Ngoài ra, nếu ta muốn ước lượng trị riêng chính xác hơn từ một vector xấp xỉ $\vec{x}_k$, ta dùng **thương Rayleigh** (Rayleigh quotient):

$$
R(\vec{x}) = \frac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}.
$$

Nếu $\vec{x}$ là vector riêng đúng ($A\vec{x} = \lambda\vec{x}$), thì $R(\vec{x}) = \frac{\lambda \vec{x}^T\vec{x}}{\vec{x}^T\vec{x}} = \lambda$. Đặc biệt với ma trận đối xứng, khi $\vec{x}_k$ có sai số bậc $\varepsilon$, thương Rayleigh $R(\vec{x}_k)$ cho sai số bậc $\varepsilon^2$ — chính xác hơn gấp bội so với $m_k$.

### Từ trị riêng trội sang trị riêng nhỏ nhất và trị riêng bất kỳ

Làm sao tìm các trị riêng còn lại mà không giải đa thức đặc trưng? Dựa vào hai tính chất sơ cấp của ma trận (Bài 09-01):

1. **Nghịch đảo ($A^{-1}$):** Nếu $A$ khả nghịch và $A\vec{v} = \lambda\vec{v}$ ($\lambda \neq 0$), thì $A^{-1}\vec{v} = \frac{1}{\lambda}\vec{v}$. Trị riêng có $\lvert \lambda \rvert$ *nhỏ nhất* của $A$ (gần $0$ nhất) chính là trị riêng có $\left\lvert \frac{1}{\lambda} \right\rvert$ *lớn nhất* (trị riêng trội) của $A^{-1}$!
2. **Dịch chuyển ($A - \sigma I$):** Với hằng số dịch chuyển (shift) $\sigma \in \mathbb{R}$, nếu $A\vec{v} = \lambda\vec{v}$ thì $(A - \sigma I)\vec{v} = (\lambda - \sigma)\vec{v}$. Do đó $(A - \sigma I)^{-1}\vec{v} = \frac{1}{\lambda - \sigma}\vec{v}$. Trị riêng $\lambda$ của $A$ *gần $\sigma$ nhất* chính là trị riêng ứng với trị riêng trội $\frac{1}{\lambda - \sigma}$ của $(A - \sigma I)^{-1}$!

{% include reel.html src="la-0909-power-method.mp4" caption="Phương pháp lũy thừa, chuẩn hóa tránh tràn số, thương Rayleigh, lũy thừa nghịch đảo dịch chuyển và mẹo phân tích LU." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Phương pháp lũy thừa — Power Method).** Cho ma trận vuông $A \in \mathbb{R}^{n \times n}$ và vector khởi tạo $\overline{\vec{x}}_0 \neq \vec{0}$. Ở mỗi bước $k = 1, 2, \dots$:

1. Tính $\vec{y}_k = A\overline{\vec{x}}_{k-1}$.
2. Chọn $m_k$ là thành phần của $\vec{y}_k$ có giá trị tuyệt đối lớn nhất (hoặc dùng chuẩn Euclid $\lVert \vec{y}_k \rVert_2$).
3. Chuẩn hóa $\overline{\vec{x}}_k = \dfrac{1}{m_k}\vec{y}_k$.

Khi hội tụ, $\overline{\vec{x}}_k \to \overline{\vec{v}}_1$ (vector riêng trội) và $m_k \to \lambda_1$ (hoặc dùng thương Rayleigh $R(\overline{\vec{x}}_k) \to \lambda_1$).

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Điều kiện và tốc độ hội tụ).** Giả sử $A \in \mathbb{R}^{n \times n}$ chéo hóa được với các trị riêng thỏa mãn $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$. Nếu vector khởi tạo $\vec{x}_0 = \sum_{i=1}^n c_i\vec{v}_i$ có $c_1 \neq 0$, thì dãy $\overline{\vec{x}}_k$ hội tụ về phương của $\vec{v}_1$ với tốc độ hình học tỷ lệ theo $\left\lvert \dfrac{\lambda_2}{\lambda_1} \right\rvert^k$.

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (Thương Rayleigh).** Với vector $\vec{x} \neq \vec{0}$, *thương Rayleigh* của $A$ tại $\vec{x}$ là

$$
R(\vec{x}) = \frac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}.
$$

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 3 (Phương pháp lũy thừa nghịch đảo và dịch chuyển).**
- **Lũy thừa nghịch đảo (Inverse Power Method):** Áp dụng phương pháp lũy thừa cho $A^{-1}$ bằng cách giải hệ tuyến tính $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ ở mỗi bước, rồi chuẩn hóa $\overline{\vec{x}}_k = \dfrac{1}{m_k}\vec{y}_k$. Nếu hội tụ, $\dfrac{1}{m_k} \to \lambda_n$ (trị riêng gần $0$ nhất) và $\overline{\vec{x}}_k \to \overline{\vec{v}}_n$.
- **Lũy thừa nghịch đảo dịch chuyển (Shifted Inverse Power Method):** Với tham số $\sigma$ không trùng trị riêng của $A$, giải hệ $(A - \sigma I)\vec{y}_k = \overline{\vec{x}}_{k-1}$ ở mỗi bước và chuẩn hóa. Khi đó $\sigma + \dfrac{1}{m_k} \to \lambda_j$ (trị riêng gần $\sigma$ nhất), hoặc dùng $R(\overline{\vec{x}}_k) \to \lambda_j$.

</div>

<div class="content-box insight-box textbook-block" markdown="1">

**Mẹo thực hành: không bao giờ tính ma trận nghịch đảo $A^{-1}$ hay $(A - \sigma I)^{-1}$!** Khi chạy lặp $k = 1, 2, \dots, N$, ma trận hệ số $A$ (hoặc $A - \sigma I$) giữ nguyên ở mọi bước. Ta chỉ cần phân tích $LU$ một lần duy nhất ($PA = LU$), sau đó mỗi vòng lặp giải $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ chỉ tốn $O(n^2)$ phép tính (thế xuôi và thế ngược) thay vì $O(n^3)$.

</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Phương pháp lũy thừa tìm trị riêng trội).** Áp dụng phương pháp lũy thừa cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ với $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ qua $3$ vòng lặp.

- **Bước 1:** $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$. Thành phần lớn nhất theo trị tuyệt đối là $m_1 = 2$, nên $\overline{\vec{x}}_1 = \dfrac{1}{2}\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0.5 \end{bmatrix}$. Thương Rayleigh:
  $$R(\overline{\vec{x}}_1) = \frac{[1 \ \ 0.5]\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 1 \\ 0.5 \end{bmatrix}}{1^2 + 0.5^2} = \frac{3.5}{1.25} = 2.8.$$
- **Bước 2:** $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} 2.5 \\ 2 \end{bmatrix}$, $m_2 = 2.5$, $\overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$, $R(\overline{\vec{x}}_2) = \dfrac{4.88}{1.64} \approx 2.9756$.
- **Bước 3:** $\vec{y}_3 = A\overline{\vec{x}}_2 = \begin{bmatrix} 2.8 \\ 2.6 \end{bmatrix}$, $m_3 = 2.8$, $\overline{\vec{x}}_3 = \begin{bmatrix} 1 \\ 13/14 \end{bmatrix} \approx \begin{bmatrix} 1 \\ 0.9286 \end{bmatrix}$, $R(\overline{\vec{x}}_3) \approx 2.9973$.

Chỉ sau $3$ bước, $R(\overline{\vec{x}}_3) \approx 2.9973$ đã sát trị riêng trội chính xác $\lambda_1 = 3$ (sai số $< 0.1\%$) và $\overline{\vec{x}}_3$ tiến về $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$.

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Phương pháp lũy thừa nghịch đảo tìm trị riêng nhỏ nhất).** Cho $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ với $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Ta giải $A\vec{y}_k = \overline{\vec{x}}_{k-1}$ ở mỗi bước (chú ý $A^{-1} = \frac{1}{6}\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$):

- **Bước 1:** Giải $A\vec{y}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ được $\vec{y}_1 = \begin{bmatrix} 1/3 \\ -1/3 \end{bmatrix}$. Chọn $m_1 = \frac{1}{3}$, suy ra $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$, $\frac{1}{m_1} = 3$, $R(\overline{\vec{x}}_1) = 1.5$.
- **Bước 2:** Giải $A\vec{y}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ được $\vec{y}_2 = \begin{bmatrix} 2/3 \\ -7/6 \end{bmatrix}$. Chọn $m_2 = -\frac{7}{6}$, suy ra $\overline{\vec{x}}_2 = \begin{bmatrix} -4/7 \\ 1 \end{bmatrix} \approx \begin{bmatrix} -0.5714 \\ 1 \end{bmatrix}$, $R(\overline{\vec{x}}_2) = \frac{66}{65} \approx 1.0154$.
- **Bước 3:** Giải $A\vec{y}_3 = \begin{bmatrix} -4/7 \\ 1 \end{bmatrix}$ được $\vec{y}_3 = \begin{bmatrix} -11/21 \\ 43/42 \end{bmatrix}$. Chọn $m_3 = \frac{43}{42}$, suy ra $\frac{1}{m_3} = \frac{42}{43} \approx 0.9767$, $\overline{\vec{x}}_3 = \begin{bmatrix} -22/43 \\ 1 \end{bmatrix} \approx \begin{bmatrix} -0.5116 \\ 1 \end{bmatrix}$, $R(\overline{\vec{x}}_3) \approx 1.0004$.

Dãy hội tụ nhanh về trị riêng nhỏ nhất chính xác $\lambda_2 = 1$ và vector riêng chuẩn hóa $\begin{bmatrix} -0.5 \\ 1 \end{bmatrix}$.

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 3 (Lũy thừa nghịch đảo dịch chuyển).** Xét $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ (có hai trị riêng $5$ và $2$). Giả sử ta muốn tìm trị riêng gần $\sigma = 1.8$ với $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Lập ma trận dịch chuyển $B = A - 1.8I = \begin{bmatrix} 2.2 & 1 \\ 2 & 1.2 \end{bmatrix}$ ($\det B = 0.64$):

- **Bước 1:** Giải $B\vec{y}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ cho $\vec{y}_1 = \begin{bmatrix} 1.875 \\ -3.125 \end{bmatrix}$, $m_1 = -3.125$, $\overline{\vec{x}}_1 = \begin{bmatrix} -0.6 \\ 1 \end{bmatrix}$, $\sigma + \frac{1}{m_1} = 1.48$, $R(\overline{\vec{x}}_1) \approx 1.9412$.
- **Bước 2:** Giải $B\vec{y}_2 = \begin{bmatrix} -0.6 \\ 1 \end{bmatrix}$ cho $\vec{y}_2 = \begin{bmatrix} -2.6875 \\ 5.3125 \end{bmatrix}$, $m_2 = 5.3125$, $\overline{\vec{x}}_2 \approx \begin{bmatrix} -0.5059 \\ 1 \end{bmatrix}$, $\sigma + \frac{1}{m_2} \approx 1.9882$, $R(\overline{\vec{x}}_2) \approx 1.9954$.
- **Bước 3:** Giải $B\vec{y}_3 = \overline{\vec{x}}_2$ cho $m_3 \approx 5.0184$, $\sigma + \frac{1}{m_3} \approx 1.9993$, $\overline{\vec{x}}_3 \approx \begin{bmatrix} -0.5004 \\ 1 \end{bmatrix}$.

Tốc độ hội tụ cực nhanh vì $\left\lvert \frac{2 - 1.8}{5 - 1.8} \right\rvert = \frac{0.2}{3.2} = \frac{1}{16}$: mỗi vòng lặp giảm sai số đi $16$ lần!

</div>

## 5. Ứng dụng

1. **Google PageRank và xích Markov trên đồ thị khổng lồ:** Ma trận chuyển Google $G$ có kích thước hàng tỉ $\times$ hàng tỉ (ứng với số trang web). Không thể tính $\det(G - \lambda I)$ hay phân tích $LU$, nhưng $G$ rất thưa nên phép nhân $G\vec{x}$ tốn rất ít bộ nhớ và thời gian. PageRank chính là phương pháp lũy thừa tìm vector riêng ứng với trị riêng trội $\lambda_1 = 1$, hội tụ nhanh nhờ hệ số tắt (damping factor) $\alpha \approx 0.85$ đảm bảo $\lvert \lambda_2 \rvert \le 0.85$.
2. **Mô phỏng cơ học và dao động kết cấu:** Trong phương pháp phần tử hữu hạn (FEM), để tìm tần số dao động riêng thấp nhất của cầu hoặc cánh máy bay (nhằm tránh cộng hưởng), kỹ sư giải bài toán trị riêng có $\lvert \lambda \rvert$ nhỏ nhất trên ma trận độ cứng hàng triệu ẩn bằng **phương pháp lũy thừa nghịch đảo** kết hợp phân tích Cholesky/$LU$ thưa.
3. **Tính toán ma trận lớn trong khoa học dữ liệu:** Phương pháp lũy thừa là hạt nhân của nhiều thuật toán hiện đại như trích xuất thành phần chính (PCA) hàng đầu của tập dữ liệu lớn (áp dụng cho $X^T X$ mà không cần lập ma trận hiệp phương sai tường minh), và là bước nền tảng cho phương pháp lặp Lanczos / Arnoldi trong các thư viện như SciPy (`scipy.sparse.linalg.eigs`).

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Thực hiện $2$ bước của phương pháp lũy thừa cho ma trận $A = \begin{bmatrix} 0.5 & 0.2 \\ 0.4 & 0.7 \end{bmatrix}$ với vector khởi tạo $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Tính $m_1, \overline{\vec{x}}_1, m_2, \overline{\vec{x}}_2$ và thương Rayleigh $R(\overline{\vec{x}}_2)$.
2. Giả sử ma trận $A$ có các trị riêng là $-3, -0.2, 1, 4$. Hãy liệt kê các trị riêng của $A^{-1}$ và của $A + 7I$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Bước 1: $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 0.5 \\ 0.4 \end{bmatrix}$, $m_1 = 0.5$, $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$.
   Bước 2: $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} 0.66 \\ 0.96 \end{bmatrix}$, $m_2 = 0.96$, $\overline{\vec{x}}_2 = \begin{bmatrix} 0.6875 \\ 1 \end{bmatrix}$.
   Thương Rayleigh: $R(\overline{\vec{x}}_2) = \dfrac{\overline{\vec{x}}_2^T A\overline{\vec{x}}_2}{\overline{\vec{x}}_2^T \overline{\vec{x}}_2} \approx 0.9159$ (trị riêng trội đúng là $\lambda_1 = 0.9$).
2. Các trị riêng của $A^{-1}$ là $-\frac{1}{3}, -5, 1, \frac{1}{4}$ (lấy nghịch đảo). Các trị riêng của $A + 7I$ là $4, 6.8, 8, 11$ (cộng thêm $7$).

</details>

### Bậc 2: Hiểu khái niệm

3. Cho hai ma trận $2 \times 2$: ma trận $A$ có hai trị riêng $4$ và $-3$, còn ma trận $B$ có hai trị riêng $4$ và $1$. Nếu dùng phương pháp lũy thừa để tìm trị riêng trội đến cùng một độ chính xác, ma trận nào cần nhiều vòng lặp hơn? Giải thích.
4. Giả sử ma trận $A$ khả nghịch và không có trị riêng $0$. Vì sao việc áp dụng phương pháp lũy thừa cho $A^{-1}$ lại tìm ra trị riêng có giá trị tuyệt đối nhỏ nhất của $A$, và nếu $A$ *không* khả nghịch thì trị riêng có giá trị tuyệt đối nhỏ nhất của $A$ là bao nhiêu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Ma trận $A$ cần nhiều vòng lặp hơn. Tốc độ hội tụ của phương pháp lũy thừa phụ thuộc vào tỷ số $\lvert \lambda_2 / \lambda_1 \rvert$. Với $A$, tỷ số là $\lvert -3 / 4 \rvert = 0.75$; với $B$, tỷ số là $\lvert 1 / 4 \rvert = 0.25$. Vì $0.75^k$ giảm chậm hơn nhiều so với $0.25^k$, $A$ hội tụ chậm hơn.
4. Nếu $\lambda$ là trị riêng của $A$ thì $1/\lambda$ là trị riêng của $A^{-1}$. Do đó $\lvert \lambda \rvert$ nhỏ nhất tương ứng với $\lvert 1/\lambda \rvert$ lớn nhất (trị riêng trội của $A^{-1}$). Nếu $A$ không khả nghịch thì $0$ chính là trị riêng của $A$, nên trị riêng có giá trị tuyệt đối nhỏ nhất bằng $0$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng nếu $\vec{v}$ là vector riêng của $A$ ứng với trị riêng $\lambda$ và $\sigma \neq \lambda$, thì $\vec{v}$ cũng là vector riêng của $(A - \sigma I)^{-1}$ ứng với trị riêng $\dfrac{1}{\lambda - \sigma}$. Từ đó giải thích vì sao phương pháp lũy thừa nghịch đảo dịch chuyển hội tụ về trị riêng của $A$ gần $\sigma$ nhất.
6. Chứng minh rằng với mọi ma trận vuông $A$ và vector $\vec{x} \neq \vec{0}$, thương Rayleigh $R(\vec{x}) = \dfrac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}$ bất biến theo phép co giãn khác $0$ (tức $R(c\vec{x}) = R(\vec{x})$ với mọi $c \neq 0$), và nếu $A$ đối xứng với $\vec{x} = \vec{v}_1 + \varepsilon\vec{v}_2$ ($\vec{v}_1 \perp \vec{v}_2$, $\lVert \vec{v}_1 \rVert_2 = \lVert \vec{v}_2 \rVert_2 = 1$), thì $\lvert R(\vec{x}) - \lambda_1 \rvert = O(\varepsilon^2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Từ $A\vec{v} = \lambda\vec{v}$, trừ hai vế cho $\sigma\vec{v}$ ta có $(A - \sigma I)\vec{v} = (\lambda - \sigma)\vec{v}$. Vì $\lambda - \sigma \neq 0$, nhân hai vế với $(A - \sigma I)^{-1}$ và chia cho $\lambda - \sigma$ được $(A - \sigma I)^{-1}\vec{v} = \frac{1}{\lambda - \sigma}\vec{v}$. Trị riêng trội của $(A - \sigma I)^{-1}$ ứng với $\left\lvert \frac{1}{\lambda - \sigma} \right\rvert$ lớn nhất, tức $\lvert \lambda - \sigma \rvert$ nhỏ nhất — đó chính là trị riêng $\lambda$ gần $\sigma$ nhất.
6. Với $c \neq 0$: $R(c\vec{x}) = \frac{c^2 \vec{x}^T A\vec{x}}{c^2 \vec{x}^T\vec{x}} = R(\vec{x})$. Khi $A$ đối xứng, $\vec{v}_1 \perp \vec{v}_2$ và $A\vec{v}_i = \lambda_i\vec{v}_i$, nên:
   $$R(\vec{v}_1 + \varepsilon\vec{v}_2) = \frac{\lambda_1 + \varepsilon^2\lambda_2}{1 + \varepsilon^2} = \lambda_1 + \frac{\varepsilon^2(\lambda_2 - \lambda_1)}{1 + \varepsilon^2} = \lambda_1 + O(\varepsilon^2).$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Xét ma trận $A = \begin{bmatrix} 0 & -1 \\ -4 & 0 \end{bmatrix}$ với vector khởi tạo $\overline{\vec{x}}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Hãy tính vài bước đầu của phương pháp lũy thừa: điều gì xảy ra và tại sao phương pháp lũy thừa thông thường lại *không* hội tụ ở đây? Làm thế nào dùng kỹ thuật dịch chuyển (shift) để phá vỡ thế bế tắc này?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Ta có $\vec{y}_1 = A\overline{\vec{x}}_0 = \begin{bmatrix} 0 \\ -4 \end{bmatrix} \implies \overline{\vec{x}}_1 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$; sau đó $\vec{y}_2 = A\overline{\vec{x}}_1 = \begin{bmatrix} -1 \\ 0 \end{bmatrix} \implies \overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ (nếu chuẩn hóa theo trị tuyệt đối, hướng dao động chu kỳ $2$ giữa $(1, 0)^T$ và $(0, 1)^T$). Nguyên nhân là $A$ có hai trị riêng đối nhau $\lambda_1 = 2$ và $\lambda_2 = -2$, nên $\lvert \lambda_1 \rvert = \lvert \lambda_2 \rvert = 2$ (không có trị riêng trội duy nhất!). Để khắc phục, ta áp dụng phương pháp lũy thừa cho ma trận dịch chuyển $A + sI$ (ví dụ $s = 1$, các trị riêng mới là $3$ và $-1$ có $\lvert 3 \rvert > \lvert -1 \rvert$), hoặc dùng phương pháp lũy thừa nghịch đảo dịch chuyển $(A - \sigma I)^{-1}$ với $\sigma \neq 0$.

</details>

### Bậc 5: Khám phá mở rộng

8. Điều gì xảy ra nếu ta áp dụng phương pháp lũy thừa cho một ma trận $2 \times 2$ chỉ có trị riêng phức (ví dụ ma trận quay $R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ với $\theta = \pi/3$), hoặc cho một khối Jordan $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ không chéo hóa được? Hãy thử nghiệm bằng tay vài bước và giải thích kết quả hình học.

**Luyện tập thêm.**

| Ma trận $A$ | Vector $\overline{\vec{x}}_0$ | Yêu cầu |
| :--- | :--- | :--- |
| $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ | Tính $3$ bước phương pháp lũy thừa; lưu ý điều gì xảy ra nếu chạy lũy thừa nghịch đảo với cùng $\overline{\vec{x}}_0$? |
| $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ | Dùng lũy thừa nghịch đảo dịch chuyển với $\sigma = 2.1$ trong $2$ bước |

<details markdown="1">
<summary>Đáp án</summary>

1. Với $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ ($\lambda_1 = 3, \lambda_2 = -1$):
   - Lũy thừa: $\overline{\vec{x}}_1 = \begin{bmatrix} 0.5 \\ 1 \end{bmatrix}$ ($m_1 = 2$), $\overline{\vec{x}}_2 = \begin{bmatrix} 1 \\ 0.8 \end{bmatrix}$ ($m_2 = 2.5$), $\overline{\vec{x}}_3 = \begin{bmatrix} 13/14 \\ 1 \end{bmatrix}$ ($m_3 = 2.8$), hội tụ về $\lambda_1 = 3$, $\vec{v}_1 = (1, 1)^T$.
   - Lũy thừa nghịch đảo với $\overline{\vec{x}}_0 = (1, 0)^T$: $\overline{\vec{x}}_1 = (-0.5, 1)^T$, $\overline{\vec{x}}_2 = (1, -0.8)^T$, $\overline{\vec{x}}_3 = (-13/14, 1)^T$, với $R(\overline{\vec{x}}_3) = -\frac{335}{337} \approx -0.9941$, hội tụ về $\lambda_2 = -1$, $\vec{v}_2 = (-1, 1)^T$.
2. Với $A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$, $\sigma = 2.1$: $B = A - 2.1I = \begin{bmatrix} 0.9 & 1 \\ 0 & -0.1 \end{bmatrix}$.
   - Bước 1: $\vec{y}_1 = B^{-1}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 110/9 \\ -10 \end{bmatrix}$, $m_1 = \frac{110}{9}$, $\overline{\vec{x}}_1 = \begin{bmatrix} 1 \\ -9/11 \end{bmatrix} \approx \begin{bmatrix} 1 \\ -0.8182 \end{bmatrix}$, $R(\overline{\vec{x}}_1) \approx 2.1089$.
   - Bước 2: $\vec{y}_2 = B^{-1}\overline{\vec{x}}_1 \approx \begin{bmatrix} -7.9798 \\ 8.1818 \end{bmatrix}$, $m_2 = \frac{90}{11} \approx 8.1818$, $\overline{\vec{x}}_2 \approx \begin{bmatrix} -0.9753 \\ 1 \end{bmatrix}$, $R(\overline{\vec{x}}_2) \approx 1.9877$, hội tụ về $\lambda_2 = 2$, $\vec{v}_2 = (-1, 1)^T$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Phương pháp lũy thừa:** Lặp $\vec{y}_k = A\overline{\vec{x}}_{k-1}$, $\overline{\vec{x}}_k = \vec{y}_k / m_k$ hội tụ về vector riêng trội $\vec{v}_1$ và $m_k \to \lambda_1$ khi $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$ và $c_1 \neq 0$, với tốc độ $O(\lvert \lambda_2 / \lambda_1 \rvert^k)$.
- **Thương Rayleigh:** $R(\vec{x}) = \dfrac{\vec{x}^T A\vec{x}}{\vec{x}^T \vec{x}}$ cho ước lượng trị riêng chính xác hơn (đạt $O(\varepsilon^2)$ với ma trận đối xứng).
- **Lũy thừa nghịch đảo & dịch chuyển:** Giải $(A - \sigma I)\vec{y}_k = \overline{\vec{x}}_{k-1}$ (dùng phân tích $LU$) tìm trị riêng gần $\sigma$ nhất; trường hợp $\sigma = 0$ tìm trị riêng có trị tuyệt đối nhỏ nhất.

</div>
