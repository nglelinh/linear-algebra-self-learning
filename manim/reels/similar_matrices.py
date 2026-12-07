"""Reel similar-matrices (Chương 06, bài 06-05): cùng một phép biến đổi, hai hệ toạ độ: [T]_B = P⁻¹AP.
Hai khung đồng bộ: trên là toạ độ chuẩn (ma trận A), dưới là toạ độ theo cơ sở B (ma trận [T]_B).
Render: manim -qh --fps 30 --disable_caching similar_matrices.py SimilarMatrices"""
from rkit import *

A = np.array([[2.0, 1.0], [1.0, 2.0]])
P = np.array([[1.0, 1.0], [1.0, -1.0]])
D = np.linalg.inv(P) @ A @ P
assert np.allclose(D, np.diag([3, 1]))
Fpts = 0.72 * np.array([(0, 0), (1.6, 0), (1.6, 0.5), (0.5, 0.5), (0.5, 0.9), (1.2, 0.9), (1.2, 1.4), (0, 1.4)], float)
# ví dụ 2, 3: phép chiếu và phản xạ qua y = 2x
P2 = np.array([[1.0, -2.0], [2.0, 1.0]])
PROJ = P2 @ np.diag([1.0, 0.0]) @ np.linalg.inv(P2)
REFL = P2 @ np.diag([1.0, -1.0]) @ np.linalg.inv(P2)
assert np.allclose(PROJ, np.array([[1, 2], [2, 4]]) / 5) and np.allclose(REFL, np.array([[-3, 4], [4, 3]]) / 5)
assert abs(np.linalg.det(REFL) + 1) < 1e-9 and abs(np.trace(PROJ) - 1) < 1e-9
# cơ sở "xấu" quay quanh
A10 = np.linalg.matrix_power(A, 10)
assert np.allclose(A10, [[29525, 29524], [29524, 29525]])
AQ = np.array([[4.0, 1.0], [2.0, 3.0]])
PQ = np.array([[1.0, 1.0], [1.0, -2.0]])
assert np.allclose(np.linalg.inv(PQ) @ AQ @ PQ, np.diag([5, 2]))


def area(poly):
    x, y = poly[:, 0], poly[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


class SimilarMatrices(ReelScene):
    SLUG = "similar-matrices"
    TITLE = "Một phép biến đổi, hai hệ toạ độ"

    def construct(self):
        self.begin(46)
        PL = Plane2D((0, 3.9, 0), 0.5, 3.6)
        PB = Plane2D((0, 0.35, 0), 0.5, 3.6)
        gL, gB = PL.static_grid(1.0, 0.12), PB.static_grid(1.0, 0.12)
        st = {"MA": np.eye(2), "MB": np.eye(2), "PB": np.eye(2)}   # ma trận đang hiển thị ở mỗi khung
        tl = T("toạ độ chuẩn:  ma trận A", 26, SOFT).move_to([0, 5.75, 0])
        tb = T("toạ độ theo B:  ma trận [T]_B", 26, MINT).move_to([0, 2.2, 0])
        gridL = MovingGrid(PL, lambda: st["MA"], E=1.0, n=5, width=2.0, opacity=0.8)
        gridB = MovingGrid(PB, lambda: st["MB"], E=1.0, n=5, width=2.0, opacity=0.8)
        flagL = always_redraw(lambda: Polygon(*[PL.P(st["MA"] @ p) for p in Fpts], color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=2.5))
        Fb = (np.linalg.inv(P) @ Fpts.T).T

        def flagB_pts():
            return (st["MB"] @ Fb.T).T
        flagB = always_redraw(lambda: Polygon(*[PB.P(p) for p in flagB_pts()], color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=2.5))
        # cơ sở b1, b2 vẽ trên khung trên
        pb1 = arrow(PL.P(0, 0), PL.P(P[:, 0]), MINT, 5, 0.14)
        pb2 = arrow(PL.P(0, 0), PL.P(P[:, 1]), ROSE, 5, 0.14)
        lb1 = T("b₁", 22, MINT).move_to(PL.P(P[:, 0]) + 0.3 * UP + 0.25 * RIGHT)
        lb2 = T("b₂", 22, ROSE).move_to(PL.P(P[:, 1]) + 0.3 * DOWN + 0.25 * RIGHT)
        sA = ValueTracker(0.0)

        def setA(M_):
            st["MA"] = (1 - sA.get_value()) * np.eye(2) + sA.get_value() * M_

        # ----- 1. mở đầu -----
        self.sec("hook", "A = [2 1; 1 2] làm gì với mặt phẳng?")
        self.play(FadeIn(gL), FadeIn(gB), FadeIn(gridL), FadeIn(gridB), FadeIn(flagL), FadeIn(flagB), FadeIn(tl), FadeIn(tb), run_time=1.2)
        self.note("nhìn các cột của A thì khó thấy A làm gì", 0, TXT, 26, 1.5)
        self.note("thử hai vectơ đặc biệt:  A(1, 1) = (3, 3)  và  A(1, −1) = (1, −1)", 1, ACC, 25, 0.3)
        self.play(FadeIn(pb1), FadeIn(pb2), FadeIn(lb1), FadeIn(lb2), run_time=0.8)
        self.wait(2.0)
        self.note("giãn gấp 3 theo đường chéo y = x, giữ nguyên đường y = −x", 2, MINT, 25, 0.3)
        # chạy A trên khung trên, khung dưới chạy D
        def run_both(a, b, T_):
            ta, tb_ = ValueTracker(0.0), ValueTracker(0.0)
            Ma0, Mb0 = st["MA"].copy(), st["MB"].copy()
            ta.add_updater(lambda m: st.__setitem__("MA", (1 - m.get_value()) * Ma0 + m.get_value() * a))
            tb_.add_updater(lambda m: st.__setitem__("MB", (1 - m.get_value()) * Mb0 + m.get_value() * b))
            self.add(ta, tb_)
            self.play(ta.animate.set_value(1.0), tb_.animate.set_value(1.0), run_time=T_, rate_func=smooth)
            ta.clear_updaters(); tb_.clear_updaters()
            self.remove(ta, tb_)
            st["MA"], st["MB"] = np.array(a, float), np.array(b, float)
        run_both(A, D, 4.0)
        self.wait(1.5)
        self.clear_notes(0.3)
        self.note("khung dưới: cùng hình, nhưng tính theo b₁, b₂ làm trục", 0, MINT, 25, 2.0)
        self.note("ở đó phép biến đổi chỉ là giãn 3 lần theo trục 1, giữ trục 2", 1, MINT, 25, 3.0)
        self.clear_notes(0.3)

        # ----- 2. công thức đọc từ phải sang trái -----
        self.sec("formula", "[T]_B = P⁻¹ · A · P: đọc từ phải sang trái")
        run_both(np.eye(2), np.eye(2), 2.0)
        self.note("P = [b₁ b₂] = [1 1; 1 −1],   P⁻¹ = ½ · [1 1; 1 −1]", 0, ACC, 25, 2.0)
        self.note("muốn biết A làm gì, đi đường vòng qua toạ độ B:", 1, TXT, 25, 2.0)
        # 3 pha trên khung trên
        Pinv = np.linalg.inv(P)

        def phase(M0, M1, T_):
            tr = ValueTracker(0.0)
            tr.add_updater(lambda m: st.__setitem__("MA", (1 - m.get_value()) * M0 + m.get_value() * M1))
            self.add(tr)
            self.play(tr.animate.set_value(1.0), run_time=T_, rate_func=smooth)
            tr.clear_updaters(); self.remove(tr)
            st["MA"] = M1.copy()
        self.clear_notes(0.3)
        self.note("bước 1, P⁻¹: đổi toạ độ chuẩn sang toạ độ B", 0, ROSE, 25, 0.3)
        phase(np.eye(2), Pinv, 3.5)
        self.wait(1.2)
        self.clear_notes(0.3)
        self.note("bước 2, [T]_B = diag(3, 1): giãn theo hai trục B", 0, MINT, 25, 0.3)
        phase(Pinv, D @ Pinv, 3.5)
        self.wait(1.2)
        self.clear_notes(0.3)
        self.note("bước 3, P: trở về toạ độ chuẩn", 0, SOFT, 25, 0.3)
        phase(D @ Pinv, P @ D @ Pinv, 3.5)
        assert np.allclose(P @ D @ Pinv, A)
        self.wait(1.0)
        self.note("ba bước nối nhau cho đúng A = P [T]_B P⁻¹", 1, ACC, 26, 3.0)
        self.clear_notes(0.3)
        st["MA"] = A.copy()
        st["MB"] = np.eye(2)
        run_both(A, D, 1.0)

        # ----- 3. các đại lượng không đổi -----
        self.sec("invariant", "Đồng dạng: định thức, vết, hạng không đổi")
        areaL = live_text(lambda: f"diện tích cờ:  trước {nf(area(Fpts))}  →  sau {nf(area(np.array([st['MA'] @ p for p in Fpts])))}", READ_Y, 26, TXT)
        areaB = live_text(lambda: f"khung dưới:  trước {nf(area(Fb))}  →  sau {nf(area(flagB_pts()))}", READ2_Y, 26, SOFT)
        self.play(FadeIn(areaL), FadeIn(areaB), run_time=0.5)
        self.wait(1.5)
        self.note("det A = 4 − 1 = 3 = det diag(3, 1): hệ số diện tích như nhau", 2, ACC, 24, 3.0)
        self.note("tr A = 2 + 2 = 4 = 3 + 1: vết cũng như nhau", 3, MINT, 25, 3.0)
        self.note("hai ma trận là hai cách ghi của cùng một phép biến đổi", 4, TXT, 25, 3.0)
        for m in (areaL, areaB):
            m.clear_updaters()
        self.clear(areaL, areaB, *self.notes, rt=0.5)
        self.notes = []

        # ----- 4. phép chiếu -----
        self.sec("project", "Ví dụ: chiếu lên đường y = 2x")
        run_both(np.eye(2), np.eye(2), 2.0)
        Q1 = np.array([1.0, 2.0]); Q2 = np.array([-2.0, 1.0])
        # đổi cơ sở hiển thị: khung dưới dùng cờ theo P2
        Fb2 = (np.linalg.inv(P2) @ Fpts.T).T
        stc = {"Fb": Fb2}
        flagB.clear_updaters()
        self.play(FadeOut(flagB), FadeOut(pb1), FadeOut(pb2), FadeOut(lb1), FadeOut(lb2), run_time=0.4)
        flagB = always_redraw(lambda: Polygon(*[PB.P(st["MB"] @ p) for p in stc["Fb"]], color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=2.5))
        ln = Line(PL.P(-2.5 * Q1 / 2.2), PL.P(2.5 * Q1 / 2.2), color=SOFT, stroke_width=3)
        pb1 = arrow(PL.P(0, 0), PL.P(Q1), MINT, 5, 0.14)
        pb2 = arrow(PL.P(0, 0), PL.P(Q2), ROSE, 5, 0.14)
        self.add(flagB)
        self.play(Create(ln), FadeIn(pb1), FadeIn(pb2), run_time=0.8)
        self.note("b₁ = (1, 2) nằm trên đường: giữ nguyên;  b₂ = (−2, 1) vuông góc: về 0", 0, ACC, 24, 1.5)
        run_both(PROJ, np.diag([1.0, 0.0]), 4.0)
        self.wait(1.0)
        self.note("[T]_B = diag(1, 0),   A = P [T]_B P⁻¹ = ⅕ [1 2; 2 4]", 1, MINT, 25, 3.0)
        self.note("det = 0, vết = 1: cờ bị ép xuống đường thẳng", 2, TXT, 25, 2.0)
        self.clear_notes(0.3)

        # ----- 5. phép phản xạ -----
        self.sec("reflect", "Ví dụ: phản xạ qua cùng đường y = 2x")
        run_both(np.eye(2), np.eye(2), 2.0)
        self.note("giữ b₁, đổi dấu b₂:  [T]_B = diag(1, −1)", 0, ACC, 25, 0.3)
        run_both(REFL, np.diag([1.0, -1.0]), 4.0)
        self.wait(1.0)
        self.note("A = ⅕ [−3 4; 4 3],  det = −1 (lật hướng),  vết = 0", 1, MINT, 25, 3.0)
        self.note("chữ F quay mặt ngược lại: đúng là một phản xạ", 2, TXT, 25, 2.5)
        self.clear_notes(0.3)
        run_both(np.eye(2), np.eye(2), 2.0)

        # ----- 6. luỹ thừa -----
        self.sec("power", "Luỹ thừa: A¹⁰ = P · diag(3¹⁰, 1) · P⁻¹")
        flagB.clear_updaters()
        self.play(FadeOut(flagB), FadeOut(ln), FadeOut(pb1), FadeOut(pb2), run_time=0.4)
        flagB = always_redraw(lambda: Polygon(*[PB.P(st["MB"] @ p) for p in Fb], color=ACC, fill_color=ACC, fill_opacity=0.35, stroke_width=2.5))
        self.add(flagB)
        self.note("trong cơ sở B, nhân thêm một lần A chỉ là nhân thêm diag(3, 1)", 0, ACC, 24, 0.3)
        run_both(A, D, 3.0)
        self.wait(0.8)
        self.clear_notes(0.3)
        self.note("vẽ (A/3)ᵏ cho vừa khung: phần theo b₁ giữ nguyên, phần theo b₂ co 3ᵏ lần", 0, MINT, 23, 0.3)
        for k in (2, 3, 4, 6):
            run_both(np.linalg.matrix_power(A / 3, k), np.linalg.matrix_power(D / 3, k), 2.6)
            self.wait(0.6)
        self.wait(1.0)
        self.note("cờ ép dần xuống đường y = x, hướng của b₁", 1, ACC, 26, 2.5)
        self.note("A¹⁰ = ½ [3¹⁰+1  3¹⁰−1; 3¹⁰−1  3¹⁰+1] = [29525 29524; 29524 29525]", 2, ACC, 23, 3.5)
        self.note("chỉ cần luỹ thừa hai số trên đường chéo, rồi đổi lại toạ độ", 3, TXT, 25, 3.0)
        self.clear_notes(0.3)
        run_both(np.eye(2), np.eye(2), 2.0)

        # ----- 7. mọi cơ sở đều cho ma trận đồng dạng -----
        self.sec("anybasis", "Cơ sở khác cho ma trận khác, nhưng vẫn đồng dạng")
        th = ValueTracker(0.0)

        def Bmat():
            ang = th.get_value()
            b1 = np.array([1.0, 1.0])
            b2 = (1 - ang) * np.array([1.0, -1.0]) + ang * np.array([1.0, 0.0])
            Pm = np.column_stack([b1, b2])
            return Pm
        live = live_text(lambda: "[T]_B = [ " + nf((np.linalg.inv(Bmat()) @ A @ Bmat())[0, 0]) + "  " + nf((np.linalg.inv(Bmat()) @ A @ Bmat())[0, 1]) + " ;  "
                         + nf((np.linalg.inv(Bmat()) @ A @ Bmat())[1, 0]) + "  " + nf((np.linalg.inv(Bmat()) @ A @ Bmat())[1, 1]) + " ]", READ_Y, 27, ACC)
        inv = live_text(lambda: f"vết = {nf(np.trace(np.linalg.inv(Bmat()) @ A @ Bmat()))}    det = {nf(np.linalg.det(np.linalg.inv(Bmat()) @ A @ Bmat()))}", READ2_Y, 28, MINT)
        b2a = always_redraw(lambda: arrow(PL.P(0, 0), PL.P(Bmat()[:, 1]), ROSE, 5, 0.14))
        b1a = arrow(PL.P(0, 0), PL.P(np.array([1.0, 1.0])), MINT, 5, 0.14)
        self.play(FadeIn(b1a), FadeIn(b2a), FadeIn(live), FadeIn(inv), run_time=0.8)
        self.note("quay b₂ từ (1, −1) sang (1, 0): ma trận trong cơ sở đổi theo", 2, TXT, 24, 0.3)
        self.sweep(th, 1.0, 6.0)
        self.wait(1.0)
        self.note("vết 4, định thức 3 luôn giữ nguyên; chỉ b₂ = (1, −1) cho đường chéo", 3, MINT, 24, 3.5)
        self.sweep(th, 0.0, 3.0)
        for m in (live, inv, b2a):
            m.clear_updaters()
        self.clear(live, inv, b1a, b2a, *self.notes, rt=0.5)
        self.notes = []

        # ----- 6b. chứng minh vết bằng tích hoán đổi -----
        self.sec("trace", "Vì sao vết không đổi: tr(XY) = tr(YX)")
        for m in (gridL, gridB, flagL, flagB):
            m.clear_updaters()
        self.clear(gridL, gridB, flagL, flagB, gL, gB, tl, tb, rt=0.5)
        X = np.linalg.inv(P)
        Y = A @ P
        MX = Mat(X, (-2.6, 3.0), 28, 0.9, 0.66, d=1)
        MY = Mat(Y, (0.3, 3.0), 28, 0.9, 0.66)
        dtx = T("·", 34, TXT).move_to([-1.15, 3.0, 0])
        self.show(MX, MY)
        self.play(FadeIn(dtx), run_time=0.3)
        self.note("X = P⁻¹ và Y = A·P:  X·Y = P⁻¹AP = diag(3, 1),  vết 4", 0, ACC, 25, 2.5)
        MXY = Mat(X @ Y, (-2.4, 0.8), 28, 0.9, 0.66)
        MYX = Mat(Y @ X, (2.0, 0.8), 28, 0.9, 0.66)
        self.show(MXY, MYX)
        self.note("đổi chỗ: Y·X = A·P·P⁻¹ = A = [2 1; 1 2], vết 2 + 2 = 4", 1, MINT, 25, 3.0)
        self.note("tích hai ma trận đổi thứ tự có thể khác, nhưng vết luôn bằng nhau", 2, TXT, 25, 3.0)
        assert abs(np.trace(X @ Y) - np.trace(Y @ X)) < 1e-12
        self.clear(MX.all(), MY.all(), dtx, MXY.all(), MYX.all(), *self.notes, rt=0.5)
        self.notes = []

        # ----- 8. ứng dụng: trục chính của ứng suất -----
        self.sec("stress", "Ứng dụng: trục chính của ứng suất trong tấm thép")
        S = np.array([[5.0, 2.0], [2.0, 2.0]])
        assert abs(np.linalg.eigvalsh(S)[1] - 6) < 1e-9 and abs(np.linalg.eigvalsh(S)[0] - 1) < 1e-9
        th0 = 0.5 * np.arctan2(2 * 2.0, 5.0 - 2.0)
        assert abs(np.degrees(th0) - 26.565) < 0.01
        pls = Plane2D((0, 3.8, 0), 0.75, 2.8)
        ggs = pls.static_grid(1.0, 0.1)
        ang = ValueTracker(0.0)

        def Rm(a_):
            return np.array([[np.cos(a_), -np.sin(a_)], [np.sin(a_), np.cos(a_)]])

        def Sth():
            R_ = Rm(ang.get_value())
            return R_.T @ S @ R_
        plate = always_redraw(lambda: Polygon(*[pls.P(Rm(ang.get_value()) @ np.array(p)) for p in [(-1.4, -1.0), (1.4, -1.0), (1.4, 1.0), (-1.4, 1.0)]],
                                              color=SOFT, fill_color=SOFT, fill_opacity=0.18, stroke_width=2.5))
        ax1 = always_redraw(lambda: arrow(pls.P(0, 0), pls.P(Rm(ang.get_value()) @ np.array([2.0, 0])), MINT, 6, 0.16))
        ax2 = always_redraw(lambda: arrow(pls.P(0, 0), pls.P(Rm(ang.get_value()) @ np.array([0, 1.8])), ROSE, 6, 0.16))
        ox, oy, W, H = -3.2, 0.5, 6.4, 2.6
        axc = VGroup(Line([ox, oy, 0], [ox + W, oy, 0], color=TXT, stroke_width=2), Line([ox, oy - H / 2, 0], [ox, oy + H / 2, 0], color=TXT, stroke_width=2))

        def pt(a_, v):
            return np.array([ox + W * a_ / (np.pi / 2), oy + H / 2 * v / 6.5, 0])

        def cv(i, j, col):
            return VMobject().set_points_as_corners([pt(a_, (Rm(a_).T @ S @ Rm(a_))[i, j]) for a_ in np.linspace(0, np.pi / 2, 70)]).set_stroke(col, 3)
        cs = VGroup(cv(0, 0, ACC), cv(1, 1, SOFT), cv(0, 1, ROSE))
        dd2 = always_redraw(lambda: VGroup(glow_dot(pt(ang.get_value(), Sth()[0, 0]), ACC), glow_dot(pt(ang.get_value(), Sth()[1, 1]), SOFT), glow_dot(pt(ang.get_value(), Sth()[0, 1]), ROSE)))
        lg = VGroup(T("σₓ'", 22, ACC).move_to([ox + 0.5, oy + 1.5, 0]), T("σᵧ'", 22, SOFT).move_to([ox + 1.3, oy + 1.5, 0]), T("τ'", 22, ROSE).move_to([ox + 2.1, oy + 1.5, 0]))
        self.play(FadeIn(ggs), FadeIn(plate), FadeIn(ax1), FadeIn(ax2), FadeIn(axc), Create(cs), FadeIn(lg), run_time=1.0)
        self.add(dd2)
        self.note("S = [5 2; 2 2]: ứng suất theo trục x, y (vết 7, định thức 6)", 4, TXT, 24, 0.3)
        lv2 = live_text(lambda: f"θ = {int(round(np.degrees(ang.get_value())))}°:  σ = {nf(Sth()[0, 0])},  σ' = {nf(Sth()[1, 1])},  τ = {nf(Sth()[0, 1])}", READ_Y, 27, ACC)
        self.play(FadeIn(lv2), run_time=0.4)
        self.sweep(ang, th0, 5.0)
        self.wait(1.2)
        self.note("tại 26,57°: τ = 0 và ứng suất là 6 và 1, chính là trị riêng", 5, MINT, 25, 3.0)
        self.sweep(ang, np.pi / 2, 4.5)
        self.note("vết σ + σ' luôn bằng 7, định thức 6: giống mọi ma trận đồng dạng", 6, TXT, 24, 3.0)
        for m in (plate, ax1, ax2, dd2, lv2):
            m.clear_updaters()
        self.clear(ggs, plate, ax1, ax2, axc, cs, dd2, lg, lv2, *self.notes, rt=0.5)
        self.notes = []

        # ----- câu đố -----
        q = self.puzzle("A = [4 1; 2 3], cơ sở B = {(1, 1), (1, −2)}.\nTính [T]_B = P⁻¹AP.\nĐối chiếu vết và định thức của hai ma trận.", y=-2.5)
        run_both(AQ, np.eye(2), 4.0)
        self.wait(1.0)
        run_both(np.eye(2), np.eye(2), 3.0)
        run_both(AQ, np.eye(2), 4.0)
        self.wait(2.0)
        for m in (gridL, gridB, flagL, flagB):
            m.clear_updaters()
        self.end()
