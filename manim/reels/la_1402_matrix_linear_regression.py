"""Reel: Hồi quy tuyến tính dưới dạng ma trận — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 14_02)
pts_x = np.array([0.0, 1.0, 2.0, 3.0])
pts_y = np.array([1.0, 3.0, 4.0, 6.0])
X = np.column_stack([np.ones_like(pts_x), pts_x])
XtX = X.T @ X
Xty = X.T @ pts_y
w_opt = np.linalg.solve(XtX, Xty)
assert np.allclose(XtX, [[4, 6], [6, 14]])
assert np.allclose(Xty, [14, 29])
assert np.allclose(w_opt, [1.1, 1.6])
mse_opt = np.mean((X @ w_opt - pts_y) ** 2)
assert np.isclose(mse_opt, 0.05)

H = (2.0 / 4.0) * XtX
eigs_H = np.linalg.eigvalsh(H)
lam_min, lam_max = eigs_H[0], eigs_H[1]
eta_max = 2.0 / lam_max
eta_opt = 2.0 / (lam_min + lam_max)
kappa = lam_max / lam_min
rho_opt = (kappa - 1.0) / (kappa + 1.0)
assert np.isclose(lam_min, 0.595, atol=2e-3)
assert np.isclose(lam_max, 8.405, atol=2e-3)
assert np.isclose(eta_opt, 0.222, atol=2e-3)
assert np.isclose(rho_opt, 0.868, atol=2e-3)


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


class MatrixLinearRegression(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1402)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỌC MÁY", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hồi Quy Tuyến Tính\nDưới Dạng Ma Trận", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): 4 data points & optimal line y = 1.1 + 1.6x (MSE=0.05)
        # =====================================================================
        act_chip(self, "1 · Khớp 4 điểm dữ liệu bằng phương trình chuẩn", CYAN, hold=1.2)
        w0_t = ValueTracker(0.2)
        w1_t = ValueTracker(0.5)

        def build_act1():
            w0, w1 = w0_t.get_value(), w1_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -2.5, 0.0])
            sx, sy = 1.55, 0.68
            g.add(Arrow(orig, orig + [5.6, 0, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.8, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))

            # Line y = w0 + w1*x
            p_l = orig + [-0.3 * sx, (w0 - 0.3 * w1) * sy, 0]
            p_r = orig + [3.3 * sx, (w0 + 3.3 * w1) * sy, 0]
            g.add(Line(p_l, p_r, color=CYAN, stroke_width=4.0))

            # Residual lines and points
            mse = 0.0
            for xi, yi in zip(pts_x, pts_y):
                yp = w0 + w1 * xi
                mse += (yp - yi) ** 2 / 4.0
                p_data = orig + [xi * sx, yi * sy, 0]
                p_pred = orig + [xi * sx, yp * sy, 0]
                g.add(DashedLine(p_data, p_pred, color=CORAL, stroke_width=2.4))
                g.add(Dot(p_data, color=GOLD, radius=0.11))

            g.add(Text(f"w = ({w0:.2f}, {w1:.2f})   |   MSE = {mse:.3f}", font=SANS, font_size=23, color=MINT).move_to([0, 2.55, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("XᵀX w* = Xᵀy  ⇒  w* = (1.1, 1.6),  MSE = 0.05", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(w0_t.animate.set_value(1.1), w1_t.animate.set_value(1.6), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Gradient Descent on elliptical contours (eta* vs 0.25)
        # =====================================================================
        act_chip(self, "2 · Gradient Descent: hội tụ vs phân kỳ", PINK, hold=1.2)
        gd_t = ValueTracker(0.0)

        def build_act2():
            step = int(gd_t.get_value())
            g = VGroup()
            center = np.array([0.0, -0.3, 0.0])
            # Draw elliptical loss contours around w* = (1.1, 1.6)
            for sc, col in [(0.7, TEAL), (1.4, TEAL), (2.2, TEAL)]:
                el = Ellipse(width=2.6 * sc, height=0.85 * sc, color=col, stroke_width=1.8, stroke_opacity=0.65).rotate(-0.45).move_to(center)
                g.add(el)
            g.add(Dot(center, color=GOLD, radius=0.11))
            g.add(Text("w*", font=SANS, font_size=21, color=GOLD).move_to(center + DOWN * 0.35))

            # Simulate GD with eta_opt = 0.222 (converging) vs eta_div = 0.25 (diverging)
            def sim_path(eta, n_steps):
                w = np.array([2.4, 0.4])
                pts = [w.copy()]
                for _ in range(n_steps):
                    grad = (2.0 / 4.0) * (XtX @ w - Xty)
                    w = w - eta * grad
                    pts.append(w.copy())
                return pts

            def map_w(w):
                return center + np.array([(w[0] - 1.1) * 1.4, (w[1] - 1.6) * 1.4, 0.0])

            pts_ok = [map_w(w) for w in sim_path(eta_opt, step)]
            pts_bad = [map_w(w) for w in sim_path(0.25, min(step, 7))]
            if len(pts_ok) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_as_corners(pts_ok))
            g.add(Dot(pts_ok[-1], color=CYAN, radius=0.10))
            if len(pts_bad) >= 2:
                g.add(VMobject(color=CORAL, stroke_width=3.0).set_points_as_corners(pts_bad))
            g.add(Text("η* = 0.222 (hội tụ)", font=SANS, font_size=20, color=CYAN).move_to([-1.8, 2.2, 0]))
            g.add(Text("η = 0.25 (vượt ngưỡng!)", font=SANS, font_size=20, color=CORAL).move_to([1.8, 2.2, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("0 < η < 2/λ_max ≈ 0.238  |  η* = 0.222 cho ρ* ≈ 0.868", color=PINK)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(gd_t.animate.set_value(12.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Feature Scaling shrinks condition number kappa
        # =====================================================================
        act_chip(self, "3 · Chuẩn hóa đặc trưng biến elip dẹt thành tròn", MINT, hold=1.2)
        sc_t = ValueTracker(0.0)

        def build_act3():
            u = sc_t.get_value()
            g = VGroup()
            center = np.array([0.0, -0.2, 0.0])
            w_el = 5.4 - 2.6 * u
            h_el = 1.1 + 1.7 * u
            for k_sc in [0.4, 0.7, 1.0]:
                g.add(Ellipse(width=w_el * k_sc, height=h_el * k_sc, color=MINT if u > 0.5 else CORAL, stroke_width=2.4).move_to(center))
            kap = 14.1 * (1.0 - u) + 1.2 * u
            g.add(Text(f"Số điều kiện κ = λ_max / λ_min ≈ {kap:.1f}", font=SANS, font_size=24, color=GOLD).move_to([0, 2.25, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("κ lớn ⇒ đường đồng mức dẹt, zigzag; chuẩn hóa giúp đi thẳng", color=MINT)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(sc_t.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): SGD & Multi-output W = (X^T X)^-1 X^T Y
        # =====================================================================
        act_chip(self, "4 · Mini-batch SGD & Hồi quy nhiều đầu ra", LAVENDER, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t1 = Text("Khi n hàng triệu: dùng Mini-batch SGD", font=SANS, font_size=24, color=CYAN).move_to([0, 1.60, 0])
        t1b = Text("Độ phức tạp từ O(nd²) mỗi bước giảm chỉ còn O(bd²)", font=SANS, font_size=20, color=WHITE).move_to([0, 0.90, 0])

        c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=LAVENDER, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        t2 = Text("Nhiều đầu ra Y (n × m): cùng 1 nghịch đảo!", font=SANS, font_size=24, color=LAVENDER).move_to([0, -1.10, 0])
        t2b = Text("W* = (XᵀX)⁻¹ Xᵀ Y  —  phân rã QR 1 lần cho mọi cột", font=SANS, font_size=20, color=WHITE).move_to([0, -1.80, 0])

        f4 = pill("Công thức ma trận mở rộng mượt mà cho dữ liệu lớn", color=LAVENDER)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Summary Takeaway
        # =====================================================================
        act_chip(self, "5 · Hai con đường giải hồi quy tuyến tính", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.0, corner_radius=0.22, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.15, 0])
        st1 = Text("Giải trực tiếp (d nhỏ): QR / SVD / Normal Eq", font=SANS, font_size=23, color=GOLD).move_to([0, 1.15, 0])
        s2 = RoundedRectangle(width=7.4, height=2.0, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        st2 = Text("Lặp tối ưu (d, n lớn): Gradient Descent + Scaling", font=SANS, font_size=23, color=CYAN).move_to([0, -1.45, 0])
        f5 = pill("Hessian H = (2/n)XᵀX quyết định mọi bước hội tụ", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), run_time=0.9)
        self.wait(10.0)
        self.play(FadeIn(s2), FadeIn(st2), FadeIn(f5), run_time=0.9)
        self.wait(18.8)
