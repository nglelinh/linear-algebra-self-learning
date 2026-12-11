"""Lời dẫn tiếng Việt cho reel la_0803_linear_regression_poly_fit.py: Hồi quy tuyến tính và khớp đa thức."""

SEGMENTS = [
    (0.40, "Dữ liệu cong hình parabol hay dao động theo chu kỳ ngày đêm, liệu bộ máy hồi quy tuyến tính có khớp được không? Câu trả lời là hoàn toàn được!"),
    (4.60, "Phần một: bí quyết nằm ở tính tuyến tính theo tham số."),
    (9.50, "Dù đường cong y bằng x một cộng x hai t cộng x ba t bình phương là phi tuyến theo t, nó vẫn tuyến tính theo ba tham số cần tìm x một, x hai, x ba."),
    (22.00, "Chỉ cần ghép cột một, t và t bình phương vào ma trận thiết kế, parabol y bằng một phẩy mười lăm trừ không phẩy năm mươi lăm t cộng một phẩy hai mươi lăm t bình phương ôm sát bốn điểm dữ liệu, đẩy R bình phương lên tới không phẩy chín chín bốn."),
    (42.50, "Phần hai: khớp sóng tuần hoàn bằng hàm cos và sin."),
    (48.00, "Đưa các cột một, cos t và sin t vào ma trận thiết kế, tại bốn mốc cách đều nhau ba cột này còn đôi một trực giao hoàn hảo."),
    (62.00, "Nhờ vậy ta đọc ngay biên độ sóng y bằng một phẩy bảy mươi lăm cộng hai cos t cộng không phẩy năm sin t mà không hề tốn công khử Gauss."),
    (79.50, "Phần ba: hệ số xác định R bình phương đo điều gì?"),
    (85.50, "Theo định lý Pythagoras, tổng biến thiên quanh giá trị trung bình tách làm hai phần vuông góc: phần mô hình giải thích được màu xanh và phần dư màu đỏ."),
    (101.00, "R bình phương bằng một trừ tỷ số phần dư trên tổng biến thiên, nằm từ không đến một. Giá trị càng sát một, đường khớp càng bám sát tập dữ liệu."),
    (117.50, "Phần bốn: cảnh báo bẫy quá khớp khi tăng bậc đa thức quá đà."),
    (123.50, "Bậc một thì quá cứng nhắc, bậc ba bám mượt quy luật sóng thật. Nhưng khi ép lên bậc tám, đường cong đi qua mọi điểm với R bình phương bằng đúng một."),
    (138.00, "Cái giá phải trả là nó uốn lượn dữ dội giữa các điểm đo và dự báo cực kỳ tệ cho dữ liệu mới. Muốn chọn bậc chuẩn, ta phải kiểm tra trên dữ liệu tách riêng."),
    (155.50, "Phần năm: câu hỏi tự kiểm nhanh xem mô hình nào tuyến tính theo tham số a, b, c."),
    (161.50, "Mô hình một là tuyến tính vì các hàm phi tuyến lô garit và căn chỉ tác động lên t. Còn mô hình hai không tuyến tính vì tham số b và c bị kẹt bên trong hàm sin!"),
]
