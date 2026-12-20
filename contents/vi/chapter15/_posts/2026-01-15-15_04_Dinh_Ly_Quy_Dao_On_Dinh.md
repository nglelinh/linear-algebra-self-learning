---
layout: post
title: "Định lý Quỹ đạo – Ổn định (Orbit–Stabilizer Theorem)"
chapter: '15'
order: 4
lang: vi
categories:
- chapter15
lesson_type: optional
excerpt: "Định lý trung tâm của Lý thuyết nhóm: |G| = |Orb(x)| · |Stab(x)|, chứng minh bằng lớp kề, đếm nhóm quay hình lập phương và liên hệ với định lý hạng–nhân."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và chứng minh **Định lý Quỹ đạo – Ổn định** qua song ánh giữa các lớp kề trái $G/\operatorname{Stab}(x)$ và quỹ đạo $\operatorname{Orb}(x)$;
- vận dụng công thức $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$ để đếm cấp nhóm đối xứng của đa diện đều (tứ diện, lập phương, bát diện, thập nhị diện);
- liên hệ trực giác cân bằng "độ lớn ảnh × độ lớn phần bất biến = toàn bộ" với **Định lý hạng – nhân** ($\dim V = \dim \operatorname{im} T + \dim \ker T$) trong Đại số tuyến tính.

</div>

## 1. Bài toán mở đầu

Cầm một khối lập phương (hoặc một con xúc xắc) trên tay. Có tất cả **bao nhiêu phép quay 3D** biến khối lập phương thành chính nó?

Đếm bằng tay từng trục quay rất dễ nhầm hoặc sót. Nhưng nếu chọn một mặt bất kỳ (gọi là $F$): mặt $F$ có thể quay tới bất kỳ mặt nào trong **6 mặt**, và khi đã giữ yên mặt $F$ ở trên cùng, ta chỉ còn đúng **4 phép quay** ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) quanh trục xuyên tâm mặt $F$.

**Câu hỏi:** Phải chăng tổng số phép quay luôn bằng đúng $6 \times 4 = 24$? Quy luật này có đúng cho mọi tác động nhóm hay không?

## 2. Trực giác và Khám phá

Hãy nghĩ về một "định luật bảo toàn" của đối xứng:

- Nếu một phần tử $x$ càng **tự do di chuyển** (quỹ đạo $\operatorname{Orb}(x)$ lớn), thì càng **ít** phép biến đổi giữ nó đứng yên (nhóm ổn định $\operatorname{Stab}(x)$ nhỏ).
- Ngược lại, nếu $x$ càng **đặc biệt/cố định** (như tâm hình tròn), thì rất **nhiều** phép biến đổi giữ nó đứng yên.

Tích của hai độ lớn ấy luôn cố định và bằng đúng cấp của nhóm $G$! Trong Đại số tuyến tính, ta đã gặp đúng tinh thần này ở **Định lý hạng – nhân**:

$$\dim(\operatorname{im} T) + \dim(\ker T) = \dim V.$$

Ở đây phép cộng chiều không gian đóng vai trò y hệt phép nhân lực lượng nhóm hữu hạn: **lớn ở ảnh (quỹ đạo) thì nhỏ ở nhân (nhóm ổn định)**, và ngược lại.

> *Video tham khảo truyền cảm hứng:* [Orbit–Stabilizer Theorem Explained: Group Theory and Symmetries](https://web.facebook.com/reel/2066974390817142) (tịnh tiến trên trục số, đối xứng hình học và mối liên hệ giữa kích thước quỹ đạo với nhóm ổn định).

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lớp kề trái và chỉ số).** Cho nhóm con $H \le G$ và phần tử $g \in G$. Tập

$$gH = \{ gh : h \in H \}$$

được gọi là **lớp kề trái** (left coset) của $H$ sinh bởi $g$. Tập hợp tất cả các lớp kề trái ký hiệu là $G/H$, và số lượng lớp kề trái $[G : H] = \lvert G/H \rvert$ gọi là **chỉ số** của $H$ trong $G$.
</div>

<div class="textbook-lemma" markdown="1">
**Bổ đề 1 (Định lý Lagrange).** Nếu $G$ là nhóm hữu hạn và $H \le G$, thì mọi lớp kề trái đều có cùng số phần tử $\lvert H \rvert$ và phân hoạch $G$, do đó

$$\lvert G \rvert = [G : H] \cdot \lvert H \rvert.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý Quỹ đạo – Ổn định / Orbit–Stabilizer Theorem).** Cho nhóm $G$ tác động lên tập hợp $X$ và $x \in X$. Tồn tại một **song ánh**

$$\Phi : G / \operatorname{Stab}(x) \longrightarrow \operatorname{Orb}(x), \qquad g\operatorname{Stab}(x) \longmapsto g \cdot x.$$

Đặc biệt, nếu $G$ hữu hạn thì

$$\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $H = \operatorname{Stab}(x)$. Ta kiểm tra $\Phi(gH) = g \cdot x$ xác định tốt và đơn ánh cùng một lúc:

$$g_1 H = g_2 H \iff g_2^{-1} g_1 \in H = \operatorname{Stab}(x) \iff (g_2^{-1} g_1) \cdot x = x \iff g_1 \cdot x = g_2 \cdot x.$$

Chiều thuận ($\Rightarrow$) chứng tỏ $\Phi$ **xác định tốt** (không phụ thuộc cách chọn đại diện của lớp kề). Chiều ngược ($\Leftarrow$) chứng tỏ $\Phi$ **đơn ánh**.

Cuối cùng, mọi phần tử $y \in \operatorname{Orb}(x)$ đều có dạng $y = g \cdot x = \Phi(gH)$ với một $g \in G$ nào đó, nên $\Phi$ **toàn ánh**.

Vậy $\Phi$ là song ánh, suy ra $\lvert \operatorname{Orb}(x) \rvert = \lvert G/H \rvert = [G : H]$. Khi $G$ hữu hạn, áp dụng Định lý Lagrange:

$$\lvert G \rvert = [G : H] \cdot \lvert H \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert.$$
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhóm quay của khối lập phương).** Gọi $G \le SO(3)$ là nhóm tất cả các phép quay bảo toàn khối lập phương.

- **Theo mặt ($6$ mặt):** Mọi mặt đều quay tới nhau được, nên $\lvert \operatorname{Orb}(F) \rvert = 6$. Giữ yên một mặt thì chỉ có $4$ phép quay quanh tâm mặt đó: $\lvert \operatorname{Stab}(F) \rvert = 4$. Vậy $\lvert G \rvert = 6 \cdot 4 = 24$.
- **Kiểm tra theo đỉnh ($8$ đỉnh):** $\lvert \operatorname{Orb}(v) \rvert = 8$; giữ yên một đỉnh $v$ thì có $3$ phép quay quanh đường chéo chính qua $v$: $\lvert \operatorname{Stab}(v) \rvert = 3$. Kiểm tra: $8 \cdot 3 = 24$!
- **Kiểm tra theo cạnh ($12$ cạnh):** $\lvert \operatorname{Orb}(e) \rvert = 12$; giữ yên một cạnh thì có $2$ phép quay ($0^\circ$ và $180^\circ$ quanh trục nối trung điểm hai cạnh đối diện): $\lvert \operatorname{Stab}(e) \rvert = 2$. Kiểm tra: $12 \cdot 2 = 24$!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tác động của $SO(3)$ lên mặt cầu đơn vị $S^2$).** Xét $SO(3)$ tác động lên $S^2 \subset \mathbb{R}^3$ bằng phép quay. Lấy cực bắc $N = (0, 0, 1)$:

- Mọi điểm trên mặt cầu $S^2$ đều quay về $N$ được: $\operatorname{Orb}(N) = S^2$.
- Các phép quay giữ yên cực bắc $N$ chính là các phép quay quanh trục $Oz$, tạo thành nhóm con $SO(2)$.

Vậy $SO(3) / SO(2)$ tương ứng song ánh với mặt cầu $S^2$!
</div>

## 5. Ứng dụng

- **Hóa học và Hình học phân tử:** Tính số đối xứng của phân tử có dạng tứ diện ($CH_4$, $\lvert G \rvert = 4 \cdot 3 = 12$ phép quay), bát diện ($SF_6$, $24$ phép quay) hay khối hai mươi mặt (virus đối xứng icosahedral, $12 \cdot 5 = 60$ phép quay).
- **Lý thuyết mã hóa và Tổ hợp:** Là nền tảng trực tiếp để chứng minh Bổ đề Burnside đếm số vòng cổ, đồng phân hóa học và cấu hình không tương đương (Bài 15.5).
- **Mạng nơ-ron bất biến (Equivariant Neural Networks):** Không gian thương $G/H$ giúp xây dựng phép tích chập trên mặt cầu $S^2 \cong SO(3)/SO(2)$ cho dữ liệu 3D và khí hậu.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tính cấp của nhóm quay 3D của một **tứ diện đều** bằng Định lý Quỹ đạo – Ổn định theo hai cách: chọn 1 đỉnh, rồi kiểm tra lại bằng cách chọn 1 cạnh.

<details markdown="1">
<summary>Đáp án</summary>

- Theo đỉnh: $4$ đỉnh trong quỹ đạo, mỗi đỉnh có $3$ phép quay giữ yên ($0^\circ, 120^\circ, 240^\circ$) $\implies \lvert G \rvert = 4 \cdot 3 = 12$.
- Theo cạnh: $6$ cạnh trong quỹ đạo, mỗi cạnh có $2$ phép quay giữ yên ($0^\circ, 180^\circ$ quanh trục nối trung điểm hai cạnh đối diện) $\implies \lvert G \rvert = 6 \cdot 2 = 12$.
</details>

2. Tính cấp của nhóm quay 3D của một **khối mười hai mặt đều** (dodecahedron: 12 mặt ngũ giác đều).

<details markdown="1">
<summary>Đáp án</summary>

Chọn một mặt ngũ giác $F$: $\lvert \operatorname{Orb}(F) \rvert = 12$, và $\lvert \operatorname{Stab}(F) \rvert = 5$ (quay $0^\circ, 72^\circ, 144^\circ, 216^\circ, 288^\circ$). Vậy $\lvert G \rvert = 12 \cdot 5 = 60$.
</details>

### Bậc 2: Hiểu khái niệm

3. Nếu một nhóm hữu hạn $G$ tác động **bắc cầu** lên tập $X$, hãy viết mối liên hệ giữa $\lvert X \rvert$, $\lvert G \rvert$ và $\lvert \operatorname{Stab}(x) \rvert$.

<details markdown="1">
<summary>Đáp án</summary>

Vì tác động bắc cầu nên $\operatorname{Orb}(x) = X$ với mọi $x \in X$. Định lý Quỹ đạo – Ổn định cho $\lvert G \rvert = \lvert X \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$, nên $\lvert X \rvert$ luôn phải là ước của $\lvert G \rvert$.
</details>

### Bậc 3: Phân tích và Chứng minh

4. Chứng minh rằng mọi nhóm cấp $p$ (với $p$ nguyên tố) đều chỉ có đúng hai nhóm con là $\{e\}$ và $G$, bằng cách dùng Định lý Lagrange.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $H \le G$ thì $\lvert H \rvert$ chia hết $\lvert G \rvert = p$. Vì $p$ nguyên tố nên $\lvert H \rvert = 1$ (suy ra $H = \{e\}$) hoặc $\lvert H \rvert = p$ (suy ra $H = G$).
</details>

### Bậc 4: So sánh và Tư duy phản biện

5. Lập bảng so sánh hai công thức song song: **Định lý Quỹ đạo – Ổn định** và **Định lý Hạng – Nhân** (trong Chương 6).

<details markdown="1">
<summary>Đáp án</summary>

- Không gian / Nhóm toàn phần: $G$ ($\lvert G \rvert$) $\leftrightarrow$ $V$ ($\dim V$).
- Phần "đến được": $\operatorname{Orb}(x) \cong G/\operatorname{Stab}(x)$ $\leftrightarrow$ $\operatorname{im} T \cong V/\ker T$.
- Phần "bị giữ yên / triệt tiêu": $\operatorname{Stab}(x)$ $\leftrightarrow$ $\ker T$.
- Công thức cân bằng: $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$ $\leftrightarrow$ $\dim V = \dim \operatorname{im} T + \dim \ker T$.
</details>

### Bậc 5: Khám phá mở rộng

6. Xét nhóm đối xứng **toàn phần** (cả quay và phản xạ) của khối lập phương trong $O(3)$. Hãy tính cấp của nhóm này bằng Định lý Quỹ đạo – Ổn định và chỉ ra nhóm con quay $G \le O(3)$ có chỉ số bằng mấy.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Định lý Quỹ đạo – Ổn định:** tồn tại song ánh $G/\operatorname{Stab}(x) \xrightarrow{\sim} \operatorname{Orb}(x)$.
- Khi $G$ hữu hạn: $\lvert G \rvert = \lvert \operatorname{Orb}(x) \rvert \cdot \lvert \operatorname{Stab}(x) \rvert$.
- Ứng dụng tức thì: nhóm quay của tứ diện có $12$ phần tử, lập phương $24$ phần tử, khối 12 mặt đều $60$ phần tử; trên mặt cầu $S^2 \cong SO(3)/SO(2)$.

</div>
