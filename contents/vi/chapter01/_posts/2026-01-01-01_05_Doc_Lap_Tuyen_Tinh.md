---
layout: post
title: "Độc lập tuyến tính"
chapter: '01'
order: 5
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Họ vector độc lập hay phụ thuộc tuyến tính, cách kiểm tra, ý nghĩa hình học và tính duy nhất của hệ số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một họ vector độc lập hay phụ thuộc tuyến tính bằng cách giải hệ thuần nhất;
- khi họ phụ thuộc, tìm một hệ thức phụ thuộc cụ thể và viết một vector qua các vector còn lại;
- giải thích độc lập tuyến tính bằng hình học trong $\mathbb{R}^2$, $\mathbb{R}^3$;
- dùng tính duy nhất của hệ số trong tổ hợp tuyến tính.

</div>

## 1. Bài toán mở đầu

Ba vector $v_1 = (1, 2, 3)$, $v_2 = (4, 5, 6)$, $v_3 = (7, 8, 9)$ trông có vẻ "khác nhau". Nhưng

$$
v_1 - 2v_2 + v_3 = (1 - 8 + 7,\ 2 - 10 + 8,\ 3 - 12 + 9) = (0, 0, 0).
$$

**Câu hỏi:** Tại sao ba vector khác nhau này lại không sinh ra được cả $\mathbb{R}^3$, và làm thế nào để phát hiện một cách có hệ thống khi nào một vector trong họ chỉ là "dư thừa" theo các vector còn lại?

Từ đẳng thức trên suy ra $v_3 = 2v_2 - v_1$: vector thứ ba không mang thêm hướng mới nào. Ba vector này nằm trên cùng một mặt phẳng qua gốc, và span của chúng chỉ là mặt phẳng đó chứ không phải cả $\mathbb{R}^3$. Ta nói họ này *phụ thuộc tuyến tính*.

## 2. Trực giác và Khám phá

### Tổ hợp tầm thường và một số trường hợp đơn giản

Tổ hợp với mọi hệ số bằng 0 luôn cho $0$; ta gọi nó là tổ hợp *tầm thường*. Độc lập tuyến tính nghĩa là: tổ hợp tầm thường là cách duy nhất để về gốc.

- Một vector $v$ độc lập khi và chỉ khi $v \ne 0$.
- Họ nào chứa vector $0$ cũng phụ thuộc: $1 \cdot 0 = 0$ là hệ thức phụ thuộc.
- Hai vector phụ thuộc khi và chỉ khi một vector là bội của vector kia, tức chúng cùng phương.
- Ba vector trong $\mathbb{R}^3$ phụ thuộc khi và chỉ khi chúng cùng nằm trên một mặt phẳng qua gốc.

### Tương tác: Độc lập và phụ thuộc tuyến tính

{% include interactive-frame.html path="interactives/chapter01/to_hop_tuyen_tinh.html?mode=span" title="Minh hoạ: độc lập và phụ thuộc tuyến tính" description="Kéo b về cùng phương với a: lưới sụp thành một đường thẳng và det[a b] = 0." height="640px" %}

### Video ngắn: Khi b cùng phương với a (phần cuối của reel tổ hợp tuyến tính)

{% include reel.html src="linear-combination-span.mp4" caption="Xem từ 1:18: kéo b về cùng phương với a, diện tích ô lưới giảm về 0 và span chỉ còn một đường thẳng. Bản im lặng." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Độc lập và phụ thuộc tuyến tính).** Họ vector $v_1, \dots, v_k \in \mathbb{R}^n$ gọi là *độc lập tuyến tính* nếu đẳng thức

$$
c_1 v_1 + c_2 v_2 + \cdots + c_k v_k = 0
$$

chỉ xảy ra khi $c_1 = c_2 = \cdots = c_k = 0$. Ngược lại, nếu có các hệ số không đồng thời bằng 0 làm tổ hợp bằng $0$, họ gọi là *phụ thuộc tuyến tính*, và đẳng thức đó gọi là một *hệ thức phụ thuộc*.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phụ thuộc nghĩa là có vector thừa).** Với $k \ge 2$, họ $v_1, \dots, v_k$ phụ thuộc tuyến tính khi và chỉ khi có ít nhất một vector $v_j$ là tổ hợp tuyến tính của các vector còn lại.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử có hệ thức $c_1 v_1 + \cdots + c_k v_k = 0$ với một hệ số $c_j \ne 0$. Chuyển vế rồi chia cho $c_j$:

$$
v_j = -\frac{1}{c_j} \sum_{i \ne j} c_i v_i .
$$

Ngược lại, nếu $v_j = \sum_{i \ne j} a_i v_i$ thì $\sum_{i \ne j} a_i v_i - v_j = 0$ là một hệ thức phụ thuộc, vì hệ số của $v_j$ là $-1 \ne 0$.
</div>

Kết hợp với Định lý 2 của Bài 01-04: trong một họ phụ thuộc, bỏ đi vector thừa $v_j$ thì span không đổi. Họ độc lập là họ không có vector nào thừa.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hệ số duy nhất).** Họ $v_1, \dots, v_k$ độc lập tuyến tính khi và chỉ khi mọi vector $b \in \operatorname{span}\{v_1, \dots, v_k\}$ được viết *duy nhất* dưới dạng $b = c_1 v_1 + \cdots + c_k v_k$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử họ độc lập và $b = \sum c_i v_i = \sum d_i v_i$. Trừ hai đẳng thức: $\sum (c_i - d_i) v_i = 0$. Do độc lập, $c_i - d_i = 0$ với mọi $i$.

Ngược lại, giả sử mọi $b$ trong span có cách viết duy nhất. Lấy $b = 0$: tổ hợp tầm thường là một cách viết, nên đó là cách duy nhất. Đây chính là định nghĩa độc lập tuyến tính.
</div>

Định lý 2 là lý do ta cần họ độc lập: khi đó các hệ số $c_i$ là "tọa độ" của $b$, giống như tọa độ $(x, y)$ trên mặt phẳng. Chương 05 gọi một họ độc lập sinh ra cả không gian là *cơ sở*.

<div class="textbook-theorem" markdown="1">
**Định lý 3 (Quá nhiều vector thì phụ thuộc).** Mọi họ gồm nhiều hơn $n$ vector trong $\mathbb{R}^n$ đều phụ thuộc tuyến tính.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (cho $n = 2$).** Cho $u, v, w \in \mathbb{R}^2$. Nếu $u, v$ cùng phương thì họ đã phụ thuộc. Nếu không, theo cách làm ở Ví dụ 2 của Bài 01-04, $u, v$ sinh ra $\mathbb{R}^2$, nên $w$ là tổ hợp của $u, v$, và theo Định lý 1 họ phụ thuộc. Với $n$ tổng quát, đẳng thức $\sum c_i v_i = 0$ là một hệ thuần nhất $n$ phương trình, $k > n$ ẩn; Bài 02-05 chứng minh hệ như vậy luôn có nghiệm khác không.
</div>

## 4. Ví dụ minh họa và Tính toán

Để kiểm tra họ $v_1, \dots, v_k$: viết hệ $c_1 v_1 + \cdots + c_k v_k = 0$ theo từng thành phần, rồi giải. Nếu nghiệm duy nhất là $c = 0$ thì họ độc lập; nếu có nghiệm khác không thì nghiệm đó là một hệ thức phụ thuộc.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Kiểm tra $v_1 = (1, 0, 2)$, $v_2 = (0, 1, 1)$, $v_3 = (1, 1, 4)$.

Hệ $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ là

$$
c_1 + c_3 = 0, \qquad c_2 + c_3 = 0, \qquad 2c_1 + c_2 + 4c_3 = 0.
$$

Từ hai phương trình đầu, $c_1 = c_2 = -c_3$. Thế vào phương trình ba: $-2c_3 - c_3 + 4c_3 = c_3 = 0$. Vậy $c_1 = c_2 = c_3 = 0$, họ độc lập. Ba mũi tên này không cùng nằm trên một mặt phẳng, nên span của chúng là cả $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Đổi $v_3$ thành $(1, 1, 3)$. Lần này phương trình ba cho $-2c_3 - c_3 + 3c_3 = 0$, đúng với mọi $c_3$. Lấy $c_3 = 1$: $c_1 = c_2 = -1$, nên $-v_1 - v_2 + v_3 = 0$, tức $v_3 = v_1 + v_2$. Ba vector nằm trên mặt phẳng sinh bởi $v_1, v_2$, mặt phẳng có pháp tuyến $v_1 \times v_2 = (-2, -1, 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (có tham số).** Tìm $t$ để $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, t)$ phụ thuộc tuyến tính.

Hệ: $c_1 + c_2 = 0$, $c_1 + c_3 = 0$, $c_2 + t c_3 = 0$. Hai phương trình đầu cho $c_2 = c_3 = -c_1$. Phương trình ba: $-c_1 - t c_1 = -(1 + t) c_1 = 0$. Có nghiệm $c_1 \ne 0$ khi và chỉ khi $t = -1$. Khi đó $(1, 1, 0) - (1, 0, 1) - (0, 1, -1) = 0$.
</div>

## 5. Ứng dụng

Một bảng dữ liệu nhà đất có các cột: diện tích theo m², diện tích theo feet vuông, số phòng, giá. Cột thứ hai bằng $10.764$ lần cột thứ nhất. Hai cột này là hai vector trong $\mathbb{R}^m$ ($m$ là số căn nhà) và phụ thuộc tuyến tính.

Khi một mô hình hồi quy tuyến tính dùng cả hai cột, theo Định lý 2 hệ số của chúng không còn duy nhất: tăng hệ số cột m² thêm $10.764$ và giảm hệ số cột feet vuông đi $1$ cho đúng cùng một dự đoán. Phần mềm sẽ báo ma trận "suy biến" hoặc cho các hệ số rất lớn, trái dấu và vô nghĩa. Hiện tượng này gọi là *đa cộng tuyến*. Cách xử lý đơn giản nhất là bỏ cột thừa, đúng như Định lý 1 gợi ý.

## 6. Bài tập và mở rộng

**Bậc 1: Tính toán cơ bản.**

1. Kiểm tra xem bộ vector $v_1 = (1, 2, -1)$, $v_2 = (2, 1, 3)$, $v_3 = (4, 5, 1)$ độc lập hay phụ thuộc tuyến tính. Nếu phụ thuộc, hãy viết một hệ thức phụ thuộc cụ thể.
2. Tìm giá trị của $k$ để hai vector $(3, k)$ và $(-6, 4)$ phụ thuộc tuyến tính trong $\mathbb{R}^2$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Giải $c_1(1, 2, -1) + c_2(2, 1, 3) + c_3(4, 5, 1) = (0, 0, 0)$: nhận thấy $v_3 = 2v_1 + v_2$, nên $2v_1 + v_2 - v_3 = 0$. Họ **phụ thuộc tuyến tính**.
2. Để hai vector cùng phương, $(-6, 4) = -2(3, k) \implies 4 = -2k \implies k = -2$.

</details>

**Bậc 2: Hiểu khái niệm.**

3. Giả sử $\{v_1, v_2, v_3\}$ là một họ độc lập tuyến tính trong $\mathbb{R}^4$. Các tập con $\{v_1, v_2\}$ và $\{v_1, v_2, v_3, 0\}$ có độc lập tuyến tính không? Giải thích ngắn gọn.
4. Nếu một tập hợp gồm $5$ vector nằm trong $\mathbb{R}^4$, tại sao tập hợp đó *không bao giờ* có thể độc lập tuyến tính, bất kể các vector được chọn khéo léo đến đâu?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. $\{v_1, v_2\}$ **độc lập tuyến tính** (mọi tập con của một họ độc lập đều độc lập: nếu $c_1 v_1 + c_2 v_2 = 0$ thì $c_1 v_1 + c_2 v_2 + 0 v_3 = 0 \implies c_1 = c_2 = 0$). Ngược lại, $\{v_1, v_2, v_3, 0\}$ **phụ thuộc tuyến tính** vì chứa vector $0$ ($0 \cdot v_1 + 0 \cdot v_2 + 0 \cdot v_3 + 1 \cdot 0 = 0$).
4. Theo Định lý 3, mọi họ có nhiều hơn $n$ vector trong $\mathbb{R}^n$ đều phụ thuộc tuyến tính (ở đây $5 > 4$). Hệ thuần nhất $c_1 v_1 + \dots + c_5 v_5 = 0$ có $4$ phương trình và $5$ ẩn nên luôn có ít nhất một ẩn tự do, cho nghiệm khác không.

</details>

**Bậc 3: Phân tích và Chứng minh.**

5. Chứng minh rằng nếu $\{u, v\}$ là một họ độc lập tuyến tính trong $\mathbb{R}^n$ và vector $w \notin \operatorname{span}\{u, v\}$, thì họ $\{u, v, w\}$ cũng độc lập tuyến tính.
6. Cho $v_1, v_2, v_3 \in \mathbb{R}^n$ đôi một trực giao (tức $v_i \cdot v_j = 0$ với mọi $i \ne j$) và đều khác $0$. Chứng minh $\{v_1, v_2, v_3\}$ độc lập tuyến tính. *(Gợi ý: lấy tích vô hướng của $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ với từng $v_i$.)*

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Giả sử $a u + b v + c w = 0$. Nếu $c \ne 0$, ta có $w = -\tfrac{a}{c}u - \tfrac{b}{c}v \in \operatorname{span}\{u, v\}$, trái giả thiết. Vậy $c = 0$, suy ra $au + bv = 0$; vì $\{u, v\}$ độc lập nên $a = b = 0$.
6. Lấy tích vô hướng của $c_1 v_1 + c_2 v_2 + c_3 v_3 = 0$ với $v_1$: do $v_2 \cdot v_1 = v_3 \cdot v_1 = 0$, ta được $c_1 (v_1 \cdot v_1) = 0 \implies c_1 \lVert v_1 \rVert^2 = 0$. Vì $v_1 \ne 0$ nên $c_1 = 0$. Tương tự suy ra $c_2 = c_3 = 0$.

</details>

**Bậc 4: So sánh và Tư duy phản biện.**

7. Một sinh viên phát biểu: *"Nếu $v_1, v_2, v_3$ đôi một không cùng phương (tức không có cặp nào là bội của nhau), thì họ $\{v_1, v_2, v_3\}$ chắc chắn độc lập tuyến tính."* Phát biểu này đúng hay sai? Hãy giải thích bằng hình học trong $\mathbb{R}^3$ và đưa ra một phản ví dụ.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

**Sai.** Độc lập theo từng cặp không đảm bảo độc lập cho cả ba vector! Trong $\mathbb{R}^3$, chỉ cần chọn ba vector đôi một không cùng phương nhưng cùng nằm trong một mặt phẳng qua gốc, ví dụ $v_1 = (1, 0, 0)$, $v_2 = (0, 1, 0)$, $v_3 = (1, 1, 0)$. Không cặp nào là bội của nhau, nhưng $v_1 + v_2 - v_3 = 0$.

</details>

**Bậc 5: Khám phá mở rộng.**

8. Xét ba hàm số $f_1(x) = 1$, $f_2(x) = \cos^2 x$, $f_3(x) = \sin^2 x$ trên $\mathbb{R}$. Áp dụng cùng định nghĩa $c_1 f_1(x) + c_2 f_2(x) + c_3 f_3(x) = 0$ với mọi $x \in \mathbb{R}$, hãy kiểm tra xem ba hàm số này độc lập hay phụ thuộc tuyến tính? Vậy còn ba hàm $1, \sin x, \cos x$ thì sao? (Ý tưởng này mở đường cho *không gian hàm số* ở Chương 05.)

**Luyện tập thêm.**

**Bài tập 1 (cơ bản).** Họ $(2, -1)$, $(-6, 3)$ độc lập hay phụ thuộc? Họ $(1, 2, 0)$, $(0, 0, 0)$, $(3, 1, 1)$ thì sao?

<details>
<summary>Đáp án</summary>

Họ thứ nhất phụ thuộc: $(-6, 3) = -3(2, -1)$. Họ thứ hai phụ thuộc vì chứa vector $0$.

</details>

**Bài tập 2 (cơ bản).** Kiểm tra $(1, 2, 1)$, $(2, 1, 0)$, $(1, -1, 2)$ độc lập tuyến tính.

<details>
<summary>Đáp án</summary>

Hệ $c_1 + 2c_2 + c_3 = 0$, $2c_1 + c_2 - c_3 = 0$, $c_1 + 2c_3 = 0$ chỉ có nghiệm $0$: từ phương trình ba $c_1 = -2c_3$; phương trình một cho $c_2 = c_3/2$; phương trình hai cho $-4c_3 + c_3/2 - c_3 = -\tfrac92 c_3 = 0$. Họ độc lập.

</details>

**Bài tập 3 (vận dụng).** Tìm $a$ để $(1, a, 1)$, $(a, 1, 1)$, $(1, 1, a)$ phụ thuộc tuyến tính.

<details>
<summary>Đáp án</summary>

$a = 1$ (ba vector trùng nhau) hoặc $a = -2$ (khi đó tổng ba vector bằng $0$). Chương 04 cho cách làm nhanh bằng định thức: $\det = -(a - 1)^2(a + 2)$.

</details>

**Bài tập 4 (vận dụng).** Cho $u, v, w$ độc lập tuyến tính. Chứng minh $u + v$, $v + w$, $w + u$ cũng độc lập tuyến tính.

<details>
<summary>Đáp án</summary>

Nếu $a(u+v) + b(v+w) + c(w+u) = 0$ thì $(a + c)u + (a + b)v + (b + c)w = 0$. Do $u, v, w$ độc lập: $a + c = a + b = b + c = 0$, suy ra $a = b = c = 0$.

</details>

**Bài tập 5 (nâng cao / lập trình).** Trong NumPy, tạo ma trận có các cột $(1,2,3)$, $(4,5,6)$, $(7,8,9)$ và tính `np.linalg.matrix_rank`. Đổi phần tử $9$ thành $9.000001$ và tính lại. Vì sao kết quả kiểm tra độc lập tuyến tính trên số thực dấu phẩy động cần thận trọng?

<details>
<summary>Đáp án</summary>

Hạng lần đầu là 2 (phụ thuộc), lần sau là 3 (độc lập). Một thay đổi rất nhỏ biến họ phụ thuộc thành độc lập, nên trên máy tính người ta đo "gần phụ thuộc" bằng các giá trị kỳ dị (Chương 11) thay vì trả lời có/không.

</details>

**Bài tập tổng hợp Chương 1 (10 bài)**

1. Cho $u = (1, -2, 3)$ và $v = (2, 1, -1)$. Tính $3u - 2v$ và $u\cdot v$.
2. Tìm góc giữa $u = (1, 1, 0)$ và $v = (0, 1, 1)$.
3. Tìm $k$ để $u = (1, k, -2)$ vuông góc với $v = (3, 2, 1)$.
4. Viết phương trình tham số đường thẳng qua $A(1, 0, -1)$ có vector chỉ phương $d = (2, -3, 4)$.
5. Viết phương trình mặt phẳng qua $M(1, 2, 1)$ và vuông góc với $n = (2, -1, 3)$.
6. Kiểm tra xem $w = (5, 1, 7)$ có thuộc $\operatorname{span}\{(1, 2, 1), (2, -1, 3)\}$ không.
7. Xét tính độc lập tuyến tính của $\{(1, 1, 0), (0, 1, 1), (1, 0, 1)\}$ trong $\mathbb{R}^3$.
8. Tìm $m$ để ba vector $(1, 2, 1)$, $(2, 1, 3)$, $(1, -1, m)$ phụ thuộc tuyến tính.
9. Chứng minh bất kỳ $4$ vector nào trong $\mathbb{R}^3$ đều phụ thuộc tuyến tính.
10. Nếu $\{u, v\}$ độc lập tuyến tính, chứng minh $\{u + v, u - v\}$ cũng độc lập tuyến tính.

<details markdown="1">
<summary>Đáp án & Gợi ý (Chương 1)</summary>

1. $3u - 2v = (-1, -8, 11)$; $u\cdot v = -3$.
2. $\cos\theta = \tfrac{1}{2} \implies \theta = 60^\circ$.
3. $3 + 2k - 2 = 0 \implies k = -\tfrac{1}{2}$.
4. $(x, y, z) = (1 + 2t, -3t, -1 + 4t)$.
5. $2x - y + 3z = 3$.
6. Có: $w = 1\cdot(1, 2, 1) + 2\cdot(2, -1, 3)$.
7. Độc lập tuyến tính (định thức bằng $2 \ne 0$).
8. $(1, -1, m) = (2, 1, 3) - (1, 2, 1) \implies m = 2$.
9. Số vector lớn hơn số chiều $3$ của $\mathbb{R}^3$.
10. $a(u+v) + b(u-v) = (a+b)u + (a-b)v = 0 \implies a+b=0, a-b=0 \implies a=b=0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Độc lập tuyến tính: $\sum c_i v_i = 0$ kéo theo mọi $c_i = 0$.
- Phụ thuộc khi và chỉ khi có một vector là tổ hợp của các vector còn lại; bỏ vector đó thì span không đổi.
- Độc lập khi và chỉ khi hệ số của mỗi vector trong span là duy nhất.
- Trong $\mathbb{R}^n$, họ có hơn $n$ vector luôn phụ thuộc.
- Kiểm tra bằng cách giải hệ thuần nhất $\sum c_i v_i = 0$.
</div>
