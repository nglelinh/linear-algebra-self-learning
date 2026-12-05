"""Reel LA 02-03 (>= 3 phút): Khử Gauss (REF) và Gauss–Jordan (RREF)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verify 3x3 example: x+y+z=6, 2x+3y+z=11, x-y+2z=5 -> (1, 2, 3)
A3 = np.array([[1, 1, 1], [2, 3, 1], [1, -1, 2]], dtype=float)
b3 = np.array([6, 11, 5], dtype=float)
assert np.allclose(np.linalg.solve(A3, b3), [1.0, 2.0, 3.0])

class GaussJordanElimination(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1203)
        self.add(stars)
        badge = view_caption("CHƯƠNG 2 · BÀI 03 · KHỬ GAUSS & GAUSS–JORDAN", color=GOLD, size=22, y=6.75)
        title = gradient_serif("Khử Gauss (REF) &\nGauss–Jordan (RREF)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        act_banner(self, 1, "Bậc Thang (REF) vs Bậc Thang Rút Gọn (RREF)", "Hai đích đến của thuật toán quan trọng nhất Đại số tuyến tính!", color=GOLD, hold=5.0)
        step_cards(self, "Phân biệt nhanh REF và RREF", [
            ("Dạng Bậc Thang — REF (Khử Gauss)", "• Mọi hàng toàn 0 nằm dưới cùng.\n• Phần tử trụ (pivot) mỗi hàng nằm BÊN PHẢI trụ hàng trên.\n• Toàn bộ ô BÊN DƯỚI mỗi trụ đều bằng 0 → giải bằng thế ngược!", CYAN),
            ("Dạng Rút Gọn — RREF (Gauss–Jordan)", "• Mọi phần tử trụ đều bằng ĐÚNG 1.\n• Toàn bộ ô cả BÊN DƯỚI lẫn BÊN TRÊN mỗi trụ đều bằng 0!\n• Đọc thẳng nghiệm ngay lập tức không cần thế ngược!", MINT),
            ("Tính DUY NHẤT tuyệt vời của RREF", "Một ma trận có thể có nhiều REF khác nhau, nhưng chỉ có DUY NHẤT\nMỘT dạng RREF dù bạn khử theo thứ tự nào!", GOLD),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 2, "Hoạt Ảnh Khử Ma Trận 3×3 Từng Bước", "Theo dõi phần tử trụ (vàng) tạo hình bậc thang số 0 (xanh) → RREF!", color=CYAN, hold=4.5)

        def make_mat_card(rows_str, step_lbl, note_str, col, pivots=()):
            box = RoundedRectangle(width=7.4, height=3.8, corner_radius=0.25, color=col, fill_color="#091620", fill_opacity=0.95, stroke_width=2.5).move_to([0, 0.45, 0])
            hdr = Text(step_lbl, font=SANS, font_size=24, color=col).move_to([0, 2.85, 0])
            grid = VGroup()
            for r_i, row in enumerate(rows_str):
                for c_i, val in enumerate(row):
                    x = -2.35 + c_i * 1.45 + (0.35 if c_i == 3 else 0.0)
                    y = 1.45 - r_i * 1.0
                    is_p = (r_i, c_i) in pivots
                    t_col = GOLD if is_p else (MINT if c_i == 3 else (TEAL if val == "0" else WHITE))
                    t = Text(val, font=SANS, font_size=32, color=t_col).move_to([x, y, 0])
                    if is_p:
                        ring = RoundedRectangle(width=0.95, height=0.72, corner_radius=0.12, color=GOLD, stroke_width=2.2).move_to([x, y, 0])
                        grid.add(ring)
                    grid.add(t)
            sep = DashedLine([1.28, 2.0, 0], [1.28, -1.1, 0], color=DIM if False else TEAL, stroke_width=2.0)
            note = Text(note_str, font=SANS, font_size=23, color=WHITE, line_spacing=1.25)
            if note.width > 7.8: note.scale_to_fit_width(7.8)
            note.move_to([0, -2.55, 0])
            return VGroup(hdr, box, sep, grid, note)

        m0 = make_mat_card([["1","1","1","6"], ["2","3","1","11"], ["1","-1","2","5"]],
                           "Khởi tạo [A | b]", "Chọn trụ 1 ở ô (1, 1) = 1. Mục tiêu: khử cột 1 về 0!", CYAN, pivots=[(0,0)])
        m1 = make_mat_card([["1","1","1","6"], ["0","1","-1","-1"], ["0","-2","1","-1"]],
                           "Pha xuôi 1: R₂ ← R₂ − 2R₁  |  R₃ ← R₃ − R₁", "Cột 1 sạch 0 bên dưới! Chuyển sang trụ 2 ở ô (2, 2) = 1.", GOLD, pivots=[(0,0),(1,1)])
        m2 = make_mat_card([["1","1","1","6"], ["0","1","-1","-1"], ["0","0","-1","-3"]],
                           "Pha xuôi 2: R₃ ← R₃ + 2R₂  (Đạt REF!)", "Đã tạo đủ bậc thang trên! Từ hàng 3 đọc ngay −z = −3 ⇒ z = 3.", PINK, pivots=[(0,0),(1,1),(2,2)])
        m3 = make_mat_card([["1","0","0","1"], ["0","1","0","2"], ["0","0","1","3"]],
                           "Pha ngược (Gauss–Jordan): Đạt RREF [I | x]!", "Đọc trực tiếp nghiệm duy nhất: x = 1, y = 2, z = 3!", MINT, pivots=[(0,0),(1,1),(2,2)])

        self.play(FadeIn(m0), run_time=1.0); self.wait(6.5)
        self.play(ReplacementTransform(m0, m1), run_time=1.2); self.wait(6.5)
        self.play(ReplacementTransform(m1, m2), run_time=1.2); self.wait(6.5)
        self.play(ReplacementTransform(m2, m3), run_time=1.2); self.wait(7.5)
        clear_except(self, keep)

        act_banner(self, 3, "Chi Phí Tính Toán: O(n³)", "Tại sao máy tính thích Khử Gauss + Thế ngược hơn Gauss–Jordan?", color=LAVENDER, hold=4.5)
        step_cards(self, "So sánh số phép nhân cộng (FLOPs) với ma trận n×n", [
            ("Khử Gauss + Thế ngược (Pha xuôi + thế)", "Tốn khoảng (2/3)·n³ phép tính.\nVới n = 1,000: ~667 triệu phép tính (chạy ~10 ms trên CPU hiện đại!).", CYAN),
            ("Gauss–Jordan (Khử sạch cả bên trên)", "Tốn khoảng 1.0·n³ phép tính (đắt hơn 50% so với Khử Gauss!).\nThường chỉ dùng để tìm ma trận nghịch đảo [A | I] → [I | A⁻¹] hoặc học tay!", GOLD),
            ("Đổi hàng chọn trụ (Partial Pivoting)", "Trên máy tính, LUÔN đổi hàng có |aᵢⱼ| lớn nhất lên làm trụ\nđể tránh chia cho số gần 0 làm nổ sai số dấu phẩy động!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 4, "3 Dấu Hiệu Nhận Biết Ngay Khi Khử", "Nhìn hàng cuối của ma trận bậc thang là biết ngay số nghiệm!", color=PINK, hold=4.5)
        step_cards(self, "Đọc vị hệ phương trình từ ma trận REF", [
            ("Xuất hiện hàng [0  0  0 | c] với c ≠ 0", "Nghĩa là 0 = c (VÔ LÝ!) ⇒ Hệ VÔ NGHIỆM ngay lập tức!", CORAL),
            ("Mọi cột biến đều có trụ (không có hàng vô lý)", "Không có biến tự do nào ⇒ Hệ có NGHIỆM DUY NHẤT!", MINT),
            ("Có ít nhất 1 cột biến KHÔNG có trụ", "Cột không có trụ tương ứng biến tự do t ∈ ℝ ⇒ VÔ SỐ NGHIỆM!", GOLD),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra điều kiện dạng RREF", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Ma trận [[1, 2, 0], [0, 0, 1], [0, 0, 0]] đã ở dạng Bậc thang rút gọn (RREF) chưa?", GOLD),
            ("Đáp án chuẩn xác", "RỒI! Các trụ ở (1, 1) và (2, 3) đều bằng 1, trên và dưới mọi trụ đều là 0!\nCột 2 không có trụ (số 2 là biến tự do x₂ = t) hoàn toàn hợp lệ trong RREF!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
