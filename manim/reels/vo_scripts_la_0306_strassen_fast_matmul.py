"""Lời dẫn tiếng Việt cho reel la_0306_strassen_fast_matmul.py: Thuật toán nhân ma trận nhanh Strassen."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, "Có thể nhân hai ma trận hai nhân hai chỉ với bảy phép nhân thay vì tám phép nhân như thông thường không?"),
    (4.90, "Phần một: cách thuật toán Strassen phá vỡ giới hạn cổ điển bậc n lập phương."),
    (12.60, "Theo cách truyền thống, nhân hai khối hai nhân hai cần tám phép nhân. Đệ quy lên cỡ n bằng hai mũ k tốn tám mũ k, tức là n lập phương."),
    (22.00, "Năm một chín sáu chín, Volker Strassen dùng thêm vài phép cộng trừ để giảm từ tám xuống chỉ còn bảy tích phụ, kéo độ phức tạp xuống n mũ hai phẩy tám không bảy."),
    (31.40, "Khoảng cách đó phình to theo lũy thừa: ở cỡ một nghìn không trăm hai bốn, số phép nhân giảm gần ba phẩy tám lần."),
    (41.60, "Phần hai: quan sát đồ thị tăng tốc từ k bằng một đến k bằng mười."),
    (49.50, "Đường đỏ là n lập phương, đường xanh là Strassen với cơ số bảy mũ k."),
    (52.00, "Khi k tăng dần lên sáu, tương ứng cỡ sáu mươi tư, hai đường bắt đầu tách nhau rõ rệt."),
    (61.00, "Tiến tới k bằng mười, tức là ma trận cỡ một nghìn không trăm hai bốn nhân một nghìn không trăm hai bốn."),
    (68.20, "Lúc này số phép nhân giảm từ một phẩy không bảy tỷ xuống chỉ còn hai trăm tám mươi hai triệu, tiết kiệm gần bốn lần."),
    (75.50, "Phần ba: tự tay tính bảy tích Strassen với ví dụ hai nhân hai."),
    (82.70, "Bước một, tính bốn tích đầu M một đến M bốn bằng sáu mươi lăm, ba mươi lăm, trừ hai và tám."),
    (92.10, "Bước hai, tính tiếp ba tích M năm, M sáu, M bảy bằng hai mươi bốn, hai mươi hai và trừ ba mươi."),
    (101.50, "Bước ba, cộng trừ bảy tích đó để lắp ghép lại bốn ô kết quả mười chín, hai mươi hai, bốn mươi ba, năm mươi, khớp hoàn toàn."),
    (111.70, "Phần bốn: khi nào thực tế lập trình dùng thuật toán Strassen?"),
    (118.90, "Với ma trận nhỏ dưới sáu mươi tư, chi phí cộng trừ phụ trội làm Strassen chậm hơn, nên thư viện chỉ dùng cho tầng ngoài rồi chuyển về nhân thường."),
    (128.30, "Ngoài ra, phép cộng trừ khối lớn có thể làm tăng nhẹ sai số dấu phẩy động nếu ma trận có số điều kiện cao."),
    (137.70, "Dù các thuật toán lý thuyết đạt số mũ hai phẩy ba bảy, hằng số ẩn quá lớn khiến Strassen vẫn là lựa chọn thực tế nhất."),
    (147.90, "Phần năm: câu hỏi tự kiểm nhanh."),
    (154.60, "Để nhân hai ma trận bốn nhân bốn bằng hai tầng đệ quy Strassen, ta cần bao nhiêu phép nhân so với sáu mươi tư của cách thường?"),
    (166.50, "Đáp án là bảy bình phương bằng bốn mươi chín phép nhân, tiết kiệm ngay mười lăm phép nhân từ cỡ bốn nhân bốn."),
]
