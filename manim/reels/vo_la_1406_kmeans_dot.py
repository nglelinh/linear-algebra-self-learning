# -*- coding: utf-8 -*-
"""Voiceover segments for la_1406_kmeans_dot (no chapter/lesson numbers)."""

SEGMENTS = [
    (
        "s01",
        "Khi dữ liệu bệnh nhân hay khách hàng chưa có nhãn sẵn và nằm trong hàng chục chiều, mắt thường không thể khoanh vùng từng nhóm. Xét bốn điểm đơn giản trên mặt phẳng: âm hai, một; một, một; một, hai; và ba, hai. Làm sao máy tính tự tách chúng thành hai cụm gọn gàng nhất?",
        "4 điểm chưa nhãn: v₁=(-2,1), v₂=(1,1), v₃=(1,2), v₄=(3,2). Tách k = 2 cụm thế nào?",
    ),
    (
        "s02",
        "Thuật toán ca-min giải bài toán này bằng cách lặp luân phiên hai bước trực giác. Thứ nhất, khi cố định các tâm cụm, gán mỗi điểm vào tâm gần nhất. Thứ hai, khi cố định các cụm, cập nhật mỗi tâm thành trung bình cộng của các điểm trong cụm đó.",
        "k-means lặp 2 bước: (1) Gán mỗi điểm vào tâm gần nhất; (2) Cập nhật tâm = trung bình cụm.",
    ),
    (
        "s03",
        "Hãy nhìn qua lăng kính tích vô hướng. Khai triển bình phương khoảng cách từ điểm x tới tâm muy j ta được chuẩn x bình phương trừ hai lần tích vô hướng của muy j với x cộng chuẩn muy j bình phương. Do chuẩn x bình phương không đổi theo cụm, ranh giới giữa hai cụm là một siêu phẳng trung trực.",
        "‖x − μⱼ‖² = ‖x‖² − 2μⱼᵀx + ‖μⱼ‖² → ranh giới giữa hai cụm là siêu phẳng trung trực (Voronoi).",
    ),
    (
        "s04",
        "Và vì sao trung bình cộng là tâm cụm tốt nhất? Khi thêm bớt tâm muy j vào hiệu x i trừ c rồi khai triển bình phương, số hạng chéo triệt tiêu hoàn toàn vì tổng độ lệch quanh trung bình luôn bằng không. Phần dư còn lại chỉ bằng không khi và chỉ khi c trùng khít muy j.",
        "Số hạng chéo = 0 vì Σ(xᵢ − μⱼ) = 0 → tâm μⱼ cực tiểu hóa duy nhất tổng bình phương khoảng cách.",
    ),
    (
        "s05",
        "Giờ ta chạy thử thuật toán ca-min trên bốn điểm mẫu với hai tâm khởi tạo là v hai bằng một, một và v ba bằng một, hai. Ở vòng một, v một và v hai gần tâm thứ nhất, còn v ba và v bốn gần tâm thứ hai. Tâm mới lần lượt là âm không phẩy năm, một và hai, hai.",
        "Vòng 1: C₁ = {v₁, v₂}, C₂ = {v₃, v₄} → tâm mới c₁ = (-0,5; 1), c₂ = (2; 2).",
    ),
    (
        "s06",
        "Sang vòng hai, khoảng cách bình phương từ điểm v hai tới tâm mới thứ nhất là hai phẩy hai lăm, nhưng tới tâm mới thứ hai chỉ còn hai. Thế là v hai nhảy sang cụm hai! Ta cập nhật tâm mới là âm hai, một và năm phần ba, năm phần ba.",
        "Vòng 2: v₂ đổi sang C₂ (2 < 2,25) → C₁ = {v₁}, C₂ = {v₂, v₃, v₄}, tâm c₂ = (5/3; 5/3).",
    ),
    (
        "s07",
        "Kiểm tra vòng ba không còn điểm nào đổi cụm, thuật toán đã hội tụ. Hàm mục tiêu tổng bình phương khoảng cách trong cụm viết tắt là kép-lêu xi-ét-ét, bằng mười phần ba, xấp xỉ ba phẩy ba ba.",
        "Hội tụ sau 2 vòng! Hàm mục tiêu WCSS: J = 10/3 ≈ 3,33 (trung bình J/4 ≈ 0,83).",
    ),
    (
        "s08",
        "Nhưng ca-min nhạy cảm với khởi tạo. Nếu chọn hai tâm đầu là v ba và v bốn, thuật toán lại dừng ở cách chia tách riêng v bốn với hàm mục tiêu hai mươi phần ba, xấp xỉ sáu phẩy sáu bảy, tệ gấp đôi. Vì thế ta luôn chạy nhiều lần hoặc dùng khởi tạo ca-min cộng cộng.",
        "Khởi tạo khác (v₃, v₄) → J' = 20/3 ≈ 6,67 (gấp đôi!). Cần k-means++ hoặc chạy nhiều lần.",
    ),
    (
        "s09",
        "Mỗi bước gán cụm hay cập nhật tâm đều không bao giờ làm hàm mục tiêu tăng lên, nên thuật toán chắc chắn dừng sau hữu hạn bước. Để chọn số cụm k hợp lý, ta vẽ đồ thị khuỷu tay và chọn ngay chỗ đường cong gập góc mạnh nhất.",
        "WCSS đơn điệu giảm → luôn dừng hữu hạn. Chọn k tại điểm gập góc trên đồ thị khuỷu tay.",
    ),
    (
        "s10",
        "Trong thực tế, ca-min giúp nén bảng màu ảnh thành mười sáu hay ba mươi hai màu đại diện, phân nhóm hành vi khách hàng, và thường được chạy sau phép chiếu bê-xê-a để gom cụm nhanh và ổn định hơn trên dữ liệu nhiều chiều.",
        "Ứng dụng: nén màu ảnh (RGB), phân nhóm khách hàng RFM, kết hợp PCA giảm chiều.",
    ),
]
