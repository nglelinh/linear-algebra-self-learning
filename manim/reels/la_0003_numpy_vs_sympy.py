"""Reel LA 00-03 (>= 3 phút): Làm việc với ma trận trên máy tính — NumPy vs SymPy."""
import math
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

# Verify classic floating point & Hilbert ill-conditioning
assert abs((0.1 + 0.2) - 0.3) > 1e-17
H4 = np.array([[1.0/(i+j+1) for j in range(4)] for i in range(4)])
cond_h4 = float(np.linalg.cond(H4))
assert cond_h4 > 15000

class NumPyVsSymPyMatrices(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1003)
        self.add(stars)
        badge = view_caption("CHƯƠNG 0 · BÀI 03 · MA TRẬN TRÊN MÁY TÍNH", color=GOLD, size=22, y=6.75)
        title = gradient_serif("NumPy vs SymPy:\nTốc Độ & Độ Chính Xác", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1: Two Worlds of Matrix Computation (~36s)
        act_banner(self, 1, "Hai Công Cụ Bổ Trợ Cho Đại Số Tuyến Tính", "Một bên nhanh như chớp (số thực 64-bit) — một bên chính xác tuyệt đối (phân số)!", color=GOLD, hold=5.0)
        step_cards(self, "So sánh trực diện NumPy và SymPy", [
            ("NumPy (Tính số — IEEE 754 float64)", "Chạy trên BLAS/LAPACK viết bằng C/Fortran: nhân ma trận 1000×1000\nchỉ mất ~15 mili-giây! Nhưng mọi số đều làm tròn ở 15–17 chữ số thập phân.", CYAN),
            ("SymPy (Tính ký hiệu — Symbolic Math)", "Lưu phân số 1/3, căn √2, tham số λ CHÍNH XÁC 100%, không sai số làm tròn!\nNhược điểm: chậm hơn hàng nghìn lần khi kích thước n > 20.", PINK),
            ("Triết lý dùng đúng việc", "Học lý thuyết, kiểm tra bài tập tay, tìm đa thức đặc trưng → SymPy.\nHuấn luyện AI, xử lý ảnh, giải hệ hàng triệu ẩn → NumPy / PyTorch!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Live Condition Number Explosion of Hilbert Matrix H_n (~48s)
        act_banner(self, 2, "Cạm Bẫy Số Học: Ma Trận Hilbert Hₙ", "Hᵢⱼ = 1 / (i + j − 1): tăng kích thước n từ 2 → 10 xem số điều kiện κ(Hₙ) nổ tung!", color=CORAL, hold=4.5)

        n_trk = ValueTracker(2.0)
        def get_hilb():
            nv = int(round(n_trk.get_value()))
            H = np.array([[1.0/(i+j+1) for j in range(nv)] for i in range(nv)])
            kappa = float(np.linalg.cond(H))
            log_k = math.log10(max(1.0, kappa))
            digits_lost = min(16.0, log_k)
            col = MINT if digits_lost < 4 else (GOLD if digits_lost < 10 else CORAL)

            g = VGroup()
            t1 = Text(f"Ma trận Hilbert {nv}×{nv}:  κ(H) = {kappa:.2e}", font=SANS, font_size=26, color=col)
            if t1.width > 7.9: t1.scale_to_fit_width(7.9)
            t1.move_to([0, 2.35, 0])

            # 16-digit float64 precision bar showing how many digits survive!
            t2 = Text(f"Số chữ số chính xác còn lại trong float64: {max(0.0, 16.0 - digits_lost):.1f} / 16", font=SANS, font_size=23, color=WHITE).move_to([0, 0.85, 0])
            bg = RoundedRectangle(width=7.0, height=0.72, corner_radius=0.16, color=CORAL, fill_color="#2a0d14", fill_opacity=0.92, stroke_width=2.0).move_to([0, -0.15, 0])
            surv_ratio = max(0.02, (16.0 - digits_lost) / 16.0)
            bar = RoundedRectangle(width=max(0.15, surv_ratio * 6.84), height=0.52, corner_radius=0.12, fill_color=col, fill_opacity=0.92, stroke_width=0).move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.08)

            note = Text(
                "Float64 chỉ có ~16 chữ số có nghĩa.\nKhi κ(A) ≈ 10¹³, phép giải số mất tới 13 chữ số chính xác!",
                font=SANS, font_size=22, color=TEAL, line_spacing=1.3
            )
            if note.width > 7.6: note.scale_to_fit_width(7.6)
            note.move_to([0, -2.15, 0])
            g.add(t1, t2, bg, bar, note)
            return g

        hilb_v = always_redraw(get_hilb)
        self.add(hilb_v)
        self.wait(3.5)
        self.play(n_trk.animate.set_value(5.0), run_time=5.0, rate_func=linear)
        self.wait(4.0)
        self.play(n_trk.animate.set_value(10.0), run_time=6.5, rate_func=linear)
        warn = view_caption("Ở n = 10: κ(H₁₀) > 10¹³ — NumPy mất gần sạch độ chính xác, còn SymPy vẫn ĐÚNG 100%!", color=CORAL, size=23, y=-3.85)
        self.play(FadeIn(warn), run_time=0.7)
        self.wait(7.0)
        clear_except(self, keep)

        # ACT 3: Worked Code Comparison (np.linalg.solve vs inv(A) @ b) (~38s)
        act_banner(self, 3, "Quy Tắc Vàng Khi Code NumPy", "Tuyệt đối tránh dùng np.linalg.inv(A) @ b để giải hệ Ax = b!", color=LAVENDER, hold=4.5)
        step_cards(self, "Ba phép kiểm chứng quan trọng trong Python", [
            ("1. Không bao giờ dùng '==' cho số thực!", "0.1 + 0.2 == 0.3 trả về FALSE (vì ra 0.30000000000000004)!\nLuôn dùng np.allclose(A @ x, b) thay vì dấu bằng tuyệt đối.", CORAL),
            ("2. Dùng np.linalg.solve(A, b) thay vì inv(A) @ b", "solve() dùng phân rã LU trực tiếp: nhanh gấp 2–3 lần VÀ sai số làm tròn\nnhỏ hơn rất nhiều so với tính ma trận nghịch đảo rồi mới nhân!", CYAN),
            ("3. Dùng SymPy để tự kiểm bài tập giải tích", "Matrix([[1, 2], [3, 4]]).rref() và .eigenvals() trả về đúng phân số & căn thức!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4: Matrix Multiplication Operator '@' vs Elementwise '*' (~36s)
        act_banner(self, 4, "Bẫy Kinh Điển Của Người Mới Dùng NumPy", "Nhầm lẫn giữa phép nhân ma trận '@' và nhân từng phần tử '*'!", color=PINK, hold=4.5)
        step_cards(self, "Hai lỗi gây mất hàng giờ debug", [
            ("1. A * B  ≠  A @ B", "Trong NumPy, A * B là nhân Hadamard (từng ô tương ứng)!\nPhép nhân ma trận đại số tuyến tính BẮT BUỘC phải viết A @ B!", CORAL),
            ("2. Mảng 1D (n,) vs Vectơ cột (n, 1)", "v = np.array([1, 2, 3]) có shape (3,): chuyển vị v.T VẪN là (3,)!\nMuốn chuyển vị thực sự giữa cột và hàng, dùng v.reshape(-1, 1).", GOLD),
            ("3. Copy vs View trong cắt lát (Slicing)", "B = A[:2, :2] dùng CHUNG vùng nhớ với A — sửa B là làm hỏng A!\nGọi A[:2, :2].copy() khi cần bản sao độc lập.", CYAN),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5: Quick Self-Check Quiz (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Chọn đúng công cụ & hàm chuẩn trong Python", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Cần giải hệ 5,000 phương trình tuyến tính 5,000 ẩn Ax = b trên máy tính.\nBạn chọn SymPy, np.linalg.inv(A) @ b, hay np.linalg.solve(A, b)?", GOLD),
            ("Đáp án chuẩn xác", "Chọn np.linalg.solve(A, b)! SymPy sẽ treo máy ở n = 5,000,\ncòn inv(A) @ b vừa chậm hơn vừa tích lũy sai số dấu phẩy động nặng hơn!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
