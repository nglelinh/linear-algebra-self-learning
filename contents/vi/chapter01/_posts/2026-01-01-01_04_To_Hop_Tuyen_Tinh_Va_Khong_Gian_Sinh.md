---
layout: post
title: "Tổ hợp tuyến tính và không gian sinh"
chapter: '01'
order: 4
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Tổ hợp tuyến tính, span của một họ vector, và cách kiểm tra một vector có nằm trong span hay không."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một vector dưới dạng tổ hợp tuyến tính của các vector cho trước, hoặc chỉ ra rằng không viết được;
- mô tả bằng hình học span của một, hai, ba vector trong $\mathbb{R}^2$ và $\mathbb{R}^3$;
- chứng minh span đóng với phép cộng và phép nhân với số.

</div>

## 1. Bài toán mở đầu

Một trại chăn nuôi có hai loại thức ăn. Mỗi kg loại A chứa 20 g đạm và 5 g chất béo; mỗi kg loại B chứa 10 g đạm và 10 g chất béo.

**Câu hỏi:** Muốn cho đàn vật nuôi đúng 50 g đạm và 25 g chất béo thì trộn bao nhiêu kg mỗi loại, và nói chung có thể tạo ra được tập hợp những khẩu phần nào từ hai loại thức ăn này?

Gọi số kg là $a$ và $b$. Ta cần

$$
a\,(20, 5) + b\,(10, 10) = (50, 25).
$$

Từ $20a + 10b = 50$ và $5a + 10b = 25$, trừ hai phương trình được $15a = 25$, nên $a = b = 5/3$. Vế trái gọi là một *tổ hợp tuyến tính* của hai vector thức ăn. Câu hỏi "trộn được những khẩu phần nào" là câu hỏi về *không gian sinh* của chúng.

## 2. Trực giác và Khám phá

### Hình ảnh bước đi và không gian sinh trong $\mathbb{R}^2$, $\mathbb{R}^3$

Ta có thể hình dung mỗi $v_i$ là một loại bước đi. Một tổ hợp tuyến tính là một lộ trình: đi $c_1$ bước loại 1, $c_2$ bước loại 2, ... Hệ số âm nghĩa là đi lùi, hệ số không nguyên nghĩa là đi một phần bước.

- Span của một vector $v \ne 0$ là đường thẳng qua gốc chứa $v$. Span của vector $0$ chỉ là $\{0\}$.
- Span của hai vector không cùng phương trong $\mathbb{R}^3$ là mặt phẳng qua gốc chứa chúng. Nếu hai vector cùng phương, span chỉ là một đường thẳng.
- Span của ba vector trong $\mathbb{R}^3$ là cả $\mathbb{R}^3$ nếu chúng không cùng nằm trên một mặt phẳng qua gốc.

Span luôn chứa gốc $0$ (lấy mọi hệ số bằng 0). Vì vậy đường thẳng $x = (1, 0) + t(0, 1)$ không phải là span của vector nào: nó không đi qua gốc.

### Tương tác: Tổ hợp tuyến tính và không gian sinh

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=span" title="Minh hoạ: tổ hợp tuyến tính và không gian sinh" description="Kéo a, b và các hệ số c₁, c₂; bấm “Quét mọi tổ hợp” để thấy span{a, b}." height="640px" %}

### Video ngắn: Tổ hợp tuyến tính phủ kín mặt phẳng

{% include reel.html src="linear-combination-span.mp4" caption="Co giãn a, nối thêm d · b, lưới do a và b dựng nên phủ kín mặt phẳng; kéo b về cùng phương với a thì lưới sụp thành một đường thẳng. Bản im lặng." %}

{% include living-textbook.html src="living_textbook_span.mp4" caption="Video Living Textbook: Tổ hợp tuyến tính và không gian sinh — trực giác hình học quy tắc hình bình hành." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tổ hợp tuyến tính).** Cho các vector $v_1, \dots, v_k \in \mathbb{R}^n$. Một *tổ hợp tuyến tính* của chúng là vector dạng

$$
c_1 v_1 + c_2 v_2 + \cdots + c_k v_k, \qquad c_1, \dots, c_k \in \mathbb{R}.
$$

Các số $c_i$ gọi là *hệ số* của tổ hợp.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Span).** *Không gian sinh* (span) của $v_1, \dots, v_k$ là tập mọi tổ hợp tuyến tính của chúng:

$$
\operatorname{span}\{v_1, \dots, v_k\} = \{\, c_1 v_1 + \cdots + c_k v_k : c_i \in \mathbb{R} \,\}.
$$

Quy ước $\operatorname{span}\varnothing = \{0\}$. Nếu $\operatorname{span}\{v_1, \dots, v_k\} = \mathbb{R}^n$, ta nói họ này *sinh ra* $\mathbb{R}^n$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Span đóng với hai phép toán).** Cho $S = \operatorname{span}\{v_1, \dots, v_k\}$. Nếu $x, y \in S$ và $c \in \mathbb{R}$ thì $x + y \in S$ và $c\,x \in S$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $x = \sum a_i v_i$ và $y = \sum b_i v_i$. Theo Định lý 1 của Bài 01-01, $x + y = \sum (a_i + b_i) v_i$ và $c\,x = \sum (c a_i) v_i$. Cả hai đều là tổ hợp tuyến tính của $v_1, \dots, v_k$, nên thuộc $S$.
</div>

Một tập con của $\mathbb{R}^n$ chứa $0$ và đóng với hai phép toán gọi là *không gian con*. Chương 05 sẽ nghiên cứu khái niệm này kỹ hơn.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Thêm vector thừa không làm span lớn hơn).** Nếu $w \in \operatorname{span}\{v_1, \dots, v_k\}$ thì

$$
\operatorname{span}\{v_1, \dots, v_k, w\} = \operatorname{span}\{v_1, \dots, v_k\}.
$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tập bên phải nằm trong tập bên trái: lấy hệ số của $w$ bằng 0. Ngược lại, viết $w = \sum a_i v_i$. Một tổ hợp $\sum c_i v_i + c\,w = \sum (c_i + c\,a_i) v_i$ thuộc tập bên phải.
</div>

## 4. Ví dụ minh họa và Tính toán

Câu hỏi "$b \in \operatorname{span}\{v_1, \dots, v_k\}$?" tương đương với câu hỏi: hệ phương trình $c_1 v_1 + \cdots + c_k v_k = b$ (ẩn là $c_1, \dots, c_k$) có nghiệm không? Chương 02 cho một thuật toán tổng quát; với các ví dụ nhỏ ta giải trực tiếp.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $v_1 = (1, 0, 1)$, $v_2 = (0, 1, 1)$. Vector $b = (2, 3, 5)$ có thuộc span không?

Hệ $c_1 v_1 + c_2 v_2 = b$ là $c_1 = 2$, $c_2 = 3$, $c_1 + c_2 = 5$. Hai phương trình đầu cho $c_1 = 2$, $c_2 = 3$, và phương trình thứ ba đúng: $2 + 3 = 5$. Vậy $b = 2v_1 + 3v_2$.

Với $b' = (2, 3, 4)$: hai phương trình đầu vẫn ép $c_1 = 2$, $c_2 = 3$, nhưng $2 + 3 \ne 4$. Vậy $b' \notin \operatorname{span}\{v_1, v_2\}$.

Hình học: span là mặt phẳng qua gốc. Pháp tuyến của nó là $v_1 \times v_2 = (-1, -1, 1)$, tức mặt phẳng $z = x + y$. Điểm $(2, 3, 5)$ nằm trên mặt phẳng này, còn $(2, 3, 4)$ ở dưới nó một đơn vị.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Chứng minh $u = (1, 2)$ và $w = (3, 1)$ sinh ra $\mathbb{R}^2$.

Với $b = (b_1, b_2)$ tuỳ ý, giải $c_1 + 3c_2 = b_1$, $2c_1 + c_2 = b_2$. Nhân phương trình đầu với 2 rồi trừ phương trình sau: $5 c_2 = 2b_1 - b_2$. Vậy

$$
c_2 = \frac{2b_1 - b_2}{5}, \qquad c_1 = b_1 - 3c_2 = \frac{3b_2 - b_1}{5}.
$$

Hệ luôn có nghiệm, nên mọi $b$ đều thuộc span. Với $b = (7, 4)$ ta được lại $c_1 = 1$, $c_2 = 2$ như ở Bài 01-01. Hình học: hai họ đường thẳng song song với $u$ và $w$ tạo thành một lưới xiên phủ kín mặt phẳng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Span của $(1, 2)$ và $(2, 4)$ là gì? Vì $(2, 4) = 2(1, 2)$, theo Định lý 2 span chỉ là đường thẳng $\{t(1, 2)\}$, tức đường $y = 2x$. Điểm $(1, 0)$ không tới được.
</div>

## 5. Ứng dụng

Quay lại bài toán mở đầu. Hai vector $(20, 5)$ và $(10, 10)$ không cùng phương, nên span của chúng là cả $\mathbb{R}^2$: mọi cặp (đạm, chất béo) đều đạt được *nếu cho phép hệ số âm*. Trong thực tế số kg không thể âm, nên chỉ đạt được các khẩu phần nằm trong góc giữa hai vector, tức các tổ hợp với $a, b \ge 0$. Ví dụ khẩu phần $(10, 20)$ đòi hỏi $a = -2/3 < 0$, không trộn được. Tập các tổ hợp với hệ số không âm gọi là *nón*; nó là đối tượng chính của quy hoạch tuyến tính trong khóa Tối ưu.

Cùng ý đó xuất hiện trong pha màu (màn hình trộn đỏ, lục, lam với cường độ không âm), trong hóa học (cân bằng phương trình phản ứng), và trong học máy (lớp tuyến tính của mạng nơ-ron tính tổ hợp tuyến tính của các đặc trưng).

## 6. Bài tập và mở rộng

**Bậc 1: Tính toán cơ bản.**

1. Vector $b = (4, -1, 7)$ có phải là tổ hợp tuyến tính của $v_1 = (1, 0, 2)$ và $v_2 = (2, -1, 3)$ không? Nếu có, hãy tìm các hệ số.
2. Cho $u = (1, 3)$ và $v = (-2, 1)$. Tìm các hệ số $c_1, c_2$ để $c_1 u + c_2 v = (5, 8)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Giải $c_1(1, 0, 2) + c_2(2, -1, 3) = (4, -1, 7)$: thành phần thứ hai cho $-c_2 = -1 \implies c_2 = 1$; thành phần đầu cho $c_1 + 2(1) = 4 \implies c_1 = 2$. Kiểm tra thành phần ba: $2(2) + 1(3) = 7$ (đúng). Vậy $b = 2v_1 + v_2$.
2. Hệ $c_1 - 2c_2 = 5$ và $3c_1 + c_2 = 8 \implies c_2 = 8 - 3c_1$. Thế vào phương trình đầu: $c_1 - 2(8 - 3c_1) = 5 \implies 7c_1 = 21 \implies c_1 = 3$, suy ra $c_2 = -1$.

</details>

**Bậc 2: Hiểu khái niệm.**

3. Tập $L = \{(1, 2) + t(3, -1) : t \in \mathbb{R}\}$ có thể là $\operatorname{span}(S)$ của một tập $S$ nào đó không? Vì sao?
4. Nếu $v_1, v_2 \in \mathbb{R}^3$ thoả mãn $\operatorname{span}\{v_1, v_2\}$ chỉ là một đường thẳng đi qua gốc tọa độ, thì mối quan hệ giữa $v_1$ và $v_2$ là gì?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. **Không.** Mọi $\operatorname{span}(S)$ đều phải chứa vector không $(0, 0)$. Đường thẳng $L$ không đi qua $(0, 0)$ (vì $1 + 3t = 0 \implies t = -1/3$, khi đó $2 - t = 7/3 \ne 0$).
4. Một trong hai vector là bội của vector kia (chúng cùng phương, hoặc có ít nhất một vector bằng $0$).

</details>

**Bậc 3: Phân tích và Chứng minh.**

5. Cho $u, v, w \in \mathbb{R}^n$. Chứng minh rằng $\operatorname{span}\{u, v, w\} = \operatorname{span}\{u, u + v, u + v + w\}$.
6. Giả sử $S_1 \subseteq S_2 \subseteq \mathbb{R}^n$. Chứng minh rằng $\operatorname{span}(S_1) \subseteq \operatorname{span}(S_2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Mỗi vector $u$, $u+v$, $u+v+w$ đều là tổ hợp tuyến tính của $\{u, v, w\}$, nên $\operatorname{span}\{u, u+v, u+v+w\} \subseteq \operatorname{span}\{u, v, w\}$. Ngược lại, $u = u$, $v = (u+v) - u$, $w = (u+v+w) - (u+v)$, nên cả $u, v, w$ đều thuộc $\operatorname{span}\{u, u+v, u+v+w\}$, suy ra chiều bao hàm ngược lại.
6. Mọi phần tử $x \in \operatorname{span}(S_1)$ là tổ hợp tuyến tính của hữu hạn phần tử thuộc $S_1$. Vì $S_1 \subseteq S_2$, các phần tử này cũng thuộc $S_2$, nên $x \in \operatorname{span}(S_2)$.

</details>

**Bậc 4: So sánh và Tư duy phản biện.**

7. Một sinh viên nói: *"Nếu hai vector $u, v \in \mathbb{R}^3$ đều khác $0$ và không cùng phương, đồng thời $w \in \mathbb{R}^3$ cũng khác $0$, thì $\operatorname{span}\{u, v, w\}$ chắc chắn bằng cả $\mathbb{R}^3$."* Nhận định này đúng hay sai? Nếu sai, hãy đưa ra phản ví dụ và điều kiện đúng.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

**Sai.** Nếu $w$ nằm ngay trong mặt phẳng $\operatorname{span}\{u, v\}$ (ví dụ $u = (1, 0, 0)$, $v = (0, 1, 0)$, $w = (1, 1, 0)$), thì theo Định lý 2, $\operatorname{span}\{u, v, w\} = \operatorname{span}\{u, v\}$ vẫn chỉ là mặt phẳng $z = 0$, không bằng $\mathbb{R}^3$. Điều kiện đúng là $w \notin \operatorname{span}\{u, v\}$.

</details>

**Bậc 5: Khám phá mở rộng.**

8. Trong đồ hoạ máy tính, một tam giác có ba đỉnh $A, B, C \in \mathbb{R}^3$. Tập hợp các tổ hợp $c_1 A + c_2 B + c_3 C$ với $c_1, c_2, c_3 \ge 0$ và $c_1 + c_2 + c_3 = 1$ (gọi là *tọa độ trọng tâm* hay *tổ hợp lồi*) tạo thành hình gì? Tại sao điều kiện $c_1 + c_2 + c_3 = 1$ lại xuất hiện khi ta chuyển từ không gian sinh (gắn với gốc $O$) sang hình học của các điểm?

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Vector $(1, 2, 3)$ có thuộc $\operatorname{span}\{(1, 1, 0), (0, 1, 1)\}$ không?

<details>
<summary>Đáp án</summary>

Hệ $c_1 = 1$, $c_1 + c_2 = 2$, $c_2 = 3$ mâu thuẫn ($c_2 = 1$ và $c_2 = 3$). Không thuộc.

</details>

**Bài tập 2 (cơ bản).** Tìm $h$ để $(1, h, 5) \in \operatorname{span}\{(1, 2, 1), (0, 1, 1)\}$.

<details>
<summary>Đáp án</summary>

Thành phần đầu cho $c_1 = 1$; thành phần cuối cho $1 + c_2 = 5$, $c_2 = 4$; thành phần giữa cho $h = 2 + 4 = 6$.

</details>

**Bài tập 3 (vận dụng).** Mô tả bằng một phương trình mặt phẳng tập $\operatorname{span}\{(1, 0, 2), (0, 1, -1)\}$.

<details>
<summary>Đáp án</summary>

Pháp tuyến $(1, 0, 2) \times (0, 1, -1) = (-2, 1, 1)$. Mặt phẳng qua gốc: $-2x + y + z = 0$, hay $z = 2x - y$.

</details>

**Bài tập 4 (vận dụng).** Chứng minh $\operatorname{span}\{u, w\} = \operatorname{span}\{u + w, u - w\}$ với mọi $u, w \in \mathbb{R}^n$.

<details>
<summary>Đáp án</summary>

$u + w$ và $u - w$ thuộc span bên trái, nên (Định lý 1) span bên phải nằm trong span bên trái. Ngược lại, $u = \tfrac12[(u+w) + (u-w)]$ và $w = \tfrac12[(u+w) - (u-w)]$ thuộc span bên phải.

</details>

**Bài tập 5 (nâng cao / lập trình).** Trong NumPy, dùng `np.linalg.lstsq(A, b)` với `A` có các cột $(1,0,1)$, $(0,1,1)$ và lần lượt $b = (2,3,5)$, $b = (2,3,4)$. Quan sát phần dư (residual). Phần dư bằng 0 nói lên điều gì?

<details>
<summary>Đáp án</summary>

Với $b = (2,3,5)$ phần dư bằng 0 và nghiệm là $(2, 3)$: $b$ thuộc span. Với $b = (2,3,4)$ phần dư dương: $b$ không thuộc span, và hàm trả về tổ hợp gần $b$ nhất. Đây là bài toán bình phương tối thiểu của Chương 08.

</details>

**Bài tập 6 (cơ bản).** Viết vector $b = (5, 1)$ thành tổ hợp tuyến tính của $v_1 = (2, -1)$ và $v_2 = (1, 2)$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Giải $c_1(2, -1) + c_2(1, 2) = (5, 1)$: ta có $2c_1 + c_2 = 5$ và $-c_1 + 2c_2 = 1$. Nhân phương trình thứ hai với $2$ rồi cộng vào phương trình đầu được $5c_2 = 7 \implies c_2 = \tfrac75$, suy ra $c_1 = \tfrac95$. Vậy $b = \tfrac95 v_1 + \tfrac75 v_2$.

</details>

**Bài tập 7 (cơ bản).** Cho $v_1 = (1, 0, 1)$, $v_2 = (0, 1, 1)$, $v_3 = (1, 1, 2)$. Tập $\operatorname{span}\{v_1, v_2, v_3\}$ là một đường thẳng, một mặt phẳng, hay toàn bộ $\mathbb{R}^3$?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Để ý $v_3 = v_1 + v_2$, nên $v_3$ là tổ hợp tuyến tính của $v_1, v_2$. Do đó $\operatorname{span}\{v_1, v_2, v_3\} = \operatorname{span}\{v_1, v_2\}$. Vì $v_1, v_2$ không cùng phương, tập sinh là một **mặt phẳng** qua gốc tọa độ (có phương trình $x + y - z = 0$).

</details>

**Bài tập 8 (vận dụng).** Hai loại thức ăn $F_1, F_2$ chứa (đạm, tinh bột) mỗi khẩu phần lần lượt là $(3, 2)$ và $(1, 4)$ gam. Có thể phối hợp $F_1, F_2$ với lượng không âm để đạt chính xác $(7, 14)$ gam không?

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Giải $x_1(3, 2) + x_2(1, 4) = (7, 14)$:
$3x_1 + x_2 = 7$ và $2x_1 + 4x_2 = 14 \iff x_1 + 2x_2 = 7$.
Trừ hai phương trình cho $2x_1 - x_2 = 0 \implies x_2 = 2x_1 \implies 5x_1 = 7 \implies x_1 = 1.4 \ge 0$, $x_2 = 2.8 \ge 0$. Có thể phối hợp được với $1.4$ khẩu phần $F_1$ và $2.8$ khẩu phần $F_2$.

</details>

**Bài tập 9 (vận dụng).** Tìm điều kiện trên $b_1, b_2, b_3$ để vector $b = (b_1, b_2, b_3)$ nằm trong $\operatorname{span}\{(1, 2, -1), (2, 1, 1)\}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Cả hai vector sinh đều vuông góc với $n = (1, 2, -1) \times (2, 1, 1) = (3, -3, -3)$, tức cùng hướng với $(1, -1, -1)$. Do đó $b$ thuộc span khi và chỉ khi $b \cdot (1, -1, -1) = 0$, tức $b_1 - b_2 - b_3 = 0$.

</details>

**Bài tập 10 (vận dụng).** Chứng minh rằng với mọi tập vector $S = \{v_1, \dots, v_k\} \subseteq \mathbb{R}^n$, $\operatorname{span}(S)$ luôn chứa vector $0$, đóng với phép cộng và đóng với phép nhân vô hướng.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

- Chọn mọi hệ số bằng $0$ cho thấy $0 = 0v_1 + \dots + 0v_k \in \operatorname{span}(S)$.
- Nếu $u = \sum c_i v_i$ và $w = \sum d_i v_i$, thì $u + w = \sum (c_i + d_i) v_i \in \operatorname{span}(S)$.
- Với mọi $\alpha \in \mathbb{R}$, $\alpha u = \sum (\alpha c_i) v_i \in \operatorname{span}(S)$.

</details>

**Bài tập 11 (nâng cao).** Cho $u, v, w \in \mathbb{R}^n$. Nếu $w \notin \operatorname{span}\{u, v\}$ nhưng $w \in \operatorname{span}\{u, v, z\}$, chứng minh rằng $z \in \operatorname{span}\{u, v, w\}$.

<details markdown="1">
<summary>Đáp án & Gợi ý</summary>

Vì $w \in \operatorname{span}\{u, v, z\}$, tồn tại $a, b, c \in \mathbb{R}$ sao cho $w = au + bv + cz$. Nếu $c = 0$ thì $w = au + bv \in \operatorname{span}\{u, v\}$, trái giả thiết. Vậy $c \ne 0$, suy ra:
$$z = \frac{1}{c}w - \frac{a}{c}u - \frac{b}{c}v \in \operatorname{span}\{u, v, w\}.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tổ hợp tuyến tính: $c_1 v_1 + \cdots + c_k v_k$. Span là tập mọi tổ hợp như vậy.
- Span luôn chứa $0$ và đóng với phép cộng, phép nhân với số; trong $\mathbb{R}^3$ nó là $\{0\}$, một đường thẳng, một mặt phẳng qua gốc, hoặc cả $\mathbb{R}^3$.
- $b \in \operatorname{span}\{v_i\}$ khi và chỉ khi hệ $\sum c_i v_i = b$ có nghiệm.
- Thêm một vector đã nằm trong span không làm span lớn hơn.
</div>
