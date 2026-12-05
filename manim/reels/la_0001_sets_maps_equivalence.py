"""Reel LA 00-01 (>= 3 phút): Tập hợp, Ánh xạ (Đơn/Toàn/Song ánh) & Quan hệ tương đương."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

class SetsMapsEquivalence(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1001)
        self.add(stars)
        badge = view_caption("CHƯƠNG 0 · BÀI 01 · TẬP HỢP, ÁNH XẠ & QUAN HỆ", color=GOLD, size=22, y=6.75)
        title = gradient_serif("Ánh Xạ (Đơn · Toàn · Song)\n& Lớp Tương Đương", size=44, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1: Foundations of Linear Algebra (~36s)
        act_banner(self, 1, "Ngôn Ngữ Chung Của Đại Số Tuyến Tính", "Ma trận thực chất là ÁNH XẠ giữa hai tập hợp (không gian vectơ)!", color=GOLD, hold=5.0)
        step_cards(self, "Ba loại ánh xạ f : X → Y quyết định tính giải được của Ax = b", [
            ("1. Đơn ánh (Injective — 1-1)", "Hai đầu vào khác nhau LUÔN cho hai đầu ra khác nhau:\nf(x₁) = f(x₂) ⇒ x₁ = x₂. Hệ Ax = b có TỐI ĐA 1 nghiệm!", CYAN),
            ("2. Toàn ánh (Surjective — Lên)", "Mọi điểm y ∈ Y đều có ít nhất 1 đầu vào x bắn trúng:\nIm(f) = Y. Hệ Ax = b LUÔN CÓ NGHIỆM với mọi b!", GOLD),
            ("3. Song ánh (Bijective = Đơn + Toàn)", "Ghép cặp 1-1 hoàn hảo mọi phần tử của X và Y!\nChỉ song ánh mới tồn tại ánh xạ ngược f⁻¹ (ma trận khả nghịch A⁻¹)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Live Morphing Arrow Diagram: Not 1-1 -> Injective -> Surjective -> Bijective (~48s)
        act_banner(self, 2, "Trực Quan Hóa 3 Tính Chất Ánh Xạ", "Quan sát mũi tên bắn từ tập nguồn X sang tập đích Y!", color=CYAN, hold=4.5)

        ov_l = Ellipse(width=2.3, height=4.4, color=CYAN, fill_color="#071f24", fill_opacity=0.88, stroke_width=2.4).move_to([-2.15, 0.55, 0])
        ov_r = Ellipse(width=2.3, height=4.4, color=PINK, fill_color="#220c1b", fill_opacity=0.88, stroke_width=2.4).move_to([2.15, 0.55, 0])
        lx = Text("Nguồn X", font=SANS, font_size=23, color=CYAN).move_to([-2.15, 3.10, 0])
        ly = Text("Đích Y", font=SANS, font_size=23, color=PINK).move_to([2.15, 3.10, 0])
        self.play(FadeIn(ov_l), FadeIn(ov_r), FadeIn(lx), FadeIn(ly), run_time=1.0)

        def make_map_case(xs_y, ys_y, edges, title_txt, desc_txt, col):
            g = VGroup()
            xdots = [Dot([-2.15, y, 0], radius=0.11, color=CYAN) for y in xs_y]
            ydots = [Dot([2.15, y, 0], radius=0.11, color=PINK) for y in ys_y]
            for d in xdots + ydots: g.add(d)
            for i, j in edges:
                g.add(Arrow(xdots[i].get_center(), ydots[j].get_center(), buff=0.16, color=col, stroke_width=3.8, max_tip_length_to_length_ratio=0.18))
            t1 = Text(title_txt, font=SANS, font_size=26, color=col).move_to([0, -2.55, 0])
            t2 = Text(desc_txt, font=SANS, font_size=22, color=WHITE, line_spacing=1.25)
            if t2.width > 7.8: t2.scale_to_fit_width(7.8)
            t2.move_to([0, -3.45, 0])
            g.add(t1, t2)
            return g

        m1 = make_map_case([1.6, 0.55, -0.5], [1.6, 0.55, -0.5], [(0, 0), (1, 0), (2, 1)],
                           "KHÔNG đơn ánh · KHÔNG toàn ánh", "2 điểm đâm chung 1 đích (mất thông tin); điểm dưới bị bỏ sót!", CORAL)
        m2 = make_map_case([1.3, -0.2], [1.6, 0.55, -0.5], [(0, 0), (1, 2)],
                           "ĐƠN ÁNH (nhưng không toàn ánh)", "Không đâm chung đích (1-1), nhưng còn 1 điểm ở Y không ai bắn tới!", GOLD)
        m3 = make_map_case([1.6, 0.55, -0.5], [1.3, -0.2], [(0, 0), (1, 0), (2, 1)],
                           "TOÀN ÁNH (nhưng không đơn ánh)", "Mọi điểm ở Y đều được phủ kín, nhưng 2 điểm ở X trùng ảnh!", LAVENDER)
        m4 = make_map_case([1.6, 0.55, -0.5], [1.6, 0.55, -0.5], [(0, 0), (1, 1), (2, 2)],
                           "SONG ÁNH (Bijective — Khả nghịch!)", "Vừa đơn ánh vừa toàn ánh → đảo ngược mũi tên vẫn là ánh xạ hợp lệ f⁻¹!", MINT)

        self.play(FadeIn(m1), run_time=1.0); self.wait(6.5)
        self.play(ReplacementTransform(m1, m2), run_time=1.2); self.wait(6.5)
        self.play(ReplacementTransform(m2, m3), run_time=1.2); self.wait(6.5)
        self.play(ReplacementTransform(m3, m4), run_time=1.2); self.wait(7.5)
        clear_except(self, keep)

        # ACT 3: Worked Hand Check (f(x) = x^2 on R vs R+) (~38s)
        act_banner(self, 3, "Kiểm Chứng Bằng Hàm Số Quen Thuộc", "Cùng công thức f(x) = x² nhưng đổi tập nguồn / tập đích là đổi hẳn tính chất!", color=LAVENDER, hold=4.5)
        step_cards(self, "Thử kiểm tra f(x) = x² trên 3 miền khác nhau", [
            ("Trường hợp 1 · f : ℝ → ℝ", "• f(−2) = f(2) = 4 ⇒ KHÔNG đơn ánh!\n• Không có x ∈ ℝ nào để x² = −1 ⇒ KHÔNG toàn ánh!", CORAL),
            ("Trường hợp 2 · f : ℝ → [0, +∞)", "Mọi y ≥ 0 đều có x = √y bắn tới ⇒ TOÀN ÁNH!\nNhưng vẫn f(−2) = f(2) nên chưa đơn ánh.", GOLD),
            ("Trường hợp 3 · f : [0, +∞) → [0, +∞)", "Vừa đơn ánh vừa toàn ánh ⇒ SONG ÁNH!\nÁnh xạ ngược tồn tại duy nhất: f⁻¹(y) = √y!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4: Equivalence Relations & Partitioning (~38s)
        act_banner(self, 4, "Quan Hệ Tương Đương & Phân Hoạch Tập Hợp", "Phản xạ · Đối xứng · Bắc cầu chia tập hợp thành các 'ngăn' rời nhau hoàn hảo!", color=PINK, hold=4.5)
        step_cards(self, "Ứng dụng lớn trong Đại số tuyến tính", [
            ("3 tiên đề của Quan hệ tương đương (~)", "• Phản xạ: a ~ a   |   • Đối xứng: a ~ b ⇒ b ~ a\n• Bắc cầu: a ~ b và b ~ c ⇒ a ~ c.", CYAN),
            ("Ví dụ 1 · Đồng dư modulo 3 trên ℤ", "Chia toàn bộ số nguyên thành đúng 3 lớp rời nhau:\n[0] = {...,−3,0,3,...}  ·  [1] = {...,−2,1,4,...}  ·  [2] = {...,−1,2,5,...}!", GOLD),
            ("Ví dụ 2 · Ma trận đồng dạng (B = P⁻¹AP)", "Hai ma trận đồng dạng là hai góc nhìn của CÙNG 1 ánh xạ tuyến tính!\nChúng thuộc cùng 1 lớp tương đương → chung định thức, vết và trị riêng!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5: Quick Self-Check Quiz (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Liên hệ ánh xạ ngược & phép hợp", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Nếu ánh xạ tuyến tính f : ℝ³ → ℝ² đi từ không gian 3 chiều xuống 2 chiều,\nliệu f có thể là ĐƠN ÁNH (1-1) được không?", GOLD),
            ("Đáp án chuẩn xác", "KHÔNG THỂ! Ép 3 chiều xuống 2 chiều bắt buộc phải 'bóp dẹp' ít nhất 1 chiều\n(hạt nhân Ker(f) có số chiều ≥ 1) → vô số vectơ khác nhau cùng bắn về 0!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
