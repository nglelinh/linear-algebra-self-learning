"""Reel LA 02-02 (>= 3 phút): Ba phép biến đổi sơ cấp trên hàng & tính bảo toàn tập nghiệm."""
import math
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# System: x + y = 3, 2x - y = 0 -> unique solution (1, 2)
A = np.array([[1.0, 1.0], [2.0, -1.0]])
b = np.array([3.0, 0.0])
assert np.allclose(np.linalg.solve(A, b), [1.0, 2.0])

class ElementaryRowOperations(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1202)
        self.add(stars)
        badge = view_caption("CHƯƠNG 2 · BÀI 02 · PHÉP BIẾN ĐỔI SƠ CẤP HÀNG", color=GOLD, size=22, y=6.75)
        title = gradient_serif("3 Phép Biến Đổi Hàng\n& Bảo Toàn Tập Nghiệm", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        act_banner(self, 1, "Bí Quyết Giải Mọi Hệ Phương Trình", "Biến đổi hệ phức tạp thành hệ tam giác cực dễ — mà KHÔNG làm mất hay sinh thêm nghiệm!", color=GOLD, hold=5.0)
        step_cards(self, "Ba phép biến đổi sơ cấp duy nhất được phép dùng", [
            ("1. Đổi chỗ 2 hàng (Rᵢ ↔ Rⱼ)", "Đổi thứ tự viết hai phương trình: rõ ràng tập nghiệm giữ nguyên 100%!\nDùng để đưa phần tử trụ (pivot) khác 0 lên trên.", CYAN),
            ("2. Nhân 1 hàng với số c ≠ 0 (Rᵢ ← c·Rᵢ)", "Nhân hai vế với c ≠ 0: phương trình vẫn tương đương.\nCẤM nhân với c = 0 vì sẽ xóa sạch thông tin phương trình!", GOLD),
            ("3. Cộng bội 1 hàng vào hàng khác (Rᵢ ← Rᵢ + k·Rⱼ)", "Phép toán quyền năng nhất! Tạo số 0 dưới cột trụ\nvà luôn khả nghịch (chỉ cần trừ lại k·Rⱼ)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 2, "Hình Học: Đường Thẳng Xoay Nhưng Giao Điểm Bất Biến!", "Hệ x + y = 3 và 2x − y = 0: thực hiện R₂ ← R₂ − 2R₁ để khử x!", color=CYAN, hold=4.5)
        stage = make_projection_stage(size=5.4, center_y=0.45, grid_n=6, active_edges=("bottom", "left"))
        O = np.array([-0.8, -0.85, 0.0])
        sc = 0.78
        def pt(x, y): return O + np.array([x * sc, y * sc, 0.0])

        # Line 1: x + y = 3 -> (0,3) to (3,0)
        l1 = Line(pt(-0.5, 3.5), pt(3.5, -0.5), color=CYAN, stroke_width=4.0)
        lbl1 = Text("R₁: x + y = 3", font=SANS, font_size=21, color=CYAN).move_to(pt(2.6, 1.0))
        sol = VGroup(Dot(pt(1, 2), radius=0.16, color=MINT).set_opacity(0.38), Dot(pt(1, 2), radius=0.09, color=WHITE))
        sol_lbl = Text("Nghiệm (1, 2)", font=SANS, font_size=20, color=MINT).next_to(pt(1, 2), UP, buff=0.16)
        self.play(FadeIn(stage), Create(l1), FadeIn(lbl1), FadeIn(sol), FadeIn(sol_lbl), run_time=1.2)

        # Morph R2: (2 - 2t)x + (-1 - 2t)y = -6t, as t goes 0 -> 1: from 2x - y = 0 to -3y = -6 (y = 2!)
        t_trk = ValueTracker(0.0)
        def get_r2():
            t = t_trk.get_value()
            a = 2.0 - 2.0 * t
            b_c = -1.0 - 2.0 * t
            rhs = -6.0 * t
            # Two points on ax + b_c*y = rhs around x = 1, y = 2: direction vector is (-b_c, a)
            dx, dy = -b_c, a
            nrm = math.hypot(dx, dy)
            dx, dy = dx / nrm * 2.4, dy / nrm * 2.4
            p_a, p_b = pt(1.0 - dx, 2.0 - dy), pt(1.0 + dx, 2.0 + dy)
            col = PINK if t < 0.95 else GOLD
            eq_str = f"R₂ − {2*t:.1f}·R₁:  {a:.1f}x + ({b_c:.1f})y = {rhs:.1f}" if t < 0.98 else "R₂ mới:  −3y = −6   ⇔   y = 2 (NẰM NGANG!)"
            txt = Text(eq_str, font=SANS, font_size=23, color=col)
            if txt.width > 7.9: txt.scale_to_fit_width(7.9)
            txt.move_to([0, -3.25, 0])
            return VGroup(Line(p_a, p_b, color=col, stroke_width=4.5), txt)

        r2_v = always_redraw(get_r2)
        self.add(r2_v)
        self.wait(4.0)
        self.play(t_trk.animate.set_value(0.5), run_time=4.5, rate_func=linear)
        self.wait(3.5)
        self.play(t_trk.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        m_ok = view_caption("Đường R₂ xoay thành đường ngang y = 2 nhưng LUÔN đi qua giao điểm (1, 2)!", color=MINT, size=23, y=-4.35)
        self.play(FadeIn(m_ok), run_time=0.7)
        self.wait(6.5)
        clear_except(self, keep)

        act_banner(self, 3, "Tự Tay Biến Đổi Ma Trận Mở Rộng [A | b]", "Giải hệ 2×2 bằng chuỗi phép biến đổi sơ cấp chuẩn mực", color=LAVENDER, hold=4.5)
        step_cards(self, "Từ [A | b] ban đầu đến ma trận đơn vị [I | x]", [
            ("Ma trận mở rộng ban đầu", "[ 1   1 | 3 ]\n[ 2  −1 | 0 ]   (trụ hàng 1 là a₁₁ = 1 ≠ 0).", CYAN),
            ("Bước 1 · Khử xuống: R₂ ← R₂ − 2R₁ rồi chia −3", "[ 1   1 |  3 ]   →   [ 1  1 | 3 ]\n[ 0  −3 | −6 ]       [ 0  1 | 2 ]   (đọc ngay y = 2!).", GOLD),
            ("Bước 2 · Khử ngược lên: R₁ ← R₁ − R₂", "[ 1  0 | 1 ]\n[ 0  1 | 2 ]   ⇒   x = 1,  y = 2 (nghiệm duy nhất!).", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 4, "Tại Sao Tập Nghiệm Không Đổi?", "Tính khả nghịch (Reversibility) là linh hồn của phép biến đổi tương đương!", color=PINK, hold=4.5)
        step_cards(self, "Mỗi phép biến đổi sơ cấp đều có phép ngược tương ứng", [
            ("1. Đổi chỗ Rᵢ ↔ Rⱼ", "Phép ngược: đổi chỗ Rᵢ ↔ Rⱼ thêm một lần nữa!", CYAN),
            ("2. Nhân Rᵢ ← c·Rᵢ (c ≠ 0)", "Phép ngược: chia lại cho c (Rᵢ ← (1/c)·Rᵢ) — đòi hỏi c ≠ 0!", GOLD),
            ("3. Thay thế Rᵢ ← Rᵢ + k·Rⱼ", "Phép ngược: Rᵢ ← Rᵢ − k·Rⱼ.\nVì đi xuôi lẫn đi ngược đều hợp lệ ⇒ 2 hệ có CÙNG tập nghiệm 100%!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Cảnh giác lỗi sai chết người khi biến đổi hàng", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Có được phép thực hiện phép biến đổi R₂ ← 2R₂ − 2R₂ (hoặc thay R₂ bằng R₁)\nđể làm gọn ma trận không?", GOLD),
            ("Đáp án chuẩn xác", "TUYỆT ĐỐI KHÔNG! Phép đó tương đương nhân hàng 2 với c = 0 (không khả nghịch):\nbạn đã XÓA MẤT 1 phương trình và làm phình tập nghiệm từ 1 điểm thành vô số!", CORAL),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
