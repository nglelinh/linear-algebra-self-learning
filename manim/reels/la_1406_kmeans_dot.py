# -*- coding: utf-8 -*-
"""Manim 9:16 reel: Phân cụm k-means và Hình học tích vô hướng."""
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

WORK_DIR = Path("/tmp/la_vo_work/1406")
VO_SCRIPT = Path("/working_dir/c_7a7915fdc69a998b/linear-algebra-self-learning/manim/reels/vo_la_1406_kmeans_dot.py")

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
    spec = importlib.util.spec_from_file_location("vo1406", str(VO_SCRIPT))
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


class KMeansDotReel(Scene):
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
        header_tag_txt = Text("HÌNH HỌC DỮ LIỆU & PHÂN CỤM", font=FONT_UI, weight=BOLD, font_size=16, color=C_CYAN).move_to(header_tag)
        title = Text("Phân cụm k-means", font=FONT_UI, weight=BOLD, font_size=40, color=WHITE).move_to(UP * 6.18)
        self._sub = Text("Hình học tích vô hướng & WCSS", font=FONT_UI, font_size=22, color=C_GOLD).move_to(UP * 5.55)
        self._progress_bg = Line([-3.9, 5.1, 0], [3.9, 5.1, 0], stroke_width=4, stroke_color=C_BORDER)
        self._progress_fg = Line([-3.9, 5.1, 0], [-3.8, 5.1, 0], stroke_width=4.5, stroke_color=C_CYAN)
        self.add(self._progress_bg, self._progress_fg)
        self._play(FadeIn(header_tag), FadeIn(header_tag_txt), FadeIn(title), FadeIn(self._sub), run_time=0.9)

        # Shared 2D axes for s01, s05, s06
        ax = Axes(x_range=[-3, 4, 1], y_range=[0, 3, 1], x_length=7.0, y_length=3.6, tips=True,
                  axis_config={"color": C_BORDER, "stroke_width": 2}).move_to(UP * 1.95)
        pts_data = [("v₁", -2, 1), ("v₂", 1, 1), ("v₃", 1, 2), ("v₄", 3, 2)]

        # s01: Unlabeled data points
        t0 = self._start_cue("s01")
        dots = VGroup()
        lbls = VGroup()
        for nm, px, py in pts_data:
            d = Dot(ax.c2p(px, py), radius=0.14, color=C_TEXT)
            lb = Text(f"{nm}({px},{py})", font=FONT_UI, font_size=18, color=C_TEXT).next_to(d, UP if py >= 2 else DOWN, buff=0.16)
            dots.add(d)
            lbls.add(lb)
        c1 = _make_card("Dữ liệu chưa gắn nhãn trong ℝᵈ", [
            "• Không có nhãn chẩn đoán / phân loại sẵn",
            "• Mục tiêu: chia thành k = 2 cụm tự nhiên",
            "• Công cụ: khoảng cách Euclid & tích vô hướng",
        ], C_CYAN, y=-1.85, h=2.3)
        self._play(Create(ax), FadeIn(dots), FadeIn(lbls), FadeIn(c1), run_time=1.3)
        self._finish_cue(t0, "s01", target_dur=18.2, prog=0.10)

        # s02: Two alternating steps
        self._swap_sub("Hai bước luân phiên của k-means", C_EMERALD)
        self._play(FadeOut(ax), FadeOut(dots), FadeOut(lbls), FadeOut(c1), run_time=0.6)
        t0 = self._start_cue("s02")
        s1_card = _make_card("Bước 1 · Gán cụm (Assignment)", [
            "Cố định các tâm cụm μ₁, …, μₖ",
            "Gán mỗi điểm xᵢ vào tâm gần nhất.",
            "Hình học: chia ℝᵈ thành các ô Voronoi.",
        ], C_CYAN, y=2.55, h=2.3)
        arr_d = Arrow(UP * 1.15, UP * 0.15, color=C_GOLD, stroke_width=5)
        s2_card = _make_card("Bước 2 · Cập nhật tâm (Update)", [
            "Cố định các cụm C₁, …, Cₖ",
            "μⱼ = (1 / |Cⱼ|) Σ xᵢ   (trung bình cộng)",
            "Lặp lại đến khi cụm không đổi nữa.",
        ], C_EMERALD, y=-1.45, h=2.3)
        self._play(FadeIn(s1_card), GrowArrow(arr_d), FadeIn(s2_card), run_time=1.3)
        self._finish_cue(t0, "s02", target_dur=18.0, prog=0.20)

        # s03: Dot-product geometry of assignment
        self._swap_sub("Hình học tích vô hướng của ranh giới", C_VIOLET)
        self._play(FadeOut(s1_card), FadeOut(arr_d), FadeOut(s2_card), run_time=0.6)
        t0 = self._start_cue("s03")
        dp1 = _make_card("Khai triển bình phương khoảng cách", [
            "‖x − μⱼ‖² = (x − μⱼ)ᵀ(x − μⱼ)",
            "           = ‖x‖² − 2 μⱼᵀ x + ‖μⱼ‖²",
            "Vì ‖x‖² không phụ thuộc j, chỉ cực tiểu",
            "‖μⱼ‖² − 2 μⱼᵀ x!",
        ], C_VIOLET, y=2.35, h=2.7)
        dp2 = _make_card("Siêu phẳng trung trực (ranh giới 2 cụm)", [
            "‖x − μⱼ‖² = ‖x − μₗ‖²",
            "⟺  (μⱼ − μₗ)ᵀ x = ½ (‖μⱼ‖² − ‖μₗ‖²)",
        ], C_GOLD, y=-1.25, h=2.1)
        self._play(FadeIn(dp1), run_time=1.1)
        self._play(FadeIn(dp2, shift=UP * 0.2), run_time=1.0)
        self._finish_cue(t0, "s03", target_dur=18.2, prog=0.30)

        # s04: Optimality of centroid
        self._swap_sub("Vì sao trung bình cộng là tối ưu?", C_GOLD)
        self._play(FadeOut(dp1), FadeOut(dp2), run_time=0.6)
        t0 = self._start_cue("s04")
        opt1 = _make_card("Thêm bớt tâm μⱼ rồi khai triển", [
            "Σ ‖xᵢ − c‖² = Σ ‖xᵢ − μⱼ‖²",
            "             + 2(μⱼ − c)ᵀ Σ (xᵢ − μⱼ)",
            "             + |Cⱼ| · ‖μⱼ − c‖²",
        ], C_CYAN, y=2.3, h=2.55)
        opt2 = _make_card("Số hạng chéo triệt tiêu hoàn toàn!", [
            "Vì μⱼ = (1/|Cⱼ|) Σ xᵢ  nên  Σ(xᵢ − μⱼ) = 0",
            "Do đó phần dư |Cⱼ|·‖μⱼ − c‖² ≥ 0,",
            "nhỏ nhất duy nhất khi  c = μⱼ!",
        ], C_EMERALD, y=-1.15, h=2.45)
        self._play(FadeIn(opt1), run_time=1.1)
        self._play(FadeIn(opt2, shift=UP * 0.2), run_time=1.1)
        self._finish_cue(t0, "s04", target_dur=18.2, prog=0.40)

        # s05: Iteration 1 on 2D plot
        self._swap_sub("Vòng 1: khởi tạo c₁ = v₂, c₂ = v₃", C_CYAN)
        self._play(FadeOut(opt1), FadeOut(opt2), run_time=0.6)
        t0 = self._start_cue("s05")
        ax1 = Axes(x_range=[-3, 4, 1], y_range=[0, 3, 1], x_length=7.0, y_length=3.6, tips=True,
                   axis_config={"color": C_BORDER, "stroke_width": 2}).move_to(UP * 1.95)
        d1 = Dot(ax1.c2p(-2, 1), radius=0.14, color=C_CYAN)
        d2 = Dot(ax1.c2p(1, 1), radius=0.14, color=C_CYAN)
        d3 = Dot(ax1.c2p(1, 2), radius=0.14, color=C_ROSE)
        d4 = Dot(ax1.c2p(3, 2), radius=0.14, color=C_ROSE)
        cen1 = Star(n=5, outer_radius=0.22, inner_radius=0.1, color=C_CYAN, fill_opacity=1).move_to(ax1.c2p(-0.5, 1))
        cen2 = Star(n=5, outer_radius=0.22, inner_radius=0.1, color=C_ROSE, fill_opacity=1).move_to(ax1.c2p(2, 2))
        c_it1 = _make_card("Kết quả Vòng lặp 1", [
            "• Gán cụm:  C₁ = {v₁, v₂},   C₂ = {v₃, v₄}",
            "• Tâm mới:  c₁⁽¹⁾ = (−0,5; 1)",
            "• Tâm mới:  c₂⁽¹⁾ = (2; 2)",
        ], C_CYAN, y=-1.85, h=2.3)
        self._play(Create(ax1), FadeIn(d1), FadeIn(d2), FadeIn(d3), FadeIn(d4), FadeIn(c_it1), run_time=1.2)
        self._play(FadeIn(cen1, scale=1.4), FadeIn(cen2, scale=1.4), run_time=0.9)
        self._finish_cue(t0, "s05", target_dur=18.2, prog=0.50)

        # s06: Iteration 2: v2 jumps to C2
        self._swap_sub("Vòng 2: v₂ chuyển sang cụm C₂!", C_GOLD)
        t0 = self._start_cue("s06")
        line_old = DashedLine(ax1.c2p(1, 1), ax1.c2p(-0.5, 1), color=C_MUTED, stroke_width=2)
        line_new = Arrow(ax1.c2p(1, 1), ax1.c2p(2, 2), buff=0.16, color=C_GOLD, stroke_width=3.5)
        c_it2 = _make_card("Kết quả Vòng lặp 2 (v₂ đổi cụm)", [
            "‖v₂ − c₁⁽¹⁾‖² = 2,25  >  2 = ‖v₂ − c₂⁽¹⁾‖²",
            "• Cụm mới: C₁ = {v₁},   C₂ = {v₂, v₃, v₄}",
            "• Tâm mới: c₁⁽²⁾ = (−2; 1),  c₂⁽²⁾ = (5/3; 5/3)",
        ], C_GOLD, y=-1.85, h=2.35)
        self._play(
            FadeOut(c_it1), FadeIn(c_it2),
            Create(line_old), GrowArrow(line_new),
            d2.animate.set_color(C_ROSE),
            cen1.animate.move_to(ax1.c2p(-2, 1)),
            cen2.animate.move_to(ax1.c2p(5 / 3, 5 / 3)),
            run_time=1.4,
        )
        self._finish_cue(t0, "s06", target_dur=18.2, prog=0.60)

        # s07: Convergence & WCSS J = 10/3
        self._swap_sub("Hội tụ: WCSS J = 10/3 ≈ 3,33", C_EMERALD)
        self._play(FadeOut(ax1), FadeOut(d1), FadeOut(d2), FadeOut(d3), FadeOut(d4), FadeOut(cen1), FadeOut(cen2), FadeOut(line_old), FadeOut(line_new), FadeOut(c_it2), run_time=0.6)
        t0 = self._start_cue("s07")
        wcss_card = _make_card("Hàm mục tiêu WCSS (Inertia)", [
            "J = Σⱼ Σ_{xᵢ ∈ Cⱼ} ‖xᵢ − μⱼ‖²",
            "",
            "C₁ = {v₁}:          0",
            "C₂ = {v₂, v₃, v₄}:  8/9 + 5/9 + 17/9 = 30/9",
            "Tổng J = 10/3 ≈ 3,33   (J/4 ≈ 0,83)",
        ], C_EMERALD, y=1.35, h=3.25)
        conv_ok = Text("Vòng 3 không đổi cụm ⟶ ĐÃ HỘI TỤ!", font=FONT_UI, weight=BOLD, font_size=24, color=C_GOLD).move_to(UP * -2.0)
        self._play(FadeIn(wcss_card), FadeIn(conv_ok), run_time=1.2)
        self._finish_cue(t0, "s07", target_dur=18.0, prog=0.70)

        # s08: Bad initialization comparison J vs J'
        self._swap_sub("Nhạy cảm khởi tạo: J vs J'", C_ROSE)
        self._play(FadeOut(wcss_card), FadeOut(conv_ok), run_time=0.6)
        t0 = self._start_cue("s08")
        bg1 = Rectangle(width=1.8, height=1.8, fill_color=C_EMERALD, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.5).move_to(LEFT * 1.9 + UP * 1.05)
        bg2 = Rectangle(width=1.8, height=3.6, fill_color=C_ROSE, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.5).align_to(bg1, DOWN).set_x(1.9)
        lt1 = Text("J = 3,33\n(v₂, v₃)", font=FONT_UI, weight=BOLD, font_size=22, color=C_EMERALD).next_to(bg1, UP, buff=0.2)
        lt2 = Text("J' = 6,67\n(v₃, v₄)", font=FONT_UI, weight=BOLD, font_size=22, color=C_ROSE).next_to(bg2, UP, buff=0.2)
        c_init = _make_card("Khởi tạo khác cho kết quả tệ gấp đôi!", [
            "• k-means chỉ hội tụ cực tiểu địa phương",
            "• Khắc phục: chạy nhiều lần, chọn J nhỏ nhất",
            "• Hoặc dùng khởi tạo thông minh k-means++",
        ], C_ROSE, y=-2.35, h=2.3)
        self._play(GrowFromEdge(bg1, DOWN), FadeIn(lt1), GrowFromEdge(bg2, DOWN), FadeIn(lt2), FadeIn(c_init), run_time=1.3)
        self._finish_cue(t0, "s08", target_dur=18.2, prog=0.80)

        # s09: Monotonicity & Elbow method
        self._swap_sub("Hội tụ đơn điệu & Đồ thị khuỷu tay", C_GOLD)
        self._play(FadeOut(bg1), FadeOut(bg2), FadeOut(lt1), FadeOut(lt2), FadeOut(c_init), run_time=0.6)
        t0 = self._start_cue("s09")
        ex_ax = Axes(x_range=[0, 5, 1], y_range=[0, 10, 2], x_length=6.4, y_length=3.4, tips=True,
                     axis_config={"color": C_BORDER, "stroke_width": 2}).move_to(UP * 1.95)
        e_pts = [(1, 9.0), (2, 3.3), (3, 1.8), (4, 1.0)]
        e_line = VMobject(color=C_CYAN, stroke_width=4).set_points_as_corners([ex_ax.c2p(x, y) for x, y in e_pts])
        e_dots = VGroup(*[Dot(ex_ax.c2p(x, y), radius=0.11, color=C_GOLD if x == 2 else C_CYAN) for x, y in e_pts])
        e_lbl = Text("Khuỷu tay: k = 2", font=FONT_UI, weight=BOLD, font_size=21, color=C_GOLD).next_to(ex_ax.c2p(2, 3.3), UR, buff=0.16)
        c_el = _make_card("Tính dừng & chọn số cụm k", [
            "• Mỗi bước: J không bao giờ tăng",
            "• Hữu hạn phân hoạch ⟶ chắc chắn dừng",
            "• Chọn k ngay điểm gập góc (elbow plot)",
        ], C_GOLD, y=-1.85, h=2.3)
        self._play(Create(ex_ax), Create(e_line), FadeIn(e_dots), FadeIn(e_lbl), FadeIn(c_el), run_time=1.3)
        self._finish_cue(t0, "s09", target_dur=18.2, prog=0.90)

        # s10: Applications
        self._swap_sub("Ứng dụng thực tế của k-means", C_EMERALD)
        self._play(FadeOut(ex_ax), FadeOut(e_line), FadeOut(e_dots), FadeOut(e_lbl), FadeOut(c_el), run_time=0.6)
        t0 = self._start_cue("s10")
        a1 = _make_card("Nén màu ảnh (Color Quantization)", ["Nhóm hàng triệu màu RGB thành k = 16–32 tâm màu", "để giảm dung lượng mà vẫn giữ nội dung ảnh."], C_CYAN, y=2.95, h=1.8)
        a2 = _make_card("Phân nhóm khách hàng (RFM)", ["Tách khách trung thành, khách mới, nguy cơ rời bỏ", "từ vector đặc trưng hành vi mua sắm."], C_EMERALD, y=0.65, h=1.8)
        a3 = _make_card("Kết hợp với PCA giảm chiều", ["Chiếu dữ liệu d chiều xuống r ≪ d thành phần chính", "rồi mới chạy k-means cho cụm nhanh và ổn định."], C_VIOLET, y=-1.65, h=1.8)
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
