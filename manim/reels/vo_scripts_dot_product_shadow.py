"""Lời dẫn tiếng Việt cho reel dot-product-shadow (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/dot-product-shadow_beats.json (1080x1920, 30 fps, dài 186.8 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "dot-product-shadow"
VIDEO = "public/videos/reels/dot-product-shadow.mp4"
DURATION = 186.8

SEGMENTS = [
    (0.0, 'hook', 'Tích vô hướng a chấm b chỉ là một con số. Vậy nó đo cái gì?'),
    (7.5, 'light', 'Chiếu đèn vuông góc với a: b in bóng lên a. Bóng dài hai, a dài ba, ba nhân hai bằng sáu.'),
    (16.8, 'rotate', 'Giờ quay b. Bóng ngắn dần, và đồ thị bên dưới vẽ a chấm b theo góc. Đến chín mươi độ, bóng biến mất: a chấm b bằng không, hai vectơ vuông góc.'),
    (29.2, 'obtuse', 'Quay tiếp quá chín mươi độ, bóng rơi sang phía ngược với a, nên tích vô hướng thành số âm. Ở một trăm tám mươi độ, nó âm nhiều nhất.'),
    (48.7, 'length', 'Giữ nguyên góc sáu mươi độ, kéo dài b. Bóng dài ra đúng theo tỉ lệ, tích vô hướng cũng vậy.'),
    (59.8, 'tilt', 'Nghiêng cả a đi. Tính theo toạ độ, a một b một cộng a hai b hai, và tính bằng độ dài a nhân bóng, hai con số luôn trùng nhau.'),
    (82.0, 'formulas', 'Tóm lại: tổng các tích toạ độ, bằng hai độ dài nhân cos góc, và bằng không khi vuông góc.'),
    (90.2, 'angle', 'Từ tích vô hướng ra góc. Hai độ dài đều là căn năm, tích vô hướng bằng bốn. Cos theta bằng bốn phần năm, theta khoảng ba mươi bảy độ.'),
    (100.5, 'projvec', 'Cái bóng thành vectơ: p bằng a chấm b chia a chấm a, nhân a, được một phẩy sáu, không phẩy tám. Phần còn lại vuông góc với a.'),
    (110.6, 'cauchy', 'Quay b một vòng. Tích vô hướng dao động giữa trừ năm và năm, không bao giờ vượt tích hai độ dài. Bằng nhau chỉ khi b cùng phương với a.'),
    (124.2, 'levels', 'Mọi x có cùng a chấm x bằng c nằm trên một đường thẳng vuông góc với a. Cho c tăng dần, đường trượt theo hướng a. Đó là phương trình hai x cộng y bằng c, với a là pháp tuyến.'),
    (139.2, 'matvec', 'Nhân ma trận với vectơ: mỗi hàng cho một tích vô hướng. Hàng một chấm b bằng bốn, hàng hai chấm b bằng năm. Mỗi số là độ dài hàng nhân bóng.'),
    (149.9, 'work', 'Trong vật lý, công bằng lực nhân vô hướng quãng đường: chỉ phần lực dọc đường đi mới sinh công. Lực vuông góc thì công bằng không. Và hai, một nhân trừ một, hai bằng không: vuông góc mà không cần đo góc.'),
    (164.3, 'puzzle', 'Câu đố: a bằng một phẩy hai, một phẩy sáu, b dài hai phẩy năm. Hướng nào của b cho a chấm b lớn nhất, và lớn nhất bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
