"""Reel: Cơ sở và số chiều — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 05_03)
v1 = np.array([1.0, 2.0, 1.0])
v2 = np.array([2.0, 4.0, 2.0])
v3 = np.array([1.0, 0.0, 1.0])
v4 = np.array([0.0, 1.0, 0.0])
assert np.allclose(v2, 2 * v1)
assert np.allclose(v4, 0.5 * (v1 - v3))
assert np.linalg.matrix_rank(np.column_stack([v1, v2, v3, v4])) == 2
assert round(np.linalg.det(np.array([[1, 1, 0], [1, 0, 0], [0, 0, 1]], dtype=float))) == -1


def pill(text, color=GOLD, y=-5.15, size=25):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.6):
    p = pill(label, color=color, y=3.75, size=26)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class BasisAndDimension(Scene):
    def construct(self):
        stars = make_starfield(85, seed=503)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · CƠ SỞ & SỐ CHIỀU", color=GOLD, size=21, y=6.75, w=8.0)
        title = gradient_serif("Cơ Sở & Số Chiều", size=50, colors=(CYAN, LAVENDER, PINK), y=5.65)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~36s): Live morphing 2D basis grid + unique coordinates (c1, c2)
        # =====================================================================
        chip1 = act_chip(self, "1 · Lưới cơ sở & toạ độ duy nhất", CYAN, hold=1.4)
        orig = np.array([-0.6, -0.4, 0.0])
        ax_x = Arrow(orig + LEFT * 3.0, orig + RIGHT * 4.2, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        ax_y = Arrow(orig + DOWN * 2.5, orig + UP * 3.3, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        self.play(Create(ax_x), Create(ax_y), run_time=0.8)

        t_morph = ValueTracker(0.0)
        t_c1 = ValueTracker(1.5)
        t_c2 = ValueTracker(1.0)

        def get_b():
            s = t_morph.get_value()
            b1 = np.array([1.2 + 0.25 * s, 0.25 * s, 0.0])
            b2 = np.array([0.45 * s, 1.2 + 0.15 * s, 0.0])
            return b1, b2

        def build_grid():
            b1, b2 = get_b()
            g = VGroup()
            for k in range(-2, 4):
                g.add(Line(orig + k * b1 - 2.0 * b2, orig + k * b1 + 2.5 * b2, color=CYAN, stroke_width=1.2, stroke_opacity=0.28))
                g.add(Line(orig + k * b2 - 2.0 * b1, orig + k * b2 + 2.8 * b1, color=PINK, stroke_width=1.2, stroke_opacity=0.28))
            g.add(Arrow(orig, orig + b1, color=CYAN, stroke_width=5.0, buff=0))
            g.add(Arrow(orig, orig + b2, color=PINK, stroke_width=5.0, buff=0))
            c1, c2 = t_c1.get_value(), t_c2.get_value()
            p1 = orig + c1 * b1
            pw = p1 + c2 * b2
            g.add(DashedLine(orig, p1, color=GOLD, stroke_width=2.8))
            g.add(DashedLine(p1, pw, color=GOLD, stroke_width=2.8))
            g.add(Arrow(orig, pw, color=MINT, stroke_width=5.2, buff=0))
            g.add(Dot(pw, radius=0.13, color=MINT))
            lbl = Text(f"w = {c1:.1f}·b₁ + {c2:.1f}·b₂", font=SANS, font_size=24, color=MINT).move_to([0, -3.75, 0])
            g.add(lbl)
            return g

        live_grid = always_redraw(build_grid)
        f1 = pill("v = c₁b₁ + c₂b₂  (duy nhất)", MINT, y=-5.05)
        self.play(FadeIn(live_grid), FadeIn(f1), run_time=1.2)
        self.wait(4.0)
        self.play(t_morph.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(3.5)
        self.play(t_c1.animate.set_value(-0.8), t_c2.animate.set_value(1.6), run_time=4.5, rate_func=smooth)
        self.wait(3.5)
        self.play(t_c1.animate.set_value(1.8), t_c2.animate.set_value(0.6), run_time=4.5, rate_func=smooth)
        self.wait(5.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~44s): Collapse (Thiếu sinh) & Redundant 3rd vector (Mất duy nhất)
        # =====================================================================
        chip2 = act_chip(self, "2 · Thiếu sinh  vs  Dư vector", CORAL, hold=1.4)
        ax_x2 = Arrow(orig + LEFT * 3.0, orig + RIGHT * 4.2, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        ax_y2 = Arrow(orig + DOWN * 2.5, orig + UP * 3.3, color=TEAL, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.035)
        self.play(Create(ax_x2), Create(ax_y2), run_time=0.7)

        t_col = ValueTracker(0.0)
        w_target = orig + np.array([0.4, 2.2, 0.0])

        def build_collapse():
            s = t_col.get_value()
            b1 = np.array([1.3, 0.55, 0.0])
            # b2 smoothly collapses onto 1.6 * b1
            b2 = (1 - s) * np.array([0.2, 1.4, 0.0]) + s * np.array([2.08, 0.88, 0.0])
            g = VGroup()
            for k in range(-2, 3):
                g.add(Line(orig + k * b1 - 1.6 * b2, orig + k * b1 + 1.8 * b2, color=CYAN, stroke_width=1.1, stroke_opacity=0.25 * (1 - 0.5 * s)))
                g.add(Line(orig + k * b2 - 1.6 * b1, orig + k * b2 + 1.8 * b1, color=PINK, stroke_width=1.1, stroke_opacity=0.25 * (1 - 0.5 * s)))
            g.add(Arrow(orig, orig + b1, color=CYAN, stroke_width=4.8, buff=0))
            g.add(Arrow(orig, orig + b2, color=PINK, stroke_width=4.8, buff=0))
            return g

        col_grp = always_redraw(build_collapse)
        dot_miss = Dot(w_target, radius=0.14, color=CORAL)
        ring_miss = Circle(radius=0.32, color=CORAL, stroke_width=2.8).move_to(w_target)
        f_miss = pill("Cùng phương  ⇒  THIẾU SINH!", CORAL, y=-5.05)

        self.play(FadeIn(col_grp), run_time=1.0)
        self.play(t_col.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.play(FadeIn(dot_miss, ring_miss, f_miss), run_time=1.0)
        self.wait(6.5)
        self.play(FadeOut(col_grp, dot_miss, ring_miss, f_miss), run_time=0.7)

        # Redundant 3rd vector: two glowing paths to same target!
        e1 = np.array([1.7, 0.0, 0.0])
        e2 = np.array([0.0, 1.7, 0.0])
        b3 = e1 + e2
        p_end = orig + b3
        ae1 = Arrow(orig, orig + e1, color=CYAN, stroke_width=5.0, buff=0)
        ae2 = Arrow(orig, orig + e2, color=PINK, stroke_width=5.0, buff=0)
        ab3 = Arrow(orig, p_end, color=GOLD, stroke_width=5.2, buff=0)
        dt = Dot(p_end, radius=0.14, color=MINT)

        # Animated path 1 (e1 -> +e2) vs path 2 (b3)
        p1_seg1 = Arrow(orig, orig + e1, color=MINT, stroke_width=6.0, buff=0)
        p1_seg2 = Arrow(orig + e1, p_end, color=MINT, stroke_width=6.0, buff=0)
        f_dup = pill("1·b₁ + 1·b₂  =  1·b₃  ⇒  MẤT DUY NHẤT!", GOLD, y=-5.05)

        self.play(GrowArrow(ae1), GrowArrow(ae2), GrowArrow(ab3), FadeIn(dt), run_time=1.3)
        self.wait(2.5)
        self.play(GrowArrow(p1_seg1), run_time=1.2)
        self.play(GrowArrow(p1_seg2), FadeIn(f_dup), run_time=1.2)
        self.wait(3.0)
        self.play(Indicate(ab3, color=GOLD, scale_factor=1.12), run_time=1.4)
        self.wait(2.0)
        self.play(Indicate(VGroup(p1_seg1, p1_seg2), color=MINT, scale_factor=1.08), run_time=1.4)
        self.wait(7.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Rotating 3D Plane x = z with 4 vectors -> keep {v1, v3}
        # =====================================================================
        chip3 = act_chip(self, "3 · Lọc 4 vector trong ℝ³ về cơ sở", LAVENDER, hold=1.4)
        az = ValueTracker(0.55)
        el = ValueTracker(0.42)
        center3d = np.array([0.0, -0.25, 0.0])

        def pr(pt):
            x, y, z = pt
            a, e = az.get_value(), el.get_value()
            x1 = x * np.cos(a) - y * np.sin(a)
            y1 = x * np.sin(a) + y * np.cos(a)
            z1 = z
            xp = x1
            yp = z1 * np.cos(e) - y1 * np.sin(e)
            return center3d + np.array([xp * 1.15, yp * 1.15, 0.0])

        show_extra = ValueTracker(1.0)

        def build_3d():
            g = VGroup()
            # Plane x = z grid
            for u in np.linspace(-1.6, 1.8, 7):
                pA = pr((u, -1.2, u))
                pB = pr((u, 2.4, u))
                g.add(Line(pA, pB, color=TEAL, stroke_width=1.1, stroke_opacity=0.35))
            for v in np.linspace(-1.2, 2.4, 7):
                pA = pr((-1.6, v, -1.6))
                pB = pr((1.8, v, 1.8))
                g.add(Line(pA, pB, color=TEAL, stroke_width=1.1, stroke_opacity=0.35))
            # Axes
            o = pr((0, 0, 0))
            for vec, col in [((2.2, 0, 0), TEAL), ((0, 2.5, 0), TEAL), ((0, 0, 2.2), TEAL)]:
                g.add(Line(o, pr(vec), color=col, stroke_width=1.6, stroke_opacity=0.5))
            # Core basis vectors v1=(1,2,1), v3=(1,0,1)
            g.add(Arrow(o, pr(v1 * 0.9), color=CYAN, stroke_width=5.5, buff=0))
            g.add(Arrow(o, pr(v3 * 1.2), color=MINT, stroke_width=5.5, buff=0))
            op = show_extra.get_value()
            if op > 0.05:
                g.add(Arrow(o, pr(v2 * 0.72), color=CORAL, stroke_width=3.8, stroke_opacity=op, buff=0))
                g.add(Arrow(o, pr(v4 * 1.3), color=GOLD, stroke_width=3.8, stroke_opacity=op, buff=0))
            return g

        scene3d = always_redraw(build_3d)
        leg3 = view_caption("Xanh: v₁, v₃ (cơ sở)  ·  Đỏ/Vàng: v₂ = 2v₁, v₄ = ½(v₁−v₃)", color=WHITE, size=21, y=-3.85, w=8.0)
        f3 = pill("Cột chốt 1, 3  ⇒  Cơ sở {v₁, v₃},  dim = 2", MINT, y=-5.05)

        self.play(FadeIn(scene3d, leg3), run_time=1.3)
        self.play(az.animate.set_value(1.45), run_time=10.5, rate_func=linear)
        self.play(show_extra.animate.set_value(0.0), FadeIn(f3), run_time=2.5)
        self.play(az.animate.set_value(2.75), run_time=12.5, rate_func=linear)
        self.wait(6.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Degrees of Freedom — 3x3 Symmetric Matrix & 4-Joint Robot Arm
        # =====================================================================
        chip4 = act_chip(self, "4 · Số chiều = Số bậc tự do", PINK, hold=1.4)

        # Part 4A: 3x3 symmetric matrix glowing grid (6 free vs 3 mirrored)
        cells = VGroup()
        free_idx = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
        mir_idx = [(1, 0), (2, 0), (2, 1)]
        grid_origin = np.array([0.0, 0.85, 0.0])
        sq_map = {}
        for r in range(3):
            for c in range(3):
                pos = grid_origin + np.array([(c - 1) * 1.15, (1 - r) * 1.15, 0.0])
                is_free = (r, c) in free_idx
                col = CYAN if r == c else (GOLD if is_free else TEAL)
                op = 0.42 if is_free else 0.12
                sq = RoundedRectangle(width=0.98, height=0.98, corner_radius=0.14, color=col, fill_color=col, fill_opacity=op, stroke_width=2.6).move_to(pos)
                txt = Text("tự do" if is_free else "khóa", font=SANS, font_size=18, color=WHITE if is_free else TEAL).move_to(pos)
                sq_map[(r, c)] = VGroup(sq, txt)
                cells.add(sq_map[(r, c)])
        f4a = pill("Ma trận đối xứng 3×3:  dim = 6  (không phải 9!)", GOLD, y=-5.05)
        self.play(LaggedStart(*[FadeIn(sq_map[k], scale=0.85) for k in free_idx], lag_ratio=0.15), run_time=2.0)
        self.wait(2.0)
        self.play(LaggedStart(*[FadeIn(sq_map[k], scale=0.85) for k in mir_idx], lag_ratio=0.2), FadeIn(f4a), run_time=1.6)
        self.wait(9.5)
        self.play(FadeOut(cells, f4a), run_time=0.7)

        # Part 4B: 4-link robot arm sliding end-effector along fixed rail
        rail = Line([-3.4, 0.8, 0], [3.4, 0.8, 0], color=GOLD, stroke_width=4.0)
        rail_lbl = view_caption("Đường ray cố định (2 ràng buộc)", color=GOLD, size=21, y=1.35, w=7.0)
        t_arm = ValueTracker(0.0)
        base_pt = np.array([-2.2, -2.0, 0.0])

        def build_arm():
            s = t_arm.get_value()
            # End effector moves smoothly along y = 0.8
            xe = -0.6 + 2.4 * np.sin(s)
            p4 = np.array([xe, 0.8, 0.0])
            # Intermediate joints smoothly bend
            p1 = base_pt + np.array([0.85 * np.cos(1.1 - 0.25 * np.sin(s)), 0.85 * np.sin(1.1 - 0.25 * np.sin(s)), 0.0])
            p2 = p1 + np.array([1.15 * np.cos(0.65 - 0.35 * np.sin(s)), 1.15 * np.sin(0.65 - 0.35 * np.sin(s)), 0.0])
            p3 = 0.5 * (p2 + p4) + np.array([0.0, 0.45 * np.cos(s), 0.0])
            pts = [base_pt, p1, p2, p3, p4]
            g = VGroup()
            for a, b in zip(pts[:-1], pts[1:]):
                g.add(Line(a, b, color=CYAN, stroke_width=7.0))
            for i, p in enumerate(pts):
                g.add(Dot(p, radius=0.14 if i < 4 else 0.18, color=PINK if i < 4 else MINT))
            return g

        arm = always_redraw(build_arm)
        f4b = pill("Robot 4 khớp − 2 ràng buộc = 2 bậc tự do", MINT, y=-5.05)
        self.play(Create(rail), FadeIn(rail_lbl, arm, f4b), run_time=1.3)
        self.play(t_arm.animate.set_value(2 * PI), run_time=15.0, rate_func=linear)
        self.wait(4.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual 4-Slot Quiz (dim P3 = 4 vs 3 vectors)
        # =====================================================================
        chip5 = act_chip(self, "5 · Tự kiểm nhanh trong 5 giây", MINT, hold=1.2)
        q_lbl = view_caption("S = {1, 1 + x, 1 + x + x²} có phải cơ sở của P₃?", color=GOLD, size=24, y=2.55, w=8.0)

        slots = VGroup()
        slot_names = ["1", "x", "x²", "x³"]
        for i, nm in enumerate(slot_names):
            x = -2.4 + i * 1.6
            sbox = DashedVMobject(RoundedRectangle(width=1.35, height=1.8, corner_radius=0.18, color=TEAL, stroke_width=2.5)).move_to([x, 0.1, 0])
            slbl = Text(nm, font=SANS, font_size=26, color=TEAL).move_to([x, -1.2, 0])
            slots.add(VGroup(sbox, slbl))

        cards_in = VGroup()
        for i, txt in enumerate(["1", "1+x", "1+x+x²"]):
            x = -2.4 + i * 1.6
            cb = RoundedRectangle(width=1.28, height=1.65, corner_radius=0.16, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=2.8).move_to([x, 0.1, 0])
            ct = Text(txt, font=SANS, font_size=22, color=WHITE).move_to([x, 0.1, 0])
            cards_in.add(VGroup(cb, ct))

        empty_mark = Text("?", font=SERIF, font_size=64, color=CORAL).move_to([2.4, 0.1, 0])
        f5 = pill("3 < dim P₃ = 4  ⇒  KHÔNG là cơ sở!", CORAL, y=-5.05)

        self.play(FadeIn(q_lbl, slots), run_time=1.2)
        self.wait(3.5)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in cards_in], lag_ratio=0.35), run_time=2.5)
        self.wait(4.0)
        self.play(FadeIn(empty_mark, scale=1.4), FadeIn(f5), run_time=1.2)
        self.play(Indicate(empty_mark, color=CORAL, scale_factor=1.25), run_time=1.4)
        self.wait(14.5)
