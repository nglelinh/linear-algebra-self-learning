"""Reel: Phân rã QR — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 07_06)
A_ex = np.array([[3.0, 0.0], [4.0, 5.0]])
Q_ex = np.array([[0.6, -0.8], [0.8, 0.6]])
R_ex = np.array([[5.0, 4.0], [0.0, 3.0]])
assert np.allclose(Q_ex @ R_ex, A_ex)
assert np.allclose(Q_ex.T @ Q_ex, np.eye(2))
assert np.isclose(abs(np.linalg.det(A_ex)), R_ex[0, 0] * R_ex[1, 1])

b_ex = np.array([3.0, 9.0])
Qtb = Q_ex.T @ b_ex
assert np.allclose(Qtb, [9.0, 3.0])
x_sol = np.linalg.solve(R_ex, Qtb)
assert np.allclose(x_sol, [1.0, 1.0])

# QR eigenvalue iteration on symmetric 2x2
A_eig = np.array([[3.0, 1.0], [1.0, 2.0]])
qr_steps = [A_eig.copy()]
cur = A_eig.copy()
for _ in range(8):
    qk, rk = np.linalg.qr(cur)
    cur = rk @ qk
    qr_steps.append(cur.copy())
eigs_true = np.sort(np.linalg.eigvalsh(A_eig))[::-1]
assert np.allclose(np.diag(qr_steps[-1]), eigs_true, atol=0.05)

# Quiz: R = [[5, 2], [0, 4]] -> ||a1|| = 5, a2.q1 = 2, |det A| = 20
R_qz = np.array([[5.0, 2.0], [0.0, 4.0]])
assert R_qz[0, 0] == 5.0 and R_qz[0, 1] == 2.0 and R_qz[0, 0] * R_qz[1, 1] == 20.0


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


class QRFactorization(Scene):
    def construct(self):
        stars = make_starfield(85, seed=706)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · PHÂN RÃ QR", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Phân Rã QR\nXoay & Tam Giác", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): Splitting A = [[3,0],[4,5]] into Q and R via projection
        # =====================================================================
        act_chip(self, "1 · Tách Q trực chuẩn & R tam giác trên", CYAN, hold=1.4)
        orig1 = np.array([-0.55, -2.15, 0.0])
        sc1 = 0.88
        ax_x = Arrow(orig1 + LEFT * 2.7, orig1 + RIGHT * 4.2, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03)
        ax_y = Arrow(orig1 + DOWN * 1.1, orig1 + UP * 5.0, color=TEAL, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.03)

        a1_pt = orig1 + sc1 * np.array([3.0, 4.0, 0.0])
        a2_pt = orig1 + sc1 * np.array([0.0, 5.0, 0.0])
        q1_pt = orig1 + sc1 * np.array([0.6, 0.8, 0.0]) * 2.0  # scaled x2 visually for clarity, or true 1? Let's use true scale!
        q1_true = orig1 + sc1 * np.array([0.6, 0.8, 0.0])
        q2_true = orig1 + sc1 * np.array([-0.8, 0.6, 0.0])
        proj_pt = orig1 + sc1 * 4.0 * np.array([0.6, 0.8, 0.0])

        arr_a1 = Arrow(orig1, a1_pt, color=GOLD, stroke_width=5.0, buff=0)
        arr_a2 = Arrow(orig1, a2_pt, color=PINK, stroke_width=5.0, buff=0)
        lbl_a1 = Text("a₁=(3,4)", font=SANS, font_size=21, color=GOLD).move_to(a1_pt + RIGHT * 0.85)
        lbl_a2 = Text("a₂=(0,5)", font=SANS, font_size=21, color=PINK).move_to(a2_pt + UP * 0.35 + LEFT * 0.3)

        f1 = pill("A = QR  |  QᵀQ = I  |  R tam giác trên", color=CYAN, y=-5.05, size=23)
        self.play(Create(ax_x), Create(ax_y), FadeIn(f1), run_time=0.9)
        self.play(GrowArrow(arr_a1), FadeIn(lbl_a1), GrowArrow(arr_a2), FadeIn(lbl_a2), run_time=1.6)
        self.wait(4.5)

        # Step 1: normalize a1 -> q1
        arr_q1 = Arrow(orig1, q1_true, color=CYAN, stroke_width=6.2, buff=0, max_tip_length_to_length_ratio=0.28)
        lbl_q1 = Text("q₁", font=SANS, font_size=22, color=CYAN).move_to(q1_true + RIGHT * 0.38 + DOWN * 0.15)
        r11_txt = Text("r₁₁ = 5", font=SANS, font_size=21, color=CYAN).move_to((orig1 + a1_pt) / 2 + RIGHT * 0.72 + DOWN * 0.25)
        self.play(GrowArrow(arr_q1), FadeIn(lbl_q1), FadeIn(r11_txt), run_time=1.8)
        self.wait(4.5)

        # Step 2: project a2 onto q1 -> r12 = 4, perpendicular v2 -> r22 = 3
        drop_line = DashedLine(a2_pt, proj_pt, color=MINT, stroke_width=3.2, dash_length=0.14)
        proj_bar = Line(orig1, proj_pt, color=SKY, stroke_width=6.0)
        r12_txt = Text("r₁₂ = 4", font=SANS, font_size=21, color=SKY).move_to((orig1 + proj_pt) / 2 + LEFT * 0.72 + UP * 0.18)
        r22_txt = Text("r₂₂ = 3", font=SANS, font_size=21, color=MINT).move_to((a2_pt + proj_pt) / 2 + UP * 0.32 + RIGHT * 0.25)
        arr_q2 = Arrow(orig1, q2_true, color=MINT, stroke_width=6.2, buff=0, max_tip_length_to_length_ratio=0.28)
        lbl_q2 = Text("q₂", font=SANS, font_size=22, color=MINT).move_to(q2_true + LEFT * 0.40 + UP * 0.12)

        # Right angle square at proj_pt
        u_q1 = np.array([0.6, 0.8, 0.0])
        u_q2 = np.array([-0.8, 0.6, 0.0])
        sq1 = VMobject(color=MINT, stroke_width=2.4).set_points_as_corners([
            proj_pt - 0.26 * u_q1, proj_pt - 0.26 * u_q1 + 0.26 * u_q2, proj_pt + 0.26 * u_q2
        ])

        self.play(Create(drop_line), Create(proj_bar), Create(sq1), FadeIn(r12_txt), FadeIn(r22_txt), run_time=2.5)
        self.wait(4.5)
        f1b = pill("R = [[5, 4], [0, 3]]  |  Q trực chuẩn", color=GOLD, y=-5.05, size=24)
        self.play(GrowArrow(arr_q2), FadeIn(lbl_q2), ReplacementTransform(f1, f1b), run_time=1.8)
        self.wait(10.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Area = Base * Height (|det A| = r11 * r22 = 15)
        # =====================================================================
        act_chip(self, "2 · Diện tích bất biến: |det A| = r₁₁·r₂₂", MINT, hold=1.4)
        shear = ValueTracker(0.0)
        orig2 = np.array([-1.75, -1.55, 0.0])
        sc2 = 0.82

        def build_shear():
            s = shear.get_value()
            # In (q1, q2) frame: a1 = (5, 0), a2(s) = (4*(1-s), 3)
            p0 = orig2
            p1 = orig2 + sc2 * np.array([5.0, 0.0, 0.0])
            p2 = orig2 + sc2 * np.array([4.0 * (1.0 - s), 3.0, 0.0])
            p3 = p1 + (p2 - p0)
            g = VGroup()
            poly = Polygon(p0, p1, p3, p2, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.6)
            g.add(poly)
            # Base & height arrows
            g.add(Arrow(p0, p1, color=GOLD, stroke_width=5.4, buff=0))
            g.add(Arrow(p0, p2, color=PINK, stroke_width=5.0, buff=0))
            # Altitude line
            alt_foot = orig2 + sc2 * np.array([4.0 * (1.0 - s), 0.0, 0.0])
            g.add(DashedLine(p2, alt_foot, color=MINT, stroke_width=3.0, dash_length=0.14))
            g.add(Text("Đáy r₁₁ = 5", font=SANS, font_size=22, color=GOLD).move_to((p0 + p1) / 2 + DOWN * 0.42))
            g.add(Text("Cao r₂₂ = 3", font=SANS, font_size=22, color=MINT).move_to((p2 + alt_foot) / 2 + LEFT * 1.18))
            g.add(Text("S = 15", font=SANS, font_size=30, color=WHITE).move_to((p0 + p3) / 2))
            return g

        stage2 = always_redraw(build_shear)
        f2 = pill("|det A| = |det Q| · |det R| = r₁₁ · r₂₂ = 15", color=MINT, y=-5.05, size=23)
        self.play(FadeIn(stage2), FadeIn(f2), run_time=1.0)
        self.wait(6.0)
        self.play(shear.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(6.0)
        self.play(shear.animate.set_value(0.0), run_time=6.5, rate_func=smooth)
        self.play(shear.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(2.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Solving Ax = b via Rx = Q^T b (visual pipeline)
        # =====================================================================
        act_chip(self, "3 · Giải hệ Ax = b bằng Rx = Qᵀb", GOLD, hold=1.4)
        rot_t = ValueTracker(0.0)
        orig3 = np.array([0.0, 0.45, 0.0])
        sc3 = 0.28

        # Top visual: rotating b=(3,9) by Q^T (angle = -arctan(4/3)) into Q^T b=(9,3)
        ang_qt = -np.arctan2(4.0, 3.0)

        def build_rot_b():
            s = rot_t.get_value()
            th = s * ang_qt
            c, sn = np.cos(th), np.sin(th)
            bv = np.array([3.0, 9.0])
            rv = np.array([c * bv[0] - sn * bv[1], sn * bv[0] + c * bv[1]])
            g = VGroup()
            r_circ = np.linalg.norm(bv) * sc3
            g.add(Circle(radius=r_circ, color=TEAL, stroke_width=1.8, stroke_opacity=0.45).move_to(orig3))
            g.add(Line(orig3 + LEFT * 3.0, orig3 + RIGHT * 3.0, color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
            g.add(Line(orig3 + DOWN * 1.2, orig3 + UP * 3.0, color=TEAL, stroke_width=1.4, stroke_opacity=0.4))
            pb = orig3 + sc3 * np.array([bv[0], bv[1], 0.0])
            pr = orig3 + sc3 * np.array([rv[0], rv[1], 0.0])
            g.add(Arrow(orig3, pb, color=LAVENDER, stroke_width=3.2, buff=0, stroke_opacity=0.45))
            g.add(Arrow(orig3, pr, color=GOLD, stroke_width=5.4, buff=0))
            lbl = "Qᵀb = (9, 3)" if s > 0.85 else "b = (3, 9)"
            g.add(Text(lbl, font=SANS, font_size=22, color=GOLD).move_to(pr + UP * 0.35 + RIGHT * 0.45))
            return g

        stage3 = always_redraw(build_rot_b)
        # Bottom back-substitution staircase boxes
        b_row2 = RoundedRectangle(width=6.6, height=0.82, corner_radius=0.18, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -2.10, 0])
        t_row2 = Text("3x₂ = 3   ⇒   x₂ = 1", font=SANS, font_size=24, color=MINT).move_to(b_row2)
        b_row1 = RoundedRectangle(width=6.6, height=0.82, corner_radius=0.18, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -3.25, 0])
        t_row1 = Text("5x₁ + 4(1) = 9   ⇒   x₁ = 1", font=SANS, font_size=24, color=CYAN).move_to(b_row1)
        up_arr = Arrow([0, -2.55, 0], [0, -2.80, 0], color=GOLD, stroke_width=4.0, buff=0)

        f3 = pill("Ax = b  ⇔  Rx = Qᵀb", color=GOLD, y=-5.05, size=25)
        self.play(FadeIn(stage3), FadeIn(f3), run_time=1.0)
        self.wait(4.5)
        self.play(rot_t.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(4.0)
        self.play(FadeIn(b_row2, shift=UP * 0.15), FadeIn(t_row2), run_time=1.2)
        self.wait(5.0)
        f3b = pill("Thế ngược: x = (1, 1) — không cần tính A⁻¹", color=MINT, y=-5.05, size=22)
        self.play(FadeIn(up_arr), FadeIn(b_row1, shift=UP * 0.15), FadeIn(t_row1), ReplacementTransform(f3, f3b), run_time=1.4)
        self.wait(11.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): QR Eigenvalue Algorithm live heatmap convergence
        # =====================================================================
        act_chip(self, "4 · Thuật toán QR tìm trị riêng", LAVENDER, hold=1.4)
        it_tr = ValueTracker(0.0)
        cy4 = -0.35

        def build_qr_grid():
            kf = it_tr.get_value()
            i0 = min(int(np.floor(kf)), len(qr_steps) - 1)
            i1 = min(i0 + 1, len(qr_steps) - 1)
            frac = kf - i0
            M = (1 - frac) * qr_steps[i0] + frac * qr_steps[i1]
            g = VGroup()
            cell = 2.15
            gap = 0.22
            xs = [- (cell + gap) / 2, (cell + gap) / 2]
            ys = [cy4 + (cell + gap) / 2, cy4 - (cell + gap) / 2]
            for r in range(2):
                for c in range(2):
                    val = M[r, c]
                    is_diag = (r == c)
                    if is_diag:
                        col = MINT if kf > 5.0 else CYAN
                        op = 0.25 + 0.15 * min(1.0, kf / 6.0)
                    else:
                        mag = min(1.0, abs(val))
                        col = CORAL if mag > 0.15 else TEAL
                        op = 0.08 + 0.35 * mag
                    sq = RoundedRectangle(width=cell, height=cell, corner_radius=0.22,
                                          color=col, fill_color=col, fill_opacity=op, stroke_width=2.8)
                    sq.move_to([xs[c], ys[r], 0])
                    txt = Text(f"{val:.2f}", font=SANS, font_size=34, color=WHITE if is_diag else col).move_to(sq)
                    g.add(sq, txt)
            step_lbl = Text(f"Vòng lặp k = {int(round(kf))}", font=SANS, font_size=24, color=GOLD).move_to([0, cy4 + 2.85, 0])
            eig_lbl = Text("λ₁ ≈ 3.62   |   λ₂ ≈ 1.38", font=SANS, font_size=22, color=MINT).move_to([0, cy4 - 2.95, 0])
            g.add(step_lbl, eig_lbl)
            return g

        stage4 = always_redraw(build_qr_grid)
        f4 = pill("Aₖ = QₖRₖ  →  Aₖ₊₁ = RₖQₖ  →  Trị riêng", color=LAVENDER, y=-5.05, size=22)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(5.0)
        self.play(it_tr.animate.set_value(8.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — Read geometry directly from R
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: Đọc nhanh từ ma trận R", PINK, hold=1.4)
        orig5 = np.array([-2.1, -0.55, 0.0])
        sc5 = 0.72
        p0 = orig5
        p1 = orig5 + sc5 * np.array([5.0, 0.0, 0.0])
        p2 = orig5 + sc5 * np.array([2.0, 4.0, 0.0])
        p3 = p1 + (p2 - p0)
        foot = orig5 + sc5 * np.array([2.0, 0.0, 0.0])

        poly5 = Polygon(p0, p1, p3, p2, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=2.8)
        arr1 = Arrow(p0, p1, color=GOLD, stroke_width=5.2, buff=0)
        arr2 = Arrow(p0, p2, color=PINK, stroke_width=5.0, buff=0)
        alt5 = DashedLine(p2, foot, color=MINT, stroke_width=3.0, dash_length=0.14)
        l_r11 = Text("r₁₁ = 5 = ‖a₁‖", font=SANS, font_size=21, color=GOLD).move_to((p0 + p1) / 2 + DOWN * 0.42)
        l_r12 = Text("r₁₂ = 2", font=SANS, font_size=20, color=CYAN).move_to((p0 + foot) / 2 + UP * 0.30)
        l_r22 = Text("r₂₂ = 4", font=SANS, font_size=20, color=MINT).move_to((p2 + foot) / 2 + RIGHT * 0.75)

        r_pill = pill("R = [[5, 2], [0, 4]]", color=LAVENDER, y=-3.45, size=26)
        f5 = pill("Không cần nhân QR — đọc ngay từ R!", color=PINK, y=-5.05, size=23)

        self.play(FadeIn(r_pill), FadeIn(f5), Create(poly5), GrowArrow(arr1), GrowArrow(arr2), run_time=1.6)
        self.wait(5.0)
        self.play(FadeIn(l_r11), run_time=1.0)
        self.wait(4.5)
        self.play(Create(alt5), FadeIn(l_r12), FadeIn(l_r22), run_time=1.4)
        self.wait(5.0)
        f5b = pill("‖a₁‖ = 5  |  a₂·q₁ = 2  |  |det A| = 20", color=MINT, y=-5.05, size=23)
        area_lbl = Text("S = 5 × 4 = 20", font=SANS, font_size=26, color=WHITE).move_to((p0 + p3) / 2)
        self.play(FadeIn(area_lbl), ReplacementTransform(f5, f5b), run_time=1.2)
        self.wait(9.0)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
