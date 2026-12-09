---
layout: post
title: "Hệ phương trình vi phân tuyến tính x′ = Ax"
chapter: '09'
order: 7
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Giải x′ = Ax bằng vector riêng: x(t) = Σ cᵢ e^{λᵢt} vᵢ; phân loại điểm cân bằng (nút, yên ngựa, xoáy, tâm) theo trị riêng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải hệ $x' = Ax$ với $A$ chéo hoá được bằng công thức $x(t) = \sum c_ie^{\lambda_it}v_i$;
- tìm các hệ số $c_i$ từ điều kiện đầu và viết $e^{At} = Pe^{Dt}P^{-1}$;
- phân loại điểm cân bằng $x = 0$ của hệ $2 \times 2$ (nút, yên ngựa, xoáy, tâm) và tính ổn định theo trị riêng.

</div>

## 1. Bài toán mở đầu

Hai phòng thông nhau có nhiệt độ (chênh lệch so với ngoài trời) là $x_1(t)$ và $x_2(t)$. Mỗi phòng mất nhiệt ra ngoài và trao đổi nhiệt với phòng kia theo hệ phương trình:

$$
x_1' = -2x_1 + x_2, \qquad x_2' = x_1 - 2x_2, \qquad\text{tức}\qquad x' = Ax,\ A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}.
$$

**Câu hỏi:** Hai phương trình này ràng buộc lẫn nhau nên không thể giải rời từng ẩn $x_1, x_2$ ngay; làm thế nào tách rời chúng như một phương trình vô hướng $y' = \lambda y$ có nghiệm quen thuộc $y(t) = ce^{\lambda t}$?

Nếu chuyển sang toạ độ riêng của $A$ (Bài 09-04), hệ ràng buộc tức thì tách thành hai phương trình vô hướng độc lập $y_1' = \lambda_1 y_1$ và $y_2' = \lambda_2 y_2$. Khi đổi ngược về biến ban đầu, nghiệm tổng quát chính là tổ hợp tuyến tính của các hàm mũ $e^{\lambda_i t} v_i$.

## 2. Trực giác và Khám phá

### Bức tranh pha của hệ $2 \times 2$

Điểm $x = 0$ luôn là điểm cân bằng của $x' = Ax$. Với $A$ cỡ $2 \times 2$, hình dáng các quỹ đạo quanh gốc toạ độ (bức tranh pha) được quyết định trọn vẹn bởi hai trị riêng:

- **Hai trị riêng thực cùng dấu âm**: *nút ổn định*. Mọi quỹ đạo đi vào $0$, cuối cùng tiếp xúc với hướng của trị riêng có $\lvert\lambda\rvert$ nhỏ hơn (chậm tắt hơn).
- **Hai trị riêng thực cùng dấu dương**: *nút không ổn định*, các quỹ đạo đi ra xa gốc.
- **Hai trị riêng thực trái dấu**: *điểm yên ngựa*. Quỹ đạo đi vào dọc theo hướng của trị riêng âm và vọt ra dọc theo hướng của trị riêng dương; hầu hết nghiệm tiến ra vô cùng.
- **Cặp phức $a \pm bi$, $a < 0$**: *xoáy ổn định*, quỹ đạo xoắn ốc vào $0$ (dao động tắt dần, Bài 09-05).
- **Cặp phức $a \pm bi$, $a > 0$**: *xoáy không ổn định*.
- **Cặp thuần ảo $\pm bi$**: *tâm*, quỹ đạo là các elip khép kín (dao động không tắt).

### Tương tác: Bức tranh pha của x′ = Ax

{% include interactive-frame.html path="interactives/chapter09/pha.html?preset=saddle" title="Minh hoạ: bức tranh pha của x′ = Ax" description="Chọn nút, yên ngựa, xoáy, tâm; bấm vào hình để thả điểm ban đầu." height="640px" %}

### Video ngắn: Hệ phương trình vi phân tuyến tính x′ = Ax và bức tranh pha

{% include reel.html
   src="la-0907-linear-odes.mp4"
   caption="Tách hệ trao đổi nhiệt ghép đôi bằng vector riêng, bốn bức tranh pha quanh gốc tọa độ, hàm mũ ma trận eᴬᵗ, lò xo giảm chấn và điều kiện ổn định Re(λ) < 0." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Nghiệm bằng vector riêng).** Nếu $Av = \lambda v$ thì $x(t) = e^{\lambda t}v$ là nghiệm của $x' = Ax$. Nếu $A$ chéo hoá được với các cặp riêng $(\lambda_i, v_i)$, mọi nghiệm có dạng

$$
x(t) = c_1e^{\lambda_1t}v_1 + \dots + c_ne^{\lambda_nt}v_n,
$$

với các hằng số $c_i$ xác định bởi $x(0) = c_1v_1 + \dots + c_nv_n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\frac{d}{dt}(e^{\lambda t}v) = \lambda e^{\lambda t}v = e^{\lambda t}Av = A(e^{\lambda t}v)$. Tổ hợp tuyến tính của các nghiệm là nghiệm. Ngược lại, cho nghiệm $x(t)$, đặt $y = P^{-1}x$; khi đó $y' = P^{-1}APy = Dy$, tức $y_i' = \lambda_iy_i$, nên $y_i = c_ie^{\lambda_it}$ và $x = Py$ có đúng dạng trên.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm mũ ma trận).** Với phương trình vô hướng, nghiệm là $x(t) = e^{at}x(0)$. Với hệ $x' = Ax$, ta định nghĩa

$$
e^{At} = I + At + \frac{(At)^2}{2!} + \frac{(At)^3}{3!} + \cdots.
$$

Chuỗi này luôn hội tụ, và $x(t) = e^{At}x(0)$ là nghiệm duy nhất của $x' = Ax$ với điều kiện đầu cho trước. Nếu $A = PDP^{-1}$ thì $(At)^k = PD^kt^kP^{-1}$, nên

$$
e^{At} = Pe^{Dt}P^{-1}, \qquad e^{Dt} = \operatorname{diag}(e^{\lambda_1t}, \dots, e^{\lambda_nt}).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Ổn định).** Mọi nghiệm của $x' = Ax$ tiến về $0$ khi $t \to \infty$ khi và chỉ khi mọi trị riêng của $A$ có phần thực âm ($\operatorname{Re} \lambda_i < 0$).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp chéo hoá được).** Với $\lambda = a + bi$, $\lvert e^{\lambda t} \rvert = e^{at}$, tiến về $0$ khi và chỉ khi $a < 0$. Nếu mọi phần thực âm, mọi số hạng $c_ie^{\lambda_it}v_i$ tiến về $0$. Nếu một trị riêng có phần thực $\ge 0$, nghiệm $e^{\lambda t}v$ (hoặc phần thực của nó) không tiến về $0$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**So sánh hệ rời rạc và hệ liên tục.** Với hệ rời rạc $x_{k+1} = Ax_k$ (Bài 09-06), điều kiện ổn định là $\lvert\lambda_i\rvert < 1$ (bên trong đĩa đơn vị); với hệ liên tục $x' = Ax$, điều kiện là $\operatorname{Re}\lambda_i < 0$ (nửa mặt phẳng trái). Hai điều kiện khớp nhau qua ánh xạ mũ: $e^{\lambda}$ có môđun nhỏ hơn $1$ đúng khi $\operatorname{Re}\lambda < 0$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán trao đổi nhiệt hai phòng).** Ma trận $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ có trị riêng $-1$ với $v_1 = (1, 1)$ và $-3$ với $v_2 = (1, -1)$. Với $x(0) = (3, 1)$: $c_1(1,1) + c_2(1,-1) = (3, 1)$ cho $c_1 = 2$, $c_2 = 1$. Vậy

$$
x(t) = 2e^{-t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{-3t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Hiệu nhiệt độ hai phòng $x_1 - x_2 = 2e^{-3t}$ tắt nhanh; nhiệt độ trung bình $\tfrac12(x_1 + x_2) = 2e^{-t}$ giảm chậm hơn. Sau ít phút hai phòng gần như cùng nhiệt độ, rồi cùng nguội dần về $0$ dọc theo hướng $(1, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính $e^{At}$ qua chéo hoá).** Với $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, ta có $p_A(\lambda) = \lambda^2 + 3\lambda + 2 = (\lambda + 1)(\lambda + 2)$, cho $\lambda_1 = -1$ ($v_1 = (1, -1)$) và $\lambda_2 = -2$ ($v_2 = (1, -2)$). Đặt $P = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}$, $P^{-1} = \begin{bmatrix} 2 & 1 \\ -1 & -1 \end{bmatrix}$, ta thu được

$$
e^{At} = P\begin{bmatrix} e^{-t} & 0 \\ 0 & e^{-2t} \end{bmatrix}P^{-1} = \begin{bmatrix} 2e^{-t} - e^{-2t} & e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t} \end{bmatrix}.
$$

Thử lại tại $t = 0$: $e^{A\cdot 0} = I$, và cả hai trị riêng đều âm nên gốc toạ độ là một nút ổn định.
</div>

## 5. Ứng dụng

**Lò xo có giảm chấn.** Một vật nặng gắn lò xo có giảm chấn thoả $y'' + 2\zeta y' + y = 0$. Đặt $x = (y, y')$ được $x' = \begin{bmatrix} 0 & 1 \\ -1 & -2\zeta \end{bmatrix}x$, với trị riêng $-\zeta \pm \sqrt{\zeta^2 - 1}$. Khi $\zeta = 0$: tâm (dao động mãi); $0 < \zeta < 1$: xoáy ổn định (dao động tắt dần, như giảm xóc ô tô hơi mềm); $\zeta > 1$: nút ổn định (trở về cân bằng không dao động, như cánh cửa có tay đẩy hơi). Kỹ sư thiết kế giảm xóc chọn $\zeta$ gần $1$ (giảm chấn tới hạn) để vật về cân bằng nhanh nhất mà không nảy.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Giải bài toán giá trị ban đầu $x' = \begin{bmatrix} -1 & 0 \\ 2 & -3 \end{bmatrix}x$ với $x(0) = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$, và phân loại điểm cân bằng $x = 0$.
2. Phân loại điểm cân bằng $x = 0$ của hệ $x' = Ax$ với (a) $A = \begin{bmatrix} -2 & 3 \\ -3 & -2 \end{bmatrix}$; (b) $A = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$; (c) $A = \begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Ma trận tam giác dưới nên trị riêng là $\lambda_1 = -1$ ($v_1 = (1, 1)$) và $\lambda_2 = -3$ ($v_2 = (0, 1)$). Phân tích $x(0) = 2v_1 + 3v_2$, suy ra
   $$x(t) = 2e^{-t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 3e^{-3t}\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 2e^{-t} \\ 2e^{-t} + 3e^{-3t} \end{bmatrix}.$$
   Hai trị riêng thực âm: nút ổn định.
2. (a) $\lambda = -2 \pm 3i$: xoáy ổn định. (b) $\lambda^2 - 3\lambda - 4 = 0 \implies \lambda = 4, -1$: điểm yên ngựa (không ổn định). (c) $\lambda = \pm 2i$: tâm.

</details>

### Bậc 2: Hiểu khái niệm

3. Tại sao trong hệ nút ổn định có hai trị riêng âm khác nhau (như $\lambda_1 = -1$ và $\lambda_2 = -3$ ở Ví dụ 1), hầu hết mọi quỹ đạo khi đi vào gốc $0$ đều tiếp xúc với hướng của $\lambda_1 = -1$ thay vì $\lambda_2 = -3$?
4. Nếu hệ $x' = Ax$ có điểm cân bằng $x = 0$ là một *tâm* (cặp trị riêng thuần ảo $\pm bi$), điều gì xảy ra nếu ta thêm một lực ma sát rất nhỏ vào hệ (tức làm phần thực dịch từ $0$ sang $-\varepsilon < 0$)?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Vì khi $t \to +\infty$, thừa số $e^{-3t}$ tắt nhanh gấp bội so với $e^{-t}$ ($e^{-3t}/e^{-t} = e^{-2t} \to 0$). Do đó khi $c_1 \ne 0$, số hạng $c_1 e^{-t} v_1$ áp đảo hoàn toàn, kéo quỹ đạo tiếp xúc với phương $v_1$ (hướng ứng với trị riêng có $\lvert\lambda\rvert$ nhỏ hơn).
4. Khi $\operatorname{Re}\lambda$ dịch từ $0$ sang $-\varepsilon < 0$, các elip khép kín lập tức mở ra thành đường xoắn ốc đi vào gốc: *tâm* biến thành *xoáy ổn định*. Về mặt vật lý, điểm tâm rất nhạy với nhiễu loạn (không bền cấu trúc).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng với ma trận $A$ bất kỳ, $\det(e^{At}) = e^{(\operatorname{tr} A)t}$ (gợi ý: chứng minh trước cho trường hợp $A$ chéo hoá được).
6. Cho $A$ là ma trận phản đối xứng $A^T = -A$. Chứng minh rằng với mọi nghiệm $x(t)$ của $x' = Ax$, độ dài $\lVert x(t) \rVert$ luôn không đổi theo thời gian $t$ (tức quỹ đạo nằm trên mặt cầu $\lVert x(t) \rVert = \lVert x(0) \rVert$).

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Khi $A = PDP^{-1}$, ta có $e^{At} = Pe^{Dt}P^{-1}$, nên $\det(e^{At}) = \det(e^{Dt}) = \prod_{i=1}^n e^{\lambda_i t} = e^{(\sum \lambda_i)t} = e^{(\operatorname{tr} A)t}$.
6. Tính đạo hàm của bình phương độ dài:
   $$\frac{d}{dt}\lVert x(t) \rVert^2 = \frac{d}{dt}(x^T x) = (x')^T x + x^T x' = (Ax)^T x + x^T (Ax) = x^T(A^T + A)x = 0$$
   vì $A^T + A = 0$. Do đó $\lVert x(t) \rVert^2$ là hằng số.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Bạn Lan giải hệ $x' = Ax$ với $\operatorname{tr} A = -4$ và $\det A = -5$. Không tính trị riêng, Lan nói: *"Vì $\operatorname{tr} A < 0$, điểm cân bằng $x = 0$ chắc chắn ổn định!"* Nhận định này đúng hay sai? Tại sao?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Nhận định của Lan **sai**. Tổng hai trị riêng âm ($\lambda_1 + \lambda_2 = -4 < 0$) chưa đủ bảo đảm cả hai cùng âm! Vì $\det A = \lambda_1 \lambda_2 = -5 < 0$, hai trị riêng phải thực và **trái dấu** (cụ thể là $1$ và $-5$). Do có trị riêng dương $\lambda_1 = 1$, gốc toạ độ là một **điểm yên ngựa** (không ổn định). Điều kiện cần và đủ cho hệ $2 \times 2$ ổn định là cả $\operatorname{tr} A < 0$ **và** $\det A > 0$.

</details>

### Bậc 5: Khám phá mở rộng

8. Xét bài toán con lắc đơn không ma sát tuyến tính hoá $y'' + \omega^2 y = 0$ và hệ có ma sát tuyến tính $y'' + 2\zeta \omega y' + \omega^2 y = 0$. Hãy thử biểu diễn quỹ đạo $(y(t), y'(t))$ trên mặt phẳng pha, và khám phá xem tại sao giá trị tới hạn $\zeta = 1$ (khi hai trị riêng chập lại thành nghiệm kép $-\omega$) lại đánh dấu ranh giới giữa chuyển động dao động (xoáy) và chuyển động không dao động (nút).

**Luyện tập thêm.**

**Bài tập 1.** Giải $x' = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}x$, $x(0) = (2, 0)$. Phân loại điểm cân bằng.

<details>
<summary>Đáp án</summary>

Trị riêng $3$ với $(1, 1)$ và $-1$ với $(1, -1)$. $x(0) = (1,1) + (1,-1)$, nên $x(t) = e^{3t}(1, 1) + e^{-t}(1, -1)$. Hai trị riêng trái dấu: điểm yên ngựa, không ổn định.

</details>

**Bài tập 2.** Phân loại điểm cân bằng của $x' = Ax$ với (a) $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$; (b) $A = \begin{bmatrix} -1 & -2 \\ 2 & -1 \end{bmatrix}$; (c) $A = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

(a) $\lambda^2 + 4 = 0$, $\lambda = \pm 2i$: tâm. (b) $\lambda = -1 \pm 2i$: xoáy ổn định. (c) $\lambda = 3, 1$: nút không ổn định.

</details>

**Bài tập 3.** Tính $e^{At}$ với $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

$P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $P^{-1} = \tfrac12 P$, $e^{At} = \tfrac{1}{2}\begin{bmatrix} e^{-t} + e^{-3t} & e^{-t} - e^{-3t} \\ e^{-t} - e^{-3t} & e^{-t} + e^{-3t} \end{bmatrix}$.

</details>

**Bài tập 4.** Với ma trận $2 \times 2$, chứng minh: $x = 0$ ổn định (mọi nghiệm về $0$) khi và chỉ khi $\operatorname{tr} A < 0$ và $\det A > 0$.

<details>
<summary>Đáp án</summary>

Nếu hai trị riêng thực: cả hai âm $\iff$ tổng âm và tích dương. Nếu cặp phức $a \pm bi$: tích $a^2 + b^2 > 0$ luôn đúng, và tổng $2a < 0 \iff a < 0$. Trong cả hai trường hợp, điều kiện là $\operatorname{tr} A < 0$, $\det A > 0$.

</details>

**Bài tập 5 (nâng cao).** Với $\zeta = 1$ trong phần Ứng dụng, ma trận có trị riêng kép $-1$ và không chéo hoá được. Kiểm tra $y(t) = te^{-t}$ là nghiệm của $y'' + 2y' + y = 0$.

<details>
<summary>Đáp án</summary>

$y' = (1 - t)e^{-t}$, $y'' = (t - 2)e^{-t}$. Tổng $y'' + 2y' + y = (t - 2 + 2 - 2t + t)e^{-t} = 0$. Số hạng $te^{-t}$ xuất hiện vì ma trận không chéo hoá được (khối Jordan, Bài 09-08).

</details>

**Bài tập 6.** Giải hệ $x' = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} x$ với $x(0) = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$, và phân loại điểm cân bằng $x = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Trị riêng $\lambda_1 = 5$ với $v_1 = (1, 1)$ và $\lambda_2 = 2$ với $v_2 = (1, -2)$. Phân tích $x(0) = 2v_1 + v_2$, suy ra
$$x(t) = 2e^{5t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{2t}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2e^{5t} + e^{2t} \\ 2e^{5t} - 2e^{2t} \end{bmatrix}.$$
Vì cả hai trị riêng đều thực và dương, $x = 0$ là nút không ổn định.

</details>

**Bài tập 7.** Phân loại điểm cân bằng tại gốc toạ độ của hệ $x' = Ax$ trong các trường hợp:
(a) $A = \begin{bmatrix} -3 & 1 \\ 0 & -2 \end{bmatrix}$; (b) $A = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}$; (c) $A = \begin{bmatrix} 1 & 4 \\ 2 & -1 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

(a) $\lambda = -3, -2$ (thực, cùng âm): nút ổn định.
(b) $\lambda = 2 \pm i$ (phức, phần thực dương): xoáy không ổn định.
(c) $\lambda = \pm 3$ (thực, trái dấu): điểm yên ngựa (không ổn định).

</details>

**Bài tập 8.** Tính $e^{At}$ với $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và kiểm tra trực tiếp $\frac{d}{dt}(e^{At}) = A e^{At}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A^2 = -I$, $A^3 = -A$, $A^4 = I$, khai triển Taylor của $e^{At}$ tách thành phần $\cos t$ và $\sin t$:
$$e^{At} = I\cos t + A\sin t = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}.$$
Lấy đạo hàm theo $t$: $\frac{d}{dt}(e^{At}) = \begin{bmatrix} -\sin t & -\cos t \\ \cos t & -\sin t \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix} = A e^{At}$.

</details>

**Bài tập 9.** Đưa phương trình vi phân bậc hai $y'' - 5y' + 6y = 0$ về hệ bậc nhất $x' = Ax$ với $x = (y, y')^T$, rồi giải bằng trị riêng và vector riêng.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $x' = \begin{bmatrix} 0 & 1 \\ -6 & 5 \end{bmatrix}x$. Đa thức đặc trưng $\lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$, cho $\lambda_1 = 2$ với $v_1 = (1, 2)$ và $\lambda_2 = 3$ với $v_2 = (1, 3)$. Nghiệm tổng quát là $x(t) = c_1 e^{2t}(1, 2) + c_2 e^{3t}(1, 3)$, tức $y(t) = c_1 e^{2t} + c_2 e^{3t}$.

</details>

**Bài tập 10.** Tìm tất cả các giá trị thực của $k$ sao cho gốc toạ độ của hệ $x' = \begin{bmatrix} -2 & k \\ 1 & -3 \end{bmatrix}x$ ổn định tiệm cận (mọi nghiệm đều tiến về $0$ khi $t \to \infty$).

<details markdown="1">
<summary>Đáp án</summary>

Theo tiêu chuẩn ổn định cho ma trận $2 \times 2$, cần $\operatorname{tr} A < 0$ và $\det A > 0$. Ở đây $\operatorname{tr} A = -5 < 0$ luôn thoả, còn $\det A = 6 - k > 0 \iff k < 6$. Vậy điều kiện là $k < 6$.

</details>

**Bài tập 11 (nâng cao).** Với $A$ chéo hoá được, chứng minh $e^{A(t+s)} = e^{At}e^{As}$ với mọi $t, s \in \mathbb{R}$, và suy ra $e^{At}$ luôn khả nghịch với nghịch đảo là $e^{-At}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó $e^{At} = Pe^{Dt}P^{-1}$ và
$$e^{At}e^{As} = Pe^{Dt}P^{-1}Pe^{Ds}P^{-1} = Pe^{Dt}e^{Ds}P^{-1} = Pe^{D(t+s)}P^{-1} = e^{A(t+s)}$$
vì $e^{\lambda_i t}e^{\lambda_i s} = e^{\lambda_i(t+s)}$. Thay $s = -t$ được $e^{At}e^{-At} = e^{A \cdot 0} = I$, nên $(e^{At})^{-1} = e^{-At}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $Av = \lambda v$ cho nghiệm $e^{\lambda t}v$ của $x' = Ax$; với $A$ chéo hoá được, $x(t) = \sum c_ie^{\lambda_it}v_i$, các $c_i$ là toạ độ của $x(0)$ theo cơ sở vector riêng.
- $x(t) = e^{At}x(0)$ với $e^{At} = Pe^{Dt}P^{-1}$.
- Hệ $2 \times 2$: nút (thực cùng dấu), yên ngựa (thực trái dấu), xoáy (phức), tâm (thuần ảo).
- Ổn định $\iff$ mọi $\operatorname{Re}\lambda_i < 0$; với $2 \times 2$: $\operatorname{tr} A < 0$ và $\det A > 0$.
</div>
