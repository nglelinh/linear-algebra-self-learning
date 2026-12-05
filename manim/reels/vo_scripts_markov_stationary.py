"""Lời dẫn tiếng Việt cho reel markov-stationary (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/markov-stationary_beats.json (1080x1920, 30 fps, dài 189.93 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "markov-stationary"
VIDEO = "public/videos/reels/markov-stationary.mp4"
DURATION = 189.93

SEGMENTS = [
    (0.0, 'hook', 'Thời tiết mỗi ngày: nắng hoặc mưa. Từ nắng, ngày mai nắng với xác suất không phẩy tám; từ mưa, không phẩy bốn.'),
    (8.6, 'bars', 'Hôm nay chắc chắn nắng. Mỗi ngày, nhân với P để có xác suất ngày sau. Các cột vàng là xác suất nắng; chúng tiến dần về hai phần ba.'),
    (25.0, 'two', 'Nếu bắt đầu từ mưa chắc chắn thì sao? Đường hồng đi lên, đường vàng đi xuống, và cả hai cùng tiến về hai phần ba.'),
    (35.6, 'error', 'Sai số co lại không phẩy bốn lần mỗi ngày: đó là trị riêng thứ hai.'),
    (41.8, 'fixed', 'Hai phần ba, một phần ba là điểm cố định: nhân với P vẫn giữ nguyên. Đó là vectơ riêng ứng với trị riêng một.'),
    (51.1, 'simulate', 'Mô phỏng một chuỗi sáu mươi ngày. Mỗi ô là một ngày. Tỷ lệ ngày nắng dao động lúc đầu, rồi ổn định quanh hai phần ba.'),
    (63.1, 'formulas', 'Tóm lại: phân phối dừng là vectơ riêng ứng với trị riêng một, tổng bằng một. Mọi điểm xuất phát đều dẫn tới nó.'),
    (74.3, 'eigen', 'Về hình học, phân phối nằm trên đoạn x một cộng x hai bằng một. Pi có trị riêng một; hướng một, trừ một có trị riêng không phẩy bốn. Mỗi ngày độ lệch co lại không phẩy bốn lần.'),
    (95.4, 'power', 'Luỹ thừa của P: sau mười ngày, hai cột như nhau và bằng pi. Thời tiết hôm nay không còn ảnh hưởng.'),
    (115.1, 'general', 'Chuỗi hai trạng thái tổng quát: pi bằng b, a chia a cộng b. Kéo a và b để xem pi thay đổi.'),
    (137.9, 'periodic', 'Phản ví dụ: ma trận đổi chỗ. Phân phối dao động mãi vì có trị riêng trừ một. Chuỗi chính quy thì luôn hội tụ.'),
    (154.3, 'walk', 'Bước ngẫu nhiên trên đường một, hai, ba: pi tỉ lệ với bậc, bằng một phần tư, một phần hai, một phần tư. Tần suất ghé thăm tiến về pi.'),
    (174.13, 'puzzle', 'Câu đố: P bằng không phẩy năm, không phẩy ba; không phẩy năm, không phẩy bảy. Phân phối dừng là gì, trị riêng thứ hai bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
