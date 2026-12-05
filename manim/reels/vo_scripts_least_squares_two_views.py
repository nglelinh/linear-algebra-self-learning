"""Lời dẫn tiếng Việt cho reel least-squares-two-views (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/least-squares-two-views_beats.json (1080x1920, 30 fps, dài 186.6 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "least-squares-two-views"
VIDEO = "public/videos/reels/least-squares-two-views.mp4"
DURATION = 186.6

SEGMENTS = [
    (0.0, 'hook', 'Bốn điểm không thẳng hàng. Không đường thẳng nào đi qua cả bốn. Vậy đường nào gần nhất?'),
    (6.8, 'residuals', 'Thử một đường. Đo khoảng hở theo chiều dọc tới từng điểm, rồi bình phương mỗi khoảng hở thành một hình vuông. Tổng diện tích là tám phẩy hai sáu.'),
    (19.0, 'slide', 'Trượt đường thẳng. Các hình vuông co lại, tổng giảm dần, và dừng ở không phẩy bảy.'),
    (35.4, 'vector', 'Giờ nhìn theo cách khác. Bốn số y ghép thành một vectơ b trong R bốn. Mỗi đường thẳng ứng với một điểm A x trên mặt phẳng cột. Khoảng cách từ b tới A x chính là căn của tổng bình phương.'),
    (53.1, 'perp', 'Ngắn nhất khi phần dư b trừ A x mũ vuông góc với mặt phẳng. Phương trình chuẩn cho đường y bằng không phẩy chín cộng không phẩy chín t.'),
    (62.6, 'trial', 'Thử đường khác: y bằng ba trừ không phẩy ba t. A chuyển vị nhân phần dư khác không, nên chưa vuông góc. Quay lại đường tốt nhất, phần dư lại vuông góc.'),
    (76.3, 'outlier', 'Kéo điểm cuối lên tám. Đường thẳng bị kéo theo, độ dốc thành hai phẩy một. Bình phương phạt rất nặng một khoảng hở lớn.'),
    (92.7, 'formulas', 'Tóm lại: làm tổng bình phương nhỏ nhất cũng là chiếu b xuống không gian cột.'),
    (102.9, 'residvec', 'Đưa điểm cuối về bốn và nhìn vectơ phần dư. Nhân với từng cột của A đều ra không: đó chính là vuông góc. Bình phương độ dài là không phẩy bảy.'),
    (117.9, 'centroid', 'Vì tổng phần dư bằng không, đường tốt nhất luôn đi qua điểm trung bình một phẩy năm, hai phẩy hai lăm. Xoay đường quanh điểm đó: tổng bình phương chỉ tăng lên.'),
    (130.9, 'solve', 'Giải hệ phương trình chuẩn bằng tay: nhân phương trình đầu với một phẩy năm, trừ đi, được d bằng không phẩy chín, rồi c cũng bằng không phẩy chín.'),
    (143.5, 'pmat', 'Gộp cả quá trình vào ma trận chiếu P. P nhân b ra đúng bốn điểm trên đường thẳng, và P bình phương bằng P.'),
    (154.2, 'parabola', 'Thêm cột t bình phương vào A, ta khớp được một parabol. Không gian cột lớn hơn nên b gần hơn: tổng bình phương giảm từ không phẩy bảy xuống không phẩy bốn lăm.'),
    (170.8, 'puzzle', 'Câu đố: ba điểm không không, một một, hai một. Đường thẳng bình phương tối thiểu là gì? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
