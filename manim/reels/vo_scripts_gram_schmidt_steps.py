"""Lời dẫn tiếng Việt cho reel gram-schmidt-steps (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/gram-schmidt-steps_beats.json (1080x1920, 30 fps, dài 185.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "gram-schmidt-steps"
VIDEO = "public/videos/reels/gram-schmidt-steps.mp4"
DURATION = 185.5

SEGMENTS = [
    (0.0, 'hook', 'Ba vectơ a một, a hai, a ba chĩa lệch nhau. Làm sao biến chúng thành ba vectơ vuông góc từng đôi?'),
    (7.7, 'step1', 'Bước một dễ nhất: a một dài căn hai, ta co nó lại cho dài đúng một. Đó là q một.'),
    (18.0, 'step2', 'Bước hai: chiếu a hai xuống q một, được cái bóng dài không phẩy bảy một. Trừ cái bóng đó đi, phần còn lại vuông góc với q một. Co nó về độ dài một, được q hai.'),
    (38.7, 'step3', 'Bước ba: a ba có bóng trên q một, và bóng trên q hai. Trừ lần lượt từng bóng. Phần dư đứng thẳng góc với cả mặt phẳng. Co về độ dài một, được q ba.'),
    (60.5, 'check', 'Giờ ba vectơ q vuông góc từng đôi, mỗi vectơ dài một. Xoay quanh để thấy rõ.'),
    (70.5, 'qr', 'Những con số vừa trừ không mất đi đâu. Xếp chúng lại thành ma trận tam giác trên R, và A bằng Q nhân R.'),
    (80.9, 'formulas', 'Tóm lại: trừ đi các hình chiếu lên những q đã có, rồi chuẩn hoá.'),
    (91.1, 'rebuild', 'Đọc ngược cột ba của R: lấy không phẩy bảy một q một, cộng không phẩy bốn một q hai, cộng một phẩy một lăm q ba, ta dựng lại đúng a ba. R tam giác trên vì a j chỉ dùng q một tới q j.'),
    (103.5, 'dependent', 'Nếu a ba bằng a một cộng a hai thì sao? Trừ hai phần chiếu, phần dư bằng không. Không chia được: các cột phụ thuộc, R có số không trên đường chéo.'),
    (119.5, 'lstsq', 'Giải A x xấp xỉ b bằng QR. Tính Q chuyển vị b, được hình chiếu p trên mặt phẳng. Rồi giải R x bằng Q chuyển vị b từ dưới lên: x hai bằng năm phần sáu, x một bằng một phần ba. Phần dư vuông góc mặt phẳng.'),
    (135.8, 'legendre', 'Cùng thuật toán cho hàm, với tích vô hướng là tích phân từ trừ một tới một. x đã vuông góc với một. Từ x bình phương trừ đi một phần ba: hai phần diện tích bù nhau. Từ x mũ ba trừ ba phần năm x. Đó là các đa thức Legendre.'),
    (158.4, 'approx', 'Có cơ sở trực giao rồi, xấp xỉ một hàm rất dễ: mỗi hệ số là tích vô hướng chia độ dài bình phương. Với trị tuyệt đối của x: hệ số của một là một phần hai, các hàm lẻ cho hệ số không, hệ số của p hai là mười lăm phần mười sáu.'),
    (170.7, 'puzzle', 'Câu đố: trong mặt phẳng, a một bằng ba, bốn, a hai bằng một, không. q một, q hai là gì, và R bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
