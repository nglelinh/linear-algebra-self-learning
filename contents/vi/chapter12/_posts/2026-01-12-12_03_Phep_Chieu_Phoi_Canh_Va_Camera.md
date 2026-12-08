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
- viết phép chiếu phối cảnh bằng ma trận $3 \times 4$ trong toạ độ thuần nhất, kèm ma trận nội tại $K$ đổi sang pixel;
- tìm điểm tụ của một họ đường thẳng song song, và phân biệt chiếu phối cảnh với chiếu trực giao.

</div>

## Ví dụ mở đầu

Đứng giữa đường ray và nhìn về phía xa: hai thanh ray song song dường như gặp nhau ở chân trời. Vật ở xa trông nhỏ hơn vật ở gần. Cả hai hiện tượng đến từ một phép chia: ảnh của một điểm trên màn hình tỷ lệ với $1/z$, với $z$ là khoảng cách theo hướng nhìn. Phép chia không phải phép tuyến tính, nhưng toạ độ thuần nhất (Bài 12-01) lại biến nó thành phép nhân ma trận.

## Camera lỗ kim

Đặt camera tại gốc toạ độ, nhìn theo chiều dương trục $z$, màn hình (mặt phẳng ảnh) là mặt phẳng $z = f$ với $f > 0$ là **tiêu cự**. Tia sáng từ điểm $P = (x, y, z)$, $z > 0$, đi qua lỗ kim tại gốc cắt mặt phẳng ảnh tại điểm có toạ độ (theo tam giác đồng dạng)

$$
(x', y') = \left(\frac{fx}{z}, \frac{fy}{z}\right).
$$

**Ma trận chiếu.** Trong toạ độ thuần nhất:

$$
\begin{bmatrix} X \\ Y \\ W \end{bmatrix} = \begin{bmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} = \begin{bmatrix} fx \\ fy \\ z \end{bmatrix}, \qquad (x', y') = \left(\frac{X}{W}, \frac{Y}{W}\right).
$$

Toàn bộ phần phi tuyến nằm trong bước cuối "chia cho $W$" (phép chia phối cảnh). Mọi thứ trước đó là đại số tuyến tính.

**Đổi sang pixel.** Cảm biến có gốc toạ độ ở góc ảnh và đơn vị là pixel. Với tiêu cự $f_x, f_y$ tính bằng pixel và tâm ảnh $(c_x, c_y)$, ma trận **nội tại** là

$$
K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} \sim K\begin{bmatrix} x \\ y \\ z \end{bmatrix},
$$

trong đó $\sim$ nghĩa là bằng nhau sau khi chia cho toạ độ cuối. Nếu camera không ở gốc mà có hướng $R$ và vị trí sao cho điểm thế giới $P_w$ ứng với $P = RP_w + t$ trong hệ camera, **ma trận camera** đầy đủ là $K[R \mid t]$ cỡ $3 \times 4$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Camera $f_x = f_y = 800$ pixel, tâm ảnh $(640, 360)$ (ảnh $1280 \times 720$). Điểm $P = (0{,}5;\ -0{,}2;\ 4)$ (mét) cho

$$
u = 800 \cdot \frac{0{,}5}{4} + 640 = 740, \qquad v = 800 \cdot \frac{-0{,}2}{4} + 360 = 320.
$$

Dời điểm ra xa gấp đôi, $P = (0{,}5;\ -0{,}2;\ 8)$: $(u, v) = (690, 340)$, gần tâm ảnh hơn.
</div>

## Khối hộp và điểm tụ

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Khối hộp có mặt trước là hình vuông đỉnh $(\pm1, \pm1, 4)$ và mặt sau $(\pm1, \pm1, 6)$, tiêu cự $f = 2$. Mặt trước chiếu thành hình vuông đỉnh $(\pm\tfrac12, \pm\tfrac12)$, mặt sau thành hình vuông nhỏ hơn đỉnh $(\pm\tfrac13, \pm\tfrac13)$. Bốn cạnh nối hai mặt (song song với trục $z$) chiếu thành bốn đoạn thẳng, kéo dài sẽ gặp nhau tại tâm $(0, 0)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Điểm tụ).** Các đường thẳng $P + sd$ cùng hướng $d$ với $d_z \neq 0$ có ảnh là các đường thẳng đi qua cùng một điểm, **điểm tụ** $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$, không phụ thuộc $P$. Nếu $d_z = 0$ (đường song song với mặt phẳng ảnh), các ảnh vẫn song song.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ảnh của $P + sd$ là $\left(\dfrac{f(P_x + sd_x)}{P_z + sd_z}, \dfrac{f(P_y + sd_y)}{P_z + sd_z}\right)$. Khi $s \to \infty$, điểm này tiến tới $\left(\dfrac{fd_x}{d_z}, \dfrac{fd_y}{d_z}\right)$. Trong toạ độ thuần nhất: điểm ở vô cùng theo hướng $d$ là $(d_x, d_y, d_z, 0)$ (vectơ hướng, $w = 0$), và ma trận chiếu đưa nó tới $(fd_x, fd_y, d_z)$.
</div>

Trong Ví dụ 2, $d = (0, 0, 1)$ cho điểm tụ $(0, 0)$, đúng như đã thấy.

**Chiếu trực giao.** Khi bỏ phép chia, $(x, y, z) \mapsto (x, y)$ là **chiếu trực giao** (ma trận $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$, tuyến tính). Các đường song song giữ song song và vật không nhỏ đi khi ở xa. Bản vẽ kỹ thuật và nhiều trò chơi chiến thuật dùng chiếu trực giao; ảnh chụp và thị giác con người là phối cảnh.

## Ứng dụng: thực tế tăng cường và đo độ sâu

- **Thực tế tăng cường (AR).** Để đặt một vật ảo lên mặt bàn trong video, ứng dụng ước lượng $K$ (hiệu chỉnh camera một lần) và $[R \mid t]$ (mỗi khung hình), rồi chiếu các đỉnh của vật ảo bằng $K[R \mid t]$.
- **Camera kép.** Hai camera song song cách nhau $B$ nhìn cùng một điểm ở độ sâu $z$; ảnh của nó lệch nhau $d = fB/z$ pixel (độ chênh). Đo $d$ suy ra $z = fB/d$: đây là cách camera kép trên điện thoại và xe tự lái tính bản đồ độ sâu.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter12/khoi_lap_phuong_3d.html?mode=cam" title="Minh hoạ: camera và phép chiếu phối cảnh" description="Đổi tiêu cự f, khoảng cách d, bật tắt phối cảnh và xem ảnh trên màn chiếu." height="660px" %}

### Video ngắn: Camera lỗ kim nhìn khối lập phương

{% include reel.html src="perspective-cube.mp4" caption="Màn ảnh ảo z = f = 2. Khối hộp: mặt trước z = 4 chiếu thành hình vuông nửa cạnh 1/2, mặt sau z = 6 thành nửa cạnh 1/3. Bốn cạnh nối hai mặt gặp nhau tại điểm tụ (0; 0). Dời khối ra xa thì ảnh nhỏ dần. Đổi sang pixel: f = 800, tâm (640; 360). Bản im lặng." %}

## Bài tập

**Bài tập 1.** Với $f = 1$, chiếu các điểm $(2, 1, 5)$ và $(4, 2, 10)$. Nhận xét gì?

<details>
<summary>Đáp án</summary>

Cả hai cho $(0{,}4;\ 0{,}2)$: hai điểm nằm trên cùng một tia qua lỗ kim nên trùng ảnh. Toạ độ thuần nhất $(X, Y, W)$ và $(2X, 2Y, 2W)$ biểu diễn cùng một điểm.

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

**Bài tập 5.** Một camera có ma trận nội tại $K = \begin{bmatrix} 500 & 0 & 320 \\ 0 & 500 & 240 \\ 0 & 0 & 1 \end{bmatrix}$ (đơn vị pixel). Điểm trong hệ toạ độ camera là $X_c = (1, -0{,}4, 5)^T$ sẽ chiếu lên toạ độ pixel $(u, v)$ nào?

<details markdown="1">
<summary>Đáp án</summary>

Nhân $K X_c = \begin{bmatrix} 500(1) + 320(5) \\ 500(-0{,}4) + 240(5) \\ 5 \end{bmatrix} = \begin{bmatrix} 2100 \\ 1000 \\ 5 \end{bmatrix}$. Chia cho $W = 5$, toạ độ ảnh là $(u, v) = (420, 200)$ pixel.

</details>

**Bài tập 6.** Với $f = 1$, tìm điểm tụ của họ đường thẳng song song có vectơ chỉ phương $d = (3, -2, 6)$, và kiểm tra rằng điểm $p(t) = (3t, -2t, 6t + 1)$ tiến về điểm tụ đó khi $t \to \infty$.

<details markdown="1">
<summary>Đáp án</summary>

Điểm tụ là $(f d_x / d_z,\, f d_y / d_z) = (3/6,\, -2/6) = (0{,}5;\ -1/3)$. Ảnh của $p(t)$ là
$$\left(\frac{3t}{6t + 1},\, \frac{-2t}{6t + 1}\right) \xrightarrow{t \to \infty} \left(\frac{1}{2},\, -\frac{1}{3}\right).$$

</details>

**Bài tập 7.** Chứng minh rằng hai điểm $3$D có $Z_1, Z_2 > 0$ là $P_1 = (X_1, Y_1, Z_1)$ và $P_2 = (X_2, Y_2, Z_2)$ cho cùng ảnh trên mặt phẳng chiếu $z = f$ khi và chỉ khi chúng nằm trên cùng một tia xuất phát từ gốc toạ độ $(0, 0, 0)$.

<details markdown="1">
<summary>Đáp án</summary>

Hai điểm có cùng ảnh $\iff \frac{f X_1}{Z_1} = \frac{f X_2}{Z_2}$ và $\frac{f Y_1}{Z_1} = \frac{f Y_2}{Z_2}$. Đặt $k = Z_2 / Z_1 > 0$, điều kiện trên tương đương $X_2 = k X_1$, $Y_2 = k Y_1$, $Z_2 = k Z_1$, tức $P_2 = k P_1$ ($k > 0$), nghĩa là $P_1$ và $P_2$ nằm trên cùng một tia qua gốc toạ độ.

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

Một đường thẳng $3$D không đi qua gốc toạ độ (tâm lỗ kim) cùng với gốc toạ độ xác định duy nhất một mặt phẳng đi qua gốc toạ độ trong $\mathbb{R}^3$. Giao tuyến của mặt phẳng đó với mặt phẳng ảnh $z = f$ là một đường thẳng $2$D; mọi điểm trên đường thẳng $3$D đều có tia chiếu nằm trong mặt phẳng này nên ảnh của chúng nằm trên giao tuyến đó.

</details>

**Bài tập 10 (nâng cao).** Trong hệ hai camera (stereo) có khoảng cách đáy $B$, tiêu cự $f$ (pixel) và độ chênh $d$ (pixel), độ sâu được tính bởi $z = fB/d$. Hãy lấy đạo hàm để tìm độ nhạy $\lvert dz / dd \rvert = z^2/(fB)$, và tính sai số độ sâu $\Delta z$ khi $f = 800$ px, $B = 0{,}1$ m, vật ở khoảng cách $z = 10$ m và sai số đo độ chênh là $\Delta d = 0{,}5$ px.

<details markdown="1">
<summary>Đáp án</summary>

Đạo hàm $z(d) = fB d^{-1}$ cho $\frac{dz}{dd} = -\frac{fB}{d^2} = -\frac{z^2}{fB}$, nên $\left\lvert \frac{dz}{dd} \right\rvert = \frac{z^2}{fB}$ (sai số tăng theo bình phương khoảng cách). Thay số:
$$\Delta z \approx \frac{z^2}{fB}\Delta d = \frac{10^2}{800 \cdot 0{,}1} \cdot 0{,}5 = \frac{100}{80} \cdot 0{,}5 = 0{,}625\text{ m}.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Camera lỗ kim: $(x, y, z) \mapsto (fx/z, fy/z)$; trong toạ độ thuần nhất là ma trận $3 \times 4$ rồi chia cho $W$.
- Ma trận nội tại $K$ đổi sang pixel; ma trận camera đầy đủ $K[R \mid t]$.
- Các đường song song hướng $d$ hội tụ về điểm tụ $(fd_x/d_z, fd_y/d_z)$, là ảnh của điểm vô cùng $(d, 0)$.
- Chiếu trực giao bỏ phép chia: tuyến tính, giữ song song.
</div>
