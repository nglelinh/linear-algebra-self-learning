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

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Cơ sở b₁ = (1; 1), b₂ = (1; −1).\nĐiểm (4; 2) có toạ độ bao nhiêu theo b₁, b₂?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -2.6, 0])
        star2 = Star(n=5, outer_radius=0.2, inner_radius=0.09, color=ACC, fill_opacity=1).move_to(P(4, 2))
        self.play(FadeOut(VGroup(box, card)), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), FadeOut(star), FadeOut(xl), FadeIn(star2, scale=0.5), run_time=0.8)
        b10, b20 = st["b1"].copy(), st["b2"].copy()
        run(lambda u: st.update(b1=b10 + (B2[:, 0] - b10) * u, b2=b20 + (B2[:, 1] - b20) * u), 5.0)
        self.play(flash(P(4, 2), ACC), run_time=0.8)
        self.wait(9.0)
        Bt.save()
