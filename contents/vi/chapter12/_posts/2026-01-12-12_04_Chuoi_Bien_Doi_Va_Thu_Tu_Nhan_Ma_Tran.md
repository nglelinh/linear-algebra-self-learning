---
layout: post
title: "Chuỗi biến đổi và thứ tự nhân ma trận"
chapter: '12'
order: 4
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Ghép ma trận mô hình, nhìn và chiếu thành P·V·M theo đúng thứ tự; ma trận nhìn là nghịch đảo tư thế camera; quy ước vector cột và vector hàng; biến đổi pháp tuyến."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- sắp đúng thứ tự $M = TRS$ cho ma trận mô hình và chuỗi $PVM$ từ tọa độ vật tới màn hình;
- dựng ma trận nhìn $V$ là nghịch đảo của tư thế camera, dùng $(AB)^{-1} = B^{-1}A^{-1}$;
- chuyển giữa quy ước vector cột và vector hàng, và biến đổi pháp tuyến bằng $(M^{-1})^T$.

</div>

## 1. Bài toán mở đầu

Một lập trình viên muốn phóng to một chiếc ghế gấp đôi, xoay nó $90^\circ$ quanh trục đứng, rồi đặt nó tại vị trí $(3, 0, 0)$ trong phòng. Viết `M = S * R * T` thì chiếc ghế bay lơ lửng ở chỗ lạ và to gấp đôi khoảng cách mong muốn. Lỗi không nằm ở từng ma trận riêng lẻ mà ở **thứ tự nhân**. Đây là lỗi phổ biến nhất trong lập trình đồ họa.

**Câu hỏi:** Phải sắp xếp thứ tự nhân các ma trận mô hình, ma trận nhìn và ma trận chiếu như thế nào từ vật thể tới màn hình, và tại sao vector pháp tuyến lại biến đổi khác với vị trí của điểm?

## 2. Trực giác và Khám phá

Với quy ước **vector cột** ($p' = Mp$), vector đứng ở ngoài cùng bên phải nên ma trận nằm sát nó nhất sẽ tác động đầu tiên. Để đặt một vật vào thế giới, ta luôn **co giãn** ($S$) quanh tâm của chính vật đó trước, rồi **quay** ($R$) nó tại chỗ, và cuối cùng mới **dời** ($T$) tới vị trí mong muốn trong phòng — tức $M = T R S$. Nếu dời trước rồi mới phóng to, khoảng cách tới gốc cũng bị nhân đôi theo!

Tương tự, khi đặt camera vào cảnh tại tư thế $C = T(c) R_c$, ta không thể để camera di chuyển mà muốn "kéo cả thế giới" về sao cho camera nằm tại gốc tọa độ và nhìn đúng trục quy ước. Phép kéo đó chính là phép **hoàn tác** $V = C^{-1}$. Còn đối với vector pháp tuyến của bề mặt (dùng để tính ánh sáng), nếu vật bị kéo dãn theo một trục, pháp tuyến không thể kéo dãn cùng chiều với tiếp tuyến mà phải biến đổi ngược lại để giữ nguyên góc vuông.

{% include interactive-frame.html path="interactives/chapter12/dong_nhat_2d.html?mode=order" title="Minh hoạ: T·R khác R·T" description="Cùng một phép quay và tịnh tiến, đổi thứ tự nhân cho ra hai kết quả khác nhau." height="640px" %}

### Video ngắn: Thứ tự nhân ma trận P·V·M và ma trận pháp tuyến

{% include reel.html src="la-1204-transform-order-pvm.mp4" caption="Tại sao phải nhân theo thứ tự T·R·S, quy ước cột vs hàng và ma trận pháp tuyến (A⁻¹)ᵀ trong đồ họa 3D." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ma trận mô hình và chuỗi $PVM$).** Với quy ước **vector cột** ($p' = Mp$), ma trận mô hình chuẩn là

$$
M = T\,R\,S,
$$

và đường đi của một đỉnh từ dữ liệu của vật tới màn hình là

$$
p_{\text{màn hình}} \sim P\,V\,M\,p_{\text{vật}},
$$

trong đó:
- $M$ (model): tọa độ vật $\to$ tọa độ thế giới;
- $V$ (view): tọa độ thế giới $\to$ tọa độ camera;
- $P$ (projection): tọa độ camera $\to$ tọa độ ảnh, kèm phép chia phối cảnh (Bài 12-03).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ma trận nhìn $V$).** Nếu tư thế camera trong thế giới là $C = T(c)R_c$ (quay theo $R_c$ rồi dời tới $c$), thì ma trận nhìn là nghịch đảo của tư thế camera:

$$
V = C^{-1} = (T(c)R_c)^{-1} = R_c^{-1}T(c)^{-1} = R_c^T\,T(-c).
$$
</div>

Thứ tự đảo lại theo quy tắc $(AB)^{-1} = B^{-1}A^{-1}$ (Bài 03-04): trước hết dời thế giới để đưa camera về gốc, rồi quay ngược lại.

**Quy ước vector hàng.** Một số thư viện viết điểm là **vector hàng** và nhân bên phải: $p'^T = p^TM^T$. Chuyển vị hai vế của $p' = TRSp$ cho

$$
p'^T = p^T\,S^T\,R^T\,T^T.
$$

Thứ tự đọc trở thành từ trái sang phải theo thứ tự thực hiện, và mọi ma trận bị chuyển vị. Hai quy ước cho cùng kết quả hình học; lỗi chỉ xảy ra khi trộn lẫn chúng.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Biến đổi pháp tuyến).** Nếu các vector tiếp tuyến biến đổi theo $A$ (khối $3 \times 3$ khả nghịch của $M$), thì vector pháp tuyến phải biến đổi theo $(A^{-1})^T$ để giữ tính vuông góc.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Nếu $n^Tt = 0$ với mọi tiếp tuyến $t$, thì với $n' = (A^{-1})^Tn$ và $t' = At$, ta có:

$$
n'^Tt' = \big((A^{-1})^Tn\big)^T (At) = n^T A^{-1} A t = n^Tt = 0.
$$
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 ($TRS$ và $SRT$).** Cho $S = $ co giãn hệ số $2$, $R = R_z(90^\circ)$, $T = $ dời $(3, 0, 0)$, áp dụng cho điểm $p = (1, 0, 0)$ của vật.

- Đúng, $TRSp$: $S$ cho $(2, 0, 0)$, $R$ cho $(0, 2, 0)$, $T$ cho $(3, 2, 0)$.
- Sai, $SRTp$: $T$ cho $(4, 0, 0)$, $R$ cho $(0, 4, 0)$, $S$ cho $(0, 8, 0)$: vị trí cũng bị phóng to và quay.

Ma trận $4 \times 4$ của $TRS$ là

$$
M = \begin{bmatrix} 0 & -2 & 0 & 3 \\ 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix},
$$

với khối $3 \times 3$ trên trái là $RS$ và cột cuối là vị trí của vật.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Ma trận nhìn và pháp tuyến).**
- **Ma trận nhìn:** Camera ở $c = (0, 0, -5)$, không quay ($R_c = I$), nhìn theo chiều dương trục $z$. Khi đó $V = T(0, 0, 5)$. Điểm thế giới $(3, 2, 0)$ của Ví dụ 1 có tọa độ camera $(3, 2, 5)$, và với tiêu cự $f = 1$ chiếu thành $(0{,}6;\ 0{,}4)$ trên màn hình.
- **Biến đổi pháp tuyến:** Với $A = \operatorname{diag}(2, 1, 1)$, mặt phẳng $x + y = 0$ có pháp tuyến $n = (1, 1, 0)^T$ và tiếp tuyến $t = (1, -1, 0)^T$. Sau biến đổi, $t' = (2, -1, 0)^T$. Nếu biến đổi pháp tuyến "như điểm", $An = (2, 1, 0)^T$ cho $(2, 1, 0) \cdot (2, -1, 0) = 3 \neq 0$ (sai). Còn $(A^{-1})^Tn = (\tfrac12, 1, 0)^T$ cho tích vô hướng $1 - 1 = 0$ (đúng). Với phép quay thuần túy, $(R^{-1})^T = R$ nên không có sự khác biệt.
</div>

## 5. Ứng dụng

**Shader đỉnh trên GPU.** Trong mọi engine 3D (Unity, Unreal, three.js), chương trình chạy trên GPU cho mỗi đỉnh (vertex shader) về cơ bản chỉ gồm hai dòng chính:

- `gl_Position = P * V * M * vec4(pos, 1.0);`
- `normal = normalMatrix * n;` với `normalMatrix` chính là $((VM)_{3 \times 3}^{-1})^T$.

Toàn bộ Chương 12 từ tọa độ thuần nhất, phép quay 3D, phép chiếu phối cảnh cho tới thứ tự nhân ma trận đều hội tụ vào hai dòng lệnh đó.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản
**Bài 01-01.** Cho điểm vật $p = (2, 0, 1)^T$, phép co giãn $S = \operatorname{diag}(2, 2, 2, 1)$ và phép tịnh tiến $T(1, -3, 0)$. Tính $TSp$ và $STp$.

<details markdown="1">
<summary>Đáp án</summary>

- $TSp$: $Sp = (4, 0, 2)^T \xrightarrow{T} (5, -3, 2)^T$.
- $STp$: $Tp = (3, -3, 1)^T \xrightarrow{S} (6, -6, 2)^T$.

</details>

### Bậc 2: Hiểu khái niệm
**Bài 02-01.** Vì sao ma trận $4 \times 4$ dùng để biến đổi pháp tuyến thường chỉ lấy khối $3 \times 3$ trên trái $((VM)_{3 \times 3}^{-1})^T$ nhân với vector hướng $n$ (có $w = 0$)?

<details markdown="1">
<summary>Đáp án</summary>

Pháp tuyến là một vector hướng ($w = 0$), chỉ quan tâm đến hướng vuông góc với bề mặt chứ không phụ thuộc vị trí tịnh tiến. Khối $3 \times 3$ trên trái chứa toàn bộ phần quay và co giãn, đủ để tính $(A^{-1})^T n$.

</details>

### Bậc 3: Phân tích và Chứng minh
**Bài 03-01.** Chứng minh rằng nếu $M = RS$ với $R \in SO(3)$ và $S = \operatorname{diag}(s_x, s_y, s_z)$ ($s_x, s_y, s_z > 0$), thì ma trận biến đổi pháp tuyến bằng $(M^{-1})^T = R S^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $M = RS$, ta có $M^{-1} = S^{-1} R^{-1} = S^{-1} R^T$. Lấy chuyển vị hai vế:
$$(M^{-1})^T = (S^{-1} R^T)^T = (R^T)^T (S^{-1})^T = R S^{-1},$$
vì $S^{-1}$ là ma trận đường chéo nên đối xứng. Điều này cho thấy pháp tuyến được co giãn nghịch đảo theo $S^{-1}$ rồi mới quay theo cùng ma trận $R$.

</details>

### Bậc 4: So sánh và Tư duy phản biện
**Bài 04-01.** So sánh hai trường hợp co giãn: (a) co giãn đều $S = cI_3$ ($c > 0$) và (b) co giãn không đều $S = \operatorname{diag}(1, 2, 1)$. Trong trường hợp nào ta có thể dùng trực tiếp $M_{3\times 3}$ cho pháp tuyến (sau khi chuẩn hóa độ dài) mà không làm sai hướng?

<details markdown="1">
<summary>Đáp án</summary>

Với co giãn đều $A = c R$, $(A^{-1})^T = \frac{1}{c} R = \frac{1}{c^2} A$, chỉ khác một hằng số dương nên sau khi chuẩn hóa độ dài sẽ cho **cùng một hướng**. Với co giãn không đều, phương của $An$ khác phương của $(A^{-1})^T n$, nên bắt buộc phải dùng $(A^{-1})^T$.

</details>

### Bậc 5: Khám phá mở rộng
**Bài 05-01.** Một robot có cánh tay gồm hai khớp nối liên tiếp: vai xoay góc $\theta_1$ và dời dọc cánh tay dài $L_1$, khuỷu tay xoay góc $\theta_2$ và dời dọc cẳng tay dài $L_2$. Hãy viết biểu thức tích các ma trận thuần nhất $3 \times 3$ cho vị trí đầu bàn tay robot trong hệ tọa độ thân robot (bài toán động học thuận).

---

**Luyện tập thêm.** Các bài tập dưới đây giúp củng cố thứ tự nhân $PVM$, ma trận nhìn, quy ước vector hàng/cột và biến đổi pháp tuyến.

**Bài tập 1.** Viết ma trận $3 \times 3$ (2D, tọa độ thuần nhất) của chuỗi: co giãn hệ số $3$, quay $90^\circ$, dời tới $(1, 2)$. Ảnh của $(1, 1)$ là gì?

<details>
<summary>Đáp án</summary>

$TRS = \begin{bmatrix} 0 & -3 & 1 \\ 3 & 0 & 2 \\ 0 & 0 & 1 \end{bmatrix}$. $(1, 1) \mapsto (-3 + 1, 3 + 2) = (-2, 5)$.

</details>

**Bài tập 2.** Camera đặt bằng $R_c = R_y(180^\circ)$ rồi dời tới $c = (0, 0, 5)$ (đứng ở $z = 5$ nhìn về gốc). Viết $V$ và tính tọa độ camera của gốc thế giới.

<details>
<summary>Đáp án</summary>

$V = R_c^TT(-c) = R_y(180^\circ)T(0, 0, -5)$ (vì $R_y(180^\circ)^T = R_y(180^\circ)$). Gốc: $T(0, 0, -5)$ cho $(0, 0, -5)$, rồi $R_y(180^\circ)$ cho $(0, 0, 5)$: gốc nằm trước camera $5$ đơn vị theo trục nhìn.

</details>

**Bài tập 3.** Với quy ước vector hàng, viết lại $p' = PVMp$.

<details>
<summary>Đáp án</summary>

$p'^T = p^TM^TV^TP^T$: đọc từ trái sang phải theo thứ tự thực hiện.

</details>

**Bài tập 4.** Với $A = \operatorname{diag}(1, 3, 1)$, tính pháp tuyến biến đổi của mặt phẳng có pháp tuyến $n = (0, 1, 1)$ và kiểm tra với tiếp tuyến $t = (0, 1, -1)$.

<details>
<summary>Đáp án</summary>

$n' = (A^{-1})^Tn = (0, \tfrac13, 1)$, $t' = At = (0, 3, -1)$, $n' \cdot t' = 1 - 1 = 0$.

</details>

### Bài tập tổng hợp Chương 12 (10 bài)

1. Viết ma trận tịnh tiến $3\times 3$ trong tọa độ thuần nhất 2D dịch chuyển điểm đi $(\Delta x, \Delta y) = (4, -3)$.
2. Áp dụng phép quay $90^\circ$ quanh gốc rồi tịnh tiến $(2, 1)$ cho điểm $(1, 0)$.
3. Đảo thứ tự ở bài 2 (tịnh tiến trước, quay sau) và so sánh kết quả.
4. Viết ma trận $3\times 3$ quay điểm $(x, y)$ một góc $\theta$ quanh tâm bất kỳ $(c_x, c_y)$.
5. Viết ma trận $4\times 4$ quay góc $\theta$ quanh trục $Oz$ trong $\mathbb{R}^3$.
6. Tính tích $T(0, 0, -5) R_y(\pi/2)$ tác động lên điểm $(1, 0, 0, 1)^T$.
7. Trong phép chiếu phối cảnh đơn giản $(x, y, z) \mapsto (d\cdot x/z, d\cdot y/z)$, viết ma trận $4\times 4$ tương ứng trước khi chia cho tọa độ thứ tư $w$.
8. Chứng minh ma trận $R_z(\alpha) R_z(\beta) = R_z(\alpha + \beta)$.
9. Tại sao vector hướng (như vector pháp tuyến) dùng tọa độ thuần nhất $w = 0$ thay vì $w = 1$?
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
9. Để phép tịnh tiến không làm thay đổi vector hướng.
10. $T(-a, -b, -c)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Vector cột: phép áp dụng trước đứng bên phải; ma trận mô hình $M = TRS$.
- Chuỗi tới màn hình: $p \sim PVMp_{\text{vật}}$.
- Ma trận nhìn $V = (T(c)R_c)^{-1} = R_c^TT(-c)$.
- Vector hàng: $p'^T = p^TM^TV^TP^T$, mọi ma trận chuyển vị.
- Pháp tuyến biến đổi theo $(A^{-1})^T$.
</div>
