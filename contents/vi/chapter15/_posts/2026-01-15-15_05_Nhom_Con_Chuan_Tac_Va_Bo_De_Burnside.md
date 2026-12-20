---
layout: post
title: "Nhóm con chuẩn tắc, nhóm thương và bổ đề Burnside"
chapter: '15'
order: 5
lang: vi
categories:
- chapter15
lesson_type: optional
excerpt: "Xây dựng nhóm thương G/N, Định lý đẳng cấu thứ nhất (G/ker φ ≅ im φ) và Bổ đề Burnside đếm số quỹ đạo từ Định lý Quỹ đạo – Ổn định."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra một nhóm con $N \le G$ có **chuẩn tắc** ($N \trianglelefteq G$) hay không và xây dựng **nhóm thương** $G/N$;
- phát biểu và áp dụng **Định lý đẳng cấu thứ nhất** $G/\ker \varphi \cong \operatorname{im} \varphi$ (liên hệ với $V/\ker T \cong \operatorname{im} T$);
- chứng minh **Bổ đề Burnside** trực tiếp từ Định lý Quỹ đạo – Ổn định và vận dụng để đếm số cách tô màu có tính đối xứng.

</div>

## 1. Bài toán mở đầu

Giả sử bạn có 4 hạt cườm xếp thành hình vuông và tô mỗi hạt bằng 1 trong 2 màu (đen hoặc trắng). Có tất cả $2^4 = 16$ cách tô màu, nhưng nhiều cách thực chất chỉ là **cùng một mẫu** sau khi quay hình vuông.

**Câu hỏi:** Có bao nhiêu mẫu tô màu thực sự khác nhau dưới nhóm quay $C_4 = \{ I, r, r^2, r^3 \}$? Và khi nào tập các lớp kề $G/N$ tự nó tạo thành một nhóm?

## 2. Trực giác và Khám phá

Trong không gian vector, mọi không gian con $W \subseteq V$ đều dùng được để tạo không gian thương $V/W$ vì phép cộng vector luôn giao hoán. Trong nhóm $G$ tổng quát, để phép nhân hai lớp kề $(aN)(bN) = (ab)N$ không phụ thuộc vào cách chọn đại diện, ta cần điều kiện $gNg^{-1} = N$ với mọi $g \in G$ — đó chính là **nhóm con chuẩn tắc**.

Mặt khác, để đếm số mẫu tô màu khác nhau (tức là số **quỹ đạo** của tác động nhóm $G \curvearrowright X$), **Bổ đề Burnside** cho một công thức kỳ diệu: **số quỹ đạo bằng trung bình số điểm bất động** qua mọi phần tử $g \in G$.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhóm con chuẩn tắc và nhóm thương).** Nhóm con $N \le G$ được gọi là **chuẩn tắc** (ký hiệu $N \trianglelefteq G$) nếu

$$gNg^{-1} = N \qquad \forall g \in G.$$

Khi đó, tập các lớp kề $G/N = \{ gN : g \in G \}$ với phép nhân $(aN)(bN) = (ab)N$ là một nhóm, gọi là **nhóm thương** (quotient group) của $G$ theo $N$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý đẳng cấu thứ nhất).** Với mọi đồng cấu nhóm $\varphi : G \to H$, hạt nhân $\ker \varphi$ là nhóm con chuẩn tắc của $G$, và

$$G / \ker \varphi \cong \operatorname{im} \varphi.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Bổ đề Burnside / Đếm quỹ đạo).** Cho nhóm hữu hạn $G$ tác động lên tập hữu hạn $X$. Với mỗi $g \in G$, ký hiệu $\operatorname{Fix}(g) = \{ x \in X : g \cdot x = x \}$ là tập các điểm bất động của $g$. Khi đó số quỹ đạo phân biệt $\lvert X/G \rvert$ bằng

$$\lvert X/G \rvert = \frac{1}{\lvert G \rvert} \sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (Định lý 2).** Đếm bằng hai cách số cặp $(g, x) \in G \times X$ sao cho $g \cdot x = x$:

$$\sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert = \sum_{x \in X} \lvert \operatorname{Stab}(x) \rvert.$$

Nhóm các $x$ theo từng quỹ đạo $\mathcal{O} \in X/G$. Với mọi $x \in \mathcal{O}$, Định lý Quỹ đạo – Ổn định cho $\lvert \operatorname{Stab}(x) \rvert = \lvert G \rvert / \lvert \mathcal{O} \rvert$. Do đó:

$$\sum_{x \in \mathcal{O}} \lvert \operatorname{Stab}(x) \rvert = \sum_{x \in \mathcal{O}} \frac{\lvert G \rvert}{\lvert \mathcal{O} \rvert} = \lvert G \rvert.$$

Cộng qua tất cả các quỹ đạo $\mathcal{O} \in X/G$, vế phải bằng $\lvert X/G \rvert \cdot \lvert G \rvert$. Chia hai vế cho $\lvert G \rvert$ ta thu được điều phải chứng minh.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhóm thương của các nhóm ma trận).** Theo Định lý đẳng cấu thứ nhất áp dụng cho $\det : GL_n(\mathbb{R}) \to \mathbb{R}^\times$:

$$GL_n(\mathbb{R}) / SL_n(\mathbb{R}) \cong \mathbb{R}^\times, \qquad O(n) / SO(n) \cong \{+1, -1\}.$$

Với $\varphi : (\mathbb{R}, +) \to SO(2)$, $\varphi(\theta) = R(\theta)$:

$$\mathbb{R} / 2\pi\mathbb{Z} \cong SO(2).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tô 2 màu cho 4 đỉnh hình vuông dưới nhóm quay $C_4$).** Tập $X$ gồm $2^4 = 16$ cách tô màu, nhóm $C_4 = \{I, r, r^2, r^3\}$ ($\lvert C_4 \rvert = 4$):

- $g = I$: giữ nguyên cả $16$ cách tô $\implies \lvert \operatorname{Fix}(I) \rvert = 16$.
- $g = r$ (quay $90^\circ$): cả 4 đỉnh phải cùng màu (toàn đen hoặc toàn trắng) $\implies \lvert \operatorname{Fix}(r) \rvert = 2$.
- $g = r^2$ (quay $180^\circ$): hai cặp đỉnh đối diện cùng màu $\implies \lvert \operatorname{Fix}(r^2) \rvert = 2^2 = 4$.
- $g = r^3$ (quay $270^\circ$): tương tự $r$, $\implies \lvert \operatorname{Fix}(r^3) \rvert = 2$.

Theo Bổ đề Burnside:

$$\lvert X / C_4 \rvert = \frac{16 + 2 + 4 + 2}{4} = \frac{24}{4} = 6 \text{ mẫu khác nhau.}$$
</div>

## 5. Ứng dụng

- **Hóa học tổ hợp:** Đếm số đồng phân vị trí của phân tử benzen ($C_6H_6$) dưới nhóm đối xứng $D_6$ khi thay thế nguyên tử hydro.
- **Lý thuyết thông tin và Đồ thị:** Đếm số đồ thị không đẳng cấu trên $n$ đỉnh thông qua tác động của nhóm đối xứng $S_n$.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Có bao nhiêu mẫu tô 2 màu (đen/trắng) cho 4 đỉnh hình vuông nếu cho phép **cả quay lẫn lật** (nhóm $D_4$, cấp $8$)?

<details markdown="1">
<summary>Đáp án</summary>

Từ Ví dụ 2, tổng $\lvert \operatorname{Fix}(g) \rvert$ cho 4 phép quay là $16 + 2 + 4 + 2 = 24$. Với 4 phép phản xạ:
- 2 phản xạ qua đường nối trung điểm cạnh đối diện: mỗi cái chia 4 đỉnh thành 2 cặp, nên $\lvert \operatorname{Fix} \rvert = 2^2 = 4$.
- 2 phản xạ qua đường chéo: giữ nguyên 2 đỉnh trên đường chéo và tráo đổi 2 đỉnh còn lại, nên $\lvert \operatorname{Fix} \rvert = 2^3 = 8$.

Vậy tổng cộng có $\frac{24 + 4 + 4 + 8 + 8}{8} = \frac{48}{8} = 6$ mẫu (tình cờ vẫn bằng $6$ vì mọi mẫu tô 4 đỉnh 2 màu đều đối xứng lật!).
</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao **mọi** nhóm con của một nhóm giao hoán (Abel) đều là nhóm con chuẩn tắc?

<details markdown="1">
<summary>Đáp án</summary>

Với mọi $g \in G$ và $n \in N$, do giao hoán ta có $gng^{-1} = gg^{-1}n = n \in N$. Do đó $gNg^{-1} = N$.
</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng mọi nhóm con có chỉ số $2$ ($[G : H] = 2$) đều là nhóm con chuẩn tắc.

<details markdown="1">
<summary>Đáp án</summary>

Chỉ có 2 lớp kề trái là $H$ và $G \setminus H$, và cũng chỉ có 2 lớp kề phải là $H$ và $G \setminus H$. Với $g \in H$, $gH = H = Hg$. Với $g \notin H$, $gH = G \setminus H = Hg$. Do đó $gH = Hg$ với mọi $g \in G$, tức $H \trianglelefteq G$.
</details>

### Bậc 4: So sánh và Tư duy phản biện

4. Kiểm tra lại Ví dụ 2 bằng cách liệt kê trực tiếp 6 mẫu tô màu không tương đương dưới $C_4$ (gọi màu đen là $1$, trắng là $0$).

<details markdown="1">
<summary>Đáp án</summary>

1. $(0,0,0,0)$ — toàn trắng.
2. $(1,0,0,0)$ — 1 đen.
3. $(1,1,0,0)$ — 2 đen kề nhau.
4. $(1,0,1,0)$ — 2 đen đối diện.
5. $(1,1,1,0)$ — 3 đen.
6. $(1,1,1,1)$ — toàn đen.
</details>

### Bậc 5: Khám phá mở rộng

5. Hãy dùng Bổ đề Burnside để tính số cách tô màu 6 mặt của một **con xúc xắc** bằng 2 màu (đỏ và xanh) không phân biệt các cách quay trong không gian ($G \le SO(3)$, $\lvert G \rvert = 24$).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Nhóm con chuẩn tắc $N \trianglelefteq G$ thỏa $gNg^{-1} = N$, cho phép định nghĩa **nhóm thương** $G/N$.
- **Định lý đẳng cấu thứ nhất:** $G/\ker \varphi \cong \operatorname{im} \varphi$ (tương ứng $GL_n/SL_n \cong \mathbb{R}^\times$, $O(n)/SO(n) \cong \{\pm 1\}$, $\mathbb{R}/2\pi\mathbb{Z} \cong SO(2)$).
- **Bổ đề Burnside:** $\lvert X/G \rvert = \frac{1}{\lvert G \rvert} \sum_{g \in G} \lvert \operatorname{Fix}(g) \rvert$, là hệ quả trực tiếp của Định lý Quỹ đạo – Ổn định.

</div>
