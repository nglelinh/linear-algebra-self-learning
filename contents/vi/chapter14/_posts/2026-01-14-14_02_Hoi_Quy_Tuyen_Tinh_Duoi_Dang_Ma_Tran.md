---
layout: post
title: "Hồi quy tuyến tính dưới dạng ma trận"
chapter: '14'
order: 2
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Mô hình ŷ = Xw, hàm mất mát MSE, gradient (2/n)Xᵀ(Xw − y), và hai cách tìm w: phương trình chuẩn hoặc hạ gradient, với tốc độ do trị riêng của XᵀX quyết định."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết mô hình hồi quy tuyến tính và hàm mất mát MSE dưới dạng ma trận;
- tính gradient $\nabla L(w) = \tfrac2n X^T(Xw - y)$ và nhận ra nghiệm của $\nabla L = 0$ là phương trình chuẩn;
- chạy hạ gradient, chọn bước học theo trị riêng của $X^TX$ và giải thích vì sao điều kiện số ảnh hưởng tới tốc độ hội tụ.

</div>

## 1. Bài toán mở đầu

Chương 08 đã giải bình phương tối thiểu bằng phương trình chuẩn và QR. Trong học máy, cùng bài toán đó được nhìn như **huấn luyện một mô hình**: chọn tham số $w$ để cực tiểu một hàm mất mát, thường bằng hạ gradient. Lý do là với hàng triệu mẫu và hàng nghìn đặc trưng, hoặc với mô hình phi tuyến (Bài 14-03), không còn công thức đóng dễ tính; nhưng gradient thì luôn tính được.

Dữ liệu minh họa dùng trong bài: bốn điểm $(x, y) = (0, 1), (1, 3), (2, 4), (3, 6)$.

**Câu hỏi:** Làm thế nào viết bài toán hồi quy tuyến tính dưới dạng cực tiểu hóa một hàm mất mát ma trận, và đại số tuyến tính cho ta biết điều gì về tốc độ hội tụ của hạ gradient?

## 2. Trực giác và Khám phá

Hàm mất mát sai số bình phương trung bình (MSE) $L(w) = \tfrac1n\lVert Xw - y \rVert^2$ có đồ thị là một "cái bát" lồi nhiều chiều (dạng toàn phương nửa xác định dương). Đáy của cái bát nằm ở điểm có độ dốc bằng $0$ ($\nabla L(w) = 0$), chính là phương trình chuẩn $X^TXw = X^Ty$.

Thay vì nhảy thẳng xuống đáy bằng nghịch đảo ma trận, thuật toán **hạ gradient** bước từng bước nhỏ ngược chiều dốc tại vị trí hiện tại. Nếu cái bát tròn đều (các trị riêng của Hessian gần bằng nhau), đường đi tiến thẳng về đáy rất nhanh; nếu cái bát bị dẹt như một hẻm núi dài hẹp (số điều kiện $\kappa = \lambda_{\max}/\lambda_{\min}$ lớn), thuật toán sẽ ngoằn ngoèo qua lại hai vách núi và tiến rất chậm.

{% include interactive-frame.html path="interactives/chapter08/binh_phuong_toi_thieu.html?mode=fit" title="Minh hoạ: hồi quy tuyến tính bằng ma trận" description="Kéo các điểm dữ liệu, đổi bậc đa thức, xem nghiệm của XᵀXβ = Xᵀy." height="680px" %}

### Video ngắn: Hồi quy tuyến tính dưới dạng ma trận

{% include reel.html src="la-1402-matrix-linear-regression.mp4" caption="Phương trình chuẩn, Hessian và điều kiện bước học Gradient Descent, chuẩn hóa đặc trưng giảm số điều kiện κ." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa (Mô hình tuyến tính và hàm mất mát MSE).** Với ma trận dữ liệu $X \in \mathbb{R}^{n \times d}$ (Bài 14-01; nếu có hệ số tự do, thêm một cột toàn số $1$) và nhãn $y \in \mathbb{R}^n$, mô hình tuyến tính dự đoán $\hat y = Xw$. **Sai số bình phương trung bình** (MSE) là

$$
L(w) = \frac1n \lVert Xw - y \rVert^2 = \frac1n\left(w^TX^TXw - 2y^TXw + y^Ty\right).
$$
</div>

Đây là một dạng toàn phương của $w$ (Bài 10-03) với ma trận $\tfrac1n X^TX$ nửa xác định dương, nên $L$ lồi và mọi điểm dừng đều là cực tiểu toàn cục.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Gradient và Hessian của MSE).** $\nabla L(w) = \dfrac2n X^T(Xw - y)$ và ma trận Hessian là $H = \dfrac2n X^TX$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với hướng $h$ bất kỳ, $L(w + h) = \tfrac1n\lVert (Xw - y) + Xh \rVert^2 = L(w) + \tfrac2n (Xw - y)^TXh + \tfrac1n \lVert Xh \rVert^2$. Phần tuyến tính theo $h$ là $\big(\tfrac2n X^T(Xw - y)\big)^T h$, nên đó là gradient; phần bậc hai là $\tfrac12 h^T\big(\tfrac2n X^TX\big)h$, cho Hessian $H = \tfrac2n X^TX$. $\blacksquare$
</div>

Đặt $\nabla L = 0$ được $X^TXw = X^Ty$: đúng **phương trình chuẩn** của Bài 08-02. Hai cách nhìn (hình học: chiếu $y$ lên $\operatorname{Col}(X)$; giải tích: gradient bằng $0$) cho cùng một nghiệm.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hội tụ của hạ gradient).** Xuất phát từ $w_0$, xét lặp $w_{k+1} = w_k - \eta\,\nabla L(w_k) = w_k - \frac{2\eta}{n} X^T(Xw_k - y)$ với bước học $\eta > 0$. Gọi $w^{\star}$ là nghiệm, $0 < \lambda_{\min} \le \lambda_{\max}$ là trị riêng của Hessian $H$ (giả sử $X$ có hạng cột đầy đủ). Khi đó $w_{k+1} - w^{\star} = (I - \eta H)(w_k - w^{\star})$, và hạ gradient hội tụ khi và chỉ khi $0 < \eta < 2/\lambda_{\max}$. Sai số giảm ít nhất theo hệ số co $\rho = \max(\lvert 1 - \eta\lambda_{\min}\rvert, \lvert 1 - \eta\lambda_{\max}\rvert)$ mỗi bước.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $\nabla L(w^{\star}) = 0$ và $\nabla L$ tuyến tính afin, $\nabla L(w_k) = H(w_k - w^{\star})$; thay vào công thức lặp được hệ thức đầu. $H$ đối xứng nên chéo hóa trực giao được (Bài 10-02); theo cơ sở trị riêng, mỗi thành phần của sai số nhân với $1 - \eta\lambda_i$ mỗi bước. Dãy tiến về $0$ với mọi điểm đầu khi và chỉ khi $\lvert 1 - \eta\lambda_i \rvert < 1$ với mọi $i$, tức $0 < \eta < 2/\lambda_{\max}$. $\blacksquare$
</div>

Đây là cùng một lập luận như lũy thừa ma trận (Bài 09-06) và chuỗi Markov (Bài 13-03). Chọn tối ưu $\eta = 2/(\lambda_{\min} + \lambda_{\max})$ cho $\rho = \dfrac{\kappa - 1}{\kappa + 1}$ với $\kappa = \lambda_{\max}/\lambda_{\min}$ là số điều kiện của $X^TX$ (Bài 08-05). Đặc trưng có thang đo rất khác nhau làm $\kappa$ lớn và hạ gradient chậm: đó là lý do người ta **chuẩn hóa đặc trưng** trước khi huấn luyện.

**Hạ gradient ngẫu nhiên (SGD).** Khi $n$ rất lớn, mỗi bước chỉ dùng một lô nhỏ $B$ gồm vài chục đến vài trăm hàng của $X$: $\nabla L \approx \tfrac{2}{\lvert B\rvert} X_B^T(X_Bw - y_B)$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nghiệm đóng).** Với cột $1$ và cột $x$ từ bốn điểm dữ liệu:

$$
X = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}, \quad X^TX = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}, \quad X^Ty = \begin{bmatrix} 14 \\ 29 \end{bmatrix}.
$$

Giải được $w = (1{,}1;\ 1{,}6)$, tức $\hat y = 1{,}1 + 1{,}6x$. Phần dư $Xw - y = (0{,}1;\ -0{,}3;\ 0{,}3;\ -0{,}1)$, nên $L(w) = 0{,}2/4 = 0{,}05$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hạ gradient trên dữ liệu mẫu).** Ở đây $n = 4$, $H = \tfrac12 X^TX$ có trị riêng $\lambda = \tfrac12(9 \pm \sqrt{61}) \approx 0{,}595$ và $8{,}405$. Vậy cần $\eta < 2/8{,}405 \approx 0{,}238$.

Với $\eta = 0{,}2$ và $w_0 = 0$: $\nabla L(w_0) = -\tfrac12 X^Ty = (-7;\ -14{,}5)$, nên $w_1 = (1{,}4;\ 2{,}9)$ với $L(w_1) = 7{,}225$ (so với $L(w_0) = 15{,}5$). Sau 10 bước $w_{10} \approx (1{,}002;\ 1{,}601)$ với $L \approx 0{,}0595$; sau khoảng 100 bước $w$ trùng $(1{,}1;\ 1{,}6)$ tới bốn chữ số. Hệ số co $\rho = \max(1 - 0{,}2 \cdot 0{,}595;\ 0{,}2 \cdot 8{,}405 - 1) \approx 0{,}881$.
</div>

## 5. Ứng dụng

**Dự đoán nhiều đầu ra cùng lúc.** Nếu mỗi mẫu có $m$ nhãn (ví dụ dự báo nhiệt độ ở $m$ trạm đo), ta xếp chúng thành ma trận $Y \in \mathbb{R}^{n \times m}$ và tìm $W \in \mathbb{R}^{d \times m}$ cực tiểu $\tfrac1n\lVert XW - Y \rVert_F^2$. Gradient là $\tfrac2n X^T(XW - Y)$, và nghiệm đóng là $W = (X^TX)^{-1}X^TY$: $m$ bài hồi quy độc lập dùng chung một ma trận $X^TX$, chỉ cần phân rã nó một lần (chẳng hạn Cholesky, Bài 10-05). Lớp cuối của nhiều mạng nơ-ron chính là một mô hình như vậy đặt trên các đặc trưng do mạng học được.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho $X = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ và $y = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$. Tính gradient $\nabla L(w)$ tại $w_0 = (0, 0)^T$ và tìm $w_1$ sau một bước hạ gradient với $\eta = 0{,}1$.

<details markdown="1">
<summary>Đáp án</summary>

Với $n = 2$, $\nabla L(0) = \tfrac22 X^T(0 - y) = -X^T y = -\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \begin{bmatrix} -6 \\ -10 \end{bmatrix}$.
Suy ra $w_1 = w_0 - 0{,}1(-6, -10)^T = (0{,}6;\ 1{,}0)^T$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Tại sao khi hai đặc trưng có đơn vị chênh lệch nhau lớn (ví dụ $x_1$ là diện tích nhà tính bằng $\text{m}^2$ từ $50$ đến $200$, còn $x_2$ là số phòng ngủ từ $1$ đến $4$), hạ gradient thường hội tụ chậm hơn nhiều so với khi đã chuẩn hóa hai đặc trưng?

<details markdown="1">
<summary>Đáp án</summary>

Độ chênh lệch thang đo làm một phương của $X^T X$ có trị riêng $\lambda_{\max}$ rất lớn còn phương kia có $\lambda_{\min}$ rất nhỏ, khiến số điều kiện $\kappa = \lambda_{\max}/\lambda_{\min}$ lớn. Khi đó bước học $\eta$ bị kìm bởi $2/\lambda_{\max}$ nên tiến rất chậm dọc theo phương $\lambda_{\min}$ (hệ số co $\rho = \frac{\kappa - 1}{\kappa + 1}$ tiến sát $1$).

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng với bước học tối ưu $\eta^{\star} = \frac{2}{\lambda_{\min} + \lambda_{\max}}$, hệ số co trong Định lý 2 đạt giá trị nhỏ nhất là $\rho^{\star} = \frac{\kappa - 1}{\kappa + 1}$ (với $\kappa = \lambda_{\max}/\lambda_{\min}$).

<details markdown="1">
<summary>Đáp án</summary>

Hàm $f(\eta) = \max(\lvert 1 - \eta\lambda_{\min}\rvert, \lvert 1 - \eta\lambda_{\max}\rvert)$ đạt cực tiểu tại giao điểm của hai nhánh trái dấu $1 - \eta\lambda_{\min} = -(1 - \eta\lambda_{\max}) \iff \eta(\lambda_{\min} + \lambda_{\max}) = 2 \iff \eta^{\star} = \frac{2}{\lambda_{\min} + \lambda_{\max}}$. Thay lại cho $\rho^{\star} = 1 - \frac{2\lambda_{\min}}{\lambda_{\min} + \lambda_{\max}} = \frac{\lambda_{\max} - \lambda_{\min}}{\lambda_{\max} + \lambda_{\min}} = \frac{\kappa - 1}{\kappa + 1}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** So sánh hai phương pháp giải hồi quy tuyến tính: **phương trình chuẩn** ($w = (X^TX)^{-1}X^Ty$) và **hạ gradient** về độ phức tạp tính toán khi $n = 10^6$ mẫu và (a) $d = 20$ đặc trưng, (b) $d = 50\,000$ đặc trưng.

<details markdown="1">
<summary>Đáp án</summary>

- (a) Khi $d = 20$ nhỏ, phương trình chuẩn chỉ tốn $O(nd^2 + d^3)$ — tính $X^TX$ cỡ $20 \times 20$ và giải trong vài mili-giây, chính xác tuyệt đối và nhanh hơn hạ gradient.
- (b) Khi $d = 50\,000$ rất lớn, lập và nghịch đảo ma trận $X^TX$ cỡ $50\,000 \times 50\,000$ tốn $O(d^3) \sim 10^{14}$ phép tính và hàng chục GB RAM, bất khả thi. Hạ gradient (đặc biệt SGD theo lô) chỉ tốn $O(|B| d)$ mỗi bước, chạy rất nhẹ và mở rộng được.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Trong thực tế huấn luyện mạng nơ-ron, ngoài hạ gradient thuần túy, người ta hay thêm **động lượng** (momentum): $v_{k+1} = \beta v_k - \eta \nabla L(w_k)$, $w_{k+1} = w_k + v_{k+1}$. Hãy thử hình dung trong cái bát hẹp dài ($\kappa$ lớn), số hạng động lượng giúp triệt tiêu dao động ngang và tăng tốc dọc theo đáy hẻm núi như thế nào.

---

**Luyện tập thêm.** Các bài tập dưới đây giúp củng cố tính toán gradient, điều kiện hội tụ, hiệu chỉnh ridge và SGD.

**Bài tập 1.** Với dữ liệu Ví dụ 1, kiểm tra rằng $X^T(Xw - y) = 0$ tại $w = (1{,}1;\ 1{,}6)$, và giải thích ý nghĩa hình học.

<details>
<summary>Đáp án</summary>

$r = Xw - y = (0{,}1;\ -0{,}3;\ 0{,}3;\ -0{,}1)$. Tổng các thành phần $= 0$; $0 \cdot 0{,}1 + 1 \cdot (-0{,}3) + 2 \cdot 0{,}3 + 3 \cdot (-0{,}1) = 0$. Phần dư vuông góc với cả hai cột của $X$, tức $Xw$ là hình chiếu của $y$ lên $\operatorname{Col}(X)$.

</details>

**Bài tập 2.** Với $H$ của Ví dụ 2, điều gì xảy ra khi chạy hạ gradient với $\eta = 0{,}25$? Bước học nào cho tốc độ tốt nhất, và hệ số co khi đó là bao nhiêu?

<details>
<summary>Đáp án</summary>

$\eta = 0{,}25 > 0{,}238$: $\lvert 1 - 0{,}25 \cdot 8{,}405 \rvert \approx 1{,}10 > 1$, thành phần theo vector riêng của $\lambda_{\max}$ dao động và lớn dần, thuật toán phân kỳ. Tốt nhất $\eta = 2/(0{,}595 + 8{,}405) = 2/9 \approx 0{,}222$, với $\rho = (8{,}405 - 0{,}595)/9 \approx 0{,}868$.

</details>

**Bài tập 3.** Thêm hiệu chỉnh ridge: $L_\lambda(w) = \tfrac1n\lVert Xw - y \rVert^2 + \lambda \lVert w \rVert^2$. Tính gradient và nghiệm, rồi so với Bài 08-05.

<details>
<summary>Đáp án</summary>

$\nabla L_\lambda = \tfrac2n X^T(Xw - y) + 2\lambda w$. Cho bằng $0$: $(X^TX + n\lambda I)w = X^Ty$. Đây là hồi quy ridge với tham số $n\lambda$; Hessian $\tfrac2n X^TX + 2\lambda I$ có mọi trị riêng tăng thêm $2\lambda$, nên số điều kiện giảm và hạ gradient nhanh hơn.

</details>

**Bài tập 4 (lập trình).** Viết hạ gradient bằng NumPy cho dữ liệu Ví dụ 1, chạy với $\eta = 0{,}05$; $0{,}2$; $0{,}25$ và vẽ $L(w_k)$ theo $k$ (trục tung thang log).

<details>
<summary>Đáp án</summary>

`for k in range(K): w -= eta * 2/n * X.T @ (X @ w - y)`. Với $0{,}05$ hội tụ chậm ($\rho \approx 0{,}97$); với $0{,}2$ khoảng 100 bước; với $0{,}25$ đồ thị tăng vọt (phân kỳ). Trên thang log, phần đuôi gần như một đường thẳng với độ dốc $2\log\rho$ (vì $L - L^{\star}$ tỷ lệ với bình phương sai số).

</details>

### Bài tập rèn luyện thêm: Hồi quy tuyến tính dạng ma trận (10 bài)

1. Viết mô hình $y_i = w_0 + w_1 x_i + \varepsilon_i$ ($i = 1, \dots, n$) dưới dạng ma trận $y = Xw + \varepsilon$.
2. Cho 3 điểm $(1, 3), (2, 5), (3, 7)$. Viết $X, y$ và giải $w = (X^T X)^{-1} X^T y$.
3. Chứng minh ma trận mũ (hat matrix) $H = X(X^T X)^{-1} X^T$ thoả $\text{tr}(H) = p$ (với $p$ là số cột độc lập tuyến tính của $X$).
4. Viết công thức nghiệm hồi quy đa thức bậc $2$ bằng cách mở rộng các cột của $X$.
5. Tại sao thêm hệ số điều chuẩn $\lambda \lVert w\rVert^2$ (Ridge) lại giúp giảm overfitting khi dữ liệu có đa cộng tuyến?
6. Tính đạo hàm theo $w$ của hàm mất mát có trọng số $\tfrac{1}{2}(Xw - y)^T W (Xw - y)$ (với $W$ đối xứng).
7. Suy ra nghiệm đóng cho hồi quy có trọng số ở bài 6.
8. Trong hồi quy với $n = 1000$ mẫu và $d = 50\,000$ đặc trưng ($d \gg n$), công thức $(X^T X)^{-1}X^T y$ có giải trực tiếp được không? Vì sao?
9. Chứng minh $R^2 = 1 - \dfrac{\lVert y - \hat{y}\rVert^2}{\lVert y - \bar{y}\rVert^2} \in [0, 1]$ khi mô hình có hệ số chặn $w_0$.
10. Viết phương trình cập nhật Stochastic Gradient Descent (SGD) cho 1 mẫu dữ liệu $(x_i, y_i)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

1. $X$ cỡ $n\times 2$ có cột đầu toàn số $1$, cột hai là $x$.
2. $w_0 = 1, w_1 = 2$ (khớp chính xác $y = 2x + 1$).
3. $\text{tr}(X(X^TX)^{-1}X^T) = \text{tr}((X^TX)^{-1}X^T X) = \text{tr}(I_p) = p$.
4. Thêm cột $x_i^2$ vào $X$.
5. Tránh $X^T X$ suy biến và co nhỏ các trọng số lớn bất thường.
6. $X^T W (Xw - y)$.
7. $\hat{w} = (X^T W X)^{-1} X^T W y$.
8. Không, vì $X^T X$ có hạng tối đa $n < d$ nên suy biến; dùng Ridge hoặc nghiệm chuẩn tối thiểu $X^T(XX^T)^{-1}y$.
9. Theo định lý Pythagoras trong không gian vector đã quy tâm.
10. $w \leftarrow w - \eta (x_i^T w - y_i) x_i$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hồi quy tuyến tính: $\hat y = Xw$, $L(w) = \tfrac1n\lVert Xw - y \rVert^2$, một dạng toàn phương lồi.
- $\nabla L = \tfrac2n X^T(Xw - y)$; $\nabla L = 0$ chính là phương trình chuẩn.
- Hạ gradient: sai số nhân với $I - \eta H$ mỗi bước; hội tụ khi $\eta < 2/\lambda_{\max}$, tốc độ do số điều kiện $\kappa$ quyết định.
- Nhiều đầu ra: $W = (X^TX)^{-1}X^TY$, dùng chung một phân rã.
</div>
