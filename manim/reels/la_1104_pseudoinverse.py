"""Reel: Giả nghịch đảo Moore–Penrose — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 11_04)
A_p1 = np.array([[1.0, 1.0], [1.0, 1.0]])
Ap_p1 = np.linalg.pinv(A_p1)
assert np.allclose(Ap_p1, 0.25 * np.ones((2, 2)))
b_p1 = np.array([2.0, 0.0])
x_p1 = Ap_p1 @ b_p1
assert np.allclose(x_p1, [0.5, 0.5])
assert np.isclose(np.linalg.norm(A_p1 @ x_p1 - b_p1), np.sqrt(2.0))

# Exercise 3: x1 + 2x2 + 2x3 = 9 => x+ = (1, 2, 2)
a_row = np.array([[1.0, 2.0, 2.0]])
assert np.allclose(np.linalg.pinv(a_row) @ np.array([9.0]), [1.0, 2.0, 2.0])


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


class Pseudoinverse(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1104)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Giả nghịch đảo A⁺", size=54, colors=[CYAN, GOLD])
        sub = Text("Nghiệm bình phương tối thiểu ngắn nhất", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: VÔ SỐ NGHIỆM x₁ + x₂ = 1 — CHỌN NGHIỆM NGẮN NHẤT (4.6s – 43.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Khi AᵀA suy biến: chọn nghiệm ngắn nhất", color=GOLD, hold=1.0)

        ax1 = Axes(
            x_range=[-1.2, 2.2, 1], y_range=[-1.2, 2.2, 1],
            x_length=5.6, y_length=5.2,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.35, 0])

        # Line of all least-squares solutions: x1 + x2 = 1
        ls_line = Line(ax1.c2p(-0.9, 1.9), ax1.c2p(1.9, -0.9), color=CYAN, stroke_width=3.6)
        lbl_line = Text("Mọi nghiệm x̂: x₁ + x₂ = 1", font=SANS, font_size=20, color=CYAN).move_to(ax1.c2p(1.35, 1.65))

        s_tr = ValueTracker(-0.55)

        def make_shortest():
            s = s_tr.get_value()
            x1, x2 = 0.5 - s, 0.5 + s
            norm_v = np.hypot(x1, x2)
            col = MINT if abs(s) < 0.08 else CORAL
            ar = Arrow(ax1.c2p(0, 0), ax1.c2p(x1, x2), buff=0, color=col, stroke_width=5.0)
            dot = Dot(ax1.c2p(x1, x2), color=GOLD, radius=0.10)
            info = Text(f"x̂ = ({x1:.2f}, {x2:.2f})   |   ‖x̂‖ = {norm_v:.2f}", font=SANS, font_size=22, color=col).move_to([0, 2.65, 0])
            return VGroup(ar, dot, info)

        sh_dyn = always_redraw(make_shortest)
        f1 = pill("x⁺ = A⁺b = (½, ½)  là chân đường vuông góc từ 0!", color=GOLD, y=-5.05, size=22)

        self.play(Create(ax1), Create(ls_line), FadeIn(lbl_line), FadeIn(f1), run_time=1.8)
        self.add(sh_dyn)
        self.wait(4.0)
        self.play(s_tr.animate.set_value(0.85), run_time=10.5, rate_func=smooth)
        self.wait(3.5)
        self.play(s_tr.animate.set_value(0.0), run_time=8.5, rate_func=smooth)
        # Right-angle mark at (0.5, 0.5)
        ra = VMobject().set_points_as_corners([
            ax1.c2p(0.38, 0.38), ax1.c2p(0.50, 0.26), ax1.c2p(0.62, 0.38)
        ]).set_color(GOLD).set_stroke(width=3.0)
        self.play(Create(ra), run_time=0.8)
        self.wait(7.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: HÌNH HỌC SVD CỦA A⁺ = V Σ⁺ Uᵀ (43.0s – 81.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Đảo ngược SVD: A⁺ = V Σ⁺ Uᵀ", color=CYAN, hold=1.0)

        # Two spaces: Row(A) + Null(A) <---> Col(A) + Null(A^T)
        left_b = VGroup(
            RoundedRectangle(width=2.7, height=3.8, corner_radius=0.18, color=CYAN, fill_color="#09151f", fill_opacity=0.88, stroke_width=2.2),
            Text("ℝⁿ", font=SANS, font_size=25, color=CYAN).move_to([0, 1.50, 0]),
            RoundedRectangle(width=2.2, height=1.35, corner_radius=0.14, color=MINT, fill_color=MINT, fill_opacity=0.18, stroke_width=1.8).move_to([0, 0.45, 0]),
            Text("Row(A): v₁…vᵣ", font=SANS, font_size=19, color=MINT).move_to([0, 0.45, 0]),
            RoundedRectangle(width=2.2, height=1.15, corner_radius=0.14, color=CORAL, fill_color=CORAL, fill_opacity=0.15, stroke_width=1.8).move_to([0, -1.05, 0]),
            Text("Null(A): → 0", font=SANS, font_size=19, color=CORAL).move_to([0, -1.05, 0]),
        ).move_to([-2.05, -0.15, 0])

        right_b = VGroup(
            RoundedRectangle(width=2.7, height=3.8, corner_radius=0.18, color=GOLD, fill_color="#09151f", fill_opacity=0.88, stroke_width=2.2),
            Text("ℝᵐ", font=SANS, font_size=25, color=GOLD).move_to([0, 1.50, 0]),
            RoundedRectangle(width=2.2, height=1.35, corner_radius=0.14, color=MINT, fill_color=MINT, fill_opacity=0.18, stroke_width=1.8).move_to([0, 0.45, 0]),
            Text("Col(A): u₁…uᵣ", font=SANS, font_size=19, color=MINT).move_to([0, 0.45, 0]),
            RoundedRectangle(width=2.2, height=1.15, corner_radius=0.14, color=PINK, fill_color=PINK, fill_opacity=0.15, stroke_width=1.8).move_to([0, -1.05, 0]),
            Text("Null(Aᵀ): → 0", font=SANS, font_size=19, color=PINK).move_to([0, -1.05, 0]),
        ).move_to([2.05, -0.15, 0])

        arr_A = Arrow([-0.6, 0.75, 0], [0.6, 0.75, 0], buff=0, color=CYAN, stroke_width=3.6)
        lbl_A = Text("A: σᵢ", font=SANS, font_size=20, color=CYAN).next_to(arr_A, UP, buff=0.1)
        arr_Ap = Arrow([0.6, 0.05, 0], [-0.6, 0.05, 0], buff=0, color=GOLD, stroke_width=3.6)
        lbl_Ap = Text("A⁺: 1/σᵢ", font=SANS, font_size=20, color=GOLD).next_to(arr_Ap, DOWN, buff=0.1)

        f2 = pill("A⁺ = Σᵢ≤r (1/σᵢ) vᵢuᵢᵀ   (đưa Null(Aᵀ) về 0)", color=CYAN, y=-5.05, size=22)

        self.play(FadeIn(left_b), FadeIn(right_b), FadeIn(f2), run_time=1.8)
        self.wait(6.5)
        self.play(GrowArrow(arr_A), FadeIn(lbl_A), run_time=1.4)
        self.wait(6.0)
        self.play(GrowArrow(arr_Ap), FadeIn(lbl_Ap), run_time=1.6)
        self.wait(19.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: PHÉP CHIẾU AA⁺, A⁺A & ĐỊNH LÝ PYTHAGORAS (81.5s – 119.0s)
        # =====================================================================
        c3 = act_chip(self, "3. AA⁺ là phép chiếu & Pythagoras ngắn nhất", color=LAVENDER, hold=1.0)

        # 2D visual: x+ in Row(A), z in Null(A), ||x+ + z||^2 = ||x+||^2 + ||z||^2
        ax3 = Axes(
            x_range=[-0.8, 3.2, 1], y_range=[-0.8, 2.8, 1],
            x_length=5.6, y_length=4.8,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.35, 0])

        x_pl = Arrow(ax3.c2p(0, 0), ax3.c2p(2.0, 0.0), buff=0, color=MINT, stroke_width=5.0)
        t_xp = Text("x⁺ ∈ Row(A)", font=SANS, font_size=21, color=MINT).next_to(ax3.c2p(1.0, 0), DOWN, buff=0.18)

        z_tr = ValueTracker(0.0)

        def make_pyth():
            zv = z_tr.get_value()
            ar_z = Arrow(ax3.c2p(2.0, 0.0), ax3.c2p(2.0, zv), buff=0, color=CORAL, stroke_width=4.2) if zv > 0.05 else VMobject()
            ar_tot = Arrow(ax3.c2p(0, 0), ax3.c2p(2.0, zv), buff=0, color=GOLD, stroke_width=4.5)
            lbl_tot = Text(f"‖x⁺ + z‖² = ‖x⁺‖² + ‖z‖² = {4.0 + zv*zv:.2f}", font=SANS, font_size=22, color=GOLD).move_to([0, 2.65, 0])
            return VGroup(ar_z, ar_tot, lbl_tot)

        p_dyn = always_redraw(make_pyth)
        f3 = pill("AA⁺ = Σ uᵢuᵢᵀ (chiếu Col)   |   A⁺A = Σ vᵢvᵢᵀ (chiếu Row)", color=LAVENDER, y=-5.05, size=20)

        self.play(Create(ax3), GrowArrow(x_pl), FadeIn(t_xp), FadeIn(f3), run_time=1.8)
        self.add(p_dyn)
        self.wait(5.0)
        self.play(z_tr.animate.set_value(2.0), run_time=10.5, rate_func=smooth)
        self.wait(5.5)
        self.play(z_tr.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.wait(5.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: CÁC TRƯỜNG HỢP ĐẶC BIỆT & GRADIENT DESCENT (119.0s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Hạng đầy đủ & Gradient Descent từ 0", color=MINT, hold=1.0)

        cases = [
            ("Hạng cột đủ (m ≥ n)", "A⁺ = (AᵀA)⁻¹Aᵀ  (nghiệm OLS duy nhất)", CYAN, 1.75),
            ("Hạng hàng đủ (m ≤ n)", "A⁺ = Aᵀ(AAᵀ)⁻¹  (nghiệm ngắn nhất)", GOLD, 0.25),
            ("Gradient Descent từ x⁰ = 0", "Mọi bước ∈ Row(A) ⇒ tự hội tụ về A⁺b!", MINT, -1.25),
        ]
        c_grp = VGroup()
        for tit, desc, col, y in cases:
            b = RoundedRectangle(width=6.8, height=1.18, corner_radius=0.18, color=col, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0, y, 0])
            t1 = Text(tit, font=SANS, font_size=22, color=col).move_to([0, y + 0.26, 0])
            t2 = Text(desc, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.26, 0])
            c_grp.add(VGroup(b, t1, t2))

        f4 = pill("pinv cắt cứng 1/σᵢ = 0 khi σᵢ nhỏ; Ridge làm mềm σᵢ/(σᵢ²+λ)", color=MINT, y=-5.05, size=20)

        self.play(FadeIn(f4), run_time=0.8)
        for cg in c_grp:
            self.play(FadeIn(cg, shift=UP * 0.2), run_time=1.4)
            self.wait(8.5)
        self.wait(4.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TỰ KIỂM NHANH (155.5s – 184s)
        # =====================================================================
        c5 = act_chip(self, "5. Tự kiểm: hệ 1 phương trình trong ℝ³", color=GOLD, hold=1.0)

        q5 = RoundedRectangle(width=6.8, height=3.5, corner_radius=0.22, color=CYAN,
                              fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.45, 0])
        qt1 = Text("Tìm nghiệm chuẩn nhỏ nhất của:", font=SANS, font_size=22, color=GOLD).move_to([0, 1.65, 0])
        qt2 = Text("x₁ + 2x₂ + 2x₃ = 9", font=SANS, font_size=30, color=WHITE).move_to([0, 0.85, 0])
        qt3 = Text("aᵀ = [1, 2, 2]   ⇒   ‖a‖² = 1 + 4 + 4 = 9", font=SANS, font_size=22, color=CYAN).move_to([0, -0.05, 0])
        qt4 = Text("(aᵀ)⁺ = a / ‖a‖² = 1/9 (1, 2, 2)ᵀ", font=SANS, font_size=22, color=LAVENDER).move_to([0, -0.82, 0])

        ans5 = pill("x⁺ = (aᵀ)⁺ · 9 = (1, 2, 2)  (chân vuông góc!)", color=MINT, y=-5.05, size=23)

        self.play(FadeIn(q5, qt1, qt2), run_time=1.4)
        self.wait(7.0)
        self.play(FadeIn(qt3, shift=UP * 0.15), run_time=1.2)
        self.wait(5.0)
        self.play(FadeIn(qt4, shift=UP * 0.15), FadeIn(ans5), Indicate(ans5, color=GOLD), run_time=1.4)
        self.wait(10.5)
