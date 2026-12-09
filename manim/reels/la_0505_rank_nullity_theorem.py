"""Reel: Hạng và định lý hạng – số khuyết — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 05_05)
A = np.array([[1, 2, 3], [2, 4, 6], [1, 0, 1]], dtype=float)
assert np.linalg.matrix_rank(A) == 2
assert np.allclose(A @ np.array([-1, -1, 1]), 0)
assert np.allclose(A.T @ np.array([-2, 1, 0]), 0)
assert np.isclose(np.dot([-2, 1, 0], [1, 2, 5]), 0)
assert not np.isclose(np.dot([-2, 1, 0], [1, 3, 0]), 0)
assert 5 - 4 + 1 == 2


def pill(text, color=GOLD, y=-5.15, size=25):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.4):
    p = pill(label, color=color, y=3.75, size=26)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class RankNullityTheorem(Scene):
    def construct(self):
        stars = make_starfield(85, seed=505)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HẠNG & SỐ KHUYẾT", color=GOLD, size=21, y=6.75, w=8.0)
        title = gradient_serif("Hạng & Số Khuyết:\nBảo Toàn Số Chiều", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37s): 3D Cube smoothly squashing onto 2D Plane Col(A) + Nul(A) -> 0
        # =====================================================================
        chip1 = act_chip(self, "1 · 3D bị ép xuống mặt phẳng 2D", CYAN, hold=1.4)
        t_sq = ValueTracker(0.0)
        az = ValueTracker(0.6)
        c3 = np.array([0.0, -0.35, 0.0])

        # Normalized visual transform: squash along direction d = (-1,-1,1)/sqrt(3)
        d_nul = np.array([-1.0, -1.0, 1.0]) / np.sqrt(3.0)

        def pr(pt):
            x, y, z = pt
            a, e = az.get_value(), 0.42
            x1 = x * np.cos(a) - y * np.sin(a)
            y1 = x * np.sin(a) + y * np.cos(a)
            return c3 + np.array([x1 * 1.45, (z * np.cos(e) - y1 * np.sin(e)) * 1.45, 0.0])

        # Cube vertices & edges
        verts = [np.array([sx, sy, sz], dtype=float) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(verts[i] - verts[j])) == 2]

        def build_squash():
            s = t_sq.get_value()
            g = VGroup()
            # Transform each vertex: remove component along d_nul as s -> 1
            pts = [v - s * np.dot(v, d_nul) * d_nul for v in verts]
            for i, j in edges:
                g.add(Line(pr(pts[i]), pr(pts[j]), color=CYAN, stroke_width=2.6, stroke_opacity=0.85))
            for p in pts:
                g.add(Dot(pr(p), radius=0.08, color=MINT))
            # Nul(A) line shrinking toward origin!
            nul_scale = max(0.02, 1.65 * (1.0 - 0.88 * s))
            g.add(Line(pr(-d_nul * nul_scale), pr(d_nul * nul_scale), color=CORAL, stroke_width=5.0))
            g.add(Dot(pr(np.zeros(3)), radius=0.14, color=GOLD))
            return g

        cube_live = always_redraw(build_squash)
        leg1 = view_caption("Xanh: Col(A) còn 2 chiều  ·  Đỏ: Nul(A) 1 chiều bị ép về 0", color=WHITE, size=21, y=-3.85, w=8.0)
        f1 = pill("rank(A) + dim Nul(A) = n", GOLD, y=-5.05)

        self.play(FadeIn(cube_live, leg1), run_time=1.3)
        self.play(az.animate.set_value(1.2), run_time=4.5, rate_func=linear)
        self.play(t_sq.animate.set_value(1.0), FadeIn(f1), run_time=6.5, rate_func=smooth)
        self.play(az.animate.set_value(2.8), run_time=13.5, rate_func=linear)
        self.wait(6.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~44s): Live Conservation Bar Sweeping rank r for 5 x 7 Matrix
        # =====================================================================
        chip2 = act_chip(self, "2 · Thanh bảo toàn chiều động", MINT, hold=1.4)

        # Top mini visual: 3x3 A -> 2 pivots + 1 free
        lbl_a = view_caption("A (3 × 3):  2 cột chốt  +  1 cột tự do  =  3", color=CYAN, size=23, y=2.55, w=8.0)
        cols3 = VGroup()
        for i, (txt, col) in enumerate([("Cột 1\nchốt", CYAN), ("Cột 2\nchốt", CYAN), ("Cột 3\ntự do", CORAL)]):
            bx = RoundedRectangle(width=2.0, height=1.35, corner_radius=0.18, color=col, fill_color=col, fill_opacity=0.3, stroke_width=2.6).move_to([-2.3 + i * 2.3, 1.35, 0])
            tx = Text(txt, font=SANS, font_size=21, color=WHITE).move_to(bx.get_center())
            cols3.add(VGroup(bx, tx))

        self.play(FadeIn(lbl_a), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cols3], lag_ratio=0.25), run_time=1.8)
        self.wait(5.0)

        # Bottom live conservation bar for 5 x 7 matrix sweeping r from 1 -> 5 -> 3
        lbl_57 = view_caption("Ma trận A cỡ 5 × 7  (m = 5 hàng, n = 7 cột)", color=GOLD, size=23, y=-0.35, w=8.0)
        bar_bg = RoundedRectangle(width=7.4, height=1.15, corner_radius=0.18, color=TEAL, fill_color="#08131b", fill_opacity=0.92, stroke_width=2.2).move_to([0, -1.55, 0])
        r_trk = ValueTracker(1.0)

        def build_bar():
            r_val = r_trk.get_value()
            n_tot = 7.0
            w_tot = 7.16
            w_r = max(0.4, w_tot * (r_val / n_tot))
            w_n = max(0.4, w_tot - w_r)
            br = Rectangle(width=w_r, height=0.88, color=CYAN, fill_color=CYAN, fill_opacity=0.45, stroke_width=2.4)
            br.move_to(bar_bg.get_center()).align_to(bar_bg, LEFT).shift(RIGHT * 0.12)
            bn = Rectangle(width=w_n, height=0.88, color=CORAL, fill_color=CORAL, fill_opacity=0.45, stroke_width=2.4)
            bn.move_to(bar_bg.get_center()).align_to(bar_bg, RIGHT).shift(LEFT * 0.12)
            tr = Text(f"r = {r_val:.1f}", font=SANS, font_size=21, color=WHITE).move_to(br.get_center())
            tn = Text(f"Nul = {n_tot - r_val:.1f}", font=SANS, font_size=21, color=WHITE).move_to(bn.get_center())
            t_left = Text(f"dim Nul(Aᵀ) = 5 − {r_val:.1f} = {5.0 - r_val:.1f}", font=SANS, font_size=23, color=LAVENDER).move_to([0, -2.75, 0])
            return VGroup(br, bn, tr, tn, t_left)

        live_bar = always_redraw(build_bar)
        f2 = pill("r = 3  ⇒  Nul(A) = 4,  Nul(Aᵀ) = 2", MINT, y=-5.05)

        self.play(FadeIn(lbl_57, bar_bg, live_bar), run_time=1.3)
        self.wait(2.5)
        self.play(r_trk.animate.set_value(5.0), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.play(r_trk.animate.set_value(3.0), FadeIn(f2), run_time=4.5, rate_func=smooth)
        self.wait(11.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Animated 4 Fundamental Subspaces Diagram (Strang's Big Picture)
        # =====================================================================
        chip3 = act_chip(self, "3 · Bốn không gian con cơ bản", LAVENDER, hold=1.4)

        # Left side: R^n = Row(A) + Nul(A)
        row_box = RoundedRectangle(width=2.8, height=2.1, corner_radius=0.22, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=2.8).move_to([-2.2, 1.35, 0])
        row_t = Text("Row(A)\ndim = r", font=SANS, font_size=22, color=WHITE).move_to(row_box.get_center())
        nul_box = RoundedRectangle(width=2.8, height=1.8, corner_radius=0.22, color=CORAL, fill_color=CORAL, fill_opacity=0.28, stroke_width=2.8).move_to([-2.2, -1.05, 0])
        nul_t = Text("Nul(A)\ndim = n − r", font=SANS, font_size=22, color=WHITE).move_to(nul_box.get_center())
        lbl_rn = Text("ℝⁿ", font=SERIF, font_size=28, color=GOLD).move_to([-2.2, 2.75, 0])

        # Right side: R^m = Col(A) + Nul(A^T)
        col_box = RoundedRectangle(width=2.8, height=2.1, corner_radius=0.22, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=2.8).move_to([2.2, 1.35, 0])
        col_t = Text("Col(A)\ndim = r", font=SANS, font_size=22, color=WHITE).move_to(col_box.get_center())
        lnul_box = RoundedRectangle(width=2.8, height=1.8, corner_radius=0.22, color=PINK, fill_color=PINK, fill_opacity=0.28, stroke_width=2.8).move_to([2.2, -1.05, 0])
        lnul_t = Text("Nul(Aᵀ)\ndim = m − r", font=SANS, font_size=22, color=WHITE).move_to(lnul_box.get_center())
        lbl_rm = Text("ℝᵐ", font=SERIF, font_size=28, color=GOLD).move_to([2.2, 2.75, 0])

        arr_iso = Arrow([-0.75, 1.35, 0], [0.75, 1.35, 0], color=GOLD, stroke_width=5.0, buff=0)
        arr_iso_t = Text("A (1-1)", font=SANS, font_size=20, color=GOLD).next_to(arr_iso, UP, buff=0.14)
        arr_zero = Arrow([-0.75, -1.05, 0], [0.75, 0.25, 0], color=CORAL, stroke_width=4.0, buff=0)
        dot_z = Dot([0.8, 0.3, 0], radius=0.11, color=GOLD)
        z_lbl = Text("0", font=SANS, font_size=22, color=GOLD).next_to(dot_z, RIGHT, buff=0.12)

        # Animated dots for b=(1,2,5) in Col(A) vs b=(1,3,0) outside
        b_ok_dot = Dot([2.2, 0.92, 0], radius=0.11, color=MINT)
        b_ok_lbl = Text("✓ (1,2,5)", font=SANS, font_size=19, color=MINT).next_to(b_ok_dot, DOWN, buff=0.1)
        b_no_dot = Dot([2.2, -1.55, 0], radius=0.12, color=CORAL)
        b_no_lbl = Text("✗ (1,3,0)", font=SANS, font_size=19, color=CORAL).next_to(b_no_dot, DOWN, buff=0.1)
        f3 = pill("rank(Aᵀ) = rank(A) = r", CYAN, y=-5.05)

        self.play(FadeIn(lbl_rn, row_box, row_t, lbl_rm, col_box, col_t), run_time=1.3)
        self.play(GrowArrow(arr_iso), FadeIn(arr_iso_t), run_time=1.0)
        self.wait(3.5)
        self.play(FadeIn(nul_box, nul_t, lnul_box, lnul_t), GrowArrow(arr_zero), FadeIn(dot_z, z_lbl), run_time=1.5)
        self.wait(5.0)
        self.play(FadeIn(b_ok_dot, b_ok_lbl), run_time=1.0)
        self.wait(4.0)
        self.play(FadeIn(b_no_dot, b_no_lbl, f3), run_time=1.2)
        self.wait(15.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Electrical Network Graph & Kirchhoff Loops (m - n + 1 = 2)
        # =====================================================================
        chip4 = act_chip(self, "4 · Ma trận vuông & Mạch Kirchhoff", PINK, hold=1.4)

        # Glowing 4-node, 5-edge graph (square + diagonal)
        n1 = np.array([-2.1, 1.5, 0.0])
        n2 = np.array([2.1, 1.5, 0.0])
        n3 = np.array([2.1, -1.7, 0.0])
        n4 = np.array([-2.1, -1.7, 0.0])
        nodes = [n1, n2, n3, n4]
        e_list = [(n1, n2), (n2, n3), (n3, n4), (n4, n1), (n1, n3)]

        edges_g = VGroup(*[Line(a, b, color=TEAL, stroke_width=4.5) for a, b in e_list])
        nodes_g = VGroup(*[VGroup(Dot(p, radius=0.22, color=GOLD), Text(f"{i+1}", font=SANS, font_size=20, color="#050508").move_to(p)) for i, p in enumerate(nodes)])

        # Loop 1 (upper triangle 1-2-3-1) and Loop 2 (lower triangle 1-3-4-1)
        loop1 = Polygon(n1, n2, n3, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=5.5)
        loop2 = Polygon(n1, n3, n4, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=5.5)
        l1_t = Text("Vòng 1", font=SANS, font_size=24, color=CYAN).move_to([0.75, 0.45, 0])
        l2_t = Text("Vòng 2", font=SANS, font_size=24, color=PINK).move_to([-0.75, -0.65, 0])

        # Moving glowing current beads along Loop 1 and Loop 2
        bead1 = Dot(n1, radius=0.14, color=CYAN)
        bead2 = Dot(n1, radius=0.14, color=PINK)
        stat4 = view_caption("n = 4 nút  ·  m = 5 dây  ·  rank = n − 1 = 3", color=WHITE, size=22, y=-3.45, w=8.0)
        f4 = pill("Số vòng = m − n + 1 = 5 − 4 + 1 = 2", MINT, y=-5.05)

        self.play(Create(edges_g), FadeIn(nodes_g, stat4), run_time=1.5)
        self.wait(4.0)
        self.play(FadeIn(loop1, l1_t, bead1), run_time=1.0)
        self.play(MoveAlongPath(bead1, loop1), run_time=4.5, rate_func=linear)
        self.play(FadeIn(loop2, l2_t, bead2, f4), run_time=1.0)
        self.play(MoveAlongPath(bead2, loop2), run_time=4.5, rate_func=linear)
        self.play(MoveAlongPath(bead1, loop1), MoveAlongPath(bead2, loop2), run_time=9.0, rate_func=linear)
        self.wait(7.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~28s): Visual Bar Quiz (3 x 5 matrix -> dim Nul A >= 2)
        # =====================================================================
        chip5 = act_chip(self, "5 · Tự kiểm nhanh trong 5 giây", MINT, hold=1.2)
        q_lbl = view_caption("Ma trận A (3 × 5) có thể có dim Nul(A) = 1 không?", color=GOLD, size=24, y=2.55, w=8.0)

        qbg = RoundedRectangle(width=7.4, height=1.25, corner_radius=0.18, color=TEAL, fill_color="#08131b", fill_opacity=0.92, stroke_width=2.2).move_to([0, 0.35, 0])
        wall = DashedLine([0.65, -0.75, 0], [0.65, 1.45, 0], color=GOLD, stroke_width=3.5)
        wall_t = Text("rank tối đa = 3 (chỉ có 3 hàng)", font=SANS, font_size=21, color=GOLD).next_to(wall, UP, buff=0.16)

        qr = ValueTracker(2.0)

        def build_qbar():
            rv = qr.get_value()
            wt = 7.16
            wr = wt * (rv / 5.0)
            wn = wt - wr
            br = Rectangle(width=wr, height=0.95, color=CYAN, fill_color=CYAN, fill_opacity=0.45, stroke_width=2.4)
            br.move_to(qbg.get_center()).align_to(qbg, LEFT).shift(RIGHT * 0.12)
            bn = Rectangle(width=wn, height=0.95, color=CORAL, fill_color=CORAL, fill_opacity=0.45, stroke_width=2.4)
            bn.move_to(qbg.get_center()).align_to(qbg, RIGHT).shift(LEFT * 0.12)
            tr = Text(f"rank = {rv:.0f}", font=SANS, font_size=22, color=WHITE).move_to(br.get_center())
            tn = Text(f"Nul = {5 - rv:.0f}", font=SANS, font_size=22, color=WHITE).move_to(bn.get_center())
            return VGroup(br, bn, tr, tn)

        qbar = always_redraw(build_qbar)
        f5 = pill("rank ≤ 3  ⇒  dim Nul(A) ≥ 2  (KHÔNG THỂ = 1!)", CORAL, y=-5.05)

        self.play(FadeIn(q_lbl, qbg, qbar), run_time=1.3)
        self.wait(4.0)
        self.play(Create(wall), FadeIn(wall_t), run_time=1.0)
        self.play(qr.animate.set_value(3.0), run_time=2.5, rate_func=smooth)
        self.play(FadeIn(f5), Indicate(wall, color=CORAL), run_time=1.4)
        self.wait(20.5)
