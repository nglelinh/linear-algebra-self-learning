"""Reel: Tính SVD — Motion-first visual edition (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 11_02)
A_svd = np.array([[1.0, 1.0], [0.0, 1.0], [1.0, 0.0]])
AtA_svd = A_svd.T @ A_svd
assert np.allclose(AtA_svd, [[2.0, 1.0], [1.0, 2.0]])
v1 = np.array([1.0, 1.0]) / np.sqrt(2)
v2 = np.array([1.0, -1.0]) / np.sqrt(2)
s1, s2 = np.sqrt(3.0), 1.0
u1 = (A_svd @ v1) / s1
u2 = (A_svd @ v2) / s2
u3 = np.array([1.0, -1.0, -1.0]) / np.sqrt(3)
assert np.allclose(u1, np.array([2.0, 1.0, 1.0]) / np.sqrt(6))
assert np.allclose(u2, np.array([0.0, -1.0, 1.0]) / np.sqrt(2))
assert np.isclose(np.dot(u1, u2), 0.0) and np.isclose(np.dot(u1, u3), 0.0) and np.isclose(np.dot(u2, u3), 0.0)
assert np.isclose(np.linalg.norm(A_svd, "fro") ** 2, s1 ** 2 + s2 ** 2)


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


class ComputingSVD(Scene):
    def construct(self):
        self.camera.background_color = "#050b14"
        bg = make_starfield(55, seed=1102)
        self.add(bg)

        # ---- TITLE (0–4.5s) ----
        title = gradient_serif("Tính phân rã SVD", size=54, colors=[CYAN, GOLD])
        sub = Text("Từ trị riêng của AᵀA  đến  A = UΣVᵀ", font=SANS, font_size=26, color=TEAL)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=UP * 0.3), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # =====================================================================
        # ACT 1: KHỬ U ĐỂ LỘ AᵀA = V(ΣᵀΣ)Vᵀ (4.6s – 41.0s)
        # =====================================================================
        c1 = act_chip(self, "1. Triệt tiêu U để lộ phương trình AᵀA", color=CYAN, hold=1.0)

        eq1 = Text("Aᵀ A  =  (V Σᵀ Uᵀ) (U Σ Vᵀ)", font=SANS, font_size=26, color=WHITE).move_to([0, 1.85, 0])
        hl_utu = RoundedRectangle(width=1.45, height=0.72, corner_radius=0.14, color=GOLD, stroke_width=3.0).move_to([1.12, 1.85, 0])
        lbl_utu = Text("UᵀU = I  (triệt tiêu!)", font=SANS, font_size=22, color=GOLD).move_to([0, 0.95, 0])

        eq2 = pill("AᵀA = V (ΣᵀΣ) Vᵀ    |    AAᵀ = U (ΣΣᵀ) Uᵀ", color=CYAN, y=-0.25, size=22)

        # Two symmetric properties boxes
        b_left = VGroup(
            RoundedRectangle(width=3.2, height=1.7, corner_radius=0.18, color=MINT, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("Cột của V", font=SANS, font_size=22, color=MINT).move_to([0, 0.42, 0]),
            Text("Vector riêng AᵀA", font=SANS, font_size=20, color=WHITE).move_to([0, -0.18, 0]),
        ).move_to([-1.8, -2.25, 0])

        b_right = VGroup(
            RoundedRectangle(width=3.2, height=1.7, corner_radius=0.18, color=PINK, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("Giá trị kỳ dị σᵢ", font=SANS, font_size=22, color=PINK).move_to([0, 0.42, 0]),
            Text("σᵢ = √λᵢ  (≥ 0)", font=SANS, font_size=22, color=WHITE).move_to([0, -0.18, 0]),
        ).move_to([1.8, -2.25, 0])

        f1 = pill("V là cơ sở trực chuẩn của AᵀA, còn σᵢ = √λᵢ", color=GOLD, y=-5.05, size=22)

        self.play(FadeIn(eq1), FadeIn(f1), run_time=1.4)
        self.wait(4.5)
        self.play(Create(hl_utu), FadeIn(lbl_utu), run_time=1.4)
        self.wait(5.0)
        self.play(FadeIn(eq2, scale=0.9), run_time=1.4)
        self.wait(5.5)
        self.play(FadeIn(b_left, shift=UP * 0.2), FadeIn(b_right, shift=UP * 0.2), run_time=1.6)
        self.wait(13.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 2: QUY TRÌNH 4 BƯỚC VỚI VÍ DỤ 3×2 (41.0s – 83.0s)
        # =====================================================================
        c2 = act_chip(self, "2. Quy trình 4 bước tính tay SVD (3×2)", color=GOLD, hold=1.0)

        mA = VGroup(
            RoundedRectangle(width=2.2, height=2.1, corner_radius=0.16, color=CYAN, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("A (3×2)", font=SANS, font_size=20, color=CYAN).move_to([0, 0.72, 0]),
            Text("1   1\n0   1\n1   0", font=SANS, font_size=24, color=WHITE).move_to([0, -0.22, 0]),
        ).move_to([-2.15, 1.75, 0])

        mAtA = VGroup(
            RoundedRectangle(width=2.6, height=2.1, corner_radius=0.16, color=GOLD, fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2),
            Text("AᵀA (2×2)", font=SANS, font_size=20, color=GOLD).move_to([0, 0.72, 0]),
            Text("2   1\n1   2", font=SANS, font_size=26, color=WHITE).move_to([0, -0.20, 0]),
        ).move_to([1.85, 1.75, 0])

        arr_12 = Arrow(mA.get_right(), mAtA.get_left(), buff=0.12, color=GOLD, stroke_width=3.0)

        steps_data = [
            ("B1–2:", "λ = 3, 1  ⇒  σ₁ = √3, σ₂ = 1;  v₁, v₂ = (1,±1)/√2", CYAN, -0.25),
            ("B3:", "u₁ = Av₁/√3 = (2,1,1)/√6,   u₂ = Av₂/1 = (0,−1,1)/√2", MINT, -1.45),
            ("B4:", "Bổ sung u₃ ⊥ u₁, u₂  ⇒  u₃ = (1,−1,−1)/√3  (Null Aᵀ)", PINK, -2.65),
        ]
        s_cards = VGroup()
        for tag, txt, col, y in steps_data:
            b = RoundedRectangle(width=6.9, height=0.95, corner_radius=0.16, color=col,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.0).move_to([0, y, 0])
            t = Text(f"{tag}  {txt}", font=SANS, font_size=19, color=WHITE).move_to([0, y, 0])
            s_cards.add(VGroup(b, t))

        f2 = pill("A = √3 u₁v₁ᵀ + 1 u₂v₂ᵀ   (tổng lớp hạng 1)", color=GOLD, y=-5.05, size=23)

        self.play(FadeIn(mA), GrowArrow(arr_12), FadeIn(mAtA), FadeIn(f2), run_time=1.8)
        self.wait(6.5)
        for sc in s_cards:
            self.play(FadeIn(sc, shift=UP * 0.2), run_time=1.4)
            self.wait(8.5)
        self.wait(2.4)

        clear_except(self, bg)

        # =====================================================================
        # ACT 3: CẢNH BÁO KHÔNG TÍNH U VÀ V ĐỘC LẬP! (83.0s – 119.5s)
        # =====================================================================
        c3 = act_chip(self, "3. Bẫy dấu ±: đừng tính U và V độc lập!", color=CORAL, hold=1.0)

        # Animate v1 -> Av1 / σ1 = u1, vs flipping u1 -> -u1 breaks UΣV^T = -A
        ax3_l = Axes(x_range=[-1.5, 1.5, 1], y_range=[-1.5, 1.5, 1], x_length=2.8, y_length=2.8,
                     axis_config={"color": "#455a64", "stroke_width": 1.6}).move_to([-1.95, 0.35, 0])
        ax3_r = Axes(x_range=[-1.5, 1.5, 1], y_range=[-1.5, 1.5, 1], x_length=2.8, y_length=2.8,
                     axis_config={"color": "#455a64", "stroke_width": 1.6}).move_to([1.95, 0.35, 0])

        t_l = Text("Không gian V", font=SANS, font_size=21, color=CYAN).move_to([-1.95, 2.15, 0])
        t_r = Text("Không gian U", font=SANS, font_size=21, color=GOLD).move_to([1.95, 2.15, 0])

        v_ar = Arrow(ax3_l.c2p(0, 0), ax3_l.c2p(0.85, 0.85), buff=0, color=CYAN, stroke_width=4.8)
        u_good = Arrow(ax3_r.c2p(0, 0), ax3_r.c2p(0.85, 0.85), buff=0, color=MINT, stroke_width=4.8)
        u_bad = Arrow(ax3_r.c2p(0, 0), ax3_r.c2p(-0.85, -0.85), buff=0, color=CORAL, stroke_width=4.8)

        bridge = CurvedArrow([-0.8, 1.3, 0], [0.8, 1.3, 0], angle=-0.5, color=GOLD, stroke_width=3.2)
        b_lbl = Text("uᵢ = Avᵢ / σᵢ", font=SANS, font_size=22, color=GOLD).move_to([0, 2.05, 0])

        st_good = Text("Khớp dấu: UΣVᵀ = +A  ✓", font=SANS, font_size=23, color=MINT).move_to([0, -2.05, 0])
        st_bad = Text("Độc lập bị ngược dấu: UΣVᵀ = −A  ✗", font=SANS, font_size=23, color=CORAL).move_to([0, -2.05, 0])
        f3 = pill("Nếu m < n: tính U từ AAᵀ nhỏ hơn rồi lấy vᵢ = Aᵀuᵢ/σᵢ", color=CORAL, y=-5.05, size=20)

        self.play(Create(ax3_l), Create(ax3_r), FadeIn(t_l, t_r), GrowArrow(v_ar), FadeIn(f3), run_time=1.6)
        self.wait(4.5)
        self.play(Create(bridge), FadeIn(b_lbl), GrowArrow(u_good), FadeIn(st_good), run_time=1.8)
        self.wait(8.5)
        self.play(ReplacementTransform(u_good, u_bad), ReplacementTransform(st_good, st_bad), run_time=1.5)
        self.play(Indicate(u_bad, color=GOLD), run_time=1.2)
        self.wait(14.5)

        clear_except(self, bg)

        # =====================================================================
        # ACT 4: CHUẨN FROBENIUS ‖A‖_F² = Σ σᵢ² (119.5s – 152.5s)
        # =====================================================================
        c4 = act_chip(self, "4. Bảo toàn năng lượng: chuẩn Frobenius", color=MINT, hold=1.0)

        # Animate squared entries summing to 4, matching σ1^2 + σ2^2 = 3 + 1 = 4
        b_ent = RoundedRectangle(width=3.1, height=2.9, corner_radius=0.18, color=CYAN,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([-1.85, 0.35, 0])
        e_t1 = Text("Tổng bình phương A", font=SANS, font_size=20, color=CYAN).move_to([-1.85, 1.35, 0])
        e_t2 = Text("1² + 1² + 1² + 1²\n= 4", font=SANS, font_size=25, color=WHITE).move_to([-1.85, 0.15, 0])

        b_sig = RoundedRectangle(width=3.1, height=2.9, corner_radius=0.18, color=GOLD,
                                 fill_color="#09151f", fill_opacity=0.9, stroke_width=2.2).move_to([1.85, 0.35, 0])
        s_t1 = Text("Tổng bình phương σᵢ", font=SANS, font_size=20, color=GOLD).move_to([1.85, 1.35, 0])
        s_t2 = Text("(√3)² + 1²\n= 3 + 1 = 4", font=SANS, font_size=25, color=MINT).move_to([1.85, 0.15, 0])

        eq_mid = Text("=", font=SANS, font_size=46, color=GOLD).move_to([0, 0.35, 0])
        proof_box = pill("‖A‖_F² = tr(AᵀA) = Σ λᵢ(AᵀA) = Σ σᵢ²", color=MINT, y=-2.35, size=22)
        f4 = pill("Phép quay trực giao U, V giữ nguyên tổng năng lượng", color=MINT, y=-5.05, size=22)

        self.play(FadeIn(b_ent, e_t1, e_t2), FadeIn(eq_mid), FadeIn(b_sig, s_t1, s_t2), FadeIn(f4), run_time=1.8)
        self.wait(9.0)
        self.play(FadeIn(proof_box, shift=UP * 0.2), run_time=1.2)
        self.wait(18.0)

        clear_except(self, bg)

        # =====================================================================
        # ACT 5: TÍNH SVD TRÊN MÁY TÍNH — TRÁNH AᵀA! (152.5s – 185s)
        # =====================================================================
        c5 = act_chip(self, "5. Trên máy tính: tuyệt đối tránh lập AᵀA!", color=LAVENDER, hold=1.0)

        # Digit ruler comparison: 16 digits total
        ruler_bg = Rectangle(width=6.4, height=0.72, color="#395366", fill_color="#0b1824", fill_opacity=0.9, stroke_width=2.0).move_to([0, 1.55, 0])
        r_lbl = Text("Độ chính xác float64: tối đa 16 chữ số", font=SANS, font_size=22, color=WHITE).move_to([0, 2.28, 0])

        # Normal equations lose 2*8 = 16 digits -> 0 left!
        bar_bad = Rectangle(width=6.4, height=0.68, color=CORAL, fill_color=CORAL, fill_opacity=0.65, stroke_width=2.0).move_to([0, -0.05, 0])
        t_bad = Text("Lập AᵀA: κ(AᵀA) = (10⁸)² = 10¹⁶  →  MẤT SẠCH!", font=SANS, font_size=20, color=CORAL).move_to([0, 0.62, 0])

        # Householder + QR keeps κ(A) = 10^8 -> 8 digits safe!
        bar_good = Rectangle(width=3.2, height=0.68, color=MINT, fill_color=MINT, fill_opacity=0.72, stroke_width=2.0).move_to([1.6, -1.75, 0])
        t_good = Text("Householder + QR trực tiếp: κ = 10⁸ → CÒN 8 CHỮ SỐ!", font=SANS, font_size=19, color=MINT).move_to([0, -1.08, 0])

        f5 = pill("LAPACK / NumPy dùng Householder + QR trực tiếp trên A", color=LAVENDER, y=-5.05, size=21)

        self.play(FadeIn(r_lbl, ruler_bg), FadeIn(f5), run_time=1.4)
        self.wait(4.5)
        self.play(FadeIn(t_bad), GrowFromEdge(bar_bad, LEFT), run_time=1.8)
        self.wait(7.5)
        self.play(FadeIn(t_good), GrowFromEdge(bar_good, RIGHT), run_time=1.8)
        self.wait(12.5)
