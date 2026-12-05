"""Reel LA 02-04 (>= 3 phút): Số nghiệm, Biến tự do, Hạng ma trận & Định lý Rouché–Capelli."""
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

class RankAndSolutions(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1204)
        self.add(stars)
        badge = view_caption("CHƯƠNG 2 · BÀI 04 · SỐ NGHIỆM, BIẾN TỰ DO & HẠNG", color=GOLD, size=21, y=6.75)
        title = gradient_serif("Hạng Ma Trận (Rank)\n& Định Lý 3 Trường Hợp", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        act_banner(self, 1, "Bất Biến Quan Trọng Nhất: Hạng rank(A)", "Hạng r = số phần tử trụ = số phương trình ĐỘC LẬP thực sự trong hệ!", color=GOLD, hold=5.0)
        step_cards(self, "Định lý Kronecker–Capelli (Rouché–Capelli)", [
            ("Hạng của A và ma trận mở rộng [A | b]", "r = rank(A) là số trụ trong A;  r̄ = rank([A | b]) là số trụ trong [A | b].\nLuôn thỏa:  r ≤ r̄ ≤ r + 1   và   r ≤ min(m, n)!", CYAN),
            ("Điều kiện CẦN VÀ ĐỦ để hệ có nghiệm", "Hệ Ax = b CÓ NGHIỆM  ⇔  rank(A) = rank([A | b])!\n(Tức b nằm trong không gian cột Col(A), không sinh thêm trụ ở cột cuối!).", MINT),
            ("Công thức đếm số biến tự do", "Số biến trụ = r   |   Số biến tự do = n − r.\n(Tổng: Số biến trụ + Số biến tự do = Tổng số ẩn n!)", GOLD),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 2, "Sơ Đồ Quyết Định 3 Trường Hợp Số Nghiệm", "Một hệ tuyến tính CHỈ có đúng 0, 1, hoặc ∞ nghiệm — không bao giờ có 2 nghiệm!", color=CYAN, hold=4.5)

        # Visual animated comparison of 3 cases with n=3 unknowns
        cases = [
            ("TRƯỜNG HỢP 1 · VÔ NGHIỆM (0 nghiệm)", "rank(A) < rank([A | b])", "Hàng cuối có dạng [0  0  0 | 5] → mâu thuẫn 0 = 5!\nHình học: 2 mặt phẳng song song không bao giờ cắt nhau.", CORAL),
            ("TRƯỜNG HỢP 2 · NGHIỆM DUY NHẤT (1 nghiệm)", "rank(A) = rank([A | b]) = n", "Số biến tự do = n − r = 0 (mọi cột đều có trụ!).\nHình học: 3 mặt phẳng cắt nhau tại ĐÚNG 1 điểm duy nhất.", MINT),
            ("TRƯỜNG HỢP 3 · VÔ SỐ NGHIỆM (∞ nghiệm)", "rank(A) = rank([A | b]) < n", "Có (n − r) ≥ 1 biến tự do → tập nghiệm là đường thẳng (1D)\nhoặc mặt phẳng (2D) chứa vô hạn điểm!", GOLD),
        ]
        hdr = view_caption("So sánh 3 kịch bản của hệ Ax = b (m phương trình, n ẩn)", color=TEAL, size=24, y=3.65)
        self.play(FadeIn(hdr), run_time=0.7)
        for i, (h, eq, d, col) in enumerate(cases):
            y = 2.05 - i * 2.55
            box = RoundedRectangle(width=7.9, height=2.25, corner_radius=0.22, color=col, fill_color="#0a161f", fill_opacity=0.95, stroke_width=2.4).move_to([0, y, 0])
            t1 = Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.72, 0])
            t2 = Text(eq, font=SANS, font_size=26, color=WHITE).move_to([0, y + 0.16, 0])
            t3 = Text(d, font=SANS, font_size=19, color=TEAL, line_spacing=1.22)
            if t3.width > 7.3: t3.scale_to_fit_width(7.3)
            t3.move_to([0, y - 0.56, 0])
            self.play(FadeIn(VGroup(box, t1, t2, t3), shift=UP * 0.2), run_time=1.0)
            self.wait(7.5)
        clear_except(self, keep)

        act_banner(self, 3, "Tự Tay Tìm Hạng & Biểu Diễn Nghiệm Tham Số", "Hệ 2 phương trình 4 ẩn (m = 2 < n = 4): luôn có ít nhất 2 biến tự do!", color=LAVENDER, hold=4.5)
        step_cards(self, "RREF:  [1, 2, 0, −1 | 3]  và  [0, 0, 1, 4 | 5]", [
            ("Bước 1 · Xác định biến trụ và biến tự do", "Cột trụ: cột 1 (x₁) và cột 3 (x₃)  ⇒  rank(A) = 2.\nCột tự do: cột 2 (x₂ = s) và cột 4 (x₄ = t)  ⇒  n − r = 4 − 2 = 2 biến tự do!", CYAN),
            ("Bước 2 · Rút biến trụ theo biến tự do", "Từ hàng 1: x₁ = 3 − 2s + t.\nTừ hàng 2: x₃ = 5 − 4t.", GOLD),
            ("Bước 3 · Viết dưới dạng vectơ tham số", "x = (3, 0, 5, 0) + s·(−2, 1, 0, 0) + t·(1, 0, −4, 1)!\nTập nghiệm là một mặt phẳng 2 chiều trong không gian ℝ⁴!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 4, "Tại Sao Không Bao Giờ Có Đúng 2 Nghiệm?", "Một chứng minh cực đẹp chỉ mất 2 dòng đại số tuyến tính!", color=PINK, hold=4.5)
        step_cards(self, "Chứng minh nếu có 2 nghiệm khác nhau thì có VÔ SỐ nghiệm", [
            ("Giả sử x₁ ≠ x₂ đều là nghiệm của Ax = b", "Tức là A·x₁ = b và A·x₂ = b.", CYAN),
            ("Xét điểm x(t) = (1 − t)·x₁ + t·x₂  với mọi t ∈ ℝ", "A·x(t) = (1 − t)·A x₁ + t·A x₂ = (1 − t)b + tb = b!\nĐúng với MỌI số thực t ∈ ℝ → cả đường thẳng đi qua x₁, x₂ đều là nghiệm!", GOLD),
            ("Hệ quả quan trọng cho hệ 'béo' (m < n)", "Khi số phương trình ít hơn số ẩn (m < n): rank(A) ≤ m < n!\nDo đó hệ m < n KHÔNG BAO GIỜ có nghiệm duy nhất (chỉ vô nghiệm hoặc ∞)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Thử thách đếm biến tự do", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Ma trận A cỡ 4×6 có rank(A) = 3 và hệ Ax = b có nghiệm.\nTập nghiệm của hệ có bao nhiêu biến tự do?", GOLD),
            ("Đáp án chuẩn xác", "Số biến tự do = n − r = 6 − 3 = 3 biến tự do!\n(Lưu ý: dùng SỐ CỘT n = 6, không phải số hàng m = 4!).", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
