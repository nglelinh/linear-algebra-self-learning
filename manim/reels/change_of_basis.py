"""Reel change-of-basis (Chương 05): một điểm, hai bộ toạ độ.
x = (3; 3); cơ sở B: b₁ = (2; 1), b₂ = (−1; 1); [x]_B = (2; 1). Render:
manim -qh --fps 30 --disable_caching change_of_basis.py ChangeOfBasis"""
from la_theme import *

PL = Plane2D(C=(0, 2.0, 0), U=0.75, R=4.6)
P = PL.P
X = np.array([3.0, 3.0])
B = np.array([[2.0, -1.0], [1.0, 1.0]])
Bi = np.array([[1.0, 1.0], [-1.0, 2.0]]) / 3.0
assert np.allclose(B @ Bi, np.eye(2)) and np.allclose(Bi @ X, [2, 1])
B2 = np.array([[1.0, 1.0], [1.0, -1.0]])
assert np.allclose(np.linalg.solve(B2, [4, 2]), [3, 1])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def smooth_rf(x):
    return smooth(x)


class ChangeOfBasis(Scene):
    def construct(self):
        Bt = Beats(self, "change-of-basis")
        self.add(background())
        ttl = title("Một điểm, hai bộ toạ độ", 50)
        g0 = PL.static_grid(opacity=0.3)
        st = {"b1": np.array([1.0, 0.0]), "b2": np.array([0.0, 1.0])}
        star = Star(n=5, outer_radius=0.2, inner_radius=0.09, color=ROSE, fill_opacity=1).move_to(P(X))
        xl = Text("x", font=FONT, font_size=30, color=ROSE).next_to(star, UR, 0.06)

        def run(f, T, *anims, rf=None):
            s = ValueTracker(0.0)
            s.add_updater(lambda m: f(m.get_value()))
            self.add(s)
            self.play(s.animate.set_value(1.0), *anims, run_time=T, rate_func=rf or smooth_rf)
            s.clear_updaters()
            self.remove(s)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Điểm x nằm yên. Toạ độ của nó là gì?")
        self.play(FadeIn(g0), FadeIn(ttl), FadeIn(cap), FadeIn(star, scale=0.5), FadeIn(xl), run_time=1.2)
        self.play(flash(P(X), ROSE), run_time=1.0)
        self.wait(3.0)

        # ----- toạ độ chuẩn -----
        Bt.mark("std")
        self.play(ReplacementTransform(cap, cap := caption("Theo e₁, e₂: đi 3 bước ngang, 3 bước dọc")), run_time=0.6)
        e1 = arrow(P(0, 0), P(1, 0), ACC)
        e2 = arrow(P(0, 0), P(0, 1), SOFT)
        self.play(GrowArrow(e1), GrowArrow(e2), run_time=0.8)
        walk = lambda u, a, b, c1, c2: (u * 2 * c1 * a if u < 0.5 else c1 * a + (u - 0.5) * 2 * c2 * b)  # noqa: E731
        pen = Pen(lambda x: P(walk(min(x / 8.0, 1), np.array([1.0, 0]), np.array([0, 1.0]), 3, 3)), color=MINT,
                  trail=0.6, lit_width=3.0, lit_opacity=0.8)
        self.add(*pen.mobs())
        self.play(pen.s.animate.set_value(8.0), run_time=8.0, rate_func=linear)
        r1 = readout("theo e₁, e₂:  x = (3; 3)", READ_Y, 34, TXT)
        self.play(FadeIn(r1), flash(P(X), MINT), run_time=0.8)
        self.wait(2.0)
        for m in pen.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(*pen.mobs())), run_time=0.5)

        # ----- lưới mới -----
        Bt.mark("new_basis")
        sg = SkewGrid(PL, lambda: (st["b1"], st["b2"]), K=7, opacity=0.7)
        a1 = always_redraw(lambda: arrow(P(0, 0), P(st["b1"]), ACC))
        a2 = always_redraw(lambda: arrow(P(0, 0), P(st["b2"]), SOFT))
        l1 = always_redraw(lambda: Text("b₁", font=FONT, font_size=28, color=ACC).move_to(
            P(st["b1"] * 1.18) + 0.25 * normalize(np.r_[st["b1"], 0] + 1e-9 * RIGHT) + 0.18 * DOWN))
        l2 = always_redraw(lambda: Text("b₂", font=FONT, font_size=28, color=SOFT).move_to(
            P(st["b2"] * 1.18) + 0.2 * LEFT + 0.12 * UP))
        self.play(ReplacementTransform(cap, cap := caption("Lưới mới dựng từ b₁, b₂. Điểm x đứng yên")),
                  FadeOut(e1), FadeOut(e2), FadeIn(sg), FadeIn(a1), FadeIn(a2), FadeIn(l1), FadeIn(l2),
                  g0.animate.set_opacity(0.12), run_time=0.8)
        b10, b20 = st["b1"].copy(), st["b2"].copy()
        run(lambda u: st.update(b1=b10 + (B[:, 0] - b10) * u, b2=b20 + (B[:, 1] - b20) * u), 5.0)
        self.play(flash(P(X), ROSE), run_time=0.8)
        self.wait(1.2)

        # ----- đi theo b₁, b₂ -----
        Bt.mark("walk_B")
        self.play(ReplacementTransform(cap, cap := caption("Theo b₁, b₂: đi 2 bước b₁, rồi 1 bước b₂")), run_time=0.6)
        pen2 = Pen(lambda x: P(walk(min(x / 8.0, 1), B[:, 0], B[:, 1], 2, 1)), color=MINT, trail=0.6,
                   lit_width=3.0, lit_opacity=0.8)
        self.add(*pen2.mobs())
        self.play(pen2.s.animate.set_value(8.0), run_time=8.0, rate_func=linear)
        r2 = readout("theo b₁, b₂:  [x]_B = (2; 1)", READ2_Y, 34, MINT)
        self.play(FadeIn(r2), flash(P(X), MINT), run_time=0.8)
        self.wait(2.5)
        for m in pen2.mobs():
            m.clear_updaters()
        self.play(FadeOut(VGroup(*pen2.mobs())), run_time=0.5)

        # ----- kéo vectơ cơ sở -----
        Bt.mark("drag")
        coords = lambda: np.linalg.solve(np.column_stack([st["b1"], st["b2"]]), X)  # noqa: E731
        p1 = always_redraw(lambda: DashedLine(P(0, 0), P(coords()[0] * st["b1"]), color=ACC, stroke_width=4.5,
                                              dash_length=0.1))
        p2 = always_redraw(lambda: DashedLine(P(coords()[0] * st["b1"]), P(X), color=SOFT, stroke_width=4.5,
                                              dash_length=0.1))
        lv = live_text(lambda: f"[x]_B = ({nf(coords()[0], 2)}; {nf(coords()[1], 2)})", READ2_Y, 34, MINT)
        self.play(ReplacementTransform(cap, cap := caption("Kéo b₂: điểm đứng yên, chỉ toạ độ thay đổi")),
                  FadeOut(r2), FadeIn(lv), Create(p1), Create(p2), run_time=0.8)
        ang = ValueTracker(np.degrees(np.arctan2(1, -1)))
        ln = ValueTracker(np.sqrt(2))
        drv = Mobject()
        drv.add_updater(lambda m: st.__setitem__("b2", ln.get_value() * np.array(
            [np.cos(np.radians(ang.get_value())), np.sin(np.radians(ang.get_value()))])))
        self.add(ang, ln, drv)
        self.play(ang.animate.set_value(100), run_time=5.0, rate_func=smooth_rf)
        self.play(ang.animate.set_value(165), ln.animate.set_value(1.0), run_time=6.0, rate_func=smooth_rf)
        self.play(ang.animate.set_value(135), ln.animate.set_value(np.sqrt(2)), run_time=4.0, rate_func=smooth_rf)
        drv.clear_updaters()
        self.remove(ang, ln, drv)
        st["b2"] = B[:, 1].copy()
        self.play(ReplacementTransform(cap, cap := caption("Kéo b₁ cũng vậy")), run_time=0.5)
        a1g = ValueTracker(np.degrees(np.arctan2(1, 2)))
        drv1 = Mobject()
        drv1.add_updater(lambda m: st.__setitem__("b1", np.sqrt(5) * np.array(
            [np.cos(np.radians(a1g.get_value())), np.sin(np.radians(a1g.get_value()))])))
        self.add(a1g, drv1)
        self.play(a1g.animate.set_value(10), run_time=5.0, rate_func=smooth_rf)
        self.play(a1g.animate.set_value(60), run_time=5.5, rate_func=smooth_rf)
        self.play(a1g.animate.set_value(np.degrees(np.arctan2(1, 2))), run_time=3.5, rate_func=smooth_rf)
        drv1.clear_updaters()
        self.remove(a1g, drv1)
        st["b1"] = B[:, 0].copy()
        lv.clear_updaters()
        self.wait(2.5)

        # ----- ma trận đổi cơ sở -----
        Bt.mark("matrix")
        self.play(ReplacementTransform(cap, cap := caption("Ghép b₁, b₂ thành cột của ma trận B")),
                  FadeOut(lv), run_time=0.6)
        r3 = readout("B = [b₁ b₂] = [2 −1; 1 1]", READ_Y, 32, TXT)
        self.play(ReplacementTransform(r1, r3), run_time=0.6)
        c1a = arrow(P(0, 0), P(2 * B[:, 0]), ACC, width=6)
        c2a = arrow(P(2 * B[:, 0]), P(X), SOFT, width=6)
        self.play(GrowArrow(c1a), run_time=1.2)
        self.play(GrowArrow(c2a), run_time=1.0)
        r4 = readout("B · (2; 1) = 2·(2; 1) + 1·(−1; 1) = (3; 3)", READ2_Y, 30, MINT)
        self.play(FadeIn(r4), flash(P(X), MINT), run_time=0.8)
        self.wait(3.0)

        # ----- chiều ngược -----
        Bt.mark("inverse")
        self.play(ReplacementTransform(cap, cap := caption("Chiều ngược: [x]_B = B⁻¹ x")), FadeOut(c1a), FadeOut(c2a),
                  run_time=0.6)
        r5 = readout("B⁻¹ = ⅓ [1 1; −1 2]", READ_Y, 32, TXT)
        r6 = readout("⅓ · (3 + 3; −3 + 6) = (2; 1)", READ2_Y, 32, MINT)
        self.play(ReplacementTransform(r3, r5), ReplacementTransform(r4, r6), run_time=0.8)
        pen3 = Pen(lambda x: P(walk(min(x / 5.0, 1), B[:, 0], B[:, 1], 2, 1)), color=MINT, trail=0.5,
                   lit_width=2.6, lit_opacity=0.7)
        self.add(*pen3.mobs())
        self.play(pen3.s.animate.set_value(5.0), run_time=5.0, rate_func=linear)
        self.wait(2.0)
        for m in pen3.mobs():
            m.clear_updaters()
        p1.clear_updaters()
        p2.clear_updaters()

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("x = B [x]_B", font=FONT, font_size=40, color=TXT)
        f2 = Text("[x]_B = B⁻¹ x", font=FONT, font_size=40, color=MINT)
        f3 = Text("cột của B = các vectơ cơ sở mới", font=FONT, font_size=32, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.5), 7.0).move_to([0, 2.0, 0])
        box = SurroundingRectangle(card, buff=0.45, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.94)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeIn(box),
                  FadeOut(VGroup(*pen3.mobs(), p1, p2, r5, r6)), run_time=0.8)
        self.play(LaggedStart(FadeIn(f1), FadeIn(f2), FadeIn(f3), lag_ratio=0.6), run_time=2.4)
        self.wait(6.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- đổi toạ độ cho nhiều điểm -----
        Bt.mark("multi")
        self.play(ReplacementTransform(cap, cap := caption("Thêm ba điểm: mỗi điểm một cặp toạ độ theo B")),
                  FadeOut(VGroup(box, card)), run_time=0.8)
        extra = [(np.array([1.0, 2.0]), ACC), (np.array([0.0, 3.0]), MINT), (np.array([-3.0, 0.0]), SOFT)]
        items = VGroup()
        for k, (pt, col) in enumerate(extra):
            cB = Bi @ pt
            dt_ = Dot(P(pt), radius=0.09, color=col)
            pa = DashedLine(P(0, 0), P(cB[0] * B[:, 0]), color=ACC, stroke_width=3.5, dash_length=0.08)
            pb = DashedLine(P(cB[0] * B[:, 0]), P(pt), color=SOFT, stroke_width=3.5, dash_length=0.08)
            lab = Text(f"({nf(pt[0])}; {nf(pt[1])}) → [·]_B = ({nf(cB[0])}; {nf(cB[1])})", font=FONT, font_size=25,
                       color=col).move_to([0, READ2_Y - 0.6 * k, 0])
            self.play(FadeIn(dt_, scale=0.5), Create(pa), run_time=0.8)
            self.play(Create(pb), FadeIn(lab), run_time=0.8)
            self.wait(1.6)
            self.play(FadeOut(pa), FadeOut(pb), run_time=0.3)
            items.add(dt_, lab)
        r_m = readout("mỗi lần chỉ là một phép nhân B⁻¹ = ⅓ [1 1; −1 2]", READ_Y, 27, TXT)
        self.play(FadeIn(r_m), run_time=0.4)
        self.wait(2.5)
        self.play(FadeOut(items), FadeOut(r_m), run_time=0.5)

        # ----- một phép biến đổi nhìn trong cơ sở B -----
        Bt.mark("transform")
        AM = np.array([[1.0, 2.0], [1.0, 0.0]])
        DM = np.diag([2.0, -1.0])
        assert np.allclose(B @ DM @ Bi, AM)
        self.play(ReplacementTransform(cap, cap := caption("Phép biến đổi A = [1 2; 1 0]: rối trong toạ độ chuẩn")),
                  FadeOut(star), FadeOut(xl), run_time=0.6)
        yv = np.array([1.0, 1.0])
        yB = Bi @ yv
        tr = ValueTracker(0.0)
        ydot = always_redraw(lambda: Dot(P(B @ (np.diag([1 + tr.get_value(), 1 - 2 * tr.get_value()]) @ yB)),
                                         radius=0.1, color=ROSE))
        self.play(FadeIn(ydot, scale=0.5), run_time=0.5)
        rt1 = readout("A e₁ = (1; 1),  A e₂ = (2; 0):  ảnh của lưới chuẩn xiên lệch", READ_Y, 25, TXT)
        self.play(FadeIn(rt1), run_time=0.4)
        self.wait(2.5)
        rt2 = readout("nhưng A b₁ = (4; 2) = 2·b₁,   A b₂ = (1; −1) = −1·b₂", READ2_Y, 26, MINT)
        self.play(FadeIn(rt2), run_time=0.4)
        b10, b20 = B[:, 0].copy(), B[:, 1].copy()
        drvT = Mobject()
        drvT.add_updater(lambda m: st.update(b1=b10 * (1 + tr.get_value()), b2=b20 * (1 - 2 * tr.get_value())))
        self.add(drvT)
        self.play(tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth_rf)
        rt3 = readout("trong cơ sở B, A chỉ là D = B⁻¹AB = [2 0; 0 −1]: giãn ×2 theo b₁, lật b₂", READ2_Y - 0.6, 23, ACC)
        self.play(FadeIn(rt3), run_time=0.4)
        self.wait(3.0)
        self.play(tr.animate.set_value(0.0), run_time=3.0, rate_func=smooth_rf)
        drvT.clear_updaters()
        self.remove(drvT)
        st["b1"], st["b2"] = b10.copy(), b20.copy()
        self.play(FadeOut(VGroup(rt1, rt2, rt3)), run_time=0.4)

        # ----- ba bước: đổi sang B, nhân D, đổi lại -----
        Bt.mark("similar")
        self.play(ReplacementTransform(cap, cap := caption("A = B D B⁻¹: đổi sang B, làm việc dễ, đổi lại")), run_time=0.6)
        steps = [("y = (1; 1)  →  [y]_B = B⁻¹y = (⅔; ⅓)", TXT),
                 ("nhân D:  (2·⅔; −1·⅓) = (4/3; −1/3)", ACC),
                 ("đổi lại:  B·(4/3; −1/3) = (8/3 + 1/3; 4/3 − 1/3) = (3; 1)", MINT),
                 ("kiểm tra trực tiếp:  A(1; 1) = (1 + 2; 1 + 0) = (3; 1)  ✓", SOFT)]
        assert np.allclose(AM @ yv, [3, 1])
        objs = []
        for k, (t_, c_) in enumerate(steps):
            o = readout(t_, READ_Y - 0.62 * k, 25, c_)
            objs.append(o)
            anims = [FadeIn(o, shift=DOWN * 0.15)]
            if k == 2:
                anims.append(tr.animate.set_value(1.0))
                drvT.add_updater(lambda m: st.update(b1=b10 * (1 + tr.get_value()), b2=b20 * (1 - 2 * tr.get_value())))
                self.add(drvT)
            self.play(*anims, run_time=0.5 if k != 2 else 2.0)
            self.wait(2.2)
        r_s = readout("Aⁿ = B Dⁿ B⁻¹: luỹ thừa của A tính trong một cái chớp mắt", READ_Y - 0.62 * 4, 24, ROSE)
        self.play(FadeIn(r_s), run_time=0.4)
        self.wait(2.5)
        self.play(tr.animate.set_value(0.0), FadeOut(VGroup(*objs, r_s)), FadeOut(ydot), run_time=1.5)
        drvT.clear_updaters()
        self.remove(drvT)
        st["b1"], st["b2"] = b10.copy(), b20.copy()

        # ----- cơ sở trực chuẩn -----
        Bt.mark("ortho")
        self.play(ReplacementTransform(cap, cap := caption("Cơ sở trực chuẩn: toạ độ chỉ là tích vô hướng")),
                  FadeIn(star), FadeIn(xl), run_time=0.6)
        oth = ValueTracker(np.radians(30))
        run(lambda u: st.update(b1=b10 + (np.array([np.cos(PI / 6), np.sin(PI / 6)]) - b10) * u,
                                b2=b20 + (np.array([-np.sin(PI / 6), np.cos(PI / 6)]) - b20) * u), 3.0)
        drvO = Mobject()
        drvO.add_updater(lambda m: st.update(b1=np.array([np.cos(oth.get_value()), np.sin(oth.get_value())]),
                                             b2=np.array([-np.sin(oth.get_value()), np.cos(oth.get_value())])))
        self.add(drvO)

        def feet():
            q1_, q2_ = st["b1"], st["b2"]
            return VGroup(DashedLine(P(X), P((X @ q1_) * q1_), color=ACC, stroke_width=3, dash_length=0.08),
                          DashedLine(P(X), P((X @ q2_) * q2_), color=SOFT, stroke_width=3, dash_length=0.08),
                          Dot(P((X @ q1_) * q1_), radius=0.07, color=ACC), Dot(P((X @ q2_) * q2_), radius=0.07, color=SOFT))
        ft = always_redraw(feet)
        lo = live_text(lambda: f"θ = {int(round(np.degrees(oth.get_value())))}°:  [x]_Q = (q₁·x; q₂·x) = ({nf(X @ st['b1'])}; {nf(X @ st['b2'])})",
                       READ_Y, 25, TXT)
        self.play(FadeIn(ft), FadeIn(lo), run_time=0.6)
        self.wait(2.0)
        self.play(oth.animate.set_value(np.radians(75)), run_time=5.0, rate_func=smooth_rf)
        r_o = readout("Q⁻¹ = Qᵀ: không cần giải hệ, chỉ cần chiếu vuông góc", READ2_Y, 26, MINT)
        self.play(FadeIn(r_o), run_time=0.4)
        self.wait(2.5)
        r_o2 = readout("θ = 45°: q₁ chỉ thẳng vào x, toạ độ (3√2; 0) ≈ (4,24; 0)", READ2_Y - 0.6, 24, ACC)
        self.play(oth.animate.set_value(np.radians(45)), FadeIn(r_o2), run_time=2.0, rate_func=smooth_rf)
        self.wait(2.5)
        drvO.clear_updaters()
        self.remove(drvO)
        ft.clear_updaters()
        lo.clear_updaters()
        self.play(FadeOut(VGroup(ft, lo, r_o, r_o2)), run_time=0.4)
        q10, q20 = st["b1"].copy(), st["b2"].copy()
        run(lambda u: st.update(b1=q10 + (b10 - q10) * u, b2=q20 + (b20 - q20) * u), 2.0)

        # ----- cơ sở gần suy biến -----
        Bt.mark("degenerate")
        self.play(ReplacementTransform(cap, cap := caption("Khi b₂ gần song song với b₁: toạ độ phình to")), run_time=0.6)
        dg = ValueTracker(135.0)
        drvD = Mobject()
        drvD.add_updater(lambda m: st.__setitem__("b2", np.sqrt(2) * np.array(
            [np.cos(np.radians(dg.get_value())), np.sin(np.radians(dg.get_value()))])))
        self.add(drvD)
        p1d = always_redraw(lambda: DashedLine(P(0, 0), P(coords()[0] * st["b1"]), color=ACC, stroke_width=4.5,
                                               dash_length=0.1))
        p2d = always_redraw(lambda: DashedLine(P(coords()[0] * st["b1"]), P(X), color=SOFT, stroke_width=4.5,
                                               dash_length=0.1))
        ld = live_text(lambda: f"det B = {nf(np.linalg.det(np.column_stack([st['b1'], st['b2']])))}:   [x]_B = ({nf(coords()[0])}; {nf(coords()[1])})",
                       READ_Y, 27, TXT)
        self.play(FadeIn(p1d), FadeIn(p2d), FadeIn(ld), run_time=0.6)
        self.play(dg.animate.set_value(40.0), run_time=7.0, rate_func=smooth_rf)
        r_d = readout("det B → 0: lưới bẹp lại; song song hẳn thì không còn là cơ sở", READ2_Y, 25, ROSE)
        self.play(FadeIn(r_d), run_time=0.4)
        self.wait(2.5)
        self.play(dg.animate.set_value(135.0), run_time=3.0, rate_func=smooth_rf)
        drvD.clear_updaters()
        self.remove(drvD)
        st["b2"] = B[:, 1].copy()
        for m in (p1d, p2d, ld):
            m.clear_updaters()
        self.play(FadeOut(VGroup(p1d, p2d, ld, r_d)), run_time=0.5)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Cơ sở b₁ = (1; 1), b₂ = (1; −1).\nĐiểm (4; 2) có toạ độ bao nhiêu theo b₁, b₂?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -2.6, 0])
        star2 = Star(n=5, outer_radius=0.2, inner_radius=0.09, color=ACC, fill_opacity=1).move_to(P(4, 2))
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), FadeOut(star), FadeOut(xl), FadeIn(star2, scale=0.5), run_time=0.8)
        b10, b20 = st["b1"].copy(), st["b2"].copy()
        run(lambda u: st.update(b1=b10 + (B2[:, 0] - b10) * u, b2=b20 + (B2[:, 1] - b20) * u), 5.0)
        self.play(flash(P(4, 2), ACC), run_time=0.8)
        self.wait(9.0)
        Bt.save()
