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
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: nếu bỏ phần nhảy ngẫu nhiên (α = 1), trang 4 có hạng bao nhiêu?\nVì sao cần α < 1?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.9, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
