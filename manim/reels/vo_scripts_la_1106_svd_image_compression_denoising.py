"""Lời dẫn tiếng Việt cho reel la_1106_svd_image_compression_denoising.py: Nén ảnh và khử nhiễu bằng SVD."""

SEGMENTS = [
    (0.40, "Chỉ giữ lại vài giá trị kỳ dị đầu tiên của một bức ảnh không chỉ giúp nén dung lượng gấp năm lần, mà còn tự động gột sạch nhiễu ngẫu nhiên!"),
    (4.60, "Phần một: nén ảnh xám bằng xấp xỉ hạng k."),
    (10.00, "Mỗi bức ảnh xám thực chất là một ma trận điểm ảnh. Ảnh tự nhiên có nhiều vùng trơn và cạnh lặp, nên các giá trị kỳ dị giảm rất nhanh."),
    (22.50, "Với ảnh năm trăm mười hai nhân năm trăm mười hai, giữ hạng năm mươi chỉ tốn khoảng mười chín phẩy sáu phần trăm dung lượng gốc mà ảnh tái tạo vẫn sắc nét."),
    (43.00, "Phần hai: tại sao cắt cụt SVD lại khử được nhiễu?"),
    (49.00, "Vì nhiễu trắng ngẫu nhiên không có cấu trúc, năng lượng của nó trải đều trên mọi hướng và nằm phẳng bên dưới ngưỡng s nhân căn m cộng căn n."),
    (64.50, "Ngược lại, tín hiệu thật có cấu trúc nên tập trung vọt hẳn lên ở vài giá trị kỳ dị đầu tiên. Cắt bỏ phần đuôi bên dưới ngưỡng là ta cắt đúng phần nhiễu!"),
    (82.00, "Phần ba: quan sát phép khử nhiễu trực quan trên lưới điểm ảnh."),
    (88.00, "Bắt đầu từ ma trận bị nhiễu lốm đốm, khi ta cắt cụt và chỉ giữ lại hai giá trị kỳ dị lớn nhất vượt ngưỡng, các hạt nhiễu lập tức tan biến, trả lại hình chữ thập sạch sẽ."),
    (104.00, "Về mặt định lượng, sai số sau cắt cụt tỷ lệ với căn k nhân chuẩn phổ của nhiễu, nhỏ hơn gấp bội so với tổng năng lượng nhiễu ban đầu."),
    (119.00, "Phần bốn: tách nền video giám sát và cách chọn ngưỡng k tối ưu."),
    (125.00, "Xếp mỗi khung hình camera thành một cột ma trận, phần nền tĩnh chỉ nằm ở hạng một đến ba, còn xe cộ di chuyển hiện rõ trong phần dư A trừ A k."),
    (140.50, "Khi chọn k, đừng chọn quá nhỏ kẻo ảnh bị mờ nhòe, cũng đừng chọn quá lớn kẻo lọt nhiễu trở lại — điểm đáy tối ưu nằm ngay tại ngưỡng nhiễu."),
    (155.00, "Phần năm: bài tự kiểm ước lượng ngưỡng cho ma trận nhiễu bốn trăm nhân bốn trăm."),
    (162.00, "Với độ lệch chuẩn nhiễu s bằng hai, tổng năng lượng Frobenius lên tới tám trăm, nhưng trải đều trên bốn trăm hướng nên giá trị kỳ dị lớn nhất của nhiễu chỉ khoảng tám mươi. Ta chỉ cần giữ các giá trị vượt hẳn tám mươi!"),
]
