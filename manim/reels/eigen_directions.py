"""Reel eigen-directions (Chương 09, bài 09-01): hướng nào không bị xoay?
Vòng 24 vectơ đơn vị chịu M(s) = (1 − s) I + s A. Ba ma trận: đối xứng [2 1; 1 2] (hai hướng riêng,
trị riêng 3 và 1), trượt [1 1; 0 1] (một hướng riêng), quay 60° (không hướng nào, trị riêng phức).
Render: manim -qh --fps 30 --disable_caching eigen_directions.py EigenDirections"""
from la_theme import *

N = 24
ANG = np.arange(N) * 2 * np.pi / N
A_SYM = np.array([[2.0, 1.0], [1.0, 2.0]])
A_SHR = np.array([[1.0, 1.0], [0.0, 1.0]])
c60, s60 = np.cos(np.pi / 3), np.sin(np.pi / 3)
A_ROT = np.array([[c60, -s60], [s60, c60]])
w, V = np.linalg.eigh(A_SYM)
assert np.allclose(w, [1, 3]) and np.allclose(A_SYM @ [1, 1], [3, 3]) and np.allclose(A_SYM @ [1, -1], [1, -1])
assert np.allclose(np.linalg.eigvals(A_SHR), [1, 1]) and np.linalg.matrix_rank(A_SHR - np.eye(2)) == 1
ev = np.linalg.eigvals(A_ROT)
assert np.allclose(sorted(ev.imag), [-s60, s60]) and np.allclose(ev.real, 0.5)
PZ = np.array([[4.0, 1.0], [2.0, 3.0]])
assert np.allclose(PZ @ [1, 1], [5, 5]) and np.allclose(PZ @ [1, -2], [2, -4])
PL = Plane2D(C=(0, 1.3, 0), U=1.1, R=4.4)
P = PL.P


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def turn_deg(M, v):
    u = M @ v
    a = np.degrees(np.arctan2(v[0] * u[1] - v[1] * u[0], v @ u))
    return a


def is_eig(M, v, tol=1e-6):
    u = M @ v
    return abs(v[0] * u[1] - v[1] * u[0]) < tol


class EigenDirections(Scene):
    def construct(self):
        Bt = Beats(self, "eigen-directions")
        self.add(background())
        ttl = title("Hướng nào không bị xoay?", 50)
        ST = {"A": A_SYM}
        s = ValueTracker(0.0)
        HL = ValueTracker(0.0)
        RO = ValueTracker(1.0)

        def M():
            return (1 - s.get_value()) * np.eye(2) + s.get_value() * ST["A"]

        def axes():
            return VGroup(Line(P(-3.9, 0), P(3.9, 0), color=TXT, stroke_width=1.5, stroke_opacity=0.3),
                          Line(P(0, -3.6), P(0, 3.6), color=TXT, stroke_width=1.5, stroke_opacity=0.3),
                          Circle(radius=PL.U, color=TXT, stroke_width=1.2, stroke_opacity=0.25).move_to(P(0, 0)))
        ax = axes()

        def ring():
            g = VGroup()
            Mc = M()
            h = HL.get_value()
            for i, a in enumerate(ANG):
                v = np.array([np.cos(a), np.sin(a)])
                eig = is_eig(ST["A"], v)
                col = spectral_n(i, N)
                op = 1.0 if (eig or h < 1e-3) else 1.0 - 0.75 * h
                wd = 5 + (4 * h if eig else 0)
                g.add(arrow(P(0, 0), P(Mc @ v), MINT if (eig and h > 0.5) else col, wd, 0.16).set_opacity(op * RO.get_value()))
            return g
        rg = always_redraw(ring)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("24 vectơ đơn vị, mỗi màu một hướng")
        self.play(FadeIn(ttl), FadeIn(cap), FadeIn(ax), run_time=1.0)
        self.play(FadeIn(rg), run_time=1.2)
        self.wait(1.5)
        r0 = readout("A = [2 1; 1 2]", -2.6, 32, ACC)
        self.play(ReplacementTransform(cap, cap := caption("Áp A lên tất cả cùng lúc: hầu hết đều bị xoay")),
                  FadeIn(r0), run_time=0.6)
        self.play(s.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(2.5)

        # ----- dò từng hướng -----
        Bt.mark("hunt")
        self.play(ReplacementTransform(cap, cap := caption("Dò từng hướng: v và A v có cùng đường thẳng không?")),
                  s.animate.set_value(0.0), run_time=1.2)
        self.play(RO.animate.set_value(0.18), run_time=0.6)
        th = ValueTracker(0.0)
        vv = lambda: np.array([np.cos(th.get_value()), np.sin(th.get_value())])  # noqa: E731
        line = always_redraw(lambda: Line(P(-4.0 * vv()), P(4.0 * vv()), color=TXT, stroke_width=1.5,
                                          stroke_opacity=0.35))
        va = always_redraw(lambda: arrow(P(0, 0), P(vv()), ACC, 7))
        wa = always_redraw(lambda: arrow(P(0, 0), P(A_SYM @ vv()), ROSE, 7))
        lab = live_text(lambda: f"góc giữa v và A v: {nf(abs(turn_deg(A_SYM, vv())), 0)}°", -3.3, 28, ROSE)
        self.add(line, va, wa, lab)
        marks = VGroup()
        for stop in (np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4):
            self.play(th.animate.set_value(stop), run_time=3.2, rate_func=smooth)
            marks.add(DashedLine(P(-3.9 * vv()), P(3.9 * vv()), color=MINT, stroke_width=2.5))
            self.play(flash(P(A_SYM @ vv()), MINT), FadeIn(marks[-1]), run_time=0.7)
        self.play(th.animate.set_value(2 * np.pi), run_time=1.6, rate_func=smooth)
        self.play(FadeOut(VGroup(line, va, wa, lab)), run_time=0.5)

        # ----- đa thức đặc trưng -----
        Bt.mark("charpoly")
        self.play(ReplacementTransform(cap, cap := caption("Tìm bằng phương trình: khi nào A v − λ v = 0 với v ≠ 0?")),
                  run_time=0.6)
        c1 = readout("(A − λ I) v = 0  ⇒  det(A − λ I) = 0", -3.3, 30, TXT)
        c2 = readout("det [2 − λ, 1; 1, 2 − λ] = (2 − λ)² − 1 = λ² − 4λ + 3", -3.9, 28, TXT)
        c3 = readout("= (λ − 3)(λ − 1) = 0   ⇒   λ = 3  hoặc  λ = 1", -4.5, 28, MINT)
        assert np.allclose(np.sort(np.roots([1, -4, 3])), [1, 3])
        self.play(FadeIn(c1), run_time=0.6)
        self.wait(3.0)
        self.play(FadeIn(c2), run_time=0.6)
        self.wait(3.0)
        self.play(FadeIn(c3), run_time=0.6)
        self.wait(4.0)
        self.play(FadeOut(VGroup(c1, c2, c3)), run_time=0.6)

        # ----- hai hướng riêng -----
        Bt.mark("found")
        self.play(ReplacementTransform(cap, cap := caption("Hai đường không bị xoay: hướng riêng của A")),
                  RO.animate.set_value(1.0), run_time=0.6)
        self.play(HL.animate.set_value(1.0), run_time=1.0)
        self.play(s.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        r1 = readout("A (1; 1) = (3; 3) = 3·(1; 1)      trị riêng 3", -3.3, 28, MINT)
        r2 = readout("A (1; −1) = (1; −1) = 1·(1; −1)   trị riêng 1", -3.9, 28, MINT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(5.0)

        # ----- trượt -----
        Bt.mark("shear")
        self.play(FadeOut(VGroup(r1, r2, marks)), s.animate.set_value(0.0), HL.animate.set_value(0.0),
                  ReplacementTransform(cap, cap := caption("Phép trượt: chỉ còn một hướng riêng")), run_time=1.2)
        ST["A"] = A_SHR
        self.play(ReplacementTransform(r0, r0 := readout("A = [1 1; 0 1]", -2.6, 32, ACC)), run_time=0.6)
        self.play(s.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(1.0)
        m2 = DashedLine(P(-3.9, 0), P(3.9, 0), color=MINT, stroke_width=2.5)
        self.play(HL.animate.set_value(1.0), FadeIn(m2), run_time=1.0)
        r3 = readout("A (1; 0) = (1; 0): trị riêng 1, kép, nhưng chỉ một hướng", -3.3, 28, MINT)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(6.0)

        # ----- quay -----
        Bt.mark("rotation")
        self.play(FadeOut(VGroup(r3, m2)), s.animate.set_value(0.0), HL.animate.set_value(0.0),
                  ReplacementTransform(cap, cap := caption("Phép quay 60°: hướng nào cũng bị xoay")), run_time=1.2)
        ST["A"] = A_ROT
        self.play(ReplacementTransform(r0, r0 := readout("A = quay 60°", -2.6, 32, ACC)), run_time=0.6)
        self.play(s.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        r4 = readout("không có hướng riêng thực", -3.3, 28, ROSE)
        r5 = readout("trị riêng phức: 0,5 ± 0,87 i  (= cos 60° ± i sin 60°)", -3.9, 26, WARN)
        self.play(FadeIn(r4), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(r5), run_time=0.6)
        self.wait(6.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("A v = λ v:  v không bị xoay, chỉ giãn λ lần", font=FONT, font_size=32, color=TXT)
        f2 = Text("det(A − λ I) = 0", font=FONT, font_size=36, color=MINT)
        f3 = Text("đối xứng: hai hướng vuông góc · trượt: một · quay: không", font=FONT, font_size=28, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.6, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(VGroup(r4, r5, r0)),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(7.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        self.play(s.animate.set_value(0.0), run_time=1.0)
        q = fit(Text("A = [4 1; 2 3].\nHai hướng nào không bị xoay? Trị riêng bằng bao nhiêu?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.4, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(14.0)
        Bt.save()
