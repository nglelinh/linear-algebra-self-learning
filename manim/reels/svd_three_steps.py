"""Reel svd-three-steps (Chương 11, bài 11-01): SVD, từ hình tròn đến elip trong ba bước.
A = [3 0; 4 5] = U Σ Vᵀ, Vᵀ = (1/√2)[1 1; 1 −1] (đối xứng qua đường 22,5°), Σ = diag(3√5, √5),
U = (1/√10)[1 3; 3 −1] (đối xứng qua đường ≈ 35,8°). v₁ = (1; 1)/√2 → A v₁ = 3√5 u₁, u₁ = (1; 3)/√10.
Phép đối xứng được diễn hoạt bằng cách quay 180° quanh trục gương trong không gian (chiếu trực giao).
Render: manim -qh --fps 30 --disable_caching svd_three_steps.py SvdThreeSteps"""
from la_theme import *

A = np.array([[3.0, 0.0], [4.0, 5.0]])
VT = np.array([[1.0, 1.0], [-1.0, 1.0]]) / 2 ** 0.5      # quay −45° (đổi dấu hàng 2 của bản trong bài)
SG = np.diag([3 * 5 ** 0.5, 5 ** 0.5])
U = np.array([[1.0, -3.0], [3.0, 1.0]]) / 10 ** 0.5      # quay ≈ 71,6° (đổi dấu cột 2 của bản trong bài)
assert np.allclose(U @ SG @ VT, A)
V1 = np.array([1.0, 1.0]) / 2 ** 0.5
V2 = np.array([-1.0, 1.0]) / 2 ** 0.5
U1 = np.array([1.0, 3.0]) / 10 ** 0.5
U2 = np.array([-3.0, 1.0]) / 10 ** 0.5
assert np.allclose(A @ V1, 3 * 5 ** 0.5 * U1) and np.allclose(A @ V2, 5 ** 0.5 * U2)
assert np.isclose(V1 @ V2, 0) and np.isclose(U1 @ U2, 0)
MIR_VT = 0.5 * np.arctan2(VT[0, 1], VT[0, 0])
MIR_U = 0.5 * np.arctan2(U[0, 1], U[0, 0])

PL = Plane2D(C=(0, 1.4, 0), U=0.62, R=7.0)
P = PL.P


def nf(x, d=2):
    x = 0.0 if abs(x) < 0.5 * 10 ** -d else x
    s = f"{x:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def refl_lift(alpha, phi):
    """Phép quay 3D góc phi quanh trục gương (cos alpha, sin alpha, 0), chiếu bỏ z.
    phi = 0: đồng nhất; phi = pi: đối xứng qua trục gương."""
    c, s_ = np.cos(alpha), np.sin(alpha)
    k = np.array([c, s_, 0.0])
    cp, sp = np.cos(phi), np.sin(phi)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    R3 = np.eye(3) + sp * K + (1 - cp) * (K @ K)
    return R3[:2, :]   # 2x3


def apply3(M23, pts2):
    pts3 = np.hstack([pts2, np.zeros((len(pts2), 1))])
    return (M23 @ pts3.T).T


def rot2_3(a):
    c, s_ = np.cos(a), np.sin(a)
    return np.array([[c, -s_, 0.0], [s_, c, 0.0], [0.0, 0.0, 1.0]])


def rot3_about(alpha, phi):
    c, s_ = np.cos(alpha), np.sin(alpha)
    k = np.array([c, s_, 0.0])
    cp, sp = np.cos(phi), np.sin(phi)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + sp * K + (1 - cp) * (K @ K)


def clip_scene(a, b, box=(-4.3, 4.3, -2.45, 5.9)):
    """Cắt đoạn [a, b] (toạ độ cảnh) theo hộp (xmin, xmax, ymin, ymax). None nếu ngoài."""
    xmin, xmax, ymin, ymax = box
    dx, dy = b[0] - a[0], b[1] - a[1]
    t0, t1 = 0.0, 1.0
    for p_, q_ in ((-dx, a[0] - xmin), (dx, xmax - a[0]), (-dy, a[1] - ymin), (dy, ymax - a[1])):
        if abs(p_) < 1e-12:
            if q_ < 0:
                return None
            continue
        r = q_ / p_
        if p_ < 0:
            if r > t1:
                return None
            t0 = max(t0, r)
        else:
            if r < t0:
                return None
            t1 = min(t1, r)
    return a + t0 * (b - a), a + t1 * (b - a)


I3 = np.eye(3)


class SvdThreeSteps(Scene):
    def construct(self):
        Bt = Beats(self, "svd-three-steps")
        self.add(background())
        ttl = title("SVD: từ hình tròn đến elip trong ba bước", 44)

        # trạng thái: ba ma trận 3x3 áp lần lượt: M = S3 @ S2 @ S1 (S1 làm trước)
        S1 = {"m": I3.copy()}
        S2 = {"m": I3.copy()}
        S3 = {"m": I3.copy()}

        def M3():
            return S3["m"] @ S2["m"] @ S1["m"]

        ZM = {"z": 1.0}

        def proj(p3):
            return P(ZM["z"] * p3[0], ZM["z"] * p3[1])

        E = 1.15  # nửa cạnh lưới gốc
        vals = np.linspace(-E, E, 9)

        def grid():
            g = VGroup()
            M = M3()
            for i, v in enumerate(vals):
                col = spectral_n(i, len(vals))
                for a, b in (((v, -E), (v, E)), ((-E, v), (E, v))):
                    pa = M @ np.array([a[0], a[1], 0.0])
                    pb = M @ np.array([b[0], b[1], 0.0])
                    seg = clip_scene(proj(pa), proj(pb))
                    if seg is None:
                        continue
                    g.add(Line(seg[0], seg[1], color=col, stroke_width=2.6 if abs(v) < 1e-9 else 1.6,
                               stroke_opacity=0.8))
            # đường tròn đơn vị
            ts = np.linspace(0, TAU, 160)
            circ = np.stack([np.cos(ts), np.sin(ts), np.zeros_like(ts)], axis=1)
            img = (M @ circ.T).T
            g.add(VMobject().set_points_smoothly([proj(p) for p in img]).set_stroke(TXT, 4).set_fill(opacity=0))
            return g
        grd = always_redraw(grid)

        def vec(v2, color, lab, loff):
            def mk():
                p = M3() @ np.array([v2[0], v2[1], 0.0])
                a = arrow(P(0, 0), proj(p), color, 6, 0.18)
                t = Text(lab, font=FONT, font_size=26, color=color).move_to(proj(p) + np.array(loff))
                return VGroup(a, t)
            return always_redraw(mk)

        # ----- hook -----
        Bt.mark("hook")
        cap = caption("A = [3 0; 4 5] biến đường tròn đơn vị thành elip. Elip nghiêng thế nào?")
        self.play(FadeIn(ttl), FadeIn(cap), run_time=1.0)
        self.play(Create(grd), run_time=2.0)
        self.wait(3.0)
        am = readout("A không đối xứng: không có cơ sở trực chuẩn gồm vectơ riêng. Nhưng SVD luôn có.", -3.0, 26, SOFT)
        self.play(FadeIn(am), run_time=0.6)
        self.wait(4.0)

        # ----- tìm hai hướng vuông góc -----
        Bt.mark("find")
        self.play(ReplacementTransform(cap, cap := caption("Có hai hướng vuông góc mà ảnh cũng vuông góc")),
                  FadeOut(am), run_time=0.6)
        vv1 = vec(V1, ACC, "v₁", [0.3, 0.3, 0])
        vv2 = vec(V2, SOFT, "v₂", [0.3, -0.3, 0])
        self.play(FadeIn(vv1), FadeIn(vv2), run_time=0.8)
        r1 = readout("v₁ = (1; 1)/√2,   v₂ = (−1; 1)/√2   (vuông góc)", -3.0, 28, TXT)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(4.0)

        # ----- bước 1: Vᵀ -----
        Bt.mark("step1")
        self.play(ReplacementTransform(cap, cap := caption("Bước 1: Vᵀ quay −45°, đưa v₁, v₂ về hai trục toạ độ")),
                  run_time=0.6)
        ph = ValueTracker(0.0)
        drv = Dot().set_opacity(0)
        drv.add_updater(lambda m: S1.__setitem__("m", rot2_3(-PI / 4 * ph.get_value())))
        self.add(drv)
        self.play(ph.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        drv.clear_updaters()
        S1["m"] = rot2_3(-PI / 4)
        r2 = readout("Vᵀ v₁ = e₁,   Vᵀ v₂ = e₂   (quay, không đổi độ dài)", -3.7, 28, MINT)
        self.play(FadeOut(r1), FadeIn(r2), run_time=0.5)
        self.wait(4.0)

        # ----- bước 2: Σ -----
        Bt.mark("step2")
        self.play(ReplacementTransform(cap, cap := caption("Bước 2: Σ co giãn dọc hai trục: 3√5 ≈ 6,71 và √5 ≈ 2,24")),
                  run_time=0.6)
        sg = ValueTracker(0.0)
        drv2 = Dot().set_opacity(0)
        drv2.add_updater(lambda m: S2.__setitem__("m", np.diag([
            1 + (3 * 5 ** 0.5 - 1) * sg.get_value(), 1 + (5 ** 0.5 - 1) * sg.get_value(), 1.0])))
        self.add(drv2)
        self.play(sg.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        drv2.clear_updaters()
        S2["m"] = np.diag([3 * 5 ** 0.5, 5 ** 0.5, 1.0])
        r3 = readout("Σ = diag(3√5, √5):  hình tròn thành elip nằm trên các trục", -3.7, 28, ACC)
        self.play(FadeOut(r2), FadeIn(r3), run_time=0.5)
        self.wait(4.0)

        # ----- bước 3: U -----
        Bt.mark("step3")
        self.play(ReplacementTransform(cap, cap := caption("Bước 3: U quay ≈ 71,6°, đưa hai trục về hướng u₁, u₂")),
                  run_time=0.6)
        ph3 = ValueTracker(0.0)
        drv3 = Dot().set_opacity(0)
        drv3.add_updater(lambda m: S3.__setitem__("m", rot2_3(np.arctan2(3.0, 1.0) * ph3.get_value())))
        self.add(drv3)
        self.play(ph3.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        drv3.clear_updaters()
        S3["m"] = rot2_3(np.arctan2(3.0, 1.0))
        r4 = readout("A = U Σ Vᵀ:   A v₁ = 3√5·u₁,  u₁ = (1; 3)/√10;   A v₂ = √5·u₂,  u₂ = (−3; 1)/√10", -3.7, 25, MINT)
        self.play(FadeOut(r3), FadeIn(r4), run_time=0.5)
        self.wait(5.0)

        # ----- xem lại ba bước liền mạch -----
        Bt.mark("replay")
        self.play(ReplacementTransform(cap, cap := caption("Xem lại ba bước: quay ngược về hình tròn, rồi tiến lại")),
                  FadeOut(r4), run_time=0.6)
        # quay ngược về đầu
        rw = ValueTracker(0.0)
        A3 = np.arctan2(3.0, 1.0)
        drw = Dot().set_opacity(0)

        def back(m):
            a = rw.get_value()
            # a: 0 -> 1 hoàn tác bước 3; 1 -> 2 hoàn tác bước 2; 2 -> 3 hoàn tác bước 1
            S3["m"] = rot2_3(A3 * (1 - min(a, 1.0)))
            b = min(max(a - 1.0, 0.0), 1.0)
            S2["m"] = np.diag([3 * 5 ** 0.5 + (1 - 3 * 5 ** 0.5) * b, 5 ** 0.5 + (1 - 5 ** 0.5) * b, 1.0])
            c = min(max(a - 2.0, 0.0), 1.0)
            S1["m"] = rot2_3(-PI / 4 * (1 - c))
        drw.add_updater(back)
        self.add(drw)
        self.play(rw.animate.set_value(3.0), run_time=6.0, rate_func=smooth)
        self.wait(1.0)
        self.play(rw.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        drw.clear_updaters()
        S3["m"] = rot2_3(A3)
        S2["m"] = np.diag([3 * 5 ** 0.5, 5 ** 0.5, 1.0])
        S1["m"] = rot2_3(-PI / 4)
        self.wait(2.0)

        # ----- tóm tắt -----
        Bt.mark("formulas")
        f1 = Text("A = U Σ Vᵀ:  quay (Vᵀ)  →  co giãn (Σ)  →  quay (U)", font=FONT, font_size=30, color=TXT)
        f2 = Text("nửa trục của elip = σ₁ = 3√5 ≈ 6,71  và  σ₂ = √5 ≈ 2,24", font=FONT, font_size=28, color=MINT)
        f3 = Text("hai cơ sở trực chuẩn: v₁, v₂ (đầu vào),  u₁, u₂ (đầu ra)", font=FONT, font_size=28, color=TXT)
        card = fit(VGroup(f1, f2, f3).arrange(DOWN, buff=0.4), 7.6).move_to([0, -3.9, 0])
        box = SurroundingRectangle(card, buff=0.35, corner_radius=0.2, color=SOFT, stroke_width=2,
                                   fill_color="#0b1330", fill_opacity=0.95)
        self.play(ReplacementTransform(cap, cap := caption("Tóm tắt")), FadeOut(r4), FadeIn(box), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(f) for f in card], lag_ratio=0.6), run_time=2.4)
        self.wait(8.0)

        # ----- câu đố -----
        # ================= PHẦN MỞ RỘNG (≥ 3 phút) =================
        # ----- kéo dãn lớn nhất / nhỏ nhất -----
        Bt.mark("stretch")
        self.play(ReplacementTransform(cap, cap := caption("Quét vectơ đơn vị x: ‖Ax‖ lớn nhất ở v₁, nhỏ nhất ở v₂")),
                  FadeOut(box), FadeOut(card), run_time=0.8)
        th = ValueTracker(0.0)
        ucirc = Circle(radius=PL.U, color=ROSE, stroke_width=2, stroke_opacity=0.7).move_to(P(0, 0))

        def xv():
            a = th.get_value()
            return np.array([np.cos(a), np.sin(a)])
        x_ar = always_redraw(lambda: arrow(P(0, 0), P(*xv()), ROSE, 5, 0.12))
        ax_ar = always_redraw(lambda: arrow(P(0, 0), P(*(A @ xv())), WHITE, 5, 0.18))
        ax_dot = always_redraw(lambda: glow_dot(P(*(A @ xv())), WHITE, 0.05, 0.2))
        GX0, GX1, GY0 = -3.6, 3.6, -6.55
        GH = 3.2 / 7.0

        def gp(a, v):
            return np.array([GX0 + (GX1 - GX0) * a / PI, GY0 + GH * v, 0.0])
        gax = VGroup(Line(gp(0, 0), gp(PI, 0), color=SOFT, stroke_width=1.5, stroke_opacity=0.5),
                     Line(gp(0, 0), gp(0, 7.2), color=SOFT, stroke_width=1.5, stroke_opacity=0.5))
        for a, lab in [(0, "0°"), (PI / 4, "45°"), (PI / 2, "90°"), (3 * PI / 4, "135°"), (PI, "180°")]:
            gax.add(Text(lab, font=FONT, font_size=19, color=SOFT).move_to(gp(a, 0) + DOWN * 0.28))
        for v, lab in [(3 * 5 ** 0.5, "6,71"), (5 ** 0.5, "2,24")]:
            gax.add(DashedLine(gp(0, v), gp(PI, v), color=SOFT, stroke_width=1, dash_length=0.08, stroke_opacity=0.5))
            gax.add(Text(lab, font=FONT, font_size=19, color=SOFT).move_to(gp(0, v) + LEFT * 0.42))
        gcur = VMobject(color=ACC, stroke_width=4).set_points_as_corners(
            [gp(a, np.linalg.norm(A @ np.array([np.cos(a), np.sin(a)]))) for a in np.linspace(0, PI, 120)])
        gdot = always_redraw(lambda: glow_dot(gp(th.get_value(), np.linalg.norm(A @ xv())), ACC, 0.04, 0.16))
        live = live_text(lambda: f"θ = {int(round(np.degrees(th.get_value())))}°     ‖Ax‖ = {nf(np.linalg.norm(A @ xv()), 2)}",
                         -2.85, 28, TXT)
        self.play(FadeIn(ucirc), FadeIn(x_ar), FadeIn(ax_ar), FadeIn(ax_dot), FadeIn(gax), FadeIn(live), run_time=1.0)
        self.add(gdot)
        self.play(Create(gcur), th.animate.set_value(PI), run_time=9.0, rate_func=linear)
        self.play(th.animate.set_value(PI / 4), run_time=2.5, rate_func=smooth)
        m1 = readout("θ = 45° (x = v₁): ‖Ax‖ = σ₁ = 3√5 ≈ 6,71 — kéo dãn lớn nhất", -7.5, 23, ACC)
        self.play(FadeIn(m1), run_time=0.4)
        self.wait(3.0)
        self.play(th.animate.set_value(3 * PI / 4), run_time=2.5, rate_func=smooth)
        m2 = readout("θ = 135° (x = v₂): ‖Ax‖ = σ₂ = √5 ≈ 2,24 — kéo dãn nhỏ nhất", -7.5, 23, SOFT)
        self.play(FadeOut(m1), FadeIn(m2), run_time=0.4)
        self.wait(3.0)
        for m in (x_ar, ax_ar, ax_dot, gdot):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ucirc, x_ar, ax_ar, ax_dot, gax, gcur, gdot, live, m2)), run_time=0.6)

        # ----- tính σ từ AᵀA -----
        Bt.mark("ata")
        self.play(ReplacementTransform(cap, cap := caption("Tính σ: trị riêng của AᵀA")), run_time=0.6)
        lines = [("AᵀA = [3 4; 0 5]·[3 0; 4 5] = [25 20; 20 25]", TXT),
                 ("trị riêng: 25 + 20 = 45 (hướng (1; 1)),  25 − 20 = 5 (hướng (−1; 1))", MINT),
                 ("σ₁ = √45 = 3√5,   σ₂ = √5;   v₁, v₂ là vectơ riêng của AᵀA", ACC),
                 ("u₁ = A v₁ / σ₁ = (1; 3)/√10,   u₂ = A v₂ / σ₂ = (−3; 1)/√10", TXT)]
        objs = []
        for k, (t_, c_) in enumerate(lines):
            o = readout(t_, -3.0 - 0.75 * k, 24, c_)
            objs.append(o)
            self.play(FadeIn(o), run_time=0.5)
            self.wait(2.8)
        hi1 = always_redraw(lambda: VGroup())
        r_chk = readout("kiểm tra: AᵀA (1; 1) = (45; 45) = 45 · (1; 1)", -6.0, 24, SOFT)
        self.play(FadeIn(r_chk), run_time=0.5)
        self.wait(3.0)
        objs.append(r_chk)
        r_det = readout("|det A| = 15 = σ₁σ₂:  diện tích elip = 15 × diện tích hình tròn", -6.75, 24, ROSE)
        r_k = readout("số điều kiện κ = σ₁/σ₂ = 3", -7.45, 24, SOFT)
        self.play(FadeIn(r_det), run_time=0.5)
        self.wait(3.0)
        self.play(FadeIn(r_k), run_time=0.5)
        self.wait(2.5)
        self.play(*[FadeOut(o) for o in objs], FadeOut(r_det), FadeOut(r_k), run_time=0.6)

        # ----- tổng hạng 1: bỏ σ₂ -----
        Bt.mark("rank1")
        self.play(ReplacementTransform(cap, cap := caption("A = σ₁u₁v₁ᵀ + σ₂u₂v₂ᵀ: bỏ số hạng thứ hai")), run_time=0.6)
        r_r1 = readout("σ₁u₁v₁ᵀ = [1,5 1,5; 4,5 4,5],   σ₂u₂v₂ᵀ = [1,5 −1,5; −0,5 0,5]", -3.0, 24, TXT)
        self.play(FadeIn(r_r1), run_time=0.5)
        self.wait(3.0)
        kk = ValueTracker(0.0)
        drk = Dot().set_opacity(0)
        drk.add_updater(lambda m: S2.__setitem__("m", np.diag([3 * 5 ** 0.5, 5 ** 0.5 * (1 - kk.get_value()), 1.0])))
        self.add(drk)
        self.play(kk.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        r_r2 = readout("σ₂ → 0: elip dẹt thành đoạn thẳng theo u₁ — ma trận hạng 1", -3.75, 24, MINT)
        self.play(FadeIn(r_r2), run_time=0.5)
        self.wait(3.0)
        r_r3 = readout("A₁ = σ₁u₁v₁ᵀ là xấp xỉ hạng 1 tốt nhất của A; sai số ‖A − A₁‖ = σ₂ = √5", -4.5, 23, ACC)
        self.play(FadeIn(r_r3), run_time=0.5)
        self.wait(3.5)
        self.play(kk.animate.set_value(0.0), run_time=3.0, rate_func=smooth)
        drk.clear_updaters()
        S2["m"] = np.diag([3 * 5 ** 0.5, 5 ** 0.5, 1.0])
        r_r4 = readout("nén ảnh bằng SVD: giữ vài σ lớn nhất, bỏ phần còn lại", -5.25, 24, SOFT)
        self.play(FadeIn(r_r4), run_time=0.5)
        self.wait(3.0)
        self.play(FadeOut(r_r1), FadeOut(r_r2), FadeOut(r_r3), FadeOut(r_r4), run_time=0.5)

        # ----- ví dụ thứ hai: phép trượt -----
        Bt.mark("shear")
        self.play(ReplacementTransform(cap, cap := caption("Ví dụ 2: phép trượt S = [1 1; 0 1] cũng là quay – co giãn – quay")),
                  FadeOut(vv1), FadeOut(vv2), run_time=0.8)
        # về hình tròn và phóng to
        drw2 = Dot().set_opacity(0)
        rv = ValueTracker(0.0)

        def back2(m):
            a = rv.get_value()
            S3["m"] = rot2_3(A3 * (1 - min(a, 1.0)))
            b = min(max(a - 1.0, 0.0), 1.0)
            S2["m"] = np.diag([3 * 5 ** 0.5 + (1 - 3 * 5 ** 0.5) * b, 5 ** 0.5 + (1 - 5 ** 0.5) * b, 1.0])
            c = min(max(a - 2.0, 0.0), 1.0)
            S1["m"] = rot2_3(-PI / 4 * (1 - c))
            ZM["z"] = 1.0 + 1.6 * c
        drw2.add_updater(back2)
        self.add(drw2)
        self.play(rv.animate.set_value(3.0), run_time=4.0, rate_func=smooth)
        drw2.clear_updaters()
        zt = readout("(phóng to ×2,6 để dễ nhìn)", -7.4, 20, SOFT)
        self.play(FadeIn(zt), run_time=0.3)
        a1 = np.radians(-58.28)
        a3 = np.radians(31.72)
        s1, s2 = (1 + 5 ** 0.5) / 2, (5 ** 0.5 - 1) / 2
        st = ValueTracker(0.0)
        drs = Dot().set_opacity(0)

        def fwd(m):
            a = st.get_value()
            S1["m"] = rot2_3(a1 * min(a, 1.0))
            b = min(max(a - 1.0, 0.0), 1.0)
            S2["m"] = np.diag([1 + (s1 - 1) * b, 1 + (s2 - 1) * b, 1.0])
            c = min(max(a - 2.0, 0.0), 1.0)
            S3["m"] = rot2_3(a3 * c)
        drs.add_updater(fwd)
        self.add(drs)
        r_s1 = readout("Vᵀ: quay ≈ −58,3°", -3.0, 26, TXT)
        self.play(FadeIn(r_s1), st.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        r_s2 = readout("Σ: σ₁ = (1 + √5)/2 ≈ 1,618,   σ₂ = (√5 − 1)/2 ≈ 0,618", -3.7, 26, ACC)
        self.play(FadeIn(r_s2), st.animate.set_value(2.0), run_time=3.5, rate_func=smooth)
        r_s3 = readout("U: quay ≈ 31,7°  ⇒  S = U Σ Vᵀ", -4.4, 26, MINT)
        self.play(FadeIn(r_s3), st.animate.set_value(3.0), run_time=3.0, rate_func=smooth)
        drs.clear_updaters()
        assert np.allclose(rot2_3(a3)[:2, :2] @ np.diag([s1, s2]) @ rot2_3(a1)[:2, :2], [[1, 1], [0, 1]], atol=1e-3)
        r_s4 = readout("σ₁σ₂ = 1 = det S: phép trượt giữ diện tích;  hai σ là tỉ lệ vàng", -5.1, 24, TXT)
        self.play(FadeIn(r_s4), run_time=0.5)
        self.wait(3.5)
        r_s5 = readout("trị riêng của S đều bằng 1, nhưng S vẫn kéo dãn tới 1,618 lần", -5.8, 24, ROSE)
        self.play(FadeIn(r_s5), run_time=0.5)
        self.wait(3.5)
        r_s6 = readout("v₁ ≈ (0,53; 0,85):  S v₁ ≈ (1,38; 0,85) = 1,618 · u₁,  u₁ ≈ (0,85; 0,53)", -6.5, 23, MINT)
        self.play(FadeIn(r_s6), run_time=0.5)
        self.wait(4.0)
        grd.clear_updaters()
        self.play(FadeOut(VGroup(r_s1, r_s2, r_s3, r_s4, r_s5, r_s6, zt, grd)), run_time=0.6)

        Bt.mark("puzzle")
        q = fit(Text("Câu hỏi: A = [0 2; −3 0].\nCác giá trị kỳ dị bằng bao nhiêu, và ảnh của đường tròn đơn vị là gì?",
                     font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, -3.8, 0])
        self.play(ReplacementTransform(cap, cap := caption("Câu đố cho bạn", color=ACC)),
                  FadeIn(q), run_time=0.8)
        self.wait(15.0)
        Bt.save()
