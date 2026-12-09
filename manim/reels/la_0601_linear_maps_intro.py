"""Reel: Ánh xạ tuyến tính — Định nghĩa và ví dụ (Motion-first, >= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 06_01)
R90 = np.array([[0, -1], [1, 0]], dtype=float)
u0, v0 = np.array([1.2, 0.4]), np.array([0.5, 1.1])
assert np.allclose(R90 @ (u0 + v0), R90 @ u0 + R90 @ v0)
# Example 3: (5,1) = 3(1,1) + 2(1,-1) -> T(5,1) = 3(2,0,1) + 2(0,2,1) = (6,4,5)
assert np.allclose(3 * np.array([1, 1]) + 2 * np.array([1, -1]), [5, 1])
assert np.allclose(3 * np.array([2, 0, 1]) + 2 * np.array([0, 2, 1]), [6, 4, 5])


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


class LinearMapsIntro(Scene):
    def construct(self):
        stars = make_starfield(85, seed=601)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · ÁNH XẠ TUYẾN TÍNH", color=GOLD, size=21, y=6.75, w=8.0)
        title = gradient_serif("Ánh Xạ Tuyến Tính:\nGiữ Nguyên Lưới Không Gian", size=44, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): 90-degree rotation keeping grid & parallelogram intact
        # =====================================================================
        act_chip(self, "1 · Phép quay 90° bảo toàn lưới", CYAN, hold=1.4)
        orig = np.array([0.0, -0.35, 0.0])
        ang = ValueTracker(0.0)

        def rot(pt, a):
            c, s = np.cos(a), np.sin(a)
            return orig + np.array([c * pt[0] - s * pt[1], s * pt[0] + c * pt[1], 0.0])

        def build_rot():
            a = ang.get_value()
            g = VGroup()
            for k in np.linspace(-2.2, 2.2, 5):
                g.add(Line(rot((k, -2.2), a), rot((k, 2.2), a), color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
                g.add(Line(rot((-2.2, k), a), rot((2.2, k), a), color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
            pu, pv, puv = rot(u0, a), rot(v0, a), rot(u0 + v0, a)
            g.add(Polygon(orig, pu, puv, pv, color=GOLD, fill_color=GOLD, fill_opacity=0.14, stroke_width=2.0))
            g.add(Arrow(orig, pu, color=CYAN, stroke_width=4.8, buff=0))
            g.add(Arrow(orig, pv, color=PINK, stroke_width=4.8, buff=0))
            g.add(Arrow(orig, puv, color=MINT, stroke_width=5.4, buff=0))
            g.add(Dot(orig, radius=0.12, color=GOLD))
            return g

        live_rot = always_redraw(build_rot)
        f1 = pill("T(u + v) = T(u) + T(v)   ·   T(cv) = cT(v)", MINT, y=-5.05)
        self.play(FadeIn(live_rot, f1), run_time=1.3)
        self.wait(4.5)
        self.play(ang.animate.set_value(PI / 2), run_time=7.5, rate_func=smooth)
        self.wait(5.0)
        self.play(ang.animate.set_value(PI), run_time=6.5, rate_func=smooth)
        self.wait(4.5)
        self.play(ang.animate.set_value(PI / 2), run_time=4.5, rate_func=smooth)
        self.wait(3.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~40s): Non-linear warps — Translation (T(0) != 0) & f(x,y)=(x^2, y)
        # =====================================================================
        act_chip(self, "2 · Ánh xạ phi tuyến phá vỡ lưới", CORAL, hold=1.4)

        # Part 2A: Translation slides origin away
        sh = ValueTracker(0.0)

        def build_shift():
            s = sh.get_value()
            g = VGroup()
            g.add(Dot(orig, radius=0.11, color=TEAL))
            g.add(Circle(radius=0.26, color=CORAL, stroke_width=2.5).move_to(orig))
            for k in np.linspace(-1.8, 1.8, 5):
                g.add(Line(orig + [k + s, -1.8, 0], orig + [k + s, 1.8, 0], color=CYAN, stroke_width=1.4, stroke_opacity=0.45))
                g.add(Line(orig + [-1.8 + s, k, 0], orig + [1.8 + s, k, 0], color=CYAN, stroke_width=1.4, stroke_opacity=0.45))
            g.add(Dot(orig + [s, 0, 0], radius=0.14, color=CORAL))
            return g

        sh_mob = always_redraw(build_shift)
        f2a = pill("Tịnh tiến (x + 1, y):  T(0) ≠ 0  ⇒  LOẠI NGAY!", CORAL, y=-5.05)
        self.play(FadeIn(sh_mob, f2a), run_time=1.2)
        self.play(sh.animate.set_value(1.4), run_time=5.0, rate_func=smooth)
        self.wait(5.5)
        self.play(FadeOut(sh_mob, f2a), run_time=0.7)

        # Part 2B: Quadratic warp f(x, y) = (x^2, y) keeps origin but breaks equal spacing
        qw = ValueTracker(0.0)
        orig2 = np.array([-1.8, -0.35, 0.0])

        def build_quad():
            s = qw.get_value()
            g = VGroup()
            for xval in [0.0, 0.6, 1.2, 1.8]:
                xn = (1 - s) * xval + s * (xval ** 2) * 0.95
                col = GOLD if xval in (0.6, 1.2, 1.8) else TEAL
                g.add(Line(orig2 + [xn, -2.0, 0], orig2 + [xn, 2.0, 0], color=col, stroke_width=3.2))
            for yval in [-1.5, 0.0, 1.5]:
                g.add(Line(orig2 + [-0.2, yval, 0], orig2 + [4.0, yval, 0], color=TEAL, stroke_width=1.6, stroke_opacity=0.5))
            g.add(Dot(orig2, radius=0.13, color=MINT))
            return g

        q_mob = always_redraw(build_quad)
        f2b = pill("f(x, y) = (x², y): giữ 0 nhưng bẻ cong khoảng cách!", CORAL, y=-5.05)
        self.play(FadeIn(q_mob, f2b), run_time=1.2)
        self.wait(2.5)
        self.play(qw.animate.set_value(1.0), run_time=6.5, rate_func=smooth)
        self.wait(9.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Basis images determine entire T: T(5,1) = 3T(1,1) + 2T(1,-1)
        # =====================================================================
        act_chip(self, "3 · Ảnh của cơ sở quyết định toàn bộ T", LAVENDER, hold=1.4)

        # Left 2D domain -> Right 3D codomain visual
        cL = np.array([-2.15, -0.2, 0.0])
        cR = np.array([1.95, -0.2, 0.0])
        boxL = RoundedRectangle(width=3.2, height=3.8, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.85, stroke_width=2.2).move_to(cL)
        boxR = RoundedRectangle(width=3.2, height=3.8, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.85, stroke_width=2.2).move_to(cR)
        tL = Text("ℝ²", font=SERIF, font_size=28, color=CYAN).next_to(boxL, UP, buff=0.16)
        tR = Text("ℝ³", font=SERIF, font_size=28, color=MINT).next_to(boxR, UP, buff=0.16)
        arrT = Arrow([-0.45, -0.2, 0], [0.25, -0.2, 0], color=GOLD, stroke_width=5.0, buff=0)
        tT = Text("T", font=SERIF, font_size=30, color=GOLD).next_to(arrT, UP, buff=0.14)

        oL = cL + np.array([-0.9, -0.5, 0])
        a_b1 = Arrow(oL, oL + [0.7, 0.7, 0], color=CYAN, stroke_width=4.5, buff=0)
        a_b2 = Arrow(oL, oL + [0.7, -0.7, 0], color=PINK, stroke_width=4.5, buff=0)
        a_v = Arrow(oL, oL + [1.9, 0.4, 0], color=GOLD, stroke_width=5.2, buff=0)
        lbl_v = Text("(5, 1) = 3b₁ + 2b₂", font=SANS, font_size=19, color=GOLD).move_to(cL + [0, -1.55, 0])

        oR = cR + np.array([-0.8, -0.9, 0])
        a_w1 = Arrow(oR, oR + [0.9, 0.6, 0], color=CYAN, stroke_width=4.5, buff=0)
        a_w2 = Arrow(oR, oR + [0.3, 1.0, 0], color=PINK, stroke_width=4.5, buff=0)
        a_tv = Arrow(oR, oR + [1.75, 2.0, 0], color=MINT, stroke_width=5.5, buff=0)
        lbl_tv = Text("T(5, 1) = (6, 4, 5)", font=SANS, font_size=19, color=MINT).move_to(cR + [0, -1.55, 0])
        f3 = pill("T(3b₁ + 2b₂) = 3(2,0,1) + 2(0,2,1) = (6,4,5)", MINT, y=-5.05)

        self.play(FadeIn(boxL, boxR, tL, tR), GrowArrow(arrT), FadeIn(tT), run_time=1.3)
        self.play(GrowArrow(a_b1), GrowArrow(a_b2), run_time=1.4)
        self.wait(3.0)
        self.play(GrowArrow(a_w1), GrowArrow(a_w2), run_time=1.4)
        self.wait(4.0)
        self.play(GrowArrow(a_v), FadeIn(lbl_v), run_time=1.5)
        self.wait(4.5)
        self.play(GrowArrow(a_tv), FadeIn(lbl_tv, f3), run_time=1.8)
        self.wait(15.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Superposition Principle in Signal Processing (Live Waves)
        # =====================================================================
        act_chip(self, "4 · Ứng dụng: Nguyên lý chồng chất", PINK, hold=1.4)
        ph = ValueTracker(0.0)
        ax_top = Axes(x_range=[0, 2 * PI, PI], y_range=[-1.6, 1.6, 1], x_length=6.6, y_length=2.2, axis_config={"color": TEAL, "stroke_width": 1.6, "include_tip": False, "include_numbers": False}).move_to([0, 1.45, 0])
        ax_bot = Axes(x_range=[0, 2 * PI, PI], y_range=[-2.0, 2.0, 1], x_length=6.6, y_length=2.5, axis_config={"color": TEAL, "stroke_width": 1.6, "include_tip": False, "include_numbers": False}).move_to([0, -1.85, 0])

        def build_waves():
            t = ph.get_value()
            w1 = ax_top.plot(lambda x: np.sin(x - t), x_range=[0, 2 * PI], color=CYAN, stroke_width=3.6)
            w2 = ax_top.plot(lambda x: 0.6 * np.sin(2 * x - 1.5 * t), x_range=[0, 2 * PI], color=PINK, stroke_width=3.6)
            wsum = ax_bot.plot(lambda x: 0.8 * np.sin(x - t) + 0.9 * np.sin(2 * x - 1.5 * t), x_range=[0, 2 * PI], color=MINT, stroke_width=4.8)
            return VGroup(w1, w2, wsum)

        waves = always_redraw(build_waves)
        arr_f = Arrow([0, 0.25, 0], [0, -0.45, 0], color=GOLD, stroke_width=4.5, buff=0)
        f4 = pill("Đáp ứng(u + v) = Đáp ứng(u) + Đáp ứng(v)", GOLD, y=-5.05)

        self.play(Create(ax_top), Create(ax_bot), GrowArrow(arr_f), FadeIn(waves, f4), run_time=1.5)
        self.play(ph.animate.set_value(4 * PI), run_time=24.0, rate_func=linear)
        self.wait(8.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual Quiz T(x, y) = (x, |y|) folding the plane
        # =====================================================================
        act_chip(self, "5 · Tự kiểm nhanh: T(x, y) = (x, |y|)", MINT, hold=1.2)
        ax5 = Axes(x_range=[-2.2, 2.2, 1], y_range=[-1.8, 2.0, 1], x_length=6.2, y_length=4.6, axis_config={"color": TEAL, "stroke_width": 2.0, "include_tip": True, "include_numbers": False}).move_to([0, -0.25, 0])
        fold = ValueTracker(0.0)

        def build_fold():
            s = fold.get_value()
            # Vector v = (0, 1) stays at (0, 1); -v = (0, -1) folds up to (0, +1)!
            y_neg = -1.2 + 2.4 * s
            g = VGroup(
                Arrow(ax5.c2p(0, 0), ax5.c2p(0, 1.2), color=CYAN, stroke_width=5.2, buff=0),
                Arrow(ax5.c2p(0, 0), ax5.c2p(0, y_neg), color=CORAL, stroke_width=5.2, buff=0),
                Dot(ax5.c2p(0, 1.2), radius=0.12, color=CYAN),
                Dot(ax5.c2p(0, y_neg), radius=0.12, color=CORAL),
            )
            return g

        fold_mob = always_redraw(build_fold)
        f5 = pill("T(0, −1) = (0, 1) ≠ −T(0, 1)  ⇒  KHÔNG tuyến tính!", CORAL, y=-5.05)

        self.play(Create(ax5), FadeIn(fold_mob), run_time=1.4)
        self.wait(4.5)
        self.play(fold.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.play(FadeIn(f5), run_time=1.0)
        self.wait(18.0)
