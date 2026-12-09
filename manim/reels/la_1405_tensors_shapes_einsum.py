"""Reel: Tensor và hình dạng dữ liệu — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 14_05)
batch_elems = 32 * 3 * 224 * 224
assert batch_elems == 4816896
assert np.isclose(batch_elems * 4 / 1e6, 19.267584)

# Broadcasting: (8, 1, 6, 1) + (7, 1, 5) -> (8, 7, 6, 5)
A_bc = np.zeros((8, 1, 6, 1))
B_bc = np.zeros((7, 1, 5))
assert (A_bc + B_bc).shape == (8, 7, 6, 5)

# Attention scores: (8, 1024, 64) x (8, 1024, 64) -> (8, 1024, 1024)
assert 8 * 1024 * 1024 == 8388608


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class TensorsShapesEinsum(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1405)
        self.add(stars)
        badge = view_caption("ĐẠI SỐ TUYẾN TÍNH · HỌC SÂU", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tensor & Hình Dạng\nDữ Liệu (Einsum)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Rank 0,1,2,3,4 Tensors & 4D Image Batch (32,3,224,224)
        # =====================================================================
        act_chip(self, "1 · Tensor nhiều chiều: từ vô hướng đến lô ảnh 4D", CYAN, hold=1.2)
        t1 = ValueTracker(0.0)

        def build_act1():
            s = t1.get_value()
            g = VGroup()
            # 0D dot, 1D bar, 2D matrix, 3D/4D cube stack
            items = [
                ("0D", "Số vô hướng", -2.7, 1.5, CYAN, 0.0),
                ("1D", "Véc tơ (d,)", -0.9, 1.5, MINT, 0.25),
                ("2D", "Ma trận (N, d)", 0.9, 1.5, GOLD, 0.50),
                ("4D", "(N, C, H, W)", 2.7, 1.5, PINK, 0.75),
            ]
            for rk, desc, x_c, y_c, col, thr in items:
                op = 0.95 if s >= thr else 0.30
                box = RoundedRectangle(width=1.55, height=1.35, corner_radius=0.18, color=col, fill_color="#09151f", fill_opacity=op, stroke_width=2.4).move_to([x_c, y_c, 0])
                g.add(box, Text(rk, font=SERIF, font_size=28, color=col).move_to([x_c, y_c + 0.22, 0]))
                g.add(Text(desc, font=SANS, font_size=15, color=WHITE).move_to([x_c, y_c - 0.35, 0]))

            # Visual 4D batch card
            b_card = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.25, 0])
            b_t1 = Text("Lô ảnh (32, 3, 224, 224) = 4.816.896 số thực", font=SANS, font_size=23, color=PINK).move_to([0, -0.90, 0])
            b_t2 = Text("Float32 (4 byte) ≈ 19,3 MB trong bộ nhớ GPU", font=SANS, font_size=21, color=WHITE).move_to([0, -1.60, 0])
            g.add(b_card, b_t1, b_t2)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Mảng N chiều = cách tổ chức chỉ số gọn cho dữ liệu thực", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(t1.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): reshape vs permute trap on RGB channels
        # =====================================================================
        act_chip(self, "2 · Bẫy reshape vs permute trên kênh màu RGB", CORAL, hold=1.2)
        sw2 = ValueTracker(0.0)

        def build_act2():
            u = sw2.get_value()
            g = VGroup()
            # Left: Permute (correct: R, G, B blocks intact)
            g.add(Text("permute(0, 2, 3, 1) ✓", font=SANS, font_size=22, color=MINT).move_to([-1.9, 2.1, 0]))
            for idx, col in enumerate([CORAL, MINT, SKY]):
                g.add(Rectangle(width=0.72, height=1.8, color=col, fill_color=col, fill_opacity=0.85).move_to([-2.75 + idx * 0.85, 0.7, 0]))

            # Right: Reshape (wrong: scrambled stripes!)
            g.add(Text("reshape(N, H, W, C) ✗", font=SANS, font_size=22, color=CORAL).move_to([1.9, 2.1, 0]))
            n_stripes = 9
            cols = [CORAL, MINT, SKY]
            for idx in range(n_stripes):
                c = cols[idx % 3] if u > 0.3 else cols[idx // 3]
                g.add(Rectangle(width=0.25, height=1.8, color=c, fill_color=c, fill_opacity=0.85).move_to([0.9 + idx * 0.27, 0.7, 0]))

            g.add(Text("reshape giữ thứ tự bộ nhớ; permute đổi trục chỉ số", font=SANS, font_size=21, color=WHITE).move_to([0, -1.2, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Đổi (N,C,H,W) ↔ (N,H,W,C) bắt buộc dùng permute!", color=CORAL)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(sw2.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Broadcasting alignment right-to-left
        # =====================================================================
        act_chip(self, "3 · Broadcasting: căn lề từ phải sang trái", MINT, hold=1.2)
        bc_t = ValueTracker(0.0)

        def build_act3():
            u = bc_t.get_value()
            g = VGroup()
            rows = [
                ("A:", ["8", "1", "6", "1"], CYAN, 1.4),
                ("B:", ["(1)", "7", "1", "5"], PINK, 0.3),
                ("A+B:", ["8", "7", "6", "5"], GOLD, -1.0),
            ]
            for lbl, vals, col, y_c in rows:
                g.add(Text(lbl, font=SANS, font_size=23, color=col).move_to([-2.9, y_c, 0]))
                for idx, v in enumerate(vals):
                    x_c = -1.3 + idx * 1.45
                    show = (y_c > 0) or (u > 0.25 * (3 - idx))
                    op = 0.92 if show else 0.2
                    box = RoundedRectangle(width=1.15, height=0.82, corner_radius=0.14, color=col, fill_color="#09151f", fill_opacity=op, stroke_width=2.0).move_to([x_c, y_c, 0])
                    g.add(box)
                    if show:
                        g.add(Text(v, font=SANS, font_size=24, color=col).move_to([x_c, y_c, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Hai trục khớp nếu bằng nhau hoặc 1 trong 2 bằng 1", color=MINT)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(bc_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Einsum unified notation
        # =====================================================================
        act_chip(self, "4 · Einsum: một cú pháp cho mọi phép nhân", LAVENDER, hold=1.2)
        rows4 = [
            ("'ij,jk->ik'", "Nhân ma trận A · B", CYAN, 1.65),
            ("'ii->'", "Vết ma trận tr(A)", MINT, 0.55),
            ("'ij,ij->'", "Tích Frobenius ⟨A, B⟩", GOLD, -0.55),
            ("'bij,bjk->bik'", "Nhân ma trận theo lô (Batch)", PINK, -1.65),
        ]
        f4 = pill("Chỉ số biến mất ở vế phải chính là chỉ số được lấy tổng", color=LAVENDER)
        self.play(FadeIn(f4), run_time=0.6)
        for code, desc, col, y_c in rows4:
            box = RoundedRectangle(width=7.4, height=0.92, corner_radius=0.18, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y_c, 0])
            t_c = Text(code, font=SANS, font_size=22, color=col).move_to([-1.8, y_c, 0])
            t_d = Text(desc, font=SANS, font_size=21, color=WHITE).move_to([1.5, y_c, 0])
            self.play(FadeIn(box), FadeIn(t_c), FadeIn(t_d), run_time=1.0)
            self.wait(6.5)
        self.wait(4.0)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Transformer Attention Shape Pipeline
        # =====================================================================
        act_chip(self, "5 · Chuỗi hình dạng trong Transformer Attention", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.5, height=2.2, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 1.05, 0])
        st1 = Text("X: (B, T, d)  →  Q, K, V: (B, T, d_k)", font=SANS, font_size=24, color=CYAN).move_to([0, 1.40, 0])
        st1b = Text("S = einsum('btd,bsd->bts', Q, K) / √d_k", font=SANS, font_size=22, color=WHITE).move_to([0, 0.70, 0])

        s2 = RoundedRectangle(width=7.5, height=1.8, corner_radius=0.22, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, -1.45, 0])
        st2 = Text("B=8, T=1024: S có 8 × 1024² = 8.388.608 điểm/head", font=SANS, font_size=21, color=GOLD).move_to([0, -1.45, 0])

        f5 = pill("Đọc thông hình dạng tensor = đọc thông kiến trúc AI", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), run_time=1.0)
        self.wait(11.0)
        self.play(FadeIn(s2), FadeIn(st2), FadeIn(f5), run_time=1.0)
        self.wait(17.6)
