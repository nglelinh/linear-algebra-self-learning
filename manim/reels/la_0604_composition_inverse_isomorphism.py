"""Reel: Hợp, nghịch đảo và đẳng cấu — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 06_04)
A = np.array([[1, 1], [1, -1]], dtype=float)
assert round(np.linalg.det(A)) == -2
A_inv = np.linalg.inv(A)
assert np.allclose(A_inv, 0.5 * A)
assert np.allclose(A @ np.array([3, 1]), [4, 2])
assert np.allclose(A_inv @ np.array([4, 2]), [3, 1])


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


class CompositionInverseIsomorphism(Scene):
    def construct(self):
        stars = make_starfield(85, seed=604)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỢP, NGHỊCH ĐẢO & ĐẲNG CẤU", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hợp, Nghịch Đảo\n& Đẳng Cấu", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Composition of Rotations R_beta * R_alpha = R_{alpha+beta}
        # =====================================================================
        act_chip(self, "1 · Hợp hai phép quay = Nhân ma trận", CYAN, hold=1.4)
        orig = np.array([0.0, -0.3, 0.0])
        rad = 2.35
        circ = Circle(radius=rad, color=TEAL, stroke_width=2.2).move_to(orig)
        ax_x = Line(orig + LEFT * 2.8, orig + RIGHT * 2.8, color=TEAL, stroke_width=1.4, stroke_opacity=0.5)
        ax_y = Line(orig + DOWN * 2.8, orig + UP * 2.8, color=TEAL, stroke_width=1.4, stroke_opacity=0.5)

        th = ValueTracker(0.0)

        def build_rot_vec():
            a = th.get_value()
            tip = orig + rad * np.array([np.cos(a), np.sin(a), 0.0])
            arc = Arc(radius=0.85, start_angle=0, angle=max(0.01, a), color=GOLD, stroke_width=4.0).move_arc_center_to(orig)
            deg = np.degrees(a)
            lbl = Text(f"θ = {deg:.0f}°", font=SANS, font_size=26, color=GOLD).move_to([0, -3.55, 0])
            return VGroup(arc, Arrow(orig, tip, color=MINT, stroke_width=5.4, buff=0), Dot(tip, radius=0.13, color=MINT), lbl)

        rv = always_redraw(build_rot_vec)
        f1 = pill("R_β · R_α = R_{α + β}   ·   [S ∘ T] = [S][T]", MINT, y=-5.05)

        self.play(Create(circ), Create(ax_x), Create(ax_y), FadeIn(rv, f1), run_time=1.3)
        self.wait(3.5)
        # Rotate alpha = 35 deg
        self.play(th.animate.set_value(np.radians(35)), run_time=5.5, rate_func=smooth)
        self.wait(3.5)
        # Rotate beta = +55 deg -> 90 deg
        self.play(th.animate.set_value(np.radians(90)), run_time=6.0, rate_func=smooth)
        self.wait(4.5)
        # Undo with R_{-alpha-beta}
        self.play(th.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.wait(5.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~40s): Live Inverse Grid Rewind (A -> A^-1)
        # =====================================================================
        act_chip(self, "2 · Ánh xạ ngược hoàn tác hoàn hảo", MINT, hold=1.4)
        t_inv = ValueTracker(0.0)
        # Scale down A by 0.65 for clean visual fit
        M_vis = np.array([[0.75, 0.75], [0.75, -0.75]])

        def build_inv_grid():
            s = t_inv.get_value()
            M = (1 - s) * np.eye(2) + s * M_vis
            g = VGroup()
            for k in np.linspace(-1.6, 1.6, 5):
                p1, p2 = M @ np.array([k, -1.6]), M @ np.array([k, 1.6])
                q1, q2 = M @ np.array([-1.6, k]), M @ np.array([1.6, k])
                g.add(Line(orig + [p1[0], p1[1], 0], orig + [p2[0], p2[1], 0], color=CYAN, stroke_width=1.6, stroke_opacity=0.45))
                g.add(Line(orig + [q1[0], q1[1], 0], orig + [q2[0], q2[1], 0], color=PINK, stroke_width=1.6, stroke_opacity=0.45))
            pt = M @ np.array([1.2, 0.4])
            g.add(Arrow(orig, orig + [pt[0], pt[1], 0], color=GOLD, stroke_width=5.2, buff=0))
            g.add(Dot(orig + [pt[0], pt[1], 0], radius=0.13, color=GOLD))
            return g

        ig = always_redraw(build_inv_grid)
        f2 = pill("det A = −2 ≠ 0  ⇒  A⁻¹ hoàn tác (4,2) → (3,1)!", GOLD, y=-5.05)

        self.play(FadeIn(ig, f2), run_time=1.3)
        self.wait(3.5)
        self.play(t_inv.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(5.5)
        self.play(t_inv.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.wait(12.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~36s): Non-invertible Projection P(x,y) = (x,0) collapses vertical line
        # =====================================================================
        act_chip(self, "3 · Phép chiếu P: det = 0 ⇒ Mất thông tin!", CORAL, hold=1.4)
        t_pr = ValueTracker(0.0)
        x_line = Line(orig + LEFT * 3.3, orig + RIGHT * 3.3, color=CYAN, stroke_width=3.8)

        def build_proj():
            s = t_pr.get_value()
            g = VGroup()
            for x in [-2.0, -0.7, 0.7, 2.0]:
                g.add(Line(orig + [x, -2.0 * (1 - s), 0], orig + [x, 2.0 * (1 - s), 0], color=PINK, stroke_width=2.2, stroke_opacity=0.6))
                for y in [-1.6, -0.8, 0.8, 1.6]:
                    g.add(Dot(orig + [x, y * (1 - s), 0], radius=0.11, color=GOLD if x == 0.7 else CORAL))
            return g

        pr_mob = always_redraw(build_proj)
        f3 = pill("P(x, y) = (x, 0):  det P = 0  ·  P ∘ P = P (không ngược!)", CORAL, y=-5.05)

        self.play(Create(x_line), FadeIn(pr_mob, f3), run_time=1.3)
        self.wait(4.5)
        self.play(t_pr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(19.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Isomorphism Portals (P_3 ≅ M_{2x2} ≅ R^4)
        # =====================================================================
        act_chip(self, "4 · Đẳng cấu: Cùng chiều = Cùng cấu trúc", LAVENDER, hold=1.4)

        b1 = RoundedRectangle(width=6.8, height=1.45, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.6).move_to([0, 2.05, 0])
        t1 = Text("P₃ :   a + bx + cx² + dx³", font=SANS, font_size=26, color=CYAN).move_to(b1.get_center())
        b2 = RoundedRectangle(width=6.8, height=1.45, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.6).move_to([0, -0.25, 0])
        t2 = Text("M₂ₓ₂ :   [[a, b], [c, d]]", font=SANS, font_size=26, color=PINK).move_to(b2.get_center())
        b3 = RoundedRectangle(width=6.8, height=1.45, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.6).move_to([0, -2.55, 0])
        t3 = Text("ℝ⁴ :   (a, b, c, d)", font=SANS, font_size=26, color=MINT).move_to(b3.get_center())

        a12 = DoubleArrow([0, 1.3, 0], [0, 0.5, 0], color=GOLD, stroke_width=4.0, buff=0.05)
        a23 = DoubleArrow([0, -1.0, 0], [0, -1.8, 0], color=GOLD, stroke_width=4.0, buff=0.05)
        f4 = pill("V ≅ W  ⇔  dim V = dim W  (đều = 4!)", GOLD, y=-5.05)

        self.play(FadeIn(b1, t1), run_time=1.3)
        self.wait(3.5)
        self.play(GrowArrow(a12), FadeIn(b2, t2), run_time=1.4)
        self.wait(3.5)
        self.play(GrowArrow(a23), FadeIn(b3, t3, f4), run_time=1.4)
        self.wait(4.0)
        # Pulse all 3 to show 1-to-1 structural equivalence
        for mob in [b1, b2, b3]:
            self.play(Indicate(mob, color=GOLD, scale_factor=1.05), run_time=1.5)
        self.wait(16.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual Quiz: Symmetric 2x2 matrices ≅ P_2 (dim = 3)
        # =====================================================================
        act_chip(self, "5 · Tự kiểm nhanh: Có đẳng cấu không?", MINT, hold=1.2)
        q_lbl = view_caption("Ma trận đối xứng 2×2  và  đa thức P₂?", color=GOLD, size=25, y=2.55, w=8.0)

        mL = RoundedRectangle(width=2.9, height=2.2, corner_radius=0.22, color=CYAN, fill_color=CYAN, fill_opacity=0.2, stroke_width=2.8).move_to([-2.15, 0.1, 0])
        mtL = Text("[ a   b ]\n[ b   c ]", font=SANS, font_size=28, color=WHITE, line_spacing=1.3).move_to(mL.get_center())
        mR = RoundedRectangle(width=3.2, height=2.2, corner_radius=0.22, color=MINT, fill_color=MINT, fill_opacity=0.2, stroke_width=2.8).move_to([2.1, 0.1, 0])
        mtR = Text("a + bx + cx²", font=SANS, font_size=26, color=WHITE).move_to(mR.get_center())
        da = DoubleArrow([-0.65, 0.1, 0], [0.45, 0.1, 0], color=GOLD, stroke_width=5.0, buff=0.05)
        f5 = pill("Cùng 3 tham số (a, b, c)  ⇒  dim = 3  ⇒  ĐẲNG CẤU!", MINT, y=-5.05)

        self.play(FadeIn(q_lbl, mL, mtL, mR, mtR), run_time=1.6)
        self.wait(5.5)
        self.play(FadeIn(da, f5), Indicate(mL, color=GOLD), Indicate(mR, color=GOLD), run_time=1.8)
        self.wait(15.5)
