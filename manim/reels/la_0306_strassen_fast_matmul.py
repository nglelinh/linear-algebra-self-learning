"""Reel LA 03-06 (>= 3 min): Thuật toán nhân ma trận nhanh Strassen (7 phép nhân thay vì 8)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verified Strassen math block for A=[[1,2],[3,4]], B=[[5,6],[7,8]]
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
a11, a12, a21, a22 = 1, 2, 3, 4
b11, b12, b21, b22 = 5, 6, 7, 8
M1 = (a11 + a22) * (b11 + b22)   # 5 * 13 = 65
M2 = (a21 + a22) * b11           # 7 * 5 = 35
M3 = a11 * (b12 - b22)           # 1 * (-2) = -2
M4 = a22 * (b21 - b11)           # 4 * 2 = 8
M5 = (a11 + a12) * b22           # 3 * 8 = 24
M6 = (a21 - a11) * (b11 + b12)   # 2 * 11 = 22
M7 = (a12 - a22) * (b21 + b22)   # (-2) * 15 = -30
C_str = np.array([[M1 + M4 - M5 + M7, M3 + M5], [M2 + M4, M1 - M2 + M3 + M6]])
assert C_str.tolist() == (A @ B).tolist() == [[19, 22], [43, 50]]
assert (4**3, 7**2) == (64, 49)


class StrassenFastMatmul(Scene):
    def construct(self):
        stars = make_starfield(85, seed=306)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · THUẬT TOÁN NHÂN NHANH", color=GOLD, size=22, y=6.75, w=8.0)
        title = gradient_serif("Thuật Toán Strassen:\n7 Phép Nhân Thay Vì 8", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1 (~37s)
        act_banner(self, 1, "Phá Vỡ Giới Hạn Cổ Điển O(n³)", "Tại sao 7 phép nhân khối 2×2 lại tạo nên cuộc cách mạng?", color=GOLD, hold=5.0)
        step_cards(self, "Từ 8 nhánh đệ quy xuống còn 7 nhánh đệ quy", [
            ("1. Cách truyền thống (8 phép nhân khối)", "Nhân 2 ma trận 2×2 cần 8 phép nhân và 4 phép cộng.\nĐệ quy cho cỡ n = 2ᵏ tốn 8ᵏ = n³ phép nhân!", CORAL),
            ("2. Ý tưởng thiên tài của Volker Strassen (1969)", "Dùng thêm vài phép cộng trừ rẻ tiền để giảm từ 8 xuống 7 tích M₁..M₇!\nSố phép nhân giảm thành 7ᵏ = n^(log₂7) ≈ n^2.807!", CYAN),
            ("3. Khoảng cách phình to theo lũy thừa", "Ở n = 1,024: cách thường tốn 1.07 tỷ phép nhân,\ncòn Strassen chỉ tốn 282 triệu — nhanh hơn gần 3.8 lần!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Motion-first scaling curve 8^k vs 7^k (~44s)
        act_banner(self, 2, "Đồ Thị Tăng Tốc Theo Kích Thước n", "Quan sát khoảng cách giữa O(n³) và O(n^2.807) từ k = 1 đến k = 10!", color=CYAN, hold=4.5)

        bg_box = RoundedRectangle(
            width=7.8, height=5.3, corner_radius=0.22,
            color=CYAN, fill_color="#071f24", fill_opacity=0.88, stroke_width=2.2
        ).move_to([0, 0.55, 0])
        ax = Axes(
            x_range=(1, 10, 1), y_range=(0, 9.5, 2),
            x_length=6.8, y_length=4.3,
            axis_config={"include_numbers": False, "color": TEAL, "stroke_width": 2.0},
            tips=False,
        ).move_to([0, 0.55, 0])
        stage = VGroup(bg_box, ax)
        lbl_x = Text("Lũy thừa k  (cỡ ma trận n = 2ᵏ)", font=SANS, font_size=20, color=TEAL).next_to(stage, DOWN, buff=0.2)
        lbl_y = Text("log₁₀(Số phép nhân)", font=SANS, font_size=20, color=TEAL).next_to(stage, UP, buff=0.18)
        self.play(FadeIn(stage), FadeIn(lbl_x), FadeIn(lbl_y), run_time=1.2)

        k_trk = ValueTracker(1.5)

        def get_curves():
            kv = k_trk.get_value()
            ks = np.linspace(1.0, kv, 60)
            pts_std = [ax.c2p(k, k * np.log10(8)) for k in ks]
            pts_str = [ax.c2p(k, k * np.log10(7)) for k in ks]
            c_std = VMobject(color=CORAL, stroke_width=4.5).set_points_as_corners(pts_std)
            c_str = VMobject(color=MINT, stroke_width=4.5).set_points_as_corners(pts_str)
            d_std = Dot(pts_std[-1], color=CORAL, radius=0.09)
            d_str = Dot(pts_str[-1], color=MINT, radius=0.09)
            n_val = int(round(2 ** kv))
            ops_std = 8 ** kv
            ops_str = 7 ** kv
            ratio = ops_std / max(1.0, ops_str)
            info = Text(
                f"k = {kv:.1f}  (n ≈ {n_val})   |   Tỉ lệ tiết kiệm: {ratio:.2f}×",
                font=SANS, font_size=22, color=GOLD
            ).move_to([0, -2.85, 0])
            leg = Text(
                f"Đỏ: n³ ≈ {ops_std:.2e}   |   Xanh: Strassen ≈ {ops_str:.2e}",
                font=SANS, font_size=21, color=WHITE
            ).move_to([0, -3.55, 0])
            return VGroup(c_std, c_str, d_std, d_str, info, leg)

        curves_v = always_redraw(get_curves)
        self.add(curves_v)
        self.wait(2.5)
        self.play(k_trk.animate.set_value(6.0), run_time=6.0, rate_func=linear)
        self.wait(3.0)
        self.play(k_trk.animate.set_value(10.0), run_time=7.0, rate_func=smooth)
        cap_s = view_caption("Ở n = 1,024 (k = 10): giảm từ 1.07 tỷ xuống 282 triệu phép nhân!", color=MINT, size=23, y=-4.45, w=8.0)
        self.play(FadeIn(cap_s), run_time=0.8)
        self.wait(6.5)
        clear_except(self, keep)

        # ACT 3 (~38s)
        act_banner(self, 3, "Tự Tay Tính 7 Tích Strassen", "Kiểm chứng với A = [[1, 2], [3, 4]] và B = [[5, 6], [7, 8]]", color=LAVENDER, hold=4.5)
        step_cards(self, "Tính 7 tích phụ M₁..M₇ rồi cộng trừ ra đáp án", [
            ("Bước 1 · Tính M₁, M₂, M₃, M₄", "M₁ = (1+4)(5+8) = 65  |  M₂ = (3+4)·5 = 35\nM₃ = 1·(6−8) = −2  |  M₄ = 4·(7−5) = 8.", CYAN),
            ("Bước 2 · Tính M₅, M₆, M₇", "M₅ = (1+2)·8 = 24  |  M₆ = (3−1)(5+6) = 22\nM₇ = (2−4)(7+8) = −30.", GOLD),
            ("Bước 3 · Lắp ghép lại 4 ô của C = AB", "c₁₁ = 65+8−24−30 = 19  |  c₁₂ = −2+24 = 22\nc₂₁ = 35+8 = 43  |  c₂₂ = 65−35−2+22 = 50 (khớp 100%!).", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4 (~36s)
        act_banner(self, 4, "Khi Nào Thực Tế Dùng Strassen?", "Cân bằng giữa số phép nhân, bộ nhớ đệm và sai số làm tròn", color=PINK, hold=4.5)
        step_cards(self, "Ba lưu ý kỹ thuật trong thư viện BLAS & AI", [
            ("1. Điểm cắt lai (Hybrid Crossover)", "Với ma trận nhỏ (n ≤ 64), chi phí cộng thêm 18 phép cộng trừ khiến Strassen chậm hơn!\nThư viện thực tế chỉ đệ quy Strassen khi lớn, xuống n ≤ 64 thì chuyển về nhân thường.", CYAN),
            ("2. Độ ổn định số (Numerical Stability)", "Strassen trừ các khối lớn rồi cộng lại nên sai số dấu phẩy động hơi cao hơn chuẩn.\nCần cân nhắc với ma trận có số điều kiện lớn.", CORAL),
            ("3. Đường đua sau Strassen: ω ≈ 2.37", "Coppersmith–Winograd và AlphaTensor tìm được số mũ nhỏ hơn nữa,\nnhưng hằng số ẩn quá lớn nên Strassen vẫn phổ biến nhất trong thực tế.", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5 (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Đếm số phép nhân ở cấp n = 4", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Để nhân hai ma trận vuông cỡ 4×4 bằng 2 tầng đệ quy Strassen,\nbạn cần thực hiện đúng bao nhiêu phép nhân vô hướng so với 64 phép của cách thường?", GOLD),
            ("Đáp án chuẩn xác", "Đúng 7² = 49 phép nhân (tiết kiệm 15 phép nhân ngay từ cỡ 4×4)!\nỞ cỡ n = 8, tỉ lệ là 7³ = 343 so với 8³ = 512.", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
