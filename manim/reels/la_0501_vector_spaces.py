"""Reel: Không gian vector — Định nghĩa và Ví dụ (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified math block
p_coef = np.array([1, 2, 0])
q_coef = np.array([3, -1, 1])
assert (p_coef + q_coef).tolist() == [4, 1, 1]
assert (2 * p_coef).tolist() == [2, 4, 0]
# Exotic space V = (0, +inf): x (+) y = x*y, c (*) x = x^c
oplus = lambda x, y: x * y
odot = lambda c, x: x ** c
assert oplus(3, 1) == 3  # zero vector is 1
assert np.isclose(oplus(3, 1/3), 1.0)
assert odot(0, 7) == 1
assert odot(2, 3) == 9 and oplus(9, 3) == 27


class VectorSpaces(Scene):
    def construct(self):
        stars = make_starfield(85, seed=501)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · KHÔNG GIAN VECTOR", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Không Gian Vector:\nVượt Khỏi Mũi Tên", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~38s): Polynomials -> tuples + 4 classic vector spaces
        act_banner(self, 1, "Từ Đa Thức Đến Bộ Số", "Mọi đối tượng cộng và nhân vô hướng được đều là 'vector'", color=GOLD, hold=4.5)

        poly_box = RoundedRectangle(width=7.8, height=2.2, corner_radius=0.22, color=CYAN, fill_color="#0a161f", fill_opacity=0.94, stroke_width=2.2).move_to([0, 2.25, 0])
        p_txt = Text("p(x) = 1 + 2x + 0x²     ↔     (1, 2, 0)", font=SANS, font_size=24, color=CYAN).move_to([0, 2.75, 0])
        q_txt = Text("q(x) = 3 − 1x + 1x²     ↔     (3, −1, 1)", font=SANS, font_size=24, color=PINK).move_to([0, 2.15, 0])
        s_txt = Text("p + q = 4 + 1x + 1x²   ↔     (4, 1, 1)", font=SANS, font_size=25, color=MINT).move_to([0, 1.50, 0])
        self.play(FadeIn(poly_box), FadeIn(p_txt), run_time=1.1)
        self.wait(3.5)
        self.play(FadeIn(q_txt), run_time=0.9)
        self.wait(3.0)
        self.play(FadeIn(s_txt), run_time=0.9)
        self.wait(4.5)

        worlds = [
            ("ℝⁿ", "Bộ n số thực", CYAN, [-2.05, -0.45]),
            ("Mₘₓₙ", "Ma trận m×n (ảnh số)", GOLD, [2.05, -0.45]),
            ("Pₙ", "Đa thức bậc ≤ n", PINK, [-2.05, -2.45]),
            ("F(ℝ)", "Mọi hàm số f: ℝ→ℝ", MINT, [2.05, -2.45]),
        ]
        w_cards = VGroup()
        for sym, desc, col, pos in worlds:
            b = RoundedRectangle(width=3.65, height=1.55, corner_radius=0.20, color=col, fill_color="#0b1520", fill_opacity=0.92, stroke_width=2.2).move_to([pos[0], pos[1], 0])
            t1 = Text(sym, font=SERIF, font_size=32, color=col).move_to([pos[0], pos[1] + 0.30, 0])
            t2 = Text(desc, font=SANS, font_size=20, color=WHITE).move_to([pos[0], pos[1] - 0.32, 0])
            c = VGroup(b, t1, t2)
            self.play(FadeIn(c, scale=0.95), run_time=0.7)
            self.wait(2.2)
            w_cards.add(c)

        cap_w = view_caption("Tất cả dùng CHUNG một bộ máy định lý đại số tuyến tính!", color=GOLD, size=24, y=-4.15, w=8.0)
        self.play(FadeIn(cap_w), run_time=0.9)
        self.wait(5.5)
        clear_except(self, keep)

        # ACT 2 (~34s): 2 Closures + 8 Axioms + Consequences
        act_banner(self, 2, "2 Điều Kiện Đóng & 8 Tiên Đề", "Bộ luật tối thiểu để mọi phép toán hoạt động nhất quán", color=CYAN, hold=4.5)
        step_cards(self, "Cấu trúc của một không gian vector V trên ℝ", [
            ("Tính đóng (quan trọng nhất khi kiểm tra!)", "u, v ∈ V ⇒ u + v ∈ V  và  c ∈ ℝ, v ∈ V ⇒ c·v ∈ V.\nCộng hay nhân số không bao giờ đẩy bạn ra khỏi V!", GOLD),
            ("Tám tiên đề đại số quen thuộc", "Cộng: giao hoán, kết hợp, có vector 0, có phần tử đối −v.\nNhân số: 1·v = v, a(bv) = (ab)v, và hai luật phân phối.", CYAN),
            ("Bốn hệ quả rút ra trực tiếp từ tiên đề", "Vector 0 là duy nhất  |  0 · v = 0  |  c · 0 = 0  |  (−1)·v = −v.\nĐúng cho MỌI không gian, kể cả phép toán phi chuẩn!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 3 (~44s): Live visual counterexamples on 2D plane
        act_banner(self, 3, "Hoạt Ảnh 3 Phản Ví Dụ", "Thấy tận mắt khi nào một tập bị 'vỡ' tính đóng", color=CORAL, hold=4.5)

        orig = np.array([0.0, 0.35, 0.0])
        ax_x = Arrow(orig + LEFT * 3.5, orig + RIGHT * 3.5, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04)
        ax_y = Arrow(orig + DOWN * 2.6, orig + UP * 2.9, color=TEAL, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04)
        self.play(Create(ax_x), Create(ax_y), run_time=0.9)

        # Counterexample 1: Half-plane x >= 0
        hp = Rectangle(width=3.5, height=5.2, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=1.5).move_to(orig + RIGHT * 1.75)
        v_in = Arrow(orig, orig + RIGHT * 1.8, color=MINT, stroke_width=5.0, buff=0)
        l_in = Text("v = (1, 0) ∈ H", font=SANS, font_size=22, color=MINT).next_to(orig + RIGHT * 1.8, UP, buff=0.18)
        cap_c1 = view_caption("1. Nửa mặt phẳng H = {x ≥ 0}: nhân (−1) bắn ra ngoài!", color=CORAL, size=24, y=-3.25, w=8.0)
        self.play(FadeIn(hp), GrowArrow(v_in), FadeIn(l_in), FadeIn(cap_c1), run_time=1.1)
        self.wait(3.5)

        v_out = Arrow(orig, orig + LEFT * 1.8, color=CORAL, stroke_width=5.0, buff=0)
        l_out = Text("(−1)v = (−1, 0) ∉ H!", font=SANS, font_size=22, color=CORAL).next_to(orig + LEFT * 1.8, UP, buff=0.18)
        self.play(GrowArrow(v_out), FadeIn(l_out), run_time=1.0)
        self.wait(6.0)
        self.play(FadeOut(hp), FadeOut(v_in), FadeOut(l_in), FadeOut(v_out), FadeOut(l_out), FadeOut(cap_c1), run_time=0.7)

        # Counterexample 2: Line x + y = 1 missing origin
        ln = Line(orig + np.array([-1.4, 2.6, 0]), orig + np.array([2.6, -1.4, 0]), color=GOLD, stroke_width=3.8)
        o_dot = Dot(orig, radius=0.13, color=CORAL)
        o_ring = Circle(radius=0.28, color=CORAL, stroke_width=3.0).move_to(orig)
        cap_c2 = view_caption("2. Đường thẳng x + y = 1: KHÔNG chứa gốc (0, 0)!", color=CORAL, size=24, y=-3.25, w=8.0)
        self.play(Create(ln), FadeIn(o_dot), Create(o_ring), FadeIn(cap_c2), run_time=1.1)
        self.wait(7.0)
        self.play(FadeOut(ln), FadeOut(o_dot), FadeOut(o_ring), FadeOut(cap_c2), run_time=0.7)

        # Counterexample 3: Parabola y = x^2
        pts = [orig + np.array([x * 1.1, (x * x) * 0.85, 0]) for x in np.linspace(-1.75, 1.75, 60)]
        para_c = VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(pts)
        p1 = orig + np.array([1.1, 0.85, 0])
        p2 = orig + np.array([-1.1, 0.85, 0])
        p_sum = orig + np.array([0.0, 1.70, 0])
        a_p1 = Arrow(orig, p1, color=CYAN, stroke_width=4.0, buff=0)
        a_p2 = Arrow(orig, p2, color=CYAN, stroke_width=4.0, buff=0)
        a_ps = Arrow(orig, p_sum, color=CORAL, stroke_width=5.0, buff=0)
        dot_s = Dot(p_sum, radius=0.12, color=CORAL)
        cap_c3 = view_caption("3. Parabol y = x²: (1,1) + (−1,1) = (0,2) nhảy ra ngoài!", color=CORAL, size=24, y=-3.25, w=8.0)
        cap_c4 = view_caption("Đa thức bậc ĐÚNG 2 cũng hỏng: (x²+1) + (−x²) = 1 (bậc 0)!", color=GOLD, size=23, y=-4.15, w=8.0)
        self.play(Create(para_c), GrowArrow(a_p1), GrowArrow(a_p2), FadeIn(cap_c3), run_time=1.2)
        self.wait(2.5)
        self.play(GrowArrow(a_ps), FadeIn(dot_s), FadeIn(cap_c4), run_time=1.1)
        self.wait(8.5)
        clear_except(self, keep)

        # ACT 4 (~34s): Exotic space (0, +inf) & Real-world applications
        act_banner(self, 4, "Phép Toán Kỳ Lạ & Ứng Dụng", "Số dương với phép nhân cũng là một không gian vector!", color=LAVENDER, hold=4.5)
        step_cards(self, "Khi 'cộng' là nhân và 'vector 0' lại là số 1", [
            ("Không gian V = (0, +∞) với  x ⊕ y = xy,  c ⊙ x = xᶜ", "'Vector không' chính là số 1 (vì x ⊕ 1 = x·1 = x)!\nPhần tử đối của x là 1/x, và 0 ⊙ x = x⁰ = 1!", GOLD),
            ("Âm thanh số sống trong ℝ⁴⁴¹⁰⁰", "1 giây âm thanh lấy mẫu 44.100 lần là một vector.\nTrộn nhạc = cộng vector; tăng âm lượng = nhân vô hướng!", CYAN),
            ("Ảnh số & Hiệu ứng chuyển cảnh (Cross-fade)", "Ảnh xám 640×480 là ma trận trong M₄₈₀ₓ₆₄₀.\nChuyển cảnh mờ dần giữa A và B là (1−t)A + tB!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.2)
        clear_except(self, keep)

        # ACT 5 (~28s): Self-check quiz
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra nhanh một tập đa thức có là không gian vector", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Trong P₃, hai tập W₁ = {p : p(1) = 0} và W₂ = {p : p(1) = 1}:\ntập nào là không gian vector với phép toán thông thường?", GOLD),
            ("Đáp án chuẩn xác", "Chỉ có W₁ là không gian vector (chứa đa thức 0 và đóng).\nW₂ KHÔNG phải vì đa thức 0 có 0(1) = 0 ≠ 1!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=10.5)
        self.wait(4.5)
