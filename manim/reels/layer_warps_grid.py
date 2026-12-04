"""Reel layer-warps-grid (Chương 14, bài 14-03): một lớp mạng nơ-ron bẻ cong lưới toạ độ.
XOR: (0;0), (1;1) nhãn 0; (1;0), (0;1) nhãn 1. W = [1 1; 1 1], b = (0; −1), h = ReLU(Wx + b), ŷ = h₁ − 2h₂.
Lớp ẩn đưa bốn điểm về (0;0), (1;0), (1;0), (2;1); đường h₁ − 2h₂ = 1/2 tách được hai nhãn.
Render: manim -qh --fps 30 --disable_caching layer_warps_grid.py LayerWarpsGrid"""
from la_theme import *

W = np.array([[1.0, 1.0], [1.0, 1.0]])
B = np.array([0.0, -1.0])
XOR = {  # điểm: nhãn
    (0.0, 0.0): 0, (1.0, 1.0): 0, (1.0, 0.0): 1, (0.0, 1.0): 1}
C0L, C1L = SOFT, ACC   # nhãn 0 xanh nhạt, nhãn 1 vàng


def affine(x):
    return W @ x + B


def relu(v):
    return np.maximum(v, 0.0)


def hidden(x):
    return relu(affine(x))


for p, lab in XOR.items():
    h = hidden(np.array(p))
    y = h[0] - 2 * h[1]
    assert (y > 0.5) == (lab == 1), (p, y)

PL = Plane2D(C=(0, 1.5, 0), U=1.25, R=3.6)
P = PL.P


def nf(x, d=1):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def clip_polyline(pts, box=(-4.3, 4.3, -2.6, 5.9)):
    """Cắt một đường gấp khúc theo hộp (xmin, xmax, ymin, ymax) trong toạ độ cảnh; trả về danh sách các đoạn."""
    xmin, xmax, ymin, ymax = box

    def seg_clip(a, b):
        d = b - a
        lo, hi = 0.0, 1.0
        for k, (mn, mx) in enumerate(((xmin, xmax), (ymin, ymax))):
            if abs(d[k]) < 1e-12:
                if a[k] < mn or a[k] > mx:
                    return None
                continue
            t1, t2 = (mn - a[k]) / d[k], (mx - a[k]) / d[k]
            lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
        if hi - lo < 1e-9:
            return None
        return a + lo * d, a + hi * d
    out, cur = [], []
    for a, b in zip(pts, pts[1:]):
        c = seg_clip(np.asarray(a, float), np.asarray(b, float))
        if c is None:
            if len(cur) > 1:
                out.append(cur)
            cur = []
            continue
        if cur and np.linalg.norm(cur[-1] - c[0]) < 1e-6:
            cur.append(c[1])
        else:
            if len(cur) > 1:
                out.append(cur)
            cur = [c[0], c[1]]
    if len(cur) > 1:
        out.append(cur)
    return out


class LayerWarpsGrid(Scene):
    def construct(self):
        Bt = Beats(self, "layer-warps-grid")
        self.add(background())
        ttl = title("Một lớp mạng nơ-ron bẻ cong lưới toạ độ", 42)

        # lưới: mỗi đường lấy mẫu nhiều điểm rồi áp ánh xạ (có thể phi tuyến)
        E = 2.6
        t_aff = ValueTracker(0.0)    # 0 → 1: áp phần afin Wx + b
        t_relu = ValueTracker(0.0)   # 0 → 1: áp ReLU

        def fmap(x):
            a = t_aff.get_value()
            y = (1 - a) * x + a * affine(x)
            r = t_relu.get_value()
            return (1 - r) * y + r * relu(y)

        def grid():
            g = VGroup()
            vals = np.linspace(-E, E, 13)
            ts = np.linspace(-E, E, 60)
            for i, v in enumerate(vals):
                col = spectral_n(i, len(vals))
                for horiz in (False, True):
                    pts = [P(fmap(np.array([v, t]) if not horiz else np.array([t, v]))) for t in ts]
                    for piece in clip_polyline(pts):
                        ln = VMobject(color=col, stroke_width=2.6 if abs(v) < 1e-9 else 1.5, stroke_opacity=0.8)
                        ln.set_points_as_corners(piece)
                        g.add(ln)
            return g
        gd = always_redraw(grid)

        def dpts():
            g = VGroup()
            for p, lab in XOR.items():
                q = fmap(np.array(p))
                col = C1L if lab == 1 else C0L
                g.add(glow_dot(P(q), col, radius=0.06))
            return g
        dots = always_redraw(dpts)

        # ----- hook: XOR -----
        Bt.mark("hook")
        cap = caption("XOR: hai điểm xanh nhạt nhãn 0, hai điểm vàng nhãn 1")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        self.play(FadeIn(gd), run_time=1.0)
        self.play(FadeIn(dots), run_time=0.8)
        labs = {}
        lab_off = {(0.0, 0.0): DL * 0.35, (1.0, 1.0): UR * 0.35, (1.0, 0.0): DR * 0.35, (0.0, 1.0): UL * 0.35}
        for p, lab in XOR.items():
            labs[p] = Text(f"({int(p[0])}; {int(p[1])})", font=FONT, font_size=22,
                           color=C1L if lab == 1 else C0L).move_to(P(p) + lab_off[p])
        self.play(LaggedStart(*[FadeIn(l) for l in labs.values()], lag_ratio=0.2), run_time=1.2)
        # thử vài đường thẳng
        tries = VGroup()
        for (a, b), in [(((-2.2, 0.6), (2.2, -0.6)),), (((-0.5, -2.2), (0.5, 2.2)),), (((-2.2, -1.2), (2.2, 1.6)),)]:
            tries.add(DashedLine(P(*a), P(*b), color=ROSE, stroke_width=2.5, dash_length=0.1))
        self.play(LaggedStart(*[Create(t) for t in tries], lag_ratio=0.4), run_time=2.0)
        r0 = readout("không đường thẳng nào tách được hai nhãn", -3.6, 28, ROSE)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(3.5)

        # ----- phần afin -----
        Bt.mark("affine")
        self.play(ReplacementTransform(cap, cap := caption("Bước 1: phần afin x ↦ Wx + b,  W = [1 1; 1 1],  b = (0; −1)")),
                  FadeOut(tries), FadeOut(r0), *[FadeOut(l) for l in labs.values()], run_time=0.6)
        self.play(t_aff.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        r1 = readout("lưới bị ép dẹp về một đường: W có hạng 1", -3.6, 27, TXT)
        r1b = readout("(1; 0) và (0; 1) chồng lên nhau tại (1; 0);  (0; 0) → (0; −1),  (1; 1) → (2; 1)", -4.3, 22, SOFT)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(2.5)
        self.play(FadeIn(r1b), run_time=0.5)
        self.wait(3.5)

        # ----- ReLU -----
        Bt.mark("relu")
        self.play(ReplacementTransform(cap, cap := caption("Bước 2: ReLU = max(t, 0) trên từng toạ độ — gập phần âm về 0")),
                  FadeOut(r1), FadeOut(r1b), run_time=0.6)
        self.play(t_relu.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        r2 = readout("không gian bị gập lại: các đường lưới bị bẻ cong thành đường gấp khúc", -3.6, 24, MINT)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(4.0)

        # ----- tách được -----
        Bt.mark("separate")
        self.play(ReplacementTransform(cap, cap := caption("Trong không gian ẩn h: đường thẳng h₁ − 2h₂ = 1/2 tách được hai nhãn")),
                  FadeOut(r2), run_time=0.6)
        # đường h2 = (h1 − 1/2)/2
        sep = Line(P(-0.3, (-0.3 - 0.5) / 2), P(3.2, (3.2 - 0.5) / 2), color=MINT, stroke_width=4)
        self.play(Create(sep), run_time=1.2)
        hl = {}
        for p, txt, off in [((0.0, 0.0), "h = (0; 0)", DOWN * 0.55 + LEFT * 0.5), ((1.0, 0.0), "h = (1; 0)  ×2", RIGHT * 0.9 + DOWN * 0.35),
                            ((2.0, 1.0), "h = (2; 1)", UP * 0.45 + LEFT * 0.9)]:
            hl[p] = Text(txt, font=FONT, font_size=22, color=TXT).move_to(P(hidden(np.array(p))) + off)
        self.play(LaggedStart(*[FadeIn(l) for l in hl.values()], lag_ratio=0.3), run_time=1.2)
        r3 = readout("ŷ = h₁ − 2h₂:  (0;0) → 0,  (1;0) → 1,  (2;1) → 0", -3.6, 26, TXT)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(4.0)

        # ----- bỏ ReLU -----
        Bt.mark("norelu")
        self.play(ReplacementTransform(cap, cap := caption("Bỏ ReLU: chỉ còn phép afin, lưới vẫn là lưới thẳng")),
                  FadeOut(sep), *[FadeOut(l) for l in hl.values()], FadeOut(r3), run_time=0.6)
        self.play(t_relu.animate.set_value(0.0), run_time=4.0, rate_func=smooth)
        r4 = readout("chồng nhiều lớp afin vẫn chỉ là một phép afin: không tách được XOR", -3.6, 24, ROSE)
        self.play(FadeIn(r4), run_time=0.5)
        self.wait(3.5)
        self.play(t_relu.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        self.wait(1.5)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        gd.clear_updaters()
        dots.clear_updaters()
        f1 = Text("một lớp:  x ↦ σ(Wx + b)", font=FONT, font_size=30, color=TXT)
        f2 = Text("Wx + b: biến đổi afin (lưới vẫn thẳng)", font=FONT, font_size=28, color=SOFT)
        f3 = Text("σ = ReLU bẻ cong, gập không gian: tách được XOR", font=FONT, font_size=27, color=MINT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -4.2, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(r4), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: với lớp trên, điểm x = (2; −1) được đưa tới h nào?\nVì sao bỏ ReLU thì không tách được XOR?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -4.2, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
