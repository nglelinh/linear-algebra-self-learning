"""Reel: Hệ gợi ý bằng phân rã ma trận — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 14_04)
U_ex = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.8, 0.2]])
V_ex = np.array([[5.0, 1.0], [4.0, 2.0], [1.0, 5.0], [2.0, 4.0]])
R_full = U_ex @ V_ex.T
assert np.isclose(R_full[0, 3], 2.0)  # An - Phim 4
assert np.isclose(R_full[1, 0], 1.0)  # Binh - Phim 1
assert np.isclose(R_full[3, 2], 1.8)  # Dung - Phim 3

# New user: rates Phim 1 = 5, Phim 3 = 2 -> V_obs = [[5,1],[1,5]], r = [5,2]
V_obs = np.array([[5.0, 1.0], [1.0, 5.0]])
r_obs = np.array([5.0, 2.0])
u_new = np.linalg.solve(V_obs.T @ V_obs, V_obs.T @ r_obs)
assert np.allclose(u_new, [23.0 / 24.0, 5.0 / 24.0])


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


class MatrixFactorizationRecsys(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1404)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỆ GỢI Ý", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hệ Gợi Ý Bằng\nPhân Rã Ma Trận", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Sparse 4x4 rating matrix -> fill missing entries
        # =====================================================================
        act_chip(self, "1 · Điền ô trống bằng nhân tử ẩn k = 2", CYAN, hold=1.2)
        fill_t = ValueTracker(0.0)
        grid_vals = [
            ["5", "4", "1", "? → 2"],
            ["? → 1", "2", "5", "4"],
            ["6", "6", "6", "? → 6"],
            ["4.2", "3.6", "? → 1.8", "2.4"],
        ]
        names = ["An", "Bình", "Chi", "Dũng"]

        def build_act1():
            u = fill_t.get_value()
            g = VGroup()
            for r_i in range(4):
                g.add(Text(names[r_i], font=SANS, font_size=21, color=GOLD).move_to([-3.0, 1.5 - r_i * 1.15, 0]))
                for c_i in range(4):
                    x_c = -1.5 + c_i * 1.45
                    y_c = 1.5 - r_i * 1.15
                    txt = grid_vals[r_i][c_i]
                    is_miss = "?" in txt
                    col = MINT if (is_miss and u > 0.6) else (CORAL if is_miss else CYAN)
                    disp = txt.split("→ ")[1] if (is_miss and u > 0.6) else ("?" if is_miss else txt)
                    box = RoundedRectangle(width=1.25, height=0.88, corner_radius=0.14, color=col, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.0).move_to([x_c, y_c, 0])
                    g.add(box, Text(disp, font=SANS, font_size=22, color=col).move_to([x_c, y_c, 0]))
            for c_i in range(4):
                g.add(Text(f"P{c_i + 1}", font=SANS, font_size=20, color=LAVENDER).move_to([-1.5 + c_i * 1.45, 2.4, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("R ≈ U Vᵀ  (k = 2: Hành động & Tình cảm)", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(fill_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Latent 2D taste space (An, Binh, Phim 1-4)
        # =====================================================================
        act_chip(self, "2 · Không gian gu ẩn 2 chiều (U và V)", LAVENDER, hold=1.2)
        rot2 = ValueTracker(0.0)

        def build_act2():
            u = rot2.get_value()
            g = VGroup()
            orig = np.array([-2.3, -2.2, 0.0])
            sc = 0.85
            g.add(Arrow(orig, orig + [5.2, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.8, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Text("Hành động", font=SANS, font_size=19, color=WHITE).move_to(orig + [4.6, -0.35, 0]))
            g.add(Text("Tình cảm", font=SANS, font_size=19, color=WHITE).move_to(orig + [0.65, 4.6, 0]))

            # Movies V_ex
            for idx, (vx, vy) in enumerate(V_ex):
                pt = orig + [vx * sc, vy * sc, 0]
                g.add(Dot(pt, color=PINK, radius=0.10))
                g.add(Text(f"Phim {idx + 1}", font=SANS, font_size=19, color=PINK).move_to(pt + UP * 0.28 + RIGHT * 0.2))

            # New user vector animating to (23/24, 5/24)
            ang = 1.2 * (1.0 - u) + 0.21 * u
            u_end = orig + [3.2 * np.cos(ang), 3.2 * np.sin(ang), 0]
            g.add(Arrow(orig, u_end, color=CYAN, stroke_width=4.6, buff=0))
            g.add(Text("u_mới ≈ (23/24, 5/24)", font=SANS, font_size=21, color=CYAN).move_to(u_end + RIGHT * 1.2 + DOWN * 0.25))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Đánh giá cao = tích vô hướng uᵢᵀ vⱼ lớn", color=LAVENDER)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(rot2.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Alternating Least Squares (ALS) monotone descent
        # =====================================================================
        act_chip(self, "3 · Tối ưu luân phiên ALS giảm dần hàm mất mát", MINT, hold=1.2)
        als_t = ValueTracker(0.0)

        def build_act3():
            s = als_t.get_value()
            g = VGroup()
            orig = np.array([-3.0, -2.3, 0.0])
            g.add(Arrow(orig, orig + [6.4, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.4, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.05))
            g.add(Text("Vòng lặp ALS", font=SANS, font_size=19, color=WHITE).move_to(orig + [5.6, -0.35, 0]))
            g.add(Text("J(U, V)", font=SANS, font_size=19, color=WHITE).move_to(orig + [0.6, 4.2, 0]))

            n_pts = max(1, int(s))
            pts = []
            for k in range(n_pts + 1):
                val = 3.8 * np.exp(-0.35 * k) + 0.25
                pt = orig + [k * 0.55, val, 0]
                pts.append(pt)
                col = CYAN if k % 2 == 0 else PINK
                g.add(Dot(pt, color=col, radius=0.09))
            if len(pts) >= 2:
                g.add(VMobject(color=MINT, stroke_width=3.2).set_points_as_corners(pts))
            g.add(Text("Khóa V → giải Ridge cho uᵢ", font=SANS, font_size=21, color=CYAN).move_to([1.2, 1.8, 0]))
            g.add(Text("Khóa U → giải Ridge cho vⱼ", font=SANS, font_size=21, color=PINK).move_to([1.2, 1.15, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("(VᵢᵀVᵢ + λI) uᵢ = Vᵢᵀ rᵢ   ⇒   J(U,V) giảm đơn điệu", color=MINT)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(als_t.animate.set_value(10.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Non-uniqueness & Regularization
        # =====================================================================
        act_chip(self, "4 · Tính không duy nhất (U·A, V·A⁻ᵀ) & Điều chuẩn", PINK, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t1 = Text("(U A) (V A⁻ᵀ)ᵀ = U A A⁻¹ Vᵀ = U Vᵀ", font=SANS, font_size=24, color=PINK).move_to([0, 1.55, 0])
        t1b = Text("Mọi phép biến đổi khả nghịch A đều cho cùng ma trận tích", font=SANS, font_size=20, color=WHITE).move_to([0, 0.85, 0])

        c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        t2 = Text("Thêm λ(‖U‖² + ‖V‖²) để chống quá khớp", font=SANS, font_size=24, color=GOLD).move_to([0, -1.15, 0])
        t2b = Text("Giữ cho hệ thống ổn định dù mỗi người chỉ xem vài phim", font=SANS, font_size=20, color=WHITE).move_to([0, -1.85, 0])

        f4 = pill("Điều chuẩn L2 giúp phân rã ma trận hội tụ vững chắc", color=PINK)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Netflix Prize scale
        # =====================================================================
        act_chip(self, "5 · Quy mô thực tế: Netflix Prize (480k × 17k)", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.25, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.9, 0])
        st1 = Text("480.000 người × 17.000 phim — chỉ ~1% ô có điểm!", font=SANS, font_size=23, color=CYAN).move_to([0, 1.25, 0])
        st1b = Text("Thay hàng tỷ tham số bằng k ≈ 50–100 nhân tử ẩn", font=SANS, font_size=21, color=WHITE).move_to([0, 0.55, 0])
        f5 = pill("Phân rã hạng thấp biến ma trận thưa thành gợi ý chính xác", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
