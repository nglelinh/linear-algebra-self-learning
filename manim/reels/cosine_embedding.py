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
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        names4 = ["a", "b", "c", "d"]
        Xd = np.array([DOCS[k] for k in names4])
        K = Xd @ Xd.T
        Xh = Xd / np.linalg.norm(Xd, axis=1, keepdims=True)
        Cm = Xh @ Xh.T

        def mixc(c1, c2, a):
            a = float(np.clip(a, 0, 1))
            h1 = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
            h2 = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
            return "#" + "".join(f"{int(round(u + (v - u) * a)):02x}" for u, v in zip(h1, h2))

        def mtable(vals, fmt, cw=0.95, ch=0.6, center=(0, 0), heat=None, hmax=1.0, rowlabs=None, collabs=None, size=26):
            rowlabs = rowlabs or names4
            collabs = collabs or rowlabs
            nr, nc = vals.shape
            g = VGroup()
            cells, boxes = [], []
            ox = center[0] - nc * cw / 2
            oy = center[1] + nr * ch / 2
            for i in range(nr):
                rc, rb = [], []
                for j in range(nc):
                    x = ox + (j + 0.5) * cw
                    y = oy - (i + 0.5) * ch
                    col = "#0d1733" if heat is None else mixc("#0d1733", heat, min(abs(vals[i, j]) / hmax, 1))
                    b = Rectangle(width=cw, height=ch, stroke_color=SOFT, stroke_width=1.2, stroke_opacity=0.5,
                                  fill_color=col, fill_opacity=0.95).move_to([x, y, 0])
                    t = Text(fmt(vals[i, j]), font=FONT, font_size=size, color=TXT).move_to([x, y, 0])
                    g.add(b, t)
                    rc.append(t)
                    rb.append(b)
                cells.append(rc)
                boxes.append(rb)
            for i, nm in enumerate(rowlabs):
                g.add(Text(nm, font=FONT, font_size=size, color=COL.get(nm, TXT)).move_to([ox - 0.45, oy - (i + 0.5) * ch, 0]))
            for j, nm in enumerate(collabs):
                g.add(Text(nm, font=FONT, font_size=size - 4 if len(nm) > 2 else size, color=COL.get(nm, TXT)).move_to(
                    [ox + (j + 0.5) * cw, oy + 0.42, 0]))
            return g, cells, boxes

        def is_cell(m, cells):
            return any(m is c for row in cells for c in row)

        # ----- ma trận Gram -----
        Bt.mark("gram")
        old3d = VGroup(ax, sph, arc_ac, arc_ad, *dyn.values(), *labs.values())
        Xt, Xc, Xb = mtable(Xd, lambda v: nf(v, 0), cw=1.75, ch=0.62, center=(-0.9, 3.3),
                            collabs=['vectơ', 'ma trận', 'xác suất'], size=24)
        labX = Text("X (4 × 3)", font=SERIF, font_size=32, color=ACC).move_to([3.2, 3.3, 0])
        self.play(ReplacementTransform(cap, cap := caption("Ma trận dữ liệu X: mỗi hàng là một văn bản")),
                  FadeOut(box), FadeOut(card), FadeOut(old3d), run_time=0.8)
        self.play(FadeIn(Xt), FadeIn(labX), run_time=1.0)
        r_g1 = readout("hàng thứ i của X là vectơ đặc trưng của văn bản i", -2.6, 26, TXT)
        self.play(FadeIn(r_g1), run_time=0.5)
        self.wait(3.0)

        Kt, Kc, Kb = mtable(K, lambda v: nf(v, 0), cw=0.95, ch=0.62, center=(1.35, -0.6), heat=ACC, hmax=20, size=26)
        labK = Text("K = XXᵀ", font=SERIF, font_size=34, color=ACC).move_to([-2.7, -0.4, 0])
        labK2 = Text("(4 × 4)", font=SERIF, font_size=28, color=ACC).move_to([-2.7, -1.0, 0])
        self.play(ReplacementTransform(cap, cap := caption("Ma trận Gram K = XXᵀ:  Kᵢⱼ = xᵢᵀxⱼ")),
                  FadeOut(r_g1), FadeIn(labK), FadeIn(labK2), run_time=0.8)
        kframe = VGroup(*[m for m in Kt if not is_cell(m, Kc)])
        self.play(FadeIn(kframe), run_time=0.6)

        def row_hl(i, color):
            return SurroundingRectangle(VGroup(*Xb[i]), buff=0.03, color=color, stroke_width=3)
        order = [(0, 0), (1, 1), (2, 2), (3, 3), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        pairs_txt = {(0, 0): "K₁₁ = aᵀa = 1 + 4 + 0 = 5 = ‖a‖²",
                     (0, 2): "K₁₃ = aᵀc = 0 + 2 + 0 = 2",
                     (0, 3): "K₁₄ = aᵀd = 3 + 0 + 0 = 3",
                     (2, 3): "K₃₄ = cᵀd = 0 + 0 + 1 = 1"}
        cur_hl, calc = None, None
        for (i, j) in order:
            grp = [Kc[i][j]] if i == j else [Kc[i][j], Kc[j][i]]
            new_hl = VGroup(row_hl(i, ACC)) if i == j else VGroup(row_hl(i, ACC), row_hl(j, MINT))
            anims = [FadeIn(m) for m in grp] + [FadeIn(new_hl)]
            if cur_hl is not None:
                anims.append(FadeOut(cur_hl))
            cur_hl = new_hl
            key = (i, j)
            if key in pairs_txt:
                nc_ = readout(pairs_txt[key], -4.2, 27, TXT)
                if calc is not None:
                    anims.append(FadeOut(calc))
                calc = nc_
                anims.append(FadeIn(nc_))
            self.play(*anims, run_time=0.9 if key in pairs_txt else 0.45)
            if key in pairs_txt:
                self.wait(2.2)
        self.play(FadeOut(cur_hl), run_time=0.4)
        r_g2 = readout("K đối xứng;  đường chéo Kᵢᵢ = ‖xᵢ‖²:  5, 20, 2, 10", -5.0, 25, MINT)
        self.play(FadeIn(r_g2), run_time=0.5)
        self.wait(3.5)

        # khoảng cách từ Gram
        self.play(ReplacementTransform(cap, cap := caption("Khoảng cách Euclid đọc được từ K")), run_time=0.6)
        r_g3 = readout("‖xᵢ − xⱼ‖² = Kᵢᵢ − 2Kᵢⱼ + Kⱼⱼ", -4.2, 28, ACC)
        hi_cd = VGroup(*[Kb[i][j].copy().set_stroke(ROSE, 4, 1).set_fill(opacity=0)
                         for i, j in [(2, 3), (3, 2), (2, 2), (3, 3)]])
        gone = [m for m in [calc, r_g2] if m is not None]
        self.play(*[FadeOut(m) for m in gone], FadeIn(r_g3), FadeIn(hi_cd), run_time=0.6)
        r_g4 = readout("‖c − d‖² = 2 − 2·1 + 10 = 10   ⇒   ‖c − d‖ = √10 ≈ 3,16", -5.0, 26, TXT)
        self.play(FadeIn(r_g4), run_time=0.5)
        self.wait(4.0)

        # ----- ma trận cosin -----
        Bt.mark("cosmat")
        Ct, Cc, Cb = mtable(Cm, lambda v: nf(v, 0) if abs(v - round(v)) < 1e-9 else nf(v, 3), cw=0.95, ch=0.62,
                            center=(1.35, -0.6), heat=MINT, hmax=1.0, size=24)
        labC = Text("X̂X̂ᵀ", font=SERIF, font_size=34, color=MINT).move_to([-2.7, -0.4, 0])
        labC2 = Text("(cosin)", font=FONT, font_size=26, color=MINT).move_to([-2.7, -1.0, 0])
        cframe = VGroup(*[m for m in Ct if not is_cell(m, Cc)])
        self.play(ReplacementTransform(cap, cap := caption("Chuẩn hoá từng hàng của X:  X̂X̂ᵀ là ma trận độ tương tự cosin")),
                  FadeOut(r_g3), FadeOut(r_g4), FadeOut(hi_cd), FadeOut(Kt), FadeOut(labK), FadeOut(labK2),
                  FadeIn(cframe), FadeIn(labC), FadeIn(labC2), run_time=0.9)
        for i in range(4):
            self.play(LaggedStart(*[FadeIn(Cc[i][j]) for j in range(4)], lag_ratio=0.25), run_time=0.9)
        r_c1 = readout("hàng a của ma trận cosin:  1;  1;  0,632;  0,424", -4.2, 27, TXT)
        self.play(FadeIn(r_c1), run_time=0.5)
        self.wait(3.0)
        r_c2 = readout("xếp hạng độ giống a:  b (1) → c (0,63) → d (0,42)", -5.0, 26, ACC)
        self.play(FadeIn(r_c2), run_time=0.5)
        self.wait(3.5)

        # ----- tìm kiếm bằng truy vấn -----
        Bt.mark("search")
        qv = np.array([1.0, 1.0, 0.0])
        euc = [float(np.linalg.norm(Xd[i] - qv)) for i in range(4)]
        csv = [float(qv @ Xd[i] / np.linalg.norm(qv) / np.linalg.norm(Xd[i])) for i in range(4)]
        self.play(ReplacementTransform(cap, cap := caption("Tìm kiếm: truy vấn q = (1; 1; 0), xếp hạng 4 văn bản")),
                  FadeOut(Ct), FadeOut(labC), FadeOut(labC2), FadeOut(Xt), FadeOut(labX), FadeOut(r_c1), FadeOut(r_c2),
                  run_time=0.8)

        def bars(vals, title_, x0, col):
            g = VGroup()
            g.add(Text(title_, font=FONT, font_size=27, color=col).move_to([x0 + 1.3, 4.7, 0]))
            mx = max(vals)
            for i, nm in enumerate(names4):
                y = 3.6 - i * 1.1
                g.add(Text(nm, font=FONT, font_size=28, color=COL[nm]).move_to([x0 - 0.35, y, 0]))
                w = 2.5 * vals[i] / mx
                r = Rectangle(width=w, height=0.55, stroke_width=0, fill_color=COL[nm], fill_opacity=0.8)
                r.move_to([x0 + w / 2, y, 0])
                g.add(r)
                g.add(Text(nf(vals[i], 2), font=FONT, font_size=24, color=TXT).move_to([x0 + w + 0.45, y, 0]))
            return g
        gE = bars(euc, "khoảng cách ‖q − x‖", -3.9, ROSE)
        gC = bars(csv, "cosin cos(q, x)", 0.7, MINT)
        self.play(LaggedStart(FadeIn(gE), FadeIn(gC), lag_ratio=0.4), run_time=2.0)
        r_s1 = readout("theo khoảng cách:  a (1,00) → c (1,41) → d (2,45) → b (3,16)", -1.9, 25, ROSE)
        self.play(FadeIn(r_s1), run_time=0.5)
        self.wait(3.0)
        r_s2 = readout("theo cosin:  a và b (0,95) → d (0,67) → c (0,50)", -2.7, 25, MINT)
        self.play(FadeIn(r_s2), run_time=0.5)
        self.wait(3.0)
        r_s3 = readout("b = 2a cùng nội dung với a nhưng khoảng cách xếp b cuối;\ncosin xếp b ngang a", -3.8, 24, TXT)
        self.play(FadeIn(r_s3), run_time=0.5)
        self.wait(4.0)
        r_s4 = readout("tìm kiếm bằng embedding: so hướng của vectơ, không so độ dài", -5.2, 25, ACC)
        self.play(FadeIn(r_s4), run_time=0.5)
        self.wait(3.5)

        # ----- quét góc -----
        Bt.mark("sweep")
        self.play(ReplacementTransform(cap, cap := caption("Quét góc: một vectơ quay quanh vectơ cố định")),
                  FadeOut(gE), FadeOut(gC), FadeOut(r_s1), FadeOut(r_s2), FadeOut(r_s3), FadeOut(r_s4), run_time=0.8)
        OC = np.array([0.0, 2.6, 0.0])
        RR = 2.2
        circ = Circle(radius=RR, color=SOFT, stroke_width=1.5, stroke_opacity=0.35).move_to(OC)
        th = ValueTracker(0.0)
        fixed = arrow(OC, OC + RR * RIGHT, ACC, 6, 0.2)
        fixed_l = Text("u", font=SERIF, font_size=30, color=ACC).move_to(OC + (RR + 0.35) * RIGHT + DOWN * 0.55)

        def vdir():
            a = th.get_value()
            return np.array([np.cos(a), np.sin(a), 0.0])
        mov = always_redraw(lambda: arrow(OC, OC + RR * vdir(), MINT, 6, 0.2))
        mov_l = always_redraw(lambda: Text("v", font=SERIF, font_size=30, color=MINT).move_to(OC + (RR + 0.4) * vdir() + UP * 0.25))
        arc = always_redraw(lambda: Arc(radius=0.8, start_angle=0, angle=th.get_value(), arc_center=OC,
                                        color=ROSE, stroke_width=4) if th.get_value() > 0.03 else VGroup())
        GX0, GX1, GY, gh = -3.6, 3.6, -3.9, 1.5

        def gp(a, c):
            return np.array([GX0 + (GX1 - GX0) * a / PI, GY + gh * c, 0.0])
        gax = VGroup(Line(gp(0, 0), gp(PI, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                     Line(gp(0, -1.15), gp(0, 1.15), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
        for a, lab in [(0, "0°"), (PI / 2, "90°"), (PI, "180°")]:
            gax.add(Text(lab, font=FONT, font_size=20, color=SOFT).move_to(gp(a, 0) + DOWN * 0.32))
        for c, lab in [(1, "1"), (-1, "−1")]:
            gax.add(Text(lab, font=FONT, font_size=20, color=SOFT).move_to(gp(0, c) + LEFT * 0.32))
        curve = VMobject(color=ROSE, stroke_width=4)
        curve.set_points_as_corners([gp(a, np.cos(a)) for a in np.linspace(0, PI, 90)])
        gdot = always_redraw(lambda: glow_dot(gp(th.get_value(), np.cos(th.get_value())), ROSE, 0.04, 0.16))
        self.play(Create(circ), FadeIn(fixed), FadeIn(fixed_l), run_time=1.0)
        self.add(mov, mov_l, arc)
        self.play(FadeIn(gax), run_time=0.6)
        live = live_text(lambda: f"θ = {int(round(np.degrees(th.get_value())))}°      cos θ = {nf(np.cos(th.get_value()), 2)}",
                         -1.0, 30, TXT)
        self.play(FadeIn(live), run_time=0.4)
        self.add(gdot)
        self.play(Create(curve), th.animate.set_value(PI / 2), run_time=5.0, rate_func=linear)
        m90 = readout("θ = 90°: cos = 0, hai vectơ vuông góc", -6.3, 25, TXT)
        self.play(FadeIn(m90), run_time=0.4)
        self.wait(2.5)
        self.play(th.animate.set_value(PI), run_time=5.0, rate_func=linear)
        m180 = readout("θ = 180°: cos = −1, ngược hướng", -6.3, 25, ROSE)
        self.play(FadeOut(m90), FadeIn(m180), run_time=0.4)
        self.wait(2.5)
        self.play(th.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.play(FadeOut(m180), run_time=0.3)
        r_w = readout("cos giảm từ 1 xuống −1 khi góc tăng từ 0° đến 180°", -6.3, 25, ACC)
        self.play(FadeIn(r_w), run_time=0.4)
        self.wait(3.0)
        for m in (mov, mov_l, arc, gdot):
            m.clear_updaters()
        self.play(FadeOut(VGroup(circ, fixed, fixed_l, mov, mov_l, arc, gax, curve, gdot, live, r_w)), run_time=0.6)

        # ----- so sánh các đặc trưng: XᵀX -----
        Bt.mark("features")
        words = ["vectơ", "ma trận", "xác suất"]
        F = Xd.T
        G = F @ F.T
        nw = np.linalg.norm(F, axis=1)
        CG = G / np.outer(nw, nw)
        self.play(ReplacementTransform(cap, cap := caption("Đổi chiều nhìn: XᵀX so sánh các đặc trưng (các từ)")),
                  run_time=0.6)
        Ft, Fc, Fb = mtable(F, lambda v: nf(v, 0), cw=0.95, ch=0.7, center=(-1.4, 3.2), rowlabs=words, collabs=names4,
                            size=26)
        labF = Text("Xᵀ (3 × 4)", font=SERIF, font_size=32, color=SOFT).move_to([2.9, 3.2, 0])
        self.play(FadeIn(Ft), FadeIn(labF), run_time=1.0)
        r_f0 = readout("mỗi hàng của Xᵀ là một từ, đếm trên bốn văn bản a, b, c, d", -1.0, 25, TXT)
        self.play(FadeIn(r_f0), run_time=0.5)
        self.wait(3.0)
        Gt, Gc, Gb = mtable(G, lambda v: nf(v, 0), cw=1.35, ch=0.7, center=(1.2, -2.9), rowlabs=words, collabs=words,
                            heat=SOFT, hmax=21, size=26)
        labG = Text("XᵀX (3 × 3)", font=SERIF, font_size=32, color=SOFT).move_to([-2.9, -2.9, 0])
        self.play(FadeOut(r_f0), FadeIn(labG), run_time=0.5)
        gframe = VGroup(*[m for m in Gt if not is_cell(m, Gc)])
        self.play(FadeIn(gframe), run_time=0.6)
        hl = None
        notes = {(0, 0): "vectơ · vectơ = 1 + 4 + 0 + 9 = 14",
                 (0, 1): "vectơ · ma trận = 2 + 8 + 0 + 0 = 10",
                 (1, 2): "ma trận · xác suất = 0 + 0 + 1 + 0 = 1"}
        cur = None
        for (i, j) in [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]:
            grp = [Gc[i][j]] if i == j else [Gc[i][j], Gc[j][i]]
            hi = VGroup(*[SurroundingRectangle(VGroup(*Fb[k]), buff=0.03, color=c, stroke_width=3)
                          for k, c in ([(i, ACC)] if i == j else [(i, ACC), (j, MINT)])])
            anims = [FadeIn(m) for m in grp] + [FadeIn(hi)]
            if hl is not None:
                anims.append(FadeOut(hl))
            hl = hi
            if (i, j) in notes:
                n_ = readout(notes[(i, j)], -5.6, 26, TXT)
                if cur is not None:
                    anims.append(FadeOut(cur))
                cur = n_
                anims.append(FadeIn(n_))
            self.play(*anims, run_time=0.9 if (i, j) in notes else 0.45)
            if (i, j) in notes:
                self.wait(2.4)
        self.play(FadeOut(hl), run_time=0.4)
        r_f1 = readout("XᵀX đo độ “đi cùng nhau” của các từ trên các văn bản", -6.4, 25, SOFT)
        self.play(FadeIn(r_f1), run_time=0.5)
        self.wait(3.0)

        # cosin giữa các từ
        Bt.mark("wordcos")
        CGt, CGc, CGb = mtable(CG, lambda v: nf(v, 0) if abs(v - round(v)) < 1e-9 else nf(v, 3), cw=1.35, ch=0.7,
                               center=(1.2, -2.9), rowlabs=words, collabs=words, heat=MINT, hmax=1.0, size=26)
        cgframe = VGroup(*[m for m in CGt if not is_cell(m, CGc)])
        gone = [m for m in [cur, r_f1] if m is not None]
        self.play(ReplacementTransform(cap, cap := caption("Chuẩn hoá: cosin giữa các từ")),
                  *[FadeOut(m) for m in gone], FadeOut(Gt), FadeIn(cgframe), run_time=0.8)
        for i in range(3):
            self.play(LaggedStart(*[FadeIn(CGc[i][j]) for j in range(3)], lag_ratio=0.25), run_time=0.8)
        r_w1 = readout("cos(vectơ, ma trận) ≈ 0,583;  cos(vectơ, xác suất) ≈ 0,567", -5.6, 25, TXT)
        r_w2 = readout("cos(ma trận, xác suất) ≈ 0,154: hai từ này ít đi cùng nhau", -6.4, 25, MINT)
        self.play(FadeIn(r_w1), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_w2), run_time=0.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(Ft, labF, CGt, labG, r_w1, r_w2)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: x = (1; 1; 0), y = (0; 1; 1).\ncos(x, y) bằng bao nhiêu? Còn cos(x, 3x)?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -4.3, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
