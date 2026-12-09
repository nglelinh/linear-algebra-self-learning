"""Reel: Bình phương tối thiểu bằng QR — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 08_04)
A_ex = np.array([[1.0, 1.0], [1.0, 0.0], [0.0, 1.0]])
b_ex = np.array([1.0, 0.0, 0.0])
q1 = np.array([1.0, 1.0, 0.0]) / np.sqrt(2.0)
q2 = np.array([1.0, -1.0, 2.0]) / np.sqrt(6.0)
Q_ex = np.column_stack([q1, q2])
R_ex = np.array([[np.sqrt(2.0), 1.0 / np.sqrt(2.0)], [0.0, np.sqrt(1.5)]])
assert np.allclose(Q_ex @ R_ex, A_ex)
Qtb = Q_ex.T @ b_ex
x_hat = np.linalg.solve(R_ex, Qtb)
assert np.allclose(x_hat, [1.0 / 3.0, 1.0 / 3.0])
assert np.isclose(np.dot(b_ex, b_ex) - np.dot(Qtb, Qtb), 1.0 / 3.0)

# Centering example: t = 500, 501, 502 -> s = -1, 0, 1
A_raw = np.array([[1.0, 500.0], [1.0, 501.0], [1.0, 502.0]])
A_ctr = np.array([[1.0, -1.0], [1.0, 0.0], [1.0, 1.0]])
assert np.linalg.cond(A_raw) > 500.0 and np.linalg.cond(A_ctr) < 2.0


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


class QRLeastSquares(Scene):
    def construct(self):
        stars = make_starfield(85, seed=804)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · BÌNH PHƯƠNG TỐI THIỂU QR", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giải Bằng QR\nTránh Lập AᵀA", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~38s): 64-bit Precision Digit Meter — QR vs Normal Equations
        # =====================================================================
        act_chip(self, "1 · Lập AᵀA làm bình phương số điều kiện!", CORAL, hold=1.4)
        k_tr = ValueTracker(2.0)  # log10(kappa(A)) from 2 to 10

        def build_meter():
            lk = k_tr.get_value()
            g = VGroup()
            g.add(Text(f"log₁₀ κ(A) = {lk:.1f}   (máy 64-bit: 16 chữ số)", font=SANS, font_size=22, color=GOLD).move_to([0, 2.35, 0]))
            rem_qr = max(0.0, 16.0 - lk)
            rem_ne = max(0.0, 16.0 - 2.0 * lk)
            bar_max = 6.2
            x0 = -bar_max / 2

            # QR bar
            y_qr = 0.65
            g.add(RoundedRectangle(width=bar_max, height=0.88, corner_radius=0.14, color=TEAL, fill_color="#0a1520", fill_opacity=0.8, stroke_width=1.8).move_to([0, y_qr, 0]))
            w_qr = max(0.06, bar_max * (rem_qr / 16.0))
            g.add(RoundedRectangle(width=w_qr, height=0.88, corner_radius=0.14, color=MINT, fill_color=MINT, fill_opacity=0.45, stroke_width=2.6).move_to([x0 + w_qr / 2, y_qr, 0]))
            g.add(Text(f"QR: còn {rem_qr:.1f} / 16 chữ số đúng ✓", font=SANS, font_size=21, color=MINT).move_to([0, y_qr + 0.78, 0]))

            # Normal Eq bar
            y_ne = -1.55
            g.add(RoundedRectangle(width=bar_max, height=0.88, corner_radius=0.14, color=TEAL, fill_color="#0a1520", fill_opacity=0.8, stroke_width=1.8).move_to([0, y_ne, 0]))
            w_ne = max(0.06, bar_max * (rem_ne / 16.0))
            col_ne = CORAL if rem_ne < 2.0 else GOLD
            g.add(RoundedRectangle(width=w_ne, height=0.88, corner_radius=0.14, color=col_ne, fill_color=col_ne, fill_opacity=0.45, stroke_width=2.6).move_to([x0 + w_ne / 2, y_ne, 0]))
            st_ne = "AᵀA: MẤT SẠCH CHÍNH XÁC! ✗" if rem_ne <= 0.1 else f"AᵀA: còn {rem_ne:.1f} / 16 chữ số"
            g.add(Text(st_ne, font=SANS, font_size=21, color=col_ne).move_to([0, y_ne + 0.78, 0]))
            return g

        stage1 = always_redraw(build_meter)
        f1 = pill("κ(AᵀA) = κ(A)²  ⇒  Mất gấp đôi số chữ số!", color=CORAL, y=-5.05, size=23)
        self.play(FadeIn(stage1), FadeIn(f1), run_time=1.0)
        self.wait(5.0)
        self.play(k_tr.animate.set_value(10.0), run_time=13.0, rate_func=smooth)
        self.wait(8.0)
        self.play(k_tr.animate.set_value(5.0), run_time=4.5, rate_func=smooth)
        self.play(k_tr.animate.set_value(10.0), run_time=4.0, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~36s): Algebra Reduction A^T A x = A^T b -> R x = Q^T b
        # =====================================================================
        act_chip(self, "2 · Rút gọn trực tiếp sang Rx̂ = Qᵀb", CYAN, hold=1.4)
        b1 = pill("AᵀA x̂ = Aᵀb", color=LAVENDER, y=1.85, size=28)
        a1 = Arrow([0, 1.30, 0], [0, 0.75, 0], color=GOLD, stroke_width=4.0, buff=0)
        b2 = pill("Rᵀ (QᵀQ) R x̂ = Rᵀ Qᵀ b", color=CYAN, y=0.20, size=25)
        a2 = Arrow([0, -0.35, 0], [0, -0.90, 0], color=GOLD, stroke_width=4.0, buff=0)
        b3 = pill("Rᵀ R x̂ = Rᵀ Qᵀ b   (vì QᵀQ = I)", color=SKY, y=-1.45, size=24)
        a3 = Arrow([0, -2.00, 0], [0, -2.55, 0], color=MINT, stroke_width=4.5, buff=0)
        b4 = pill("R x̂ = Qᵀ b   (hệ tam giác trên!)", color=MINT, y=-3.10, size=26)
        f2 = pill("Không cần lập AᵀA — chỉ xoay trực giao Qᵀb", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(b1), FadeIn(f2), run_time=1.0)
        self.wait(5.0)
        self.play(GrowArrow(a1), FadeIn(b2, shift=DOWN * 0.15), run_time=1.2)
        self.wait(6.0)
        self.play(GrowArrow(a2), FadeIn(b3, shift=DOWN * 0.15), run_time=1.2)
        self.wait(6.0)
        self.play(GrowArrow(a3), FadeIn(b4, shift=DOWN * 0.15), run_time=1.4)
        self.wait(12.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~38s): Worked Example + Pythagoras Residual ||r||² = ||b||² - ||Q^T b||²
        # =====================================================================
        act_chip(self, "3 · Giải ngược & Sai số không cần tính A x̂", MINT, hold=1.4)
        # Top: back-substitution cards
        r2_box = pill("√(3/2) x̂₂ = 1/√6   ⇒   x̂₂ = 1/3", color=MINT, y=1.95, size=23)
        r1_box = pill("√2 x̂₁ + (1/√2)(1/3) = 1/√2   ⇒   x̂₁ = 1/3", color=CYAN, y=0.65, size=22)

        # Bottom: Animated Pythagoras right triangle: ||b||=1, ||Q^T b||=sqrt(2/3), ||r||=sqrt(1/3)
        py_tr = ValueTracker(0.0)
        pA = np.array([-2.0, -3.15, 0.0])

        def build_pyth():
            s = py_tr.get_value()
            g = VGroup()
            sc = 3.2
            pB = pA + np.array([sc * np.sqrt(2.0 / 3.0), 0.0, 0.0])
            pC = pB + np.array([0.0, sc * np.sqrt(1.0 / 3.0), 0.0])
            g.add(Arrow(pA, pC, color=GOLD, stroke_width=5.2, buff=0))
            g.add(Text("‖b‖² = 1", font=SANS, font_size=21, color=GOLD).move_to((pA + pC) / 2 + UP * 0.42 + LEFT * 0.35))
            if s > 0.1:
                pB_s = pA + s * (pB - pA)
                g.add(Arrow(pA, pB_s, color=CYAN, stroke_width=5.0, buff=0))
                if s > 0.8:
                    g.add(Text("‖Qᵀb‖² = 2/3", font=SANS, font_size=21, color=CYAN).move_to((pA + pB) / 2 + DOWN * 0.40))
                    g.add(Arrow(pB, pC, color=CORAL, stroke_width=5.0, buff=0))
                    g.add(Text("‖r‖² = 1/3", font=SANS, font_size=21, color=CORAL).move_to((pB + pC) / 2 + RIGHT * 1.05))
            return g

        stage3 = always_redraw(build_pyth)
        f3 = pill("‖b − A x̂‖² = ‖b‖² − ‖Qᵀb‖² = 1 − 2/3 = 1/3", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(r2_box, shift=UP * 0.15), FadeIn(f3), run_time=1.0)
        self.wait(6.0)
        self.play(FadeIn(r1_box, shift=UP * 0.15), run_time=1.0)
        self.wait(6.0)
        self.play(FadeIn(stage3), run_time=0.8)
        self.play(py_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(13.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~38s): Centering Trick — Near-parallel columns -> Orthogonal!
        # =====================================================================
        act_chip(self, "4 · Mẹo dịch tâm: Kéo góc từ 0° lên 90°", LAVENDER, hold=1.4)
        ang_tr = ValueTracker(0.08)  # radians between columns: 0.08 rad -> pi/2
        orig4 = np.array([-1.65, -2.05, 0.0])

        def build_center():
            th = ang_tr.get_value()
            g = VGroup()
            L = 3.3
            p1 = orig4 + np.array([L, 0.0, 0.0])
            p2 = orig4 + np.array([L * np.cos(th), L * np.sin(th), 0.0])
            ok = th > 1.45
            col = MINT if ok else CORAL
            g.add(Arc(radius=0.85, start_angle=0, angle=th, arc_center=orig4, color=GOLD, stroke_width=3.2))
            g.add(Arrow(orig4, p1, color=CYAN, stroke_width=5.4, buff=0))
            g.add(Arrow(orig4, p2, color=col, stroke_width=5.4, buff=0))
            g.add(Text("cột 1 = (1,1,1)", font=SANS, font_size=21, color=CYAN).move_to(p1 + DOWN * 0.42 + LEFT * 0.5))
            lbl2 = "cột s = (−1,0,1)" if ok else "cột t = (500,501,502)"
            g.add(Text(lbl2, font=SANS, font_size=21, color=col).move_to(p2 + UP * 0.38))
            deg = int(round(np.degrees(th)))
            st = f"Góc = {deg}°  |  Trực giao hoàn hảo ✓" if ok else f"Góc ≈ {deg}°  |  Gần song song ✗"
            g.add(Text(st, font=SANS, font_size=23, color=col).move_to([0, 2.35, 0]))
            return g

        stage4 = always_redraw(build_center)
        f4 = pill("Đổi biến s = t − t̄ giúp giảm mạnh κ(A)!", color=LAVENDER, y=-5.05, size=23)
        self.play(FadeIn(stage4), FadeIn(f4), run_time=1.0)
        self.wait(5.5)
        self.play(ang_tr.animate.set_value(PI / 2), run_time=10.5, rate_func=smooth)
        self.wait(8.0)
        self.play(ang_tr.animate.set_value(0.12), run_time=5.0, rate_func=smooth)
        self.play(ang_tr.animate.set_value(PI / 2), run_time=4.5, rate_func=smooth)
        self.wait(2.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~32s): Quick Self-Check — kappa(A) = 10^6 on 64-bit float
        # =====================================================================
        act_chip(self, "5 · Tự kiểm: κ(A) = 10⁶ mất mấy chữ số?", PINK, hold=1.4)
        q_card = pill("κ(A) = 10⁶  trên máy 64-bit (16 chữ số)", color=GOLD, y=1.85, size=23)
        b_qr = RoundedRectangle(width=6.8, height=1.25, corner_radius=0.20, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, 0.05, 0])
        t_qr = Text("QR: mất 6 chữ số  →  còn ~10 chữ số đúng ✓", font=SANS, font_size=22, color=MINT).move_to(b_qr)
        b_ne = RoundedRectangle(width=6.8, height=1.25, corner_radius=0.20, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.6).move_to([0, -1.75, 0])
        t_ne = Text("AᵀA: κ = 10¹², mất 12  →  chỉ còn ~4 chữ số", font=SANS, font_size=22, color=CORAL).move_to(b_ne)
        f5 = pill("QR (Householder) là lựa chọn mặc định ổn định!", color=PINK, y=-5.05, size=22)

        self.play(FadeIn(q_card), FadeIn(f5), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(b_qr, shift=UP * 0.15), FadeIn(t_qr), run_time=1.2)
        self.wait(6.5)
        self.play(FadeIn(b_ne, shift=UP * 0.15), FadeIn(t_ne), run_time=1.2)
        self.wait(12.0)
        clear_except(self, keep, rt=0.8)
        self.wait(1.0)
