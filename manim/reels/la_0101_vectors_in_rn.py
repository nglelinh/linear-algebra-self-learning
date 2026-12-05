"""Reel LA 01-01 (>= 3 phút): Vectơ trong R^n — Phép cộng, co giãn & Ảnh màu là vectơ."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import act_banner, step_cards, clear_except

u = np.array([2.0, 1.0])
v = np.array([1.0, 2.0])
assert np.allclose(u + v, [3.0, 3.0])

class VectorsInRn(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1101)
        self.add(stars)
        badge = view_caption("CHƯƠNG 1 · BÀI 01 · VECTƠ TRONG ℝⁿ", color=GOLD, size=23, y=6.75)
        title = gradient_serif("Vectơ Trong ℝⁿ:\nHình Học & Dữ Liệu Số", size=46, colors=(CYAN, LAVENDER, PINK), y=5.45)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.5)

        # ACT 1: Two Ways to View a Vector (~36s)
        act_banner(self, 1, "Hai Cách Nhìn Một Vectơ", "Nhà vật lý thấy mũi tên — nhà khoa học dữ liệu thấy danh sách số — nhà toán học hợp nhất cả hai!", color=GOLD, hold=5.0)
        step_cards(self, "Ba góc nhìn tạo nên sức mạnh của ℝⁿ", [
            ("1. Mũi tên có hướng & độ dài (Hình học)", "Trong ℝ² và ℝ³, vectơ u = (2, 1) là mũi tên xuất phát từ gốc O(0, 0)\nđi tới điểm (2, 1) — có thể tịnh tiến tự do giữ nguyên hướng & độ dài!", CYAN),
            ("2. Bộ n số thực có thứ tự (Khoa học dữ liệu)", "Một căn nhà = [diện tích, số phòng, khoảng cách trung tâm] ∈ ℝ³.\nMột ảnh màu 100×100 pixel RGB = một vectơ trong ℝ³⁰⁰⁰⁰!", GOLD),
            ("3. Hai phép toán sống còn của Không gian vectơ", "Cộng vectơ (u + v: nối đuôi nhau / hình bình hành)\nvà Nhân vô hướng (c·u: co giãn hoặc đảo chiều mũi tên)!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 2: Live Parallelogram Addition + Scalar Scaling Sweep (~48s)
        act_banner(self, 2, "Cộng Vectơ & Co Giãn Vô Hướng", "Quan sát quy tắc hình bình hành u + v và phép nhân c·u khi c chạy từ −1.5 → +2.0!", color=CYAN, hold=4.5)
        stage = make_projection_stage(size=5.4, center_y=0.45, grid_n=6, active_edges=("bottom", "left"))
        sc, cy = 0.72, 0.45
        O = np.array([-1.6, -1.15, 0.0])
        def pt(x, y): return O + np.array([x * sc, y * sc, 0.0])

        vec_u = Arrow(pt(0, 0), pt(2, 1), buff=0, color=CYAN, stroke_width=5.0)
        lbl_u = Text("u = (2, 1)", font=SANS, font_size=21, color=CYAN).next_to(pt(1.1, 0.35), DOWN, buff=0.1)
        vec_v = Arrow(pt(0, 0), pt(1, 2), buff=0, color=PINK, stroke_width=5.0)
        lbl_v = Text("v = (1, 2)", font=SANS, font_size=21, color=PINK).next_to(pt(0.2, 1.3), LEFT, buff=0.1)
        self.play(FadeIn(stage), GrowArrow(vec_u), FadeIn(lbl_u), GrowArrow(vec_v), FadeIn(lbl_v), run_time=1.3)
        self.wait(2.5)

        # Slide v to tip of u -> parallelogram + sum vector u + v
        v_copy = Arrow(pt(2, 1), pt(3, 3), buff=0, color=PINK, stroke_width=3.5, stroke_opacity=0.75)
        u_copy = DashedLine(pt(1, 2), pt(3, 3), color=CYAN, stroke_width=2.2, stroke_opacity=0.65)
        vec_sum = Arrow(pt(0, 0), pt(3, 3), buff=0, color=MINT, stroke_width=5.5)
        lbl_sum = Text("u + v = (3, 3)", font=SANS, font_size=23, color=MINT).next_to(pt(3, 3), UP, buff=0.12)
        self.play(TransformFromCopy(vec_v, v_copy), Create(u_copy), run_time=1.4)
        self.play(GrowArrow(vec_sum), FadeIn(lbl_sum), run_time=1.2)
        self.wait(4.5)

        # Now clear sum and sweep scalar c * u from -1.5 to +2.0 centered at stage center
        self.play(*[FadeOut(m) for m in [vec_u, lbl_u, vec_v, lbl_v, v_copy, u_copy, vec_sum, lbl_sum]], run_time=0.6)
        O2 = np.array([0.0, 0.45, 0.0])
        c_trk = ValueTracker(1.0)
        def get_scaled():
            c = c_trk.get_value()
            col = MINT if c > 0 else CORAL
            tip = O2 + np.array([c * 1.15, c * 0.575, 0.0])
            g = VGroup(Dot(O2, radius=0.07, color=WHITE))
            if abs(c) > 0.08:
                g.add(Arrow(O2, tip, buff=0, color=col, stroke_width=5.5))
            txt = Text(f"c = {c:+.2f}   ⇒   c·u = ({2*c:+.2f}, {1*c:+.2f})  ({'Cùng hướng' if c > 0 else 'ĐẢO NGƯỢC HƯỚNG!'})", font=SANS, font_size=23, color=col)
            if txt.width > 7.9: txt.scale_to_fit_width(7.9)
            txt.move_to([0, -3.25, 0])
            g.add(txt)
            return g

        sc_v = always_redraw(get_scaled)
        self.add(sc_v)
        self.play(c_trk.animate.set_value(2.0), run_time=3.5, rate_func=linear)
        self.wait(2.5)
        self.play(c_trk.animate.set_value(-1.5), run_time=5.5, rate_func=smooth)
        self.wait(4.5)
        clear_except(self, keep)

        # ACT 3: Worked Hand Calculation (Linear Combination 2u - 3v) (~38s)
        act_banner(self, 3, "Tự Tay Tính Tổ Hợp Tuyến Tính", "Cho u = (2, −1, 4) và v = (1, 3, −2) trong ℝ³: tính w = 2u − 3v", color=LAVENDER, hold=4.5)
        step_cards(self, "Tính từng tọa độ độc lập (Component-wise)", [
            ("Bước 1 · Nhân vô hướng 2u và 3v", "2u = 2·(2, −1, 4) = (4, −2, 8).\n3v = 3·(1, 3, −2) = (3, 9, −6).", CYAN),
            ("Bước 2 · Trừ từng tọa độ tương ứng", "w = (4 − 3,  −2 − 9,  8 − (−6)) = (1, −11, 14) ∈ ℝ³!", GOLD),
            ("Bước 3 · Điểm giữa đoạn thẳng AB", "Trung điểm M = ½(A + B) = 0.5·A + 0.5·B — một tổ hợp lồi kinh điển!\nTương tự, trộn 2 màu RGB theo tỉ lệ t và (1 − t) chính là cộng vectơ!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 4: Real-World Application — Color Images & Word Embeddings as Vectors (~36s)
        act_banner(self, 4, "Ứng Dụng: Ảnh Màu & Ngôn Ngữ Là Vectơ!", "Khi dữ liệu biến thành vectơ trong ℝⁿ, ta có thể cộng trừ cả... Ý NGHĨA!", color=PINK, hold=4.5)
        step_cards(self, "Ba ví dụ thực tế trong AI & Đồ họa", [
            ("1. Phối màu RGB ∈ [0, 255]³", "Đỏ (255, 0, 0) + Xanh lục (0, 255, 0) = Vàng (255, 255, 0)!\nLàm mờ ảnh = nhân toàn bộ vectơ ảnh với vô hướng c = 0.5.", CYAN),
            ("2. Word Embeddings (ℝ³⁰⁰ – ℝ⁴⁰⁹⁶)", "Phép tính nổi tiếng: vec('King') − vec('Man') + vec('Woman') ≈ vec('Queen')!\nChính là phép cộng trừ vectơ bình thường trong không gian nhiều chiều.", GOLD),
            ("3. 8 Tiên đề đại số bảo vệ mọi phép tính", "Giao hoán (u+v = v+u), Kết hợp, Phân phối c(u+v) = cu + cv\nđảm bảo ta rút gọn biểu thức vectơ y hệt số thực!", MINT),
        ], y_start=2.1, dy=2.25, step_hold=8.5)
        clear_except(self, keep)

        # ACT 5: Quick Self-Check Quiz (~32s)
        act_banner(self, 5, "Câu Hỏi Tự Kiểm Nhanh", "Kiểm tra trực giác hình học phép trừ vectơ", color=MINT, hold=4.0)
        step_cards(self, "Tự kiểm sau bài học", [
            ("Câu hỏi", "Trong mặt phẳng ℝ², nếu u và v đều xuất phát từ gốc O,\nthì vectơ hiệu (v − u) có điểm đầu và điểm cuối ở đâu?", GOLD),
            ("Đáp án chuẩn xác", "Vectơ (v − u) đi TỪ ĐẦU MÚT u TỚI ĐẦU MÚT v!\nKiểm chứng nhanh: u + (v − u) = v (đi theo u rồi cộng thêm v − u sẽ tới đúng v)!", MINT),
        ], y_start=1.4, dy=2.65, step_hold=11.0)
        self.wait(5.0)
