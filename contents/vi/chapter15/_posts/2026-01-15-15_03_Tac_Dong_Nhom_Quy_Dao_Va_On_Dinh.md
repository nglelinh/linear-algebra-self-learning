---
layout: post
title: "Tác động nhóm, quỹ đạo và nhóm ổn định"
chapter: '15'
order: 3
lang: vi
categories:
- chapter15
lesson_type: optional
excerpt: "Cách một nhóm tác động lên một tập hợp: quỹ đạo phân hoạch tập X, nhóm ổn định Stab(x) là nhóm con của G, và liên hệ với phép đồng dạng ma trận."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra hai tiên đề của một **tác động nhóm** $G \curvearrowright X$;
- tính **quỹ đạo** $\operatorname{Orb}(x)$ và **nhóm ổn định** $\operatorname{Stab}(x)$ cho các tác động trên trục số, đa giác và không gian ma trận;
- chứng minh các quỹ đạo tạo thành một **phân hoạch** của $X$ và $\operatorname{Stab}(x) \le G$.

</div>

## 1. Bài toán mở đầu

Xét lại các phép tịnh tiến trên trục số nguyên: $T_k(x) = x + k$. Nếu chỉ dùng **các phép tịnh tiến chẵn** $H = \{ T_{2k} : k \in \mathbb{Z} \}$, thì từ điểm $0$ ta chỉ có thể đi tới các số chẵn $\{\dots, -2, 0, 2, 4, \dots\}$, và từ điểm $1$ ta chỉ có thể đi tới các số lẻ $\{\dots, -1, 1, 3, 5, \dots\}$. Trục số $\mathbb{Z}$ bị tách thành hai "quỹ đạo" rời nhau!

Cũng câu hỏi đó trong Đại số tuyến tính: khi nhóm $GL_n(\mathbb{R})$ tác động lên $M_n(\mathbb{R})$ bằng phép **đồng dạng** $A \mapsto P A P^{-1}$, quỹ đạo của một ma trận là gì?

**Câu hỏi:** Ta có thể mô tả chính xác "những nơi một điểm đi tới được" và "những phép biến đổi giữ nguyên điểm đó" hay không?

## 2. Trực giác và Khám phá

Thay vì nghiên cứu nhóm $G$ một cách cô lập, ta cho $G$ **hành động** lên một tập đối tượng $X$ (đỉnh hình vuông, điểm trên trục số, vector trong $\mathbb{R}^n$, ma trận $n \times n$). Mỗi phần tử $g \in G$ sẽ "xê dịch" các điểm trong $X$.

Hai góc nhìn bổ sung cho nhau:

- **Quỹ đạo** $\operatorname{Orb}(x)$: toàn bộ các điểm mà $x$ có thể di chuyển tới dưới tác động của $G$.
- **Nhóm ổn định** $\operatorname{Stab}(x)$: toàn bộ các phép biến đổi trong $G$ để yên $x$ tại chỗ.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tác động nhóm).** Một **tác động trái** của nhóm $G$ lên tập hợp $X$ là ánh xạ $G \times X \to X$, viết $(g, x) \mapsto g \cdot x$, thỏa mãn:

1. **Đơn vị:** $e \cdot x = x$ với mọi $x \in X$.
2. **Tương thích:** $(gh) \cdot x = g \cdot (h \cdot x)$ với mọi $g, h \in G$ và $x \in X$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Quỹ đạo và nhóm ổn định).** Với mỗi $x \in X$:

$$\operatorname{Orb}(x) = \{ g \cdot x : g \in G \} \subseteq X, \qquad \operatorname{Stab}(x) = \{ g \in G : g \cdot x = x \} \subseteq G.$$

Tác động gọi là **bắc cầu** (transitive) nếu chỉ có một quỹ đạo duy nhất ($\operatorname{Orb}(x) = X$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính chất nền tảng).** Với mọi tác động nhóm $G \curvearrowright X$:

1. Với mỗi $x \in X$, $\operatorname{Stab}(x)$ là một **nhóm con** của $G$.
2. Quan hệ $x \sim y \iff \exists g \in G : g \cdot x = y$ là một quan hệ tương đương, nên các quỹ đạo đôi một rời nhau và **phân hoạch** $X$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Ta có $e \cdot x = x$ nên $e \in \operatorname{Stab}(x)$. Nếu $g, h \in \operatorname{Stab}(x)$, thì $h^{-1} \cdot x = h^{-1} \cdot (h \cdot x) = (h^{-1}h) \cdot x = e \cdot x = x$, nên $(gh^{-1}) \cdot x = g \cdot (h^{-1} \cdot x) = g \cdot x = x$. Vậy $\operatorname{Stab}(x) \le G$.

(2) Phản xạ: $e \cdot x = x$. Đối xứng: $g \cdot x = y \implies g^{-1} \cdot y = x$. Bắc cầu: $g \cdot x = y$ và $h \cdot y = z \implies (hg) \cdot x = z$. Lớp tương đương của $x$ chính là $\operatorname{Orb}(x)$.
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tác động của $D_4$ lên 4 đỉnh hình vuông).** Xét $D_4 = \{I, r, r^2, r^3, s, rs, r^2s, r^3s\}$ tác động lên tập 4 đỉnh $X = \{1, 2, 3, 4\}$ (trong đó $s$ là phản xạ qua đường nối trung điểm cạnh $(1,2)$ và $(3,4)$).

- Từ đỉnh $1$, dùng các phép quay $I, r, r^2, r^3$ ta đến được cả 4 đỉnh: $\operatorname{Orb}(1) = \{1, 2, 3, 4\}$ ($\lvert \operatorname{Orb}(1) \rvert = 4$).
- Có đúng 2 phép đối xứng giữ cố định đỉnh $1$: phép đồng nhất $I$ và phép phản xạ qua đường chéo đi qua đỉnh $1$ và $3$ (chính là $rs$ hoặc $r^3s$ tùy quy ước hướng). Vậy $\lvert \operatorname{Stab}(1) \rvert = 2$.

Chú ý: $\lvert \operatorname{Orb}(1) \rvert \cdot \lvert \operatorname{Stab}(1) \rvert = 4 \cdot 2 = 8 = \lvert D_4 \rvert$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tác động đồng dạng trên ma trận).** Nhóm $GL_n(\mathbb{R})$ tác động lên $M_n(\mathbb{R})$ bởi $P \cdot A = P A P^{-1}$.

- Quỹ đạo của $A$ chính là **lớp các ma trận đồng dạng** với $A$ (cùng trị riêng, vết, định thức).
- Nhóm ổn định $\operatorname{Stab}(A) = \{ P \in GL_n(\mathbb{R}) : PA = AP \}$ là tập các ma trận khả nghịch **giao hoán** với $A$.
</div>

## 5. Ứng dụng

- **Phân loại ma trận (Chương 9):** Dạng chính tắc Jordan chọn một đại diện "đẹp nhất" trong mỗi quỹ đạo đồng dạng của $GL_n(\mathbb{C}) \curvearrowright M_n(\mathbb{C})$.
- **Thị giác máy tính:** Nhận dạng vật thể bất biến với phép quay và tịnh tiến chính là gộp mọi ảnh nằm trong cùng một quỹ đạo của nhóm $SE(2)$ thành một nhãn duy nhất.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho nhóm cộng $2\mathbb{Z}$ tác động lên $\mathbb{Z}$ bằng phép cộng. Tìm $\operatorname{Orb}(5)$ và $\operatorname{Stab}(5)$.

<details markdown="1">
<summary>Đáp án</summary>

$\operatorname{Orb}(5) = \{ 5 + 2k : k \in \mathbb{Z} \}$ (tập tất cả các số lẻ) và $\operatorname{Stab}(5) = \{0\}$.
</details>

### Bậc 2: Hiểu khái niệm

2. Nhóm $SO(2)$ tác động lên mặt phẳng $\mathbb{R}^2$ bằng phép quay quanh gốc tọa độ. Các quỹ đạo có hình dạng gì? Nhóm ổn định của gốc $(0, 0)$ là gì?

<details markdown="1">
<summary>Đáp án</summary>

Quỹ đạo của $(0, 0)$ là chính nó (với $\operatorname{Stab}(0, 0) = SO(2)$). Quỹ đạo của mọi điểm $p \ne (0, 0)$ là đường tròn tâm $O$ bán kính $\lVert p \rVert$ (với $\operatorname{Stab}(p) = \{I_2\}$).
</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng nếu $y = g \cdot x$ (hai điểm cùng quỹ đạo), thì hai nhóm ổn định của chúng **liên hợp** với nhau: $\operatorname{Stab}(y) = g \operatorname{Stab}(x) g^{-1}$.

<details markdown="1">
<summary>Đáp án</summary>

$h \in \operatorname{Stab}(y) \iff h \cdot (g \cdot x) = g \cdot x \iff (g^{-1} h g) \cdot x = x \iff g^{-1} h g \in \operatorname{Stab}(x) \iff h \in g \operatorname{Stab}(x) g^{-1}$.
</details>

### Bậc 4: So sánh và Tư duy phản biện

4. Tác động nhân $GL_n(\mathbb{R}) \curvearrowright \mathbb{R}^n$ có bắc cầu không? Nó có đúng bao nhiêu quỹ đạo?

<details markdown="1">
<summary>Đáp án</summary>

Không bắc cầu. Có đúng 2 quỹ đạo: $\{0\}$ (vector không luôn bị giữ nguyên) và $\mathbb{R}^n \setminus \{0\}$ (mọi vector khác không đều biến được sang nhau bằng ma trận khả nghịch).
</details>

### Bậc 5: Khám phá mở rộng

5. Hãy tìm quỹ đạo và nhóm ổn định của $M = \operatorname{diag}(1, 2)$ dưới tác động đồng dạng của $GL_2(\mathbb{R})$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một tác động nhóm $G \curvearrowright X$ thỏa $e \cdot x = x$ và $(gh)\cdot x = g \cdot (h \cdot x)$.
- Các quỹ đạo $\operatorname{Orb}(x)$ phân hoạch tập $X$; mỗi nhóm ổn định $\operatorname{Stab}(x)$ là một nhóm con của $G$.
- Trong Ví dụ $D_4$, tích $\lvert \operatorname{Orb}(1) \rvert \cdot \lvert \operatorname{Stab}(1) \rvert = 4 \cdot 2 = 8 = \lvert D_4 \rvert$ — gợi mở trực tiếp cho **Định lý Quỹ đạo – Ổn định** ở bài sau.

</div>
