---
layout: post
title: "Phép biến đổi sơ cấp trên hàng"
chapter: '02'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Ba phép biến đổi sơ cấp trên hàng, vì sao chúng không làm đổi tập nghiệm, và ma trận tương đương hàng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện ba phép biến đổi sơ cấp trên hàng của ma trận mở rộng và ghi đúng ký hiệu;
- chứng minh các phép biến đổi này không làm thay đổi tập nghiệm;
- biết mỗi phép biến đổi có phép ngược cùng loại.

</div>

## Ví dụ mở đầu

Khi giải hệ $x + y = 5$, $2x - y = 1$ ở phổ thông, ta thường làm ba việc: đổi chỗ hai phương trình, nhân một phương trình với một số khác 0, cộng một bội của phương trình này vào phương trình khác. Ví dụ: lấy phương trình hai trừ hai lần phương trình một được $-3y = -9$, nên $y = 3$, rồi $x = 2$.

Câu hỏi: vì sao làm như vậy không làm mất nghiệm, cũng không sinh thêm nghiệm lạ? Bài này trả lời câu hỏi đó, và từ đây ta chỉ làm việc với ma trận mở rộng thay vì chép lại cả hệ.

## Ba phép biến đổi sơ cấp

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép biến đổi sơ cấp trên hàng).** Trên một ma trận, ba phép sau gọi là *phép biến đổi sơ cấp trên hàng*:

1. **Đổi chỗ** hai hàng $i$ và $j$, ký hiệu $R_i \leftrightarrow R_j$.
2. **Nhân** hàng $i$ với một số $c \ne 0$, ký hiệu $R_i \to c R_i$.
3. **Cộng** vào hàng $i$ một bội $c$ của hàng $j$ ($j \ne i$), ký hiệu $R_i \to R_i + c R_j$.

Hai ma trận gọi là *tương đương hàng* nếu biến được ma trận này thành ma trận kia bằng một dãy hữu hạn phép biến đổi sơ cấp trên hàng.
</div>

Điều kiện $c \ne 0$ ở phép 2 là bắt buộc. Nhân một phương trình với 0 là xoá phương trình đó, và tập nghiệm có thể lớn lên.

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Mỗi phép có phép ngược).** Mỗi phép biến đổi sơ cấp trên hàng có thể đảo ngược bằng một phép biến đổi sơ cấp cùng loại:

- $R_i \leftrightarrow R_j$ ngược với chính nó;
- $R_i \to c R_i$ ngược với $R_i \to \tfrac1c R_i$;
- $R_i \to R_i + c R_j$ ngược với $R_i \to R_i - c R_j$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Hai trường hợp đầu là hiển nhiên. Với trường hợp ba: phép $R_i \to R_i + cR_j$ không đổi hàng $j$, nên sau đó trừ đi $c$ lần hàng $j$ (vẫn như cũ) thì hàng $i$ trở về như ban đầu.
</div>

## Tập nghiệm không đổi

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu hai ma trận mở rộng $[A \mid b]$ và $[A' \mid b']$ tương đương hàng thì hai hệ $Ax = b$ và $A'x = b'$ có cùng tập nghiệm.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chỉ cần xét một phép biến đổi. Gọi $S$ là tập nghiệm của hệ cũ, $S'$ của hệ mới.

*$S \subseteq S'$.* Lấy $x \in S$. Mỗi phương trình của hệ mới là một phương trình cũ (phép 1), hoặc $c$ lần một phương trình cũ (phép 2), hoặc tổng của phương trình $i$ với $c$ lần phương trình $j$ (phép 3). Vì $x$ thoả các phương trình cũ, nó thoả các phương trình mới: ví dụ với phép 3, nếu $r_i \cdot x = b_i$ và $r_j \cdot x = b_j$ thì $(r_i + c r_j)\cdot x = b_i + c b_j$.

*$S' \subseteq S$.* Theo Bổ đề 1, hệ cũ nhận được từ hệ mới bằng một phép biến đổi sơ cấp. Áp dụng lập luận vừa rồi theo chiều ngược lại.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý.** Định lý 1 nói về phép biến đổi trên **hàng** của ma trận mở rộng. Phép biến đổi trên cột (ví dụ đổi chỗ hai cột) làm đổi vai trò các ẩn, nên không giữ tập nghiệm nếu không ghi lại việc đổi tên ẩn.
</div>

## Ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hệ mở đầu viết bằng ma trận mở rộng:

$$
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 2 & -1 & 1 \end{array}\right]
\xrightarrow{R_2 \to R_2 - 2R_1}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & -3 & -9 \end{array}\right]
\xrightarrow{R_2 \to -\frac13 R_2}
\left[\begin{array}{rr|r} 1 & 1 & 5 \\ 0 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \to R_1 - R_2}
\left[\begin{array}{rr|r} 1 & 0 & 2 \\ 0 & 1 & 3 \end{array}\right].
$$

Ma trận cuối đọc ngay ra nghiệm $x = 2$, $y = 3$. Theo cách nhìn hàng, mỗi bước thay hai đường thẳng bằng hai đường thẳng khác *cùng đi qua điểm $(2, 3)$*; bước cuối cùng là hai đường $x = 2$ và $y = 3$, song song với hai trục.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (cần đổi chỗ hàng).** Hệ $2y = 4$, $x + y = 3$ có hệ số của $x$ ở hàng đầu bằng 0. Đổi chỗ trước:

$$
\left[\begin{array}{rr|r} 0 & 2 & 4 \\ 1 & 1 & 3 \end{array}\right]
\xrightarrow{R_1 \leftrightarrow R_2}
\left[\begin{array}{rr|r} 1 & 1 & 3 \\ 0 & 2 & 4 \end{array}\right],
$$

rồi $y = 2$, $x = 1$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (phép sai).** Từ hệ $x + y = 2$, $x - y = 0$ (nghiệm duy nhất $(1, 1)$), nếu "nhân hàng 2 với 0" ta được hệ chỉ còn $x + y = 2$, có vô số nghiệm như $(2, 0)$. Đó là lý do phép 2 đòi hỏi $c \ne 0$.
</div>

## Ứng dụng: mạch điện và phần mềm giải hệ

Trong một mạch điện, định luật Kirchhoff cho một phương trình tuyến tính tại mỗi nút và mỗi vòng. Một mạch thật có hàng nghìn ẩn. Phần mềm mô phỏng mạch (như SPICE) không "giải khéo" mà chỉ lặp lại ba phép biến đổi sơ cấp theo một thứ tự cố định, tức là khử Gauss ở Bài 2.3. Định lý 1 đảm bảo rằng dù làm hàng triệu phép biến đổi, đáp số cuối vẫn là nghiệm của mạch ban đầu (bỏ qua sai số làm tròn, xem Bài 2.6).

## Minh hoạ

### Video ngắn: 3 phép biến đổi sơ cấp trên hàng & Bảo toàn tập nghiệm

{% include reel.html src="la-0202-row-operations.mp4" caption="Video dài 3 phút 04 giây: Minh hoạ hình học đường thẳng xoay quanh giao điểm cố định khi khử hàng, biến đổi [A | b] → [I | x], tính khả nghịch của 3 phép biến đổi và câu hỏi tự kiểm (có nhạc nền nhẹ)." %}

{% include interactive-frame.html path="interactives/chapter02/khu_gauss.html?preset=swap" title="Minh hoạ: khử Gauss từng bước" description="Bấm ▶ để thực hiện từng phép biến đổi sơ cấp trên hàng, với phân số chính xác." height="680px" %}

## Bài tập

**Bài tập 1 (cơ bản).** Áp dụng lần lượt $R_2 \to R_2 - 3R_1$ rồi $R_1 \leftrightarrow R_2$ cho $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Sau bước một: $\begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}$. Sau bước hai: $\begin{bmatrix} 0 & -2 \\ 1 & 2 \end{bmatrix}$.

</details>

**Bài tập 2 (cơ bản).** Tìm phép biến đổi ngược của dãy ở Bài tập 1 (theo đúng thứ tự).

<details>
<summary>Đáp án</summary>

Làm ngược từ cuối: $R_1 \leftrightarrow R_2$, rồi $R_2 \to R_2 + 3R_1$.

</details>

**Bài tập 3 (vận dụng).** Giải hệ $x + 2y = 4$, $3x + 5y = 7$ chỉ bằng phép biến đổi trên ma trận mở rộng, ghi rõ mỗi bước.

<details>
<summary>Đáp án</summary>

$R_2 \to R_2 - 3R_1$: hàng hai thành $(0, -1 \mid -5)$; $R_2 \to -R_2$: $(0, 1 \mid 5)$; $R_1 \to R_1 - 2R_2$: $(1, 0 \mid -6)$. Nghiệm $x = -6$, $y = 5$.

</details>

**Bài tập 4 (vận dụng).** Phép "$R_1 \to R_1 + R_2$ và đồng thời $R_2 \to R_2 + R_1$" (cả hai dùng hàng cũ) có giữ tập nghiệm không? Thử với $x + y = 1$, $-x - y = -1$.

<details>
<summary>Đáp án</summary>

Không nhất thiết. Ở ví dụ, cả hai hàng mới đều là $0 = 0$, tập nghiệm từ một đường thẳng thành cả mặt phẳng. Đây không phải một dãy phép biến đổi sơ cấp, vì bước thứ hai phải dùng hàng 1 *đã đổi*.

</details>

**Bài tập 5 (nâng cao).** Chứng minh phép đổi chỗ $R_1 \leftrightarrow R_2$ có thể thực hiện bằng các phép loại 2 và loại 3. (Gợi ý: $R_1 \to R_1 + R_2$, $R_2 \to R_2 - R_1$, ...)

<details>
<summary>Đáp án</summary>

Với hai hàng $u, v$: $R_1 \to R_1 + R_2$ cho $(u + v, v)$; $R_2 \to R_2 - R_1$ cho $(u + v, -u)$; $R_1 \to R_1 + R_2$ cho $(v, -u)$; $R_2 \to -R_2$ cho $(v, u)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ba phép biến đổi sơ cấp: đổi chỗ hai hàng, nhân một hàng với số khác 0, cộng bội của một hàng vào hàng khác.
- Mỗi phép có phép ngược cùng loại.
- Ma trận mở rộng tương đương hàng cho hệ có cùng tập nghiệm (Định lý 1).
</div>
