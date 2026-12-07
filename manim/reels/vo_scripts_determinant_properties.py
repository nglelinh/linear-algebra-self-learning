"""Lời dẫn tiếng Việt cho reel determinant-properties (bản phát hành đầu im lặng).
Mốc thời gian (giây) lấy từ _parts/determinant-properties_beats.json (1080x1920, 30 fps, dài 185.9 s).
Mỗi đoạn phải đọc xong trước mốc kế tiếp; nếu dài hơn thì kéo dài cảnh rồi render lại (không tăng tốc giọng).
Dùng với skill course-manim-voice (synth_segment -> build_vo_track -> mux), giọng Algenib."""

SLUG = "determinant-properties"
VIDEO = "public/videos/reels/determinant-properties.mp4"
DURATION = 185.9

SEGMENTS = [
    (0.0, 'hook', 'Hai hàng của A dựng một hình bình hành, diện tích bằng trị tuyệt đối định thức. Hỏi: biến đổi hàng làm định thức thay đổi thế nào?'),
    (9.9, 'scale', 'Nhân một hàng với c: đáy giữ nguyên, chiều cao gấp c lần, định thức nhân c. Nhân hàng hai với hai, định thức từ bốn thành tám. Nhân không phẩy năm, còn hai. Nhân trừ một, hình bình hành lật sang phía bên kia, định thức đổi dấu, thành trừ bốn.'),
    (36.3, 'shear', 'Cộng k lần hàng một vào hàng hai: đỉnh trượt song song với đáy. Đáy và chiều cao đều giữ nguyên, nên diện tích và dấu giữ nguyên. Phép này không làm đổi định thức.'),
    (54.2, 'swap', 'Đổi chỗ hai hàng: hai mũi tên nội suy cho nhau. Giữa chừng hai hàng bằng nhau, hình bình hành bẹp, định thức bằng không. Đổi xong, định thức đổi dấu. Hệ quả: hai hàng bằng nhau thì định thức bằng không.'),
    (70.9, 'linear', 'Định thức tuyến tính theo từng hàng. Khoảng cách tới đường của hàng hai cộng được, đáy giữ nguyên, nên diện tích cộng được. Định thức của a cộng b bằng tổng hai định thức.'),
    (85.9, 'triangular', 'Với ma trận tam giác, hàng một nằm trên trục x, hàng hai chỉ trượt ngang, chiều cao không đổi. Định thức là tích các phần tử trên đường chéo. Với cấp ba: hai nhân ba nhân trừ một bằng trừ sáu.'),
    (105.7, 'gauss', 'Tính định thức bằng khử Gauss. Rút nhân tử ba ở hàng một. Trừ hàng, định thức không đổi. Được ma trận tam giác trên: ba nhân một nhân trừ hai nhân trừ ba phẩy năm, bằng hai mươi mốt.'),
    (123.3, 'singular', 'Khi hai hàng cùng phương, hình bình hành bẹp thành đoạn thẳng, định thức bằng không. Mỗi lần hai hàng thẳng hàng, định thức đi qua không rồi đổi dấu. Định thức khác không tương đương với các hàng độc lập, tương đương với A khả nghịch.'),
    (146.7, 'cost', 'Vì sao dùng khử Gauss. Khai triển theo định nghĩa có n giai thừa số hạng, còn khử Gauss chỉ cần khoảng n lập phương chia ba phép nhân. Với n bằng hai mươi: hơn hai nhân mười mũ mười tám số hạng so với khoảng hai nghìn bảy trăm phép nhân.'),
    (163.1, 'puzzle', 'Câu đố: biết định thức của A bằng năm, A cấp ba. Tính định thức của hai A và của trừ A. Đổi chỗ hàng một và hàng ba thì định thức bằng bao nhiêu? Bình luận nhé.'),
]

if __name__ == "__main__":
    for i, (t, k, s) in enumerate(SEGMENTS):
        nxt = SEGMENTS[i + 1][0] if i + 1 < len(SEGMENTS) else DURATION
        print(f"{t:6.1f}-{nxt:6.1f}  {k:14s} {len(s.split()):3d} từ")
