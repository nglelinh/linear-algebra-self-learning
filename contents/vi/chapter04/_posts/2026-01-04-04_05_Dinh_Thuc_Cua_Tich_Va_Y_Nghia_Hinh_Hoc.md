---
layout: post
title: "Định thức của tích và ý nghĩa hình học"
chapter: '04'
order: 5
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "det(AB) = det A · det B, det Aᵀ = det A, và định thức như hệ số co giãn thể tích có dấu của phép biến đổi tuyến tính."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dùng $\det(AB) = \det A \det B$, $\det A^T = \det A$ và $\det A^{-1} = 1/\det A$;
- giải thích các công thức trên bằng hệ số co giãn thể tích;
- tính diện tích ảnh của một hình qua phép biến đổi tuyến tính;
- liên hệ dấu định thức với việc giữ hay đảo định hướng.

</div>

## Ví dụ mở đầu

Lấy $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 3 \\ 0 & 2 \end{bmatrix}$. $\det A = 1$, $\det B = 2$. Phép $x \mapsto ABx$ là làm $B$ trước, rồi $A$. $B$ nhân mọi diện tích lên 2 lần, $A$ giữ nguyên diện tích, nên $AB$ phải nhân diện tích lên $2 \cdot 1 = 2$ lần. Tính trực tiếp: $AB = \begin{bmatrix} 2 & 8 \\ 1 & 5 \end{bmatrix}$, $\det(AB) = 10 - 8 = 2$. Không phải trùng hợp.

## Định thức của tích

<div class="textbook-lemma" markdown="1">
**Bổ đề 1.** Nếu $E$ là ma trận sơ cấp (Bài 3.4) thì $\det(EM) = \det E \cdot \det M$ với mọi $M$ cùng cấp.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $EM$ là $M$ sau một phép biến đổi hàng. Theo Định lý 2 Bài 4.2, $\det(EM) = c \det M$, với $c = -1$ (đổi chỗ hàng), $c$ (nhân hàng với $c$) hoặc $1$ (cộng bội hàng). Lấy $M = I$ thấy $\det E = c$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với $A, B$ vuông cùng cấp, $\det(AB) = \det A \cdot \det B$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $A$ không khả nghịch thì $AB$ cũng không khả nghịch (nếu $AB$ khả nghịch thì $A \cdot B(AB)^{-1} = I$, nên $A$ khả nghịch theo Định lý 3 Bài 3.3), nên cả hai vế bằng 0. Nếu $A$ khả nghịch thì $A = E_1 E_2 \cdots E_k$ là tích các ma trận sơ cấp: Gauss–Jordan cho $F_k \cdots F_1 A = I$ (Bài 3.3), nên $A = F_1^{-1} \cdots F_k^{-1}$, và nghịch đảo của ma trận sơ cấp lại là ma trận sơ cấp (Bài 3.4). Áp dụng Bổ đề 1 nhiều lần:

$$
\det(AB) = \det E_1 \det(E_2 \cdots E_k B) = \dots = \det E_1 \cdots \det E_k \det B,
$$

và cũng theo cách đó $\det A = \det E_1 \cdots \det E_k$.
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả 1.** Nếu $A$ khả nghịch thì $\det(A^{-1}) = 1 / \det A$. Với mọi $P$ khả nghịch, $\det(P^{-1} A P) = \det A$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\det A \det A^{-1} = \det I = 1$. Và $\det(P^{-1}AP) = \det P^{-1} \det A \det P = \det A$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $\det A^T = \det A$. Do đó mọi tính chất theo hàng ở Bài 4.2 cũng đúng theo cột.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $A$ không khả nghịch thì $A^T$ cũng vậy, hai vế bằng 0. Nếu $A = E_1 \cdots E_k$ thì $A^T = E_k^T \cdots E_1^T$. Với từng loại ma trận sơ cấp: ma trận đổi chỗ và ma trận nhân hàng là đối xứng; ma trận cộng bội hàng là tam giác có đường chéo toàn 1, chuyển vị vẫn là tam giác với đường chéo toàn 1. Vậy $\det E^T = \det E$, và theo Định lý 1, $\det A^T = \det A$.
</div>

## Ý nghĩa hình học

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Hệ số co giãn).** Với mọi hình $R$ trong $\mathbb{R}^2$ có diện tích, ảnh $A(R) = \{Ax : x \in R\}$ có diện tích $\lvert \det A \rvert \cdot \operatorname{dt}(R)$. Tương tự với thể tích trong $\mathbb{R}^3$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (phác thảo).** Với hình vuông cạnh $h$ đặt tại điểm $p$, ảnh là hình bình hành dựng trên $hAe_1, hAe_2$ (tịnh tiến theo $Ap$), có diện tích $h^2 \lvert \det A \rvert$ theo Bài 4.1. Phủ $R$ bằng lưới ô vuông nhỏ, ảnh của lưới phủ $A(R)$, và cho $h \to 0$. Định nghĩa chặt chẽ của diện tích thuộc về Giải tích (tích phân bội).
</div>

Bây giờ Định lý 1 có nghĩa rõ ràng: co giãn hai lần liên tiếp thì hệ số nhân với nhau. Định lý về $\det A^{-1}$ nói: phép ngược phải "trả lại" diện tích. Dấu cũng nhân với nhau: hai lần lật (hai phép phản xạ) cho một phép giữ định hướng, đúng như quay là tích của hai phản xạ.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (diện tích elip).** Elip $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} \le 1$ là ảnh của hình tròn đơn vị qua $D = \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}$: nếu $u^2 + v^2 \le 1$ thì $(x, y) = (au, bv)$ thuộc elip. Theo Định lý 3, diện tích elip là $ab \cdot \pi$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (ma trận trực giao).** Nếu $Q^T Q = I$ thì $\det Q^T \det Q = (\det Q)^2 = 1$, nên $\det Q = \pm 1$. Phép quay có $\det = 1$; phép phản xạ qua đường thẳng có $\det = -1$. Cả hai giữ nguyên diện tích, chỉ khác về định hướng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (lũy thừa).** Với $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ ở trên, $\det A^{10} = 1^{10} = 1$, không cần tính $A^{10}$. Phép biến đổi này kéo dài theo một hướng và nén theo hướng khác nhưng diện tích giữ nguyên, nên lặp bao nhiêu lần cũng vậy. Còn với $B$, $\det B^{10} = 2^{10} = 1024$.
</div>

## Ứng dụng: định thức Jacobi và đổi biến tích phân

Một ánh xạ trơn $F : \mathbb{R}^2 \to \mathbb{R}^2$ gần một điểm thì giống phép biến đổi tuyến tính $x \mapsto J x$, với $J$ là ma trận Jacobi (ma trận các đạo hàm riêng). Theo Định lý 3, một ô nhỏ có diện tích $dA$ bị biến thành ô có diện tích xấp xỉ $\lvert \det J \rvert\, dA$. Đó là lý do có thừa số $\lvert \det J \rvert$ trong công thức đổi biến tích phân bội ở khoá Giải tích.

Với toạ độ cực $x = r\cos\theta$, $y = r\sin\theta$:

$$
\det J = \begin{vmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{vmatrix} = r,
$$

nên $dx\,dy = r\, dr\, d\theta$: một ô nhỏ $dr \times d\theta$ ở xa gốc thì to hơn ô gần gốc, tỉ lệ với $r$.

Trong xác suất, mật độ chuẩn nhiều chiều có thừa số $1/\sqrt{\det \Sigma}$, với $\Sigma$ là ma trận hiệp phương sai: $\sqrt{\det \Sigma}$ đo "thể tích" của đám mây dữ liệu (Chương 10).

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter03/bien_doi_luoi.html?mode=compose" title="Minh hoạ: định thức của tích" description="Ghép B rồi A: diện tích nhân det B rồi nhân det A, nên det(AB) = det A · det B." height="640px" %}

### Video ngắn: Định thức là hệ số co giãn diện tích

{% include reel.html src="determinant-area.mp4" caption="Phần hai phép biến đổi liên tiếp, xem từ 1:13: làm B thì diện tích thành 2, làm tiếp A thì nhân thêm 1,5, nên det(AB) = det A · det B. Bản im lặng." %}

## Bài tập

**Bài tập 1 (cơ bản).** Cho $\det A = 3$, $\det B = -2$, cấp 3. Tính $\det(AB)$, $\det(A^T B^2)$, $\det(A^{-1} B)$, $\det(2AB^T)$.

<details>
<summary>Đáp án</summary>

$-6$; $3 \cdot 4 = 12$; $-2/3$; $8 \cdot 3 \cdot (-2) = -48$.

</details>

**Bài tập 2 (cơ bản).** Hình vuông đơn vị biến thành hình gì qua $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$? Diện tích bao nhiêu, định hướng có bị đảo không?

<details>
<summary>Đáp án</summary>

Hình bình hành dựng trên $(1, 3)$ và $(2, 4)$. $\det = -2$: diện tích 2, định hướng bị đảo.

</details>

**Bài tập 3 (vận dụng).** Chứng minh: nếu $A$ cấp $n$ lẻ và $A^T = -A$ thì $\det A = 0$.

<details>
<summary>Đáp án</summary>

$\det A = \det A^T = \det(-A) = (-1)^n \det A = -\det A$.

</details>

**Bài tập 4 (vận dụng).** Có ma trận thực $A$ cấp 3 nào với $A^2 = -I$ không?

<details>
<summary>Đáp án</summary>

Không: $(\det A)^2 = \det(-I) = -1$ là vô lý với số thực. (Với cấp 2 thì có, ví dụ phép quay $90^\circ$.)

</details>

**Bài tập 5 (nâng cao).** Dùng Định lý 3 để tính thể tích khối elipxoit $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} \le 1$.

<details>
<summary>Đáp án</summary>

Ảnh của quả cầu đơn vị (thể tích $\tfrac43 \pi$) qua $\operatorname{diag}(a, b, c)$: thể tích $\tfrac43 \pi abc$.

</details>

## Bài tập tổng hợp Chương 4 (10 bài)

1. Tính định thức $\det\begin{pmatrix} 2 & 1 & 3 \\ 0 & -1 & 4 \\ 0 & 0 & 5 \end{pmatrix}$.
2. Tính diện tích hình bình hành tạo bởi $(2, 1)$ và $(1, 3)$.
3. Tính $\det\begin{pmatrix} 1 & 1 & 1 \\ a & b & c \\ a^2 & b^2 & c^2 \end{pmatrix}$ (định thức Vandermonde).
4. Tính $\det\begin{pmatrix} 1 & 2 & 3 & 4 \\ 2 & 3 & 4 & 1 \\ 3 & 4 & 1 & 2 \\ 4 & 1 & 2 & 3 \end{pmatrix}$.
5. Tìm $m$ để ma trận $\begin{pmatrix} 1 & 2 & 1 \\ 2 & m & 2 \\ 1 & 1 & m \end{pmatrix}$ không khả nghịch.
6. Dùng quy tắc Cramer giải $\begin{cases} 3x + 2y = 7 \\ x - 4y = -7 \end{cases}$.
7. Cho $\det(A) = 3$ với $A$ cỡ $3\times 3$. Tính $\det(2A)$, $\det(A^T A^{-1})$ và $\det(A^4)$.
8. Chứng minh nếu $A$ phản đối xứng cỡ lẻ ($n = 2k+1$) thì $\det(A) = 0$.
9. Tính thể tích hình hộp tạo bởi $(1, 0, 1)$, $(0, 2, 1)$, $(1, 1, 3)$.
10. Cho $A$ khả nghịch cỡ $n\times n$. Chứng minh $\det(\text{adj}(A)) = (\det A)^{n-1}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 4)</summary>

1. $-10$.
2. $\lvert 2\cdot 3 - 1\cdot 1\rvert = 5$.
3. $(b - a)(c - a)(c - b)$.
4. Cộng tất cả các hàng vào hàng 1 rút $10$, rồi khử: $160$.
5. $\det = (m - 4)(m - 1) = 0 \implies m \in \{1, 4\}$.
6. $(x, y) = (1, 2)$.
7. $\det(2A) = 2^3\cdot 3 = 24$; $\det(A^T A^{-1}) = 1$; $\det(A^4) = 81$.
8. $\det(A) = \det(A^T) = \det(-A) = (-1)^n \det(A) = -\det(A) \implies \det(A) = 0$.
9. $\lvert\det\rvert = 5$.
10. Từ $A\,\text{adj}(A) = (\det A)I_n$, lấy $\det$ hai vế: $\det A \cdot \det(\text{adj}(A)) = (\det A)^n$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\det(AB) = \det A \det B$, $\det A^T = \det A$, $\det A^{-1} = 1/\det A$, $\det(P^{-1}AP) = \det A$.
- $x \mapsto Ax$ nhân mọi diện tích (thể tích) với $\lvert \det A \rvert$; dấu cho biết có đảo định hướng hay không.
- Ghép phép biến đổi thì hệ số nhân nhau. Ma trận trực giao có $\det = \pm 1$.
- Định thức Jacobi là hệ số co giãn cục bộ, dùng khi đổi biến tích phân.
</div>
