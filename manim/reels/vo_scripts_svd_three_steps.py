"""Lời dẫn tiếng Việt cho reel svd-three-steps (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/svd-three-steps_beats.json (1080x1920, 30 fps, dài 187.4 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "svd-three-steps"
VIDEO = "public/videos/reels/svd-three-steps.mp4"
DURATION = 187.4

SEGMENTS = [
    (0.0, 'hook', 'Ma trận A bằng ba, không, bốn, năm biến đường tròn đơn vị thành một elip nghiêng. Làm sao tách nó thành các bước đơn giản?'),
    (10.6, 'find', 'Hai hướng vuông góc có ảnh cũng vuông góc: v một, v hai.'),
    (16.6, 'step1', 'Bước một: V chuyển vị quay âm bốn mươi lăm độ, đưa v một, v hai về hai trục toạ độ.'),
    (25.7, 'step2', 'Bước hai: xích ma co giãn dọc hai trục, hệ số khoảng sáu phẩy bảy và hai phẩy hai. Hình tròn thành elip.'),
    (35.8, 'step3', 'Bước ba: U quay khoảng bảy mươi hai độ, đưa hai trục elip về hướng u một, u hai.'),
    (45.9, 'replay', 'Xem lại ba bước: quay ngược về hình tròn, rồi tiến lại. Lưu ý: U, V chuyển vị trong bài học là phép phản xạ; ở đây đổi dấu một cột để thành phép quay, ảnh cuối như nhau.'),
    (62.5, 'formulas', 'Tóm lại: nửa trục elip là các giá trị kỳ dị. Hai cơ sở trực chuẩn: v ở đầu vào, u ở đầu ra.'),
    (73.7, 'stretch', 'Quét vectơ đơn vị x quanh đường tròn. Độ dài A x lớn nhất bằng xích ma một ở v một, nhỏ nhất bằng xích ma hai ở v hai.'),
    (96.9, 'ata', 'Tính xích ma: A chuyển vị A bằng hai lăm, hai mươi; hai mươi, hai lăm. Trị riêng bốn lăm và năm, nên xích ma là ba căn năm và căn năm. Định thức mười lăm bằng tích hai xích ma.'),
    (121.3, 'rank1', 'A là tổng hai ma trận hạng một. Cho xích ma hai về không: elip dẹt thành đoạn thẳng. Đó là xấp xỉ hạng một tốt nhất, ý tưởng của nén ảnh.'),
    (143.9, 'shear', 'Ví dụ hai: phép trượt một, một; không, một. Cũng là quay, co giãn, quay. Hai giá trị kỳ dị là tỉ lệ vàng và nghịch đảo của nó, tích bằng một.'),
    (171.6, 'puzzle', 'Câu đố: A bằng không, hai, trừ ba, không. Các giá trị kỳ dị bằng bao nhiêu, và ảnh của đường tròn đơn vị là gì? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
