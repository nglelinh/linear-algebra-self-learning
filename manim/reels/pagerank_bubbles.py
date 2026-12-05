"""Reel pagerank-bubbles (Chương 13, bài 13-04): PageRank, hạng của trang web.
Bốn trang: 1 → 2, 3;  2 → 3;  3 → 1;  4 → 1, 3.
M = [0 0 1 0,5; 0,5 0 0 0; 0,5 1 0 0,5; 0 0 0 0] (cột j = liên kết ra của j).
G = αM + (1 − α)/4·11ᵀ, α = 0,85. r₀ = (1/4, …); r ≈ (0,380; 0,199; 0,384; 0,0375).
Render: manim -qh --fps 30 --disable_caching pagerank_bubbles.py PageRankBubbles"""
from la_theme import *

M = np.array([[0, 0, 1, 0.5], [0.5, 0, 0, 0], [0.5, 1, 0, 0.5], [0, 0, 0, 0]])
ALPHA = 0.85
G = ALPHA * M + (1 - ALPHA) / 4 * np.ones((4, 4))
LINKS = [(1, 2), (1, 3), (2, 3), (3, 1), (4, 1), (4, 3)]
POS = {1: np.array([-2.2, 3.6, 0]), 2: np.array([2.2, 3.6, 0]), 3: np.array([-2.2, 0.6, 0]),
       4: np.array([2.2, 0.6, 0])}
PCOL = {1: ACC, 2: MINT, 3: ROSE, 4: SOFT}


def nf(x, d=3):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def iterates(n):
    r = np.ones(4) / 4
    out = [r.copy()]
    for _ in range(n):
        r = G @ r
        out.append(r.copy())
    return out


IT = iterates(30)
assert np.allclose(IT[1], [0.35625, 0.14375, 0.4625, 0.0375])


class PageRankBubbles(Scene):
    def construct(self):
        Bt = Beats(self, "pagerank-bubbles")
        self.add(background())
        ttl = title("PageRank: hạng của trang web", 46)

        # ----- hook: đồ thị liên kết -----
        Bt.mark("hook")
        cap = caption("Bốn trang web và các liên kết. Trang nào quan trọng nhất?")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        nodes = {}
        nlabs = {}
        for i in range(1, 5):
            nodes[i] = Circle(radius=0.55, color=PCOL[i], stroke_width=4, fill_color=PCOL[i], fill_opacity=0.18).move_to(POS[i])
            nlabs[i] = Text(str(i), font=FONT, font_size=36, color=PCOL[i]).move_to(POS[i])
        self.play(LaggedStart(*[FadeIn(VGroup(nodes[i], nlabs[i]), scale=0.5) for i in range(1, 5)], lag_ratio=0.2),
                  run_time=1.5)
        edges = {}
        for a, b in LINKS:
            d = POS[b] - POS[a]
            d = d / np.linalg.norm(d)
            edges[(a, b)] = arrow(POS[a] + d * 0.6, POS[b] - d * 0.62, TXT, 3, 0.16)
        self.play(LaggedStart(*[Create(e) for e in edges.values()], lag_ratio=0.15), run_time=2.0)
        r0 = readout("đếm liên kết trỏ vào: trang 3 có 3, trang 1 có 2, trang 2 có 1, trang 4 có 0", -3.2, 24, TXT)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(4.0)

        # ----- người lướt web -----
        Bt.mark("surfer")
        self.play(ReplacementTransform(cap, cap := caption("Người lướt web ngẫu nhiên: mỗi bước bấm một liên kết ra")),
                  FadeOut(r0), run_time=0.6)
        path = [1, 2, 3, 1, 3, 1, 2, 3]
        walker = glow_dot(POS[1], TXT, radius=0.06)
        self.play(FadeIn(walker), run_time=0.5)
        for a, b in zip(path, path[1:]):
            self.play(MoveAlongPath(walker, Line(POS[a], POS[b])),
                      Indicate(edges[(a, b)], color=ACC, scale_factor=1.0), run_time=0.7)
        r1 = readout("hạng của trang = tỷ lệ thời gian người lướt web ở trang đó về lâu dài", -3.2, 25, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(3.5)

        # ----- ma trận liên kết -----
        Bt.mark("matrix")
        self.play(ReplacementTransform(cap, cap := caption("Ma trận liên kết M: cột j chia đều cho các liên kết ra của j")),
                  FadeOut(r1), FadeOut(walker), run_time=0.6)
        rows = ["0      0      1     0,5", "0,5    0      0      0", "0,5    1      0     0,5", "0      0      0      0"]
        mt = VGroup(*[Text(rw, font="DejaVu Sans Mono", font_size=28, color=TXT) for rw in rows]).arrange(DOWN, buff=0.22)
        lb = Text("M  =", font=FONT, font_size=32, color=TXT)
        grp = VGroup(lb, mt).arrange(RIGHT, buff=0.3)
        br_l = Text("[", font=FONT, font_size=120, color=SOFT).next_to(mt, LEFT, 0.1).shift(RIGHT * 0.9)
        mbox_note = Text("cột 4: trang 4 trỏ tới 1 và 3 → mỗi trang 0,5", font=FONT, font_size=22, color=SOFT)
        card_m = VGroup(grp, mbox_note).arrange(DOWN, buff=0.35).move_to([0, -4.3, 0])
        self.play(FadeIn(card_m), run_time=0.8)
        self.wait(5.0)

        # ----- bong bóng hạng -----
        Bt.mark("bubbles")
        self.play(ReplacementTransform(cap, cap := caption("Lặp r ← G r, α = 0,85: bong bóng co giãn theo hạng")),
                  FadeOut(card_m), run_time=0.6)
        rk = ValueTracker(0.0)   # chỉ số bước (nội suy)
        NSTEP = 12

        def r_at():
            s = rk.get_value()
            k = int(np.floor(s))
            f = s - k
            k2 = min(k + 1, len(IT) - 1)
            return (1 - f) * IT[min(k, len(IT) - 1)] + f * IT[k2]
        for i in range(1, 5):
            nodes[i].clear_updaters()
        bubbles = {}
        for i in range(1, 5):
            def mk(i=i):
                rad = 0.25 + 2.2 * r_at()[i - 1]
                return Circle(radius=rad, color=PCOL[i], stroke_width=4, fill_color=PCOL[i], fill_opacity=0.3).move_to(POS[i])
            bubbles[i] = always_redraw(mk)
            self.remove(nodes[i])
            self.add(bubbles[i], nlabs[i])
        # thanh hạng phía dưới
        BY = -4.6
        BH = 3.0

        def bars():
            g = VGroup()
            r = r_at()
            for j in range(4):
                h = max(r[j] * BH / 0.5, 1e-3)
                g.add(Rectangle(width=1.1, height=h, color=PCOL[j + 1], fill_color=PCOL[j + 1], fill_opacity=0.8,
                                stroke_width=0).move_to([-2.7 + j * 1.8, BY + h / 2, 0]))
            g.add(Line([-3.8, BY, 0], [3.8, BY, 0], color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
            return g
        barb = always_redraw(bars)
        blab = VGroup(*[Text(str(j), font=FONT, font_size=22, color=PCOL[j]).move_to([-2.7 + (j - 1) * 1.8, BY - 0.3, 0])
                       for j in range(1, 5)])
        step_txt = live_text(lambda: f"bước k = {int(round(rk.get_value()))}", -6.0, 26, SOFT)
        self.play(FadeIn(barb), FadeIn(blab), FadeIn(step_txt), run_time=0.8)
        self.play(rk.animate.set_value(NSTEP), run_time=12.0, rate_func=linear)
        r2 = readout("r ≈ (0,380;  0,199;  0,384;  0,0375):  trang 3 đứng đầu, trang 1 gần bằng", -6.7, 24, MINT)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(4.0)

        # ----- damping -----
        Bt.mark("damping")
        self.play(ReplacementTransform(cap, cap := caption("Vì sao cần α: với xác suất 1 − α người lướt web nhảy tới trang bất kỳ")),
                  FadeOut(r2), FadeOut(step_txt), run_time=0.6)
        d1 = readout("G = α M + (1 − α)/4 · 1 1ᵀ,    α = 0,85", -5.7, 28, TXT)
        d2 = readout("trang 4 không có liên kết vào: chỉ nhận phần nhảy ngẫu nhiên 0,0375", -6.4, 23, SOFT)
        d3 = readout("G có mọi phần tử dương ⇒ PageRank duy nhất, lặp hội tụ từ mọi r₀", -7.1, 23, MINT)
        self.play(FadeIn(d1), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(d2), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(d3), run_time=0.5)
        self.wait(3.5)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        for i in range(1, 5):
            bubbles[i].clear_updaters()
        barb.clear_updaters()
        allg = VGroup(*bubbles.values(), *nlabs.values(), *edges.values(), barb, blab, step_txt, d1, d2, d3)
        f1 = Text("PageRank: phân phối dừng của ma trận Google G", font=FONT, font_size=28, color=TXT)
        f2 = Text("r = G r,   r ≥ 0,   tổng bằng 1", font=FONT, font_size=30, color=MINT)
        f3 = Text("tính bằng lặp luỹ thừa rₖ₊₁ = G rₖ, khoảng 50–100 vòng", font=FONT, font_size=26, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(allg), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        pnames = ["1", "2", "3", "4"]

        def mixc(c1, c2, a):
            a = float(np.clip(a, 0, 1))
            h1 = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
            h2 = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
            return "#" + "".join(f"{int(round(u + (v - u) * a)):02x}" for u, v in zip(h1, h2))

        def table(rows, headers, widths, center=(0, 0), ch=0.62, size=24, row_colors=None):
            nr, nc = len(rows), len(headers)
            g = VGroup()
            cells = [[None] * nc for _ in range(nr)]
            xs = []
            x = center[0] - sum(widths) / 2
            for w in widths:
                xs.append(x + w / 2)
                x += w
            oy = center[1] + nr * ch / 2
            for i in range(nr):
                for j in range(nc):
                    b = Rectangle(width=widths[j], height=ch, stroke_color=SOFT, stroke_width=1.2, stroke_opacity=0.5,
                                  fill_color="#0d1733", fill_opacity=0.95).move_to([xs[j], oy - (i + 0.5) * ch, 0])
                    t = Text(rows[i][j], font=FONT, font_size=size, color=TXT if not row_colors else row_colors[i])
                    t.move_to(b.get_center())
                    g.add(b, t)
                    cells[i][j] = VGroup(b, t)
            heads = VGroup()
            for j, htxt in enumerate(headers):
                if htxt:
                    heads.add(Text(htxt, font=FONT, font_size=size, color=SOFT).move_to([xs[j], oy + 0.42, 0]))
            return g, cells, heads

        # ----- bảng các vòng lặp luỹ thừa -----
        Bt.mark("iters")
        old_all = Group(*[m for m in self.mobjects if not isinstance(m, ImageMobject) and m is not ttl and m is not cap])
        ks = list(range(0, 7))
        rows = []
        for i in range(4):
            rows.append([pnames[i]] + [nf(IT[k][i], 3) for k in ks])
        T, C, H = table(rows, ["trang"] + [f"r{k}".translate(str.maketrans("0123456", "₀₁₂₃₄₅₆")) for k in ks],
                        [1.0] + [1.0] * len(ks), center=(0, 3.0), row_colors=[PCOL[i] for i in range(1, 5)], size=23)
        self.play(ReplacementTransform(cap, cap := caption("Lặp luỹ thừa rₖ₊₁ = G rₖ, bắt đầu từ r₀ = (1/4, …)")),
                  FadeOut(old_all), run_time=0.8)
        self.play(FadeIn(H), run_time=0.4)
        for j in range(len(ks) + 1):
            self.play(LaggedStart(*[FadeIn(C[i][j]) for i in range(4)], lag_ratio=0.15), run_time=0.55)
        r_i1 = readout("trang 3: 0,250 → 0,463 → 0,327 → 0,404 → 0,387 → 0,374 …  dao động rồi ổn định", -1.6, 23, ROSE)
        self.play(FadeIn(r_i1), run_time=0.5)
        self.wait(3.5)
        r_i2 = readout("trang 4 luôn 0,038 từ r₁: chỉ nhận phần nhảy ngẫu nhiên (1 − α)/4", -2.3, 23, SOFT)
        self.play(FadeIn(r_i2), run_time=0.5)
        self.wait(3.5)

        # đồ thị hội tụ
        KMAX = 14
        GX0, GX1, GY0, GY1 = -3.7, 3.9, -6.9, -3.3

        def gp(k, v):
            return np.array([GX0 + (GX1 - GX0) * k / KMAX, GY0 + (GY1 - GY0) * v / 0.55, 0.0])
        gax = VGroup(Line(gp(0, 0), gp(KMAX, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                     Line(gp(0, 0), gp(0, 0.55), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
        for k in (0, 2, 4, 6, 8, 10, 12, 14):
            gax.add(Text(str(k), font=FONT, font_size=18, color=SOFT).move_to(gp(k, 0) + DOWN * 0.28))
        for v in (0.2, 0.4):
            gax.add(Text(nf(v, 1), font=FONT, font_size=18, color=SOFT).move_to(gp(0, v) + LEFT * 0.35))
        gax.add(Text("k", font=SERIF, font_size=22, color=SOFT).move_to(gp(KMAX, 0) + RIGHT * 0.3))
        curves = VGroup()
        for i in range(4):
            pts = [gp(k, IT[k][i]) for k in range(KMAX + 1)]
            curves.add(VMobject(color=PCOL[i + 1], stroke_width=3.5).set_points_as_corners(pts))
        self.play(FadeIn(gax), run_time=0.6)
        self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3), run_time=6.0, rate_func=linear)
        r_i3 = readout("bốn đường tiến về r ≈ (0,380; 0,199; 0,384; 0,0375)", -7.6, 24, ACC)
        self.play(FadeIn(r_i3), run_time=0.5)
        self.wait(3.5)

        # ----- vì sao trang 1 gần bằng trang 3 -----
        Bt.mark("prestige")
        self.play(ReplacementTransform(cap, cap := caption("Vì sao trang 1 gần bằng trang 3 dù ít liên kết trỏ vào hơn?")),
                  FadeOut(T), FadeOut(H), FadeOut(gax), FadeOut(curves), FadeOut(r_i1), FadeOut(r_i2), FadeOut(r_i3),
                  run_time=0.8)
        gp_pos = {1: np.array([-2.3, 3.8, 0]), 2: np.array([2.3, 3.8, 0]), 3: np.array([-2.3, 0.9, 0]),
                  4: np.array([2.3, 0.9, 0])}
        nodes = {}
        for i in range(1, 5):
            c = Circle(radius=0.55, color=PCOL[i], stroke_width=3, fill_color="#0d1733", fill_opacity=1).move_to(gp_pos[i])
            t = Text(str(i), font=FONT, font_size=32, color=PCOL[i]).move_to(gp_pos[i])
            nodes[i] = VGroup(c, t)
        edges2 = {}
        for (a, b) in LINKS:
            s, e = gp_pos[a], gp_pos[b]
            d = (e - s) / np.linalg.norm(e - s)
            edges2[(a, b)] = arrow(s + d * 0.6, e - d * 0.6, TXT, 3, 0.16)
        self.play(LaggedStart(*[FadeIn(n) for n in nodes.values()], lag_ratio=0.2), run_time=1.0)
        self.play(LaggedStart(*[Create(e) for e in edges2.values()], lag_ratio=0.15), run_time=1.5)
        inl = {1: "vào: 3, 4", 2: "vào: 1", 3: "vào: 1, 2, 4", 4: "vào: —"}
        il = {}
        offs = {1: UP * 0.95, 2: UP * 0.95, 3: DOWN * 0.95, 4: DOWN * 0.95}
        for i in range(1, 5):
            il[i] = Text(inl[i], font=FONT, font_size=22, color=TXT).move_to(gp_pos[i] + offs[i])
        self.play(LaggedStart(*[FadeIn(l) for l in il.values()], lag_ratio=0.2), run_time=1.2)
        r_p1 = readout("đếm liên kết vào: trang 3 có 3, trang 1 có 2 ⇒ trang 3 thắng?", -2.0, 24, TXT)
        self.play(FadeIn(r_p1), run_time=0.5)
        self.wait(3.5)
        self.play(edges2[(3, 1)].animate.set_color(ACC).set_stroke(width=7), nodes[3][0].animate.set_stroke(width=6),
                  run_time=0.8)
        r_p2 = readout("nhưng trang 3 chỉ có một liên kết ra, trỏ tới trang 1:\nnó dồn toàn bộ “uy tín” của mình cho trang 1", -3.2, 24, ACC)
        self.play(FadeOut(r_p1), FadeIn(r_p2), run_time=0.5)
        self.wait(4.5)
        r_p3 = readout("PageRank: r₁ ≈ 0,380,  r₃ ≈ 0,384 — gần như ngang nhau", -4.6, 25, MINT)
        self.play(FadeIn(r_p3), run_time=0.5)
        self.wait(3.5)
        r_p4 = readout("trang 4 không có liên kết vào: chỉ nhận (1 − α)/4 = 0,0375", -5.4, 24, SOFT)
        self.play(FadeIn(r_p4), run_time=0.5)
        self.wait(3.5)

        # ----- mô phỏng người lướt web -----
        Bt.mark("sim")
        self.play(ReplacementTransform(cap, cap := caption("Mô phỏng: người lướt web đi 400 bước theo G")),
                  *[FadeOut(e) for e in edges2.values()], *[FadeOut(l) for l in il.values()],
                  FadeOut(r_p2), FadeOut(r_p3), FadeOut(r_p4), run_time=0.8)
        rng = np.random.default_rng(7)
        NSTEP = 400
        path = [0]
        cur = 0
        for _ in range(NSTEP):
            cur = int(rng.choice(4, p=G[:, cur]))
            path.append(cur)
        counts = np.zeros(4)
        frac_hist = [[] for _ in range(4)]
        for k, s in enumerate(path):
            counts[s] += 1
            for i in range(4):
                frac_hist[i].append(counts[i] / (k + 1))
        # đưa đồ thị lên trên, biểu đồ cột tần suất ở dưới
        for i in range(1, 5):
            pass
        shift = UP * 0.6
        self.play(*[nodes[i].animate.shift(shift) for i in range(1, 5)], run_time=0.6)
        npos = {i: gp_pos[i] + np.array([0, 0.6, 0]) for i in range(1, 5)}
        edges3 = {}
        for (a, b) in LINKS:
            s, e = npos[a], npos[b]
            d = (e - s) / np.linalg.norm(e - s)
            edges3[(a, b)] = arrow(s + d * 0.6, e - d * 0.6, TXT, 3, 0.16)
        self.play(*[Create(e) for e in edges3.values()], run_time=0.8)
        walker = glow_dot(npos[path[0] + 1], WHITE, 0.07, 0.25)
        self.play(FadeIn(walker), run_time=0.4)
        step_tr = ValueTracker(0.0)
        base_y = -5.6
        BH = 3.2
        bx = {i: -3.3 + (i - 1) * 2.2 for i in range(1, 5)}
        axis_b = Line([-4.2, base_y, 0], [4.2, base_y, 0], color=SOFT, stroke_width=1.5, stroke_opacity=0.5)
        barsim = {}
        blab_s = {}
        for i in range(1, 5):
            barsim[i] = always_redraw(lambda i=i: Rectangle(
                width=1.2, height=max(BH * frac_hist[i - 1][int(round(step_tr.get_value()))] / 0.5, 0.01),
                stroke_width=0, fill_color=PCOL[i], fill_opacity=0.85).move_to(
                [bx[i], base_y + BH * frac_hist[i - 1][int(round(step_tr.get_value()))] / 0.5 / 2, 0]))
            blab_s[i] = Text(str(i), font=FONT, font_size=24, color=PCOL[i]).move_to([bx[i], base_y - 0.35, 0])
        tgt = VGroup()
        rr = IT[-1]
        for i in range(1, 5):
            y = base_y + BH * rr[i - 1] / 0.5
            tgt.add(DashedLine([bx[i] - 0.75, y, 0], [bx[i] + 0.75, y, 0], color=TXT, stroke_width=2, dash_length=0.08))
        self.add(*barsim.values())
        self.play(FadeIn(axis_b), *[FadeIn(l) for l in blab_s.values()], run_time=0.5)
        live_s = live_text(lambda: f"bước {int(round(step_tr.get_value()))}", -0.9, 26, TXT)
        self.play(FadeIn(live_s), run_time=0.3)
        # đi từng bước: 12 bước đầu chậm, sau đó nhanh
        for k in range(1, 13):
            a, b = path[k - 1] + 1, path[k] + 1
            self.play(walker.animate.move_to(npos[b]), step_tr.animate.set_value(k), run_time=0.55)
        self.play(FadeIn(tgt), run_time=0.5)
        r_m1 = readout("cột: tỉ lệ thời gian ở mỗi trang; vạch đứt: PageRank", -6.6, 24, TXT)
        self.play(FadeIn(r_m1), run_time=0.4)
        self.play(step_tr.animate.set_value(NSTEP), run_time=7.0, rate_func=linear,
                  )
        for i in range(1, 5):
            barsim[i].clear_updaters()
        fin = [frac_hist[i][NSTEP] for i in range(4)]
        r_m2 = readout("sau 400 bước: " + ",  ".join(f"{nf(v, 3)}" for v in fin) + "   ≈   PageRank", -7.3, 24, MINT)
        self.play(FadeIn(r_m2), run_time=0.5)
        self.wait(3.5)

        # ----- thay đổi α -----
        Bt.mark("alpha")
        self.play(ReplacementTransform(cap, cap := caption("Thay đổi hệ số damping α")),
                  *[FadeOut(e) for e in edges3.values()], *[FadeOut(nodes[i]) for i in range(1, 5)], FadeOut(walker),
                  *[FadeOut(barsim[i]) for i in range(1, 5)], *[FadeOut(l) for l in blab_s.values()], FadeOut(axis_b),
                  FadeOut(tgt), FadeOut(live_s), FadeOut(r_m1), FadeOut(r_m2), run_time=0.8)
        alphas = [0.5, 0.85, 0.95, 1.0]
        res = []
        for a in alphas:
            Ga = a * M + (1 - a) / 4 * np.ones((4, 4))
            r = np.ones(4) / 4
            for _ in range(400):
                r = Ga @ r
            res.append(r)
        arows = []
        for j, a in enumerate(alphas):
            arows.append([nf(a, 2)] + [nf(v, 3) for v in res[j]])
        AT, AC, AH = table(arows, ["α", "trang 1", "trang 2", "trang 3", "trang 4"], [1.2, 1.5, 1.5, 1.5, 1.5],
                           center=(0, 3.2), size=25)
        self.play(FadeIn(AH), run_time=0.4)
        for j in range(len(alphas)):
            self.play(LaggedStart(*[FadeIn(AC[j][c]) for c in range(5)], lag_ratio=0.15), run_time=0.9)
            self.wait(1.2)
        r_a1 = readout("α nhỏ: nhảy ngẫu nhiên nhiều ⇒ các trang gần bằng nhau hơn", -0.2, 24, TXT)
        self.play(FadeIn(r_a1), run_time=0.5)
        self.wait(3.0)
        r_a2 = readout("α → 1: trang 4 (không liên kết vào) có hạng → 0", -1.0, 24, SOFT)
        self.play(FadeIn(r_a2), run_time=0.5)
        self.wait(3.0)
        r_a3 = readout("Google chọn α = 0,85: cân bằng giữa theo liên kết và khám phá", -1.8, 24, ACC)
        self.play(FadeIn(r_a3), run_time=0.5)
        self.wait(3.5)
        f_a = Text("rₖ₊₁ = α M rₖ + (1 − α)/n · 1", font=SERIF, font_size=34, color=MINT).move_to([0, -3.6, 0])
        r_a4 = readout("không cần tạo G dày: chỉ nhân với ma trận thưa M", -4.6, 24, TXT)
        self.play(FadeIn(f_a), run_time=0.7)
        self.wait(3.0)
        self.play(FadeIn(r_a4), run_time=0.5)
        self.wait(3.5)
        r_a5 = readout("ví dụ α = 0,5: trang 4 nhận đúng (1 − 0,5)/4 = 0,125", -5.4, 24, SOFT)
        self.play(FadeIn(r_a5), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(AT, AH, r_a1, r_a2, r_a3, f_a, r_a4, r_a5)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: nếu bỏ phần nhảy ngẫu nhiên (α = 1), trang 4 có hạng bao nhiêu?\nVì sao cần α < 1?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.9, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
