"""Reel: Tiêu chuẩn Sylvester và phân rã Cholesky — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 10_05)
A_ch = np.array([[4.0, 2.0, 2.0], [2.0, 5.0, 3.0], [2.0, 3.0, 6.0]])
D1 = A_ch[0, 0]
D2 = np.linalg.det(A_ch[:2, :2])
D3 = np.linalg.det(A_ch)
assert np.isclose(D1, 4.0) and np.isclose(D2, 16.0) and np.isclose(D3, 64.0)

L_ch = np.linalg.cholesky(A_ch)
assert np.allclose(L_ch, [[2.0, 0.0, 0.0], [1.0, 2.0, 0.0], [1.0, 1.0, 2.0]])
assert np.allclose(L_ch @ L_ch.T, A_ch)
assert np.isclose(np.linalg.det(L_ch) ** 2, D3)

# Self-check: A_m = [[2,2,0],[2,5,m],[0,m,4]] => D3 = 24 - 2m^2 > 0 <=> |m| < 2*sqrt(3)
for m_val in [0.0, 3.0, -3.4]:
    Am = np.array([[2.0, 2.0, 0.0], [2.0, 5.0, m_val], [0.0, m_val, 4.0]])
    assert np.linalg.det(Am) > 0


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


class SylvesterCholesky(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1005)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Sylvester & Cholesky", size=54, colors=[CYAN, GOLD])
        sub = Text("Kiểm tra xác định dương  &  A = LLᵀ", font=SANS, font_size=27, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: TIÊU CHUẨN SYLVESTER — CẮT GÓC TĂNG DẦN (4.6s – 41.5s)
        # =====================================================================
        c1 = act_chip(self, "1. Tiêu chuẩn Sylvester: cắt góc trên trái", color=CYAN, hold=1.0)

        # 3x3 matrix grid centered at (0, 0.85)
        vals = [[4, 2, 2], [2, 5, 3], [2, 3, 6]]
        cell_sz = 1.28
        grid_origin = np.array([-cell_sz, 0.85 + cell_sz, 0])
        cells = VGroup()
        for r in range(3):
            for c in range(3):
                pos = grid_origin + np.array([c * cell_sz, -r * cell_sz, 0])
                sq = RoundedRectangle(width=1.14, height=1.14, corner_radius=0.14, color="#395366",
                                      fill_color="#09151f", fill_opacity=0.92, stroke_width=2.0).move_to(pos)
                tx = Text(str(vals[r][c]), font=SANS, font_size=34, color=WHITE).move_to(pos)
                cells.add(VGroup(sq, tx))

        f1 = pill("A xác định dương  ⇔  D₁ > 0, D₂ > 0, …, Dₙ > 0", color=CYAN, y=-5.05, size=22)

        self.play(FadeIn(cells), FadeIn(f1), run_time=1.4)
        self.wait(4.0)

        # Highlight 1x1 -> 2x2 -> 3x3 leading principal minors
        boxes_info = [
            (1, "D₁ = 4 > 0", MINT, -2.05),
            (2, "D₂ = 4·5 − 2² = 16 > 0", GOLD, -2.80),
            (3, "D₃ = det A = 64 > 0   ⇒   XĐ dương!", CYAN, -3.55),
        ]
        prev_hl = None
        for k, txt, col, y_txt in boxes_info:
            w = k * cell_sz + 0.04
            center = grid_origin + np.array([(k - 1) * cell_sz / 2, -(k - 1) * cell_sz / 2, 0])
            hl = RoundedRectangle(width=w, height=w, corner_radius=0.18, color=col,
                                  fill_color=col, fill_opacity=0.14, stroke_width=4.0).move_to(center)
            lb = Text(txt, font=SANS, font_size=24, color=col).move_to([0, y_txt, 0])
            if prev_hl is None:
                self.play(Create(hl), FadeIn(lb, shift=UP * 0.15), run_time=1.3)
            else:
                self.play(ReplacementTransform(prev_hl, hl), FadeIn(lb, shift=UP * 0.15), run_time=1.3)
            prev_hl = hl
            self.wait(7.2)

        self.wait(4.0)
        clear_except(self, bg)

        # =====================================================================
        # ACT 2: CẢNH BÁO BẪY NỬA XĐ DƯƠNG & TRỤ KHỬ GAUSS (41.5s – 78.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Trụ khử Gauss & bẫy nửa xác định", color=CORAL, hold=1.0)

        # Top card: Pivot ratio d_k = D_k / D_{k-1}
        piv = RoundedRectangle(width=6.8, height=2.2, corner_radius=0.2, color=MINT,
                               fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0, 1.45, 0])
        pt1 = Text("Khử Gauss không đổi hàng:  A = L₀ D L₀ᵀ", font=SANS, font_size=20, color=MINT).move_to([0, 2.08, 0])
        pt2 = Text("d₁ = D₁ = 4   |   d₂ = D₂/D₁ = 4   |   d₃ = D₃/D₂ = 4", font=SANS, font_size=18, color=GOLD).move_to([0, 1.35, 0])
        pt3 = Text("Mọi trụ dₖ > 0  ⇒  lấy căn √dₖ ra Cholesky!", font=SANS, font_size=21, color=CYAN).move_to([0, 0.72, 0])

        # Bottom card: Counterexample for PSD trap
        trp = RoundedRectangle(width=6.8, height=2.45, corner_radius=0.2, color=CORAL,
                               fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0, -1.65, 0])
        tt1 = Text("Cảnh báo: KHÔNG đổi > 0 thành ≥ 0 cho nửa XĐ!", font=SANS, font_size=18, color=CORAL).move_to([0, -0.90, 0])
        tt2 = Text("B = [ 0   0 ;  0  −1 ]", font=SANS, font_size=26, color=WHITE).move_to([0, -1.55, 0])
        tt3 = Text("D₁ = 0,  D₂ = 0   nhưng   xᵀBx = −x₂² < 0 !", font=SANS, font_size=21, color=PINK).move_to([0, -2.30, 0])

        f2 = pill("Nửa XĐ dương: phải xét MỌI định thức con chính", color=CORAL, y=-5.05, size=22)

        self.play(FadeIn(piv, pt1, pt2, pt3), run_time=1.6)
        self.wait(11.5)
        self.play(FadeIn(trp, tt1, tt2, tt3), FadeIn(f2), run_time=1.6)
        self.play(Indicate(tt3, color=GOLD), run_time=1.2)
        self.wait(17.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: PHÂN RÃ CHOLESKY A = LLᵀ TỪNG CỘT (78.0s – 119.0s)
        # =====================================================================
        c3 = act_chip(self, "3. Phân rã Cholesky A = LLᵀ theo từng cột", color=GOLD, hold=1.0)

        # Show A on left-top, build L on right-top, live step pill in middle
        a_box = VGroup(
            RoundedRectangle(width=3.0, height=2.6, corner_radius=0.18, color=CYAN,
                             fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("A", font=SANS, font_size=24, color=CYAN).move_to([0, 0.95, 0]),
            Text("4   2   2", font=SANS, font_size=26, color=WHITE).move_to([0, 0.30, 0]),
            Text("2   5   3", font=SANS, font_size=26, color=WHITE).move_to([0, -0.25, 0]),
            Text("2   3   6", font=SANS, font_size=26, color=WHITE).move_to([0, -0.80, 0]),
        ).move_to([-1.85, 1.35, 0])

        l_bg = RoundedRectangle(width=3.0, height=2.6, corner_radius=0.18, color=GOLD,
                                fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([1.85, 1.35, 0])
        l_hd = Text("L (tam giác dưới)", font=SANS, font_size=21, color=GOLD).move_to([1.85, 2.30, 0])

        # Grid coordinates inside L box
        l_entries = [
            [(1.10, 1.65), (1.85, 1.65), (2.60, 1.65)],
            [(1.10, 1.10), (1.85, 1.10), (2.60, 1.10)],
            [(1.10, 0.55), (1.85, 0.55), (2.60, 0.55)],
        ]
        # Zeros in upper triangle
        zeros = VGroup(
            Text("0", font=SANS, font_size=26, color="#546e7a").move_to([1.85, 1.65, 0]),
            Text("0", font=SANS, font_size=26, color="#546e7a").move_to([2.60, 1.65, 0]),
            Text("0", font=SANS, font_size=26, color="#546e7a").move_to([2.60, 1.10, 0]),
        )
        f3 = pill("A = LLᵀ  (căn bậc hai tam giác duy nhất, ℓⱼⱼ > 0)", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(a_box), FadeIn(l_bg, l_hd, zeros), FadeIn(f3), run_time=1.5)
        self.wait(3.0)

        # Column 1
        st1 = pill("Cột 1: ℓ₁₁ = √4 = 2,  ℓ₂₁ = 2/2 = 1,  ℓ₃₁ = 2/2 = 1", color=CYAN, y=-1.05, size=21)
        col1_t = VGroup(
            Text("2", font=SANS, font_size=28, color=CYAN).move_to([1.10, 1.65, 0]),
            Text("1", font=SANS, font_size=28, color=CYAN).move_to([1.10, 1.10, 0]),
            Text("1", font=SANS, font_size=28, color=CYAN).move_to([1.10, 0.55, 0]),
        )
        self.play(FadeIn(st1), LaggedStart(*[FadeIn(t, scale=1.3) for t in col1_t], lag_ratio=0.25), run_time=1.8)
        self.wait(7.5)

        # Column 2
        st2 = pill("Cột 2: ℓ₂₂ = √(5 − 1²) = 2,  ℓ₃₂ = (3 − 1·1)/2 = 1", color=MINT, y=-2.15, size=21)
        col2_t = VGroup(
            Text("2", font=SANS, font_size=28, color=MINT).move_to([1.85, 1.10, 0]),
            Text("1", font=SANS, font_size=28, color=MINT).move_to([1.85, 0.55, 0]),
        )
        self.play(FadeIn(st2), LaggedStart(*[FadeIn(t, scale=1.3) for t in col2_t], lag_ratio=0.3), run_time=1.6)
        self.wait(8.0)

        # Column 3
        st3 = pill("Cột 3: ℓ₃₃ = √(6 − 1² − 1²) = 2   |   (det L)² = 8² = 64!", color=GOLD, y=-3.25, size=20)
        col3_t = Text("2", font=SANS, font_size=28, color=GOLD).move_to([2.60, 0.55, 0])
        self.play(FadeIn(st3), FadeIn(col3_t, scale=1.4), run_time=1.5)
        self.wait(11.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: TỐC ĐỘ n³/3 & GIẢI HỆ Ly = b, Lᵀx = y (119.0s – 154.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Nhanh gấp đôi LU & ổn định tuyệt đối", color=MINT, hold=1.0)

        # Animated speed comparison bar chart: LU (2n^3/3) vs Cholesky (n^3/3)
        bar_tr = ValueTracker(0.0)

        def make_speed():
            p = bar_tr.get_value()
            g = VGroup()
            # LU bar
            w_lu = max(5.4 * p, 0.08)
            b_lu = Rectangle(width=w_lu, height=0.72, color=CORAL, fill_color=CORAL, fill_opacity=0.65, stroke_width=2.2)
            b_lu.move_to([-2.7 + w_lu / 2, 1.75, 0])
            t_lu = Text("Phân rã LU:  ⅔ n³ phép toán", font=SANS, font_size=21, color=CORAL).move_to([0, 2.38, 0])

            # Cholesky bar (half!)
            w_ch = max(2.7 * p, 0.08)
            b_ch = Rectangle(width=w_ch, height=0.72, color=MINT, fill_color=MINT, fill_opacity=0.75, stroke_width=2.2)
            b_ch.move_to([-2.7 + w_ch / 2, 0.25, 0])
            t_ch = Text("Cholesky:  ⅓ n³ phép toán (nhanh gấp 2!)", font=SANS, font_size=21, color=MINT).move_to([0, 0.88, 0])
            g.add(t_lu, b_lu, t_ch, b_ch)
            return g

        spd_dyn = always_redraw(make_speed)

        # Solve flow: Ax = b -> Ly = b (forward) -> L^T x = y (backward)
        flow = VGroup(
            RoundedRectangle(width=2.0, height=1.1, corner_radius=0.16, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([-2.4, -2.05, 0]),
            Text("Ly = b\nThế tiến", font=SANS, font_size=20, color=CYAN).move_to([-2.4, -2.05, 0]),
            Arrow([-1.32, -2.05, 0], [-0.48, -2.05, 0], buff=0, color=GOLD, stroke_width=3.2),
            RoundedRectangle(width=2.1, height=1.1, corner_radius=0.16, color=GOLD, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([0.62, -2.05, 0]),
            Text("Lᵀx = y\nThế lùi", font=SANS, font_size=20, color=GOLD).move_to([0.62, -2.05, 0]),
            Arrow([1.72, -2.05, 0], [2.42, -2.05, 0], buff=0, color=MINT, stroke_width=3.2),
            Text("x", font=SANS, font_size=34, color=MINT).move_to([2.85, -2.05, 0]),
        )
        f4 = pill("Gặp số ≤ 0 dưới căn  ⇒  dừng ngay (không XĐ dương)", color=MINT, y=-5.05, size=21)

        self.add(spd_dyn)
        self.play(FadeIn(f4), run_time=0.8)
        self.play(bar_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(5.0)
        self.play(FadeIn(flow, shift=UP * 0.2), run_time=1.8)
        self.wait(16.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: ỨNG DỤNG SINH MẪU GAUSS NHIỀU CHIỀU x = μ + Lz (154.5s – 186s)
        # =====================================================================
        c5 = act_chip(self, "5. Ứng dụng: Sinh mẫu Gauss x = μ + Lz", color=LAVENDER, hold=1.0)

        ax5 = Axes(
            x_range=[-4.2, 4.2, 1], y_range=[-4.2, 4.2, 1],
            x_length=5.6, y_length=5.0,
            axis_config={"color": "#455a64", "stroke_width": 1.8, "include_tip": True},
        ).move_to([0, -0.35, 0])

        rng = np.random.default_rng(1005)
        z_iso = rng.normal(0, 0.72, (2, 120))
        L2 = np.array([[2.0, 0.0], [1.0, 1.5]])  # Sigma = L2 L2^T = [[4, 2], [2, 3.25]]
        g_tr = ValueTracker(0.0)

        def make_gauss():
            s = g_tr.get_value()
            M = (1 - s) * np.eye(2) + s * L2
            pts = M @ z_iso
            col = interpolate_color(ManimColor(CYAN), ManimColor(GOLD), s)
            g = VGroup(*[Dot(ax5.c2p(pts[0, i], pts[1, i]), color=col, radius=0.055, fill_opacity=0.82) for i in range(120)])
            txt = "z ~ N(0, I)  (độc lập)" if s < 0.2 else ("x = Lz ~ N(0, LLᵀ = Σ)!" if s > 0.8 else "Biến đổi tuyến tính  z → Lz ...")
            g.add(Text(txt, font=SANS, font_size=22, color=col).move_to([0, 2.65, 0]))
            return g

        g_dyn = always_redraw(make_gauss)
        f5 = pill("Cov(Lz) = L Cov(z) Lᵀ = LLᵀ = Σ   (Monte Carlo!)", color=LAVENDER, y=-5.05, size=22)

        self.play(Create(ax5), FadeIn(f5), run_time=1.4)
        self.add(g_dyn)
        self.wait(4.5)
        self.play(g_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(11.0)
