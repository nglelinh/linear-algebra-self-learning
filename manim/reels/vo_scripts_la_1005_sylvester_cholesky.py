"""Lời dẫn tiếng Việt cho reel la_1005_sylvester_cholesky.py: Tiêu chuẩn Sylvester và phân rã Cholesky."""

SEGMENTS = [
    (0.40, "Với ma trận hàng nghìn chiều, tìm toàn bộ trị riêng chỉ để kiểm tra xác định dương quá tốn kém. Tiêu chuẩn Sylvester và phân rã Cholesky giải quyết việc đó cực nhanh!"),
    (4.60, "Phần một: tiêu chuẩn Sylvester — cắt góc trên trái tăng dần."),
    (10.00, "Ta tính lần lượt các định thức con chính đầu ở góc trên trái. Với ma trận ba nhân ba này, D một bằng bốn, D hai bằng mười sáu, và D ba bằng sáu mươi bốn."),
    (24.00, "Cả ba định thức đều dương, kết luận ngay ma trận xác định dương mà không cần giải phương trình bậc ba tìm trị riêng!"),
    (41.50, "Phần hai: liên hệ với trụ khử Gauss và bẫy nửa xác định dương."),
    (47.50, "Khi mọi D k dương, phép khử Gauss chạy thẳng một mạch không cần đổi hàng với các phần tử trụ d k bằng D k chia D k trừ một đều dương."),
    (61.50, "Nhưng cẩn thận: đừng đổi dấu lớn hơn không thành lớn hơn bằng không cho nửa xác định dương! Ma trận chéo không và âm một có D một và D hai đều bằng không, nhưng lại nhận giá trị âm."),
    (78.00, "Phần ba: phân rã Cholesky A bằng L nhân L chuyển vị theo từng cột."),
    (84.00, "Giống như lấy căn bậc hai tam giác, ta tính dần từng cột của ma trận tam giác dưới L. Cột một bắt đầu từ căn bốn bằng hai, kéo theo hai phần tử dưới là một và một."),
    (98.00, "Sang cột hai, lấy căn năm trừ một bình bằng hai, rồi tính l ba hai bằng một. Cuối cùng l ba ba bằng căn sáu trừ một trừ một cũng bằng hai — và định thức L bình phương đúng bằng sáu mươi bốn!"),
    (119.00, "Phần bốn: tốc độ vượt trội và ổn định số tuyệt đối."),
    (125.00, "Phân rã Cholesky chỉ tốn khoảng một phần ba n lập phương phép toán — nhanh gấp đôi phân rã LU và không cần đổi hàng."),
    (138.00, "Khi giải hệ A x bằng b, ta chỉ cần thế tiến L y bằng b rồi thế lùi L chuyển vị x bằng y. Nếu giữa chừng gặp số không dương dưới căn, thuật toán dừng ngay và báo ma trận không xác định dương."),
    (154.50, "Phần năm: ứng dụng sinh mẫu Gauss nhiều chiều trong mô phỏng Monte Carlo."),
    (161.50, "Máy tính sinh đám mây điểm chuẩn tắc độc lập z, rồi nhân với nhân tử Cholesky L. Ngay lập tức đám mây tròn xoay kéo dãn thành elip có đúng ma trận hiệp phương sai Sigma bằng L L chuyển vị!"),
]
