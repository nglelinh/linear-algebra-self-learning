---
layout: post
title: "Không gian đa thức và không gian hàm"
chapter: '05'
order: 7
lang: vi
categories:
- chapter05
lesson_type: optional
excerpt: "Đa thức và hàm số như vector: kiểm tra độc lập tuyến tính của hàm, cơ sở Lagrange, và ma trận của phép đạo hàm trên P_n."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một họ hàm có độc lập tuyến tính không bằng cách thế điểm;
- dùng cơ sở Lagrange để viết đa thức nội suy ngay mà không cần giải hệ;
- viết ma trận của phép đạo hàm trên $P_n$ và trên $\operatorname{span}$ của vài hàm mũ;
- dùng ma trận đó để tính đạo hàm và nguyên hàm.

</div>

## 1. Bài toán mở đầu

Phép đạo hàm biến đa thức $p(x) = 2 - x + 4x^2 + x^3 \in P_3$ thành $p'(x) = -1 + 8x + 3x^2$. Nếu ghi tọa độ trong cơ sở chuẩn $\{1, x, x^2, x^3\}$, phép đạo hàm biến $(2, -1, 4, 1) \mapsto (-1, 8, 3, 0)$. Hơn nữa, quy tắc giải tích $(ap + bq)' = ap' + bq'$ có dạng tuyến tính giống hệt phép nhân ma trận.

**Câu hỏi:** Phép đạo hàm trên một không gian hàm hữu hạn chiều có thực sự biểu diễn được bằng một ma trận $D$ hay không, và khi nào ta có thể dùng ma trận nghịch đảo $D^{-1}$ để tính nguyên hàm thay cho tích phân từng phần?

## 2. Trực giác và Khám phá

Để biểu diễn một không gian hàm (như $P_n$ hay không gian các hàm mũ) thành tính toán ma trận, ta cần hai bước:

1. **Kiểm tra độc lập tuyến tính của các hàm:** Trong $F(\mathbb{R})$, đẳng thức $c_1 f_1 + \dots + c_k f_k = 0$ đòi hỏi biểu thức bằng $0$ *tại mọi* $x$. Nếu chọn được $k$ điểm $x_1, \dots, x_k$ sao cho ma trận giá trị $[f_j(x_i)]$ khả nghịch, thì các hàm chắc chắn độc lập tuyến tính.
2. **Chọn cơ sở phù hợp cho bài toán:** Cơ sở chuẩn $\{1, x, \dots, x^n\}$ rất tiện cho đạo hàm (mỗi cột của $D$ chỉ dịch bậc xuống $1$), còn **cơ sở Lagrange** tại $n+1$ nút cho phép đọc ngay đa thức nội suy đi qua các điểm dữ liệu mà không cần giải hệ.

### Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter05/lagrange.html" title="Minh hoạ: cơ sở Lagrange của P₂" description="Kéo p(0), p(1), p(2); xem đa thức nội suy và tọa độ của nó theo hai cơ sở." height="620px" %}

### Video ngắn: Đa thức và hàm số — Khi đạo hàm là ma trận

{% include reel.html src="la-0507-polynomial-function-spaces.mp4" caption="Thế điểm kiểm tra độc lập hàm và bẫy chọn điểm, cơ sở Lagrange ghép parabol 1 + x² không cần giải hệ, cỗ máy dịch chuyển ma trận đạo hàm D trên P₃, nghịch đảo D⁻¹ tính nguyên hàm và sóng Fourier (3 phút 04 giây, có thuyết minh và phụ đề tiếng Việt)." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Kiểm tra độc lập tuyến tính bằng thế điểm).** Cho các hàm $f_1, \dots, f_k \in F(\mathbb{R})$. Nếu tồn tại $k$ điểm $x_1, \dots, x_k \in \mathbb{R}$ sao cho ma trận $M = [f_j(x_i)]$ cỡ $k \times k$ khả nghịch ($\det M \ne 0$), thì $f_1, \dots, f_k$ độc lập tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $c_1 f_1 + \dots + c_k f_k = 0$ (đồng nhất bằng $0$ trên $\mathbb{R}$). Thế lần lượt $x = x_1, \dots, x_k$ ta thu được hệ phương trình $Mc = 0$. Vì $M$ khả nghịch, $c = 0$.
</div>

Chiều ngược lại không đúng nếu chọn điểm kém: $\sin x$ và $\sin 2x$ độc lập tuyến tính, nhưng tại $x = 0$ và $x = \pi$ cả hai đều bằng $0$ nên ma trận $M$ là ma trận không.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cơ sở Lagrange).** Cho $n + 1$ nút phân biệt $x_0, x_1, \dots, x_n$. Với mỗi $i = 0, \dots, n$, đa thức cơ sở Lagrange thứ $i$ là

$$
L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j} \in P_n,
$$

thoả $L_i(x_i) = 1$ và $L_i(x_j) = 0$ với mọi $j \ne i$. Theo Định lý 1 (ma trận $M = I_{n+1}$), $\{L_0, \dots, L_n\}$ là một cơ sở của $P_n$.
</div>

Trong cơ sở Lagrange, tọa độ của mọi đa thức $p \in P_n$ chính là bộ giá trị $(p(x_0), p(x_1), \dots, p(x_n))$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ma trận của phép đạo hàm).** Nếu $V$ là không gian con hữu hạn chiều của các hàm khả vi có cơ sở $B = \{b_1, \dots, b_n\}$ và $b_j' \in V$ với mọi $j$, thì với mọi $f \in V$,

$$
[f']_B = D [f]_B, \qquad \text{trong đó } D = \big[\, [b_1']_B \ \ \cdots \ \ [b_n']_B \,\big].
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $f = \sum c_j b_j$ với $[f]_B = (c_1, \dots, c_n)^T$. Theo tính tuyến tính của đạo hàm, $f' = \sum c_j b_j'$, nên theo Định lý 1 Bài 05-06 ta có $[f']_B = \sum c_j [b_j']_B = D [f]_B$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Độc lập tuyến tính của hàm).** Hai hàm $e^x$ và $e^{2x}$ độc lập: tại $x = 0$ và $x = 1$, $M = \begin{bmatrix} 1 & 1 \\ e & e^2 \end{bmatrix}$ có $\det M = e^2 - e \ne 0$. Tương tự $\{1, \cos x, \sin x\}$ độc lập: tại $x = 0, \pi/2, \pi$ ma trận là $\begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$, có định thức $2 \ne 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nội suy bằng cơ sở Lagrange).** Với ba điểm $0, 1, 2$, đặt

$$
L_0 = \tfrac12 (x - 1)(x - 2), \qquad L_1 = -x(x - 2), \qquad L_2 = \tfrac12 x(x - 1) .
$$

Mỗi $L_i$ bằng $1$ tại điểm $i$ và bằng $0$ tại hai điểm còn lại. Parabol đi qua $(0, 1)$, $(1, 2)$, $(2, 5)$ là $L_0 + 2L_1 + 5L_2 = 1 + x^2$, khớp với Bài tập 4 Bài 04-03, nhưng không cần giải hệ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ma trận đạo hàm trên $P_3$ và trên hàm mũ).** Trên $P_3$ với cơ sở $\{1, x, x^2, x^3\}$: $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$, $D(x^3) = 3x^2$. Ghi tọa độ các ảnh làm cột:

$$
D = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} .
$$

Kiểm tra: $D(2, -1, 4, 1) = (-1, 8, 3, 0)$. Từ ma trận đọc được ngay: $D$ có hạng $3$, hạt nhân $1$ chiều là các hằng số (đạo hàm bằng $0$); $D^4 = 0$ vì đạo hàm bốn lần đa thức bậc $3$ cho $0$; $D$ không khả nghịch, phản ánh việc nguyên hàm chỉ xác định sai khác một hằng số.

Ngược lại, trên $\operatorname{span}\{e^x, xe^x\}$: $D(e^x) = e^x$ và $D(xe^x) = e^x + xe^x$, nên ma trận là $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, khả nghịch! Nghịch đảo $\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ cho nguyên hàm ngay: tọa độ $(0, 1)$ của $xe^x$ biến thành $(-1, 1)$, tức $\int x e^x\,dx = xe^x - e^x + C$, không cần tích phân từng phần.
</div>

## 5. Ứng dụng

Không gian các đa thức lượng giác $\operatorname{span}\{1, \cos x, \sin x, \dots, \cos Nx, \sin Nx\}$ có chiều $2N + 1$. Xấp xỉ một tín hiệu tuần hoàn (âm thanh, nhịp tim điện tâm đồ) bằng một phần tử của không gian này chính là ý tưởng của **chuỗi Fourier**: mỗi tín hiệu phức tạp được nén thành $2N + 1$ tọa độ.

Trên không gian này, phép đạo hàm biến $\cos kx \mapsto -k \sin kx$ và $\sin kx \mapsto k \cos kx$, nên ma trận của nó gồm các khối $2 \times 2$ dạng $\begin{bmatrix} 0 & k \\ -k & 0 \end{bmatrix}$ trên đường chéo. Chương 7 sẽ bổ sung tích vô hướng để tính nhanh $2N + 1$ tọa độ đó bằng tích phân.

## 6. Bài tập và mở rộng

### Hệ thống bài tập 5 tầng

**Tầng 1 — Nhận diện & Kiểm tra nhanh.** Trong $P_2$ với cơ sở Lagrange $\{L_0, L_1, L_2\}$ tại ba nút $x_0 = -1, x_1 = 0, x_2 = 1$, đa thức $p(x) = 3 - 2x + 5x^2$ có tọa độ là gì theo cơ sở $\{L_0, L_1, L_2\}$?

<details markdown="1">
<summary>Đáp án</summary>

Tọa độ trong cơ sở Lagrange chính là $(p(-1), p(0), p(1)) = (10, 3, 6)$.

</details>

**Tầng 2 — Tính toán & Kỹ thuật cơ bản.** Trên không gian $V = \operatorname{span}\{e^{-x} \cos x, e^{-x} \sin x\}$, viết ma trận của phép đạo hàm $D$ theo cơ sở $B = \{e^{-x} \cos x, e^{-x} \sin x\}$, rồi dùng $D^{-1}$ để tính $\int e^{-x} \cos x\,dx$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Ta có $(e^{-x}\cos x)' = -e^{-x}\cos x - e^{-x}\sin x$ và $(e^{-x}\sin x)' = e^{-x}\cos x - e^{-x}\sin x$, nên
$$
D = \begin{bmatrix} -1 & 1 \\ -1 & -1 \end{bmatrix}, \qquad D^{-1} = \frac{1}{2} \begin{bmatrix} -1 & -1 \\ 1 & -1 \end{bmatrix}.
$$
Tọa độ của $e^{-x}\cos x$ là $(1, 0)$, nên $D^{-1}(1, 0) = (-\tfrac{1}{2}, \tfrac{1}{2})$, tức $\int e^{-x}\cos x\,dx = \tfrac{1}{2} e^{-x}(\sin x - \cos x) + C$.

</details>

**Tầng 3 — Phân tích & Liên kết khái niệm.** Hãy giải thích vì sao ma trận đạo hàm $D$ trên $P_n$ luôn thoả $D^{n+1} = 0$ nhưng không khả nghịch, trong khi ma trận đạo hàm trên $\operatorname{span}\{\cos kx, \sin kx\}$ ($k \ne 0$) luôn khả nghịch và thoả $D^2 = -k^2 I_2$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Trên $P_n$, mỗi lần lấy đạo hàm làm giảm bậc đi ít nhất $1$, nên sau $n + 1$ lần mọi đa thức bậc $\le n$ đều về $0$ (tức $D^{n+1} = 0$); ngoài ra các hàm hằng khác $0$ nằm trong hạt nhân của $D$, nên $D$ không khả nghịch. Trên $\operatorname{span}\{\cos kx, \sin kx\}$ ($k \ne 0$), không có hàm hằng khác $0$ nên $\operatorname{Nul} D = \{0\}$ và $D = \begin{bmatrix} 0 & k \\ -k & 0 \end{bmatrix}$ khả nghịch; tính trực tiếp cho $D^2 = -k^2 I_2$, ứng với phương trình vi phân $y'' + k^2 y = 0$.

</details>

**Tầng 4 — Chứng minh & Lập luận chặt chẽ.** Cho $n + 1$ nút phân biệt $x_0, x_1, \dots, x_n \in \mathbb{R}$ và $n + 1$ giá trị tuỳ ý $y_0, y_1, \dots, y_n \in \mathbb{R}$. Chứng minh rằng tồn tại *duy nhất* một đa thức $p \in P_n$ sao cho $p(x_i) = y_i$ với mọi $i = 0, \dots, n$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Theo Định nghĩa 1, các đa thức Lagrange $\{L_0, \dots, L_n\}$ lập thành một cơ sở của $P_n$. Đa thức $p(x) = \sum_{i=0}^n y_i L_i(x) \in P_n$ thoả $p(x_k) = \sum_{i=0}^n y_i L_i(x_k) = y_k$ với mọi $k$ (tính tồn tại). Nếu $q \in P_n$ cũng thoả $q(x_k) = y_k$ thì $p - q \in P_n$ có tọa độ trong cơ sở Lagrange là $(0, \dots, 0)$, nên $p - q = 0$ theo tính duy nhất của biểu diễn theo cơ sở (tính duy nhất).

</details>

**Tầng 5 — Khám phá & Mở rộng (Tự nghiên cứu).** Với các số thực đôi một phân biệt $\lambda_1, \dots, \lambda_k$, hãy chứng minh họ hàm mũ $\{e^{\lambda_1 x}, \dots, e^{\lambda_k x}\}$ độc lập tuyến tính trong $F(\mathbb{R})$ (gợi ý: dùng quy nạp theo $k$ và phép đạo hàm, hoặc dùng định thức Vandermonde tại $x = 0, 1, \dots, k - 1$). Từ đó giải thích vì sao tập nghiệm của phương trình vi phân tuyến tính thuần nhất $y^{(k)} + a_{k-1} y^{(k-1)} + \dots + a_0 y = 0$ (khi phương trình đặc trưng có $k$ nghiệm thực phân biệt) là không gian vector đúng $k$ chiều.

---

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Chứng minh $1, x, x^2$ độc lập bằng cách thế ba điểm.

<details>
<summary>Đáp án</summary>

Tại $0, 1, 2$, ma trận là ma trận Vandermonde $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}$ có định thức $2 \ne 0$.

</details>

**Bài tập 2 (cơ bản).** Viết ma trận của phép đạo hàm trên $P_2$ với cơ sở $\{1, x, x^2\}$ và tìm hạng của nó.

<details>
<summary>Đáp án</summary>

$\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$, hạng 2.

</details>

**Bài tập 3 (vận dụng).** Họ $\{1, \cos^2 x, \sin^2 x\}$ có độc lập không?

<details>
<summary>Đáp án</summary>

Không: $\cos^2 x + \sin^2 x - 1 = 0$ với mọi $x$.

</details>

**Bài tập 4 (vận dụng).** Trên span của $\{e^{2x}, xe^{2x}\}$, viết ma trận của $D$ và dùng nghịch đảo để tìm $\int x e^{2x}\,dx$.

<details>
<summary>Đáp án</summary>

$D = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$, $D^{-1} = \tfrac14 \begin{bmatrix} 2 & -1 \\ 0 & 2 \end{bmatrix}$. Tọa độ $(0, 1) \mapsto (-\tfrac14, \tfrac12)$: $\int x e^{2x}\,dx = \tfrac12 x e^{2x} - \tfrac14 e^{2x} + C$.

</details>

**Bài tập 5 (lập trình).** Dùng SymPy, viết hàm nhận một danh sách đa thức trong $P_n$, trả về ma trận tọa độ và hạng của họ. Thử với $\{1 + x, x + x^2, 1 - x^2\}$.

<details>
<summary>Đáp án</summary>

Dùng `Poly(p, x).all_coeffs()` (đảo thứ tự) để lấy tọa độ. Họ này phụ thuộc: $(1 + x) - (x + x^2) = 1 - x^2$, hạng 2.

</details>

### Bài tập tổng hợp Chương 5 (10 bài)

1. Tập $W = \{(x, y, z) \in \mathbb{R}^3 : 2x - y + z = 0\}$ có phải là không gian con của $\mathbb{R}^3$ không? Tìm số chiều của $W$.
2. Tập $\{(x, y) : xy = 0\}$ có phải là không gian con của $\mathbb{R}^2$ không?
3. Tìm một cơ sở cho không gian cột $C(A)$ và không gian nghiệm $N(A)$ của $A = \begin{pmatrix} 1 & 2 & 0 & 1 \\ 2 & 4 & 1 & 3 \end{pmatrix}$.
4. Tìm số chiều của $N(A)$ và $N(A^T)$ nếu $A$ cỡ $5\times 8$ có hạng $3$.
5. Tìm tọa độ của $v = (5, 7)$ trong cơ sở $B = \{(1, 1), (1, -1)\}$.
6. Tìm ma trận chuyển cơ sở từ $B = \{(1, 1), (1, -1)\}$ sang cơ sở chính tắc $E$.
7. Xét tính độc lập tuyến tính của $\{1 + x, x + x^2, 1 + x^2\}$ trong $\mathcal{P}_2$.
8. Tìm một cơ sở của không gian con $\{p \in \mathcal{P}_2 : p(1) = 0\}$.
9. Chứng minh tập nghiệm của phương trình vi phân $y'' + y = 0$ là không gian vector $2$ chiều.
10. Nếu $U, W$ là hai không gian con của $V$, chứng minh $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 5)</summary>

1. Có (mặt phẳng qua gốc $O$); $\dim W = 2$.
2. Không (vì $(1, 0) + (0, 1) = (1, 1) \notin$ tập).
3. Cơ sở $C(A)$: $\{(1, 2)^T, (0, 1)^T\}$; cơ sở $N(A)$: $\{(-2, 1, 0, 0)^T, (-1, 0, -1, 1)^T\}$.
4. $\dim N(A) = 8 - 3 = 5$; $\dim N(A^T) = 5 - 3 = 2$.
5. $(6, -1)^T$.
6. $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
7. Độc lập tuyến tính ($\det = 2 \ne 0$).
8. $\{x - 1, x^2 - 1\}$ ($\dim = 2$).
9. Nghiệm tổng quát $c_1\cos x + c_2\sin x$ sinh bởi $\{\cos x, \sin x\}$ độc lập tuyến tính.
10. Mở rộng cơ sở của $U \cap W$ thành cơ sở của $U$ và $W$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hàm số là vector; để chứng minh độc lập tuyến tính, chọn $k$ điểm và kiểm tra ma trận $[f_j(x_i)]$ khả nghịch.
- Cơ sở Lagrange có tọa độ chính là giá trị tại các nút, cho đa thức nội suy duy nhất ngay lập tức.
- Phép đạo hàm có ma trận trên $P_n$ (hạng $n$, luỹ linh $D^{n+1} = 0$) và trên $\operatorname{span}$ các hàm mũ hay lượng giác (khả nghịch, cho nguyên hàm trực tiếp).
</div>
