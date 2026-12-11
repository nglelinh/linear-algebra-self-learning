"""Reel: Không gian riêng và bội của trị riêng — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 09_03)
A_2I = 2.0 * np.eye(2)
B_sh = np.array([[2.0, 1.0], [0.0, 2.0]])
assert np.linalg.matrix_rank(A_2I - 2.0 * np.eye(2)) == 0  # dim E_2 = 2
assert np.linalg.matrix_rank(B_sh - 2.0 * np.eye(2)) == 1  # dim E_2 = 1

A_3 = np.array([[2.0, 1.0, 1.0], [1.0, 2.0, 1.0], [1.0, 1.0, 2.0]])
assert np.linalg.matrix_rank(A_3 - np.eye(3)) == 1  # dim E_1 = 2
assert np.linalg.matrix_rank(A_3 - 4.0 * np.eye(3)) == 2  # dim E_4 = 1

# Quiz: B = [[1,2,1],[0,1,0],[0,0,1]] -> rank(B - I) = 1 -> dim E_1 = 2
B_qz = np.array([[1.0, 2.0, 1.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
assert np.linalg.matrix_rank(B_qz - np.eye(3)) == 1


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


def iso_proj(v, az=0.62, el=0.40, scale=0.92, origin=np.array([0.0, -0.45, 0.0])):
    ca, sa = np.cos(az), np.sin(az)
    ce, se = np.cos(el), np.sin(el)
    x = -sa * v[0] + ca * v[1]
    y = -se * ca * v[0] - se * sa * v[1] + ce * v[2]
    return origin + np.array([x * scale, y * scale, 0.0])


class EigenspacesAndMultiplicity(Scene):
    def construct(self):
        stars = make_starfield(85, seed=903)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · KHÔNG GIAN RIÊNG & BỘI", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Không Gian Riêng\n& Bội Trị Riêng", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): 2I (all directions!) vs Shear [[2,1],[0,2]] (only x-axis!)
        # =====================================================================
        act_chip(self, "1 · Cùng λ = 2 kép, khác hẳn số hướng riêng!", CYAN, hold=1.4)
        t1 = ValueTracker(0.0)
        cL = np.array([-2.05, -0.35, 0.0])
        cR = np.array([2.05, -0.35, 0.0])

        def build_cmp():
            s = t1.get_value()
            g = VGroup()
            M_L = (1 - s) * np.eye(2) + s * np.array([[1.65, 0.0], [0.0, 1.65]])
            M_R = (1 - s) * np.eye(2) + s * np.array([[1.65, 0.85], [0.0, 1.65]])
            angles = np.linspace(0, 2 * PI, 8, endpoint=False)
            for a in angles:
                v = 0.88 * np.array([np.cos(a), np.sin(a)])
                vL = M_L @ v
                vR = M_R @ v
                g.add(Arrow(cL, cL + [vL[0], vL[1], 0], color=MINT, stroke_width=3.6, buff=0, max_tip_length_to_length_ratio=0.18))
                is_x = abs(np.sin(a)) < 0.05
                g.add(Arrow(cR, cR + [vR[0], vR[1], 0], color=GOLD if is_x else CORAL, stroke_width=4.4 if is_x else 3.2, buff=0, max_tip_length_to_length_ratio=0.18))
            g.add(Text("A = 2I", font=SANS, font_size=24, color=MINT).move_to(cL + UP * 2.25))
            g.add(Text("dim E₂ = 2 (mọi hướng ✓)", font=SANS, font_size=19, color=MINT).move_to(cL + DOWN * 2.15))
            g.add(Text("B = [[2,1],[0,2]]", font=SANS, font_size=22, color=CORAL).move_to(cR + UP * 2.25))
            g.add(Text("dim E₂ = 1 (chỉ trục x)", font=SANS, font_size=19, color=GOLD).move_to(cR + DOWN * 2.15))
            return g

        stage1 = always_redraw(build_cmp)
        f1 = pill("Cùng p(λ) = (λ − 2)²  |  Bội hình học: 2 vs 1!", color=CYAN, y=-5.05, size=22)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(4.5)
        self.play(t1.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(7.5)
        self.play(t1.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.play(t1.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): 3D Eigenspaces of A = I + J: Plane E_1 (dim 2) + Line E_4 (dim 1)
        # =====================================================================
        act_chip(self, "2 · Không gian riêng trong ℝ³: Mặt phẳng + Đường", MINT, hold=1.4)
        az2 = ValueTracker(0.55)
        orig2 = np.array([0.0, -0.45, 0.0])
        b1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2.0)
        b2 = np.array([1.0, 1.0, -2.0]) / np.sqrt(6.0)
        n_dir = np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0)

        def build_3d_eig():
            a = az2.get_value()
            g = VGroup()
            R = 2.35
            corners = [iso_proj(s1 * R * b1 + s2 * R * b2, a, 0.42, 0.94, orig2)
                       for s1, s2 in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
            g.add(Polygon(*corners, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=2.5))
            p0 = iso_proj(np.zeros(3), a, 0.42, 0.94, orig2)
            g.add(Arrow(p0, iso_proj(1.8 * b1, a, 0.42, 0.94, orig2), color=MINT, stroke_width=4.6, buff=0))
            g.add(Arrow(p0, iso_proj(1.8 * b2, a, 0.42, 0.94, orig2), color=MINT, stroke_width=4.6, buff=0))
            g.add(Arrow(p0, iso_proj(2.4 * n_dir, a, 0.42, 0.94, orig2), color=GOLD, stroke_width=5.4, buff=0))
            g.add(Text("E₄ = span{(1,1,1)}  (×4)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.55, 0]))
            g.add(Text("E₁: x₁+x₂+x₃ = 0  (dim = 2)", font=SANS, font_size=21, color=CYAN).move_to([0, -3.55, 0]))
            return g

        stage2 = always_redraw(build_3d_eig)
        f2 = pill("E_λ = Null(A − λI)  |  dim E₁ + dim E₄ = 2 + 1 = 3 ✓", color=MINT, y=-5.05, size=21)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.play(az2.animate.set_value(2.15), run_time=18.0, rate_func=linear)
        self.play(az2.animate.set_value(0.65), run_time=9.0, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Golden Inequality 1 <= geom <= alg (3 cases for am=3)
        # =====================================================================
        act_chip(self, "3 · Bất đẳng thức: 1 ≤ bội hình học ≤ bội đại số", GOLD, hold=1.4)
        c1 = RoundedRectangle(width=6.9, height=1.25, corner_radius=0.18, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 1.75, 0])
        t1_c = Text("2I₃:  am = 3,  gm = 3  (Đủ 3 hướng ✓)", font=SANS, font_size=23, color=MINT).move_to(c1)

        c2 = RoundedRectangle(width=6.9, height=1.25, corner_radius=0.18, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.05, 0])
        t2_c = Text("1 ô trượt:  am = 3,  gm = 2  (Thiếu 1 hướng)", font=SANS, font_size=23, color=CYAN).move_to(c2)

        c3 = RoundedRectangle(width=6.9, height=1.25, corner_radius=0.18, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, -1.65, 0])
        t3_c = Text("2 ô trượt:  am = 3,  gm = 1  (Chỉ 1 đường thẳng)", font=SANS, font_size=23, color=CORAL).move_to(c3)

        f3 = pill("1 ≤ dim E_λ = n − rank(A − λI) ≤ bội đại số", color=GOLD, y=-5.05, size=22)
        self.play(FadeIn(c1, shift=UP * 0.15), FadeIn(t1_c), FadeIn(f3), run_time=1.2)
        self.wait(8.5)
        self.play(FadeIn(c2, shift=UP * 0.15), FadeIn(t2_c), run_time=1.2)
        self.wait(8.5)
        self.play(FadeIn(c3, shift=UP * 0.15), FadeIn(t3_c), run_time=1.2)
        self.wait(13.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Quantum Degeneracy & Zeeman Splitting
        # =====================================================================
        act_chip(self, "4 · Ứng dụng: Tách mức năng lượng Zeeman", LAVENDER, hold=1.4)
        split_tr = ValueTracker(0.0)

        def build_zeeman():
            s = split_tr.get_value()
            g = VGroup()
            # Top non-degenerate level E4
            g.add(Line([-2.6, 1.85, 0], [2.6, 1.85, 0], color=GOLD, stroke_width=5.0))
            g.add(Text("Mức đơn (gm = 1)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.30, 0]))
            # Degenerate level E1 splitting into two levels as B turns on
            dy = 1.05 * s
            g.add(Line([-2.6, -0.85 + dy, 0], [2.6, -0.85 + dy, 0], color=CYAN, stroke_width=5.0))
            g.add(Line([-2.6, -0.85 - dy, 0], [2.6, -0.85 - dy, 0], color=PINK, stroke_width=5.0))
            if s < 0.1:
                g.add(Text("Mức suy biến (gm = 2)", font=SANS, font_size=22, color=CYAN).move_to([0, -0.30, 0]))
            else:
                g.add(Text("Trạng thái +", font=SANS, font_size=20, color=CYAN).move_to([0, -0.85 + dy + 0.38, 0]))
                g.add(Text("Trạng thái −", font=SANS, font_size=20, color=PINK).move_to([0, -0.85 - dy - 0.38, 0]))
            b_lbl = f"Từ trường B = {s:.2f} T  (Phá vỡ đối xứng)" if s > 0.05 else "Từ trường B = 0  (Đối xứng cao)"
            g.add(Text(b_lbl, font=SANS, font_size=22, color=MINT if s > 0.05 else LAVENDER).move_to([0, -3.35, 0]))
            return g

        stage4 = always_redraw(build_zeeman)
        f4 = pill("Mức suy biến (gm > 1) tách vạch trong từ trường!", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(6.0)
        self.play(split_tr.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(7.5)
        self.play(split_tr.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.play(split_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — B = [[1,2,1],[0,1,0],[0,0,1]]
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Tìm bội hình học của λ = 1", PINK, hold=1.4)
        q5 = pill("B − I = [[0, 2, 1], [0, 0, 0], [0, 0, 0]]", color=GOLD, y=1.85, size=23)
        s1 = pill("rank(B − I) = 1   ⇒   dim E₁ = 3 − 1 = 2 ✓", color=CYAN, y=0.15, size=23)
        s2 = pill("2x₂ + x₃ = 0  ⇒  Cơ sở: (1,0,0), (0,1,−2)", color=MINT, y=-1.65, size=22)
        f5 = pill("Bội đại số = 3  |  Bội hình học = 2", color=PINK, y=-5.05, size=24)

        self.play(FadeIn(q5), FadeIn(f5), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(s1, shift=UP * 0.15), run_time=1.2)
        self.wait(7.0)
        self.play(FadeIn(s2, shift=UP * 0.15), run_time=1.2)
        self.wait(11.5)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
