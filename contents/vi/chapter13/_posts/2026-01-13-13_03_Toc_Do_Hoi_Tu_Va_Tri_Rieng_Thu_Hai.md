---
layout: post
title: "Tốc độ hội tụ và trị riêng thứ hai"
chapter: '13'
order: 3
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Sai số xₖ − π giảm như |λ₂|ᵏ, với λ₂ là trị riêng có môđun lớn thứ hai; khoảng phổ 1 − |λ₂| quyết định chuỗi cần bao nhiêu bước để 'quên' điểm xuất phát."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết $x_k - \pi$ theo các vector riêng của $P$ và chứng minh sai số giảm như $\lvert\lambda_2\rvert^k$;
- tính $P^k$ bằng chéo hóa và ước lượng số bước cần để sai số nhỏ hơn một ngưỡng;
- giải thích khoảng phổ $1 - \lvert\lambda_2\rvert$, thời gian trộn, và cách dùng chuỗi lười để khử chu kỳ.

</div>

## 1. Bài toán mở đầu: Chuỗi nhanh và chuỗi "lì lợm"

Chuỗi thời tiết (Bài 13-01) gần như đạt phân phối dừng chỉ sau $10$ ngày. Ngược lại, xét chuỗi $P = \begin{bmatrix} 0{,}99 & 0{,}01 \\ 0{,}01 & 0{,}99 \end{bmatrix}$ (hai trạng thái gần như đóng băng, rất hiếm khi chuyển qua lại). Cả hai đều đối xứng, nhưng chuỗi này có phân phối dừng $(\tfrac12, \tfrac12)$, và nếu xuất phát từ $(1, 0)$ thì sau $10$ bước nó vẫn kẹt ở khoảng $(0{,}91;\ 0{,}09)$!

**Câu hỏi:** Đại lượng nào của ma trận $P$ quyết định một chuỗi Markov mất bao nhiêu bước để "quên" trạng thái xuất phát và hội tụ về $\pi$?

## 2. Trực giác và Khám phá: Trị riêng thứ hai điều khiển tốc độ tắt dần

Khi khai triển $x_0$ theo các vector riêng của $P$, thành phần ứng với $\lambda_1 = 1$ chính là phân phối dừng $\pi$ (không đổi theo $k$), còn tất cả các thành phần sai số còn lại bị nhân với $\lambda_i^k$. Vì $\lvert\lambda_i\rvert < 1$ ở chuỗi chính quy, chúng tắt dần theo hàm mũ — và thành phần sống dai nhất chính là trị riêng có môđun lớn thứ hai $\lvert\lambda_2\rvert$.

{% include interactive-frame.html path="interactives/chapter13/markov.html?mode=rate&preset=slow" title="Minh hoạ: |λ₂| quyết định tốc độ hội tụ" description="So sánh sai số ‖xₖ − π‖ với |λ₂|ᵏ cho các ma trận khác nhau." height="820px" %}

### Video ngắn: Tốc độ hội tụ và trị riêng thứ hai λ₂

{% include reel.html src="la-1303-markov-convergence-lambda2.mp4" caption="Sai số tắt dần theo |λ₂|ᵏ, hiện tượng cổ chai, chuỗi lười ½(I+P), khe phổ và định lý 7 lần xào bài." %}

## 3. Định nghĩa chính thức và Kết quả chính

Giả sử $P$ chéo hóa được với trị riêng $\lambda_1 = 1 > \lvert\lambda_2\rvert \ge \lvert\lambda_3\rvert \ge \dots$ và vector riêng $v_1 = \pi, v_2, \dots, v_n$. Viết $x_0 = c_1\pi + c_2v_2 + \dots + c_nv_n$. Khi đó (Bài 09-06):

$$
x_k = P^kx_0 = c_1\pi + c_2\lambda_2^kv_2 + \dots + c_n\lambda_n^kv_n.
$$

Với $i \ge 2$: $\mathbf{1}^Tv_i = \mathbf{1}^TPv_i = \lambda_i\mathbf{1}^Tv_i$ (vì $\mathbf{1}^TP = \mathbf{1}^T$), nên $\mathbf{1}^Tv_i = 0$ khi $\lambda_i \neq 1$: các vector riêng khác có tổng thành phần bằng $0$. Lấy tổng các thành phần của $x_0$ được $c_1 = 1$.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tốc độ hội tụ và Khoảng phổ).** Với $P$ chính quy và chéo hóa được, tồn tại hằng số $C$ (phụ thuộc $x_0$) sao cho

$$
\lVert x_k - \pi \rVert \le C\,\lvert\lambda_2\rvert^k \quad\text{với mọi } k.
$$

Số $1 - \lvert\lambda_2\rvert$ gọi là **khoảng phổ** (spectral gap). Khoảng phổ càng lớn, chuỗi hội tụ càng nhanh.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$, nên $\lVert x_k - \pi \rVert \le \sum_{i \ge 2}\lvert c_i\rvert\lvert\lambda_i\rvert^k\lVert v_i \rVert \le \Big(\sum_{i \ge 2}\lvert c_i\rvert\lVert v_i \rVert\Big)\lvert\lambda_2\rvert^k$.
</div>

Nếu $P$ không chéo hóa được, kết luận vẫn đúng với thêm một nhân tử đa thức theo $k$ (dạng Jordan, Bài 09-08), không làm thay đổi tốc độ mũ.

**Thời gian trộn (mixing time) và Chuỗi lười:**
- Số bước để sai số giảm $e$ lần xấp xỉ $1/\ln(1/\lvert\lambda_2\rvert) \approx 1/(1 - \lvert\lambda_2\rvert)$ khi $\lvert\lambda_2\rvert$ gần $1$.
- Nếu có trị riêng khác $1$ mà $\lvert\lambda\rvert = 1$ (như $-1$ ở đường $1 - 2 - 3$), khoảng phổ bằng $0$ và chuỗi không hội tụ. Mẹo thường dùng: thay $P$ bằng **chuỗi lười** $\tfrac12(I + P)$, có cùng phân phối dừng và trị riêng $\tfrac12(1 + \lambda)$, nên $-1$ biến thành $0$.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chuỗi thời tiết).** $P = \begin{bmatrix} 0{,}8 & 0{,}4 \\ 0{,}2 & 0{,}6 \end{bmatrix}$ có $\operatorname{tr} P = 1{,}4$, nên $\lambda_2 = 0{,}4$, với vector riêng $v_2 = (1, -1)$. Từ $x_0 = (1, 0) = \pi + \tfrac13(1, -1)$:

$$
x_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0{,}4^k}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Kiểm tra: $k = 1$ cho $(0{,}8;\ 0{,}2)$, $k = 2$ cho $(0{,}72;\ 0{,}28)$, khớp Bài 13-01. Sai số nhỏ hơn $10^{-6}$ khi $0{,}4^k < 3 \cdot 10^{-6}$, tức $k \ge 14$.

Với cả ma trận:

$$
P^k = \begin{bmatrix} 2/3 & 2/3 \\ 1/3 & 1/3 \end{bmatrix} + 0{,}4^k\begin{bmatrix} 1/3 & -2/3 \\ -1/3 & 2/3 \end{bmatrix}.
$$

Số hạng đầu là $\pi\mathbf{1}^T$, giới hạn của Định lý Perron–Frobenius (Bài 13-02).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải bài toán mở đầu).** Với $P = \begin{bmatrix} 0{,}99 & 0{,}01 \\ 0{,}01 & 0{,}99 \end{bmatrix}$, $\lambda_2 = 0{,}98$ và $x_k = (\tfrac12, \tfrac12) + \tfrac12 \cdot 0{,}98^k(1, -1)$. Sau $10$ bước, $0{,}98^{10} \approx 0{,}82$: $x_{10} \approx (0{,}91;\ 0{,}09)$. Để sai số dưới $1\%$ cần $0{,}98^k < 0{,}02$, tức $k \ge 194$. Khoảng phổ $0{,}02$ rất nhỏ: chuỗi có hai "cụm" gần như tách rời, và việc chuyển giữa hai cụm là nút thắt.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chuỗi $3$ trạng thái có trị riêng thứ hai âm — dao động tắt dần).** Xét ma trận chuyển xác suất (tổng mỗi cột bằng $1$):

$$
P = \begin{bmatrix} 0{,}2 & 0{,}4 & 0{,}4 \\ 0{,}4 & 0{,}2 & 0{,}4 \\ 0{,}4 & 0{,}4 & 0{,}2 \end{bmatrix}.
$$

Vì $P$ đối xứng và có tổng mỗi cột lẫn mỗi hàng đều bằng $1$, phân phối dừng là $\pi = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3})^T$. Quan sát $P = 0{,}4\,\mathbf{1}\mathbf{1}^T - 0{,}2\,I$: với mọi vector $v \perp \mathbf{1}$, ta có $Pv = -0{,}2\,v$. Do đó ba trị riêng của $P$ là $\lambda_1 = 1$ và $\lambda_2 = \lambda_3 = -0{,}2$, với khoảng phổ lớn $1 - \lvert \lambda_2 \rvert = 0{,}8$.

Xuất phát từ $x_0 = (1, 0, 0)^T = \pi + (\tfrac{2}{3}, -\tfrac{1}{3}, -\tfrac{1}{3})^T$, ta được công thức tường minh:

$$
x_k = \begin{bmatrix} 1/3 \\ 1/3 \\ 1/3 \end{bmatrix} + (-0{,}2)^k \begin{bmatrix} 2/3 \\ -1/3 \\ -1/3 \end{bmatrix}.
$$

Tính thử $4$ bước đầu cho thấy sai số $(x_k)_1 - \frac{1}{3}$ **đổi dấu luân phiên** nhưng co lại $5$ lần sau mỗi bước:

| Bước $k$ | Phân phối $x_k$ | Sai số $(x_k)_1 - \frac{1}{3}$ |
|---|---|---|
| $1$ | $(0{,}2000;\; 0{,}4000;\; 0{,}4000)$ | $-0{,}133333$ |
| $2$ | $(0{,}3600;\; 0{,}3200;\; 0{,}3200)$ | $+0{,}026667$ |
| $3$ | $(0{,}3280;\; 0{,}3360;\; 0{,}3360)$ | $-0{,}005333$ |
| $4$ | $(0{,}3344;\; 0{,}3328;\; 0{,}3328)$ | $+0{,}001067$ |

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chuỗi lười tăng tốc hội tụ cho chuỗi gần tuần hoàn).** Xét chuỗi hai trạng thái gần như đổi chỗ qua lại mỗi bước:

$$
P = \begin{bmatrix} 0{,}05 & 0{,}95 \\ 0{,}95 & 0{,}05 \end{bmatrix}.
$$

Trị riêng của $P$ là $\lambda_1 = 1$ và $\lambda_2 = -0{,}9$. Vì $\lvert \lambda_2 \rvert = 0{,}9$ sát $1$, để giảm hệ số sai số xuống dưới $0{,}02$ ta cần $0{,}9^k < 0{,}02 \implies k \ge 38$ bước ($0{,}9^{38} \approx 0{,}01825$).

Nếu thay bằng **chuỗi lười** $P_{\text{lười}} = \frac{1}{2}(I + P) = \begin{bmatrix} 0{,}525 & 0{,}475 \\ 0{,}475 & 0{,}525 \end{bmatrix}$, phân phối dừng $\pi = (\frac{1}{2}, \frac{1}{2})^T$ vẫn giữ nguyên, nhưng trị riêng thứ hai dịch chuyển từ $-0{,}9$ về $\frac{1 + (-0{,}9)}{2} = 0{,}05$. Lúc này chỉ cần $k = 2$ bước là $0{,}05^2 = 0{,}0025 < 0{,}02$ — nhanh hơn gần $19$ lần!
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Những lỗi thường gặp khi tính tốc độ hội tụ Markov:**
- **Chỉ nhìn $\lambda_2$ mà quên trị riêng âm gần $-1$:** tốc độ hội tụ do $\max_{i \ge 2} \lvert \lambda_i \rvert$ (môđun lớn nhất trong các trị riêng khác $1$) quyết định, không chỉ trị riêng dương lớn thứ hai.
- **Nhầm quy ước hàng/cột của $P$:** khi $P$ ngẫu nhiên theo cột, phân phối dừng là vector riêng phải ($P\pi = \pi$) và $x_k = P^k x_0$; khi $P$ ngẫu nhiên theo hàng, phân phối dừng là vector riêng trái ($\pi^T P = \pi^T$).
- **Đánh giá thời gian trộn chỉ từ một bước đầu:** hệ số góc ở $k$ nhỏ còn phụ thuộc độ lớn thành phần ban đầu $c_2$; về dài hạn mới là suy giảm mũ $\lvert \lambda_2 \rvert^k$.
</div>

## 5. Ứng dụng: Xào bài bao nhiêu lần là đủ?

Xào một bộ bài $52$ lá là một chuỗi Markov trên $52!$ hoán vị, với phân phối dừng là phân phối đều. Bayer và Diaconis (1992) phân tích kiểu xào "riffle" (chia đôi rồi đan xen) và chứng minh cần khoảng $7$ lần xào để bộ bài gần với ngẫu nhiên đều; ít hơn thì bộ bài còn giữ rõ dấu vết thứ tự ban đầu. Trong MCMC (Bài 13-02), khoảng phổ của chuỗi quyết định cần chạy bao lâu trước khi lấy mẫu, nên người ta thiết kế các bước chuyển để khoảng phổ lớn.

## 6. Bài tập và mở rộng

**Tầng 1 – Tính toán (Computational).**

1. Cho chuỗi $2$ trạng thái $P = \begin{bmatrix} 0{,}6 & 0{,}2 \\ 0{,}4 & 0{,}8 \end{bmatrix}$. Tìm phân phối dừng $\pi$, trị riêng thứ hai $\lambda_2$ và khoảng phổ $1 - \lvert\lambda_2\rvert$.
2. Với $P$ ở bài tập 1 và trạng thái đầu $x_0 = (1, 0)^T$, tìm công thức tường minh cho $x_k = P^k x_0$ và số bước $k$ nhỏ nhất sao cho $\lvert (x_k)_1 - \frac{1}{3} \rvert < 10^{-3}$.

<details markdown="1">
<summary>Đáp án Tầng 1</summary>

1. Giải $P\pi = \pi$ được $\pi = (\frac{1}{3}, \frac{2}{3})^T$. Từ $\operatorname{tr} P = 1{,}4 = 1 + \lambda_2$ suy ra $\lambda_2 = 0{,}4$. Khoảng phổ là $1 - \lvert\lambda_2\rvert = 0{,}6$.
2. $v_2 = (1, -1)^T$, $x_0 = \pi + \frac{2}{3}v_2 \implies x_k = \begin{bmatrix} 1/3 \\ 2/3 \end{bmatrix} + \frac{2}{3}(0{,}4)^k \begin{bmatrix} 1 \\ -1 \end{bmatrix}$. Cần $\frac{2}{3}(0{,}4)^k < 10^{-3} \iff 0{,}4^k < 0{,}0015 \implies k = 8$.

</details>

**Tầng 2 – Hiểu bản chất (Conceptual).**

3. Chéo hóa $P = \begin{bmatrix} 0{,}5 & 0{,}25 \\ 0{,}5 & 0{,}75 \end{bmatrix}$ để viết $P^k$ dưới dạng $\pi \mathbf{1}^T + \lambda_2^k E_2$.
4. Tìm trị riêng của bước ngẫu nhiên lười $\tfrac12(I + P)$ trên đường $1 - 2 - 3$ và tốc độ hội tụ của nó.
{: start="3"}

<details markdown="1">
<summary>Đáp án Tầng 2</summary>

3. $\lambda_1 = 1$ với $\pi = (1/3, 2/3)^T$, $\lambda_2 = 0{,}25$ với $v_2 = (-1, 1)^T$: $P^k = \frac{1}{3}\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix} + \left(\frac{1}{4}\right)^k \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -2 & 1 \end{bmatrix}$.
4. $P_{\text{đường}}$ có trị riêng $1, 0, -1$, nên chuỗi lười có $1, \tfrac12, 0$. Sai số giảm như $(\tfrac12)^k$.
{: start="3"}

</details>

**Tầng 3 – Phân tích & Chứng minh (Analytical).**

5. Chứng minh với chuỗi hai trạng thái $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$, $\lambda_2 = 1 - a - b$. Khi nào chuỗi hội tụ nhanh nhất?
6. Cho ma trận ngẫu nhiên theo cột $P$ cỡ $3 \times 3$ chéo hóa được với các trị riêng $1, \lambda_2, \lambda_3$ thoả $\lvert\lambda_2\rvert, \lvert\lambda_3\rvert < 1$. Chứng minh $\lim_{k \to \infty} P^k = \pi \mathbf{1}^T$, trong đó $\pi$ là phân phối dừng duy nhất ($P\pi = \pi$, $\mathbf{1}^T\pi = 1$).
{: start="5"}

<details markdown="1">
<summary>Gợi ý Tầng 3</summary>

5. $\operatorname{tr} P = 2 - a - b = 1 + \lambda_2$. Nhanh nhất khi $\lambda_2 = 0$, tức $a + b = 1$: mọi cột của $P$ bằng $\pi$ và chuỗi đạt phân phối dừng chỉ sau một bước!
6. Viết $P = Q \operatorname{diag}(1, \lambda_2, \lambda_3) Q^{-1}$ với cột đầu của $Q$ là $\pi$. Vì $\mathbf{1}^T P = \mathbf{1}^T$ và $\mathbf{1}^T \pi = 1$, hàng đầu của $Q^{-1}$ là $\mathbf{1}^T$. Cho $k \to \infty$, $\lambda_2^k, \lambda_3^k \to 0 \implies P^k \to \pi\mathbf{1}^T$.
{: start="5"}

</details>

**Tầng 4 – So sánh & Phản biện (Comparative).**

7. So sánh chuỗi trên chu trình $4$ đỉnh $P$ (Bài tập 11 bên dưới) với phiên bản "lười" $P_{\text{lười}} = \frac{1}{2}(I + P)$: hai ma trận này có cùng phân phối dừng không, và tại sao chỉ thêm xác suất $50\%$ "đứng yên tại chỗ" lại biến một chuỗi dao động mãi không hội tụ thành chuỗi hội tụ theo tốc độ $(1/2)^k$?
{: start="7"}

<details markdown="1">
<summary>Gợi ý Tầng 4</summary>

7. Cùng phân phối dừng vì $P\pi = \pi \implies \frac{1}{2}(I+P)\pi = \pi$. Phép biến đổi này dịch chuyển phổ từ $\lambda$ sang $\frac{1+\lambda}{2}$, kéo trị riêng $-1$ (gây dao động chu kỳ $2$) về $0$ và làm mọi trị riêng khác $1$ nằm gọn bên trong đĩa $\lvert\lambda\rvert < 1$.
{: start="7"}

</details>

**Tầng 5 – Khám phá & Mở rộng (Exploratory).**

8. Hãy liên hệ khoảng phổ $1 - \lvert\lambda_2\rvert$ với cấu trúc mạng xã hội hoặc đồ thị: tại sao một đồ thị gồm hai "cộng đồng" dày đặc chỉ nối với nhau bằng một cây cầu mảnh lại luôn có $\lambda_2$ rất sát $1$ (khoảng phổ nhỏ, hội tụ chậm)?
{: start="8"}

**Luyện tập thêm.**

9. Với chuỗi cửa hàng $P = \begin{bmatrix} 0{,}7 & 0{,}1 \\ 0{,}3 & 0{,}9 \end{bmatrix}$ và $x_0 = (0{,}5;\ 0{,}5)$, cần bao nhiêu tuần để thị phần của A chênh lệch với giá trị dừng $0{,}25$ ít hơn $0{,}01$?
10. Tính $P^{10}$ cho chuỗi thời tiết bằng công thức của Ví dụ 1 (đến $6$ chữ số thập phân).
11. Tìm tất cả trị riêng của ma trận bước ngẫu nhiên trên chu trình $4$ đỉnh $P = \frac{1}{2}\begin{bmatrix} 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}$, và giải thích vì sao $P^k$ không hội tụ khi $k \to \infty$.
12. Xét bước ngẫu nhiên lười $P_{\text{lười}} = \frac{1}{2}(I + P)$ cho chu trình $4$ đỉnh ở Bài tập 11. Tìm các trị riêng của $P_{\text{lười}}$ và tốc độ hội tụ $\lvert \lambda_2 \rvert$ của nó.
{: start="9"}

<details markdown="1">
<summary>Đáp án và gợi ý (Luyện tập thêm)</summary>

9. $\lambda_2 = 0{,}6$, $(x_k)_1 - 0{,}25 = 0{,}25 \cdot 0{,}6^k < 0{,}01 \implies k \ge 7$.
10. $0{,}4^{10} \approx 1{,}0486 \cdot 10^{-4}$. $P^{10} \approx \begin{bmatrix} 0{,}666702 & 0{,}666597 \\ 0{,}333298 & 0{,}333403 \end{bmatrix}$.
11. Trị riêng là $1, 0, 0, -1$; vì có $\lambda = -1$ với môđun $1$ nên $P^k$ dao động giữa $P$ ($k$ lẻ) và $P^2$ ($k$ chẵn).
12. Các trị riêng của $P_{\text{lười}}$ là $1, \frac{1}{2}, \frac{1}{2}, 0$; hội tụ với tốc độ $(1/2)^k$.
{: start="9"}

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $x_k - \pi = \sum_{i \ge 2}c_i\lambda_i^kv_i$; sai số giảm như $\lvert\lambda_2\rvert^k$.
- Khoảng phổ $1 - \lvert\lambda_2\rvert$; thời gian trộn cỡ $1/(1 - \lvert\lambda_2\rvert)$.
- $P^k = \pi\mathbf{1}^T + \sum_{i \ge 2}\lambda_i^k(\dots)$; tính bằng chéo hóa.
- Trị riêng môđun $1$ khác $1$ ngăn hội tụ; chuỗi lười $\tfrac12(I + P)$ khắc phục.
</div>
