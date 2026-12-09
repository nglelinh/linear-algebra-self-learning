"""Lời dẫn tiếng Việt cho reel la_0804_qr_least_squares.py: Bình phương tối thiểu bằng QR."""

SEGMENTS = [
    (0.40, "Cùng một bài toán bình phương tối thiểu trên máy tính 64-bit, tại sao giải bằng phương trình chuẩn có thể sai bét trong khi phân rã Q R vẫn chính xác tới sáu chữ số?"),
    (4.60, "Phần một: cái giá của việc lập tích A chuyển vị A."),
    (9.50, "Máy tính 64-bit chỉ lưu được khoảng mười sáu chữ số thập phân chính xác. Khi lập A chuyển vị A, số điều kiện bị bình phương lên, khiến ta mất gấp đôi số chữ số đúng."),
    (22.50, "Khi số điều kiện của A chạm mốc mười mũ mười, phương trình Q R vẫn giữ lại được sáu chữ số đúng, còn phương trình chuẩn mất sạch toàn bộ độ chính xác và sụp đổ hoàn toàn."),
    (42.50, "Phần hai: rút gọn trực tiếp từ phương trình chuẩn sang R x mũ bằng Q chuyển vị b."),
    (48.00, "Thay A bằng Q nhân R vào phương trình chuẩn và tận dụng tính trực chuẩn Q chuyển vị nhân Q bằng ma trận đơn vị."),
    (63.00, "Khử tiếp R chuyển vị khả nghịch ở hai vế, ta thu được ngay hệ tam giác trên R x mũ bằng Q chuyển vị b mà không bao giờ phải đụng tới ma trận A chuyển vị A."),
    (79.50, "Phần ba: giải thế ngược và tính sai số tức thì bằng Pythagoras."),
    (85.50, "Với hệ tam giác trên, ta giải ngược từ dòng dưới lên cho ngay x hai bằng một phần ba và x một bằng một phần ba."),
    (100.50, "Thậm chí không cần nhân A x mũ: vì Q bảo toàn độ dài, bình phương sai số bằng đúng bình phương chuẩn của b trừ bình phương chuẩn của Q chuyển vị b, ra ngay một phần ba."),
    (117.50, "Phần bốn: mẹo dịch tâm dữ liệu để cứu số điều kiện."),
    (123.50, "Nếu đo tại t bằng năm trăm, năm trăm lẻ một, năm trăm lẻ hai, hai cột của ma trận thiết kế gần như song song với góc kẹp cực nhỏ."),
    (138.00, "Chỉ cần đổi biến dịch về tâm s bằng t trừ năm trăm lẻ một, góc giữa hai cột lập tức mở tung thành chín mươi độ trực giao hoàn hảo, giải cực kỳ ổn định."),
    (155.50, "Phần năm: câu hỏi tự kiểm với ma trận có số điều kiện mười mũ sáu."),
    (161.50, "Giải bằng Q R chỉ mất khoảng sáu chữ số nên còn tới mười chữ số đúng. Còn phương trình chuẩn có số điều kiện mười mũ mười hai, mất tới mười hai chữ số và chỉ còn vỏn vẹn bốn chữ số!"),
]
