"""Reel: Xấp xỉ hạng thấp và định lý Eckart–Young — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 11_03)
A_ey = np.array([[3.0, 0.0], [4.0, 5.0]])
U_e, s_e, Vt_e = np.linalg.svd(A_ey)
assert np.allclose(s_e, [3 * np.sqrt(5), np.sqrt(5)])
A1_ey = s_e[0] * np.outer(U_e[:, 0], Vt_e[0])
assert np.allclose(A1_ey, [[1.5, 1.5], [4.5, 4.5]])
assert np.isclose(np.linalg.norm(A_ey - A1_ey, "fro"), np.sqrt(5))
assert np.isclose(s_e[0] ** 2 / np.sum(s_e ** 2), 0.90)

# Exercise 3: sigmas = [10, 5, 2, 1, 0.5] => sum = 130.25, k=2 => 125/130.25 = 95.97%
sig5 = np.array([10.0, 5.0, 2.0, 1.0, 0.5])
assert np.isclose(np.sum(sig5[:2] ** 2) / np.sum(sig5 ** 2), 125.0 / 130.25)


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


class LowRankEckartYoung(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1103)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Xấp xỉ hạng thấp", size=54, colors=[GOLD, CYAN])
        sub = Text("Định lý Eckart–Young  &  nén thông tin", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: TÁCH MA TRẬN THÀNH TỔNG CÁC LỚP HẠNG 1 (4.6s – 41.5s)
        # =====================================================================
        c1 = act_chip(self, "1. Xếp lớp hạng 1 theo σ₁ ≥ σ₂ ≥ …", color=CYAN, hold=1.0)

        # Visual matrix decomposition A (1000x500) -> U_20 Σ_20 V_20^T
        m_big = RoundedRectangle(width=2.4, height=2.6, corner_radius=0.14, color=CORAL,
                                 fill_color=CORAL, fill_opacity=0.22, stroke_width=2.4).move_to([-2.0, 1.05, 0])
        t_big = Text("A\n1000 × 500\n500.000 số", font=SANS, font_size=21, color=CORAL).move_to(m_big)

        arr_c = Arrow([-0.65, 1.05, 0], [0.35, 1.05, 0], buff=0, color=GOLD, stroke_width=3.6)

        m_uk = Rectangle(width=0.55, height=2.6, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.0).move_to([0.9, 1.05, 0])
        m_sk = Square(side_length=0.55, color=GOLD, fill_color=GOLD, fill_opacity=0.45, stroke_width=2.0).move_to([1.65, 1.85, 0])
        m_vk = Rectangle(width=1.45, height=0.55, color=MINT, fill_color=MINT, fill_opacity=0.35, stroke_width=2.0).move_to([2.85, 1.85, 0])
        t_comp = Text("A₂₀ = U₂₀ Σ₂₀ V₂₀ᵀ\nchỉ 30.000 số (6%!)", font=SANS, font_size=21, color=MINT).move_to([1.85, -0.15, 0])

        # Rank-1 bar spectrum
        bars = VGroup()
        heights = [2.2, 1.25, 0.55, 0.28, 0.14, 0.08, 0.05]
        for i, h in enumerate(heights):
            col = GOLD if i < 2 else "#395366"
            b = Rectangle(width=0.55, height=h, color=col, fill_color=col, fill_opacity=0.75, stroke_width=1.6)
            b.move_to([-2.1 + i * 0.70, -3.15 + h / 2, 0])
            bars.add(b)
        cut_line = DashedLine([-1.05, -3.3, 0], [-1.05, -0.7, 0], color=PINK, stroke_width=2.8)
        cut_lbl = Text("Giữ k lớp đầu!", font=SANS, font_size=20, color=PINK).move_to([0.45, -1.25, 0])

        f1 = pill("A_k = Σᵢ≤k σᵢ uᵢvᵢᵀ   (lưu chỉ cần k(m + n + 1) số)", color=CYAN, y=-5.05, size=21)

        self.play(FadeIn(m_big, t_big), FadeIn(f1), run_time=1.4)
        self.wait(4.5)
        self.play(GrowArrow(arr_c), FadeIn(m_uk, m_sk, m_vk, t_comp), run_time=1.8)
        self.wait(7.5)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12), Create(cut_line), FadeIn(cut_lbl), run_time=2.2)
        self.wait(15.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: ĐỊNH LÝ ECKART-YOUNG & HÌNH HỌC ÉP ELIP (41.5s – 81.5s)
        # =====================================================================
        c2 = act_chip(self, "2. Eckart–Young: xấp xỉ hạng k tốt nhất", color=GOLD, hold=1.0)

        ax2 = Axes(
            x_range=[-5.5, 5.5, 2], y_range=[-5.5, 5.5, 2],
            x_length=5.6, y_length=5.2,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, -0.35, 0])

        thetas = np.linspace(0, 2 * np.pi, 72)
        u_circ = np.vstack([np.cos(thetas), np.sin(thetas)])
        # Morph from full image A(S^1) to rank-1 line A_1(S^1)
        m_tr = ValueTracker(0.0)

        def make_eckart_elip():
            s = m_tr.get_value()
            M = (1 - s) * A_ey + s * A1_ey
            pts = M @ u_circ
            poly = VMobject().set_points_as_corners([ax2.c2p(pts[0, i], pts[1, i]) for i in range(len(thetas))])
            col = interpolate_color(ManimColor(CYAN), ManimColor(GOLD), s)
            poly.set_color(col).set_fill(col, opacity=0.20).set_stroke(width=3.8)
            txt = "Ảnh của hình tròn qua A (hạng 2)" if s < 0.2 else ("Ép về đoạn thẳng A₁ (hạng 1, giữ 90%!)" if s > 0.8 else "Đang cắt bỏ σ₂ = √5 ...")
            bdg = Text(txt, font=SANS, font_size=21, color=col).move_to([0, 2.65, 0])
            return VGroup(poly, bdg)

        el_dyn = always_redraw(make_eckart_elip)
        f2 = pill("‖A − A_k‖₂ = σ_{k+1}   |   ‖A − A_k‖_F = √(Σᵢ>k σᵢ²)", color=GOLD, y=-5.05, size=21)

        self.play(Create(ax2), FadeIn(f2), run_time=1.4)
        self.add(el_dyn)
        self.wait(5.5)
        self.play(m_tr.animate.set_value(1.0), run_time=13.0, rate_func=smooth)
        self.wait(6.5)
        # Show residual σ2 = √5
        err_lbl = Text("Sai số còn lại ‖A − A₁‖_F = σ₂ = √5", font=SANS, font_size=21, color=PINK).move_to([0, -3.45, 0])
        self.play(FadeIn(err_lbl), run_time=1.0)
        self.wait(10.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: CHỌN k QUA ĐƯỜNG CONG NĂNG LƯỢNG ≥ 95% (81.5s – 118.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Chọn k tại khuỷu tay hoặc mốc 95% năng lượng", color=MINT, hold=1.0)

        # Bar + cumulative energy curve for sigmas = [10, 5, 2, 1, 0.5]
        ax3 = Axes(
            x_range=[0, 5.5, 1], y_range=[0, 108, 25],
            x_length=6.2, y_length=4.4,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.55, 0])
        ax3_xl = Text("Số lớp k", font=SANS, font_size=20, color="#8fa8b8").move_to([0, -3.15, 0])
        thresh = DashedLine(ax3.c2p(0, 95), ax3.c2p(5.4, 95), color=CORAL, stroke_width=2.4)
        t95 = Text("95%", font=SANS, font_size=20, color=CORAL).next_to(thresh, LEFT, buff=0.1)

        cum_pct = [100.0 * np.sum(sig5[:k] ** 2) / np.sum(sig5 ** 2) for k in range(1, 6)]
        # [76.78, 95.97, 99.04, 99.81, 100.0]
        k_tr = ValueTracker(1.0)

        def make_energy():
            kv = int(round(k_tr.get_value()))
            g = VGroup()
            pts = [ax3.c2p(i + 1, cum_pct[i]) for i in range(kv)]
            if len(pts) > 1:
                g.add(VMobject().set_points_as_corners(pts).set_color(MINT).set_stroke(width=4.0))
            for i in range(kv):
                col = GOLD if i == 1 else CYAN
                d = Dot(ax3.c2p(i + 1, cum_pct[i]), color=col, radius=0.12)
                t = Text(f"{cum_pct[i]:.1f}%", font=SANS, font_size=20, color=col).next_to(d, UP if i == 0 else DOWN, buff=0.18)
                g.add(d, t)
            bdg = Text(f"k = {kv}  →  giữ {cum_pct[kv-1]:.1f}% năng lượng", font=SANS, font_size=23,
                       color=MINT if cum_pct[kv-1] >= 95 else GOLD).move_to([0, 2.35, 0])
            g.add(bdg)
            return g

        e_dyn = always_redraw(make_energy)
        f3 = pill("σ = (10, 5, 2, 1, 0.5)  →  chỉ cần k = 2 đạt 96.0%!", color=MINT, y=-5.05, size=22)

        self.play(Create(ax3), FadeIn(ax3_xl), Create(thresh), FadeIn(t95), FadeIn(f3), run_time=1.6)
        self.add(e_dyn)
        self.wait(4.5)
        for kv in [2, 3, 4, 5]:
            k_tr.set_value(kv)
            self.wait(6.5)
        self.wait(3.2)

        e_dyn.clear_updaters()
        clear_except(self, bg)

        # =====================================================================
        # ACT 4: ỨNG DỤNG HỆ GỢI Ý & TINH CHỈNH LoRA (118.5s – 155.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Ứng dụng: Hệ gợi ý Netflix & LoRA trong LLM", color=LAVENDER, hold=1.0)

        # Two clean application cards
        card_rec = VGroup(
            RoundedRectangle(width=6.8, height=2.2, corner_radius=0.2, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("Hệ gợi ý (Người dùng × Phim)", font=SANS, font_size=23, color=CYAN).move_to([0, 0.65, 0]),
            Text("A_k = (U_k Σ_k¹/²) (Σ_k¹/² V_kᵀ)", font=SANS, font_size=22, color=GOLD).move_to([0, 0.02, 0]),
            Text("Mỗi người & phim chỉ là vector k = 20 sở thích ẩn", font=SANS, font_size=19, color="#b8d0e0").move_to([0, -0.62, 0]),
        ).move_to([0, 1.45, 0])

        # LoRA diagram: W (4096x4096) frozen + B(4096x8) * A(8x4096)
        card_lora = VGroup(
            RoundedRectangle(width=6.8, height=2.45, corner_radius=0.2, color=PINK, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("LoRA cho Mô hình ngôn ngữ lớn", font=SANS, font_size=23, color=PINK).move_to([0, 0.78, 0]),
            Text("W (4096×4096) giữ nguyên  +  ΔW = B·A  (k = 8)", font=SANS, font_size=20, color=WHITE).move_to([0, 0.12, 0]),
            Text("Giảm từ 16.7 triệu xuống 65 nghìn tham số (256×!)", font=SANS, font_size=20, color=MINT).move_to([0, -0.62, 0]),
        ).move_to([0, -1.55, 0])

        f4 = pill("Các cập nhật hữu ích luôn có hạng hiệu dụng rất thấp", color=LAVENDER, y=-5.05, size=22)

        self.play(FadeIn(card_rec, shift=UP * 0.2), FadeIn(f4), run_time=1.6)
        self.wait(11.0)
        self.play(FadeIn(card_lora, shift=UP * 0.2), run_time=1.6)
        self.play(Indicate(card_lora, color=GOLD), run_time=1.2)
        self.wait(19.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: CHUẨN PHỔ vs CHUẨN FROBENIUS KHI CÓ NHIỄU TRẮNG (155.5s – 185s)
        # =====================================================================
        c5 = act_chip(self, "5. Chuẩn phổ vs Frobenius khi gặp nhiễu trắng", color=CORAL, hold=1.0)

        box5 = RoundedRectangle(width=6.8, height=3.6, corner_radius=0.22, color=GOLD,
                                fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.45, 0])
        q5 = Text("Ma trận 1000×1000: σ₁ = 10,  999 đuôi σᵢ = 0.1", font=SANS, font_size=21, color=GOLD).move_to([0, 1.72, 0])
        p5 = Text("Chuẩn phổ ‖A − A₁‖₂ = σ₂ = 0.1  (chỉ 1%!)", font=SANS, font_size=22, color=CYAN).move_to([0, 0.72, 0])
        f_5 = Text("Frobenius ‖A − A₁‖_F = √(999 × 0.01) ≈ 3.16  (>30%!)", font=SANS, font_size=21, color=CORAL).move_to([0, -0.22, 0])
        d5 = Text("Phổ đo hướng tệ nhất  |  Frobenius đo TỔNG năng lượng", font=SANS, font_size=20, color=MINT).move_to([0, -1.02, 0])

        ans5 = pill("Luôn kiểm tra cả hai chuẩn khi cắt nhiễu chiều cao!", color=CORAL, y=-5.05, size=21)

        self.play(FadeIn(box5, q5), run_time=1.4)
        self.wait(6.5)
        self.play(FadeIn(p5, shift=UP * 0.15), run_time=1.2)
        self.wait(5.5)
        self.play(FadeIn(f_5, shift=UP * 0.15), Indicate(f_5, color=GOLD), run_time=1.4)
        self.wait(4.5)
        self.play(FadeIn(d5), FadeIn(ans5), run_time=1.2)
        self.wait(5.8)
