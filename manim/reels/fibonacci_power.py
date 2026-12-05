"""Reel fibonacci-power (Chương 09, bài 09-06): luỹ thừa ma trận và tỷ lệ vàng.
Dãy Fibonacci F₀ = 0, F₁ = 1, F₂ = 1, F₃ = 2, ... ; [F_{k+1}; F_k] = A^k [1; 0] với A = [1 1; 1 0].
Trị riêng φ = (1+√5)/2 ≈ 1,618 và ψ = (1−√5)/2 ≈ −0,618; Binet: F_k = (φ^k − ψ^k)/√5.
Cảnh 2D vẽ các điểm (F_{k+1}, F_k) = A^k (1; 0) trên mặt phẳng; hướng riêng (φ; 1), độ dốc 1/φ = φ − 1.
Render: manim -qh --fps 30 --disable_caching fibonacci_power.py FibonacciPower"""
from la_theme import *

A = np.array([[1.0, 1.0], [1.0, 0.0]])
PHI = (1 + 5 ** 0.5) / 2
PSI = (1 - 5 ** 0.5) / 2
F = [0, 1]
for _ in range(14):
    F.append(F[-1] + F[-2])
assert F[:10] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
PTS = [np.array([float(F[k + 1]), float(F[k])]) for k in range(9)]   # A^k (1;0) = (F_{k+1}; F_k)
for k in range(8):
    assert np.allclose(A @ PTS[k], PTS[k + 1])
assert np.allclose(A @ [PHI, 1], [PHI ** 2, PHI]) and np.isclose(PHI ** 2, PHI + 1)
assert np.allclose(A @ [PSI, 1], [PSI ** 2, PSI])
for k in range(12):
    assert np.isclose((PHI ** k - PSI ** k) / 5 ** 0.5, F[k])
RAT = [F[k + 1] / F[k] for k in range(1, 11)]

PL = Plane2D(C=(0, 2.0, 0), U=0.36, R=9.5)
P = PL.P


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


class FibonacciPower(Scene):
    def construct(self):
        Bt = Beats(self, "fibonacci-power")
        self.add(background())
        ttl = title("Luỹ thừa ma trận và tỷ lệ vàng", 46)

        def axes():
            g = VGroup(Line(P(-0.6, 0), P(9.2, 0), color=TXT, stroke_width=2, stroke_opacity=0.5),
                       Line(P(0, -0.6), P(0, 8.4), color=TXT, stroke_width=2, stroke_opacity=0.5))
            for k in (2, 4, 6, 8):
                g.add(Text(str(k), font=FONT, font_size=20, color=TXT).set_opacity(0.5).next_to(P(k, 0), DOWN, 0.08))
                g.add(Text(str(k), font=FONT, font_size=20, color=TXT).set_opacity(0.5).next_to(P(0, k), LEFT, 0.08))
            return g
        ax = axes()

        # ----- hook: dãy số -----
        Bt.mark("hook")
        cap = caption("0, 1, 1, 2, 3, 5, 8, 13, …  mỗi số bằng tổng hai số trước")
        seq = VGroup(*[Text(str(f), font=FONT, font_size=44, color=ACC) for f in F[:9]]).arrange(RIGHT, buff=0.55)
        seq.move_to([0, 3.2, 0])
        arcs = VGroup()
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in seq], lag_ratio=0.25), run_time=3.0)
        for i in range(2, 9):
            a, b, c = seq[i - 2], seq[i - 1], seq[i]
            arcs.add(ArcBetweenPoints(a.get_top() + UP * 0.05, c.get_top() + UP * 0.05, angle=-TAU / 5,
                                      color=MINT, stroke_width=2.5).set_opacity(0.8))
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3), run_time=3.0)
        self.wait(2.0)

        # ----- viết thành vectơ -----
        Bt.mark("vector")
        self.play(FadeOut(arcs), ReplacementTransform(cap, cap := caption("Ghép hai số liên tiếp thành một vectơ")),
                  seq.animate.scale(0.6).move_to([0, 5.6, 0]), FadeIn(ax), run_time=1.0)
        dots = VGroup()
        labels = VGroup()
        for k in range(6):
            p = P(PTS[k])
            dots.add(glow_dot(p, ACC))
        for k, off in enumerate([[0.25, -0.42, 0], [-0.62, 0.12, 0], [0.62, -0.22, 0],
                                 [0.62, -0.18, 0], [0.62, -0.15, 0], [0.62, -0.12, 0]]):
            labels.add(Text(f"({F[k + 1]}; {F[k]})", font=FONT, font_size=22, color=SOFT).move_to(P(PTS[k]) + np.array(off)))
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.3), run_time=3.0)
        mat = readout("A = [1 1; 1 0]:    A (Fₖ₊₁; Fₖ) = (Fₖ₊₁ + Fₖ; Fₖ₊₁) = (Fₖ₊₂; Fₖ₊₁)", -2.9, 28, TXT)
        self.play(FadeIn(mat), run_time=0.6)
        self.wait(4.0)

        # ----- nhân A lặp lại -----
        Bt.mark("iterate")
        self.play(ReplacementTransform(cap, cap := caption("Nhân A lặp lại: mỗi bước nhảy sang điểm kế tiếp")),
                  run_time=0.6)
        arrows = VGroup()
        for k in range(5):
            a, b = P(PTS[k]), P(PTS[k + 1])
            arrows.add(arrow(a, b, MINT, 4, 0.16))
        for k in range(5):
            self.play(GrowArrow(arrows[k]) if isinstance(arrows[k], Arrow) else Create(arrows[k]), run_time=0.9)
            self.play(flash(P(PTS[k + 1]), MINT), run_time=0.4)
        self.wait(2.0)

        # ----- hướng riêng -----
        Bt.mark("eigendir")
        self.play(ReplacementTransform(cap, cap := caption("Các điểm dồn về một đường thẳng: hướng riêng (φ; 1)")),
                  run_time=0.6)
        eig = DashedLine(P(-0.5, -0.5 / PHI), P(8.8, 8.8 / PHI), color=ROSE, stroke_width=3)
        elab = Text("hướng (φ; 1)", font=FONT, font_size=24, color=ROSE).move_to(P(8.2, 8.2 / PHI) + np.array([0.0, 0.45, 0]))
        self.play(Create(eig), FadeIn(elab), run_time=1.5)
        r_phi = readout("φ = (1 + √5)/2 ≈ 1,618      A (φ; 1) = φ·(φ; 1),  độ dốc 1/φ", -3.6, 28, ROSE)
        self.play(FadeIn(r_phi), run_time=0.6)
        self.wait(5.0)

        # ----- zíc zắc quanh hướng riêng -----
        Bt.mark("zigzag")
        self.play(ReplacementTransform(cap, cap := caption("Các điểm nằm xen kẽ hai bên đường riêng, ngày càng sát")),
                  FadeOut(r_phi), run_time=0.6)
        nvec = np.array([-1.0, PHI]) / np.sqrt(1 + PHI ** 2)
        perps = VGroup()
        for k in range(6):
            p = PTS[k]
            d = float(p @ nvec)
            foot = p - d * nvec
            perps.add(Line(P(p), P(foot), color=WARN if d < 0 else MINT, stroke_width=5))
        assert np.allclose([float(PTS[k] @ nvec) for k in range(4)], [-0.526, 0.325, -0.201, 0.124], atol=2e-3)
        self.play(LaggedStart(*[Create(l) for l in perps], lag_ratio=0.3),
                  run_time=3.0)
        zr = readout("khoảng cách tới đường riêng: −0,53;  0,33;  −0,20;  0,12;  −0,08;  0,05   (đổi dấu, nhỏ dần)",
                     -3.6, 24, TXT)
        self.play(FadeIn(zr), run_time=0.6)
        self.wait(6.0)
        self.play(FadeOut(VGroup(perps, zr)), run_time=0.6)

        # ----- tỷ số -----
        Bt.mark("ratio")
        self.play(ReplacementTransform(cap, cap := caption("Tỷ số Fₖ₊₁/Fₖ tiến về φ")), run_time=0.6)
        rows = VGroup()
        for k in range(1, 9):
            rows.add(Text(f"{F[k + 1]}/{F[k]} = {nf(F[k + 1] / F[k], 3)}", font=FONT, font_size=24,
                          color=TXT if k < 8 else MINT))
        rows.arrange_in_grid(rows=2, cols=4, buff=(0.45, 0.3)).move_to([0, -4.6, 0])
        self.play(FadeOut(mat), FadeOut(r_phi), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.25), run_time=3.5)
        self.wait(5.0)

        # ----- đa thức đặc trưng -----
        Bt.mark("charpoly")
        self.play(ReplacementTransform(cap, cap := caption("Vì sao là φ? Giải phương trình đặc trưng")),
                  FadeOut(rows), run_time=0.6)
        c1 = readout("det(A − λ I) = det [1 − λ, 1; 1, −λ] = λ(λ − 1) − 1 = λ² − λ − 1", -2.9, 28, TXT)
        c2 = readout("λ = (1 ± √5)/2:   φ ≈ 1,618  và  ψ ≈ −0,618,   |ψ| < 1 < φ", -3.6, 28, MINT)
        assert np.allclose(np.sort(np.linalg.eigvals(A)), np.sort([PSI, PHI]))
        self.play(FadeIn(c1), run_time=0.6)
        self.wait(4.0)
        self.play(FadeIn(c2), run_time=0.6)
        self.wait(5.0)
        self.play(FadeOut(c1), FadeOut(c2), run_time=0.5)

        # ----- phép lặp luỹ thừa -----
        Bt.mark("power")
        self.play(ReplacementTransform(cap, cap := caption("Phép lặp luỹ thừa: nhân A rồi chuẩn hoá độ dài về 1")),
                  run_time=0.6)
        x0 = np.array([0.2, 1.0])
        seqx = [x0 / np.linalg.norm(x0)]
        for _ in range(6):
            y = A @ seqx[-1]
            seqx.append(y / np.linalg.norm(y))
        RAD = 3.2
        circ = Circle(radius=RAD * PL.U, color=SOFT, stroke_width=1.5, stroke_opacity=0.5).move_to(P(0, 0))
        self.play(Create(circ), FadeOut(VGroup(arrows, dots, labels)), run_time=1.0)
        TH = [np.arctan2(v[1], v[0]) for v in seqx]

        def vdir(u):
            k = min(int(np.floor(u)), len(TH) - 2)
            f = smooth(u - k) if u < len(TH) - 1 else 1.0
            t = TH[k] + (TH[k + 1] - TH[k]) * f
            return np.array([np.cos(t), np.sin(t)])
        u = ValueTracker(0.0)
        tip = lambda uu: P(RAD * vdir(uu))
        avec = always_redraw(lambda: arrow(P(0, 0), tip(u.get_value()), ACC, 6, 0.18))
        head = glow_dot(tip(0.0), ACC)
        head.add_updater(lambda m: m.move_to(tip(u.get_value())))
        trail = comet_trail(tip, u, ACC, length=0.5)
        self.add(trail, avec, head)
        pl = readout("x₀ = (0,2; 1) chuẩn hoá      xₖ₊₁ = A xₖ / |A xₖ|", -2.9, 28, TXT)
        ang = live_text(lambda: f"góc của xₖ: {nf(np.degrees(np.arctan2(vdir(u.get_value())[1], vdir(u.get_value())[0])), 1)}°"
                                f"      góc của (φ; 1): {nf(np.degrees(np.arctan2(1, PHI)), 1)}°", -3.6, 26, MINT)
        kl = live_text(lambda: f"k = {min(int(round(u.get_value())), 6)}", -4.2, 26, SOFT)
        self.play(FadeIn(pl), FadeIn(ang), FadeIn(kl), run_time=0.6)
        ghosts = VGroup()
        for k in range(1, 7):
            self.play(u.animate.set_value(float(k)), run_time=1.4, rate_func=linear)
            g = Line(P(0, 0), P(RAD * seqx[k - 1]), color=SOFT, stroke_width=2, stroke_opacity=0.3)
            ghosts.add(g)
            self.add(g)
            self.wait(0.6)
        self.wait(4.0)

        # ----- Binet -----
        Bt.mark("binet")
        self.play(ReplacementTransform(cap, cap := caption("Công thức Binet: Fₖ = (φᵏ − ψᵏ)/√5")),
                  FadeOut(VGroup(circ, avec, head, trail, ghosts, pl, ang, kl)),
                  FadeIn(VGroup(dots, labels, arrows)), run_time=0.8)
        b1 = readout("A = P D P⁻¹,  D = diag(φ, ψ)   ⇒   Aᵏ = P Dᵏ P⁻¹", -2.9, 28, TXT)
        b2 = readout("ψ = (1 − √5)/2 ≈ −0,618,  |ψ| < 1 nên ψᵏ → 0", -3.6, 26, SOFT)
        b3 = readout("Fₖ là số nguyên gần φᵏ/√5 nhất.  F₁₀ = 55,  φ¹⁰/√5 ≈ 55,0036", -4.3, 26, MINT)
        assert abs(PHI ** 10 / 5 ** 0.5 - 55) < 0.01 and F[10] == 55
        self.play(FadeIn(b1), run_time=0.6)
        self.wait(3.0)
        self.play(FadeIn(b2), run_time=0.6)
        self.wait(3.0)
        self.play(FadeIn(b3), flash(P(PTS[5]), MINT), run_time=0.8)
        self.wait(5.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("[Fₖ₊₁; Fₖ] = Aᵏ [1; 0]", font=FONT, font_size=34, color=TXT)
        f2 = Text("Aᵏ = P Dᵏ P⁻¹,   Dᵏ = diag(φᵏ, ψᵏ)", font=FONT, font_size=32, color=MINT)
        f3 = Text("Fₖ₊₁/Fₖ → φ ≈ 1,618  (tỷ lệ vàng)", font=FONT, font_size=30, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.7, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(VGroup(b1, b2, b3)),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- bảng luỹ thừa, định thức và đẳng thức Cassini -----
        Bt.mark("table")
        self.play(FadeOut(box), FadeOut(card),
                  ReplacementTransform(cap, cap := caption("Bản thân Aᵏ chứa ba số Fibonacci liền nhau")), run_time=0.8)
        A2, A3, A5 = (np.linalg.matrix_power(A, k) for k in (2, 3, 5))
        assert np.allclose(A2, [[2, 1], [1, 1]]) and np.allclose(A3, [[3, 2], [2, 1]]) and np.allclose(A5, [[8, 5], [5, 3]])
        tl = [("A² = [2 1; 1 1]     A³ = [3 2; 2 1]     A⁵ = [8 5; 5 3]", TXT),
              ("Aᵏ = [Fₖ₊₁  Fₖ;  Fₖ  Fₖ₋₁]", MINT)]
        to = []
        for k, (t_, c_) in enumerate(tl):
            o = readout(t_, -2.9 - 0.6 * k, 26, c_)
            to.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.0)
        sqs = VGroup()
        for k, col in zip(range(0, 4), (SOFT, ACC, WARN, ROSE)):
            Mk = np.linalg.matrix_power(A, k)
            sqs.add(Polygon(*[P(Mk @ np.array(v, dtype=float)) for v in ((0, 0), (1, 0), (1, 1), (0, 1))],
                            stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.25))
        for s_ in sqs:
            self.play(FadeIn(s_), run_time=0.7)
            self.wait(0.4)
        t3 = readout("ảnh của ô vuông đơn vị: dẹt dần theo hướng (φ; 1) nhưng diện tích luôn bằng 1", -4.1, 23, WARN)
        self.play(FadeIn(t3), run_time=0.4)
        self.wait(1.5)
        assert 8 * 3 - 5 * 5 == -1 and round(np.linalg.det(A5)) == -1
        t4 = readout("det Aᵏ = (−1)ᵏ  ⇒  Fₖ₊₁Fₖ₋₁ − Fₖ² = (−1)ᵏ;   k = 5: 8·3 − 5² = −1", -4.7, 23, MINT)
        self.play(FadeIn(t4), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(*to, t3, t4, sqs)), run_time=0.5)

        # ----- bình phương liên tiếp -----
        Bt.mark("fast")
        self.play(ReplacementTransform(cap, cap := caption("Tính F₁₆ nhanh: bình phương liên tiếp")), run_time=0.6)
        A8, A16 = np.linalg.matrix_power(A, 8), np.linalg.matrix_power(A, 16)
        assert np.allclose(A8, [[34, 21], [21, 13]]) and np.allclose(A16, [[1597, 987], [987, 610]])
        fl = [("A → A² → A⁴ → A⁸ → A¹⁶: chỉ 4 phép nhân thay vì 15", TXT),
              ("A⁴ = [5 3; 3 2]      A⁸ = (A⁴)² = [34 21; 21 13]", SOFT),
              ("A¹⁶ = (A⁸)² = [1597 987; 987 610]   ⇒   F₁₆ = 987", MINT),
              ("Fₙ cần khoảng log₂ n phép nhân ma trận 2 × 2", ACC)]
        fo = []
        for k, (t_, c_) in enumerate(fl):
            o = readout(t_, -2.9 - 0.6 * k, 25, c_)
            fo.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*fo)), run_time=0.5)

        # ----- số Lucas: vectơ đầu khác -----
        Bt.mark("lucas")
        self.play(ReplacementTransform(cap, cap := caption("Bắt đầu từ (1; 2): dãy Lucas 2, 1, 3, 4, 7, 11, …")),
                  run_time=0.6)
        LP = [np.array([1.0, 2.0])]
        for _ in range(3):
            LP.append(A @ LP[-1])
        assert np.allclose(LP, [[1, 2], [3, 1], [4, 3], [7, 4]])
        ldots = VGroup(*[glow_dot(P(p), ROSE) for p in LP])
        larr = VGroup(*[Arrow(P(LP[k]), P(LP[k + 1]), buff=0.08, color=ROSE, stroke_width=3,
                              max_tip_length_to_length_ratio=0.15) for k in range(3)])
        lr = readout("Lₖ₊₁/Lₖ:  3/1 = 3   4/3 ≈ 1,33   7/4 = 1,75   11/7 ≈ 1,571   18/11 ≈ 1,636", -2.9, 23, ROSE)
        self.play(FadeIn(ldots[0]), run_time=0.4)
        for k in range(3):
            self.play(GrowArrow(larr[k]), FadeIn(ldots[k + 1]), run_time=0.8)
            self.wait(0.4)
        self.play(FadeIn(lr), run_time=0.4)
        self.wait(2.0)
        assert abs(PHI ** 10 + PSI ** 10 - 123) < 1e-9
        lr2 = readout("cùng bị hút về hướng (φ; 1): tỉ số cũng → φ", -3.5, 25, MINT)
        lr3 = readout("Lₖ = φᵏ + ψᵏ   (L₁₀ = 123,  φ¹⁰ ≈ 122,99)", -4.1, 25, ACC)
        self.play(FadeIn(lr2), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(lr3), run_time=0.4)
        self.wait(3.0)
        self.play(FadeOut(VGroup(ldots, larr, lr, lr2, lr3)), run_time=0.5)

        # ----- truy hồi khác: xₖ₊₁ = xₖ + 2xₖ₋₁ -----
        Bt.mark("general")
        B2 = np.array([[1.0, 2.0], [1.0, 0.0]])
        xs = [0, 1]
        for _ in range(8):
            xs.append(xs[-1] + 2 * xs[-2])
        assert xs[:9] == [0, 1, 1, 3, 5, 11, 21, 43, 85]
        assert all((2 ** k - (-1) ** k) // 3 == xs[k] for k in range(10))
        assert np.allclose(np.sort(np.linalg.eigvals(B2)), [-1, 2])
        self.play(ReplacementTransform(cap, cap := caption("Truy hồi khác: xₖ₊₁ = xₖ + 2xₖ₋₁")), run_time=0.6)
        gl = [("0, 1, 1, 3, 5, 11, 21, 43, 85, …", ACC),
              ("ma trận [1 2; 1 0]:  λ² − λ − 2 = 0  ⇒  λ = 2, λ = −1", TXT),
              ("xₖ = (2ᵏ − (−1)ᵏ)/3:   tỉ số 85/43 ≈ 1,977 → 2", MINT),
              ("trị riêng lớn nhất quyết định tốc độ tăng của mọi dãy truy hồi tuyến tính", WARN)]
        go = []
        for k, (t_, c_) in enumerate(gl):
            o = readout(t_, -2.9 - 0.6 * k, 24, c_)
            go.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.4)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*go)), run_time=0.5)

        # ----- đẳng thức nhân đôi từ Aᵐ⁺ⁿ = AᵐAⁿ -----
        Bt.mark("double")
        self.play(ReplacementTransform(cap, cap := caption("A²ⁿ = (Aⁿ)²: đẳng thức Fibonacci miễn phí")), run_time=0.6)
        assert F[10] == F[5] * (F[6] + F[4]) == 55 and F[11] == F[6] ** 2 + F[5] ** 2 == 89
        dl = [("A⁵ = [8 5; 5 3]   ⇒   A¹⁰ = (A⁵)² = [89 55; 55 34]", TXT),
              ("góc trên phải:  F₁₀ = 5·8 + 3·5 = Fₙ(Fₙ₊₁ + Fₙ₋₁) = 55", MINT),
              ("góc trên trái:  F₁₁ = 8² + 5² = Fₙ₊₁² + Fₙ² = 89", ACC)]
        dd = []
        for k, (t_, c_) in enumerate(dl):
            o = readout(t_, -2.9 - 0.6 * k, 24, c_)
            dd.append(o)
            self.play(FadeIn(o, shift=DOWN * 0.15), run_time=0.5)
            self.wait(2.2)
        self.wait(1.0)
        self.play(FadeOut(VGroup(*dd)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: F₂₀ = 6765. Không tính φ²⁰, hãy đoán F₂₁\nbằng cách dùng tỷ lệ vàng (làm tròn).",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.6, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
