---
layout: post
title: "Chuỗi biến đổi và thứ tự nhân ma trận"
chapter: '12'
order: 4
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Ghép ma trận mô hình, nhìn và chiếu thành P·V·M theo đúng thứ tự; ma trận nhìn là nghịch đảo tư thế camera; quy ước vectơ cột và vectơ hàng; biến đổi pháp tuyến."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- sắp đúng thứ tự $M = TRS$ cho ma trận mô hình và chuỗi $PVM$ từ toạ độ vật tới màn hình;
- dựng ma trận nhìn $V$ là nghịch đảo của tư thế camera, dùng $(AB)^{-1} = B^{-1}A^{-1}$;
- chuyển giữa quy ước vectơ cột và vectơ hàng, và biến đổi pháp tuyến bằng $(M^{-1})^T$.

</div>

## Ví dụ mở đầu

Một lập trình viên muốn phóng to một chiếc ghế gấp đôi, xoay nó $90^\circ$ quanh trục đứng, rồi đặt nó tại vị trí $(3, 0, 0)$ trong phòng. Viết `M = S * R * T` thì chiếc ghế bay lơ lửng ở chỗ lạ và to gấp đôi khoảng cách mong muốn. Lỗi không nằm ở từng ma trận mà ở **thứ tự nhân**. Đây là lỗi phổ biến nhất trong lập trình đồ họa.

## Ma trận mô hình: $M = TRS$

Với quy ước **vectơ cột** ($p' = Mp$), phép áp dụng trước đứng bên phải. Thứ tự chuẩn cho một vật là: co giãn quanh gốc của vật, rồi quay quanh gốc của vật, rồi dời tới vị trí trong thế giới:

$$
M = T\,R\,S.
$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $S = $ co giãn hệ số $2$, $R = R_z(90^\circ)$, $T = $ dời $(3, 0, 0)$, áp dụng cho điểm $p = (1, 0, 0)$ của vật.

- Đúng, $TRSp$: $S$ cho $(2, 0, 0)$, $R$ cho $(0, 2, 0)$, $T$ cho $(3, 2, 0)$.
- Sai, $SRTp$: $T$ cho $(4, 0, 0)$, $R$ cho $(0, 4, 0)$, $S$ cho $(0, 8, 0)$: vị trí cũng bị phóng to và quay.

Ma trận $4 \times 4$ của $TRS$:

$$
M = \begin{bmatrix} 0 & -2 & 0 & 3 \\ 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}.
$$

Khối $3 \times 3$ trên trái là $RS$; cột cuối là vị trí của vật.
</div>

## Chuỗi mô hình – nhìn – chiếu

Đường đi của một đỉnh từ dữ liệu của vật tới màn hình:

$$
p_{\text{màn hình}} \sim P\,V\,M\,p_{\text{vật}}.
$$

- $M$ (model): toạ độ vật $\to$ toạ độ thế giới.
- $V$ (view): toạ độ thế giới $\to$ toạ độ camera (camera ở gốc, nhìn theo trục quy ước).
- $P$ (projection): toạ độ camera $\to$ toạ độ ảnh, kèm phép chia phối cảnh (Bài 12-03).

Đọc từ phải sang trái là đi theo thứ tự thực hiện. GPU tính sẵn tích $PVM$ một lần cho mỗi vật rồi nhân với hàng triệu đỉnh.

## Ma trận nhìn là nghịch đảo của tư thế camera

Nếu camera được đặt vào thế giới bằng phép quay $R_c$ rồi dời tới vị trí $c$, tức tư thế camera là $C = T(c)R_c$, thì ma trận nhìn phải "hoàn tác" phép đặt đó:

$$
V = C^{-1} = (T(c)R_c)^{-1} = R_c^{-1}T(c)^{-1} = R_c^T\,T(-c).
$$

Thứ tự đảo lại theo quy tắc $(AB)^{-1} = B^{-1}A^{-1}$ (Bài 03-04): trước hết dời thế giới để camera về gốc, rồi quay ngược.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Camera ở $c = (0, 0, -5)$, không quay ($R_c = I$), nhìn theo chiều dương trục $z$. Khi đó $V = T(0, 0, 5)$. Điểm thế giới $(3, 2, 0)$ của Ví dụ 1 có toạ độ camera $(3, 2, 5)$, và với tiêu cự $f = 1$ chiếu thành $(0{,}6;\ 0{,}4)$ trên màn hình.
</div>

## Vectơ cột hay vectơ hàng

Một số thư viện (DirectX cũ, nhiều tài liệu cũ) viết điểm là **vectơ hàng** và nhân bên phải: $p'^T = p^TM^T$. Chuyển vị hai vế của $p' = TRSp$:

$$
p'^T = p^T\,S^T\,R^T\,T^T.
$$

Thứ tự đọc trở thành trái sang phải theo thứ tự thực hiện, và mọi ma trận bị chuyển vị (phần tịnh tiến nằm ở hàng cuối thay vì cột cuối). Hai quy ước cho cùng kết quả hình học; lỗi xảy ra khi trộn chúng. Thêm một bẫy: OpenGL lưu ma trận theo thứ tự cột trong bộ nhớ, nên một mảng 16 số có thể trông như ma trận đã chuyển vị khi in ra.

## Biến đổi pháp tuyến

Pháp tuyến của bề mặt (dùng để tính ánh sáng) **không** biến đổi giống điểm khi $M$ có co giãn không đều.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu các vectơ tiếp tuyến biến đổi theo $A$ (khối $3 \times 3$ của $M$, khả nghịch), thì pháp tuyến phải biến đổi theo $(A^{-1})^T$ để giữ tính vuông góc.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $n^Tt = 0$ với mọi tiếp tuyến $t$, thì với $n' = (A^{-1})^Tn$ và $t' = At$: $n'^Tt' = n^TA^{-1}At = n^Tt = 0$.
</div>

Ví dụ: với $A = \operatorname{diag}(2, 1, 1)$, mặt phẳng $x + y = 0$ có pháp tuyến $n = (1, 1, 0)$ và tiếp tuyến $t = (1, -1, 0)$. Sau biến đổi, $t' = (2, -1, 0)$. Nếu biến đổi pháp tuyến "như điểm", $An = (2, 1, 0)$ và $(2, 1, 0) \cdot (2, -1, 0) = 3 \neq 0$: sai. Còn $(A^{-1})^Tn = (\tfrac12, 1, 0)$ cho tích vô hướng $1 - 1 = 0$. Với phép quay, $(R^{-1})^T = R$ nên không có khác biệt.

## Ứng dụng: shader đỉnh

Trong mọi engine 3D (Unity, Unreal, three.js), chương trình chạy trên GPU cho mỗi đỉnh (vertex shader) về cơ bản chỉ gồm hai dòng: `gl_Position = P * V * M * vec4(pos, 1.0);` và `normal = normalMatrix * n;` với `normalMatrix` là $((VM)_{3 \times 3}^{-1})^T$. Toàn bộ Chương 12 nằm trong hai dòng đó.

## Minh hoạ

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=order" title="Minh hoạ: T·R khác R·T" description="Cùng một phép quay và tịnh tiến, đổi thứ tự nhân cho ra hai kết quả khác nhau." height="640px" %}

## Bài tập

**Bài tập 1.** Viết ma trận $3 \times 3$ (2D, toạ độ thuần nhất) của chuỗi: co giãn hệ số $3$, quay $90^\circ$, dời tới $(1, 2)$. Ảnh của $(1, 1)$ là gì?

<details>
<summary>Đáp án</summary>

$TRS = \begin{bmatrix} 0 & -3 & 1 \\ 3 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$. $(1, 1) \mapsto (-3 + 1, 3 + 2) = (-2, 5)$.

</details>

**Bài tập 2.** Camera đặt bằng $R_c = R_y(180^\circ)$ rồi dời tới $c = (0, 0, 5)$ (đứng ở $z = 5$ nhìn về gốc). Viết $V$ và tính toạ độ camera của gốc thế giới.

<details>
<summary>Đáp án</summary>

$V = R_c^TT(-c) = R_y(180^\circ)T(0, 0, -5)$ (vì $R_y(180^\circ)^T = R_y(180^\circ)$). Gốc: $T(0, 0, -5)$ cho $(0, 0, -5)$, rồi $R_y(180^\circ)$ cho $(0, 0, 5)$: gốc nằm trước camera $5$ đơn vị theo trục nhìn.

</details>

**Bài tập 3.** Với quy ước vectơ hàng, viết lại $p' = PVMp$.

<details>
<summary>Đáp án</summary>

$p'^T = p^TM^TV^TP^T$: đọc từ trái sang phải theo thứ tự thực hiện.

</details>

**Bài tập 4.** Với $A = \operatorname{diag}(1, 3, 1)$, tính pháp tuyến biến đổi của mặt phẳng có pháp tuyến $n = (0, 1, 1)$ và kiểm tra với tiếp tuyến $t = (0, 1, -1)$.

<details>
<summary>Đáp án</summary>

$n' = (A^{-1})^Tn = (0, \tfrac13, 1)$, $t' = At = (0, 3, -1)$, $n' \cdot t' = 1 - 1 = 0$.

</details>

## Bài tập tổng hợp Chương 12 (10 bài)

1. Viết ma trận tịnh tiến $3\times 3$ trong tọa độ thuần nhất 2D dịch chuyển điểm đi $(\Delta x, \Delta y) = (4, -3)$.
2. Áp dụng phép quay $90^\circ$ quanh gốc rồi tịnh tiến $(2, 1)$ cho điểm $(1, 0)$.
3. Đảo thứ tự ở bài 2 (tịnh tiến trước, quay sau) và so sánh kết quả.
4. Viết ma trận $3\times 3$ quay điểm $(x, y)$ một góc $\theta$ quanh tâm bất kỳ $(c_x, c_y)$.
5. Viết ma trận $4\times 4$ quay góc $\theta$ quanh trục $Oz$ trong $\mathbb{R}^3$.
6. Tính tích $T(0, 0, -5) R_y(\pi/2)$ tác động lên điểm $(1, 0, 0, 1)^T$.
7. Trong phép chiếu phối cảnh đơn giản $(x, y, z) \mapsto (d\cdot x/z, d\cdot y/z)$, viết ma trận $4\times 4$ tương ứng trước khi chia cho tọa độ thứ tư $w$.
8. Chứng minh ma trận $R_z(\alpha) R_z(\beta) = R_z(\alpha + \beta)$.
9. Tại sao vectơ hướng (như vectơ pháp tuyến) dùng tọa độ thuần nhất $w = 0$ thay vì $w = 1$?
10. Tìm ma trận nghịch đảo của phép tịnh tiến $T(a, b, c)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 12)</summary>

1. $\begin{pmatrix} 1 & 0 & 4 \\ 0 & 1 & -3 \\ 0 & 0 & 1 \end{pmatrix}$.
2. $(1, 0) \to (0, 1) \to (2, 2)$.
3. $(1, 0) \to (3, 1) \to (-1, 3)$ (khác hoàn toàn!).
4. $T(c_x, c_y) R(\theta) T(-c_x, -c_y)$.
5. $\text{diag}(R_2(\theta), 1, 1)$.
6. $(0, 0, -6, 1)^T$.
7. Hàng cuối là $(0, 0, 1/d, 0)$ (hoặc $d$ ở đường chéo và $w = z$).
8. Dùng công thức cộng $\sin, \cos$.
9. Để phép tịnh tiến không làm thay đổi vectơ hướng.
10. $T(-a, -b, -c)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Vectơ cột: phép áp dụng trước đứng bên phải; ma trận mô hình $M = TRS$.
- Chuỗi tới màn hình: $p \sim PVMp_{\text{vật}}$.
- Ma trận nhìn $V = (T(c)R_c)^{-1} = R_c^TT(-c)$.
- Vectơ hàng: $p'^T = p^TM^TV^TP^T$, mọi ma trận chuyển vị.
- Pháp tuyến biến đổi theo $(A^{-1})^T$.
</div>
