---
layout: post
title: "Phép chiếu phối cảnh và camera"
chapter: '12'
order: 3
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Camera lỗ kim chiếu (x, y, z) thành (fx/z, fy/z); viết phép chiếu bằng ma trận 3×4 trong toạ độ thuần nhất, ma trận nội tại K và điểm tụ của các đường song song."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dựng mô hình camera lỗ kim và công thức chiếu $(x, y, z) \mapsto (fx/z, fy/z)$;
- viết phép chiếu phối cảnh bằng ma trận $3 \times 4$ trong tọa độ thuần nhất, kèm ma trận nội tại $K$ đổi sang pixel;
- tìm điểm tụ của một họ đường thẳng song song, và phân biệt chiếu phối cảnh với chiếu trực giao.

</div>

## 1. Bài toán mở đầu

Đứng giữa đường ray xe lửa và nhìn về phía xa: hai thanh ray song song dường như gặp nhau ở chân trời, còn những cột đèn ở xa trông nhỏ hơn hẳn cột đèn ở gần. Cả hai hiện tượng này đều đến từ một phép chia duy nhất: ảnh của một điểm trên màn hình tỷ lệ nghịch với $z$, trong đó $z$ là khoảng cách theo hướng nhìn. Phép chia không phải phép biến đổi tuyến tính, nhưng tọa độ thuần nhất (Bài 12-01) lại biến toàn bộ phần chiếu trước khi chia thành phép nhân ma trận.

**Câu hỏi:** Làm thế nào mô tả phép chiếu phối cảnh của một chiếc camera bằng một ma trận $3 \times 4$, và vì sao các đường thẳng song song trong 3D lại hội tụ về một điểm tụ trên ảnh?

## 2. Trực giác và Khám phá

Hãy đặt lỗ kim tại gốc tọa độ, hướng nhìn dọc theo chiều dương trục $z$, và đặt màn ảnh tại mặt phẳng $z = f$ ($f > 0$). Tia sáng từ điểm $P = (x, y, z)$ đi qua lỗ kim tới màn ảnh tạo thành hai tam giác đồng dạng: tam giác có cạnh góc vuông $(x, z)$ và tam giác có cạnh góc vuông $(x', f)$. Từ tỷ lệ đồng dạng, ta có ngay $x'/f = x/z \implies x' = fx/z$, và tương tự $y' = fy/z$.

Trong tọa độ thuần nhất, ta không chia ngay cho $z$ mà giữ lại $z$ ở thành phần thứ ba $W = z$ bằng một ma trận $3 \times 4$ tuyến tính. Chỉ ở bước cuối cùng ("phép chia phối cảnh"), ta mới chia cho $W$. Mọi đường thẳng song song có hướng $d$ sẽ cùng tiến tới **điểm ở vô cùng** $(d_x, d_y, d_z, 0)$ — và hình ảnh của điểm ở vô cùng đó chính là **điểm tụ** trên màn ảnh!

{% include interactive-frame.html path="interactives/chapter12/khoi_lap_phuong_3d.html?mode=cam" title="Minh hoạ: camera và phép chiếu phối cảnh" description="Đổi tiêu cự f, khoảng cách d, bật tắt phối cảnh và xem ảnh trên màn chiếu." height="660px" %}

### Video ngắn: Camera lỗ kim nhìn khối lập phương

{% include reel.html src="perspective-cube.mp4" caption="Màn ảnh ảo z = f = 2. Khối hộp: mặt trước z = 4 chiếu thành hình vuông nửa cạnh 1/2, mặt sau z = 6 thành nửa cạnh 1/3. Bốn cạnh nối hai mặt gặp nhau tại điểm tụ (0; 0). Dời khối ra xa thì ảnh nhỏ dần. Đổi sang pixel: f = 800, tâm (640; 360). Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Camera lỗ kim và ma trận chiếu).** Với camera đặt tại gốc, nhìn theo chiều dương trục $z$ và mặt phẳng ảnh ở $z = f$ ($f > 0$ là **tiêu cự**), phép chiếu phối cảnh gửi $P = (x, y, z)^T$ ($z > 0$) tới $(x', y') = (fx/z, fy/z)$. Trong tọa độ thuần nhất:

$$
\begin{bmatrix} X \\ Y \\ W \end{bmatrix} = \begin{bmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} = \begin{bmatrix} fx \\ fy \\ z \end{bmatrix}, \qquad (x', y') = \left(\frac{X}{W}, \frac{Y}{W}\right).
$$
</div>

Toàn bộ phần phi tuyến nằm trong bước cuối "chia cho $W$" (phép chia phối cảnh). Mọi thứ trước đó là đại số tuyến tính thuần túy.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ma trận nội tại $K$ và ma trận camera đầy đủ).** Cảm biến số đặt gốc tọa độ ở góc ảnh với đơn vị là pixel. Với tiêu cự $f_x, f_y$ (pixel) và tâm ảnh $(c_x, c_y)$, **ma trận nội tại** là

$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} \sim K\begin{bmatrix} x \\ y \\ z \end{bmatrix},
$$

trong đó $\sim$ nghĩa là bằng nhau sau khi chia cho tọa độ cuối. Nếu camera có hướng $R$ và tịnh tiến $t$ sao cho điểm thế giới $P_w$ có tọa độ camera $P = RP_w + t$, thì **ma trận camera** đầy đủ cỡ $3 \times 4$ là $K[R \mid t]$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Điểm tụ).** Các đường thẳng $P + sd$ cùng hướng $d$ với $d_z \neq 0$ có ảnh là các đường thẳng đi qua cùng một điểm, gọi là **điểm tụ** $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$, không phụ thuộc vào $P$. Nếu $d_z = 0$ (đường song song với mặt phẳng ảnh), các ảnh vẫn song song.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ảnh của $P + sd$ là $\left(\dfrac{f(P_x + sd_x)}{P_z + sd_z}, \dfrac{f(P_y + sd_y)}{P_z + sd_z}\right)$. Khi $s \to \infty$, chia cả tử và mẫu cho $s$ ta được giới hạn tiến tới $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$. Trong tọa độ thuần nhất, điểm ở vô cùng theo hướng $d$ là $(d_x, d_y, d_z, 0)^T$ (vector hướng, $w = 0$), và ma trận chiếu đưa nó tới $(fd_x, fd_y, d_z)^T$.
</div>

**Chiếu trực giao.** Khi bỏ phép chia, $(x, y, z) \mapsto (x, y)$ là **chiếu trực giao** (ma trận $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$, tuyến tính hoàn toàn). Các đường song song giữ song song và vật không nhỏ đi khi ở xa. Bản vẽ kỹ thuật và nhiều trò chơi chiến thuật dùng chiếu trực giao; ảnh chụp và thị giác con người là phối cảnh.

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đổi sang tọa độ pixel).** Camera có $f_x = f_y = 800$ pixel, tâm ảnh $(640, 360)$ (ảnh $1280 \times 720$). Điểm $P = (0{,}5;\ -0{,}2;\ 4)$ (mét) cho

$$
u = 800 \cdot \frac{0{,}5}{4} + 640 = 740, \qquad v = 800 \cdot \frac{-0{,}2}{4} + 360 = 320.
$$

Nếu dời điểm ra xa gấp đôi, $P = (0{,}5;\ -0{,}2;\ 8)$: $(u, v) = (690, 340)$, dịch gần tâm ảnh $(640, 360)$ hơn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khối hộp và điểm tụ).** Khối hộp có mặt trước là hình vuông đỉnh $(\pm1, \pm1, 4)$ và mặt sau $(\pm1, \pm1, 6)$, tiêu cự $f = 2$. Mặt trước chiếu thành hình vuông đỉnh $(\pm\tfrac12, \pm\tfrac12)$, mặt sau thành hình vuông nhỏ hơn đỉnh $(\pm\tfrac13, \pm\tfrac13)$. Bốn cạnh nối hai mặt có hướng $d = (0, 0, 1)$, khi kéo dài trên ảnh sẽ cùng gặp nhau tại điểm tụ $(0, 0)$, khớp với Định lý 1.
</div>

## 5. Ứng dụng

- **Thực tế tăng cường (AR).** Để đặt một vật ảo nằm khớp lên mặt bàn trong video, ứng dụng ước lượng $K$ (hiệu chỉnh camera một lần) và tư thế $[R \mid t]$ (cập nhật ở mỗi khung hình), rồi chiếu các đỉnh của vật ảo lên màn hình bằng $K[R \mid t]$.
- **Camera kép (Stereo Vision).** Hai camera song song cách nhau khoảng cách đáy $B$ nhìn cùng một điểm ở độ sâu $z$; ảnh của nó trên hai cảm biến lệch nhau $d = fB/z$ pixel (độ chênh, disparity). Đo được $d$ suy ra độ sâu $z = fB/d$: đây là cách camera kép trên điện thoại và xe tự lái dựng bản đồ độ sâu 3D.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho $f = 3$ và điểm $P = (4, -6, 12)^T$ trong hệ tọa độ camera. Tìm ảnh $(x', y')$ của $P$ bằng ma trận chiếu $3 \times 4$ và phép chia phối cảnh.

<details markdown="1">
<summary>Đáp án</summary>

$$\begin{bmatrix} 3 & 0 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}\begin{bmatrix} 4 \\ -6 \\ 12 \\ 1 \end{bmatrix} = \begin{bmatrix} 12 \\ -18 \\ 12 \end{bmatrix} \implies (x', y') = \left(\frac{12}{12}, \frac{-18}{12}\right) = (1;\ -1{,}5).$$

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Trên mặt đường phẳng $y = -1{,}5$ (m), các vạch kẻ đường song song với trục $z$ và nằm ở các hoành độ $x = -2, 0, 2$. Tại sao tất cả các vạch kẻ đường này đều hội tụ về cùng một điểm trên ảnh? Tọa độ điểm tụ đó là gì?

<details markdown="1">
<summary>Đáp án</summary>

Cả ba vạch kẻ đường đều có chung vector chỉ phương $d = (0, 0, 1)^T$. Theo Định lý 1, điểm tụ chỉ phụ thuộc vào hướng $d$ chứ không phụ thuộc vào điểm xuất phát $P$, nên cả ba cùng hội tụ về $(fd_x/d_z, fd_y/d_z) = (0, 0)$ (hoặc tâm ảnh $(c_x, c_y)$ nếu tính bằng pixel).

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Với ma trận nội tại $K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$ ($f_x, f_y > 0$), chứng minh $K$ luôn khả nghịch và tìm công thức $K^{-1}$ (dùng để chuyển ngược từ pixel $(u, v, 1)^T$ về tia sáng chuẩn hóa $(x/z, y/z, 1)^T$ trong không gian 3D).

<details markdown="1">
<summary>Đáp án</summary>

$\det K = f_x f_y \neq 0$ nên $K$ khả nghịch. Giải $u = f_x \tilde{x} + c_x$ và $v = f_y \tilde{y} + c_y$ cho $\tilde{x} = \frac{u - c_x}{f_x}$ và $\tilde{y} = \frac{v - c_y}{f_y}$, do đó
$$K^{-1} = \begin{bmatrix} 1/f_x & 0 & -c_x/f_x \\ 0 & 1/f_y & -c_y/f_y \\ 0 & 0 & 1 \end{bmatrix}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** So sánh **chiếu phối cảnh** và **chiếu trực giao** về ba khía cạnh: (a) tính tuyến tính, (b) bảo toàn đường thẳng song song, và (c) cảm giác độ sâu của vật thể.

<details markdown="1">
<summary>Đáp án</summary>

- (a) Chiếu trực giao là ánh xạ tuyến tính thuần túy; chiếu phối cảnh chỉ tuyến tính trong tọa độ thuần nhất trước bước chia cho $W$, còn sau khi chia cho $z$ là phi tuyến.
- (b) Chiếu trực giao luôn giữ đường thẳng song song thành song song; chiếu phối cảnh biến các đường song song không song song mặt phẳng ảnh thành các đường cắt nhau tại điểm tụ.
- (c) Chiếu trực giao không thay đổi kích thước vật theo khoảng cách $z$; chiếu phối cảnh thu nhỏ vật tỷ lệ với $1/z$, tạo cảm giác chiều sâu tự nhiên.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Một bức ảnh chụp toà nhà chọc trời từ dưới mặt đất ngước lên cho thấy các cạnh thẳng đứng của toà nhà hội tụ về một điểm tụ ở trên cao. Giải thích hiện tượng này bằng hướng $d$ của các cạnh thẳng đứng trong hệ tọa độ của chiếc camera đang ngước lên ($R_x(\alpha)$).

---

**Luyện tập thêm.** Các bài tập dưới đây rèn luyện tính toán tọa độ pixel, điểm tụ và ma trận ngoại tại của camera.

**Bài tập 1.** Với $f = 1$, chiếu các điểm $(2, 1, 5)$ và $(4, 2, 10)$. Nhận xét gì?

<details>
<summary>Đáp án</summary>

Cả hai cho $(0{,}4;\ 0{,}2)$: hai điểm nằm trên cùng một tia qua lỗ kim nên trùng ảnh. Tọa độ thuần nhất $(X, Y, W)$ và $(2X, 2Y, 2W)$ biểu diễn cùng một điểm.

</details>

**Bài tập 2.** Tìm điểm tụ của các đường thẳng hướng $d = (1, 1, 2)$ khi $f = 2$.

<details>
<summary>Đáp án</summary>

$\left(\tfrac{2 \cdot 1}{2}, \tfrac{2 \cdot 1}{2}\right) = (1, 1)$.

</details>

**Bài tập 3.** Chứng minh phép chiếu phối cảnh không bảo toàn trung điểm: xét $A = (0, 0, 2)$, $B = (2, 0, 6)$, $f = 1$.

<details>
<summary>Đáp án</summary>

Ảnh: $A' = (0, 0)$, $B' = (\tfrac13, 0)$, trung điểm của $A'B'$ là $(\tfrac16, 0)$. Trung điểm $M = (1, 0, 4)$ có ảnh $(\tfrac14, 0) \neq (\tfrac16, 0)$. Phép chiếu biến đường thẳng thành đường thẳng nhưng không giữ tỷ lệ độ dài.

</details>

**Bài tập 4.** Hai camera cách nhau $B = 0{,}12$ m, $f = 700$ pixel. Một điểm có độ chênh $d = 21$ pixel. Tính độ sâu.

<details>
<summary>Đáp án</summary>

$z = fB/d = 700 \cdot 0{,}12/21 = 4$ m.

</details>

**Bài tập 5.** Một camera có ma trận nội tại $K = \begin{bmatrix} 500 & 0 & 320 \\ 0 & 500 & 240 \\ 0 & 0 & 1 \end{bmatrix}$ (đơn vị pixel). Điểm trong hệ tọa độ camera là $X_c = (1, -0{,}4, 5)^T$ sẽ chiếu lên tọa độ pixel $(u, v)$ nào?

<details markdown="1">
<summary>Đáp án</summary>

Nhân $K X_c = \begin{bmatrix} 500(1) + 320(5) \\ 500(-0{,}4) + 240(5) \\ 5 \end{bmatrix} = \begin{bmatrix} 2100 \\ 1000 \\ 5 \end{bmatrix}$. Chia cho $W = 5$, tọa độ ảnh là $(u, v) = (420, 200)$ pixel.

</details>

**Bài tập 6.** Với $f = 1$, tìm điểm tụ của họ đường thẳng song song có vector chỉ phương $d = (3, -2, 6)$, và kiểm tra rằng điểm $p(t) = (3t, -2t, 6t + 1)$ tiến về điểm tụ đó khi $t \to \infty$.

<details markdown="1">
<summary>Đáp án</summary>

Điểm tụ là $(f d_x / d_z,\, f d_y / d_z) = (3/6,\, -2/6) = (0{,}5;\ -1/3)$. Ảnh của $p(t)$ là
$$\left(\frac{3t}{6t + 1},\, \frac{-2t}{6t + 1}\right) \xrightarrow{t \to \infty} \left(\frac{1}{2},\, -\frac{1}{3}\right).$$

</details>

**Bài tập 7.** Chứng minh rằng hai điểm $3$D có $Z_1, Z_2 > 0$ là $P_1 = (X_1, Y_1, Z_1)$ và $P_2 = (X_2, Y_2, Z_2)$ cho cùng ảnh trên mặt phẳng chiếu $z = f$ khi và chỉ khi chúng nằm trên cùng một tia xuất phát từ gốc tọa độ $(0, 0, 0)$.

<details markdown="1">
<summary>Đáp án</summary>

Hai điểm có cùng ảnh $\iff \frac{f X_1}{Z_1} = \frac{f X_2}{Z_2}$ và $\frac{f Y_1}{Z_1} = \frac{f Y_2}{Z_2}$. Đặt $k = Z_2 / Z_1 > 0$, điều kiện trên tương đương $X_2 = k X_1$, $Y_2 = k Y_1$, $Z_2 = k Z_1$, tức $P_2 = k P_1$ ($k > 0$), nghĩa là $P_1$ và $P_2$ nằm trên cùng một tia qua gốc tọa độ.

</details>

**Bài tập 8.** Một camera trong thế giới thực đặt tại tâm quang học $C = (0, 0, 10)^T$ và xoay một góc $R = R_y(90^\circ) = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$ (chuyển từ hệ thế giới sang hệ camera theo $X_c = R(X_w - C) = R X_w + t$). Tính $t = -RC$ và viết ma trận ngoại tại $[R \mid t]$.

<details markdown="1">
<summary>Đáp án</summary>

$t = -RC = -\begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 0 \\ 10 \end{bmatrix} = \begin{bmatrix} -10 \\ 0 \\ 0 \end{bmatrix}$. Ma trận ngoại tại là
$$[R \mid t] = \begin{bmatrix} 0 & 0 & 1 & -10 \\ 0 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \end{bmatrix}.$$

</details>

**Bài tập 9.** Giải thích vì sao phép chiếu phối cảnh luôn biến một đường thẳng $3$D (không đi qua tâm camera) thành một đường thẳng $2$D trên mặt phẳng ảnh.

<details markdown="1">
<summary>Đáp án</summary>

Một đường thẳng $3$D không đi qua gốc tọa độ (tâm lỗ kim) cùng với gốc tọa độ xác định duy nhất một mặt phẳng đi qua gốc tọa độ trong $\mathbb{R}^3$. Giao tuyến của mặt phẳng đó với mặt phẳng ảnh $z = f$ là một đường thẳng $2$D; mọi điểm trên đường thẳng $3$D đều có tia chiếu nằm trong mặt phẳng này nên ảnh của chúng nằm trên giao tuyến đó.

</details>

**Bài tập 10 (nâng cao).** Trong hệ hai camera (stereo) có khoảng cách đáy $B$, tiêu cự $f$ (pixel) và độ chênh $d$ (pixel), độ sâu được tính bởi $z = fB/d$. Hãy lấy đạo hàm để tìm độ nhạy $\lvert dz / dd \rvert = z^2/(fB)$, và tính sai số độ sâu $\Delta z$ khi $f = 800$ px, $B = 0{,}1$ m, vật ở khoảng cách $z = 10$ m và sai số đo độ chênh là $\Delta d = 0{,}5$ px.

<details markdown="1">
<summary>Đáp án</summary>

Đạo hàm $z(d) = fB d^{-1}$ cho $\frac{dz}{dd} = -\frac{fB}{d^2} = -\frac{z^2}{fB}$, nên $\left\lvert \frac{dz}{dd} \right\rvert = \frac{z^2}{fB}$ (sai số tăng theo bình phương khoảng cách). Thay số:
$$\Delta z \approx \frac{z^2}{fB}\Delta d = \frac{10^2}{800 \cdot 0{,}1} \cdot 0{,}5 = \frac{100}{80} \cdot 0{,}5 = 0{,}625\text{ m}.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Camera lỗ kim: $(x, y, z) \mapsto (fx/z, fy/z)$; trong tọa độ thuần nhất là ma trận $3 \times 4$ rồi chia cho $W$.
- Ma trận nội tại $K$ đổi sang pixel; ma trận camera đầy đủ $K[R \mid t]$.
- Các đường song song hướng $d$ hội tụ về điểm tụ $(fd_x/d_z, fd_y/d_z)$, là ảnh của điểm vô cùng $(d, 0)$.
- Chiếu trực giao bỏ phép chia: tuyến tính, giữ song song.
</div>
