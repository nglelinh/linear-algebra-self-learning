"""rkit.py - bộ dựng nhanh cho reel Đại số tuyến tính (trên nền la_theme).
ReelScene: tiêu đề + chú thích + dòng ghi chú; Mat: ma trận bằng Text; nf: số kiểu Việt (dấu phẩy, dấu trừ −)."""
from la_theme import *


def nf(x, d=2):
    x = float(x)
    if abs(x) < 0.5 * 10 ** -d:
        x = 0.0
    if abs(x - round(x)) < 1e-9:
        s = str(int(round(x)))
    else:
        s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


def T(s, size=30, color=TXT):
    return Text(s, font=FONT, font_size=size, color=color)


class Mat:
    """Ma trận hiển thị bằng Text: self.e[i][j] là Text của phần tử; ngoặc vẽ bằng Line (self.br).
    Không phải VGroup: dùng M.all() để lấy nhóm hiện tại (kể cả sau khi thay phần tử bằng set())."""

    def __init__(self, M, c=(0, 0), size=34, cw=1.15, rh=0.62, color=TXT, fmt=None, d=2):
        M = np.asarray(M)
        self.n, self.m = M.shape
        self.c, self.size, self.cw, self.rh, self.color, self.d = np.array([c[0], c[1], 0.0]), size, cw, rh, color, d
        self.fmt = fmt or (lambda v: nf(v, d))
        self.e = [[T(self.fmt(M[i, j]), size, color).move_to(self.pos(i, j)) for j in range(self.m)]
                  for i in range(self.n)]
        w, h = self.m * cw / 2 + 0.12, self.n * rh / 2 + 0.05
        x0, y0 = self.c[0], self.c[1]
        self.br = VGroup()
        for s in (-1, 1):
            xs = x0 + s * w
            self.br.add(Line([xs, y0 + h, 0], [xs, y0 - h, 0], stroke_width=3, color=SOFT))
            self.br.add(Line([xs, y0 + h, 0], [xs - s * 0.14, y0 + h, 0], stroke_width=3, color=SOFT))
            self.br.add(Line([xs, y0 - h, 0], [xs - s * 0.14, y0 - h, 0], stroke_width=3, color=SOFT))

    def pos(self, i, j):
        return self.c + np.array([(j - (self.m - 1) / 2) * self.cw, ((self.n - 1) / 2 - i) * self.rh, 0.0])

    def make(self, i, j, v, color=None):
        return T(self.fmt(v), self.size, color or self.color).move_to(self.pos(i, j))

    def all(self):
        return VGroup(*[x for r in self.e for x in r], *self.br)

    def row(self, i):
        return VGroup(*self.e[i])

    def col(self, j):
        return VGroup(*[self.e[i][j] for i in range(self.n)])

    def set(self, i, j, v, color=None):
        """Animation thay phần tử (i, j) bằng giá trị mới."""
        new = self.make(i, j, v, color)
        old = self.e[i][j]
        self.e[i][j] = new
        return ReplacementTransform(old, new)

    def box(self, rows=None, cols=None, color=ACC, buff=0.1):
        ms = [self.e[i][j] for i in (rows if rows is not None else range(self.n))
              for j in (cols if cols is not None else range(self.m))]
        return SurroundingRectangle(VGroup(*ms), buff=buff, color=color, stroke_width=3, corner_radius=0.08)


class ReelScene(Scene):
    SLUG = "x"
    TITLE = "x"

    def begin(self, size=46):
        self.bt = Beats(self, self.SLUG)
        self.add(background())
        self.ttl = title(self.TITLE, size)
        self.add(self.ttl)
        self.cap = None
        self.notes = []
        return self.bt

    def sec(self, key, text, color=SOFT):
        self.bt.mark(key)
        new = caption(text, color=color)
        if self.cap is None:
            self.play(FadeIn(new), run_time=0.5)
        else:
            self.play(ReplacementTransform(self.cap, new), run_time=0.5)
        self.cap = new

    def note(self, text, k=0, color=ACC, size=26, hold=2.0, y0=READ_Y, dy=0.62):
        o = readout(text, y0 - dy * k, size, color)
        self.play(FadeIn(o, shift=DOWN * 0.1), run_time=0.4)
        self.notes.append(o)
        if hold:
            self.wait(hold)
        return o

    def show(self, *Ms, rt=0.6):
        self.play(*[FadeIn(M.all() if isinstance(M, Mat) else M) for M in Ms], run_time=rt)

    def hide(self, *Ms, rt=0.5):
        self.play(*[FadeOut(M.all() if isinstance(M, Mat) else M) for M in Ms], run_time=rt)

    def clear_notes(self, rt=0.4):
        if self.notes:
            self.play(FadeOut(VGroup(*self.notes)), run_time=rt)
            self.notes = []

    def clear(self, *ms, rt=0.5):
        ms = [m for m in ms if m is not None]
        if ms:
            self.play(FadeOut(Group(*ms)), run_time=rt)

    def sweep(self, tr, val, T_, rf=None):
        self.play(tr.animate.set_value(val), run_time=T_, rate_func=rf or smooth)

    def puzzle(self, text, hold=14.0, y=-2.6):
        self.bt.mark("puzzle")
        q = fit(Text(text, font=FONT, font_size=30, color=TXT, line_spacing=1.25), 8.2).move_to([0, y, 0])
        new = caption("Câu đố cho bạn", color=ACC)
        self.play(ReplacementTransform(self.cap, new), FadeIn(q), run_time=0.8)
        self.cap = new
        return q

    def end(self, T_=0.0):
        if T_:
            self.wait(T_)
        self.bt.save()
