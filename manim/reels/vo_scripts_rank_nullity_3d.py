"""Lời dẫn tiếng Việt cho reel rank-nullity-3d (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/rank-nullity-3d_beats.json (1080x1920, 30 fps, dài 187.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "rank-nullity-3d"
VIDEO = "public/videos/reels/rank-nullity-3d.mp4"
DURATION = 187.9

SEGMENTS = [
    (0.0, 'hook', 'T đưa không gian ba chiều xuống mặt phẳng: đẩy mỗi điểm dọc hướng một, một, một xuống mặt sàn.'),
    (9.5, 'kernel', 'Hạt nhân là những điểm bị ép về gốc: cả đường thẳng t nhân một, một, một. Hạt nhân có một chiều.'),
    (25.5, 'parallel', 'Mỗi đường thẳng song song với hạt nhân cũng bị ép, nhưng thành đúng một điểm của mặt phẳng, điểm nơi nó cắt mặt sàn.'),
    (42.8, 'squash', 'Giờ ép cả khối lập phương. Khối ba chiều trở thành một hình lục giác phẳng. Ảnh của T là cả mặt phẳng, hai chiều.'),
    (70.0, 'count', 'Đếm chiều: mất một, còn hai, tổng là ba, đúng bằng số chiều của không gian nguồn.'),
    (79.9, 'formulas', 'Đó là định lý hạng, số khuyết: số chiều hạt nhân cộng số chiều ảnh bằng n.'),
    (90.1, 'rref', 'Tìm hạt nhân bằng đại số: giải T v bằng không. Trụ ở cột x và y, z là biến tự do. Đặt z bằng t thì x và y cũng bằng t. Một biến tự do, nên hạt nhân một chiều.'),
    (104.5, 'columns', 'Ảnh của T là không gian sinh bởi các cột. Hai cột đầu đã phủ cả mặt phẳng, nên hạng bằng hai. Cộng cả ba cột thì quay về gốc: đó chính là vectơ một, một, một trong hạt nhân.'),
    (117.3, 'preimage', 'Giải T v bằng một, không phẩy năm. Ví dụ v bằng hai, một phẩy năm, một. Nhưng cả một đường thẳng cùng rơi vào điểm đó: nghiệm riêng cộng hạt nhân.'),
    (129.6, 'rank1', 'Một phép khác: chiếu lên đường một, một, một. Cả khối dồn thành một đoạn thẳng, ảnh một chiều. Hạt nhân là mặt phẳng x cộng y cộng z bằng không, hai chiều. Hai cộng một vẫn bằng ba.'),
    (147.9, 'rank3', 'Phép trượt có định thức một: khối lập phương thành khối hộp xiên, không bẹp. Hạt nhân chỉ có gốc, ảnh là cả không gian. Không cộng ba bằng ba.'),
    (160.0, 'summary', 'Tổng kết: ép xuống sàn, hạng hai cộng khuyết một; chiếu lên đường, một cộng hai; phép trượt, ba cộng không. Hệ năm ẩn hạng ba thì nghiệm có hai tham số tự do.'),
    (172.1, 'puzzle', 'Câu đố: T của x, y, z bằng x cộng y, y cộng z. Hạt nhân là đường thẳng nào, và ảnh có mấy chiều? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
