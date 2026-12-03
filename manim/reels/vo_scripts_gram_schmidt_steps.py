"""Lời dẫn tiếng Việt cho reel gram-schmidt-steps (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/gram-schmidt-steps_beats.json (1080x1920, 30 fps, dài 105.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "gram-schmidt-steps"
VIDEO = "public/videos/reels/gram-schmidt-steps.mp4"
DURATION = 105.9

SEGMENTS = [
    (0.0, 'hook', 'Ba vectơ a một, a hai, a ba chĩa lệch nhau. Làm sao biến chúng thành ba vectơ vuông góc từng đôi?'),
    (7.7, 'step1', 'Bước một dễ nhất: a một dài căn hai, ta co nó lại cho dài đúng một. Đó là q một.'),
    (18.0, 'step2', 'Bước hai: chiếu a hai xuống q một, được cái bóng dài không phẩy bảy một. Trừ cái bóng đó đi, phần còn lại vuông góc với q một. Co nó về độ dài một, được q hai.'),
    (38.7, 'step3', 'Bước ba: a ba có bóng trên q một, và bóng trên q hai. Trừ lần lượt từng bóng. Phần dư đứng thẳng góc với cả mặt phẳng. Co về độ dài một, được q ba.'),
    (60.5, 'check', 'Giờ ba vectơ q vuông góc từng đôi, mỗi vectơ dài một. Xoay quanh để thấy rõ.'),
    (70.5, 'qr', 'Những con số vừa trừ không mất đi đâu. Xếp chúng lại thành ma trận tam giác trên R, và A bằng Q nhân R.'),
    (80.9, 'formulas', 'Tóm lại: trừ đi các hình chiếu lên những q đã có, rồi chuẩn hoá.'),
    (91.1, 'puzzle', 'Câu đố: trong mặt phẳng, a một bằng ba, bốn, a hai bằng một, không. q một, q hai là gì, và R bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
