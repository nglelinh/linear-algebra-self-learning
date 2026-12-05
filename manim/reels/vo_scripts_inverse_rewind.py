"""Lời dẫn tiếng Việt cho reel inverse-rewind (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/inverse-rewind_beats.json (1080x1920, 30 fps, dài 182.4 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "inverse-rewind"
VIDEO = "public/videos/reels/inverse-rewind.mp4"
DURATION = 182.4

SEGMENTS = [
    (0.0, 'hook', 'A biến dạng mặt phẳng. Chạy ngược được không?'),
    (4.8, 'forward', 'Chạy phim: A kéo từng điểm đi theo một vệt sáng. Ô vuông vàng méo đi, nhưng diện tích vẫn là một.'),
    (16.5, 'rewind', 'Giờ tua ngược. A nghịch đảo đưa từng điểm về đúng chỗ cũ, theo đúng vệt đã đi. A nghịch đảo nhân A bằng I: làm rồi tua lại thì như chưa làm gì.'),
    (28.9, 'columns', 'Cột của A nghịch đảo là gì? Là điểm mà A đưa tới e một, và điểm mà A đưa tới e hai. A nhân một, trừ một ra e một; A nhân trừ một, hai ra e hai.'),
    (45.1, 'squash', 'Giờ đổi A dần dần để định thức tiến về không. Lưới bẹp lại, còn các phần tử của A nghịch đảo phình to ra. Đến khi định thức bằng không, A nghịch đảo không còn tồn tại.'),
    (62.6, 'collide', 'Mặt phẳng bị ép thành một đường thẳng. Hai điểm khác nhau, không một và một trừ một, rơi vào cùng một chỗ, và cả đường đỏ rơi vào gốc.'),
    (75.3, 'try_rewind', 'Tua ngược thì điểm này phải về đâu? Có nhiều điểm gốc, nên không có cách chạy ngược.'),
    (84.0, 'formulas', 'Tóm lại: A nghịch đảo nhân A bằng I, công thức hai nhân hai chia cho định thức, và định thức bằng không thì không có nghịch đảo.'),
    (94.2, 'formula2', 'Ví dụ thứ hai: C quay và giãn căn hai lần, định thức bằng hai. Theo công thức, C nghịch đảo bằng một nửa của một, trừ một; một, một: quay ngược và co lại. Nhân lại được I.'),
    (107.2, 'gaussjordan', 'Gauss Jordan: viết A cạnh I. Lấy hàng một trừ hàng hai, rồi hàng hai trừ hàng một. Mỗi phép biến đổi hàng tua ngược một phần, lưới về lại ô vuông, và bên phải chính là A nghịch đảo.'),
    (123.9, 'solve', 'Giải A x bằng ba, hai: tua ngược điểm b. Nó trở về một, một, góc trên của ô vuông vàng. Kiểm tra: A nhân một, một bằng ba, hai.'),
    (137.1, 'order', 'Làm A trước rồi quay. Muốn tua ngược, phải bỏ phép quay trước, rồi mới bỏ A. Như mang tất rồi đi giày: cởi giày trước.'),
    (150.4, 'sensitive', 'Gần suy biến, định thức chỉ không phẩy không bốn. Cho b nhích một vòng tròn nhỏ, x chạy một vòng rất lớn. Định thức nhỏ thì nghịch đảo khuếch đại sai số.'),
    (163.3, 'puzzle', 'Câu đố: ma trận ba, một, k, hai. k bằng bao nhiêu thì không thể chạy phim ngược, và khi đó mặt phẳng bị ép lên đường nào? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
