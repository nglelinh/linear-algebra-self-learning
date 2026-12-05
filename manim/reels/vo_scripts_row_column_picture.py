"""Lời dẫn tiếng Việt cho reel row-column-picture (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/row-column-picture_beats.json (1080x1920, 30 fps, dài 183.5 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "row-column-picture"
VIDEO = "public/videos/reels/row-column-picture.mp4"
DURATION = 183.5

SEGMENTS = [
    (0.0, 'hook', 'Hai phương trình, hai ẩn. Tìm x và y thoả cả hai.'),
    (5.2, 'row1', 'Cách nhìn hàng: mỗi phương trình là một đường thẳng.'),
    (9.8, 'row2', 'Và đây là x cộng y bằng năm.'),
    (13.8, 'search', 'Đi dọc đường thứ nhất và theo dõi x cộng y. Khi nó chạm đúng năm, ta đứng ở giao điểm: x bằng hai, y bằng ba.'),
    (28.0, 'column', 'Cách nhìn thứ hai: theo cột, vế phải là điểm b.'),
    (31.7, 'combine', 'Lấy hai lần cột một, cộng ba lần cột hai, ta tới đúng b. Cùng một nghiệm, nhưng giờ là toạ độ của b trong lưới do hai cột dựng nên.'),
    (44.8, 'move_b', 'Cho b chạy đi đâu cũng được, ta luôn tìm được x và y tương ứng.'),
    (59.4, 'singular_row', 'Nhưng nếu đường thứ hai quay dần cho song song với đường thứ nhất? Giao điểm chạy ra xa mãi, rồi biến mất: hệ vô nghiệm.'),
    (75.5, 'singular_col', 'Theo cách nhìn cột, hai cột giờ cùng phương. Mọi tổ hợp chỉ nằm trên một đường thẳng, không bao giờ với tới b.'),
    (84.3, 'formulas', 'Hai cách nhìn của cùng một phương trình A x bằng b. Khi định thức bằng không, cả hai cùng suy biến.'),
    (93.9, 'elim_row', 'Khử Gauss nhìn theo hàng. Lấy hàng hai trừ một nửa hàng một: x biến mất, đường hai quay quanh nghiệm thành nằm ngang, y bằng ba. Thế ngược, đường một thành thẳng đứng, x bằng hai. Giao điểm không hề dời.'),
    (110.6, 'elim_col', 'Cùng phép khử nhìn theo cột. Hai cột và vế phải đổi, nhưng hệ số hai và ba vẫn giữ nguyên. Sau khử, thành phần thứ hai chỉ còn một ẩn y.'),
    (123.0, 'cramer', 'Quy tắc Cramer. Hai cột dựng hình bình hành diện tích ba, chính là định thức. Thay cột một bằng b, diện tích sáu, nên x bằng hai. Thay cột hai bằng b, diện tích chín, nên y bằng ba.'),
    (135.8, 'third', 'Thêm phương trình thứ ba. Nếu đường thứ ba đi qua hai, ba thì hệ vẫn có nghiệm. Đổi vế phải, ba đường tạo thành tam giác, không còn điểm chung. Theo cột, b nằm ngoài mặt phẳng của hai cột.'),
    (150.4, 'inverse', 'Cách nhìn thứ ba: x bằng A nghịch đảo nhân b. A nghịch đảo là một phần ba của một, một; trừ một, hai. Điểm một, năm chạy về đúng hai, ba. Chỉ có khi định thức khác không.'),
    (163.5, 'puzzle', 'Câu đố: x cộng hai y bằng ba, hai x cộng bốn y bằng k. k bằng bao nhiêu thì hệ có vô số nghiệm?'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
