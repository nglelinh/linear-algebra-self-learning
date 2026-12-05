"""Reel homogeneous-lift (Chương 12, bài 12-01): tịnh tiến trở thành tuyến tính khi thêm một chiều.
Điểm (x, y) ↔ toạ độ thuần nhất (x, y, 1): đặt mặt phẳng ảnh tại W = 1 trong R³.
T(t) = [1 0 tx; 0 1 ty; 0 0 1] là phép trượt tuyến tính của R³, trượt mặt phẳng W = 1 đi t.
Quay quanh c = (2; 1): T(c) R(90°) T(−c) = [0 −1 3; 1 0 −1; 0 0 1].
Thứ tự: T(3; 0) R(90°) (1; 0) = (3; 1);  R(90°) T(3; 0) (1; 0) = (0; 4).
Cảnh 3D vẽ bằng phép chiếu trực giao tự tính (như column-space-3d).
Render: manim -qh --fps 30 --disable_caching homogeneous_lift.py HomogeneousLift"""
from la_theme import *

U = 1.1
EL = np.radians(20)
C0 = np.array([0.0, 1.3, 0.0])
VIEW = {"az": np.radians(-50)}


def proj(v):
    x, y, w = np.asarray(v, float)
    th = VIEW["az"]
    x1 = np.cos(th) * x - np.sin(th) * y
    y1 = np.sin(th) * x + np.cos(th) * y
    return C0 + U * np.array([x1, w * np.cos(EL) + y1 * np.sin(EL), 0.0])


def nf(x, d=1):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def T3(tx, ty):
    return np.array([[1.0, 0.0, tx], [0.0, 1.0, ty], [0.0, 0.0, 1.0]])


def R3z(a):
    return np.array([[np.cos(a), -np.sin(a), 0.0], [np.sin(a), np.cos(a), 0.0], [0.0, 0.0, 1.0]])


c = np.array([2.0, 1.0])
M = T3(*c) @ R3z(PI / 2) @ T3(*(-c))
assert np.allclose(M, [[0, -1, 3], [1, 0, -1], [0, 0, 1]])
assert np.allclose(M @ [2, 1, 1], [2, 1, 1]) and np.allclose(M @ [3, 1, 1], [2, 2, 1])
p = np.array([1.0, 0.0, 1.0])
assert np.allclose(T3(3, 0) @ R3z(PI / 2) @ p, [3, 1, 1]) and np.allclose(R3z(PI / 2) @ T3(3, 0) @ p, [0, 4, 1])


def M_interp(v):
    """v: 0 -> M = T(c) R T(-c); 1 -> I. Hoàn tác ba bước theo thứ tự ngược."""
    Mc = T3(*c) @ R3z(PI / 2) @ T3(*(-c))
    if v <= 1 / 3:
        a = 3 * v
        return T3(-c[0] * a, -c[1] * a) @ Mc          # bỏ T(c)
    if v <= 2 / 3:
        a = 3 * v - 1
        return R3z(-PI / 2 * a) @ T3(*(-c)) @ Mc      # bỏ R
    a = 3 * v - 2
    return T3(c[0] * a, c[1] * a) @ R3z(-PI / 2) @ T3(*(-c)) @ Mc


class HomogeneousLift(Scene):
    def construct(self):
        Bt = Beats(self, "homogeneous-lift")
        self.add(background())
        ttl = title("Tịnh tiến thành tuyến tính khi thêm một chiều", 42)

        # ----- hook: 2D translation -----
        Bt.mark("hook")
        cap = caption("Dời hình sang phải 3: gốc bị dời đi. Phép này không thể là nhân ma trận 2×2")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        PL = Plane2D(C=(0, 1.6, 0), U=0.62, R=6.0)
        P2 = PL.P
        g2 = VGroup()
        for k in range(-4, 6):
            g2.add(Line(P2(k, -3), P2(k, 3), color=SOFT, stroke_width=1.2, stroke_opacity=0.25))
        for k in range(-3, 4):
            g2.add(Line(P2(-4, k), P2(5, k), color=SOFT, stroke_width=1.2, stroke_opacity=0.25))
        sq = Polygon(*[P2(*q) for q in [(0, 0), (1, 0), (1, 1), (0, 1)]], color=ACC, stroke_width=4,
                     fill_color=ACC, fill_opacity=0.25)
        o = glow_dot(P2(0, 0), ROSE)
        ol = Text("gốc", font=FONT, font_size=22, color=ROSE).next_to(P2(0, 0), DL, 0.08)
        self.play(FadeIn(g2), FadeIn(sq), FadeIn(o), FadeIn(ol), run_time=1.2)
        t = ValueTracker(0.0)
        sq0 = sq.copy()
        o0 = o.get_center().copy()
        ol0 = ol.get_center().copy()
        d3 = P2(3, 0) - P2(0, 0)
        drv = Dot().set_opacity(0)

        def mv(m):
            a = t.get_value()
            sq.become(sq0.copy().shift(a * d3))
            o.move_to(o0 + a * d3)
            ol.move_to(ol0 + a * d3)
        drv.add_updater(mv)
        self.add(drv)
        self.play(t.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        drv.clear_updaters()
        r0 = readout("mọi ánh xạ tuyến tính giữ nguyên gốc; tịnh tiến thì không", -3.2, 26, ROSE)
        self.play(FadeIn(r0), run_time=0.6)
        self.wait(4.0)

        # ----- lift -----
        Bt.mark("lift")
        self.play(ReplacementTransform(cap, cap := caption("Thêm chiều W: đặt mặt phẳng ảnh ở W = 1")),
                  FadeOut(r0), FadeOut(o), FadeOut(ol), run_time=0.8)
        # chuyển sang 3D: (x, y) -> (x, y, 1)
        lift = ValueTracker(0.0)

        def P3(x, y, w):
            # nội suy giữa hình 2D phẳng (nhìn từ trên) và hình 3D
            a = lift.get_value()
            flat = P2(x, y)
            return flat + a * (proj((x, y, w)) - flat)
        # plane W=1 grid in 3D
        def plane_grid():
            g = VGroup()
            a = lift.get_value()
            for k in range(-3, 6):
                g.add(Line(P3(k, -3, 1), P3(k, 3, 1), color=SOFT, stroke_width=1.2, stroke_opacity=0.3))
            for k in range(-3, 4):
                g.add(Line(P3(-3, k, 1), P3(5, k, 1), color=SOFT, stroke_width=1.2, stroke_opacity=0.3))
            return g
        pg = always_redraw(plane_grid)
        self.remove(g2)
        self.add(pg)
        sq3 = always_redraw(lambda: Polygon(*[P3(*q, 1) for q in [(3, 0), (4, 0), (4, 1), (3, 1)]],
                                            color=ACC, stroke_width=4, fill_color=ACC, fill_opacity=0.25))
        self.remove(sq)
        self.add(sq3)
        self.play(lift.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
        wax = arrow(proj((0, 0, 0)), proj((0, 0, 1.8)), TXT, 3, 0.15)
        wl = Text("W", font=FONT, font_size=24, color=TXT).next_to(proj((0, 0, 1.8)), UP, 0.08)
        org = glow_dot(proj((0, 0, 0)), ROSE)
        orl = Text("gốc R³", font=FONT, font_size=22, color=ROSE).next_to(proj((0, 0, 0)), DL, 0.08)
        wlab = Text("mặt phẳng W = 1", font=FONT, font_size=22, color=SOFT).move_to(proj((-2.2, 2.6, 1)))
        self.play(Create(wax), FadeIn(wl), FadeIn(org), FadeIn(orl), FadeIn(wlab), run_time=1.2)
        r1 = readout("điểm (x; y) ↔ (x; y; 1)", -3.2, 28, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(4.0)

        # ----- shear -----
        Bt.mark("shear")
        self.play(ReplacementTransform(cap, cap := caption("Trượt R³: mỗi độ cao W bị dời một đoạn tỉ lệ với W")),
                  run_time=0.6)
        s = ValueTracker(0.0)   # shear amount along x per unit W, ends at 3? square is at x 3..4 already shifted visually. We'll shear from current? 
        # Restart: show unshifted square and shear it. Move square back first.
        self.play(FadeOut(sq3), run_time=0.4)
        sh = ValueTracker(0.0)

        def S():
            return np.array([[1.0, 0.0, 3.0 * sh.get_value()], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])

        def sheared_square():
            pts = [S() @ np.array([x, y, 1.0]) for x, y in [(0, 0), (1, 0), (1, 1), (0, 1)]]
            return Polygon(*[proj(q) for q in pts], color=ACC, stroke_width=4, fill_color=ACC, fill_opacity=0.25)
        ssq = always_redraw(sheared_square)

        def verticals():
            g = VGroup()
            for x, y in [(0, 0), (1, 0), (1, 1), (0, 1)]:
                a = proj(S() @ np.array([x, y, 0.0]))
                b = proj(S() @ np.array([x, y, 1.6]))
                g.add(Line(a, b, color=MINT, stroke_width=2, stroke_opacity=0.6))
            return g
        vl = always_redraw(verticals)
        self.play(FadeIn(ssq), FadeIn(vl), run_time=0.8)
        r2 = readout("T(3; 0) = [1 0 3; 0 1 0; 0 0 1]:  (x; y; 1) ↦ (x + 3; y; 1)", -3.9, 26, MINT)
        self.play(FadeOut(r1), FadeIn(r2), run_time=0.5)
        self.play(sh.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(4.0)

        # ----- rotation about point -----
        Bt.mark("about")
        self.play(ReplacementTransform(cap, cap := caption("Quay 90° quanh điểm c = (2; 1): dời c về gốc, quay, dời lại")),
                  FadeOut(vl), FadeOut(r2), run_time=0.6)
        A3 = {"m": S()}

        def pplane(q):
            return proj(A3["m"] @ np.array([q[0], q[1], 1.0]))

        def grid_on_plane():
            g = VGroup()
            for k in range(-3, 6):
                g.add(Line(pplane((k, -3)), pplane((k, 3)), color=SOFT, stroke_width=1.2, stroke_opacity=0.3))
            for k in range(-3, 4):
                g.add(Line(pplane((-3, k)), pplane((5, k)), color=SOFT, stroke_width=1.2, stroke_opacity=0.3))
            return g
        gp = always_redraw(grid_on_plane)
        flag = always_redraw(lambda: Polygon(*[pplane(q) for q in [(3, 1), (4, 1), (3, 2)]],
                                             color=ACC, stroke_width=4, fill_color=ACC, fill_opacity=0.3))
        cdot = always_redraw(lambda: glow_dot(pplane((2, 1)), ROSE))
        clab = always_redraw(lambda: Text("c", font=FONT, font_size=26, color=ROSE).next_to(pplane((2, 1)), DR, 0.06))
        pg.clear_updaters()
        ssq.clear_updaters()
        # quay ngược phép trượt về trạng thái ban đầu
        bk = ValueTracker(1.0)
        dbk = Dot().set_opacity(0)
        dbk.add_updater(lambda m: A3.__setitem__("m", T3(3.0 * bk.get_value(), 0.0)))
        self.add(dbk)
        self.play(bk.animate.set_value(0.0), FadeOut(pg), FadeOut(ssq), run_time=1.5)
        dbk.clear_updaters()
        A3["m"] = np.eye(3)
        self.add(gp)
        self.play(FadeIn(flag), FadeIn(cdot), FadeIn(clab), run_time=0.8)
        steps = [("dời c về gốc:  T(−c)", "T", (-2.0, -1.0), -3.9),
                 ("quay 90° quanh gốc:  R(90°)", "R", PI / 2, -4.5),
                 ("dời lại:  T(c)", "T", (2.0, 1.0), -5.1)]
        cur = np.eye(3)   # phép trượt đã được quay ngược về I ở trên
        STEP_READOUTS = []
        for txt, kind, par, y in steps:
            start = cur.copy()
            a = ValueTracker(0.0)

            def setm(m, start=start, kind=kind, par=par, a=a):
                v = a.get_value()
                L = T3(par[0] * v, par[1] * v) if kind == "T" else R3z(par * v)
                A3["m"] = L @ start
            d = Dot().set_opacity(0)
            d.add_updater(setm)
            self.add(d)
            rr = readout(txt, y, 24, TXT)
            self.play(a.animate.set_value(1.0), FadeIn(rr), run_time=3.0, rate_func=smooth)
            d.clear_updaters()
            cur = (T3(*par) if kind == "T" else R3z(par)) @ start
            A3["m"] = cur
            STEP_READOUTS.append(rr)
        assert np.allclose(cur, M)
        self.wait(3.0)

        # ----- order -----
        Bt.mark("order")
        self.play(ReplacementTransform(cap, cap := caption("Thứ tự quan trọng: quay rồi dời ≠ dời rồi quay")),
                  *[FadeOut(m) for m in STEP_READOUTS], FadeOut(flag), FadeOut(cdot), FadeOut(clab), run_time=0.6)
        # quay ngược về trạng thái ban đầu
        bk2 = ValueTracker(0.0)
        dbk2 = Dot().set_opacity(0)
        dbk2.add_updater(lambda m: A3.__setitem__("m", M_interp(bk2.get_value())))
        self.add(dbk2)
        self.play(bk2.animate.set_value(1.0), FadeOut(wax), FadeOut(wl), FadeOut(org), FadeOut(orl), FadeOut(wlab),
                  run_time=1.5, rate_func=smooth)
        dbk2.clear_updaters()
        A3["m"] = np.eye(3)
        gp.clear_updaters()
        self.play(FadeOut(gp), run_time=0.4)

        # hai khung: trái "quay rồi dời" (TR), phải "dời rồi quay" (RT)
        def make_panel(dx, name, color):
            PL = Plane2D(C=(dx, 2.2, 0), U=0.5, R=5)
            g = VGroup()
            for k in range(-4, 5):
                g.add(Line(PL.P(k, -4), PL.P(k, 4), color=SOFT, stroke_width=1, stroke_opacity=0.18))
                g.add(Line(PL.P(-4, k), PL.P(4, k), color=SOFT, stroke_width=1, stroke_opacity=0.18))
            g.add(Line(PL.P(-4.2, 0), PL.P(4.2, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                  Line(PL.P(0, -4.2), PL.P(0, 4.2), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
            hd = Text(name, font=FONT, font_size=26, color=color).move_to([dx, 4.75, 0])
            return PL, g, hd

        PLA, gA, hA = make_panel(-2.3, "quay, rồi dời", MINT)
        PLB, gB, hB = make_panel(2.3, "dời, rồi quay", ROSE)

        def flag_pts(M):
            return [M @ np.array([x, y, 1.0]) for x, y in [(1, 0), (2, 0), (1, 1)]]

        def flag_of(PL, M, color):
            return Polygon(*[PL.P(*q[:2]) for q in flag_pts(M)], color=color, stroke_width=3,
                           fill_color=color, fill_opacity=0.3)
        stA, stB = {"m": np.eye(3)}, {"m": np.eye(3)}
        fA = always_redraw(lambda: flag_of(PLA, stA["m"], MINT))
        fB = always_redraw(lambda: flag_of(PLB, stB["m"], ROSE))
        gA0 = flag_of(PLA, np.eye(3), SOFT).set_stroke(opacity=0.5).set_fill(opacity=0.08)
        gB0 = flag_of(PLB, np.eye(3), SOFT).set_stroke(opacity=0.5).set_fill(opacity=0.08)
        self.play(FadeIn(gA), FadeIn(gB), FadeIn(hA), FadeIn(hB), FadeIn(gA0), FadeIn(gB0), run_time=1.0)
        self.add(fA, fB)
        ROT = R3z(PI / 2)
        TR = T3(3, 0)

        def run(states_left, ops, t):
            a = ValueTracker(0.0)
            d = Dot().set_opacity(0)

            def up(m):
                v = a.get_value()
                for st, op in zip(states_left, ops):
                    st["m"] = op(v) @ st["base"]
            d.add_updater(up)
            self.add(d)
            self.play(a.animate.set_value(1.0), run_time=t, rate_func=smooth)
            d.clear_updaters()
            for st, op in zip(states_left, ops):
                st["m"] = op(1.0) @ st["base"]
                st["base"] = st["m"].copy()
        for st in (stA, stB):
            st["base"] = np.eye(3)
        # bước 1: trái quay, phải dời
        run([stA, stB], [lambda v: R3z(PI / 2 * v), lambda v: T3(3 * v, 0)], 2.5)
        lA1 = Text("R:  (1; 0) → (0; 1)", font=FONT, font_size=24, color=MINT).move_to([-2.3, -0.45, 0])
        lB1 = Text("T:  (1; 0) → (4; 0)", font=FONT, font_size=24, color=ROSE).move_to([2.3, -0.45, 0])
        self.play(FadeIn(lA1), FadeIn(lB1), run_time=0.5)
        self.wait(1.5)
        # bước 2: trái dời, phải quay
        run([stA, stB], [lambda v: T3(3 * v, 0), lambda v: R3z(PI / 2 * v)], 2.5)
        lA2 = Text("T:  (0; 1) → (3; 1)", font=FONT, font_size=24, color=MINT).move_to([-2.3, -1.05, 0])
        lB2 = Text("R:  (4; 0) → (0; 4)", font=FONT, font_size=24, color=ROSE).move_to([2.3, -1.05, 0])
        self.play(FadeIn(lA2), FadeIn(lB2), run_time=0.5)
        assert np.allclose(stA["m"] @ [1, 0, 1], [3, 1, 1]) and np.allclose(stB["m"] @ [1, 0, 1], [0, 4, 1])
        ro = readout("T R ≠ R T:  nhân ma trận không giao hoán", -2.3, 30, TXT)
        ro2 = readout("phép làm trước đứng bên phải trong tích", -3.0, 27, SOFT)
        self.play(FadeIn(ro), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(ro2), run_time=0.5)
        self.wait(3.0)
        fA.clear_updaters()
        fB.clear_updaters()
        ORDER_OBJS = VGroup(gA, gB, hA, hB, gA0, gB0, fA, fB, lA1, lB1, lA2, lB2, ro, ro2)

        # ----- summary -----
        Bt.mark("formulas")
        f1 = Text("toạ độ thuần nhất: (x; y) ↔ (x; y; 1)", font=FONT, font_size=30, color=TXT)
        f2 = Text("tịnh tiến T(t) là phép trượt tuyến tính của R³", font=FONT, font_size=28, color=MINT)
        f3 = Text("phép affine x ↦ Mx + t  ↔  ma trận [M t; 0 1]", font=FONT, font_size=28, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(ORDER_OBJS),
                  FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        PL2 = Plane2D(C=(0, 1.8, 0), U=0.85, R=4.5)
        Q = PL2.P
        g2d = PL2.static_grid()
        HOUSE = np.array([[1, 1, 1], [2, 1, 1], [2, 2, 1], [1.5, 2.6, 1], [1, 2, 1]], float)
        st = {"m": np.eye(3)}

        def house(color=ACC, op=0.35):
            pts = [(st["m"] @ v) for v in HOUSE]
            return Polygon(*[Q(p_[0] / p_[2], p_[1] / p_[2]) for p_ in pts], color=color, stroke_width=4,
                           fill_color=color, fill_opacity=op)

        def drive(fn, run_time, M0=None):
            M0 = np.eye(3) if M0 is None else M0
            tv = ValueTracker(0.0)
            d = Dot().set_opacity(0)
            d.add_updater(lambda m: st.__setitem__("m", fn(tv.get_value()) @ M0))
            self.add(d)
            self.play(tv.animate.set_value(1.0), run_time=run_time, rate_func=smooth)
            d.clear_updaters()
            st["m"] = fn(1.0) @ M0
            self.remove(d)

        def S3(s):
            return np.diag([s, s, 1.0])

        # ----- co giãn quanh một điểm -----
        Bt.mark("scale")
        self.play(ReplacementTransform(cap, cap := caption("Co giãn ×2 quanh điểm (1; 1): dời – co giãn – dời lại")),
                  FadeOut(box), FadeOut(card), run_time=0.8)
        self.play(FadeIn(g2d), run_time=0.6)
        ghost = house(SOFT, 0.1)
        hs = always_redraw(house)
        pin = glow_dot(Q(1, 1), ROSE, 0.06, 0.22)
        pinl = Text("(1; 1)", font=FONT, font_size=22, color=ROSE).move_to(Q(1, 1) + DL * 0.4)
        self.play(FadeIn(ghost), FadeIn(hs), FadeIn(pin), FadeIn(pinl), run_time=0.8)
        rs = []
        for k, (txt, col, fn) in enumerate([
                ("1) T(−1; −1): dời điểm (1; 1) về gốc", SOFT, lambda v: T3(-v, -v)),
                ("2) S(2): co giãn ×2 quanh gốc", ACC, lambda v: S3(1 + v)),
                ("3) T(1; 1): dời lại", MINT, lambda v: T3(v, v))]):
            r_ = readout(txt, -3.0 - 0.7 * k, 25, col)
            rs.append(r_)
            self.play(FadeIn(r_), run_time=0.4)
            drive(fn, 2.5, st["m"].copy())
            self.wait(1.2)
        Msc = T3(1, 1) @ S3(2) @ T3(-1, -1)
        assert np.allclose(st["m"], Msc)
        r_m = readout("T(1; 1) S(2) T(−1; −1) = [2 0 −1; 0 2 −1; 0 0 1]", -5.3, 26, TXT)
        r_m2 = readout("điểm (1; 1) đứng yên;  (2; 1) → (3; 1)", -6.0, 25, ROSE)
        self.play(FadeIn(r_m), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_m2), run_time=0.5)
        self.wait(3.0)
        hs.clear_updaters()
        self.play(FadeOut(VGroup(ghost, hs, pin, pinl, r_m, r_m2, *rs)), run_time=0.6)

        # ----- điểm và vectơ -----
        Bt.mark("pointvec")
        self.play(ReplacementTransform(cap, cap := caption("Điểm (x; y; 1) và vectơ (x; y; 0) chịu tịnh tiến khác nhau")),
                  run_time=0.6)
        st["m"] = np.eye(3)
        pt0 = np.array([-1.0, 0.5, 1.0])
        dv = np.array([1.5, 1.0, 0.0])

        def pv():
            p_ = st["m"] @ pt0
            d_ = st["m"] @ dv
            base = Q(p_[0], p_[1])
            g = VGroup(glow_dot(base, ACC, 0.06, 0.22),
                       arrow(base, base + PL2.U * np.array([d_[0], d_[1], 0.0]), MINT, 6, 0.18),
                       Text(f"p = ({nf(p_[0])}; {nf(p_[1])}; 1)", font=FONT, font_size=22, color=ACC).move_to(base + DOWN * 0.45 + LEFT * 0.3),
                       Text(f"d = ({nf(d_[0])}; {nf(d_[1])}; 0)", font=FONT, font_size=22, color=MINT).move_to(
                           base + PL2.U * np.array([d_[0], d_[1], 0.0]) + UP * 0.4 + LEFT * 0.5))
            return g
        pvg = always_redraw(pv)
        self.play(FadeIn(pvg), run_time=0.6)
        r_p1 = readout("T(2; 1): điểm p dời tới (1; 1,5), vectơ d giữ nguyên (cột thứ ba nhân với 0)", -3.0, 23, TXT)
        self.play(FadeIn(r_p1), run_time=0.4)
        drive(lambda v: T3(2 * v, v), 3.0)
        self.wait(2.5)
        r_p2 = readout("R(90°): quay cả điểm lẫn vectơ", -3.7, 25, ROSE)
        self.play(FadeIn(r_p2), run_time=0.4)
        drive(lambda v: R3z(PI / 2 * v), 3.0, st["m"].copy())
        self.wait(2.0)
        r_p3 = readout("đồ họa: vec4(p, 1.0) cho điểm, vec4(d, 0.0) cho hướng", -4.4, 25, SOFT)
        self.play(FadeIn(r_p3), run_time=0.4)
        self.wait(3.5)
        pvg.clear_updaters()
        self.play(FadeOut(VGroup(pvg, r_p1, r_p2, r_p3)), run_time=0.6)

        # ----- nghịch đảo -----
        Bt.mark("inverse")
        self.play(ReplacementTransform(cap, cap := caption("Nghịch đảo: [M t; 0 1]⁻¹ = [M⁻¹ −M⁻¹t; 0 1]")), run_time=0.6)
        st["m"] = np.eye(3)
        ghost2 = house(SOFT, 0.1)
        hs2 = always_redraw(house)
        cdot = glow_dot(Q(2, 1), ROSE, 0.06, 0.22)
        cl = Text("c = (2; 1)", font=FONT, font_size=22, color=ROSE).move_to(Q(2, 1) + RIGHT * 0.9 + DOWN * 0.1)
        self.play(FadeIn(ghost2), FadeIn(hs2), FadeIn(cdot), FadeIn(cl), run_time=0.6)
        r_i1 = readout("A = quay 90° quanh c = [0 −1 3; 1 0 −1; 0 0 1]", -3.0, 25, ACC)
        self.play(FadeIn(r_i1), run_time=0.4)
        drive(lambda v: T3(*c) @ R3z(PI / 2 * v) @ T3(*(-c)), 3.0)
        self.wait(1.5)
        Minv = np.linalg.inv(M)
        assert np.allclose(Minv, [[0, 1, 1], [-1, 0, 3], [0, 0, 1]])
        r_i2 = readout("A⁻¹ = [0 1 1; −1 0 3; 0 0 1]: quay −90° quanh c", -3.7, 25, MINT)
        self.play(FadeIn(r_i2), run_time=0.4)
        drive(lambda v: T3(*c) @ R3z(-PI / 2 * v) @ T3(*(-c)), 3.0, st["m"].copy())
        assert np.allclose(st["m"], np.eye(3))
        r_i3 = readout("M⁻¹ = Rᵀ,  −M⁻¹t = −Rᵀ(3; −1) = (1; 3):  ngôi nhà về chỗ cũ", -4.4, 24, TXT)
        self.play(FadeIn(r_i3), run_time=0.4)
        self.wait(3.5)
        hs2.clear_updaters()
        self.play(FadeOut(VGroup(ghost2, hs2, cdot, cl, r_i1, r_i2, r_i3)), run_time=0.6)

        # ----- phản xạ qua đường y = x + 1 -----
        Bt.mark("reflect")
        self.play(ReplacementTransform(cap, cap := caption("Phản xạ qua đường y = x + 1 (không qua gốc)")), run_time=0.6)
        st["m"] = np.eye(3)
        Fm = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
        Mref = T3(0, 1) @ Fm @ T3(0, -1)
        assert np.allclose(Mref, [[0, 1, -1], [1, 0, 1], [0, 0, 1]])
        lin = Line(Q(-3.5, -2.5), Q(3.4, 4.4), color=ROSE, stroke_width=3)
        lin_l = Text("y = x + 1", font=FONT, font_size=22, color=ROSE).move_to(Q(-2.6, -0.9) + LEFT * 0.6)
        ghost3 = house(SOFT, 0.1)
        hs3 = always_redraw(house)
        self.play(Create(lin), FadeIn(lin_l), FadeIn(ghost3), FadeIn(hs3), run_time=0.8)
        rr = []
        for k, (txt, col, fn) in enumerate([
                ("1) T(0; −1): đưa đường về y = x (qua gốc)", SOFT, lambda v: T3(0, -v)),
                ("2) F = [0 1; 1 0]: đổi chỗ x và y — phản xạ qua y = x", ACC,
                 lambda v: np.array([[1 - v, v, 0], [v, 1 - v, 0], [0, 0, 1.0]])),
                ("3) T(0; 1): dời lại", MINT, lambda v: T3(0, v))]):
            r_ = readout(txt, -3.0 - 0.7 * k, 24, col)
            rr.append(r_)
            self.play(FadeIn(r_), run_time=0.4)
            drive(fn, 2.2, st["m"].copy())
            self.wait(1.0)
        assert np.allclose(st["m"], Mref)
        r_f = readout("T(0; 1) F T(0; −1) = [0 1 −1; 1 0 1; 0 0 1]:  (1; 1) → (0; 2)", -5.2, 24, TXT)
        self.play(FadeIn(r_f), run_time=0.5)
        self.wait(3.5)
        hs3.clear_updaters()
        self.play(FadeOut(VGroup(lin, lin_l, ghost3, hs3, r_f, *rr)), run_time=0.6)

        # ----- cánh tay robot: đồ thị cảnh -----
        Bt.mark("arm")
        self.play(ReplacementTransform(cap, cap := caption("Cánh tay robot hai khớp: nhân các ma trận theo chuỗi")),
                  run_time=0.6)
        L1, L2 = 2.0, 1.5
        t1 = ValueTracker(np.radians(20))
        t2 = ValueTracker(np.radians(0))

        def joints():
            A1 = R3z(t1.get_value())
            A2 = A1 @ T3(L1, 0) @ R3z(t2.get_value())
            A3_ = A2 @ T3(L2, 0)
            o = np.array([0, 0, 1.0])
            return A1 @ o, A2 @ o, A3_ @ o

        def armg():
            j0, j1, j2 = joints()
            g = VGroup(Line(Q(j0[0], j0[1]), Q(j1[0], j1[1]), color=SOFT, stroke_width=10),
                       Line(Q(j1[0], j1[1]), Q(j2[0], j2[1]), color=MINT, stroke_width=8),
                       glow_dot(Q(j0[0], j0[1]), TXT, 0.07, 0.2), glow_dot(Q(j1[0], j1[1]), ACC, 0.07, 0.2),
                       glow_dot(Q(j2[0], j2[1]), ROSE, 0.07, 0.25))
            return g
        armm = always_redraw(armg)
        trail = TracedPath(lambda: Q(*joints()[2][:2]), stroke_color=ROSE, stroke_width=2.5, stroke_opacity=0.7)
        self.play(FadeIn(armm), run_time=0.6)
        self.add(trail)
        ff = readout("đầu tay = R(θ₁) · T(2; 0) · R(θ₂) · T(1,5; 0) · (0; 0; 1)", -3.0, 25, TXT)
        self.play(FadeIn(ff), run_time=0.5)
        live = live_text(lambda: "θ₁ = {}°,  θ₂ = {}°   →   đầu tay ({}; {})".format(
            int(round(np.degrees(t1.get_value()))), int(round(np.degrees(t2.get_value()))),
            nf(joints()[2][0], 2), nf(joints()[2][1], 2)), -3.8, 26, ROSE)
        self.play(FadeIn(live), run_time=0.4)
        self.play(t2.animate.set_value(np.radians(90)), run_time=3.0, rate_func=smooth)
        self.play(t1.animate.set_value(np.radians(70)), run_time=3.0, rate_func=smooth)
        self.play(t1.animate.set_value(np.radians(30)), t2.animate.set_value(np.radians(-60)), run_time=3.5,
                  rate_func=smooth)
        self.play(t1.animate.set_value(np.radians(90)), t2.animate.set_value(np.radians(0)), run_time=3.0,
                  rate_func=smooth)
        r_a1 = readout("θ₁ = 90°, θ₂ = 0°: đầu tay (0; 3,5) — hai khúc thẳng hàng", -4.6, 24, MINT)
        self.play(FadeIn(r_a1), run_time=0.4)
        self.wait(2.5)
        r_a2 = readout("quay khớp vai kéo theo cả khúc dưới: ma trận cha nhân bên trái", -5.3, 24, SOFT)
        self.play(FadeIn(r_a2), run_time=0.4)
        self.wait(3.5)
        r_a3 = readout("trò chơi, CAD, robot: mỗi khớp một ma trận 3 × 3, nhân dọc theo chuỗi", -6.0, 23, TXT)
        self.play(FadeIn(r_a3), run_time=0.4)
        self.wait(3.0)
        armm.clear_updaters()
        trail.clear_updaters()
        live.clear_updaters()
        self.play(FadeOut(VGroup(armm, trail, ff, live, r_a1, r_a2, r_a3, g2d)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: viết ma trận 3×3 của phép quay 90° quanh điểm (1; 1).\nĐiểm (2; 1) đi tới đâu?",
                     font=FONT, font_size=28, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
