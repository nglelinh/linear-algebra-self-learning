"""Reel: Đa thức đặc trưng — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 09_02)
A_ex = np.array([[4.0, 1.0], [2.0, 3.0]])
assert np.isclose(np.trace(A_ex), 7.0) and np.isclose(np.linalg.det(A_ex), 10.0)
assert np.allclose(A_ex @ np.array([1.0, 1.0]), 5.0 * np.array([1.0, 1.0]))
assert np.allclose(A_ex @ np.array([1.0, -2.0]), 2.0 * np.array([1.0, -2.0]))

# Coupled springs K = [[2, -1], [-1, 2]] -> eig 1 (1,1) and 3 (1,-1)
K_sp = np.array([[2.0, -1.0], [-1.0, 2.0]])
assert np.allclose(K_sp @ np.array([1.0, 1.0]), 1.0 * np.array([1.0, 1.0]))
assert np.allclose(K_sp @ np.array([1.0, -1.0]), 3.0 * np.array([1.0, -1.0]))

# Quiz: tr(B) = -1, det(B) = -6 -> lambda^2 + lambda - 6 = (lambda+3)(lambda-2)
assert (-3) + 2 == -1 and (-3) * 2 == -6


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.4):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class CharacteristicPolynomial(Scene):
    def construct(self):
        stars = make_starfield(85, seed=902)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · ĐA THỨC ĐẶC TRƯNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đa Thức Đặc Trưng\ndet(A − λI) = 0", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Sweeping λ along p(λ) = λ² - 7λ + 10 -> Roots 2 & 5
        # =====================================================================
        act_chip(self, "1 · Chạm không: det(A − λI) = 0", CYAN, hold=1.4)
        lam_tr = ValueTracker(0.5)
        orig1 = np.array([-2.75, -1.05, 0.0])
        sx1, sy1 = 0.92, 0.28

        def build_poly():
            lv = lam_tr.get_value()
            g = VGroup()
            g.add(Arrow(orig1 + LEFT * 0.4, orig1 + RIGHT * 6.3, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            g.add(Arrow(orig1 + DOWN * 1.4, orig1 + UP * 3.4, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.03))
            ls = np.linspace(0.2, 6.4, 100)
            pts = [orig1 + np.array([x * sx1, (x ** 2 - 7 * x + 10) * sy1, 0.0]) for x in ls]
            g.add(VMobject(color=CYAN, stroke_width=4.6).set_points_as_corners(pts))
            # Mark roots at 2 and 5
            for r in [2.0, 5.0]:
                pr = orig1 + np.array([r * sx1, 0.0, 0.0])
                g.add(Dot(pr, radius=0.12, color=MINT))
                g.add(Text(f"λ={int(r)}", font=SANS, font_size=21, color=MINT).move_to(pr + DOWN * 0.42))
            pv = lv ** 2 - 7 * lv + 10
            pc = orig1 + np.array([lv * sx1, pv * sy1, 0.0])
            hit = abs(pv) < 0.25
            col = MINT if hit else GOLD
            g.add(Dot(pc, radius=0.15, color=col))
            g.add(Text(f"λ = {lv:.2f}  |  det = {pv:.2f}", font=SANS, font_size=24, color=col).move_to([0, 2.55, 0]))
            return g

        stage1 = always_redraw(build_poly)
        f1 = pill("p(λ) = λ² − 7λ + 10 = (λ − 2)(λ − 5) = 0", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(4.5)
        self.play(lam_tr.animate.set_value(2.0), run_time=5.5, rate_func=smooth)
        self.wait(4.5)
        self.play(lam_tr.animate.set_value(5.0), run_time=7.5, rate_func=smooth)
        self.wait(6.0)
        self.play(lam_tr.animate.set_value(6.0), run_time=3.5, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Sweeping v around circle — snapping onto (1,1) & (1,-2)
        # =====================================================================
        act_chip(self, "2 · Dò hướng bất biến Av = λv", MINT, hold=1.4)
        th2 = ValueTracker(0.0)
        orig2 = np.array([0.0, -0.45, 0.0])
        sc2 = 0.56

        def build_sweep():
            th = th2.get_value()
            v = np.array([np.cos(th), np.sin(th)])
            Av = A_ex @ v
            g = VGroup()
            g.add(Circle(radius=2.0 * sc2, color=TEAL, stroke_width=1.6, stroke_opacity=0.45).move_to(orig2))
            # Faint eigenlines
            e1 = np.array([1.0, 1.0]) / np.sqrt(2.0)
            e2 = np.array([1.0, -2.0]) / np.sqrt(5.0)
            g.add(DashedLine(orig2 - 2.6 * np.array([e1[0], e1[1], 0]), orig2 + 2.6 * np.array([e1[0], e1[1], 0]), color=MINT, stroke_width=2.0, stroke_opacity=0.5))
            g.add(DashedLine(orig2 - 2.6 * np.array([e2[0], e2[1], 0]), orig2 + 2.6 * np.array([e2[0], e2[1], 0]), color=GOLD, stroke_width=2.0, stroke_opacity=0.5))

            cross = abs(v[0] * Av[1] - v[1] * Av[0])
            aligned = cross < 0.18
            col = MINT if aligned else PINK
            pv = orig2 + 2.0 * sc2 * np.array([v[0], v[1], 0.0])
            pAv = orig2 + sc2 * np.array([Av[0], Av[1], 0.0])
            g.add(Arrow(orig2, pAv, color=col, stroke_width=5.4, buff=0))
            g.add(Arrow(orig2, pv, color=CYAN, stroke_width=5.4, buff=0))
            g.add(Text("v", font=SANS, font_size=22, color=CYAN).move_to(pv + 0.35 * np.array([v[0], v[1], 0])))
            g.add(Text("Av", font=SANS, font_size=22, color=col).move_to(pAv + 0.38 * np.array([Av[0], Av[1], 0]) / max(0.1, np.linalg.norm(Av))))
            st = "Av ∥ v  (HƯỚNG RIÊNG! ✓)" if aligned else "Av bị xoay lệch khỏi v"
            g.add(Text(st, font=SANS, font_size=23, color=col).move_to([0, 2.55, 0]))
            return g

        stage2 = always_redraw(build_sweep)
        f2 = pill("λ=5: v=(1, 1)   |   λ=2: v=(1, −2)", color=MINT, y=-5.05, size=24)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(3.0)
        # Snap to (1,1) at pi/4
        self.play(th2.animate.set_value(PI / 4), run_time=5.5, rate_func=smooth)
        self.wait(5.0)
        # Snap to (1,-2) at -arctan(2) + 2*pi or pi - arctan(2)
        self.play(th2.animate.set_value(PI - np.arctan(2.0)), run_time=9.5, rate_func=smooth)
        self.wait(6.5)
        self.play(th2.animate.set_value(2 * PI + PI / 4), run_time=4.5, rate_func=smooth)
        self.wait(1.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Trace & Determinant Quick Verification
        # =====================================================================
        act_chip(self, "3 · Mẹo kiểm nhanh: Vết & Định thức", GOLD, hold=1.4)
        c_tr = RoundedRectangle(width=6.8, height=1.65, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, 1.25, 0])
        t_tr1 = Text("Tổng trị riêng = Vết tr(A)", font=SANS, font_size=25, color=CYAN).move_to([0, 1.62, 0])
        t_tr2 = Text("5 + 2 = 7 = 4 + 3  ✓", font=SANS, font_size=24, color=WHITE).move_to([0, 0.88, 0])

        c_dt = RoundedRectangle(width=6.8, height=1.65, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, -1.25, 0])
        t_dt1 = Text("Tích trị riêng = Định thức det(A)", font=SANS, font_size=25, color=MINT).move_to([0, -0.88, 0])
        t_dt2 = Text("5 × 2 = 10 = 4·3 − 1·2  ✓", font=SANS, font_size=24, color=WHITE).move_to([0, -1.62, 0])

        f3 = pill("2×2:  p(λ) = λ² − (tr A)λ + det A", color=GOLD, y=-5.05, size=25)
        self.play(FadeIn(c_tr, shift=UP * 0.15), FadeIn(t_tr1), FadeIn(t_tr2), FadeIn(f3), run_time=1.4)
        self.wait(10.0)
        self.play(FadeIn(c_dt, shift=UP * 0.15), FadeIn(t_dt1), FadeIn(t_dt2), run_time=1.4)
        self.wait(12.0)
        f3b = pill("A khả nghịch  ⇔  λ = 0 không là trị riêng", color=MINT, y=-5.05, size=23)
        self.play(ReplacementTransform(f3, f3b), run_time=1.0)
        self.wait(9.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Application — 2 Coupled Springs Eigenmodes
        # =====================================================================
        act_chip(self, "4 · Ứng dụng: 2 Mode dao động riêng", LAVENDER, hold=1.4)
        t_osc = ValueTracker(0.0)

        def draw_spring(x1, x2, y, col=TEAL):
            xs = np.linspace(x1, x2, 17)
            pts = [[x, y + (0.18 if i % 2 == 1 else -0.18 if i % 2 == 0 and 0 < i < 16 else 0.0), 0.0] for i, x in enumerate(xs)]
            pts[0][1] = y
            pts[-1][1] = y
            return VMobject(color=col, stroke_width=2.4).set_points_as_corners(pts)

        def build_springs():
            t = t_osc.get_value()
            g = VGroup()
            # Mode 1 (top, y=1.1): in-phase v=(1,1), omega = 1
            y1 = 1.15
            dx1 = 0.55 * np.cos(1.0 * t)
            m1a, m1b = -1.2 + dx1, 1.2 + dx1
            g.add(Line([-3.3, y1 - 0.6, 0], [-3.3, y1 + 0.6, 0], color=WHITE, stroke_width=3.5))
            g.add(Line([3.3, y1 - 0.6, 0], [3.3, y1 + 0.6, 0], color=WHITE, stroke_width=3.5))
            g.add(draw_spring(-3.3, m1a - 0.35, y1, CYAN))
            g.add(draw_spring(m1a + 0.35, m1b - 0.35, y1, CYAN))
            g.add(draw_spring(m1b + 0.35, 3.3, y1, CYAN))
            g.add(Square(side_length=0.7, color=CYAN, fill_color=CYAN, fill_opacity=0.45).move_to([m1a, y1, 0]))
            g.add(Square(side_length=0.7, color=CYAN, fill_color=CYAN, fill_opacity=0.45).move_to([m1b, y1, 0]))
            g.add(Text("Mode 1: cùng chiều (1, 1)  |  ω = 1", font=SANS, font_size=21, color=CYAN).move_to([0, y1 + 0.95, 0]))

            # Mode 2 (bottom, y=-1.65): out-of-phase v=(1,-1), omega = sqrt(3)
            y2 = -1.65
            dx2 = 0.55 * np.cos(np.sqrt(3.0) * t)
            m2a, m2b = -1.2 + dx2, 1.2 - dx2
            g.add(Line([-3.3, y2 - 0.6, 0], [-3.3, y2 + 0.6, 0], color=WHITE, stroke_width=3.5))
            g.add(Line([3.3, y2 - 0.6, 0], [3.3, y2 + 0.6, 0], color=WHITE, stroke_width=3.5))
            g.add(draw_spring(-3.3, m2a - 0.35, y2, PINK))
            g.add(draw_spring(m2a + 0.35, m2b - 0.35, y2, PINK))
            g.add(draw_spring(m2b + 0.35, 3.3, y2, PINK))
            g.add(Square(side_length=0.7, color=PINK, fill_color=PINK, fill_opacity=0.45).move_to([m2a, y2, 0]))
            g.add(Square(side_length=0.7, color=PINK, fill_color=PINK, fill_opacity=0.45).move_to([m2b, y2, 0]))
            g.add(Text("Mode 2: ngược chiều (1, −1)  |  ω = √3", font=SANS, font_size=21, color=PINK).move_to([0, y2 + 0.95, 0]))
            return g

        stage4 = always_redraw(build_springs)
        f4 = pill("Kv = ω² v  ⇒  Trị riêng là tần số dao động riêng!", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.play(t_osc.animate.set_value(4 * PI), run_time=24.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — tr(B) = -1, det(B) = -6
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: tr(B) = −1, det(B) = −6", PINK, hold=1.4)
        q5 = pill("B cỡ 2×2 có  tr(B) = −1  và  det(B) = −6", color=GOLD, y=1.85, size=23)
        s1 = pill("p(λ) = λ² − (−1)λ + (−6) = λ² + λ − 6", color=CYAN, y=0.15, size=23)
        s2 = pill("(λ + 3)(λ − 2) = 0   ⇒   λ₁ = −3,  λ₂ = 2 ✓", color=MINT, y=-1.65, size=23)
        f5 = pill("Kiểm lại: (−3)+2 = −1  &  (−3)·2 = −6 ✓", color=PINK, y=-5.05, size=23)

        self.play(FadeIn(q5), FadeIn(f5), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(s1, shift=UP * 0.15), run_time=1.2)
        self.wait(7.0)
        self.play(FadeIn(s2, shift=UP * 0.15), run_time=1.2)
        self.wait(11.5)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
