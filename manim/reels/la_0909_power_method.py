# -*- coding: utf-8 -*-
"""Manim 9:16 reel: Phương pháp lũy thừa tìm trị riêng bằng số."""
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

WORK_DIR = Path("/tmp/la_vo_work/0909")
VO_SCRIPT = Path("/working_dir/c_7a7915fdc69a998b/linear-algebra-self-learning/manim/reels/vo_la_0909_power_method.py")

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
    spec = importlib.util.spec_from_file_location("vo0909", str(VO_SCRIPT))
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


class PowerMethodReel(Scene):
    def construct(self):
        self._t = 0.0
        self._cues = []
        self._vo = _load_vo()
        tl_path = WORK_DIR / "timeline.json"
        self._tl = json.loads(tl_path.read_text(encoding="utf-8")) if tl_path.exists() else {}

        grid = VGroup()
        for gx in np.linspace(-4.2, 4.2, 9):
            grid.add(Line([gx, -4.9, 0], [gx, 7.6, 0], stroke_width=0.6, stroke_color="#17243D", stroke_opacity=0.45))
        for gy in np.linspace(-4.8, 7.2, 13):
            grid.add(Line([-4.4, gy, 0], [4.4, gy, 0], stroke_width=0.6, stroke_color="#17243D", stroke_opacity=0.45))
        self.add(grid)

        wm = Text("Đại số tuyến tính", font=FONT_UI, font_size=18, color=C_MUTED, fill_opacity=0.55)
        wm.to_corner(UR, buff=0.35).shift(DOWN * 0.15)
        self.add(wm)

        header_tag = RoundedRectangle(width=4.8, height=0.52, corner_radius=0.26, fill_color="#0E223D", fill_opacity=0.95, stroke_color=C_CYAN, stroke_width=1.5)
        header_tag.move_to(UP * 6.95)
        header_tag_txt = Text("TÍNH TOÁN TRỊ RIÊNG BẰNG SỐ", font=FONT_UI, weight=BOLD, font_size=16, color=C_CYAN).move_to(header_tag)
        title = Text("Phương pháp lũy thừa", font=FONT_UI, weight=BOLD, font_size=40, color=WHITE).move_to(UP * 6.18)
        self._sub = Text("Nhân lặp thay cho đa thức đặc trưng", font=FONT_UI, font_size=22, color=C_GOLD).move_to(UP * 5.55)
        self._progress_bg = Line([-3.9, 5.1, 0], [3.9, 5.1, 0], stroke_width=4, stroke_color=C_BORDER)
        self._progress_fg = Line([-3.9, 5.1, 0], [-3.8, 5.1, 0], stroke_width=4.5, stroke_color=C_CYAN)
        self.add(self._progress_bg, self._progress_fg)
        self._play(FadeIn(header_tag), FadeIn(header_tag_txt), FadeIn(title), FadeIn(self._sub), run_time=0.9)

        # s01: Why det(A - λI) = 0 fails on large matrices
        t0 = self._start_cue("s01")
        c_small = _make_card("Ma trận nhỏ (2×2, 3×3)", [
            "Giải det(A − λI) = 0 nhanh và gọn",
            "Tìm nul(A − λI) để lấy vector riêng",
        ], C_EMERALD, y=2.55, h=2.0)
        c_big = _make_card("Ma trận lớn (10 000 × 10 000)", [
            "• Khai triển định thức bậc 10 000 bất khả thi",
            "• Sai số làm tròn nhỏ làm lệch mạnh nghiệm",
            "• Khử Gauss trên A − λI dễ mất ổn định",
        ], C_ROSE, y=-0.85, h=2.6)
        self._play(FadeIn(c_small), run_time=1.0)
        self._play(FadeIn(c_big, shift=UP * 0.2), run_time=1.2)
        self._finish_cue(t0, "s01", target_dur=18.2, prog=0.10)

        # s02: Rotating arrows for A = [[2,1],[1,2]]
        self._swap_sub("Thử nhân lặp: xₖ₊₁ = A xₖ", C_CYAN)
        self._play(FadeOut(c_small), FadeOut(c_big), run_time=0.6)
        t0 = self._start_cue("s02")
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 4.5, 1], x_length=4.8, y_length=4.8, tips=True,
                  axis_config={"color": C_BORDER, "stroke_width": 2}).move_to(UP * 1.45)
        eig_line = DashedLine(ax.c2p(0, 0), ax.c2p(4.2, 4.2), color=C_GOLD, stroke_width=2.5)
        eig_lbl = Text("v₁ = (1, 1)ᵀ", font=FONT_UI, weight=BOLD, font_size=19, color=C_GOLD).move_to(ax.c2p(3.8, 4.25))
        vecs_raw = [([1, 0], C_MUTED, "x₀"), ([2, 1], C_CYAN, "x₁"), ([5, 4], C_VIOLET, "x₂"), ([14, 13], C_EMERALD, "x₃"), ([41, 40], C_GOLD, "x₄")]
        arrs = VGroup()
        for v, col, nm in vecs_raw:
            nv = np.array(v, dtype=float)
            nv = nv / np.linalg.norm(nv) * 3.6
            a = Arrow(ax.c2p(0, 0), ax.c2p(nv[0], nv[1]), buff=0, color=col, stroke_width=4)
            arrs.add(a)
        tbl = _make_card("A = [[2, 1], [1, 2]]  ·  x₀ = (1, 0)ᵀ", [
            "x₁ = (2, 1)   →  y/x = 0,500",
            "x₂ = (5, 4)   →  y/x = 0,800",
            "x₃ = (14, 13) →  y/x = 0,929",
            "x₄ = (41, 40) →  y/x = 0,976  →  1",
        ], C_CYAN, y=-2.8, h=2.55)
        self._play(Create(ax), Create(eig_line), FadeIn(eig_lbl), FadeIn(tbl), run_time=1.2)
        for a in arrs:
            self._play(GrowArrow(a), run_time=0.55)
        self._finish_cue(t0, "s02", target_dur=18.2, prog=0.20)

        # s03: Why A^k selects the dominant eigenvalue
        self._swap_sub("Vì sao Aᵏ lọc ra trị riêng trội?", C_VIOLET)
        self._play(FadeOut(ax), FadeOut(eig_line), FadeOut(eig_lbl), FadeOut(arrs), FadeOut(tbl), run_time=0.6)
        t0 = self._start_cue("s03")
        f1 = _make_card("Khai triển theo cơ sở vector riêng", [
            "x₀ = c₁v₁ + c₂v₂ + … + cₙvₙ",
            "với |λ₁| > |λ₂| ≥ … ≥ |λₙ|",
        ], C_CYAN, y=2.7, h=2.0)
        f2 = _make_card("Sau k lần nhân ma trận A", [
            "Aᵏ x₀ = λ₁ᵏ [ c₁v₁ + c₂(λ₂/λ₁)ᵏ v₂ + … ]",
            "Vì |λᵢ / λ₁| < 1 nên (λᵢ / λ₁)ᵏ  ⟶  0",
            "Miễn là c₁ ≠ 0, mọi hướng phụ bị dập tắt!",
        ], C_VIOLET, y=-0.75, h=2.65)
        self._play(FadeIn(f1), run_time=1.0)
        self._play(FadeIn(f2, shift=UP * 0.2), run_time=1.2)
        self._finish_cue(t0, "s03", target_dur=18.2, prog=0.30)

        # s04: Normalization to prevent overflow
        self._swap_sub("Chuẩn hóa ℓ∞ tránh tràn số", C_EMERALD)
        self._play(FadeOut(f1), FadeOut(f2), run_time=0.6)
        t0 = self._start_cue("s04")
        c_warn = _make_card("Nếu không chuẩn hóa:", [
            "• |λ₁| > 1  ⟶  λ₁ᵏ tràn số (overflow)",
            "• |λ₁| < 1  ⟶  λ₁ᵏ về 0 (underflow)",
        ], C_ROSE, y=2.65, h=2.0)
        c_algo = _make_card("Thuật toán chuẩn hóa mỗi bước", [
            "1. yₖ = A x̄ₖ₋₁",
            "2. Chọn mₖ = phần tử có |yₖ| lớn nhất",
            "3. Chuẩn hóa:  x̄ₖ = yₖ / mₖ",
            "⟶  mₖ → λ₁   và   x̄ₖ → v̄₁",
        ], C_EMERALD, y=-0.85, h=2.85)
        self._play(FadeIn(c_warn), run_time=0.9)
        self._play(FadeIn(c_algo, shift=UP * 0.2), run_time=1.2)
        self._finish_cue(t0, "s04", target_dur=18.0, prog=0.40)

        # s05: Rayleigh quotient
        self._swap_sub("Thương Rayleigh: chính xác bậc O(ε²)", C_GOLD)
        self._play(FadeOut(c_warn), FadeOut(c_algo), run_time=0.6)
        t0 = self._start_cue("s05")
        rq_box = _make_card("Định nghĩa thương Rayleigh", [
            "R(x)  =  (xᵀ A x) / (xᵀ x)",
            "",
            "Nếu Ax = λx thì R(x) = λ chính xác!",
        ], C_GOLD, y=2.3, h=2.35)
        rq_err = _make_card("Ưu thế vượt trội cho ma trận đối xứng", [
            "• Vector riêng x̄ₖ có sai số bậc ε",
            "• Thương Rayleigh R(x̄ₖ) có sai số bậc ε²",
            "Ví dụ: ε = 0,01  ⟶  ε² = 0,0001",
        ], C_CYAN, y=-1.15, h=2.45)
        self._play(FadeIn(rq_box), run_time=1.0)
        self._play(FadeIn(rq_err, shift=UP * 0.2), run_time=1.1)
        self._finish_cue(t0, "s05", target_dur=18.0, prog=0.50)

        # s06: Convergence bar chart on Example 1
        self._swap_sub("3 bước đã sát λ₁ = 3 (< 0,1%)", C_EMERALD)
        self._play(FadeOut(rq_box), FadeOut(rq_err), run_time=0.6)
        t0 = self._start_cue("s06")
        bars_r = VGroup()
        pts_r = [("Bước 1", 2.8000, C_CYAN, -2.3), ("Bước 2", 2.9756, C_VIOLET, 0.0), ("Bước 3", 2.9973, C_EMERALD, 2.3)]
        for nm, val, col, xx in pts_r:
            hh = (val - 2.4) * 5.0
            r = Rectangle(width=1.45, height=hh, fill_color=col, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.2)
            r.move_to([xx, -0.35 + hh / 2, 0])
            tv = Text(f"{val:.4f}".replace(".", ","), font=FONT_UI, weight=BOLD, font_size=22, color=col).next_to(r, UP, buff=0.14)
            tn = Text(nm, font=FONT_UI, font_size=20, color=C_TEXT).next_to(r, DOWN, buff=0.16)
            bars_r.add(VGroup(r, tv, tn))
        lim_y = -0.35 + (3.0 - 2.4) * 5.0
        lim_ln = DashedLine([-3.5, lim_y, 0], [3.5, lim_y, 0], color=C_GOLD, stroke_width=2.5)
        lim_lb = Text("λ₁ = 3 (chính xác)", font=FONT_UI, weight=BOLD, font_size=20, color=C_GOLD).next_to(lim_ln, UP, buff=0.15)
        note_ex1 = _make_card("Sai số co nhanh sau 3 vòng lặp", [
            "Bước 1: x̄₁ = (1; 0,500)  |  m₁ = 2,0",
            "Bước 2: x̄₂ = (1; 0,800)  |  m₂ = 2,5",
            "Bước 3: x̄₃ = (1; 0,929)  |  R = 2,9973",
        ], C_EMERALD, y=-2.75, h=2.3)
        self._play(Create(lim_ln), FadeIn(lim_lb), run_time=0.8)
        for b in bars_r:
            self._play(FadeIn(b, shift=UP * 0.2), run_time=0.65)
        self._play(FadeIn(note_ex1), run_time=0.9)
        self._finish_cue(t0, "s06", target_dur=18.2, prog=0.60)

        # s07: Inverse Power Method
        self._swap_sub("Lũy thừa nghịch đảo: tìm |λ| nhỏ nhất", C_CYAN)
        self._play(FadeOut(bars_r), FadeOut(lim_ln), FadeOut(lim_lb), FadeOut(note_ex1), run_time=0.6)
        t0 = self._start_cue("s07")
        inv_m1 = _make_card("Ý tưởng: dùng nghịch đảo A⁻¹", [
            "Av = λv  ⟺  A⁻¹v = (1/λ) v",
            "|λ| nhỏ nhất của A  ⟺  |1/λ| lớn nhất của A⁻¹",
        ], C_CYAN, y=2.45, h=2.2)
        inv_m2 = _make_card("Cách làm (không tính A⁻¹!)", [
            "Mỗi bước giải hệ tuyến tính:",
            "A yₖ = x̄ₖ₋₁",
            "Chuẩn hóa x̄ₖ = yₖ / mₖ  ⟶  1/mₖ → λₙ",
        ], C_VIOLET, y=-0.95, h=2.45)
        self._play(FadeIn(inv_m1), run_time=1.0)
        self._play(FadeIn(inv_m2, shift=UP * 0.2), run_time=1.1)
        self._finish_cue(t0, "s07", target_dur=18.2, prog=0.70)

        # s08: Shifted Inverse Power Method
        self._swap_sub("Dịch chuyển σ: nhắm mọi trị riêng", C_GOLD)
        self._play(FadeOut(inv_m1), FadeOut(inv_m2), run_time=0.6)
        t0 = self._start_cue("s08")
        sh1 = _make_card("Giải (A − σI) yₖ = x̄ₖ₋₁", [
            "Trị riêng của (A − σI)⁻¹ là  1 / (λ − σ)",
            "Tìm ngay trị riêng λ gần σ nhất!",
        ], C_GOLD, y=2.55, h=2.15)
        sh2 = _make_card("Ví dụ: trị riêng 5 và 2 · chọn σ = 1,8", [
            "Tỉ số hội tụ = |2 − 1,8| / |5 − 1,8| = 0,2 / 3,2",
            "= 1 / 16  (giảm sai số 16 lần mỗi bước!)",
            "Bước 2: σ + 1/m₂ ≈ 1,9882",
            "Bước 3: σ + 1/m₃ ≈ 1,9993  →  2",
        ], C_EMERALD, y=-0.95, h=2.85)
        self._play(FadeIn(sh1), run_time=1.0)
        self._play(FadeIn(sh2, shift=UP * 0.2), run_time=1.2)
        self._finish_cue(t0, "s08", target_dur=18.4, prog=0.80)

        # s09: LU tip O(n^2)
        self._swap_sub("Mẹo tính toán: phân tích LU một lần", C_EMERALD)
        self._play(FadeOut(sh1), FadeOut(sh2), run_time=0.6)
        t0 = self._start_cue("s09")
        lu1 = _make_card("Đừng bao giờ nghịch đảo ma trận!", [
            "Ma trận A (hoặc A − σI) giữ nguyên mọi bước.",
            "• Bước 0: phân tích PA = LU (chỉ 1 lần)",
            "• Mỗi bước lặp: thế xuôi + thế ngược",
        ], C_CYAN, y=1.95, h=2.55)
        lu2 = _make_card("Chi phí mỗi vòng lặp", [
            "Tính lại từ đầu:   O(n³)",
            "Dùng lại LU:       O(n²)  — nhanh hơn n lần!",
        ], C_EMERALD, y=-1.35, h=2.0)
        self._play(FadeIn(lu1), run_time=1.0)
        self._play(FadeIn(lu2, shift=UP * 0.2), run_time=1.0)
        self._finish_cue(t0, "s09", target_dur=18.0, prog=0.90)

        # s10: Real-world applications
        self._swap_sub("Ứng dụng thực tế quy mô lớn", C_VIOLET)
        self._play(FadeOut(lu1), FadeOut(lu2), run_time=0.6)
        t0 = self._start_cue("s10")
        a1 = _make_card("Google PageRank", ["Ma trận hàng tỉ trang web, rất thưa.", "Phép nhân lặp Gx tìm trị riêng trội λ₁ = 1."], C_CYAN, y=2.95, h=1.8)
        a2 = _make_card("Dao động kết cấu (FEM)", ["Lũy thừa nghịch đảo tìm tần số nhỏ nhất", "để tránh cộng hưởng cầu và cánh máy bay."], C_EMERALD, y=0.65, h=1.8)
        a3 = _make_card("Khoa học dữ liệu & SciPy", ["Trích PCA trên dữ liệu lớn mà không lập XᵀX;", "nền tảng cho Lanczos / Arnoldi (eigs)."], C_VIOLET, y=-1.65, h=1.8)
        self._play(FadeIn(a1), run_time=0.7)
        self._play(FadeIn(a2), run_time=0.7)
        self._play(FadeIn(a3), run_time=0.7)
        self._finish_cue(t0, "s10", target_dur=18.4, prog=1.00)

        self._play(FadeOut(a1), FadeOut(a2), FadeOut(a3), run_time=0.4)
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
