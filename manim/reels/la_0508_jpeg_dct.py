# -*- coding: utf-8 -*-
"""Manim 9:16 reel: Nén ảnh JPEG và Biến đổi Cosin rời rạc (DCT)."""
from __future__ import annotations

import json
from pathlib import Path
import importlib.util

import numpy as np
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24
config.background_color = "#080D1A"

WORK_DIR = Path("/tmp/la_vo_work/0508")
VO_SCRIPT = Path("/working_dir/c_7a7915fdc69a998b/linear-algebra-self-learning/manim/reels/vo_la_0508_jpeg_dct.py")

C_CYAN = "#38BDF8"
C_VIOLET = "#A855F7"
C_GOLD = "#FACC15"
C_EMERALD = "#34D399"
C_ROSE = "#F43F5E"
C_PANEL = "#111A2E"
C_BORDER = "#2B3B5E"
C_TEXT = "#E2E8F0"
C_MUTED = "#94A3B8"
FONT_UI = "DejaVu Sans"


def _load_vo():
    spec = importlib.util.spec_from_file_location("vo0508", str(VO_SCRIPT))
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return {s[0]: (s[1], s[2]) for s in mod.SEGMENTS}


def _make_card(title: str, lines: list[str], color: str, y: float, w: float = 8.0, h: float = 2.6, title_size: int = 24, body_size: int = 20):
    bg = RoundedRectangle(width=w, height=h, corner_radius=0.22, fill_color=C_PANEL, fill_opacity=0.94, stroke_color=color, stroke_width=2.5)
    bg.move_to(UP * y)
    t = Text(title, font=FONT_UI, weight=BOLD, font_size=title_size, color=color)
    if t.width > w - 0.6:
        t.scale_to_fit_width(w - 0.6)
    t.next_to(bg.get_top(), DOWN, buff=0.28)
    body = VGroup()
    for ln in lines:
        tx = Text(ln, font=FONT_UI, font_size=body_size, color=C_TEXT)
        if tx.width > w - 0.65:
            tx.scale_to_fit_width(w - 0.65)
        body.add(tx)
    body.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    body.next_to(t, DOWN, buff=0.26)
    body.set_x(bg.get_x())
    return VGroup(bg, t, body)


class JpegDctReel(Scene):
    def construct(self):
        self._t = 0.0
        self._cues = []
        self._vo = _load_vo()
        tl_path = WORK_DIR / "timeline.json"
        self._tl = json.loads(tl_path.read_text(encoding="utf-8")) if tl_path.exists() else {}

        # Subtle background grid
        grid = VGroup()
        for gx in np.linspace(-4.2, 4.2, 9):
            grid.add(Line([gx, -4.9, 0], [gx, 7.6, 0], stroke_width=0.6, stroke_color="#17243D", stroke_opacity=0.45))
        for gy in np.linspace(-4.8, 7.2, 13):
            grid.add(Line([-4.4, gy, 0], [4.4, gy, 0], stroke_width=0.6, stroke_color="#17243D", stroke_opacity=0.45))
        self.add(grid)

        # Top-right subtle course watermark
        wm = Text("Đại số tuyến tính", font=FONT_UI, font_size=18, color=C_MUTED, fill_opacity=0.55)
        wm.to_corner(UR, buff=0.35).shift(DOWN * 0.15)
        self.add(wm)

        # Header
        header_tag = RoundedRectangle(width=4.6, height=0.52, corner_radius=0.26, fill_color="#0E223D", fill_opacity=0.95, stroke_color=C_CYAN, stroke_width=1.5)
        header_tag.move_to(UP * 6.95)
        header_tag_txt = Text("ĐỔI CƠ SỞ & NÉN DỮ LIỆU", font=FONT_UI, weight=BOLD, font_size=16, color=C_CYAN).move_to(header_tag)
        title = Text("Nén ảnh JPEG và DCT", font=FONT_UI, weight=BOLD, font_size=40, color=WHITE).move_to(UP * 6.18)
        self._sub = Text("Tách sáng trong ℝ³ · Nén khối 8×8", font=FONT_UI, font_size=22, color=C_GOLD).move_to(UP * 5.55)
        self._progress_bg = Line([-3.9, 5.1, 0], [3.9, 5.1, 0], stroke_width=4, stroke_color=C_BORDER)
        self._progress_fg = Line([-3.9, 5.1, 0], [-3.8, 5.1, 0], stroke_width=4.5, stroke_color=C_CYAN)
        self.add(self._progress_bg, self._progress_fg)
        self._play(FadeIn(header_tag), FadeIn(header_tag_txt), FadeIn(title), FadeIn(self._sub), run_time=0.9)

        # s01: Hook 6.34 MB -> 467 KB (7%)
        t0 = self._start_cue("s01")
        b_raw = Rectangle(width=2.1, height=4.1, fill_color=C_ROSE, fill_opacity=0.85, stroke_color=WHITE, stroke_width=1.5).move_to(LEFT * 1.9 + UP * 1.55)
        b_jpg = Rectangle(width=2.1, height=0.35, fill_color=C_EMERALD, fill_opacity=0.92, stroke_color=WHITE, stroke_width=1.5).align_to(b_raw, DOWN).set_x(1.9)
        l_raw = Text("6,34 MB\nẢnh thô RGB", font=FONT_UI, weight=BOLD, font_size=22, color=C_ROSE).next_to(b_raw, UP, buff=0.22)
        l_jpg = Text("467 KB\nJPEG (~7%)", font=FONT_UI, weight=BOLD, font_size=22, color=C_EMERALD).next_to(b_jpg, UP, buff=0.22)
        arrow_cmp = Arrow(LEFT * 0.65 + UP * 2.1, RIGHT * 0.65 + UP * 0.4, color=C_GOLD, stroke_width=4)
        pct = Text("−93% dung lượng", font=FONT_UI, weight=BOLD, font_size=24, color=C_GOLD).move_to(RIGHT * 0.0 + UP * 2.65)
        card1 = _make_card("Ảnh chụp 1440 × 1468 pixel", [
            "• 3 byte / pixel (R, G, B từ 0 đến 255)",
            "• Thô: 6 341 760 byte ≈ 6,34 MB",
            "• JPEG: 467 359 byte ≈ 7% bản gốc",
        ], C_CYAN, y=-2.55, h=2.3)
        self._play(GrowFromEdge(b_raw, DOWN), FadeIn(l_raw), run_time=1.0)
        self._play(GrowArrow(arrow_cmp), GrowFromEdge(b_jpg, DOWN), FadeIn(l_jpg), FadeIn(pct), run_time=1.2)
        self._play(FadeIn(card1, shift=UP * 0.2), run_time=0.9)
        self._finish_cue(t0, "s01", target_dur=18.2, prog=0.10)

        # s02: Two successive basis changes
        self._swap_sub("Hai phép đổi cơ sở liên tiếp", C_CYAN)
        self._play(FadeOut(b_raw), FadeOut(b_jpg), FadeOut(l_raw), FadeOut(l_jpg), FadeOut(arrow_cmp), FadeOut(pct), FadeOut(card1), run_time=0.6)
        t0 = self._start_cue("s02")
        st1 = _make_card("Bước 1 · Đổi cơ sở trong ℝ³", [
            "RGB  ⟶  YCbCr",
            "Tách kênh độ sáng (Y) khỏi sắc độ (Cb, Cr)",
            "Mắt người nhạy với Y hơn nhiều so với màu",
        ], C_EMERALD, y=2.55, h=2.35)
        st_arr = Arrow(UP * 1.15, UP * 0.15, color=C_GOLD, stroke_width=5)
        st2 = _make_card("Bước 2 · Đổi cơ sở trong ℝ⁸", [
            "Khối 8×8  ⟶  Hệ số tần số DCT",
            "Gom năng lượng vào vài hệ số tần số thấp",
            "Lượng tử hóa: biến đa số ô nhỏ thành số 0",
        ], C_VIOLET, y=-1.45, h=2.35)
        self._play(FadeIn(st1, shift=DOWN * 0.25), run_time=1.0)
        self._play(GrowArrow(st_arr), FadeIn(st2, shift=UP * 0.25), run_time=1.1)
        self._finish_cue(t0, "s02", target_dur=18.0, prog=0.20)

        # s03: RGB -> YCbCr formula
        self._swap_sub("Tách độ sáng: RGB → YCbCr", C_EMERALD)
        self._play(FadeOut(st1), FadeOut(st_arr), FadeOut(st2), run_time=0.6)
        t0 = self._start_cue("s03")
        bars_w = VGroup()
        data_w = [("R (Đỏ)", 0.299, C_ROSE, -2.3), ("G (Lục)", 0.587, C_EMERALD, 0.0), ("B (Lam)", 0.114, C_CYAN, 2.3)]
        for nm, val, col, xx in data_w:
            hh = val * 4.6
            r = Rectangle(width=1.45, height=hh, fill_color=col, fill_opacity=0.88, stroke_width=1.5, stroke_color=WHITE)
            r.move_to([xx, 0.65 + hh / 2, 0])
            tv = Text(f"{val:.3f}".replace(".", ","), font=FONT_UI, weight=BOLD, font_size=24, color=col).next_to(r, UP, buff=0.18)
            tn = Text(nm, font=FONT_UI, font_size=21, color=C_TEXT).next_to(r, DOWN, buff=0.18)
            bars_w.add(VGroup(r, tv, tn))
        wt_title = Text("Trọng số tạo độ sáng Y (tổng = 1,000)", font=FONT_UI, weight=BOLD, font_size=24, color=WHITE).move_to(UP * 4.15)
        card_yc = _make_card("Công thức đổi cơ sở màu", [
            "Y  =  0,299 R + 0,587 G + 0,114 B",
            "Cb = −0,169 R − 0,331 G + 0,500 B",
            "Cr =  0,500 R − 0,419 G − 0,081 B",
        ], C_EMERALD, y=-2.15, h=2.4)
        self._play(FadeIn(wt_title), FadeIn(bars_w, shift=UP * 0.2), run_time=1.3)
        self._play(FadeIn(card_yc, shift=UP * 0.2), run_time=1.0)
        self._finish_cue(t0, "s03", target_dur=18.2, prog=0.30)

        # s04: Example Red & White
        self._swap_sub("Ví dụ đổi cơ sở màu", C_GOLD)
        self._play(FadeOut(wt_title), FadeOut(bars_w), FadeOut(card_yc), run_time=0.6)
        t0 = self._start_cue("s04")
        c_red = _make_card("Màu đỏ thuần: RGB = (255, 0, 0)", [
            "Y  = 0,299 × 255 ≈ 76,25",
            "Cb = −0,16874 × 255 ≈ −43,03",
            "Cr = 0,500 × 255 = 127,50",
        ], C_ROSE, y=2.35, h=2.4)
        sw_red = RoundedRectangle(width=1.4, height=0.8, corner_radius=0.14, fill_color="#FF1E1E", fill_opacity=1, stroke_color=WHITE, stroke_width=1.5).move_to(RIGHT * 2.8 + UP * 3.15)
        c_wht = _make_card("Màu trắng thuần: RGB = (255, 255, 255)", [
            "(255, 255, 255)ᵀ = 255 · v₁",
            "Vì v₁ = (1, 1, 1)ᵀ là vector cơ sở đầu tiên:",
            "(Y, Cb, Cr) = (255, 0, 0)",
        ], C_TEXT, y=-1.35, h=2.4)
        sw_wht = RoundedRectangle(width=1.4, height=0.8, corner_radius=0.14, fill_color="#FFFFFF", fill_opacity=1, stroke_color=C_CYAN, stroke_width=2).move_to(RIGHT * 2.8 + UP * -0.55)
        self._play(FadeIn(c_red), FadeIn(sw_red), run_time=1.0)
        self._play(FadeIn(c_wht), FadeIn(sw_wht), run_time=1.1)
        self._finish_cue(t0, "s04", target_dur=18.2, prog=0.40)

        # s05: DCT 1D orthogonal basis waves
        self._swap_sub("Cơ sở DCT trực giao trên ℝ⁸", C_VIOLET)
        self._play(FadeOut(c_red), FadeOut(sw_red), FadeOut(c_wht), FadeOut(sw_wht), run_time=0.6)
        t0 = self._start_cue("s05")
        waves = VGroup()
        cols = [C_GOLD, C_EMERALD, C_CYAN, C_VIOLET]
        labels = ["w₀ (hằng số DC)", "w₁ (dao động chậm)", "w₂ (tần số vừa)", "w₃ (dao động nhanh)"]
        for j in range(4):
            y0 = 3.55 - j * 1.45
            axis = Line([-3.4, y0, 0], [3.4, y0, 0], stroke_color=C_BORDER, stroke_width=1.2)
            pts = []
            for i in range(8):
                xx = -3.1 + i * (6.2 / 7.0)
                val = np.cos((2 * i + 1) * j * np.pi / 16.0)
                pts.append([xx, y0 + 0.42 * val, 0])
            poly = VMobject(stroke_color=cols[j], stroke_width=3.5).set_points_as_corners(pts)
            dots = VGroup(*[Dot(p, radius=0.065, color=cols[j]) for p in pts])
            lbl = Text(labels[j], font=FONT_UI, font_size=18, color=cols[j]).move_to([0, y0 + 0.62, 0])
            waves.add(VGroup(axis, poly, dots, lbl))
        orth_pill = _make_card("Tính trực giao tuyệt đẹp", [
            "Pᵀ P = diag(8, 4, 4, 4, 4, 4, 4, 4)",
            "(wⱼ)ᵢ = cos( (2i + 1)jπ / 16 )",
        ], C_VIOLET, y=-2.85, h=1.85)
        self._play(FadeIn(waves[0]), FadeIn(waves[1]), run_time=1.0)
        self._play(FadeIn(waves[2]), FadeIn(waves[3]), FadeIn(orth_pill), run_time=1.2)
        self._finish_cue(t0, "s05", target_dur=18.2, prog=0.50)

        # s06: Fast inverse P^-1 = D^-1 P^T
        self._swap_sub("Nghịch đảo không cần khử Gauss", C_CYAN)
        self._play(FadeOut(waves), FadeOut(orth_pill), run_time=0.6)
        t0 = self._start_cue("s06")
        inv_card = _make_card("Định lý trực giao của cơ sở DCT", [
            "P⁻¹ = D⁻¹ Pᵀ",
            "D = diag(8, 4, 4, 4, 4, 4, 4, 4)",
            "",
            "• Hệ số DC:  F₀ = (1/8) Σ xᵢ  (trung bình cộng)",
            "• Hệ số AC:  Fⱼ = (1/4) Σ xᵢ cos((2i+1)jπ/16)",
        ], C_CYAN, y=1.8, h=3.2)
        note_fast = _make_card("Vì sao JPEG chạy siêu nhanh?", [
            "Không phải giải hệ tuyến tính 8×8 bằng Gauss.",
            "Chỉ nhân ma trận chuyển vị rồi chia 8 hoặc 4!",
        ], C_EMERALD, y=-1.8, h=2.1)
        self._play(FadeIn(inv_card, shift=DOWN * 0.2), run_time=1.1)
        self._play(FadeIn(note_fast, shift=UP * 0.2), run_time=1.0)
        self._finish_cue(t0, "s06", target_dur=18.0, prog=0.60)

        # s07: 4-point example
        self._swap_sub("Tính tay DCT 1D trên 4 điểm", C_GOLD)
        self._play(FadeOut(inv_card), FadeOut(note_fast), run_time=0.6)
        t0 = self._start_cue("s07")
        ex4_in = _make_card("Đầu vào: x = (100, 102, 98, 100)ᵀ", [
            "F₀ = (100 + 102 + 98 + 100) / 4 = 100",
            "F₁ = 2 cos(3π/8) ≈ +0,77",
            "F₂ = 0",
            "F₃ = −2 cos(π/8) ≈ −1,85",
        ], C_GOLD, y=2.2, h=2.9)
        ex4_out = _make_card("Chỉ giữ F₀ và F₁ (bỏ F₂, F₃)", [
            "x̂ ≈ (100,71;  100,29;  99,71;  99,29)ᵀ",
            "Sai số lớn nhất chỉ 1,71 đơn vị / 255!",
        ], C_EMERALD, y=-1.55, h=2.15)
        self._play(FadeIn(ex4_in), run_time=1.1)
        self._play(FadeIn(ex4_out, shift=UP * 0.2), run_time=1.0)
        self._finish_cue(t0, "s07", target_dur=18.2, prog=0.70)

        # s08: Real 8-pixel column bar chart
        self._swap_sub("Cột ảnh thực 8 điểm: bỏ F₆, F₇", C_CYAN)
        self._play(FadeOut(ex4_in), FadeOut(ex4_out), run_time=0.6)
        t0 = self._start_cue("s08")
        vals = [151.6, 20.0, 15.3, -6.0, -3.7, -3.1, -0.4, 0.7]
        bar_g = VGroup()
        base = -0.35
        for i, v in enumerate(vals):
            hh = max(0.08, abs(v) / 155.0 * 3.1)
            col = C_GOLD if i == 0 else (C_CYAN if i < 6 else C_MUTED)
            r = Rectangle(width=0.68, height=hh, fill_color=col, fill_opacity=0.88 if i < 6 else 0.35, stroke_color=WHITE, stroke_width=1.0)
            r.move_to([-3.15 + i * 0.9, base + hh / 2, 0])
            lb = Text(f"F{i}", font=FONT_UI, font_size=17, color=col).next_to(r, DOWN, buff=0.14)
            bar_g.add(VGroup(r, lb))
        bt = Text("Độ lớn |Fⱼ| dồn mạnh vào tần số thấp", font=FONT_UI, weight=BOLD, font_size=23, color=WHITE).move_to(UP * 3.9)
        card8 = _make_card("Cột thực 8 điểm (F₀ = 151,625)", [
            "Làm tròn & gán F₆ = F₇ = 0:",
            "f̂ = (152, 20, 15, −6, −4, −3, 0, 0)ᵀ",
            "Sai số x − x̂ ∈ [−1,68; +0,43] (trên 255)",
        ], C_EMERALD, y=-2.5, h=2.3)
        self._play(FadeIn(bt), FadeIn(bar_g, shift=UP * 0.15), run_time=1.3)
        self._play(FadeIn(card8), run_time=1.0)
        self._finish_cue(t0, "s08", target_dur=18.2, prog=0.80)

        # s09: DCT 2D & Quantization thresholds
        self._swap_sub("DCT 2D & Lượng tử hóa khối 8×8", C_ROSE)
        self._play(FadeOut(bt), FadeOut(bar_g), FadeOut(card8), run_time=0.6)
        t0 = self._start_cue("s09")
        q_high = _make_card("Ngưỡng chất lượng cao  (τ = 2)", [
            "• Đặt mọi |Fᵤᵥ| < 2 về 0",
            "• Giữ 12 / 64 hệ số = 18,75%",
            "• Sai số X − X̂ ∈ [−7, +5]",
        ], C_EMERALD, y=2.55, h=2.3)
        q_low = _make_card("Ngưỡng nén mạnh  (τ = 4)", [
            "• Giữ 5 / 64 hệ số ≈ 7,81%",
            "• Chỉ còn: 161, −4, −5, 15, 7",
            "• Sai số ∈ [−15, +14] (dễ lộ viền ô 8×8)",
        ], C_ROSE, y=-0.45, h=2.3)
        f2d = Text("F = P⁻¹ X (P⁻¹)ᵀ      X̂ = P F̂ Pᵀ", font=FONT_UI, weight=BOLD, font_size=26, color=C_GOLD).move_to(UP * -2.95)
        self._play(FadeIn(q_high), run_time=1.0)
        self._play(FadeIn(q_low), FadeIn(f2d), run_time=1.1)
        self._finish_cue(t0, "s09", target_dur=18.4, prog=0.90)

        # s10: JPEG vs SVD comparison
        self._swap_sub("JPEG (DCT) so với SVD", C_CYAN)
        self._play(FadeOut(q_high), FadeOut(q_low), FadeOut(f2d), run_time=0.6)
        t0 = self._start_cue("s10")
        cmp_jpeg = _make_card("JPEG — Cơ sở DCT cố định", [
            "• Không tốn bộ nhớ lưu cơ sở (biết sẵn P)",
            "• Xử lý cục bộ từng khối 8×8 cực nhanh",
            "• Phù hợp ảnh chụp, video (H.264), MP3",
        ], C_CYAN, y=2.45, h=2.3)
        cmp_svd = _make_card("SVD — Cơ sở thích nghi dữ liệu", [
            "• Phải lưu thêm k cặp vector kỳ dị uᵢ, vᵢ",
            "• Toàn cục trên cả ảnh, tối ưu Frobenius",
            "• Phù hợp nén trọng số, khử nhiễu, tách nền",
        ], C_VIOLET, y=-0.55, h=2.3)
        end_tag = Text("Đổi đúng cơ sở: biến dữ liệu nặng thành nhẹ!", font=FONT_UI, weight=BOLD, font_size=23, color=C_GOLD).move_to(UP * -3.1)
        self._play(FadeIn(cmp_jpeg), FadeIn(cmp_svd), FadeIn(end_tag), run_time=1.3)
        self._finish_cue(t0, "s10", target_dur=18.4, prog=1.00)

        self._play(FadeOut(end_tag), run_time=0.5)
        self._write_cues()

    def _swap_sub(self, txt: str, color: str):
        new_sub = Text(txt, font=FONT_UI, font_size=22, color=color).move_to(UP * 5.55)
        self._play(Transform(self._sub, new_sub), run_time=0.35)

    def _set_progress(self, frac: float):
        x_end = -3.9 + 7.8 * max(0.02, min(1.0, frac))
        self._progress_fg.put_start_and_end_on([-3.9, 5.1, 0], [x_end, 5.1, 0])

    def _start_cue(self, seg_id: str) -> float:
        return self._t

    def _finish_cue(self, t0: float, seg_id: str, target_dur: float, prog: float):
        self._set_progress(prog)
        spoken = float(self._tl.get(seg_id, target_dur - 1.2))
        end_t = max(self._t, t0 + spoken + 0.35, t0 + target_dur)
        # Keep cue strictly within speech slot with >= 0.3s gap before next cue
        cue_end = min(end_t - 0.15, t0 + spoken + 0.15)
        if cue_end <= t0:
            cue_end = t0 + 0.5
        self._cues.append({
            "id": seg_id,
            "start": round(t0, 3),
            "end": round(cue_end, 3),
            "vtt": self._vo[seg_id][1],
        })
        self._pad_to(end_t)

    def _play(self, *anims, run_time: float = 1.0):
        self.play(*anims, run_time=run_time)
        self._t += run_time

    def _pad_to(self, target_t: float):
        dt = target_t - self._t
        if dt > 0.02:
            self.wait(dt)
            self._t += dt

    def _write_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        (WORK_DIR / "cues.json").write_text(
            json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8"
        )
