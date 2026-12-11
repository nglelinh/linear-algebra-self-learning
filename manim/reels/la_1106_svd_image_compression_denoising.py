"""Reel: Nén ảnh và khử nhiễu bằng SVD — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 11_06)
# 512x512, k=50 => 50 * (512 + 512 + 1) = 51,250 vs 262,144 => 19.55%
assert 50 * (512 + 512 + 1) == 51250
assert np.isclose(51250 / (512 * 512), 0.195503, atol=1e-4)

# Noise threshold: E (400x400), std s=2 => ||E||_2 ≈ 2*(20 + 20) = 80, ||E||_F ≈ 800
assert 2 * (np.sqrt(400) + np.sqrt(400)) == 80.0

# Example 1: sigmas = 10^4 * i^-1, relative error at k=50 ~ 10%
sig_ex = 1e4 / np.arange(1, 513)
rel_err = np.sqrt(np.sum(sig_ex[50:] ** 2) / np.sum(sig_ex ** 2))
assert 0.09 < rel_err < 0.12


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


def make_grid_img(mat, origin, cell=0.22):
    m, n = mat.shape
    g = VGroup()
    for r in range(m):
        for c in range(n):
            v = float(np.clip(mat[r, c], 0.0, 1.0))
            col = interpolate_color(ManimColor("#0b1824"), ManimColor(CYAN), v)
            sq = Square(side_length=cell * 0.94, color=col, fill_color=col, fill_opacity=0.95, stroke_width=0.3)
            sq.move_to(origin + np.array([(c - n / 2 + 0.5) * cell, (m / 2 - r - 0.5) * cell, 0]))
            g.add(sq)
    return g


class SVDImageCompressionDenoising(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1106)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Nén ảnh & khử nhiễu SVD", size=50, colors=[CYAN, GOLD])
        sub = Text("Tách tín hiệu có cấu trúc khỏi nhiễu trắng", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: NÉN ẢNH XÁM BẰNG HẠNG k (4.6s – 43.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Ảnh xám = ma trận & tỷ lệ nén k(m+n+1)/mn", color=CYAN, hold=1.0)

        # Create clean 12x12 structured geometric icon (cross/frame)
        img_clean = np.zeros((12, 12))
        img_clean[2:10, 2:10] = 0.28
        img_clean[4:8, 1:11] = 0.72
        img_clean[1:11, 4:8] = 0.92
        U_i, s_i, Vt_i = np.linalg.svd(img_clean)

        k_tr = ValueTracker(1.0)

        def make_comp_view():
            kv = int(round(k_tr.get_value()))
            Ak = (U_i[:, :kv] * s_i[:kv]) @ Vt_i[:kv]
            grid = make_grid_img(Ak, origin=np.array([0, 0.35, 0]), cell=0.30)
            pct = 100.0 * kv * (512 + 512 + 1) / (512 * 512) if kv > 1 else 100.0 * 1025 / 262144
            lbl = Text(f"Ảnh 512×512 ở k = {kv*10}:  lưu {kv*10*(1025)/262144*100:.1f}%", font=SANS, font_size=22, color=GOLD).move_to([0, 2.65, 0])
            err = np.linalg.norm(img_clean - Ak, "fro") / np.linalg.norm(img_clean, "fro") * 100
            elbl = Text(f"Sai số tái tạo: {err:.1f}%", font=SANS, font_size=22, color=MINT if err < 15 else CORAL).move_to([0, -2.05, 0])
            return VGroup(grid, lbl, elbl)

        comp_dyn = always_redraw(make_comp_view)
        f1 = pill("Nén chỉ có lợi khi k < mn / (m + n + 1)  (≈ n/2)", color=CYAN, y=-5.05, size=22)

        self.play(FadeIn(f1), run_time=0.8)
        self.add(comp_dyn)
        self.wait(5.0)
        for kv in [2, 3, 5]:
            k_tr.set_value(kv)
            self.wait(7.8)
        self.wait(8.0)

        comp_dyn.clear_updaters()
        clear_except(self, bg)

        # =====================================================================
        # ACT 2: TÍN HIỆU CÓ CẤU TRÚC vs NHIỄU TRẮNG PHẲNG (43.0s – 82.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Tín hiệu tập trung đầu phổ — nhiễu nằm phẳng", color=GOLD, hold=1.0)

        ax2 = Axes(
            x_range=[0, 12, 2], y_range=[0, 10, 2],
            x_length=6.2, y_length=4.5,
            axis_config={"color": "#455a64", "stroke_width": 2.0, "include_tip": True},
        ).move_to([0, -0.45, 0])

        # Signal spikes + flat noise floor s(√m + √n)
        thr_y = 2.1
        thr_line = DashedLine(ax2.c2p(0, thr_y), ax2.c2p(11.5, thr_y), color=CORAL, stroke_width=3.0)
        thr_txt = Text("Ngưỡng nhiễu s(√m + √n)", font=SANS, font_size=20, color=CORAL).move_to([1.3, -0.75, 0])

        spec_vals = [9.2, 6.4, 4.1, 1.85, 1.72, 1.60, 1.48, 1.38, 1.28, 1.15, 1.05]
        s_bars = VGroup()
        for i, v in enumerate(spec_vals):
            col = MINT if v > thr_y else CORAL
            p_bot = ax2.c2p(i + 0.8, 0)
            p_top = ax2.c2p(i + 0.8, v)
            b = Line(p_bot, p_top, color=col, stroke_width=14.0)
            s_bars.add(b)

        sig_tag = Text("Tín hiệu (giữ lại!)", font=SANS, font_size=21, color=MINT).move_to([-1.6, 1.65, 0])
        noi_tag = Text("Nhiễu trắng (cắt bỏ!)", font=SANS, font_size=21, color=CORAL).move_to([1.6, -1.75, 0])
        f2 = pill("Tín hiệu tập trung ở k giá trị đầu; nhiễu trải đều mọi hướng", color=GOLD, y=-5.05, size=20)

        self.play(Create(ax2), FadeIn(f2), run_time=1.4)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in s_bars], lag_ratio=0.12), run_time=2.5)
        self.wait(6.5)
        self.play(Create(thr_line), FadeIn(thr_txt, sig_tag, noi_tag), run_time=1.8)
        self.wait(22.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: KHỬ NHIỄU TRỰC QUAN Ã → Ã_k (82.0s – 119.0s)
        # =====================================================================
        c3 = act_chip(self, "3. Cắt cụt SVD gột sạch nhiễu ngẫu nhiên", color=MINT, hold=1.0)

        rng = np.random.default_rng(1106)
        img_noisy = np.clip(img_clean + rng.normal(0, 0.24, (12, 12)), 0.0, 1.0)
        Un, sn, Vtn = np.linalg.svd(img_noisy)

        # Morph slider between noisy full (k=12) and denoised (k=2)
        den_tr = ValueTracker(0.0)

        def make_denoise_view():
            s = den_tr.get_value()
            img_k2 = (Un[:, :2] * sn[:2]) @ Vtn[:2]
            blend = (1 - s) * img_noisy + s * img_k2
            grid = make_grid_img(blend, origin=np.array([0, 0.35, 0]), cell=0.31)
            lbl = "Ảnh nhiễm nhiễu Ã = A + E" if s < 0.2 else ("Sau cắt cụt Ã₂: nhiễu tan biến!" if s > 0.8 else "Đang cắt bỏ các σᵢ dưới ngưỡng ...")
            col = CORAL if s < 0.2 else (MINT if s > 0.8 else GOLD)
            bdg = Text(lbl, font=SANS, font_size=22, color=col).move_to([0, 2.65, 0])
            return VGroup(grid, bdg)

        den_dyn = always_redraw(make_denoise_view)
        f3 = pill("‖Ã_k − A‖_F ≤ 2√(2k) ‖E‖₂  ≪  ‖E‖_F = s√(mn)", color=MINT, y=-5.05, size=22)

        self.play(FadeIn(f3), run_time=0.8)
        self.add(den_dyn)
        self.wait(6.5)
        self.play(den_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(14.5)

        den_dyn.clear_updaters()
        clear_except(self, bg)

        # =====================================================================
        # ACT 4: TÁCH NỀN VIDEO GIÁM SÁT & ĐÁNH ĐỔI CHỌN k (119.0s – 155.0s)
        # =====================================================================
        c4 = act_chip(self, "4. Tách nền video & chọn ngưỡng k tối ưu", color=LAVENDER, hold=1.0)

        # Video matrix diagram: Frames stacked as columns = Background (rank 1-3) + Moving cars
        vid_card = VGroup(
            RoundedRectangle(width=6.8, height=2.2, corner_radius=0.2, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("Tách nền video giám sát", font=SANS, font_size=23, color=CYAN).move_to([0, 0.65, 0]),
            Text("Mỗi khung hình = 1 cột của ma trận A", font=SANS, font_size=20, color=WHITE).move_to([0, 0.05, 0]),
            Text("Nền tĩnh ≈ hạng 1–3 (A_k)   |   Xe di chuyển = A − A_k", font=SANS, font_size=19, color=GOLD).move_to([0, -0.58, 0]),
        ).move_to([0, 1.55, 0])

        # U-curve of error vs k (underfitting vs overfitting noise)
        ax4 = Axes(
            x_range=[0, 10, 2], y_range=[0, 5, 1],
            x_length=6.0, y_length=2.8,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, -1.65, 0])
        ks = np.linspace(0.6, 9.5, 60)
        errs = 2.6 / ks + 0.045 * ks * ks
        u_curve = VMobject().set_points_as_corners([ax4.c2p(k, e) for k, e in zip(ks, errs)]).set_color(PINK).set_stroke(width=3.8)
        opt_k = Dot(ax4.c2p(3.07, 2.6 / 3.07 + 0.045 * 3.07**2), color=MINT, radius=0.12)
        t_opt = Text("k tối ưu (sát ngưỡng)", font=SANS, font_size=19, color=MINT).next_to(opt_k, UP, buff=0.18)

        f4 = pill("k quá nhỏ: mờ ảnh (underfit)  |  k quá lớn: lọt nhiễu (overfit)", color=LAVENDER, y=-5.05, size=20)

        self.play(FadeIn(vid_card), FadeIn(f4), run_time=1.5)
        self.wait(9.5)
        self.play(Create(ax4), Create(u_curve), run_time=2.5)
        self.play(GrowFromCenter(opt_k), FadeIn(t_opt), run_time=1.0)
        self.wait(18.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TỰ KIỂM ƯỚC LƯỢNG NHIỄU 400×400 (155.0s – 184s)
        # =====================================================================
        c5 = act_chip(self, "5. Tự kiểm: ngưỡng nhiễu ma trận 400×400", color=GOLD, hold=1.0)

        box5 = RoundedRectangle(width=6.8, height=3.5, corner_radius=0.22, color=GOLD,
                                fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 0.45, 0])
        q5 = Text("Ma trận nhiễu E cỡ 400×400, độ lệch chuẩn s = 2", font=SANS, font_size=21, color=GOLD).move_to([0, 1.65, 0])
        s5_1 = Text("Tổng năng lượng:  ‖E‖_F ≈ s√(mn) = 2 × 400 = 800", font=SANS, font_size=21, color=CORAL).move_to([0, 0.65, 0])
        s5_2 = Text("Ngưỡng phổ:  ‖E‖₂ ≈ s(√m + √n) = 2(20 + 20) = 80", font=SANS, font_size=21, color=CYAN).move_to([0, -0.25, 0])
        s5_3 = Text("Nhiễu trải trên 400 hướng ⇒ mỗi hướng ≤ 80!", font=SANS, font_size=21, color=MINT).move_to([0, -1.05, 0])

        ans5 = pill("Chỉ giữ các giá trị kỳ dị vượt hẳn ngưỡng 80!", color=MINT, y=-5.05, size=23)

        self.play(FadeIn(box5, q5), run_time=1.4)
        self.wait(6.5)
        self.play(FadeIn(s5_1, shift=UP * 0.15), run_time=1.2)
        self.wait(5.0)
        self.play(FadeIn(s5_2, shift=UP * 0.15), run_time=1.2)
        self.wait(4.5)
        self.play(FadeIn(s5_3), FadeIn(ans5), Indicate(s5_2, color=GOLD), run_time=1.4)
        self.wait(6.0)
