"""Lời dẫn tiếng Việt cho reel inverse-rewind (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/inverse-rewind_beats.json (1080x1920, 30 fps, dài 113.3 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "inverse-rewind"
VIDEO = "public/videos/reels/inverse-rewind.mp4"
DURATION = 113.3

SEGMENTS = [
    (0.0, 'hook', 'A biến dạng mặt phẳng. Chạy ngược được không?'),
    (4.8, 'forward', 'Chạy phim: A kéo từng điểm đi theo một vệt sáng. Ô vuông vàng méo đi, nhưng diện tích vẫn là một.'),
    (16.5, 'rewind', 'Giờ tua ngược. A nghịch đảo đưa từng điểm về đúng chỗ cũ, theo đúng vệt đã đi. A nghịch đảo nhân A bằng I: làm rồi tua lại thì như chưa làm gì.'),
    (28.9, 'columns', 'Cột của A nghịch đảo là gì? Là điểm mà A đưa tới e một, và điểm mà A đưa tới e hai. A nhân một, trừ một ra e một; A nhân trừ một, hai ra e hai.'),
    (45.1, 'squash', 'Giờ đổi A dần dần để định thức tiến về không. Lưới bẹp lại, còn các phần tử của A nghịch đảo phình to ra. Đến khi định thức bằng không, A nghịch đảo không còn tồn tại.'),
    (62.6, 'collide', 'Mặt phẳng bị ép thành một đường thẳng. Hai điểm khác nhau, không một và một trừ một, rơi vào cùng một chỗ, và cả đường đỏ rơi vào gốc.'),
    (75.3, 'try_rewind', 'Tua ngược thì điểm này phải về đâu? Có nhiều điểm gốc, nên không có cách chạy ngược.'),
    (84.0, 'formulas', 'Tóm lại: A nghịch đảo nhân A bằng I, công thức hai nhân hai chia cho định thức, và định thức bằng không thì không có nghịch đảo.'),
    (94.2, 'puzzle', 'Câu đố: ma trận ba, một, k, hai. k bằng bao nhiêu thì không thể chạy phim ngược, và khi đó mặt phẳng bị ép lên đường nào? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
