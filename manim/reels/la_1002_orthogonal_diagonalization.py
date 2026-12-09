"""Reel: Chéo hoá trực giao — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 10_02)
A_od = np.array([[2.0, 1.0], [1.0, 2.0]])
q1 = np.array([1.0, 1.0]) / np.sqrt(2)
q2 = np.array([1.0, -1.0]) / np.sqrt(2)
Q = np.column_stack([q1, q2])
Lam = np.diag([3.0, 1.0])
assert np.allclose(Q @ Q.T, np.eye(2))
assert np.allclose(Q @ Lam @ Q.T, A_od)

P1 = np.outer(q1, q1)
P2 = np.outer(q2, q2)
assert np.allclose(P1 @ P1, P1) and np.allclose(P2 @ P2, P2)
assert np.allclose(P1 @ P2, np.zeros((2, 2)))
assert np.allclose(3.0 * P1 + 1.0 * P2, A_od)
assert np.allclose(P1 + P2, np.eye(2))

sqrtA = np.sqrt(3.0) * P1 + 1.0 * P2
assert np.allclose(sqrtA @ sqrtA, A_od)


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


class OrthogonalDiagonalization(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1002)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Chéo hoá trực giao", size=54, colors=[CYAN, GOLD])
        sub = Text("A = QΛQᵀ  và  phân tích phổ", font=SANS, font_size=28, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: BA BƯỚC HÌNH HỌC Qᵀ → Λ → Q (4.6s – 43.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Xoay — Kéo dãn — Xoay trả về", color=CYAN, hold=1.0)

        ax1 = Axes(
            x_range=[-3.6, 3.6, 1], y_range=[-3.6, 3.6, 1],
            x_length=5.8, y_length=5.8,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        # Stage tracker: 0->1 rotate by -45° (Q^T), 1->2 scale (3, 1), 2->3 rotate by +45° (Q)
        st = ValueTracker(0.0)
        thetas = np.linspace(0, 2 * np.pi, 64)
        base_circ = np.vstack([0.9 * np.cos(thetas), 0.9 * np.sin(thetas)])
        x_vec0 = np.array([0.9, 0.25])

        def rot(ang):
            c, s = np.cos(ang), np.sin(ang)
            return np.array([[c, -s], [s, c]])

        def make_3step():
            s = st.get_value()
            if s <= 1.0:
                M = rot(-np.pi / 4 * s)
                lbl_s, col = "Bước 1: Qᵀx  (xoay −45° về trục chính)", CYAN
            elif s <= 2.0:
                u = s - 1.0
                S = np.diag([1.0 + 2.0 * u, 1.0])
                M = S @ rot(-np.pi / 4)
                lbl_s, col = "Bước 2: Λ(Qᵀx)  (kéo dãn 3× theo trục 1)", GOLD
            else:
                u = s - 2.0
                M = rot(np.pi / 4 * u) @ np.diag([3.0, 1.0]) @ rot(-np.pi / 4)
                lbl_s, col = "Bước 3: Q(ΛQᵀx)  (xoay +45° trả lại)", MINT

            pts = M @ base_circ
            poly = VMobject().set_points_as_corners([ax1.c2p(pts[0, i], pts[1, i]) for i in range(len(thetas))])
            poly.set_color(col).set_fill(col, opacity=0.22).set_stroke(width=3.6)
            xv = M @ x_vec0
            ar = Arrow(ax1.c2p(0, 0), ax1.c2p(xv[0], xv[1]), buff=0, color=PINK, stroke_width=5.0)
            bdg = Text(lbl_s, font=SANS, font_size=21, color=col).move_to([0, 2.75, 0])
            return VGroup(poly, ar, bdg)

        step_dyn = always_redraw(make_3step)
        f1 = pill("Ax = Q (Λ (Qᵀx))   với   Q⁻¹ = Qᵀ miễn phí!", color=GOLD, y=-5.05, size=23)

        self.play(Create(ax1), FadeIn(f1), run_time=1.4)
        self.add(step_dyn)
        self.wait(3.0)
        self.play(st.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(2.5)
        self.play(st.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        self.wait(2.5)
        self.play(st.animate.set_value(3.0), run_time=8.5, rate_func=smooth)
        self.wait(3.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: PHÂN TÍCH PHỔ A = λ₁ q₁q₁ᵀ + λ₂ q₂q₂ᵀ (43.0s – 82.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Phân tích phổ: tổng các phép chiếu", color=GOLD, hold=1.0)

        ax2 = Axes(
            x_range=[-1.2, 4.2, 1], y_range=[-1.5, 3.8, 1],
            x_length=5.8, y_length=5.6,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        # Principal axes lines q1 (45°), q2 (-45°)
        l1 = DashedLine(ax2.c2p(-1.0, -1.0), ax2.c2p(3.6, 3.6), color=GOLD, stroke_width=2.2)
        l2 = DashedLine(ax2.c2p(-1.0, 1.0), ax2.c2p(1.4, -1.4), color=CYAN, stroke_width=2.2)

        x_v = np.array([1.4, 0.4])
        p1_v = P1 @ x_v
        p2_v = P2 @ x_v
        s1_v = 3.0 * p1_v
        s2_v = 1.0 * p2_v
        ax_v = s1_v + s2_v

        ar_x = Arrow(ax2.c2p(0, 0), ax2.c2p(x_v[0], x_v[1]), buff=0, color=WHITE, stroke_width=4.5)
        tx = Text("x", font=SANS, font_size=24, color=WHITE).next_to(ax2.c2p(x_v[0], x_v[1]), RIGHT, buff=0.12)

        ar_p1 = Arrow(ax2.c2p(0, 0), ax2.c2p(p1_v[0], p1_v[1]), buff=0, color=GOLD, stroke_width=4.2)
        ar_p2 = Arrow(ax2.c2p(0, 0), ax2.c2p(p2_v[0], p2_v[1]), buff=0, color=CYAN, stroke_width=4.2)
        d1 = DashedLine(ax2.c2p(x_v[0], x_v[1]), ax2.c2p(p1_v[0], p1_v[1]), color=GOLD, stroke_width=1.8)
        d2 = DashedLine(ax2.c2p(x_v[0], x_v[1]), ax2.c2p(p2_v[0], p2_v[1]), color=CYAN, stroke_width=1.8)

        f2 = pill("A = 3 q₁q₁ᵀ + 1 q₂q₂ᵀ   (mỗi qᵢqᵢᵀ là phép chiếu)", color=GOLD, y=-5.05, size=22)

        self.play(Create(ax2), Create(l1), Create(l2), GrowArrow(ar_x), FadeIn(tx), FadeIn(f2), run_time=1.8)
        self.wait(4.5)

        # Project x onto q1, q2
        self.play(Create(d1), Create(d2), GrowArrow(ar_p1), GrowArrow(ar_p2), run_time=2.0)
        tp1 = Text("q₁q₁ᵀx", font=SANS, font_size=20, color=GOLD).next_to(ax2.c2p(p1_v[0], p1_v[1]), UL, buff=0.1)
        tp2 = Text("q₂q₂ᵀx", font=SANS, font_size=20, color=CYAN).next_to(ax2.c2p(p2_v[0], p2_v[1]), DOWN, buff=0.1)
        self.play(FadeIn(tp1), FadeIn(tp2), run_time=0.8)
        self.wait(5.0)

        # Stretch p1 by λ1 = 3
        ar_s1 = Arrow(ax2.c2p(0, 0), ax2.c2p(s1_v[0], s1_v[1]), buff=0, color=GOLD, stroke_width=5.0)
        ts1 = Text("3 q₁q₁ᵀx", font=SANS, font_size=21, color=GOLD).next_to(ax2.c2p(s1_v[0], s1_v[1]), UL, buff=0.12)
        self.play(ReplacementTransform(ar_p1, ar_s1), ReplacementTransform(tp1, ts1), run_time=2.2)
        self.wait(4.0)

        # Sum by parallelogram to get Ax
        par1 = DashedLine(ax2.c2p(s1_v[0], s1_v[1]), ax2.c2p(ax_v[0], ax_v[1]), color=CYAN, stroke_width=2.0)
        par2 = DashedLine(ax2.c2p(s2_v[0], s2_v[1]), ax2.c2p(ax_v[0], ax_v[1]), color=GOLD, stroke_width=2.0)
        ar_ax = Arrow(ax2.c2p(0, 0), ax2.c2p(ax_v[0], ax_v[1]), buff=0, color=MINT, stroke_width=5.5)
        tax = Text("Ax", font=SANS, font_size=26, color=MINT).next_to(ax2.c2p(ax_v[0], ax_v[1]), RIGHT, buff=0.12)
        self.play(Create(par1), Create(par2), GrowArrow(ar_ax), FadeIn(tax), run_time=2.0)
        self.play(Indicate(ar_ax, color=GOLD), run_time=1.2)
        self.wait(12.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: HÀM CỦA MA TRẬN f(A) = Σ f(λᵢ) qᵢqᵢᵀ (82.0s – 119.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Tính Aᵏ, A⁻¹ và √A chỉ từ trị riêng", color=LAVENDER, hold=1.0)

        rule = pill("Pᵢ² = Pᵢ   và   PᵢPⱼ = 0   (triệt tiêu tích chéo)", color=CYAN, y=2.25, size=22)

        cards_data = [
            ("Luỹ thừa Aᵏ", "3ᵏ P₁  +  1ᵏ P₂", "Nhanh tức thì với mọi k", GOLD, 0.65),
            ("Nghịch đảo A⁻¹", "⅓ P₁  +  1 P₂", "Cần mọi λᵢ ≠ 0", MINT, -1.05),
            ("Căn bậc hai √A", "√3 P₁  +  1 P₂", "Cần mọi λᵢ ≥ 0  ⇒  (√A)² = A", PINK, -2.75),
        ]
        cards = VGroup()
        for tit, expr, note, col, y in cards_data:
            b = RoundedRectangle(width=6.8, height=1.35, corner_radius=0.18, color=col,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0, y, 0])
            t1 = Text(tit, font=SANS, font_size=23, color=col).move_to([-2.05, y + 0.22, 0])
            t2 = Text(expr, font=SANS, font_size=26, color=WHITE).move_to([1.35, y + 0.22, 0])
            t3 = Text(note, font=SANS, font_size=19, color="#b8d0e0").move_to([0, y - 0.36, 0])
            cards.add(VGroup(b, t1, t2, t3))

        f3 = pill("f(A) = Q f(Λ) Qᵀ = Σ f(λᵢ) qᵢqᵢᵀ", color=LAVENDER, y=-5.05, size=24)

        self.play(FadeIn(rule), FadeIn(f3), run_time=1.2)
        self.wait(4.5)
        for cd in cards:
            self.play(FadeIn(cd, shift=RIGHT * 0.25), run_time=1.4)
            self.wait(6.8)
        self.play(Indicate(cards[2], color=GOLD), run_time=1.4)
        self.wait(6.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: ỨNG DỤNG LÀM TRẮNG DỮ LIỆU ZCA WHITENING (119.5s – 156.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Ứng dụng: Làm trắng dữ liệu ZCA", color=TEAL, hold=1.0)

        ax4 = Axes(
            x_range=[-3.5, 3.5, 1], y_range=[-3.5, 3.5, 1],
            x_length=5.8, y_length=5.4,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, -0.45, 0])

        rng = np.random.default_rng(1002)
        # Start with isotropic standard normal cloud, then form correlated cloud C = Q diag(2.2^2, 0.55^2) Q^T
        z_pts = rng.normal(0, 0.85, (2, 110))
        phi = np.deg2rad(35)
        R_p = rot(phi)
        sig_mat = np.diag([2.1, 0.52])
        raw_cloud = R_p @ sig_mat @ z_pts

        w_tr = ValueTracker(0.0)  # 0->1 rotate by R_p^T; 1->2 scale by sig^-1; 2->3 rotate back by R_p

        def make_whiten():
            s = w_tr.get_value()
            if s <= 1.0:
                M = rot(-phi * s)
                lbl, col = "1. Qᵀx: xoay về trục chính", CYAN
            elif s <= 2.0:
                u = s - 1.0
                sx = 1.0 + u * (1.0 / 2.1 - 1.0)
                sy = 1.0 + u * (1.0 / 0.52 - 1.0)
                M = np.diag([sx, sy]) @ rot(-phi)
                lbl, col = "2. Λ⁻¹/²: co giãn về phương sai 1", GOLD
            else:
                u = s - 2.0
                M = rot(phi * u) @ np.diag([1.0 / 2.1, 1.0 / 0.52]) @ rot(-phi)
                lbl, col = "3. Q: xoay trả lại (Cov = I, ZCA!)", MINT

            pts = M @ raw_cloud
            g = VGroup(*[Dot(ax4.c2p(pts[0, i], pts[1, i]), color=col, radius=0.055, fill_opacity=0.82) for i in range(110)])
            bdg = Text(lbl, font=SANS, font_size=21, color=col).move_to([0, 2.75, 0])
            g.add(bdg)
            return g

        wh_dyn = always_redraw(make_whiten)
        f4 = pill("x_trắng = C⁻¹/² x = Q Λ⁻¹/² Qᵀ x   ⇒   Cov = I", color=TEAL, y=-5.05, size=22)

        self.play(Create(ax4), FadeIn(f4), run_time=1.4)
        self.add(wh_dyn)
        self.wait(4.5)
        self.play(w_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(2.5)
        self.play(w_tr.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        self.wait(2.5)
        self.play(w_tr.animate.set_value(3.0), run_time=7.0, rate_func=smooth)
        self.wait(2.2)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TỰ KIỂM NHANH (156.5s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Ghi nhớ cốt lõi & tự kiểm", color=MINT, hold=1.0)

        items = [
            ("Tổng mọi phép chiếu", "Σ qᵢqᵢᵀ = Q I Qᵀ = I", GOLD, 1.45),
            ("Điều kiện tồn tại A⁻¹", "Mọi trị riêng  λᵢ ≠ 0", CYAN, -0.35),
            ("Điều kiện tồn tại √A thực", "Mọi trị riêng  λᵢ ≥ 0", MINT, -2.15),
        ]
        boxes = VGroup()
        for q, a, col, y in items:
            b = RoundedRectangle(width=6.8, height=1.35, corner_radius=0.18, color=col,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.3).move_to([0, y, 0])
            tq = Text(q, font=SANS, font_size=22, color="#b8d0e0").move_to([0, y + 0.30, 0])
            ta = Text(a, font=SANS, font_size=26, color=col).move_to([0, y - 0.28, 0])
            boxes.add(VGroup(b, tq, ta))

        f5 = pill("A đối xứng  ⇔  A = QΛQᵀ = Σ λᵢ qᵢqᵢᵀ", color=MINT, y=-5.05, size=24)

        self.play(FadeIn(f5), run_time=0.8)
        for bx in boxes:
            self.play(FadeIn(bx, shift=UP * 0.2), run_time=1.3)
            self.wait(5.8)
        self.wait(7.5)
