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
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        def mixc(c1, c2, a):
            a = float(np.clip(a, 0, 1))
            h1 = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
            h2 = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
            return "#" + "".join(f"{int(round(u + (v - u) * a)):02x}" for u, v in zip(h1, h2))

        def table(rows, headers, widths, center=(0, 0), ch=0.66, size=25, row_colors=None, heat=None):
            """rows: list các list chuỗi. headers: list chuỗi. heat: dict (i,j)->màu nền."""
            nr, nc = len(rows), len(headers)
            g = VGroup()
            cells = [[None] * nc for _ in range(nr)]
            xs = []
            tot = sum(widths)
            x = center[0] - tot / 2
            for w in widths:
                xs.append(x + w / 2)
                x += w
            oy = center[1] + nr * ch / 2
            for i in range(nr):
                for j in range(nc):
                    col = "#0d1733"
                    if heat and (i, j) in heat:
                        col = heat[(i, j)]
                    b = Rectangle(width=widths[j], height=ch, stroke_color=SOFT, stroke_width=1.2, stroke_opacity=0.5,
                                  fill_color=col, fill_opacity=0.95).move_to([xs[j], oy - (i + 0.5) * ch, 0])
                    tc = TXT if not row_colors else row_colors[i]
                    t = Text(rows[i][j], font=FONT, font_size=size, color=tc).move_to(b.get_center())
                    g.add(b, t)
                    cells[i][j] = VGroup(b, t)
            heads = VGroup()
            for j, htxt in enumerate(headers):
                heads.add(Text(htxt, font=FONT, font_size=size, color=SOFT).move_to([xs[j], oy + 0.45, 0]))
            return g, cells, heads

        def fmtv(v):
            return "(" + "; ".join(nf(c, 0) for c in v) + ")"

        pts4 = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)]
        labs4 = [XOR[p] for p in pts4]
        rcol = [C1L if l == 1 else C0L for l in labs4]

        # ----- bảng tính từng điểm -----
        Bt.mark("table")
        gd.clear_updaters()
        dots.clear_updaters()
        old_all = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap])
        rows = []
        for p, l in zip(pts4, labs4):
            x = np.array(p)
            rows.append([fmtv(x), fmtv(affine(x)), fmtv(hidden(x)), nf(hidden(x)[0] - 2 * hidden(x)[1], 0), str(l)])
        T, C, H = table(rows, ["x", "z = Wx + b", "h = ReLU(z)", "ŷ = h₁ − 2h₂", "nhãn"],
                        [1.45, 1.75, 1.85, 1.85, 0.95], center=(0, 2.3), row_colors=rcol, size=23)
        self.play(ReplacementTransform(cap, cap := caption("Tính từng bước cho bốn điểm XOR")),
                  FadeOut(old_all), run_time=0.8)
        self.play(FadeIn(H), run_time=0.5)
        for j in (0, 4):
            self.play(LaggedStart(*[FadeIn(C[i][j]) for i in range(4)], lag_ratio=0.2), run_time=0.8)
        r_t0 = readout("cột x: bốn góc của hình vuông; nhãn 1 là hai góc kề trục", -2.4, 25, TXT)
        self.play(FadeIn(r_t0), run_time=0.5)
        self.wait(3.0)
        self.play(FadeOut(r_t0), LaggedStart(*[FadeIn(C[i][1]) for i in range(4)], lag_ratio=0.3), run_time=1.6)
        r_t1 = readout("Wx + b: (0; 0) → (0; −1), thành phần thứ hai bị âm", -2.4, 25, SOFT)
        self.play(FadeIn(r_t1), run_time=0.5)
        self.wait(3.0)
        self.play(LaggedStart(*[FadeIn(C[i][2]) for i in range(4)], lag_ratio=0.3), run_time=1.6)
        r_t2 = readout("ReLU gập (0; −1) về (0; 0); (1; 0) và (0; 1) cùng cho h = (1; 0)", -3.1, 25, MINT)
        self.play(FadeOut(r_t1), FadeIn(r_t2), run_time=0.5)
        self.wait(3.5)
        self.play(LaggedStart(*[FadeIn(C[i][3]) for i in range(4)], lag_ratio=0.3), run_time=1.6)
        r_t3 = readout("ŷ: 0, 1, 1, 0 — khớp nhãn: ngưỡng 1/2 tách được", -3.8, 26, ACC)
        self.play(FadeIn(r_t3), run_time=0.5)
        self.wait(4.0)

        # ----- dạng theo lô -----
        Bt.mark("batch")
        self.play(ReplacementTransform(cap, cap := caption("Dạng theo lô: cả bốn mẫu tính một lần bằng phép nhân ma trận")),
                  FadeOut(T), FadeOut(H), FadeOut(r_t2), FadeOut(r_t3), run_time=0.8)
        Xm = np.array(pts4)
        Hm = np.maximum(Xm @ W.T + B, 0)
        Xrows = [[nf(v, 0) for v in r] for r in Xm]
        Xt_, Xc, Xh = table(Xrows, ["x₁", "x₂"], [1.1, 1.1], center=(-2.6, 3.0), row_colors=rcol)
        labX = Text("X (4 × 2)", font=SERIF, font_size=30, color=ACC).move_to([-2.6, 0.9, 0])
        Wt = W.T
        Wrows = [[nf(v, 0) for v in r] for r in Wt]
        Wt_, Wc, Wh = table(Wrows, ["", ""], [1.0, 1.0], center=(0.6, 3.3), size=25)
        labW = Text("Wᵀ", font=SERIF, font_size=30, color=MINT).move_to([0.6, 1.9, 0])
        self.play(FadeIn(Xt_), FadeIn(Xh), FadeIn(labX), run_time=0.9)
        self.play(FadeIn(Wt_), FadeIn(labW), run_time=0.7)
        Z = Xm @ W.T + B
        Zrows = [[nf(v, 0) for v in r] for r in Z]
        Zt, Zc, Zh = table(Zrows, ["z₁", "z₂"], [1.1, 1.1], center=(2.9, 3.0), row_colors=rcol)
        labZ = Text("Z = XWᵀ + 1bᵀ", font=SERIF, font_size=28, color=TXT).move_to([2.9, 0.9, 0])
        self.play(FadeIn(Zh), FadeIn(labZ), run_time=0.5)
        for i in range(4):
            hlx = SurroundingRectangle(VGroup(*[Xc[i][j] for j in range(2)]), buff=0.02, color=ACC, stroke_width=3)
            self.play(FadeIn(hlx), FadeIn(Zc[i][0]), FadeIn(Zc[i][1]), run_time=0.6)
            self.play(FadeOut(hlx), run_time=0.25)
        r_b1 = readout("hàng i của Z là W xᵢ + b:  (0; −1), (1; 0), (1; 0), (2; 1)", -1.8, 25, TXT)
        self.play(FadeIn(r_b1), run_time=0.5)
        self.wait(3.0)
        # ReLU theo lô
        Hrows = [[nf(v, 0) for v in r] for r in Hm]
        Ht_, Hc, Hh = table(Hrows, ["h₁", "h₂"], [1.1, 1.1], center=(2.9, -3.6), row_colors=rcol)
        labH = Text("H = ReLU(Z)", font=SERIF, font_size=28, color=MINT).move_to([2.9, -5.7, 0])
        yv = Hm[:, 0] - 2 * Hm[:, 1]
        Yrows = [[nf(v, 0)] for v in yv]
        Yt, Yc, Yh = table(Yrows, ["ŷ"], [1.0], center=(-0.3, -3.6), row_colors=rcol)
        labY = Text("ŷ = H w,  w = (1; −2)", font=SERIF, font_size=26, color=ACC).move_to([-1.3, -5.7, 0])
        self.play(FadeIn(Ht_), FadeIn(Hh), FadeIn(labH), run_time=0.9)
        self.play(FadeIn(Yt), FadeIn(Yh), FadeIn(labY), run_time=0.9)
        r_b2 = readout("PyTorch tính cả lô như vậy: một phép nhân ma trận cho mọi mẫu", -6.7, 24, SOFT)
        self.play(FadeIn(r_b2), run_time=0.5)
        self.wait(4.0)

        # ----- bỏ ReLU: sai ở (0;0) -----
        Bt.mark("norelu2")
        self.play(ReplacementTransform(cap, cap := caption("Bỏ ReLU: ŷ = 2 − x₁ − x₂, sai ở điểm (0; 0)")),
                  FadeOut(Xt_), FadeOut(Xh), FadeOut(labX), FadeOut(Wt_), FadeOut(labW), FadeOut(Zt), FadeOut(Zh),
                  FadeOut(labZ), FadeOut(Ht_), FadeOut(Hh), FadeOut(labH), FadeOut(Yt), FadeOut(Yh), FadeOut(labY),
                  FadeOut(r_b1), FadeOut(r_b2), run_time=0.8)
        lin = []
        for p in pts4:
            z = affine(np.array(p))
            lin.append(z[0] - 2 * z[1])
        rows2 = []
        for p, l, lv in zip(pts4, labs4, lin):
            x = np.array(p)
            rows2.append([fmtv(x), fmtv(affine(x)), nf(lv, 0), str(l)])
        T2, C2, H2 = table(rows2, ["x", "Wx + b", "ŷ = z₁ − 2z₂", "nhãn"], [1.6, 1.8, 2.2, 1.1],
                           center=(0, 2.4), row_colors=rcol, size=25)
        self.play(FadeIn(H2), LaggedStart(*[FadeIn(C2[i][0]) for i in range(4)], lag_ratio=0.15), run_time=0.9)
        for j in (1, 2, 3):
            self.play(LaggedStart(*[FadeIn(C2[i][j]) for i in range(4)], lag_ratio=0.2), run_time=1.0)
        bad = SurroundingRectangle(C2[0][2], buff=0.03, color=WARN, stroke_width=4)
        self.play(Create(bad), run_time=0.6)
        r_n1 = readout("ŷ = (x₁ + x₂) − 2(x₁ + x₂ − 1) = 2 − x₁ − x₂", -2.6, 26, TXT)
        r_n2 = readout("giá trị 2, 1, 1, 0: điểm (0; 0) cho ŷ = 2 nhưng nhãn 0", -3.4, 25, WARN)
        self.play(FadeIn(r_n1), run_time=0.5)
        self.wait(3.0)
        r_n3 = readout("2 − x₁ − x₂ = 1/2 là một đường thẳng: không thể tách XOR", -4.2, 25, ROSE)
        self.play(FadeIn(r_n2), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_n3), run_time=0.5)
        self.wait(3.5)

        # ----- gradient: tích ngoài -----
        Bt.mark("grad")
        self.play(ReplacementTransform(cap, cap := caption("Huấn luyện: gradient theo W là một tích ngoài δxᵀ")),
                  FadeOut(T2), FadeOut(H2), FadeOut(bad), FadeOut(r_n1), FadeOut(r_n2), FadeOut(r_n3), run_time=0.8)
        xv = np.array([1.0, 1.0])
        dv = np.array([0.5, -0.3])
        Gt = np.outer(dv, xv)
        g1 = Text("x = (1; 1),   δ = (0,5; −0,3)", font=FONT, font_size=30, color=TXT).move_to([0, 4.4, 0])
        g2 = Text("∂L/∂W = δxᵀ", font=SERIF, font_size=36, color=ACC).move_to([0, 3.4, 0])
        self.play(FadeIn(g1), FadeIn(g2), run_time=0.8)
        grows = [[nf(v, 1) for v in r] for r in Gt]
        GG, GC, GH = table(grows, ["x₁ = 1", "x₂ = 1"], [1.6, 1.6], center=(0.6, 1.2), size=28)
        # nhãn hàng δ
        rl = VGroup(Text("δ₁ = 0,5", font=FONT, font_size=24, color=ROSE).move_to([-1.9, 1.53, 0]),
                    Text("δ₂ = −0,3", font=FONT, font_size=24, color=ROSE).move_to([-1.9, 0.87, 0]))
        self.play(FadeIn(GH), FadeIn(rl), run_time=0.6)
        for i in range(2):
            for j in range(2):
                self.play(FadeIn(GC[i][j]), run_time=0.5)
        r_g1 = readout("ô (i, j) = δᵢ · xⱼ: mỗi hàng là δᵢ nhân với vectơ xᵀ", -1.4, 25, TXT)
        self.play(FadeIn(r_g1), run_time=0.5)
        self.wait(3.5)
        r_g2 = readout("hai hàng tỉ lệ với nhau ⇒ ma trận hạng 1", -2.2, 26, MINT)
        self.play(FadeIn(r_g2), run_time=0.5)
        self.wait(3.0)
        g3 = Text("∂L/∂b = δ,     ∂L/∂x = Wᵀδ", font=SERIF, font_size=32, color=TXT).move_to([0, -3.6, 0])
        r_g3 = readout("lan truyền ngược qua lớp = nhân với ma trận chuyển vị Wᵀ", -4.6, 25, SOFT)
        self.play(FadeIn(g3), run_time=0.7)
        self.wait(3.0)
        self.play(FadeIn(r_g3), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(g1, g2, GG, GH, rl, r_g1, r_g2, g3, r_g3)), run_time=0.6)

        # ----- một lớp khác: W khả nghịch, ReLU gập bốn vùng -----
        Bt.mark("fold")
        W2 = np.array([[1.0, 0.6], [-0.5, 1.0]])
        b2 = np.array([0.4, -0.3])
        s_aff = ValueTracker(0.0)
        s_relu = ValueTracker(0.0)

        def fmap2(x):
            a = s_aff.get_value()
            y = (1 - a) * x + a * (W2 @ x + b2)
            r = s_relu.get_value()
            return (1 - r) * y + r * np.maximum(y, 0.0)

        def grid2():
            g = VGroup()
            vals = np.linspace(-2.4, 2.4, 13)
            ts = np.linspace(-2.4, 2.4, 60)
            for i, v in enumerate(vals):
                col = spectral_n(i, len(vals))
                for horiz in (False, True):
                    pts = [P(fmap2(np.array([v, t]) if not horiz else np.array([t, v]))) for t in ts]
                    for piece in clip_polyline(pts):
                        ln = VMobject(color=col, stroke_width=1.5, stroke_opacity=0.8)
                        ln.set_points_as_corners(piece)
                        g.add(ln)
            return g
        gd2 = always_redraw(grid2)
        axf = VGroup(Line(P(-3.4, 0), P(3.4, 0), color=TXT, stroke_width=2, stroke_opacity=0.5),
                     Line(P(0, -3.0), P(0, 3.4), color=TXT, stroke_width=2, stroke_opacity=0.5))
        self.add(axf)
        self.play(ReplacementTransform(cap, cap := caption("Một lớp khác: W = [1 0,6; −0,5 1],  b = (0,4; −0,3)")),
                  FadeIn(gd2), run_time=1.0)
        self.play(s_aff.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        r_f1 = readout("det W = 1,3 ≠ 0: lưới vuông thành lưới hình bình hành, không bị ép dẹp", -3.6, 24, SOFT)
        self.play(FadeIn(r_f1), run_time=0.5)
        self.wait(3.0)
        self.play(s_relu.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
        r_f2 = readout("ReLU: vùng z₁ < 0 gập lên trục dọc, vùng z₂ < 0 gập lên trục ngang", -4.3, 24, MINT)
        r_f3 = readout("vùng cả hai âm dồn về gốc: mặt phẳng thành góc phần tư dương", -5.0, 24, TXT)
        self.play(FadeIn(r_f2), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_f3), run_time=0.5)
        self.wait(3.0)
        self.play(s_relu.animate.set_value(0.0), run_time=2.0, rate_func=smooth)
        self.play(s_relu.animate.set_value(1.0), run_time=2.0, rate_func=smooth)
        r_f4 = readout("chồng nhiều lớp như vậy: gập đi gập lại, tách được biên phức tạp", -5.7, 24, ACC)
        self.play(FadeIn(r_f4), run_time=0.5)
        self.wait(3.0)
        gd2.clear_updaters()
        self.play(FadeOut(VGroup(gd2, axf, r_f1, r_f2, r_f3, r_f4)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: với lớp trên, điểm x = (2; −1) được đưa tới h nào?\nVì sao bỏ ReLU thì không tách được XOR?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -4.2, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
