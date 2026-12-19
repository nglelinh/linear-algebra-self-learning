---
layout: post
title: "Không gian riêng và bội của trị riêng"
chapter: '09'
order: 3
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Không gian riêng Null(A − λI); bội đại số và bội hình học, và vì sao bội hình học không vượt quá bội đại số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tìm cơ sở của không gian riêng $E_\lambda = \operatorname{Null}(A - \lambda I)$;
- phân biệt bội đại số và bội hình học của một trị riêng;
- dùng bất đẳng thức $1 \le$ bội hình học $\le$ bội đại số để dự đoán số vector riêng độc lập.

</div>

## 1. Bài toán mở đầu

Xét hai ma trận sau:

$$
A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}.
$$

Cả hai đều có cùng đa thức đặc trưng $(\lambda - 2)^2$, tức cùng một trị riêng kép $\lambda = 2$. Nhưng $A = 2I$ kéo giãn *mọi* vector gấp đôi: mọi hướng trong mặt phẳng đều là hướng riêng. Trong khi đó, $B$ là phép trượt kèm co giãn, chỉ giữ nguyên trục $x$: $B - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ chỉ có không gian không một chiều.

**Câu hỏi:** Tại sao hai ma trận có cùng số lần lặp nghiệm $\lambda = 2$ trong đa thức đặc trưng lại có số hướng riêng độc lập khác nhau, và làm sao đo chính xác hai loại "bội" đó?

Số lần lặp trong đa thức đặc trưng là *bội đại số*, còn số chiều của không gian các vector riêng ứng với $\lambda$ là *bội hình học*. Bội hình học có thể nhỏ hơn bội đại số — và chính sự thiếu hụt đó quyết định liệu ma trận có đủ vector riêng để lập thành một cơ sở hay không.

## 2. Trực giác và Khám phá

### Không gian con các hướng bất biến

Thay vì xét từng vector riêng lẻ, ta gom tất cả vector riêng ứng với cùng một trị riêng $\lambda$ (cộng thêm vector $0$) lại thành một tập hợp $E_\lambda$. Nếu $u, v \in E_\lambda$ thì $A(c_1 u + c_2 v) = \lambda(c_1 u + c_2 v)$, nên $E_\lambda$ là một **không gian con** thực thụ: có thể là một đường thẳng ($\dim E_\lambda = 1$), một mặt phẳng ($\dim E_\lambda = 2$), hoặc rộng hơn.

Khi trị riêng $\lambda$ lặp lại $m$ lần trong $p_A(\lambda)$, ta kỳ vọng có $m$ hướng riêng độc lập; nhưng phép trượt như $B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ "bẻ" các hướng khác lệch khỏi phương riêng, khiến bội hình học bị tụt xuống nhỏ hơn $m$.

### Tương tác: Không gian riêng và bội của trị riêng

{% include interactive-frame.html path="interactives/chapter09/tri_rieng.html?mode=eig&preset=shear" title="Minh hoạ: không gian riêng và bội của trị riêng" description="So sánh 2I (mọi vector đều riêng) với phép trượt (λ kép nhưng chỉ một hướng riêng)." height="660px" %}

### Video ngắn: Không gian riêng và bội đại số — bội hình học

{% include reel.html
   src="la-0903-eigenspaces-and-multiplicity.mp4"
   caption="Phân biệt phép co giãn đủ hướng riêng với phép trượt thiếu hướng riêng, trực quan không gian riêng 2D và 1D trong không gian ba chiều, bất đẳng thức 1 ≤ gm ≤ am và hiệu ứng tách mức lượng tử." %}

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian riêng).** Với trị riêng $\lambda$ của $A$, *không gian riêng* là

$$
E_\lambda = \operatorname{Null}(A - \lambda I) = \{v : Av = \lambda v\}.
$$

Nó gồm mọi vector riêng ứng với $\lambda$ cùng vector $0$, và là một không gian con.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Bội đại số, bội hình học).** Với trị riêng $\lambda$ của $A$:

- *bội đại số* là số lần $\lambda$ là nghiệm của đa thức đặc trưng (số mũ của $(\lambda - \lambda_0)$ khi phân tích $p_A$);
- *bội hình học* là $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$, số vector riêng độc lập tuyến tính tối đa ứng với $\lambda$.
</div>

Ở bài toán mở đầu, $\lambda = 2$ có bội đại số $2$ trong cả hai ma trận; bội hình học là $2$ với $A$ và $1$ với $B$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với mọi trị riêng $\lambda$: $1 \le \text{bội hình học} \le \text{bội đại số}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bội hình học $\ge 1$ vì $\lambda$ có ít nhất một vector riêng. Gọi $g = \dim E_\lambda$ và chọn cơ sở $v_1, \dots, v_g$ của $E_\lambda$, bổ sung thành cơ sở của $\mathbb{R}^n$ và đặt các vector đó làm cột của $P$. Khi đó $P^{-1}AP = \begin{bmatrix} \lambda I_g & * \\ 0 & C \end{bmatrix}$, vì $g$ cột đầu được $A$ biến thành $\lambda v_i$. Ma trận đồng dạng có cùng đa thức đặc trưng, và đa thức này là $(\lambda_0 - \lambda)^g \det(C - \lambda I)$ (với $\lambda_0$ là trị riêng đang xét), nên $(\lambda - \lambda_0)^g$ chia hết $p_A$: bội đại số ít nhất là $g$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Hệ quả thực hành.** Nếu một trị riêng là nghiệm đơn (bội đại số bằng $1$), thì bội hình học của nó *chắc chắn* bằng $1$. Sự chênh lệch giữa hai bội chỉ có thể xảy ra ở các trị riêng lặp (bội đại số $\ge 2$).
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đủ $3$ vector riêng độc lập).** Với $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ (Ví dụ 2, Bài 09-02), $p_A(\lambda) = -(\lambda - 4)(\lambda - 1)^2$.

- $\lambda = 1$, bội đại số $2$. $A - I$ là ma trận toàn số $1$, hạng $1$, nên $\dim E_1 = 3 - 1 = 2$. Cơ sở: $(1, -1, 0)$, $(1, 0, -1)$. Bội hình học $2$.
- $\lambda = 4$, bội đại số $1$, nên bội hình học cũng là $1$: $E_4 = \operatorname{span}\{(1, 1, 1)\}$.

Tổng các bội hình học là $3$: $A$ có ba vector riêng độc lập, đủ làm một cơ sở của $\mathbb{R}^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thiếu vector riêng).** Với $C = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ (tam giác trên): trị riêng $3$ (bội đại số $2$) và $5$ (bội đại số $1$). $C - 3I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ có hạng $2$, nên $\dim E_3 = 3 - 2 = 1$, $E_3 = \operatorname{span}\{e_1\}$. Tổng các bội hình học chỉ là $1 + 1 = 2 < 3$: $C$ không có đủ ba vector riêng độc lập.
</div>

Hai ví dụ trên dẫn thẳng tới tiêu chí ở Bài 09-04: ma trận có cơ sở gồm các vector riêng khi và chỉ khi với mọi trị riêng, bội hình học bằng bội đại số (và đa thức đặc trưng phân tích hoàn toàn).

## 5. Ứng dụng

**Trạng thái suy biến trong cơ học lượng tử.** Trong cơ học lượng tử, các mức năng lượng của một hệ là trị riêng của một toán tử (ma trận) đối xứng, gọi là Hamiltonian, và các trạng thái là vector riêng. Một mức năng lượng có bội hình học lớn hơn $1$ gọi là *suy biến*: nhiều trạng thái độc lập có cùng năng lượng, thường do đối xứng của hệ (như $A$ ở Ví dụ 1 có đối xứng hoán vị ba tọa độ). Khi đặt hệ vào từ trường, đối xứng bị phá vỡ và mức suy biến tách thành nhiều mức gần nhau (hiệu ứng Zeeman), quan sát được bằng phổ kế.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tìm các trị riêng, bội đại số, bội hình học và một cơ sở của từng không gian riêng của $A = \begin{bmatrix} 3 & 0 & 0 \\ 2 & 3 & 0 \\ 0 & 0 & -1 \end{bmatrix}$.
2. Cho $B = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Tính $\operatorname{rank}(B - I)$ rồi suy ra bội hình học và một cơ sở của $E_1$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 1)</summary>

1. Ma trận tam giác dưới nên trị riêng là $3$ (bội đại số $2$) và $-1$ (bội đại số $1$).
   - Với $\lambda = 3$: $A - 3I = \begin{bmatrix} 0 & 0 & 0 \\ 2 & 0 & 0 \\ 0 & 0 & -4 \end{bmatrix}$ có hạng $2$, nên $\dim E_3 = 3 - 2 = 1$, cơ sở $\{(0, 1, 0)\}$.
   - Với $\lambda = -1$: $A + I = \begin{bmatrix} 4 & 0 & 0 \\ 2 & 4 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng $2$, nên $\dim E_{-1} = 1$, cơ sở $\{(0, 0, 1)\}$.
2. $B - I = \begin{bmatrix} 0 & 2 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng $1$, nên bội hình học là $3 - 1 = 2$. Giải $2x_2 + x_3 = 0$ được cơ sở $E_1 = \operatorname{span}\{(1, 0, 0), (0, 1, -2)\}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Tại sao một ma trận $3 \times 3$ có ba trị riêng thực phân biệt luôn có tổng các bội hình học bằng $3$?
4. Hai ma trận có cùng đa thức đặc trưng thì chắc chắn có cùng bội đại số cho mọi trị riêng. Điều đó có bảo đảm chúng có cùng bội hình học không? Giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 2)</summary>

3. Vì $p_A(\lambda)$ có bậc $3$ và có $3$ nghiệm phân biệt, mỗi trị riêng có bội đại số bằng $1$. Theo Định lý 1, $1 \le \text{bội hình học} \le 1$, nên mỗi bội hình học đều bằng $1$; tổng lại là $1 + 1 + 1 = 3$.
4. Không. Ví dụ $A = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ cùng có $p(\lambda) = (\lambda - 2)^2$ (bội đại số $2$), nhưng $\dim E_2(A) = 2$ còn $\dim E_2(B) = 1$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Chứng minh rằng nếu $v_1 \in E_{\lambda_1}$ và $v_2 \in E_{\lambda_2}$ với $\lambda_1 \ne \lambda_2$, thì $E_{\lambda_1} \cap E_{\lambda_2} = \{0\}$.
6. Cho $A$ là ma trận vuông $n \times n$ và $P$ khả nghịch. Đặt $B = P^{-1}AP$. Chứng minh rằng $v \in E_\lambda(B)$ khi và chỉ khi $Pv \in E_\lambda(A)$, từ đó suy ra $\dim E_\lambda(B) = \dim E_\lambda(A)$.

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 3)</summary>

5. Nếu $v \in E_{\lambda_1} \cap E_{\lambda_2}$, thì $Av = \lambda_1 v$ và đồng thời $Av = \lambda_2 v$. Trừ hai đẳng thức cho nhau: $(\lambda_1 - \lambda_2)v = 0$. Vì $\lambda_1 \ne \lambda_2$, bắt buộc $v = 0$.
6. Ta có $Bv = \lambda v \iff P^{-1}APv = \lambda v \iff A(Pv) = \lambda(Pv)$. Vì $P$ là phép biến đổi tuyến tính khả nghịch (song ánh), nó biến cơ sở của $E_\lambda(B)$ thành cơ sở của $E_\lambda(A)$, nên hai không gian riêng có cùng số chiều.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một sinh viên thấy đa thức đặc trưng của $M$ cỡ $3 \times 3$ là $-(\lambda - 2)^3$, liền kết luận: *"Vì $\lambda = 2$ có bội đại số $3$, nên không gian riêng $E_2$ là một đường thẳng ($\dim E_2 = 1$)."* Kết luận này thiếu sót ở đâu, và những giá trị nào của $\dim E_2$ thực sự có thể xảy ra?

<details markdown="1">
<summary>Đáp án & Gợi ý (Bậc 4)</summary>

Kết luận sai vì nhầm lẫn rằng bội hình học luôn nhỏ nhất hoặc xác định duy nhất từ bội đại số. Theo Định lý 1, $1 \le \dim E_2 \le 3$, nên $\dim E_2$ có thể là $1$, $2$, hoặc $3$ (ứng với các ma trận không đồng dạng như $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}$, $\begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$, và $2I_3$).

</details>

### Bậc 5: Khám phá mở rộng

8. Cho $N$ là một ma trận luỹ linh khác $0$ cỡ $4 \times 4$ (tức $N^k = 0$ với một số $k \ge 2$). Mọi trị riêng của $N$ đều bằng $0$ nên $p_N(\lambda) = \lambda^4$. Hãy tự thử dựng các ví dụ ma trận $N$ sao cho bội hình học $\dim E_0$ lần lượt đạt giá trị $1$, $2$, và $3$, và giải thích vì sao không bao giờ đạt được $4$ khi $N \ne 0$.

**Luyện tập thêm.**

**Bài tập 1.** Tìm các trị riêng, bội đại số, bội hình học và cơ sở các không gian riêng của $\begin{bmatrix} 5 & 0 & 0 \\ 0 & 5 & 0 \\ 1 & 0 & 5 \end{bmatrix}$.

<details>
<summary>Đáp án</summary>

Tam giác dưới, trị riêng duy nhất $5$ với bội đại số $3$. $A - 5I$ chỉ có phần tử khác $0$ ở vị trí $(3, 1)$, hạng 1, nên $\dim E_5 = 2$, cơ sở $e_2$, $e_3$.

</details>

**Bài tập 2.** Với giá trị nào của $a$ thì $\begin{bmatrix} 1 & a \\ 0 & 1 \end{bmatrix}$ có bội hình học của $\lambda = 1$ bằng $2$?

<details>
<summary>Đáp án</summary>

Cần $A - I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ có hạng $0$, tức $a = 0$.

</details>

**Bài tập 3.** Cho phép chiếu $P$ lên một mặt phẳng $W$ trong $\mathbb{R}^3$. Tìm các không gian riêng và các bội.

<details>
<summary>Đáp án</summary>

$E_1 = W$ (bội $2$) và $E_0 = W^\perp$ (bội $1$). Bội đại số bằng bội hình học vì tổng các bội hình học đã là $3$.

</details>

**Bài tập 4 (nâng cao).** Chứng minh: nếu $AB = BA$ và $v \in E_\lambda(A)$ thì $Bv \in E_\lambda(A)$. (Không gian riêng của $A$ bất biến dưới $B$.)

<details>
<summary>Đáp án</summary>

$A(Bv) = B(Av) = B(\lambda v) = \lambda (Bv)$. Kết quả này là bước quan trọng để chéo hóa đồng thời các ma trận giao hoán.

</details>

**Bài tập 5.** Tìm các trị riêng, bội đại số, bội hình học và cơ sở của các không gian riêng đối với $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$.

<details markdown="1">
<summary>Đáp án</summary>

- $\lambda = 2$: bội đại số $2$. $A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ có hạng $2$, nên bội hình học $3 - 2 = 1$, cơ sở $E_2 = \operatorname{span}\{(1, 0, 0)\}$.
- $\lambda = 3$: bội đại số $1$, bội hình học $1$, cơ sở $E_3 = \operatorname{span}\{(0, 0, 1)\}$.

</details>

**Bài tập 6.** Cho $A = \begin{bmatrix} 4 & 1 & 0 \\ 0 & 4 & 1 \\ 0 & 0 & 4 \end{bmatrix}$. Tìm bội đại số, bội hình học và một cơ sở của không gian riêng $E_4$.

<details markdown="1">
<summary>Đáp án</summary>

$p_A(\lambda) = (4 - \lambda)^3$, nên $\lambda = 4$ có bội đại số $3$. Ma trận $A - 4I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng $2$, nên bội hình học là $3 - 2 = 1$, và $E_4 = \operatorname{span}\{(1, 0, 0)\}$.

</details>

**Bài tập 7.** Với những giá trị nào của $a, b \in \mathbb{R}$ thì ma trận $A = \begin{bmatrix} 2 & a & b \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ có bội hình học của $\lambda = 2$ bằng $3$? Khi nào bội hình học bằng $2$?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A - 2I = \begin{bmatrix} 0 & a & b \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$, với bội hình học $\dim E_2 = 3 - \operatorname{rank}(A - 2I)$.
- $\dim E_2 = 3 \iff \operatorname{rank}(A - 2I) = 0 \iff a = b = 0$.
- $\dim E_2 = 2 \iff \operatorname{rank}(A - 2I) = 1 \iff (a, b) \ne (0, 0)$.

</details>

**Bài tập 8.** Giả sử một ma trận $3 \times 3$ có hai trị riêng: $\lambda_1 = 1$ với bội đại số $2$, và $\lambda_2 = 4$ với bội đại số $1$. Các cặp giá trị $(\dim E_1, \dim E_4)$ nào có thể xảy ra?

<details markdown="1">
<summary>Đáp án</summary>

Vì $1 \le \text{bội hình học} \le \text{bội đại số}$, ta luôn có $\dim E_4 = 1$, còn $\dim E_1 \in \{1, 2\}$. Vậy hai khả năng có thể xảy ra là $(1, 1)$ (thiếu vector riêng) hoặc $(2, 1)$ (đủ $3$ vector riêng độc lập).

</details>

**Bài tập 9.** Chứng minh $E_\lambda(A)$ luôn là một không gian con của $\mathbb{R}^n$. Ngoài ra, nếu $A$ khả nghịch và $\lambda$ là trị riêng của $A$, chứng minh $E_\lambda(A) = E_{\lambda^{-1}}(A^{-1})$.

<details markdown="1">
<summary>Đáp án</summary>

$E_\lambda(A) = \operatorname{Null}(A - \lambda I)$ là không gian nghiệm thuần nhất của một ma trận nên luôn là không gian con. Nếu $A$ khả nghịch thì $\lambda \ne 0$, và với mọi $v$:
$$Av = \lambda v \iff \lambda^{-1} v = A^{-1} v \iff v \in E_{\lambda^{-1}}(A^{-1}).$$

</details>

**Bài tập 10 (nâng cao).** Cho ma trận $A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$. Không khai triển $\det(A - \lambda I)$, hãy tìm tất cả trị riêng, bội đại số, bội hình học và cơ sở từng không gian riêng.

<details markdown="1">
<summary>Đáp án</summary>

Ma trận có hạng $1$, nên $\dim E_0 = \dim \operatorname{Null}(A) = 3 - 1 = 2$, với cơ sở $\{(1, -1, 0), (1, 0, -1)\}$. Mặt khác $A(1, 1, 1) = 3(1, 1, 1)$, nên $\lambda = 3$ là trị riêng với $(1, 1, 1) \in E_3$. Vì tổng các bội hình học đã đạt $\ge 2 + 1 = 3$, không còn trị riêng nào khác; cả hai trị riêng đều có bội hình học bằng bội đại số ($2$ cho $\lambda = 0$, $1$ cho $\lambda = 3$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Không gian riêng $E_\lambda = \operatorname{Null}(A - \lambda I)$ gồm các vector riêng của $\lambda$ và vector $0$.
- Bội đại số: số lần nghiệm trong $p_A$; bội hình học: $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
- $1 \le$ bội hình học $\le$ bội đại số; cùng đa thức đặc trưng không có nghĩa là cùng số hướng riêng.
- Đủ $n$ vector riêng độc lập khi và chỉ khi mọi bội hình học bằng bội đại số.
</div>
