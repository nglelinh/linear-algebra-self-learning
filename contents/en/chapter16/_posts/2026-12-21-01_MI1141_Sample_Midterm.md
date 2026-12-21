---
layout: post
title: "Sample Midterm Exam — Algebra (MI1141, HUST)"
chapter: "16"
order: 1
lang: en
categories:
- chapter16
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>
<div class="exam-compact" markdown="1">

Hanoi University of Science and Technology, School of Applied Mathematics and Informatics · **Sample midterm exam, Algebra (MI1141)** · code 36799 · 15 questions, 30 minutes: questions 1–8 have one correct option, questions 9–12 require all correct options, questions 13–15 are fill-in. The questions are in the original images below (in Vietnamese); the solutions keep only the computational steps. The options carry no letters, so answers are given by content.

## 1. Original exam (2 pages)

<div class="exam-gallery">
<figure><a href="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p1.jpg" alt="MI1141 Algebra sample midterm, page 1" loading="lazy" width="1240" height="1754"></a><figcaption>Page 1</figcaption></figure>
<figure><a href="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p2.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter16/mi1141-daiso-p2.jpg" alt="MI1141 Algebra sample midterm, page 2" loading="lazy" width="1240" height="1754"></a><figcaption>Page 2</figcaption></figure>
</div>

<p class="exam-note"><small>Click an image to view it at full size.</small></p>

## 2. Answer key and lesson references

| Question | Answer | Topic | Lesson references |
|---:|:---:|---|---|
| [Q 1](#g1-4) | $$p\to(p\wedge q)$$ and $$\overline{q}\to\overline{p}$$ | Implication | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 2](#g1-4) | $$\dfrac{f(x)}{g(x)}=0$$ | Difference of sets | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 3](#g1-4) | $$3$$ | Preimage | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 4](#g1-4) | $$-2^{15}$$ | Powers of complex numbers | [00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Q 5](#g5-8) | $$(AB)^T=A^TB^T$$ | Transpose of a product | [03-05]({{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}) |
| [Q 6](#g5-8) | $$12$$ | Matrix polynomial | [03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}), [03-02]({{ '/contents/en/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }}) |
| [Q 7](#g5-8) | $$-2x+7y=4$$ | $$3\times 3$$ determinant | [04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}) |
| [Q 8](#g5-8) | $$11$$ | Intersection of intervals | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 9](#g9-12) | $$C\to B$$; $$C\to A$$; $$A\to(B\vee C)$$ | Truth values of propositions | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 10](#g9-12) | $$\lvert S\rvert=2$$; equal moduli; real product | Equation in complex numbers | [00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}) |
| [Q 11](#g9-12) | Preimage is a circle centred at $$(0;0)$$; image is a circle of radius $$2\sqrt2$$; injective; surjective | Images and preimages under a linear map | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}), [06-04]({{ '/contents/en/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }}) |
| [Q 12](#g9-12) | $$\det A^k=(\det A)^k$$; $$\det(AB)=\det A\cdot\det B$$; $$\det A^T=\det A$$ | Properties of determinants | [04-02]({{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}), [04-05]({{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |
| [Q 13](#g13-15) | $$-2$$ | Matrix equation, transpose | [03-05]({{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}), [03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}) |
| [Q 14](#g13-15) | injective (one-to-one) | Injectivity | [00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}) |
| [Q 15](#g13-15) | $$\dfrac{1}{36}$$ (when $$X$$ is invertible) | Matrix equation, determinant of a product | [03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [04-05]({{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}) |

## 3. Concise solutions by question group

Click a group heading to open its solutions. See the original images above for the full questions.

<details markdown="1" id="g1-4">
<summary>Questions 1–4: Propositions, sets, maps and complex numbers <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a></span></summary>

- **Q 1:** $$p\to q$$ is equivalent to $$\overline q\to\overline p$$. Also $$p\to(p\wedge q)$$ is equivalent to $$p\to q$$: if $$p$$ is true then $$p\wedge q$$ is true if and only if $$q$$ is true; if $$p$$ is false both implications are true. Hence two options are correct.
- **Q 2:** $$x\in A\setminus B$$ if and only if $$f(x)=0$$ and $$g(x)\ne 0$$, which is exactly the condition for $$\dfrac{f(x)}{g(x)}=0$$ ([00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})). The other equations have solution sets $$A\cup B$$, $$A\cap B$$, or a set depending on the sign of $$g$$.
- **Q 3:** $$f^{-1}(A)$$ consists of the solutions of $$x^2-4x=-4$$, that is $$(x-2)^2=0$$ ($$x=2$$), and of $$x^2-4x=0$$ ($$x=0$$, $$x=4$$). There are 3 elements ([00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})).
- **Q 4:** $$\dfrac{-1+\sqrt3\,i}{1-i}=\dfrac{(-1+\sqrt3\,i)(1+i)}{2}=\dfrac{-1-\sqrt3}{2}+\dfrac{-1+\sqrt3}{2}\,i$$, with modulus $$\sqrt2$$ and argument $$\dfrac{11\pi}{12}$$. Hence $$z=(\sqrt2)^{30}\left(\cos\dfrac{55\pi}{2}+i\sin\dfrac{55\pi}{2}\right)=2^{15}(0-i)=-2^{15}i$$, so the imaginary part is $$-2^{15}$$ ([00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})).

</details>

<details markdown="1" id="g5-8">
<summary>Questions 5–8: Matrices, determinants and real intervals <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}">03-05</a>, <a href="{{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}">03-01</a>, <a href="{{ '/contents/en/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }}">03-02</a>, <a href="{{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }}">04-01</a>, <a href="{{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a></span></summary>

- **Q 5:** The correct rule is $$(AB)^T=B^TA^T$$ ([03-05]({{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }})). The statement that may fail is $$(AB)^T=A^TB^T$$; the other three always hold.
- **Q 6:** $$A^2=\begin{pmatrix}3&-2&2\\ 3&2&3\\ -1&-1&3\end{pmatrix}$$, so $$f(A)=A^2-A+2I=\begin{pmatrix}4&-2&0\\ 1&3&4\\ -2&0&5\end{pmatrix}$$. The diagonal sum is $$4+3+5=12$$ ([03-01]({{ '/contents/en/chapter03/03_01_Cac_Phep_Toan_Tren_Ma_Tran/' | relative_url }}), [03-02]({{ '/contents/en/chapter03/03_02_Nhan_Ma_Tran_Bon_Cach_Nhin/' | relative_url }})).
- **Q 7:** Expanding along the first row ([04-01]({{ '/contents/en/chapter04/04_01_Dinh_Thuc_Qua_Dien_Tich_Va_The_Tich/' | relative_url }})): $$\begin{vmatrix}x&1&2\\ y&2&0\\ 1&3&-1\end{vmatrix}=-2x+7y-4=0$$, that is $$-2x+7y=4$$.
- **Q 8:** The first interval is open at $$\dfrac{m}{m-1}$$, so the intersection is empty if and only if $$\dfrac{m}{m-1}\le m+3$$. With a common denominator: $$\dfrac{m^2+m-3}{m-1}\ge 0$$, $$m\ne 1$$, with solution $$\dfrac{-1-\sqrt{13}}{2}\le m<1$$ or $$m\ge \dfrac{-1+\sqrt{13}}{2}$$. The integers $$m<10$$ satisfying this are $$-2,-1,0,2,3,\dots,9$$, $$11$$ values in total.

</details>

<details markdown="1" id="g9-12">
<summary>Questions 9–12: Multiple correct options <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }}">00-02</a>, <a href="{{ '/contents/en/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }}">06-04</a>, <a href="{{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }}">04-02</a>, <a href="{{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a></span></summary>

- **Q 9:** $$A$$ is false and $$B$$ is true, so $$B\to A$$ is false. The proposition $$(B\to A)\leftrightarrow(C\leftrightarrow A)$$ is false when $$C\leftrightarrow A$$ is true, that is when $$C$$ is false (since $$A$$ is false). Then $$C\to B$$, $$C\to A$$ and $$A\to(B\vee C)$$ are true, while $$C$$, $$A\vee C$$ and $$B\wedge A$$ are false.
- **Q 10:** Write $$z=a+bi$$: $$z\overline z+z-\overline z=a^2+b^2+2bi=1+i$$, so $$b=\tfrac12$$ and $$a=\pm\tfrac{\sqrt3}{2}$$. Thus $$S=\left\{\pm\tfrac{\sqrt3}{2}+\tfrac{i}{2}\right\}$$.
  - True: $$\lvert S\rvert=2$$; both elements have modulus $$1$$; the product is $$-1$$, a real number.
  - False: $$S\cap\mathbb{R}=\varnothing$$; the sum is $$i$$, not real; no element is purely imaginary ([00-02]({{ '/contents/en/chapter00/00_02_So_Phuc_Va_Truong_So/' | relative_url }})).
- **Q 11:** The matrix of $$f$$ is $$\begin{pmatrix}1&-1\\ 1&1\end{pmatrix}$$ with determinant $$2\ne 0$$, so $$f$$ is bijective: injective and surjective ([06-04]({{ '/contents/en/chapter06/06_04_Hop_Nghich_Dao_Va_Dang_Cau/' | relative_url }})). Since $$\lVert f(x,y)\rVert^2=2(x^2+y^2)$$:
  - $$f^{-1}(A)$$ is $$x^2+y^2=2$$, a circle centred at $$(0;0)$$ of radius $$\sqrt2$$;
  - $$f(A)$$ is a circle centred at $$(0;0)$$ of radius $$2\sqrt2$$, not a disk.
- **Q 12:** True: $$\det A^k=(\det A)^k$$, $$\det(AB)=\det A\cdot\det B$$ ([04-05]({{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }})), $$\det A^T=\det A$$ ([04-02]({{ '/contents/en/chapter04/04_02_Tinh_Chat_Cua_Dinh_Thuc/' | relative_url }})). Not true in general: $$\det(kA)=k^n\det A$$, $$\det(-A)=(-1)^n\det A$$, $$\det(A+B)\ne\det A+\det B$$.

</details>

<details markdown="1" id="g13-15">
<summary>Questions 13–15: Fill-in answers <span class="exam-refs">— Lessons: <a href="{{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }}">03-05</a>, <a href="{{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}">03-03</a>, <a href="{{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }}">00-01</a>, <a href="{{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }}">04-05</a></span></summary>

- **Q 13:** $$X=\left(\begin{pmatrix}1&2\\ 3&4\end{pmatrix}^T\right)^{-1}\begin{pmatrix}3&5\\ 2&4\end{pmatrix}=\begin{pmatrix}-3&-4\\ 2&3\end{pmatrix}$$ ([03-03]({{ '/contents/en/chapter03/03_03_Ma_Tran_Nghich_Dao/' | relative_url }}), [03-05]({{ '/contents/en/chapter03/03_05_Chuyen_Vi_Doi_Xung_Va_Ma_Tran_Khoi/' | relative_url }})). The sum of the entries is $$-2$$.
- **Q 14:** The condition "$$x_1\ne x_2$$ implies $$f(x_1)\ne f(x_2)$$" defines an injective map ([00-01]({{ '/contents/en/chapter00/00_01_Tap_Hop_Anh_Xa_Va_Quan_He/' | relative_url }})).
- **Q 15:** Let $$M$$ be the product of the first two matrices, $$\det M=-36$$, and $$C$$ the matrix on the right, $$\det C=-1$$. The equation is $$MX^2=CX$$, equivalently $$(MX-C)X=0$$.
  - If $$X$$ is invertible then $$X=M^{-1}C$$ and $$\det X=\dfrac{\det C}{\det M}=\dfrac{1}{36}$$ ([04-05]({{ '/contents/en/chapter04/04_05_Dinh_Thuc_Cua_Tich_Va_Y_Nghia_Hinh_Hoc/' | relative_url }})).
  - The equation also has singular solutions, for instance $$X=0$$, with $$\det X=0$$: if $$v$$ is an eigenvector of $$M^{-1}C$$ for a real eigenvalue $$\lambda$$ and $$u^Tv=\lambda$$, then $$X=vu^T$$ is a solution.

</details>

</div>
