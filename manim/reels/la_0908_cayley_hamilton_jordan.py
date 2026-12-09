"""Reel: Định lý Cayley–Hamilton và dạng Jordan — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 09_08)
A_ch = np.array([[4.0, 1.0], [2.0, 3.0]])
assert np.allclose(A_ch @ A_ch - 7 * A_ch + 10 * np.eye(2), np.zeros((2, 2)))
A_inv = (7 * np.eye(2) - A_ch) / 10.0
assert np.allclose(A_ch @ A_inv, np.eye(2))
assert np.allclose(np.linalg.matrix_power(A_ch, 3), 39 * A_ch - 70 * np.eye(2))

# Jordan block J = 2I + N
J2 = np.array([[2.0, 1.0], [0.0, 2.0]])
N2 = np.array([[0.0, 1.0], [0.0, 0.0]])
assert np.allclose(N2 @ N2, np.zeros((2, 2)))
for k in [1, 2, 3, 5]:
    assert np.allclose(np.linalg.matrix_power(J2, k), [[2**k, k * 2**(k-1)], [0, 2**k]])

# Example 2: A_j = [[3, 1], [-1, 1]], P = [[1, 1], [-1, 0]]
A_j = np.array([[3.0, 1.0], [-1.0, 1.0]])
P_j = np.array([[1.0, 1.0], [-1.0, 0.0]])
assert np.allclose(A_j @ P_j, P_j @ J2)


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


def mat_card(title, rows, color=CYAN, width=2.45):
    bg = RoundedRectangle(width=width, height=1.65, corner_radius=0.16, color=color,
                          fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2)
    hd = Text(title, font=SANS, font_size=21, color=color).move_to([0, 0.52, 0])
    r0 = Text(rows[0], font=SANS, font_size=24, color=WHITE).move_to([0, 0.02, 0])
    r1 = Text(rows[1], font=SANS, font_size=24, color=WHITE).move_to([0, -0.45, 0])
    return VGroup(bg, hd, r0, r1)


class CayleyHamiltonJordan(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=908)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Cayley–Hamilton & Jordan", size=50, colors=[GOLD, CYAN])
        sub = Text("Ma trận tự triệt tiêu & dạng gần chéo", font=SANS, font_size=27, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: CAYLEY-HAMILTON p(A) = 0 (4.6s – 41.5s)
        # =====================================================================
        c1 = act_chip(self, "1. Định lý Cayley–Hamilton: p(A) = 0", color=GOLD, hold=1.0)

        mA = mat_card("A", ["4   1", "2   3"], color=CYAN, width=2.2).move_to([-2.3, 1.75, 0])
        p_txt = Text("p(λ) = λ² − 7λ + 10", font=SANS, font_size=28, color=GOLD).move_to([1.3, 1.75, 0])

        self.play(FadeIn(mA), FadeIn(p_txt), run_time=1.4)
        self.wait(4.5)

        # Three matrix cards combining to 0
        c_a2 = mat_card("A²", ["18   7", "14  11"], color=CYAN, width=2.15).move_to([-2.55, -0.65, 0])
        c_7a = mat_card("−7A", ["−28  −7", "−14 −21"], color=PINK, width=2.25).move_to([0.0, -0.65, 0])
        c_10 = mat_card("+10I", ["10   0", " 0  10"], color=MINT, width=2.15).move_to([2.55, -0.65, 0])
        zero_card = mat_card("p(A)", ["0   0", "0   0"], color=GOLD, width=2.6).move_to([0, -2.95, 0])

        f1 = pill("A² − 7A + 10I = 0   (p(A) = P p(D) P⁻¹ = 0)", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(c_a2, shift=UP * 0.2), FadeIn(c_7a, shift=UP * 0.2), FadeIn(c_10, shift=UP * 0.2), run_time=1.6)
        self.wait(5.5)

        # Animated merge into zero matrix
        arrows = VGroup(
            Arrow(c_a2.get_bottom(), zero_card.get_top() + LEFT * 0.5, buff=0.12, color=CYAN, stroke_width=2.6),
            Arrow(c_7a.get_bottom(), zero_card.get_top(), buff=0.12, color=PINK, stroke_width=2.6),
            Arrow(c_10.get_bottom(), zero_card.get_top() + RIGHT * 0.5, buff=0.12, color=MINT, stroke_width=2.6),
        )
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), FadeIn(zero_card, scale=0.8), run_time=1.6)
        self.play(Indicate(zero_card, color=GOLD, scale_factor=1.15), FadeIn(f1), run_time=1.4)
        self.wait(16.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: HẠ BẬC LUỸ THỪA & NGHỊCH ĐẢO (41.5s – 78.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Tính nhanh A⁻¹ và hạ bậc Aᵏ", color=CYAN, hold=1.0)

        # Left branch: A^-1, Right branch: A^3
        root = pill("A² = 7A − 10I", color=GOLD, y=2.15, size=27)

        b_inv = VGroup(
            RoundedRectangle(width=3.35, height=3.6, corner_radius=0.2, color=MINT,
                             fill_color="#09151f", fill_opacity=0.88, stroke_width=2.2),
            Text("Nghịch đảo A⁻¹", font=SANS, font_size=23, color=MINT).move_to([0, 1.35, 0]),
            Text("Nhân hai vế với A⁻¹", font=SANS, font_size=19, color="#b8d0e0").move_to([0, 0.72, 0]),
            Text("A⁻¹ = (7I − A) / 10", font=SANS, font_size=21, color=GOLD).move_to([0, 0.08, 0]),
            Text("0.1 × [  3  −1 ]", font=SANS, font_size=22, color=WHITE).move_to([0, -0.68, 0]),
            Text("      [ −2   4 ]", font=SANS, font_size=22, color=WHITE).move_to([0, -1.12, 0]),
        ).move_to([-1.9, -1.15, 0])

        b_pow = VGroup(
            RoundedRectangle(width=3.35, height=3.6, corner_radius=0.2, color=CYAN,
                             fill_color="#09151f", fill_opacity=0.88, stroke_width=2.2),
            Text("Hạ bậc luỹ thừa A³", font=SANS, font_size=23, color=CYAN).move_to([0, 1.35, 0]),
            Text("A³ = 7A² − 10A", font=SANS, font_size=21, color="#b8d0e0").move_to([0, 0.68, 0]),
            Text("= 7(7A − 10I) − 10A", font=SANS, font_size=19, color=LAVENDER).move_to([0, 0.02, 0]),
            Text("A³ = 39A − 70I", font=SANS, font_size=24, color=GOLD).move_to([0, -0.78, 0]),
            Text("Mọi Aᵏ = αₖA + βₖI", font=SANS, font_size=19, color=MINT).move_to([0, -1.35, 0]),
        ).move_to([1.9, -1.15, 0])

        arr_l = Arrow(root.get_bottom() + LEFT * 0.6, b_inv.get_top(), buff=0.14, color=MINT, stroke_width=2.8)
        arr_r = Arrow(root.get_bottom() + RIGHT * 0.6, b_pow.get_top(), buff=0.14, color=CYAN, stroke_width=2.8)
        f2 = pill("Rút gọn Aᵏ về bậc ≤ n − 1  (tối ưu O(log k))", color=CYAN, y=-5.05, size=22)

        self.play(FadeIn(root, scale=0.9), run_time=1.0)
        self.wait(3.5)
        self.play(GrowArrow(arr_l), FadeIn(b_inv, shift=UP * 0.2), run_time=1.6)
        self.wait(9.5)
        self.play(GrowArrow(arr_r), FadeIn(b_pow, shift=UP * 0.2), FadeIn(f2), run_time=1.6)
        self.wait(16.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: KHỐI JORDAN J = 2I + N (78.5s – 117.0s)
        # =====================================================================
        c3 = act_chip(self, "3. Khối Jordan: co giãn 2I + trượt N", color=PINK, hold=1.0)

        ax3 = Axes(
            x_range=[-3.5, 3.5, 1], y_range=[-3.0, 3.0, 1],
            x_length=6.4, y_length=5.2,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        s_tr = ValueTracker(0.0)  # 0 -> 1: scale by 2I; 1 -> 2: add shear N

        def make_jordan_grid():
            s = s_tr.get_value()
            scale_f = 1.0 + min(s, 1.0) * 1.0      # 1 -> 2
            shear_f = max(s - 1.0, 0.0) * 1.0      # 0 -> 1
            M = np.array([[scale_f, shear_f], [0.0, scale_f]])
            g = VGroup()
            # Transformed unit square [-0.8, 0.8]^2
            sq = np.array([[-0.8, -0.8], [0.8, -0.8], [0.8, 0.8], [-0.8, 0.8], [-0.8, -0.8]]).T
            tsq = M @ sq
            poly = VMobject().set_points_as_corners([ax3.c2p(tsq[0, i], tsq[1, i]) for i in range(5)])
            poly.set_color(PINK).set_fill(PINK, opacity=0.22).set_stroke(width=3.6)
            g.add(poly)
            # Eigenvector e1 (stays on x-axis) vs e2 (shears!)
            v1 = M @ np.array([1.0, 0.0])
            v2 = M @ np.array([0.0, 1.0])
            g.add(Arrow(ax3.c2p(0, 0), ax3.c2p(v1[0], v1[1]), buff=0, color=GOLD, stroke_width=4.5))
            g.add(Arrow(ax3.c2p(0, 0), ax3.c2p(v2[0], v2[1]), buff=0, color=CYAN, stroke_width=4.5))
            lbl = Text(f"Co giãn {scale_f:.2f}I  +  Trượt {shear_f:.2f}N", font=SANS, font_size=23, color=GOLD).move_to([0, 2.55, 0])
            g.add(lbl)
            return g

        j_dyn = always_redraw(make_jordan_grid)
        e1_tag = Text("Chỉ 1 hướng riêng (1, 0)", font=SANS, font_size=20, color=GOLD).move_to([1.95, -0.95, 0])
        f3 = pill("J = [2  1; 0  2] = 2I + N   (N² = 0)", color=PINK, y=-5.05, size=24)

        self.play(Create(ax3), FadeIn(f3), run_time=1.4)
        self.add(j_dyn)
        self.wait(4.0)
        # First scale 2I
        self.play(s_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(4.0)
        # Then shear +N
        self.play(s_tr.animate.set_value(2.0), FadeIn(e1_tag), run_time=10.0, rate_func=smooth)
        self.wait(7.8)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: LUỸ THỪA Jᵏ VÀ DẤU HIỆU t·e⁻ᵗ (117.0s – 154.0s)
        # =====================================================================
        c4 = act_chip(self, "4. Vì sao xuất hiện thừa số k và t·e⁻ᵗ?", color=TEAL, hold=1.0)

        top_eq = pill("Jᵏ = 2ᵏI + k·2ᵏ⁻¹N    |    eᵗᴶ = e²ᵗ(I + tN)", color=LAVENDER, y=2.25, size=22)

        ax4 = Axes(
            x_range=[0, 5.5, 1], y_range=[0, 1.15, 0.5],
            x_length=6.4, y_length=3.7,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -1.05, 0])
        ax4_x = Text("t", font=SANS, font_size=20, color="#8fa8b8").next_to(ax4.x_axis, RIGHT, buff=0.12)

        t4 = ValueTracker(0.05)

        def make_te_curves():
            tm = t4.get_value()
            ts = np.linspace(0, tm, 70)
            p_exp = [ax4.c2p(s, np.exp(-s)) for s in ts]
            p_jor = [ax4.c2p(s, s * np.exp(-s)) for s in ts]
            c_e = VMobject().set_points_as_corners(p_exp).set_color(CYAN).set_stroke(width=3.6)
            c_j = VMobject().set_points_as_corners(p_jor).set_color(GOLD).set_stroke(width=4.2)
            de = Dot(p_exp[-1], color=CYAN, radius=0.09)
            dj = Dot(p_jor[-1], color=GOLD, radius=0.10)
            return VGroup(c_e, c_j, de, dj)

        te_dyn = always_redraw(make_te_curves)
        lg1 = Text("e⁻ᵗ (chéo hóa được)", font=SANS, font_size=20, color=CYAN).move_to([1.7, 0.55, 0])
        lg2 = Text("t·e⁻ᵗ (khối Jordan)", font=SANS, font_size=20, color=GOLD).move_to([1.7, 0.12, 0])
        f4 = pill("N² = 0 cắt cụt khai triển chỉ còn 2 số hạng", color=TEAL, y=-5.05, size=23)

        self.play(FadeIn(top_eq), Create(ax4), FadeIn(ax4_x), FadeIn(lg1), FadeIn(lg2), FadeIn(f4), run_time=1.8)
        self.add(te_dyn)
        self.wait(4.5)
        self.play(t4.animate.set_value(1.0), run_time=8.0, rate_func=linear)
        pk = Dot(ax4.c2p(1.0, np.exp(-1)), color=CORAL, radius=0.12)
        pk_t = Text("Đỉnh t = 1", font=SANS, font_size=20, color=CORAL).next_to(pk, UP, buff=0.15)
        self.play(GrowFromCenter(pk), FadeIn(pk_t), run_time=0.8)
        self.play(t4.animate.set_value(5.3), run_time=11.0, rate_func=linear)
        self.wait(8.1)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: CƠ SỞ JORDAN & TỰ KIỂM (154.0s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Cơ sở Jordan & phân hoạch khối", color=MINT, hold=1.0)

        # Chain diagram: v2 --(A - 2I)--> v1 --(A - 2I)--> 0
        n_v2 = RoundedRectangle(width=2.1, height=1.05, corner_radius=0.16, color=CYAN,
                                fill_color="#09151f", fill_opacity=0.9, stroke_width=2.4).move_to([-2.4, 1.55, 0])
        t_v2 = Text("v₂ = (1, 0)", font=SANS, font_size=22, color=CYAN).move_to(n_v2)

        n_v1 = RoundedRectangle(width=2.2, height=1.05, corner_radius=0.16, color=GOLD,
                                fill_color="#09151f", fill_opacity=0.9, stroke_width=2.4).move_to([0.2, 1.55, 0])
        t_v1 = Text("v₁ = (1, −1)", font=SANS, font_size=22, color=GOLD).move_to(n_v1)

        n_0 = Circle(radius=0.45, color=MINT, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.4).move_to([2.65, 1.55, 0])
        t_0 = Text("0", font=SANS, font_size=26, color=MINT).move_to(n_0)

        ar1 = Arrow(n_v2.get_right(), n_v1.get_left(), buff=0.08, color=PINK, stroke_width=3.0)
        ar2 = Arrow(n_v1.get_right(), n_0.get_left(), buff=0.08, color=PINK, stroke_width=3.0)
        op1 = Text("A−2I", font=SANS, font_size=17, color=PINK).next_to(ar1, UP, buff=0.08)
        op2 = Text("A−2I", font=SANS, font_size=17, color=PINK).next_to(ar2, UP, buff=0.08)

        self.play(FadeIn(n_v2, t_v2), GrowArrow(ar1), FadeIn(op1), FadeIn(n_v1, t_v1),
                  GrowArrow(ar2), FadeIn(op2), FadeIn(n_0, t_0), run_time=2.0)
        self.wait(6.5)

        # Self-check: 5 partitions of 4 for (λ - 2)^4
        q_txt = Text("p(λ) = (λ − 2)⁴  có bao nhiêu dạng Jordan?", font=SANS, font_size=23, color=GOLD).move_to([0, -0.25, 0])
        self.play(FadeIn(q_txt), run_time=0.8)
        self.wait(4.5)

        parts = [
            ("4", "1 khối  (gm = 1)", CORAL),
            ("3 + 1", "2 khối  (gm = 2)", PINK),
            ("2 + 2", "2 khối  (gm = 2)", LAVENDER),
            ("2 + 1 + 1", "3 khối  (gm = 3)", CYAN),
            ("1+1+1+1", "Chéo hóa được!", MINT),
        ]
        p_group = VGroup()
        for i, (pt, desc, col) in enumerate(parts):
            y = -1.15 - i * 0.62
            row = VGroup(
                Text(pt, font=SANS, font_size=22, color=col).move_to([-1.65, y, 0]),
                Text("→   " + desc, font=SANS, font_size=21, color=WHITE).move_to([1.05, y, 0]),
            )
            p_group.add(row)
        f5 = pill("5 phân hoạch của 4  →  5 dạng Jordan khác nhau!", color=MINT, y=-5.05, size=22)

        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in p_group], lag_ratio=0.22), FadeIn(f5), run_time=2.8)
        self.wait(12.5)
