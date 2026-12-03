"""Reel basis-images-columns (Chương 06): ảnh của cơ sở cho ta các cột.
Kéo e₁', e₂' (ảnh của e₁, e₂): lưới theo sau, cột của ma trận chính là hai vectơ đó; rồi lần lượt quay,
phản xạ, trượt, chiếu. Render: manim -qh --fps 30 --disable_caching basis_images_columns.py BasisImagesColumns"""
from la_theme import *

PL = Plane2D(C=(0, 2.2, 0), U=0.8, R=4.5)
P = PL.P
I2 = np.eye(2)
c30, s30 = np.cos(np.pi / 6), np.sin(np.pi / 6)
ROT = np.array([[c30, -s30], [s30, c30]])
REF = np.array([[0.0, 1.0], [1.0, 0.0]])
SHR = np.array([[1.0, 1.0], [0.0, 1.0]])
PRJ = np.array([[1.0, 0.0], [0.0, 0.0]])
PRJE = np.array([[1.0, 0.0], [0.0, 0.003]])  # gần PRJ, tránh đoạn thẳng độ dài 0 trong MovingGrid
assert np.allclose(ROT @ ROT.T, I2) and np.allclose(REF @ REF, I2) and np.allclose(PRJ @ PRJ, PRJ)
FLAG = np.array([(0.4, 0.2), (0.65, 0.2), (0.65, 0.8), (1.05, 0.8), (1.05, 1.02), (0.65, 1.02),
                 (0.65, 1.38), (1.25, 1.38), (1.25, 1.6), (0.4, 1.6)])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def smooth_rf(x):
    return smooth(x)


class BasisImagesColumns(Scene):
    def construct(self):
        Bt = Beats(self, "basis-images-columns")
        self.add(background())
        ttl = title("Ảnh của cơ sở cho ta các cột", 46)
        g0 = PL.static_grid(opacity=0.14)
        st = {"M": I2.copy()}
        grid = MovingGrid(PL, lambda: st["M"], E=2.0, n=8, opacity=0.7)
        flag = Polygon(*[P(p) for p in FLAG], color=ROSE, fill_color=ROSE, fill_opacity=0.5, stroke_width=3)
        flag.add_updater(lambda m: m.set_points_as_corners([P(st["M"] @ p) for p in list(FLAG) + [FLAG[0]]]))
        e1 = always_redraw(lambda: arrow(P(0, 0), P(st["M"][:, 0]), ACC))
        e2 = always_redraw(lambda: arrow(P(0, 0), P(st["M"][:, 1]), SOFT))
        h1 = always_redraw(lambda: glow_dot(P(st["M"][:, 0]), ACC))
        h2 = always_redraw(lambda: glow_dot(P(st["M"][:, 1]), SOFT))

        def mtxt():
            M = st["M"]
            return (f"M = [ {nf(M[0, 0])}  {nf(M[0, 1])} ; {nf(M[1, 0])}  {nf(M[1, 1])} ]")
        lm = live_text(mtxt, READ_Y, 32, TXT)
        lc = live_text(lambda: f"cột 1 = e₁' = ({nf(st['M'][0, 0])}; {nf(st['M'][1, 0])})     "
                               f"cột 2 = e₂' = ({nf(st['M'][0, 1])}; {nf(st['M'][1, 1])})", READ2_Y, 26, MINT)

        def run(M_of_s, T, *anims, rf=None):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: st.__setitem__("M", M_of_s(m.get_value())))
            self.add(s)
            self.play(s.animate.set_value(1.0), *anims, run_time=T, rate_func=rf or smooth_rf)
            s.clear_updaters()
            self.remove(s)
        lerp = lambda X, Y: (lambda s: X + (Y - X) * s)  # noqa: E731

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Biết e₁, e₂ đi đâu là biết cả phép biến đổi")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(grid), FadeIn(flag), FadeIn(e1), FadeIn(e2),
                  FadeIn(h1), FadeIn(h2), FadeIn(lm), FadeIn(lc), run_time=1.2)
        self.wait(3.0)

        # ----- kéo e1' -----
        Bt.mark("drag1")
        self.play(ReplacementTransform(cap, cap := caption("Kéo e₁' đi: cột 1 của ma trận đổi theo")), run_time=0.6)
        path1 = lambda u: np.array([1 + 0.6 * np.sin(2 * np.pi * u), 0.8 * np.sin(np.pi * u)])  # noqa: E731
        pen1 = Pen(lambda x: P(path1(min(x / 9.0, 1))), color=ACC, trail=0.6, lit_width=2.0, lit_opacity=0.5)
        self.add(*pen1.mobs())
        run(lambda s: np.column_stack([path1(s), [0, 1]]), 9.0, pen1.s.animate.set_value(9.0), rf=linear)
        self.wait(0.8)

        # ----- kéo e2' -----
        Bt.mark("drag2")
        self.play(ReplacementTransform(cap, cap := caption("Kéo e₂': cột 2 đổi theo, cả lưới đi cùng")), run_time=0.6)
        E1 = np.array([1.2, 0.4])
        path2 = lambda u: np.array([0.9 * np.sin(np.pi * u) * 0.8 - 0.3 * np.sin(2 * np.pi * u),  # noqa: E731
                                    1 + 0.3 * np.sin(2 * np.pi * u)])
        pen2 = Pen(lambda x: P(path2(min(x / 9.0, 1))), color=SOFT, trail=0.6, lit_width=2.0, lit_opacity=0.5)
        self.add(*pen2.mobs())
        run(lambda s: np.column_stack([np.array([1.0, 0.0]) + (E1 - [1.0, 0.0]) * min(s * 3, 1), path2(s)]), 9.0,
            pen2.s.animate.set_value(9.0), rf=linear)
        Mx = np.column_stack([E1, path2(1.0)])
        st["M"] = Mx
        v = np.array([1.0, 1.0])
        r = readout(f"M·(1; 1) = cột 1 + cột 2 = ({nf((Mx @ v)[0])}; {nf((Mx @ v)[1])})", READ2_Y - 0.6, 26, ACC)
        self.play(FadeIn(r), flash(P(Mx @ v), ACC), run_time=0.8)
        self.wait(2.5)
        for m in [*pen1.mobs(), *pen2.mobs()]:
            m.clear_updaters()
        self.play(FadeOut(VGroup(r, *pen1.mobs(), *pen2.mobs())), run_time=0.5)
        run(lerp(Mx, I2), 2.0)

        def show(name, M, capt, note, T=5.0, hold=4.5, extra=None):
            nonlocal cap
            self.play(ReplacementTransform(cap, cap := caption(capt)), run_time=0.6)
            run(lerp(I2, M), T)
            rr = readout(note, READ2_Y - 0.6, 26, ACC)
            anims = [FadeIn(rr), flash(P(M[:, 0]), ACC), flash(P(M[:, 1]), SOFT)]
            self.play(*anims, run_time=0.8)
            if extra:
                extra()
            self.wait(hold)
            self.play(FadeOut(rr), run_time=0.4)
            run(lerp(M, I2), 2.0)

        Bt.mark("rotate")
        show("quay", ROT, "Quay 30°: e₁ → (cos 30°; sin 30°)", "cột = (0,87; 0,5) và (−0,5; 0,87)")
        Bt.mark("reflect")
        show("phản xạ", REF, "Phản xạ qua đường y = x: e₁ và e₂ đổi chỗ", "cột = (0; 1) và (1; 0): lá cờ bị lật")
        Bt.mark("shear")
        show("trượt", SHR, "Trượt ngang: e₁ đứng yên, e₂ → (1; 1)", "cột = (1; 0) và (1; 1)")

        # ----- chiếu -----
        Bt.mark("project")
        self.play(ReplacementTransform(cap, cap := caption("Chiếu lên trục x: e₂ → (0; 0)")), run_time=0.6)
        ker = Line(P(0, -2.6), P(0, 2.6), color=WARN, stroke_width=5)
        img = Line(P(-2.6, 0), P(2.6, 0), color=MINT, stroke_width=5)
        kd = VGroup(*[glow_dot(P(0, y), WARN).scale(0.6) for y in np.linspace(-2, 2, 6)])
        for d, y in zip(kd, np.linspace(-2, 2, 6)):
            d.add_updater(lambda m, y=y: m.move_to(P(st["M"] @ [0, y])))
        self.play(Create(ker), FadeIn(kd), run_time=1.0)
        run(lerp(I2, PRJE), 5.0)
        self.play(Create(img), run_time=0.8)
        r1 = readout("hạt nhân: trục y (đỏ) bị ép về gốc", READ2_Y - 0.6, 26, WARN)
        r2 = readout("ảnh: trục x (xanh)", READ2_Y - 1.2, 26, MINT)
        self.play(FadeIn(r1), run_time=0.6)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(6.0)
        for d in kd:
            d.clear_updaters()
        self.play(FadeOut(VGroup(r1, r2, ker, img, kd)), run_time=0.5)
        run(lerp(PRJE, I2), 2.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        lm.clear_updaters()
        lc.clear_updaters()
        f1 = Text("M = [ T(e₁)  T(e₂) ]", font=FONT, font_size=40, color=TXT)
        f2 = Text("T(x, y) = x·T(e₁) + y·T(e₂)", font=FONT, font_size=34, color=MINT)
        f3 = Text("chiếu: hạt nhân bị ép về 0, ảnh là đường còn lại", font=FONT, font_size=30, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.4).move_to([0, 2.2, 0])
        box = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box), FadeOut(lm), FadeOut(lc),
                  run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(5.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Phép quay 90° rồi chiếu lên trục x.\nViết ma trận của nó chỉ bằng cách\ntheo dõi e₁ và e₂ đi đâu.",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -2.6, 0])
        self.play(FadeOut(VGroup(box, card)), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        for _ in range(2):
            run(lerp(I2, ROT), 2.5)
            run(lerp(ROT, I2), 2.5)
        self.wait(7.0)
        Bt.save()
