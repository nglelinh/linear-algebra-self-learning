from manim import *
import numpy as np

# Cấu hình 9:16 (1080x1920)
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#0B1020"

# Bảng màu thống nhất
C_CYAN = "#38BDF8"
C_VIOLET = "#A855F7"
C_ROSE = "#F43F5E"
C_GOLD = "#FACC15"
C_EMERALD = "#34D399"
C_PANEL = "#162038"
C_BORDER = "#334155"
C_MUTED = "#94A3B8"
C_TEXT = "#E2E8F0"

FONT_UI = "Inter"
FONT_MATH = "DejaVu Sans"


class FastMatMulReel(Scene):
    def construct(self):
        self._t = 0.0

        # Header cố định (y in [5.8, 7.1]), vùng an toàn đáy y in [-8.0, -5.0] giữ sạch
        title = Text("Nhân nhanh Ma trận lớn", font=FONT_UI, weight=BOLD, font_size=46, color=WHITE)
        title.move_to(UP * 6.85)
        self.caption = Text(
            "Bức tường cổ điển O(n³)",
            font=FONT_UI, font_size=26, color=C_CYAN
        ).next_to(title, DOWN, buff=0.22)

        self.step_play(FadeIn(title, shift=UP * 0.25), FadeIn(self.caption), run_time=1.2)

        # =====================================================================
        # CẢNH 1 (0.0s - 30.8s): BÀI TOÁN KINH ĐIỂN & BỨC TƯỜNG O(n³)
        # =====================================================================
        matA, cellsA = self._make_grid(4, 4, 0.44, C_CYAN, center=LEFT * 2.55 + UP * 3.15)
        matB, cellsB = self._make_grid(4, 4, 0.44, C_VIOLET, center=ORIGIN + UP * 3.15)
        matC, cellsC = self._make_grid(4, 4, 0.44, C_GOLD, center=RIGHT * 2.55 + UP * 3.15)
        sym_mul = Text("×", font=FONT_MATH, weight=BOLD, font_size=34, color=C_TEXT).move_to(LEFT * 1.28 + UP * 3.15)
        sym_eq = Text("=", font=FONT_MATH, weight=BOLD, font_size=34, color=C_TEXT).move_to(RIGHT * 1.28 + UP * 3.15)

        lblA = Text("A (n×n)", font=FONT_UI, font_size=22, color=C_CYAN).next_to(matA, UP, buff=0.2)
        lblB = Text("B (n×n)", font=FONT_UI, font_size=22, color=C_VIOLET).next_to(matB, UP, buff=0.2)
        lblC = Text("C (n×n)", font=FONT_UI, font_size=22, color=C_GOLD).next_to(matC, UP, buff=0.2)

        self.step_play(
            FadeIn(matA), FadeIn(matB), FadeIn(matC),
            FadeIn(sym_mul), FadeIn(sym_eq),
            FadeIn(lblA), FadeIn(lblB), FadeIn(lblC),
            run_time=1.8,
        )

        # Minh họa quét hàng i của A nhân cột j của B -> ô (i,j) của C
        for r, c in [(0, 0), (1, 2), (2, 1), (3, 3)]:
            row_hi = VGroup(*[cellsA[r][k] for k in range(4)])
            col_hi = VGroup(*[cellsB[k][c] for k in range(4)])
            self.step_play(
                row_hi.animate.set_fill(C_CYAN, opacity=0.85),
                col_hi.animate.set_fill(C_VIOLET, opacity=0.85),
                cellsC[r][c].animate.set_fill(C_GOLD, opacity=0.95),
                run_time=0.75,
            )
            self.step_play(
                row_hi.animate.set_fill(C_PANEL, opacity=0.9),
                col_hi.animate.set_fill(C_PANEL, opacity=0.9),
                run_time=0.35,
            )

        # Biểu đồ cột log10 số phép nhân n³ tăng bùng nổ
        bar_data = [("n = 10", "10³", 0.55, C_CYAN), ("n = 100", "10⁶", 1.15, C_VIOLET), ("n = 1.000", "10⁹", 1.85, C_GOLD), ("n = 10.000", "10¹²", 2.65, C_ROSE)]
        bars_g = VGroup()
        xs = [-2.7, -0.9, 0.9, 2.7]
        base_y = -3.35
        for idx, (nlbl, vlbl, h, col) in enumerate(bar_data):
            rect = Rectangle(width=1.15, height=h, fill_color=col, fill_opacity=0.88, stroke_width=0)
            rect.move_to(np.array([xs[idx], base_y + h / 2, 0]))
            t_top = Text(vlbl, font=FONT_MATH, weight=BOLD, font_size=24, color=col).next_to(rect, UP, buff=0.14)
            t_bot = Text(nlbl, font=FONT_UI, font_size=19, color=C_TEXT).next_to(rect, DOWN, buff=0.16)
            bars_g.add(VGroup(rect, t_top, t_bot))

        title_bars = Text("Số phép nhân cổ điển: n³", font=FONT_UI, weight=BOLD, font_size=26, color=C_ROSE).move_to(UP * 0.45)
        self.step_play(FadeIn(title_bars), run_time=0.8)
        for b in bars_g:
            self.step_play(FadeIn(b, shift=UP * 0.2), run_time=0.75)

        hook_pill = self._info_pill("Liệu có thể nhân nhanh hơn O(n³)?  (Strassen, 1969)", y=-4.35, border=C_GOLD, txt_color=C_GOLD)
        self.step_play(FadeIn(hook_pill, scale=1.05), run_time=1.0)
        self.pad_to(30.8)

        # =====================================================================
        # CẢNH 2 (30.8s - 58.4s): CHIA ĐỂ TRỊ CỔ ĐIỂN — 8 PHÉP NHÂN KHỐI 2x2
        # =====================================================================
        self._set_caption("Chia để trị cổ điển: 8 phép nhân khối", C_CYAN)
        self.step_play(
            FadeOut(matA), FadeOut(matB), FadeOut(matC),
            FadeOut(sym_mul), FadeOut(sym_eq), FadeOut(lblA), FadeOut(lblB), FadeOut(lblC),
            FadeOut(bars_g), FadeOut(title_bars), FadeOut(hook_pill),
            run_time=1.0,
        )

        blkA, bA = self._make_block2x2(["A₁₁", "A₁₂", "A₂₁", "A₂₂"], C_CYAN, center=LEFT * 2.6 + UP * 2.95)
        blkB, bB = self._make_block2x2(["B₁₁", "B₁₂", "B₂₁", "B₂₂"], C_VIOLET, center=ORIGIN + UP * 2.95)
        blkC, bC = self._make_block2x2(["C₁₁", "C₁₂", "C₂₁", "C₂₂"], C_GOLD, center=RIGHT * 2.6 + UP * 2.95)
        s_mul = Text("×", font=FONT_MATH, weight=BOLD, font_size=34, color=C_TEXT).move_to(LEFT * 1.3 + UP * 2.95)
        s_eq = Text("=", font=FONT_MATH, weight=BOLD, font_size=34, color=C_TEXT).move_to(RIGHT * 1.3 + UP * 2.95)

        self.step_play(FadeIn(blkA), FadeIn(blkB), FadeIn(blkC), FadeIn(s_mul), FadeIn(s_eq), run_time=1.4)

        eq_lines = [
            "C₁₁ = A₁₁·B₁₁ + A₁₂·B₂₁",
            "C₁₂ = A₁₁·B₁₂ + A₁₂·B₂₂",
            "C₂₁ = A₂₁·B₁₁ + A₂₂·B₂₁",
            "C₂₂ = A₂₁·B₁₂ + A₂₂·B₂₂",
        ]
        eq_objs = VGroup(*[
            Text(line, font=FONT_MATH, font_size=26, color=C_TEXT) for line in eq_lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to(DOWN * 0.45)

        count_lbl = Text("Số phép nhân khối: 0 / 8", font=FONT_UI, weight=BOLD, font_size=27, color=C_ROSE).move_to(DOWN * 2.65)
        self.step_play(FadeIn(count_lbl), run_time=0.6)

        for idx in range(4):
            new_cnt = Text(f"Số phép nhân khối: {(idx + 1) * 2} / 8", font=FONT_UI, weight=BOLD, font_size=27, color=C_ROSE).move_to(count_lbl)
            self.step_play(
                FadeIn(eq_objs[idx], shift=RIGHT * 0.2),
                bC[idx].animate.set_fill(C_GOLD, opacity=0.38),
                Transform(count_lbl, new_cnt),
                run_time=1.35,
            )

        rec_naive = self._info_pill("T(n) = 8·T(n/2) + O(n²)  ⇒  O(n^(log₂ 8)) = O(n³)", y=-3.95, border=C_ROSE, txt_color=C_TEXT)
        self.step_play(FadeIn(rec_naive, shift=UP * 0.2), run_time=1.2)
        self.pad_to(58.4)

        # =====================================================================
        # CẢNH 3 (58.4s - 91.2s): ĐỘT PHÁ STRASSEN (1969) — TỪ 8 XUỐNG 7
        # =====================================================================
        self._set_caption("Đột phá Strassen (1969): Từ 8 xuống 7 phép nhân", C_GOLD)
        self.step_play(
            FadeOut(blkA), FadeOut(blkB), FadeOut(blkC), FadeOut(s_mul), FadeOut(s_eq),
            FadeOut(eq_objs), FadeOut(count_lbl), FadeOut(rec_naive),
            run_time=1.0,
        )

        # So sánh chi phí phép cộng vs phép nhân
        add_pill = self._info_pill("Phép cộng ma trận: O(n²)  —  Rất rẻ", y=4.4, border=C_EMERALD, txt_color=C_EMERALD)
        mul_pill = self._info_pill("Phép nhân ma trận: O(n³)  —  Nút thắt đắt đỏ", y=3.35, border=C_ROSE, txt_color=C_ROSE)
        self.step_play(FadeIn(add_pill, shift=RIGHT * 0.2), FadeIn(mul_pill, shift=LEFT * 0.2), run_time=1.5)

        # 7 tích trung gian M1..M7
        m_defs = [
            ("M₁", "(A₁₁ + A₂₂)(B₁₁ + B₂₂)", C_CYAN),
            ("M₂", "(A₂₁ + A₂₂) B₁₁", C_CYAN),
            ("M₃", "A₁₁ (B₁₂ − B₂₂)", C_VIOLET),
            ("M₄", "A₂₂ (B₂₁ − B₁₁)", C_VIOLET),
            ("M₅", "(A₁₁ + A₁₂) B₂₂", C_GOLD),
            ("M₆", "(A₂₁ − A₁₁)(B₁₁ + B₁₂)", C_ROSE),
            ("M₇", "(A₁₂ − A₂₂)(B₂₁ + B₂₂)", C_EMERALD),
        ]
        m_rows = VGroup()
        for name, expr, col in m_defs:
            tag = Text(f"{name} =", font=FONT_MATH, weight=BOLD, font_size=23, color=col)
            ex = Text(expr, font=FONT_MATH, font_size=22, color=C_TEXT)
            row = VGroup(tag, ex).arrange(RIGHT, buff=0.18)
            m_rows.add(row)
        m_rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(UP * 0.45)

        m_box = RoundedRectangle(
            corner_radius=0.2, width=7.9, height=4.15,
            fill_color=C_PANEL, fill_opacity=0.92, stroke_color=C_GOLD, stroke_width=2,
        ).move_to(m_rows.get_center())

        self.step_play(FadeIn(m_box), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in m_rows], lag_ratio=0.15), run_time=3.6)

        # Khôi phục 4 khối của C từ 7 tích
        c_recon = VGroup(
            Text("C₁₁ = M₁ + M₄ − M₅ + M₇", font=FONT_MATH, font_size=22, color=C_GOLD),
            Text("C₁₂ = M₃ + M₅", font=FONT_MATH, font_size=22, color=C_CYAN),
            Text("C₂₁ = M₂ + M₄", font=FONT_MATH, font_size=22, color=C_VIOLET),
            Text("C₂₂ = M₁ − M₂ + M₃ + M₆", font=FONT_MATH, font_size=22, color=C_EMERALD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(DOWN * 3.15)
        c_box = RoundedRectangle(
            corner_radius=0.18, width=7.9, height=2.25,
            fill_color=C_PANEL, fill_opacity=0.92, stroke_color=C_CYAN, stroke_width=2,
        ).move_to(c_recon.get_center())

        self.step_play(FadeIn(c_box), LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in c_recon], lag_ratio=0.2), run_time=2.5)
        self.pad_to(91.2)

        # =====================================================================
        # CẢNH 4 (91.2s - 123.6s): CÂY ĐỆ QUY 8^k VS 7^k & SỐ MŨ 2.807
        # =====================================================================
        self._set_caption("Cây đệ quy: 8ᵏ so với 7ᵏ  →  O(n²·⁸⁰⁷)", C_CYAN)
        self.step_play(
            FadeOut(add_pill), FadeOut(mul_pill),
            FadeOut(m_box), FadeOut(m_rows), FadeOut(c_box), FadeOut(c_recon),
            run_time=1.0,
        )

        # Minh họa phân nhánh ở 1 nút: 8 nhánh đỏ vs 7 nhánh xanh
        tree8 = self._make_branch_fan(8, C_ROSE, "Cổ điển: 8 nhánh", center=LEFT * 2.15 + UP * 3.55)
        tree7 = self._make_branch_fan(7, C_CYAN, "Strassen: 7 nhánh", center=RIGHT * 2.15 + UP * 3.55)
        self.step_play(FadeIn(tree8), FadeIn(tree7), run_time=1.8)

        # Đồ thị tỷ số (7/8)^k theo độ sâu đệ quy k = 0..10 (n = 1..1024)
        axes = Axes(
            x_range=[0, 10, 2], y_range=[0, 1.1, 0.25],
            x_length=6.8, y_length=3.0,
            axis_config={"color": C_MUTED, "include_tip": False},
        ).move_to(DOWN * 0.35)
        x_lbl = Text("Độ sâu đệ quy k  (n = 2ᵏ)", font=FONT_UI, font_size=21, color=C_MUTED).next_to(axes.x_axis, DOWN, buff=0.22)
        y_lbl = Text("Tỷ lệ phép nhân (7/8)ᵏ", font=FONT_UI, font_size=21, color=C_CYAN).next_to(axes.y_axis, UP, buff=0.16, aligned_edge=LEFT)

        base_line = DashedLine(axes.c2p(0, 1.0), axes.c2p(10, 1.0), color=C_ROSE, stroke_width=2.5)
        lbl_100 = Text("Cổ điển (100%)", font=FONT_UI, font_size=19, color=C_ROSE).move_to(axes.c2p(7.6, 1.08))

        k_tr = ValueTracker(0.1)
        ratio_curve = always_redraw(lambda: axes.plot(
            lambda k: (7.0 / 8.0) ** k,
            x_range=[0, max(0.1, k_tr.get_value())],
            color=C_CYAN, stroke_width=4.5,
        ))
        live_stat = always_redraw(lambda: Text(
            f"k = {int(k_tr.get_value()):2d}  (n = {2**int(k_tr.get_value()):,})  →  còn {(7/8)**int(k_tr.get_value())*100:4.1f}%",
            font=FONT_MATH, weight=BOLD, font_size=23, color=C_GOLD
        ).move_to(DOWN * 2.85))

        self.step_play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), Create(base_line), FadeIn(lbl_100), run_time=1.6)
        self.add(ratio_curve, live_stat)
        self.step_play(k_tr.animate.set_value(10.0), run_time=6.0, rate_func=linear)

        strassen_eq = self._info_pill("T(n) = 7·T(n/2) + O(n²)  ⇒  O(n^(log₂ 7)) ≈ O(n²·⁸⁰⁷)", y=-4.05, border=C_CYAN, txt_color=WHITE)
        self.step_play(FadeIn(strassen_eq, shift=UP * 0.2), run_time=1.2)
        self.pad_to(123.6)

        # =====================================================================
        # CẢNH 5 (123.6s - 156.2s): CUỘC ĐUA HẠ SỐ MŨ ω (1969 → 2024) & ALPHATENSOR
        # =====================================================================
        self._set_caption("Cuộc đua hạ số mũ ω (1969 – 2024)", C_VIOLET)
        self.remove(ratio_curve, live_stat)
        self.step_play(
            FadeOut(tree8), FadeOut(tree7),
            FadeOut(axes), FadeOut(x_lbl), FadeOut(y_lbl), FadeOut(base_line), FadeOut(lbl_100),
            FadeOut(strassen_eq),
            run_time=1.0,
        )

        # Đồ thị lịch sử hạ số mũ ω
        w_axes = Axes(
            x_range=[1960, 2030, 20], y_range=[1.9, 3.1, 0.2],
            x_length=7.0, y_length=4.4,
            axis_config={"color": C_MUTED, "include_tip": False},
        ).move_to(UP * 1.35)
        w_xlbl = Text("Năm", font=FONT_UI, font_size=21, color=C_MUTED).next_to(w_axes.x_axis, DOWN, buff=0.2)
        w_ylbl = Text("Số mũ ω", font=FONT_UI, font_size=22, color=C_VIOLET).next_to(w_axes.y_axis, UP, buff=0.22, aligned_edge=LEFT)

        floor_line = DashedLine(w_axes.c2p(1960, 2.0), w_axes.c2p(2030, 2.0), color=C_GOLD, stroke_width=2.5)
        floor_lbl = Text("Cận dưới lý thuyết: ω ≥ 2.0", font=FONT_UI, font_size=20, color=C_GOLD).move_to(w_axes.c2p(1998, 2.07))

        milestones = [
            (1965, 3.000, "Cổ điển: 3.000", C_ROSE, RIGHT * 1.25 + UP * 0.08),
            (1969, 2.807, "1969 Strassen: 2.807", C_CYAN, RIGHT * 1.55 + UP * 0.08),
            (1987, 2.376, "1987 CW: 2.376", C_VIOLET, DOWN * 0.38 + LEFT * 0.2),
            (2014, 2.373, "2014 Le Gall: 2.373", C_VIOLET, DOWN * 0.38 + RIGHT * 0.15),
            (2024, 2.3715, "2024 WXXZ: 2.3715", C_EMERALD, UP * 0.42 + LEFT * 0.7),
        ]

        self.step_play(Create(w_axes), FadeIn(w_xlbl), FadeIn(w_ylbl), Create(floor_line), FadeIn(floor_lbl), run_time=1.6)

        pts = [w_axes.c2p(yr, val) for yr, val, _, _, _ in milestones]
        m_group = VGroup()
        for idx, (yr, val, lbl_str, col, offset) in enumerate(milestones):
            dot = Dot(pts[idx], color=col, radius=0.09)
            tag = Text(lbl_str, font=FONT_UI, weight=BOLD, font_size=19, color=col).move_to(pts[idx] + offset)
            anims = [FadeIn(dot, scale=1.4), FadeIn(tag)]
            if idx > 0:
                seg = Line(pts[idx - 1], pts[idx], color=col, stroke_width=3.5)
                anims.insert(0, Create(seg))
                m_group.add(seg)
            m_group.add(dot, tag)
            self.step_play(*anims, run_time=1.3)

        alpha_card = self._pillar_card(
            "AlphaTensor (DeepMind, 2022)",
            "Phân rã tensor 3D → nhân khối 4×4 chỉ 47 phép nhân (F₂)",
            C_GOLD, y=-3.25
        )
        self.step_play(FadeIn(alpha_card, shift=UP * 0.25), run_time=1.5)
        self.pad_to(156.2)

        # =====================================================================
        # CẢNH 6 (156.2s - 187.4s): THỰC TẾ PHẦN CỨNG — TILING, CACHE & TENSOR CORES
        # =====================================================================
        self._set_caption("Thực tế GPU: Chia ô Tiling & Tensor Cores", C_EMERALD)
        self.step_play(
            FadeOut(w_axes), FadeOut(w_xlbl), FadeOut(w_ylbl),
            FadeOut(floor_line), FadeOut(floor_lbl), FadeOut(m_group),
            FadeOut(alpha_card),
            run_time=1.0,
        )

        # Cảnh báo hằng số ẩn khổng lồ
        gal_pill = self._info_pill("Thuật toán ω ≈ 2.37 có hằng số ẩn khổng lồ (galactic)", y=4.55, border=C_ROSE, txt_color=C_GOLD)
        self.step_play(FadeIn(gal_pill), run_time=1.2)

        # Minh họa Tiling 6x6 chia thành khối 2x2 đưa vào SRAM/Cache
        tA, tcA = self._make_grid(6, 6, 0.36, C_CYAN, center=LEFT * 2.2 + UP * 1.95)
        tB, tcB = self._make_grid(6, 6, 0.36, C_VIOLET, center=RIGHT * 2.2 + UP * 1.95)
        lbl_tA = Text("Ma trận A (DRAM)", font=FONT_UI, font_size=21, color=C_CYAN).next_to(tA, UP, buff=0.2)
        lbl_tB = Text("Ma trận B (DRAM)", font=FONT_UI, font_size=21, color=C_VIOLET).next_to(tB, UP, buff=0.2)

        sram_box = RoundedRectangle(
            corner_radius=0.18, width=7.8, height=1.55,
            fill_color=C_PANEL, fill_opacity=0.95, stroke_color=C_EMERALD, stroke_width=2.5,
        ).move_to(DOWN * 1.35)
        sram_title = Text("SRAM / Cache siêu nhanh + Tensor Cores", font=FONT_UI, weight=BOLD, font_size=24, color=C_EMERALD).move_to(sram_box.get_top() + DOWN * 0.38)
        sram_sub = Text("Tái sử dụng từng khối nhỏ → tối đa hóa FLOPs / Byte", font=FONT_UI, font_size=21, color=C_TEXT).move_to(sram_box.get_bottom() + UP * 0.42)

        self.step_play(
            FadeIn(tA), FadeIn(tB), FadeIn(lbl_tA), FadeIn(lbl_tB),
            FadeIn(sram_box), FadeIn(sram_title), FadeIn(sram_sub),
            run_time=1.8,
        )

        # Trượt cửa sổ 2x2 (Tile) qua hàng khối 0 của A và cột khối 0 của B
        tileA_box = SurroundingRectangle(VGroup(tcA[0][0], tcA[1][1]), color=C_GOLD, buff=0.04, stroke_width=4)
        tileB_box = SurroundingRectangle(VGroup(tcB[0][0], tcB[1][1]), color=C_GOLD, buff=0.04, stroke_width=4)
        self.step_play(Create(tileA_box), Create(tileB_box), run_time=0.8)

        for k_blk in [0, 2, 4]:
            tgtA = VGroup(tcA[0][k_blk], tcA[1][k_blk + 1])
            tgtB = VGroup(tcB[k_blk][0], tcB[k_blk + 1][1])
            self.step_play(
                tileA_box.animate.move_to(tgtA.get_center()),
                tileB_box.animate.move_to(tgtB.get_center()),
                Indicate(sram_box, color=C_GOLD, scale_factor=1.02),
                run_time=1.35,
            )

        hybrid_pill = self._info_pill("Hybrid Strassen: Strassen tầng trên + Tiled BLAS ở lá", y=-3.45, border=C_CYAN, txt_color=WHITE)
        self.step_play(FadeIn(hybrid_pill, shift=UP * 0.2), run_time=1.2)
        self.pad_to(187.4)

        # =====================================================================
        # CẢNH 7 (187.4s - 215.0s): TỔNG KẾT 3 TẦNG TĂNG TỐC
        # =====================================================================
        self._set_caption("Tổng kết: 3 tầng tăng tốc nhân ma trận", C_GOLD)
        self.step_play(
            FadeOut(gal_pill), FadeOut(tA), FadeOut(tB), FadeOut(lbl_tA), FadeOut(lbl_tB),
            FadeOut(tileA_box), FadeOut(tileB_box),
            FadeOut(sram_box), FadeOut(sram_title), FadeOut(sram_sub), FadeOut(hybrid_pill),
            run_time=1.0,
        )

        p1 = self._pillar_card("1. Chia để trị đại số (Strassen)", "Đổi phép nhân đắt lấy phép cộng rẻ → O(n²·⁸⁰⁷)", C_CYAN, y=2.65)
        p2 = self._pillar_card("2. Hạng Tensor & Giới hạn ω", "Đẩy số mũ lý thuyết xuống ω ≈ 2.3715 (2024)", C_VIOLET, y=0.85)
        p3 = self._pillar_card("3. Tối ưu Phần cứng (GPU / Cache)", "Chia ô Tiling + Tensor Cores + Hybrid Strassen", C_EMERALD, y=-0.95)
        closing = self._info_pill("Nhân ma trận nhanh = Trái tim của mọi mô hình AI", y=-3.05, border=C_GOLD, txt_color=C_GOLD)

        self.step_play(FadeIn(p1, shift=RIGHT * 0.3), run_time=1.6)
        self.step_play(FadeIn(p2, shift=RIGHT * 0.3), run_time=1.6)
        self.step_play(FadeIn(p3, shift=RIGHT * 0.3), run_time=1.6)
        self.step_play(FadeIn(closing, scale=1.05), run_time=1.5)
        self.pad_to(215.0)

    # -----------------------------------------------------------------
    # HELPER METHODS
    # -----------------------------------------------------------------
    def step_play(self, *anims, run_time=1.0, **kwargs):
        self.play(*anims, run_time=run_time, **kwargs)
        self._t += run_time

    def pad_to(self, target_sec):
        rem = target_sec - self._t
        if rem > 0.02:
            self.wait(rem)
            self._t += rem

    def _set_caption(self, text, color):
        new_cap = Text(text, font=FONT_UI, font_size=26, color=color).move_to(self.caption)
        self.step_play(Transform(self.caption, new_cap), run_time=0.6)

    def _make_grid(self, rows, cols, cell_sz, border_col, center):
        cells = []
        g = VGroup()
        for r in range(rows):
            row_c = []
            for c in range(cols):
                sq = Square(
                    side_length=cell_sz,
                    fill_color=C_PANEL, fill_opacity=0.9,
                    stroke_color=C_BORDER, stroke_width=1.2,
                )
                row_c.append(sq)
                g.add(sq)
            cells.append(row_c)
        g.arrange_in_grid(rows=rows, cols=cols, buff=0.05).move_to(center)
        frame = SurroundingRectangle(g, color=border_col, buff=0.06, stroke_width=2)
        return VGroup(g, frame), cells

    def _make_block2x2(self, labels, color, center):
        boxes = []
        g = VGroup()
        for lbl in labels:
            sq = Square(side_length=0.95, fill_color=C_PANEL, fill_opacity=0.95, stroke_color=color, stroke_width=2)
            t = Text(lbl, font=FONT_MATH, weight=BOLD, font_size=24, color=color).move_to(sq)
            boxes.append(sq)
            g.add(VGroup(sq, t))
        g.arrange_in_grid(rows=2, cols=2, buff=0.06).move_to(center)
        return g, boxes

    def _make_branch_fan(self, n_branches, color, title_str, center):
        root = Dot(center + UP * 0.75, color=color, radius=0.09)
        xs = np.linspace(-1.45, 1.45, n_branches)
        g = VGroup(root)
        for x in xs:
            leaf_pos = center + DOWN * 0.45 + RIGHT * x
            g.add(Line(root.get_center(), leaf_pos, color=color, stroke_width=2.2))
            g.add(Dot(leaf_pos, color=color, radius=0.065))
        lbl = Text(title_str, font=FONT_UI, weight=BOLD, font_size=22, color=color).move_to(center + UP * 1.25)
        g.add(lbl)
        return g

    def _info_pill(self, text, y, border=C_BORDER, txt_color=C_TEXT):
        txt = Text(text, font=FONT_UI, font_size=21, color=txt_color)
        box = RoundedRectangle(
            corner_radius=0.18, width=min(8.35, txt.width + 0.6), height=0.76,
            fill_color=C_PANEL, fill_opacity=0.95, stroke_color=border, stroke_width=2,
        )
        txt.move_to(box)
        return VGroup(box, txt).move_to(UP * y)

    def _pillar_card(self, title_str, desc_str, color, y):
        box = RoundedRectangle(corner_radius=0.18, width=8.0, height=1.3, fill_color=C_PANEL, fill_opacity=0.95, stroke_color=color, stroke_width=2.2)
        t = Text(title_str, font=FONT_UI, weight=BOLD, font_size=24, color=color).move_to(box.get_left() + RIGHT * 0.32 + UP * 0.27, aligned_edge=LEFT)
        d = Text(desc_str, font=FONT_UI, font_size=20, color=C_TEXT).move_to(box.get_left() + RIGHT * 0.32 + DOWN * 0.26, aligned_edge=LEFT)
        return VGroup(box, t, d).move_to(UP * y)
