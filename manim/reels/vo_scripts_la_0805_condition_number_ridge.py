"""Lời dẫn tiếng Việt cho reel la_0805_condition_number_ridge.py: Điều kiện số và hồi quy Ridge."""

SEGMENTS = [
    (0.40, "Khi hai cảm biến đo gần giống hệt nhau, chỉ một nhiễu nhỏ một phần nghìn cũng có thể làm nghiệm hồi quy nhảy vọt năm mươi phần trăm. Làm sao trị dứt điểm căn bệnh này?"),
    (4.60, "Phần một: thảm họa khi các cột gần phụ thuộc tuyến tính."),
    (9.50, "Trong không gian tham số, các điểm dọc theo đường thẳng x một cộng x hai bằng hai cho kết quả khớp gần như y hệt nhau."),
    (22.00, "Vì đáy thung lũng sai số quá phẳng, chỉ cần dữ liệu b bị nhiễu một phần nghìn, nghiệm bình phương tối thiểu lập tức trượt phăng từ một, một sang không phẩy năm và một phẩy năm."),
    (42.50, "Phần hai: hình học của hồi quy Ridge với số hạng phạt L hai."),
    (48.00, "Hồi quy Ridge cộng thêm số hạng phạt lam đa nhân bình phương chuẩn của x vào hàm mục tiêu, tương đương việc kéo nghiệm về phía hình tròn tâm gốc tọa độ."),
    (62.50, "Nghiệm Ridge nằm đúng điểm tiếp xúc giữa đường mức elip sai số và hình tròn L hai, giúp khóa chặt nghiệm không cho trượt dài theo hướng bất ổn."),
    (79.50, "Phần ba: kiểm chứng sức mạnh của Ridge trên bài toán hai cảm biến."),
    (85.50, "Với bình phương tối thiểu thuần túy bên trái, nhiễu nhỏ đẩy nghiệm lệch tới năm mươi phần trăm."),
    (100.50, "Chỉ cần thêm lam đa bằng không phẩy không một vào đường chéo chính bên phải, hai nghiệm cho dữ liệu sạch và dữ liệu nhiễu trùng khít nhau ở không phẩy chín chín tám ba!"),
    (117.50, "Phần bốn: cơ chế bộ lọc thông minh và sự đánh đổi sai lệch — phương sai."),
    (123.50, "Ridge nhân mỗi hướng kỳ dị với hệ số xích ma bình phương chia cho xích ma bình phương cộng lam đa."),
    (138.00, "Các hướng nhiễu có xích ma nhỏ bị nén mạnh về không, còn hướng tín hiệu lớn vẫn giữ gần bằng một. Chọn lam đa vừa khéo bằng kiểm định chéo sẽ cân bằng hoàn hảo giữa độ mượt và độ khớp."),
    (155.50, "Phần năm: tự kiểm nhanh với ma trận rộng ba nhân năm có ít phương trình hơn ẩn."),
    (161.50, "A chuyển vị A cỡ năm nhân năm có hạng tối đa là ba nên bị suy biến và có vô số nghiệm. Nhưng cộng thêm lam đa nhân I năm dương, ma trận luôn xác định dương nên nghiệm Ridge tồn tại duy nhất!"),
]
