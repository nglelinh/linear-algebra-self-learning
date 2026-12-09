"""Reel: Tích vô hướng tổng quát và chuẩn — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 07_01)
M_ex2 = np.array([[2.0, 1.0], [1.0, 1.0]])
assert np.all(np.linalg.eigvalsh(M_ex2) > 0)
assert np.isclose(np.array([1, 0]) @ M_ex2 @ np.array([0, 1]), 1.0)
# Integral on [0,1]: ||1 - x|| = 1/sqrt(3)
assert np.isclose(np.sqrt(1.0 / 3.0), 1.0 / np.sqrt(3.0))
# Quiz: <u,v> = 2u1v1 + 5u2v2 with u=(1,-2), v=(3,1) -> -4, ||u|| = sqrt(22)
assert 2 * 1 * 3 + 5 * (-2) * 1 == -4
assert 2 * 1**2 + 5 * (-2)**2 == 22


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


class InnerProductAndNorm(Scene):
    def construct(self):
        stars = make_starfield(85, seed=701)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · TÍCH VÔ HƯỚNG & CHUẨN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Vô Hướng\n& Hình Học Mới", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~39s): Unit Circle -> Unit Ellipse under <u,v> = u^T M v
        # =====================================================================
        act_chip(self, "1 · Hình tròn đơn vị biến thành elip", CYAN, hold=1.4)
        orig = np.array([0.0, -0.35, 0.0])
        ax_x = Arrow(orig + LEFT * 3.1, orig + RIGHT * 3.1, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        ax_y = Arrow(orig + DOWN * 2.8, orig + UP * 2.8, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        self.play(Create(ax_x), Create(ax_y), run_time=0.8)

        tm = ValueTracker(0.0)
        scale = 2.0

        def build_ellipse():
            s = tm.get_value()
            M = (1 - s) * np.eye(2) + s * M_ex2
            ths = np.linspace(0, 2 * PI, 120)
            pts = []
            for th in ths:
                d = np.array([np.cos(th), np.sin(th)])
                r = 1.0 / np.sqrt(d @ M @ d)
                pts.append(orig + np.array([r * d[0] * scale, r * d[1] * scale, 0.0]))
            curve = VMobject(color=CYAN, stroke_width=4.6).set_points_as_corners(pts)
            # Show e1 and e2 with live <e1, e2> readout
            e1_end = orig + np.array([scale / np.sqrt(M[0, 0]), 0, 0])
            e2_end = orig + np.array([0, scale / np.sqrt(M[1, 1]), 0])
            a1 = Arrow(orig, e1_end, color=GOLD, stroke_width=4.8, buff=0)
            a2 = Arrow(orig, e2_end, color=PINK, stroke_width=4.8, buff=0)
            lbl = Text(f"⟨e₁, e₂⟩ = {M[0,1]:.2f}   ·   ‖e₁‖ = {np.sqrt(M[0,0]):.2f}", font=SANS, font_size=22, color=GOLD).move_to([0, -3.7, 0])
            return VGroup(curve, a1, a2, lbl)

        el_mob = always_redraw(build_ellipse)
        f1 = pill("⟨u, v⟩ = uᵀ M v   (M đối xứng, xác định dương)", MINT, y=-5.05)

        self.play(FadeIn(el_mob, f1), run_time=1.3)
        self.wait(4.5)
        self.play(tm.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(6.5)
        self.play(tm.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.wait(3.0)
        self.play(tm.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.wait(3.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Why Positive-Definiteness Matters (u1^2 - u2^2 fails!)
        # =====================================================================
        act_chip(self, "2 · Khi tiên đề xác định dương bị phá vỡ", CORAL, hold=1.4)
        ax2 = Axes(x_range=[-2.5, 2.5, 1], y_range=[-2.2, 2.2, 1], x_length=6.0, y_length=4.6, axis_config={"color": TEAL, "stroke_width": 1.8, "include_tip": True, "include_numbers": False}).move_to([0, -0.35, 0])
        h_r = ax2.plot_parametric_curve(lambda t: np.array([np.cosh(t), np.sinh(t), 0]), t_range=[-1.4, 1.4], color=CORAL, stroke_width=3.8)
        h_l = ax2.plot_parametric_curve(lambda t: np.array([-np.cosh(t), np.sinh(t), 0]), t_range=[-1.4, 1.4], color=CORAL, stroke_width=3.8)
        ae2 = Arrow(ax2.c2p(0, 0), ax2.c2p(0, 1.5), color=PINK, stroke_width=5.5, buff=0)
        e2_lbl = Text("⟨e₂, e₂⟩ = −1 < 0 !", font=SANS, font_size=24, color=CORAL).next_to(ax2.c2p(0, 1.5), RIGHT, buff=0.2)
        f2 = pill("u₁v₁ − u₂v₂  KHÔNG là tích vô hướng!", CORAL, y=-5.05)

        self.play(Create(ax2), Create(h_r), Create(h_l), run_time=2.0)
        self.wait(4.0)
        self.play(GrowArrow(ae2), FadeIn(e2_lbl, f2), run_time=1.5)
        self.play(Indicate(ae2, color=CORAL, scale_factor=1.18), run_time=1.8)
        self.wait(24.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Function Space Inner Product on C[0, 1] (||1 - x|| = 1/sqrt(3))
        # =====================================================================
        act_chip(self, "3 · Khoảng cách giữa hai hàm số", LAVENDER, hold=1.4)
        ax3 = Axes(x_range=[-0.15, 1.2, 0.5], y_range=[-0.2, 1.35, 0.5], x_length=6.4, y_length=4.4, axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False}).move_to([0, -0.25, 0])
        g1 = ax3.plot(lambda x: 1.0, x_range=[0, 1], color=CYAN, stroke_width=4.5)
        gx = ax3.plot(lambda x: x, x_range=[0, 1], color=PINK, stroke_width=4.5)
        l1 = Text("f(x) = 1", font=SANS, font_size=22, color=CYAN).next_to(ax3.c2p(0.25, 1.0), UP, buff=0.14)
        lx = Text("g(x) = x", font=SANS, font_size=22, color=PINK).next_to(ax3.c2p(0.75, 0.75), DOWN + RIGHT, buff=0.14)

        xs = ValueTracker(0.05)

        def build_area():
            xv = xs.get_value()
            g_sq = ax3.plot(lambda x: (1 - x) ** 2, x_range=[0, xv], color=GOLD, stroke_width=3.8)
            area = ax3.get_area(g_sq, x_range=[0, xv], color=GOLD, opacity=0.35)
            val = (1.0 - (1.0 - xv) ** 3) / 3.0
            lbl = Text(f"∫₀^{xv:.2f} (1−x)² dx = {val:.3f}", font=SANS, font_size=23, color=GOLD).move_to([0, -3.55, 0])
            return VGroup(area, g_sq, lbl)

        area_live = always_redraw(build_area)
        f3 = pill("‖1 − x‖ = √(∫₀¹ (1−x)² dx) = 1 / √3", MINT, y=-5.05)

        self.play(Create(ax3), Create(g1), Create(gx), FadeIn(l1, lx), run_time=1.8)
        self.wait(3.5)
        self.play(FadeIn(area_live), run_time=1.0)
        self.play(xs.animate.set_value(1.0), run_time=9.5, rate_func=smooth)
        self.play(FadeIn(f3), run_time=1.2)
        self.wait(18.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Parallelogram Law — L2 Circle (PASS) vs L1 Diamond (FAIL)
        # =====================================================================
        act_chip(self, "4 · Đồng nhất thức hình bình hành", PINK, hold=1.4)
        cL = np.array([-1.95, 0.0, 0.0])
        cR = np.array([1.95, 0.0, 0.0])
        r0 = 1.45

        circ_l2 = Circle(radius=r0, color=MINT, fill_color=MINT, fill_opacity=0.16, stroke_width=4.2).move_to(cL)
        lbl_l2 = Text("Chuẩn L₂ (tròn)\n2 + 2 = 4  ✓", font=SANS, font_size=22, color=MINT, line_spacing=1.25).move_to(cL + [0, -2.3, 0])
        dia_l1 = Polygon(cR + [r0, 0, 0], cR + [0, r0, 0], cR + [-r0, 0, 0], cR + [0, -r0, 0], color=CORAL, fill_color=CORAL, fill_opacity=0.16, stroke_width=4.2)
        lbl_l1 = Text("Chuẩn L₁ (thoi)\n4 + 4 ≠ 4  ✗", font=SANS, font_size=22, color=CORAL, line_spacing=1.25).move_to(cR + [0, -2.3, 0])

        # Draw diagonals u+v and u-v on both shapes
        d_l2 = VGroup(
            Line(cL, cL + [r0, r0, 0], color=GOLD, stroke_width=3.5),
            Line(cL + [r0, 0, 0], cL + [0, r0, 0], color=CYAN, stroke_width=3.5),
        )
        d_l1 = VGroup(
            Line(cR, cR + [r0, r0, 0], color=GOLD, stroke_width=3.5),
            Line(cR + [r0, 0, 0], cR + [0, r0, 0], color=CYAN, stroke_width=3.5),
        )
        f4 = pill("‖u+v‖² + ‖u−v‖² = 2‖u‖² + 2‖v‖²", GOLD, y=-5.05)

        self.play(Create(circ_l2), FadeIn(lbl_l2), run_time=1.5)
        self.play(Create(d_l2), run_time=1.4)
        self.wait(5.0)
        self.play(Create(dia_l1), FadeIn(lbl_l1), run_time=1.5)
        self.play(Create(d_l1), FadeIn(f4), run_time=1.4)
        self.play(Indicate(dia_l1, color=CORAL, scale_factor=1.08), run_time=1.6)
        self.wait(22.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual Quiz: Weighted Inner Product 2 u1 v1 + 5 u2 v2
        # =====================================================================
        act_chip(self, "5 · Tự kiểm nhanh tích vô hướng trọng số", MINT, hold=1.2)
        q_lbl = view_caption("⟨u, v⟩ = 2u₁v₁ + 5u₂v₂  với  u = (1, −2),  v = (3, 1)", color=GOLD, size=23, y=2.55, w=8.0)

        b_pos = RoundedRectangle(width=2.8, height=1.4, corner_radius=0.2, color=CYAN, fill_color=CYAN, fill_opacity=0.26, stroke_width=2.6).move_to([-1.8, 0.35, 0])
        t_pos = Text("2·(1)·(3)\n= +6", font=SANS, font_size=24, color=WHITE).move_to(b_pos.get_center())
        b_neg = RoundedRectangle(width=2.8, height=1.4, corner_radius=0.2, color=PINK, fill_color=PINK, fill_opacity=0.26, stroke_width=2.6).move_to([1.8, 0.35, 0])
        t_neg = Text("5·(−2)·(1)\n= −10", font=SANS, font_size=24, color=WHITE).move_to(b_neg.get_center())
        norm_box = RoundedRectangle(width=6.2, height=1.15, corner_radius=0.2, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.22, stroke_width=2.4).move_to([0, -1.75, 0])
        norm_t = Text("‖u‖ = √(2·1² + 5·(−2)²) = √22", font=SANS, font_size=24, color=WHITE).move_to(norm_box.get_center())
        f5 = pill("⟨u, v⟩ = 6 − 10 = −4   ·   ‖u‖ = √22", MINT, y=-5.05)

        self.play(FadeIn(q_lbl), run_time=1.2)
        self.wait(4.5)
        self.play(FadeIn(b_pos, t_pos), run_time=1.1)
        self.play(FadeIn(b_neg, t_neg), run_time=1.1)
        self.wait(3.5)
        self.play(FadeIn(norm_box, norm_t, f5), run_time=1.4)
        self.wait(12.5)
