"""Reel cosine-embedding (Chương 14, bài 14-01): độ tương tự cosin giữa các vectơ biểu diễn.
Bốn văn bản, ba từ ("vectơ", "ma trận", "xác suất"):
a = (1; 2; 0), b = (2; 4; 0) = 2a, c = (0; 1; 1), d = (3; 0; 1).
Khoảng cách Euclid: ‖a − b‖ = √5 ≈ 2,24 > ‖a − c‖ = √3 ≈ 1,73 (c "gần" a hơn, sai trực giác).
Cosin: cos(a, b) = 1; cos(a, c) = 2/√10 ≈ 0,632; cos(a, d) = 3/√(50) ≈ 0,424.
Cảnh 3D vẽ bằng phép chiếu trực giao tự tính. Render: manim -qh --fps 30 --disable_caching cosine_embedding.py CosineEmbedding"""
from la_theme import *

DOCS = {"a": np.array([1.0, 2.0, 0.0]), "b": np.array([2.0, 4.0, 0.0]),
        "c": np.array([0.0, 1.0, 1.0]), "d": np.array([3.0, 0.0, 1.0])}
COL = {"a": ACC, "b": MINT, "c": ROSE, "d": SOFT}


def cosv(x, y):
    return float(x @ y / np.linalg.norm(x) / np.linalg.norm(y))


assert abs(np.linalg.norm(DOCS["a"] - DOCS["b"]) - 5 ** 0.5) < 1e-12
assert abs(np.linalg.norm(DOCS["a"] - DOCS["c"]) - 3 ** 0.5) < 1e-12
assert abs(cosv(DOCS["a"], DOCS["b"]) - 1) < 1e-12
assert abs(cosv(DOCS["a"], DOCS["c"]) - 2 / 10 ** 0.5) < 1e-12

C0 = np.array([-0.4, 0.2, 0.0])
U = 1.0
EL = np.radians(18)
VIEW = {"az": np.radians(-30)}


def proj(v):
    x, y, z = np.asarray(v, float)
    th = VIEW["az"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, z * np.cos(EL) + y1 * np.sin(EL), 0.0])


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def vec(v, d=0):
    return "(" + "; ".join(nf(c, d) for c in v) + ")"


class CosineEmbedding(Scene):
    def construct(self):
        Bt = Beats(self, "cosine-embedding")
        self.add(background())
        ttl = title("Độ tương tự cosin giữa các vectơ biểu diễn", 42)

        def axes3():
            g = VGroup()
            for k in range(0, 5):
                g.add(Line(proj([k, 0, 0]), proj([k, 4.5, 0]), color=SOFT, stroke_width=1, stroke_opacity=0.15))
                g.add(Line(proj([0, k, 0]), proj([4.5, k, 0]), color=SOFT, stroke_width=1, stroke_opacity=0.15))
            names = ['"vectơ"', '"ma trận"', '"xác suất"']
            for e, t, off in zip(np.eye(3), names, [RIGHT * 0.1 + DOWN * 0.3, RIGHT * 0.2 + UP * 0.3, UP * 0.25]):
                g.add(arrow(proj([0, 0, 0]), proj(4.6 * e if t != '"xác suất"' else 2.6 * e), TXT, 2, 0.12))
                g.add(Text(t, font=FONT, font_size=22, color=TXT).move_to(proj((4.9 if t != '"xác suất"' else 2.9) * e) + off))
            return g
        ax = axes3()

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("Bốn văn bản, đếm số lần xuất hiện của ba từ")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        self.play(FadeIn(ax), run_time=1.0)
        arrs, labs = {}, {}
        offs = {"a": DOWN * 1.35 + LEFT * 0.9, "b": UP * 0.6 + RIGHT * 0.1, "c": LEFT * 0.75 + UP * 0.1,
                "d": UP * 0.35 + RIGHT * 0.75}
        for k, v in DOCS.items():
            arrs[k] = arrow(proj([0, 0, 0]), proj(v), COL[k], 5, 0.18)
            labs[k] = Text(f"{k} = {vec(v)}", font=FONT, font_size=24, color=COL[k]).move_to(proj(v) + offs[k])
        for k in "abcd":
            self.play(Create(arrs[k]), FadeIn(labs[k]), run_time=0.8)
        r0 = readout("b = 2a: văn bản b chính là a viết dài gấp đôi", -4.0, 28, MINT)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(4.0)

        # ----- khoảng cách Euclid -----
        Bt.mark("euclid")
        self.play(ReplacementTransform(cap, cap := caption("So bằng khoảng cách Euclid: c lại “gần” a hơn b")),
                  FadeOut(r0), run_time=0.6)
        dab = DashedLine(proj(DOCS["a"]), proj(DOCS["b"]), color=TXT, stroke_width=3, dash_length=0.08)
        dac = DashedLine(proj(DOCS["a"]), proj(DOCS["c"]), color=TXT, stroke_width=3, dash_length=0.08)
        self.play(Create(dab), Create(dac), run_time=1.0)
        r1 = readout("‖a − b‖ = √5 ≈ 2,24      ‖a − c‖ = √3 ≈ 1,73", -3.6, 28, TXT)
        r2 = readout("theo khoảng cách, c gần a hơn b: trái với trực giác về nội dung", -4.3, 25, ROSE)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(4.0)

        # ----- chuẩn hoá -----
        Bt.mark("normalize")
        self.play(ReplacementTransform(cap, cap := caption("Chuẩn hoá: kéo mỗi vectơ về độ dài 1, chỉ giữ hướng")),
                  FadeOut(dab), FadeOut(dac), FadeOut(r1), FadeOut(r2), run_time=0.6)
        t = ValueTracker(0.0)
        base = {k: v.copy() for k, v in DOCS.items()}
        unit = {k: v / np.linalg.norm(v) for k, v in DOCS.items()}

        def cur(k):
            a = t.get_value()
            return (1 - a) * base[k] + a * unit[k] * 2.6   # vẽ đơn vị dài 2,6 cho dễ nhìn
        dyn = {k: always_redraw(lambda k=k: arrow(proj([0, 0, 0]), proj(cur(k)), COL[k], 5, 0.18)) for k in "abcd"}
        for k in "abcd":
            self.remove(arrs[k])
            self.add(dyn[k])
        # mặt cầu đơn vị (vẽ vài vòng tròn)
        def sphere():
            g = VGroup()
            R = 2.6
            for ph in np.linspace(0, PI, 7)[1:-1]:
                pts = [proj(R * np.array([np.sin(ph) * np.cos(q), np.sin(ph) * np.sin(q), np.cos(ph)]))
                       for q in np.linspace(0, PI / 2, 30)]
                g.add(VMobject(color=SOFT, stroke_width=1, stroke_opacity=0.25).set_points_as_corners(pts))
            for q in np.linspace(0, PI / 2, 6):
                pts = [proj(R * np.array([np.sin(ph) * np.cos(q), np.sin(ph) * np.sin(q), np.cos(ph)]))
                       for ph in np.linspace(0, PI / 2, 30)]
                g.add(VMobject(color=SOFT, stroke_width=1, stroke_opacity=0.25).set_points_as_corners(pts))
            return g
        sph = sphere()
        self.play(t.animate.set_value(1.0), FadeIn(sph), run_time=4.0, rate_func=smooth)
        for k in "abcd":
            dyn[k].clear_updaters()
        r3 = readout("a và b trùng nhau trên mặt cầu: cùng hướng", -3.8, 28, MINT)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(4.0)

        # ----- góc -----
        Bt.mark("angle")
        self.play(ReplacementTransform(cap, cap := caption("Độ tương tự cosin = cosin của góc giữa hai vectơ")),
                  run_time=0.6)

        def arc_between(u, v, R, color):
            u = u / np.linalg.norm(u)
            v = v / np.linalg.norm(v)
            ang = np.arccos(np.clip(u @ v, -1, 1))
            w = v - (u @ v) * u
            if np.linalg.norm(w) < 1e-9:
                return VGroup()
            w = w / np.linalg.norm(w)
            pts = [proj(R * (np.cos(s) * u + np.sin(s) * w)) for s in np.linspace(0, ang, 30)]
            return VMobject(color=color, stroke_width=4).set_points_as_corners(pts)
        arc_ac = arc_between(DOCS["a"], DOCS["c"], 1.1, ROSE)
        arc_ad = arc_between(DOCS["a"], DOCS["d"], 1.6, SOFT)
        self.play(Create(arc_ac), run_time=1.0)
        r4 = readout("cos(a, b) = 1      cos(a, c) = 2/√10 ≈ 0,63      cos(a, d) ≈ 0,42", -3.8, 26, TXT)
        self.play(FadeOut(r3), FadeIn(r4), run_time=0.5)
        self.play(Create(arc_ad), run_time=1.0)
        r5 = readout("thứ tự giống a:  b (1)  →  c (0,63)  →  d (0,42)", -4.5, 27, ACC)
        self.play(FadeIn(r5), run_time=0.5)
        self.wait(4.0)

        # ----- công thức -----
        Bt.mark("formula")
        self.play(ReplacementTransform(cap, cap := caption("Công thức: cos(x, y) = xᵀy / (‖x‖·‖y‖)")),
                  FadeOut(r4), FadeOut(r5), run_time=0.6)
        f_1 = readout("cos(a, c) = (0 + 2 + 0) / (√5 · √2) = 2/√10 ≈ 0,63", -3.8, 28, ROSE)
        f_2 = readout("nhân một vectơ với số dương không đổi cosin:  cos(a, 2a) = 1", -4.5, 26, MINT)
        self.play(FadeIn(f_1), run_time=0.6)
        self.wait(3.5)
        self.play(FadeIn(f_2), run_time=0.6)
        self.wait(4.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("cos(x, y) = xᵀy / (‖x‖·‖y‖) ∈ [−1; 1]", font=FONT, font_size=30, color=TXT)
        f2 = Text("1: cùng hướng,   0: vuông góc,   −1: ngược hướng", font=FONT, font_size=28, color=MINT)
        f3 = Text("không phụ thuộc độ dài: hợp để so sánh văn bản, embedding", font=FONT, font_size=26, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -4.3, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(f_1), FadeOut(f_2), FadeIn(box),
                  run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: x = (1; 1; 0), y = (0; 1; 1).\ncos(x, y) bằng bao nhiêu? Còn cos(x, 3x)?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -4.3, 0])
        self.play(FadeOut(box), FadeOut(card), ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
