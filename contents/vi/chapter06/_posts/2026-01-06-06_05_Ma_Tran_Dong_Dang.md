---
layout: post
title: "Ma trận trong các cơ sở khác nhau và ma trận đồng dạng"
chapter: '06'
order: 5
lang: vi
categories:
- chapter06
lesson_type: required
excerpt: "Cùng một ánh xạ có các ma trận khác nhau trong các cơ sở khác nhau, liên hệ bởi B = P⁻¹AP; ma trận đồng dạng có cùng định thức, vết và hạng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính ma trận của một toán tử trong cơ sở mới bằng công thức $[T]_B = P^{-1} A P$;
- đi ngược lại: dựng ma trận chính tắc từ ma trận trong một cơ sở "tốt";
- chứng minh ma trận đồng dạng có cùng định thức, vết và hạng;
- giải thích vì sao chọn cơ sở hợp lý làm ma trận đơn giản hơn.

</div>

## 1. Bài toán mở đầu

Ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ làm gì với mặt phẳng? Nhìn các cột thì khó nói. Nhưng thử với hai vector đặc biệt: $A(1, 1) = (3, 3) = 3(1, 1)$ và $A(1, -1) = (1, -1)$. Vậy $A$ kéo giãn gấp 3 theo đường chéo $y = x$ và giữ nguyên đường chéo $y = -x$. Trong cơ sở $B = \{(1, 1), (1, -1)\}$, ánh xạ này chỉ là

$$
[T]_B = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Cùng một phép biến đổi, nhưng chọn hệ trục thì ma trận gần như không còn gì để tính.

**Câu hỏi:** Hai ma trận biểu diễn *cùng một* toán tử tuyến tính trong hai cơ sở khác nhau liên hệ với nhau bằng công thức nào, và những đại lượng nào của ma trận giữ nguyên bất chấp việc đổi cơ sở?

## 2. Trực giác và Khám phá

Hãy hình dung bạn đang mô tả một phép biến đổi $T$ trên mặt phẳng. Trong hệ trục mới $B = \{b_1, b_2\}$, một vector được cho bởi tọa độ $[v]_B$. Để biết $T$ tác động lên tọa độ đó như thế nào bằng ma trận chuẩn $A$, ta đi một vòng ba bước:

1. Nhân với $P = [b_1\ \ b_2]$ để đổi tọa độ $B$ về tọa độ chuẩn.
2. Nhân với $A$ để thực hiện phép biến đổi trong tọa độ chuẩn.
3. Nhân với $P^{-1}$ để đổi kết quả từ tọa độ chuẩn về lại tọa độ $B$.

Tích $P^{-1} A P$ chính là ma trận $[T]_B$ viết trong hệ trục mới. Vì đây vẫn là *cùng một* phép biến đổi hình học, hệ số co giãn diện tích ($\det$), vết ($\operatorname{tr}$) và số chiều ảnh ($\operatorname{rank}$) không thể thay đổi theo hệ trục! Hãy quan sát hai khung đồng bộ trong minh hoạ tương tác và video dưới đây:

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=similar" title="Minh hoạ: ma trận đồng dạng P⁻¹AP" description="Cùng một phép biến đổi viết trong cơ sở {p₁, p₂}; vết và định thức không đổi." height="660px" %}

### Video ngắn: Một phép biến đổi, hai hệ tọa độ: ma trận đồng dạng

{% include reel.html src="similar-matrices.mp4" caption="Hai khung đồng bộ: tọa độ chuẩn và tọa độ theo cơ sở B, công thức P⁻¹AP, chiếu, phản xạ, lũy thừa A¹⁰, vết bằng nhau và trục chính của ứng suất." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Công thức đổi cơ sở cho toán tử).** Cho $T : \mathbb{R}^n \to \mathbb{R}^n$ có ma trận chính tắc $A$, và $B = \{b_1, \dots, b_n\}$ là một cơ sở. Đặt $P = [b_1\ \cdots\ b_n]$. Khi đó

$$
[T]_B = P^{-1} A P, \qquad A = P\, [T]_B\, P^{-1} .
$$

Tổng quát hơn, với toán tử $T$ trên $V$ và hai cơ sở $B, C$: $[T]_B = P^{-1} [T]_C P$ với $P = P_{C \leftarrow B}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $T = \operatorname{id} \circ T \circ \operatorname{id}$ và áp dụng Định lý 1 Bài 06-04 với các cơ sở $B \to C \to C \to B$:

$$
[T]_{B \leftarrow B} = [\operatorname{id}]_{B \leftarrow C}\, [T]_{C \leftarrow C}\, [\operatorname{id}]_{C \leftarrow B} = P_{B \leftarrow C}\, [T]_C\, P_{C \leftarrow B} = P^{-1} [T]_C P,
$$

vì $P_{B \leftarrow C} = (P_{C \leftarrow B})^{-1}$ (Bài 05-06). Với $C$ là cơ sở chuẩn, $P_{C \leftarrow B}$ là ma trận có cột $b_i$.
</div>

Đọc từ phải sang trái: $P$ đổi tọa độ theo $B$ sang tọa độ chuẩn, $A$ thực hiện phép biến đổi, $P^{-1}$ đổi về tọa độ theo $B$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận đồng dạng).** Hai ma trận vuông $A$, $A'$ cùng cấp gọi là *đồng dạng* nếu có $P$ khả nghịch với $A' = P^{-1} A P$.
</div>

Theo Định lý 1, hai ma trận đồng dạng là hai ma trận của *cùng một* toán tử trong hai cơ sở.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Các bất biến đồng dạng).** Nếu $A$ và $A'$ đồng dạng thì $\det A' = \det A$, $\operatorname{tr} A' = \operatorname{tr} A$ và $\operatorname{rank} A' = \operatorname{rank} A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Định thức: Hệ quả 1 Bài 04-05. Vết: với mọi $X, Y$ cùng cấp, $\operatorname{tr}(XY) = \sum_{i,k} x_{ik} y_{ki} = \operatorname{tr}(YX)$; lấy $X = P^{-1}$, $Y = AP$ được $\operatorname{tr}(P^{-1}AP) = \operatorname{tr}(APP^{-1}) = \operatorname{tr} A$. Hạng: $A$ và $A'$ là ma trận của cùng một toán tử $T$, và hạng bằng $\dim \operatorname{im} T$, không phụ thuộc cơ sở.
</div>

Những đại lượng không đổi khi đổi cơ sở là thuộc tính của *phép biến đổi*, không phải của cách ghi tọa độ. Định thức là hệ số co giãn thể tích, nên đương nhiên không phụ thuộc hệ trục.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $A$ ở ví dụ mở đầu và $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$:

$$
P^{-1} A P = \tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} .
$$

Kiểm tra Định lý 2: $\det = 3$ và $\operatorname{tr} = 4$ ở cả hai ma trận.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (phép chiếu lên đường thẳng).** Tìm ma trận chính tắc của phép chiếu vuông góc lên đường $y = 2x$. Chọn cơ sở tốt: $b_1 = (1, 2)$ nằm trên đường (giữ nguyên), $b_2 = (-2, 1)$ vuông góc với đường (bị đưa về 0). Vậy $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và, với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \tfrac15 \begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$:

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} .
$$

Kiểm tra: $A(1, 2) = (1, 2)$, $A(-2, 1) = (0, 0)$, $\det A = 0$, $\operatorname{tr} A = 1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (phép phản xạ).** Phản xạ qua cùng đường $y = 2x$: giữ $b_1$, đổi dấu $b_2$, nên $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ và

$$
A = P \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} P^{-1} = \frac15 \begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix} .
$$

$\det A = -1$ (lật định hướng), $\operatorname{tr} A = 0$, đúng với $\operatorname{diag}(1, -1)$.
</div>

## 5. Ứng dụng

Kỹ sư phân tích ứng suất trong một tấm thép không dùng trục $x, y$ cố định, mà tìm các *trục chính*, nơi ma trận ứng suất có dạng đường chéo: theo các hướng đó vật liệu chỉ bị kéo hoặc nén, không bị cắt. Trong thống kê, PCA (Chương 11) chọn hệ trục theo các hướng dữ liệu biến thiên nhiều nhất. Cả hai đều là bài toán tìm cơ sở $B$ sao cho $P^{-1}AP$ là ma trận đường chéo, như ví dụ mở đầu. Các vector $(1, 1)$ và $(1, -1)$ ở đó gọi là *vector riêng*, các số 3 và 1 là *trị riêng*; Chương 9 dạy cách tìm chúng một cách hệ thống.

### Ma trận và tensor

Trong cơ sở chuẩn, xét

$$
F=\begin{bmatrix}2&1\\ \frac12&\frac32\end{bmatrix},\qquad v=\begin{bmatrix}0\\2\end{bmatrix},\qquad Fv=\begin{bmatrix}2\\3\end{bmatrix}.
$$

Nếu quay hệ trục và giữ nguyên các mũi tên, các số dùng để ghi $$v$$, $$Fv$$ và $$F$$ phải thay đổi thế nào? Quy tắc biến đổi này phân biệt một mảng số bất kỳ với các thành phần của một tensor (còn viết là tenxơ).

Số chỉ số cần để xác định một phần tử của mảng gọi là **cấp** (order). Mỗi chỉ số nhận giá trị từ 1 đến $$n$$ nếu dữ liệu được ghi trên $$\mathbb{R}^n$$.

| Cấp | Ký hiệu | Dạng biểu diễn |
|:---|:---|:---|
| 0 | $$S$$ | Một số |
| 1 | $$v_i$$ | Danh sách số |
| 2 | $$F_{ij}$$ | Bảng hai chiều |
| 3 | $$T_{ijk}$$ | Mảng ba chiều |
| 4 | $$C_{ijkl}$$ | Ghi bằng chỉ số |

Trong học máy, tensor thường chỉ mảng dữ liệu ([Bài 14-05]({% multilang_post_url contents/chapter14/14_05_Tensor_Va_Hinh_Dang_Du_Lieu %})). Trong hình học và vật lý, cần thêm quy tắc đổi tọa độ. Ta xét trước các hệ tọa độ Descartes của $$\mathbb{R}^n$$.

Lấy một cơ sở trực chuẩn mới gồm các cột của ma trận trực giao $$P$$. Tọa độ mới là $$v'=Rv$$ với $$R=P^{-1}=P^T$$. Khi quay hệ trục trên mặt phẳng một góc $$\theta$$ ngược chiều kim đồng hồ,

$$
R=\begin{bmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{bmatrix}.
$$

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tensor Descartes cấp 1 và cấp 2).** Trên $\mathbb{R}^n$, một **tensor cấp 1** gán cho mỗi cơ sở trực chuẩn một bộ số $(v_i)$, còn một **tensor cấp 2** gán một mảng $(F_{ij})$, sao cho khi chuyển sang cơ sở trực chuẩn khác bằng $R$ thì

$$
v'_i=\sum_{a=1}^n R_{ia}v_a,\qquad
F'_{ij}=\sum_{a=1}^n\sum_{b=1}^n R_{ia}R_{jb}F_{ab},
$$

tức là $v'=Rv$ và $F'=RFR^T$. Tensor cấp 0 là một số không đổi. Với tensor cùng loại ở cấp cao hơn, mỗi chỉ số đóng góp thêm một thừa số của $R$.
</div>

Quy luật cho cấp 2 suy ra từ Định lý 1: nếu $$w=Fv$$ thì $$w'=Rw=RFv=RFR^T v'=F'v'$$. Vì $$R=P^{-1}$$, ta có $$F'=P^{-1}FP$$. Nếu chuyển sang một cơ sở bất kỳ gồm các cột của ma trận khả nghịch $$P$$, toán tử $$F$$ biến đổi thành $$P^{-1}FP$$. Nếu cơ sở không trực chuẩn, cần phân biệt chỉ số phản biến (contravariant) của tọa độ vector với chỉ số hiệp biến (covariant) của thành phần dạng tuyến tính.

Quay trục $$45^\circ$$ thì

$$
R=\frac{1}{\sqrt2}\begin{bmatrix}1&1\\-1&1\end{bmatrix},\qquad
v'=\begin{bmatrix}\sqrt2\\\sqrt2\end{bmatrix},\qquad
F'=\begin{bmatrix}\frac52&0\\-\frac12&1\end{bmatrix}.
$$

Mũi tên $$v$$ và ảnh của nó vẫn đứng yên trong mặt phẳng. Kiểm tra trong hệ mới: $$F'v'=\left(\frac{5}{\sqrt2},\frac{1}{\sqrt2}\right)=R(2,3)^T$$.

![Ánh xạ F biến đường tròn đơn vị thành ellipse]({{ site.baseurl }}/img/chapter06/06_05_tensor_ellipse.svg)
*Ánh xạ $$x\mapsto Fx$$ biến đường tròn đơn vị (trái) thành ellipse (phải). Vector đơn vị $$\frac12 v=(0,1)$$ được đưa tới $$\frac12Fv=(1,\frac32)$$. Hai hình dùng cùng tỷ lệ; hệ trục nét đứt là hệ đã quay $$45^\circ$$.*

Vì $\det F=\frac52\ne0$, ảnh của đường tròn đơn vị là một ellipse, như trong hình. Từ "tensor" bắt nguồn từ tiếng Latin *tendere*, nghĩa là kéo căng. Ellipse nằm cố định khi ta chỉ quay hệ trục.

Không phải mọi mảng hai chiều đều là tensor; cần xét cách các phần tử của mảng thay đổi khi đổi cơ sở. Chẳng hạn, nếu giữ nguyên mảng $$F$$ ở trên trong mọi hệ trục, thì ở hệ đã quay $$45^\circ$$ toán tử có ma trận $F$ trong hệ mới được viết trong hệ cũ là $R^TFR$. Tính trực tiếp cho

$$
R^TFR=\begin{bmatrix}1&\frac12\\0&\frac52\end{bmatrix}\ne F.
$$

Tương tự, nếu gán cùng cặp số $$(0,2)$$ cho cả hai hệ trục, mũi tên dựng từ cặp số ở hệ mới là $$R^T(0,2)^T=(-\sqrt2,\sqrt2)^T$$, đã quay theo hệ trục. Một số tensor vẫn có các thành phần không đổi, như toán tử đồng nhất $$I$$, vì $$RIR^T=I$$. Do đó, điều cần kiểm tra là các thành phần có tuân theo quy luật biến đổi hay không.

**Biến dạng của môi trường liên tục.** Cho $$\varphi$$ là ánh xạ khả vi đưa mỗi điểm $$X$$ của vật ở trạng thái ban đầu tới vị trí $$\varphi(X)$$. Trường chuyển vị $$u(X)=\varphi(X)-X$$ chưa đủ để mô tả biến dạng: phép tịnh tiến $$\varphi(X)=X+c$$ cho chuyển vị $$c$$ nhưng không làm vật biến dạng. Ma trận Jacobi $$F(X)=D\varphi(X)$$, với $$F_{ij}(X)=\frac{\partial\varphi_i}{\partial X_j}$$, gọi là **gradient biến dạng** (deformation gradient). Ta có

$$
\varphi(X+h)=\varphi(X)+F(X)h+o(\lVert h\rVert)\qquad(h\to0).
$$

Nếu $$F(X)$$ khả nghịch, gradient biến dạng đưa các đường tròn nhỏ quanh $$X$$ thành các ellipse nhỏ quanh $$\varphi(X)$$, với sai số tiến về 0 nhanh hơn bán kính khi bán kính tiến về 0. Với phép tịnh tiến, $$D\varphi=I$$. Nếu vật biến dạng theo $$\varphi(X)=FX$$ với $$F$$ ở đầu mục này, mọi đường tròn nhỏ đều biến thành ellipse như trong hình. Khi quay cùng một góc cả hệ trục trước và sau biến dạng, $$F(X)$$ đổi thành $$RF(X)R^T$$.

**Thử làm.** Kiểm tra rằng $$F$$ và $$F'$$ ở trên có cùng vết và cùng định thức. Giải thích vì sao điều này đúng với mọi ma trận vuông $$F$$ và mọi ma trận trực giao $$R$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\operatorname{tr}F=2+\frac32=\frac72=\frac52+1=\operatorname{tr}F'$$ và $$\det F=2\cdot\frac32-1\cdot\frac12=\frac52=\det F'$$. Nói chung, $$\operatorname{tr}(RFR^T)=\operatorname{tr}(FR^TR)=\operatorname{tr}F$$, còn $$\det(RFR^T)=\det R\,\det F\,\det R^T=\det F$$, vì $$R^TR=I$$. Đây là trường hợp riêng của Định lý 2.

</details>

**Nguồn tham khảo.** Các ví dụ về đổi hệ trục và biến dạng dựa trên video [Matrices vs Tensors](https://www.facebook.com/share/v/1Koo6eKJhR/) của trang Mathematics.

## 6. Bài tập và mở rộng

**Bậc 1 — Nhận biết & Tính toán trực tiếp**

1. Cho $A = \begin{bmatrix} 3 & -1 \\ 0 & 5 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 1 \\ 0 & -2 \end{bmatrix}$. Tính $B = P^{-1} A P$ và kiểm tra vết, định thức của $A$ và $B$.
2. Cho hai ma trận $A = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. Không tìm $P$, hãy giải thích ngay vì sao $A$ và $B$ không đồng dạng.

<details markdown="1">
<summary>Đáp án</summary>

1. $P^{-1} = \begin{bmatrix} 1 & 1/2 \\ 0 & -1/2 \end{bmatrix}$, $P^{-1} A P = \begin{bmatrix} 3 & 0 \\ 0 & 5 \end{bmatrix}$. Cả hai có $\operatorname{tr} = 8$, $\det = 15$.
2. $\det A = 0 \ne \det B = 3$ (hơn nữa $\operatorname{rank} A = 1 \ne \operatorname{rank} B = 2$), nên không thể đồng dạng.

</details>

**Bậc 2 — Hiểu bản chất & Giải thích**

3. Giải thích vì sao hai ma trận đồng dạng luôn có cùng hạng $\operatorname{rank} A' = \operatorname{rank} A$, cả theo cách nhìn nhân ma trận khả nghịch lẫn theo cách nhìn ánh xạ tuyến tính.

<details markdown="1">
<summary>Đáp án</summary>

Theo cách nhìn ánh xạ tuyến tính, $A$ và $A'$ là ma trận của cùng một toán tử $T$ trong hai cơ sở khác nhau, nên hạng của cả hai đều bằng $\dim \operatorname{im} T$. Theo cách nhìn ma trận, nhân trái hoặc phải với ma trận khả nghịch ($P^{-1}$ và $P$) là các phép biến đổi sơ cấp theo hàng và cột, không làm thay đổi hạng.

</details>

**Bậc 3 — Vận dụng & Kết nối**

4. Cho $T : \mathbb{R}^2 \to \mathbb{R}^2$ là phép biến đổi đưa $b_1 = (1, 1)$ thành $2b_1$ và $b_2 = (1, 0)$ thành $-b_2$. Viết ma trận $[T]_B$ theo cơ sở $B = \{b_1, b_2\}$, từ đó tìm ma trận chính tắc $A$ và tính $A^{10}$.

<details markdown="1">
<summary>Đáp án</summary>

$[T]_B = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$, $P^{-1} = \begin{bmatrix} 0 & 1 \\ 1 & -1 \end{bmatrix}$. Do đó $A = P [T]_B P^{-1} = \begin{bmatrix} -1 & 3 \\ 0 & 2 \end{bmatrix}$. Vì $[T]_B^{10} = \operatorname{diag}(2^{10}, (-1)^{10}) = \operatorname{diag}(1024, 1)$, ta có $A^{10} = P \operatorname{diag}(1024, 1) P^{-1} = \begin{bmatrix} 1 & 1023 \\ 0 & 1024 \end{bmatrix}$.

</details>

**Bậc 4 — Chứng minh & Phân tích**

5. Chứng minh rằng nếu $A$ và $B$ đồng dạng và $A$ khả nghịch thì $B$ cũng khả nghịch, đồng thời $A^{-1}$ và $B^{-1}$ cũng đồng dạng với nhau.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Từ $B = P^{-1} A P$, ta có $\det B = \det A \ne 0$ nên $B$ khả nghịch. Lấy nghịch đảo hai vế: $B^{-1} = (P^{-1} A P)^{-1} = P^{-1} A^{-1} (P^{-1})^{-1} = P^{-1} A^{-1} P$. Vậy $A^{-1}$ và $B^{-1}$ đồng dạng (với cùng ma trận chuyển $P$).

</details>

**Bậc 5 — Thử thách & Mở rộng**

6. Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$. Cả $A$ và $B$ đều có $\det = 0$ và $\operatorname{tr} = 0$, nhưng chúng có đồng dạng không? Tổng quát hơn: có bao nhiêu lớp đồng dạng khác nhau trong tập các ma trận $2 \times 2$ có vết $0$ và định thức $0$?

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Cho $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và $B = \{(1, 1), (1, -2)\}$. Tính $[T]_B = P^{-1}AP$.

<details>
<summary>Đáp án</summary>

$A(1, 1) = (5, 5)$, $A(1, -2) = (2, -4)$. Vậy $[T]_B = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Hai ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ và $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ có đồng dạng không?

<details>
<summary>Đáp án</summary>

Không: vết đều bằng 4 nhưng định thức là 3 và 4. (Ngoài ra $P^{-1}(2I)P = 2I$ với mọi $P$.)

</details>

**Bài tập 3 (vận dụng).** Tìm ma trận chính tắc của phép chiếu vuông góc lên đường $y = x$ và của phép phản xạ qua đường đó.

<details>
<summary>Đáp án</summary>

Chiếu: $\tfrac12 \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. Phản xạ: $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ (khớp Bài 06-02).

</details>

**Bài tập 4 (vận dụng).** Chứng minh: nếu $A' = P^{-1} A P$ thì $A'^k = P^{-1} A^k P$. Dùng Ví dụ 1 để tính $A^{5}$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Các cặp $PP^{-1}$ ở giữa triệt tiêu. $A^5 = P \operatorname{diag}(243, 1) P^{-1} = \begin{bmatrix} 122 & 121 \\ 121 & 122 \end{bmatrix}$.

</details>

**Bài tập 5 (nâng cao).** Chứng minh ma trận phép chiếu ở Ví dụ 2 thoả $A^2 = A$, còn ma trận phản xạ ở Ví dụ 3 thoả $A^2 = I$, chỉ bằng cách nhìn $[T]_B$.

<details>
<summary>Đáp án</summary>

$\operatorname{diag}(1, 0)^2 = \operatorname{diag}(1, 0)$ và $\operatorname{diag}(1, -1)^2 = I$; dùng Bài tập 4 với $k = 2$.

</details>

**Bài tập 6 (cơ bản).** Cho $A = \begin{bmatrix} 1 & 3 \\ 0 & 2 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$. Tính $B = P^{-1} A P$ và kiểm tra $\operatorname{tr}(B) = \operatorname{tr}(A)$, $\det(B) = \det(A)$.

<details markdown="1">
<summary>Đáp án</summary>

$P^{-1} = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix}$. Tính $P^{-1} A P = \begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 6 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$. Cả $A$ và $B$ đều có vết $3$ và định thức $2$.

</details>

**Bài tập 7 (cơ bản).** Hai ma trận $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ có đồng dạng không? Điều này cho thấy gì về vết và định thức?

<details markdown="1">
<summary>Đáp án</summary>

Không: với mọi ma trận khả nghịch $P$, $P^{-1} I P = I \ne A$. Dù $A$ và $B$ cùng vết $2$ và cùng định thức $1$, chúng không đồng dạng; vậy cùng vết và định thức chỉ là điều kiện cần, chưa đủ.

</details>

**Bài tập 8 (vận dụng).** Cho $T : \mathbb{R}^2 \to \mathbb{R}^2$ là phép phản xạ qua đường thẳng $y = 2x$. Dùng cơ sở thích hợp $B = \{(1, 2), (-2, 1)\}$ để viết $[T]_B$, rồi tính ma trận chính tắc $[T]_E = P [T]_B P^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

$T(1, 2) = (1, 2)$ và $T(-2, 1) = (2, -1) = -(-2, 1)$, nên $[T]_B = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$. Với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $P^{-1} = \frac{1}{5}\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$, ta được $[T]_E = \frac{1}{5}\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix}$.

</details>

**Bài tập 9 (vận dụng).** Biết $A = P D P^{-1}$ với $D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$ và $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Tính $A$ và $A^4$ mà không nhân trực tiếp $A$ bốn lần.

<details markdown="1">
<summary>Đáp án</summary>

$P^{-1} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, nên $A = P D P^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Vì $D^4 = \operatorname{diag}(81, 1)$, ta có $A^4 = P D^4 P^{-1} = \begin{bmatrix} 41 & 40 \\ 40 & 41 \end{bmatrix}$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh rằng nếu $A$ và $B$ đồng dạng ($B = P^{-1} A P$) thì $A^T$ và $B^T$ cũng đồng dạng.

<details markdown="1">
<summary>Đáp án</summary>

Lấy chuyển vị hai vế của $B = P^{-1} A P$ được $B^T = P^T A^T (P^{-1})^T = (P^T) A^T (P^T)^{-1}$. Đặt $Q = (P^T)^{-1}$ (khả nghịch) thì $B^T = Q^{-1} A^T Q$, nên $A^T$ và $B^T$ đồng dạng.

</details>

**Bài tập 11 (nâng cao).** Chứng minh quan hệ đồng dạng trên $M_{n \times n}$ là một quan hệ tương đương (phản xạ, đối xứng, bắc cầu), và hai ma trận đồng dạng luôn có cùng hạng.

<details markdown="1">
<summary>Đáp án</summary>

Phản xạ: $A = I^{-1} A I$. Đối xứng: $B = P^{-1} A P \implies A = (P^{-1})^{-1} B P^{-1}$. Bắc cầu: $B = P^{-1} A P$ và $C = Q^{-1} B Q \implies C = (PQ)^{-1} A (PQ)$. Nếu $B = P^{-1} A P$, nhân với ma trận khả nghịch không đổi hạng nên $\operatorname{rank} B = \operatorname{rank}(P^{-1} A P) = \operatorname{rank} A$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trong cơ sở $B$ (cột của $P$): $[T]_B = P^{-1} A P$, và $A = P [T]_B P^{-1}$.
- Ma trận đồng dạng là ma trận của cùng một toán tử trong hai cơ sở; chúng có cùng định thức, vết, hạng.
- Chọn cơ sở phù hợp (hướng được giữ, hướng bị triệt tiêu) làm ma trận thành đường chéo; đây là ý tưởng của chéo hóa ở Chương 9.
</div>
