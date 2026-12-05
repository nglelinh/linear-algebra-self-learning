"""Lời dẫn tiếng Việt cho reel pagerank-bubbles (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/pagerank-bubbles_beats.json (1080x1920, 30 fps, dài 183.83 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "pagerank-bubbles"
VIDEO = "public/videos/reels/pagerank-bubbles.mp4"
DURATION = 183.83

SEGMENTS = [
    (0.0, 'hook', 'Bốn trang web và các liên kết. Trang nào quan trọng nhất? Đếm liên kết trỏ vào thì trang ba thắng.'),
    (9.1, 'surfer', 'Hình dung người lướt web: mỗi bước bấm một liên kết ra, chọn ngẫu nhiên. Hạng của trang là tỷ lệ thời gian ở trang đó về lâu dài.'),
    (19.2, 'matrix', 'Ma trận liên kết M: mỗi cột chia đều cho các liên kết ra của trang đó.'),
    (25.6, 'bubbles', 'Lặp r bằng G r, với alpha không phẩy tám lăm. Bong bóng và cột co giãn theo hạng. Sau vài bước: trang ba đứng đầu, trang một gần bằng.'),
    (43.6, 'damping', 'Vì sao cần alpha: với xác suất một trừ alpha, người lướt thỉnh thoảng nhảy tới một trang bất kỳ. Nhờ vậy trang bốn vẫn có hạng nhỏ, và kết quả là duy nhất.'),
    (55.2, 'formulas', 'Tóm lại: PageRank là phân phối dừng của ma trận Google, tính bằng lặp luỹ thừa.'),
    (66.4, 'iters', 'Bảng các vòng lặp luỹ thừa từ r không bằng một phần tư. Trang ba dao động rồi ổn định; trang bốn giữ không phẩy không ba tám. Bốn đường cùng tiến về PageRank.'),
    (90.73, 'prestige', 'Vì sao trang một gần bằng trang ba? Trang ba chỉ có một liên kết ra, trỏ tới trang một, nên dồn toàn bộ uy tín cho trang một. Trang bốn không có liên kết vào.'),
    (113.03, 'sim', 'Mô phỏng người lướt web bốn trăm bước theo G. Tỷ lệ thời gian ở mỗi trang tiến về vạch PageRank.'),
    (135.13, 'alpha', 'Thay đổi alpha. Alpha nhỏ thì các trang gần bằng nhau. Alpha tiến tới một thì trang bốn về không. Google chọn không phẩy tám lăm. Chỉ cần nhân với ma trận thưa M.'),
    (168.03, 'puzzle', 'Câu đố: nếu bỏ phần nhảy ngẫu nhiên, trang bốn có hạng bao nhiêu? Vì sao cần alpha nhỏ hơn một? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
