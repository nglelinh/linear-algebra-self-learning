"""Lời dẫn tiếng Việt cho reel la_1102_computing_svd.py: Tính SVD."""

SEGMENTS = [
    (0.40, "Biết rằng mọi ma trận đều tách được thành U Sigma V chuyển vị, nhưng làm sao tự tay tính ra ba ma trận đó? Bí mật nằm ở tích A chuyển vị A!"),
    (4.60, "Phần một: triệt tiêu ma trận U ở giữa."),
    (9.50, "Khi nhân A chuyển vị với A, cặp U chuyển vị nhân U tự động biến mất thành ma trận đơn vị I. Phần còn lại V nhân Sigma bình nhân V chuyển vị chính là phép chéo hóa trực giao của ma trận đối xứng A chuyển vị A."),
    (25.00, "Nhờ vậy, các cột của V chính là véc tơ riêng của A chuyển vị A, còn giá trị kỳ dị sigma i là căn bậc hai của các trị riêng đó."),
    (41.00, "Phần hai: quy trình bốn bước tính tay SVD qua một ví dụ ma trận ba nhân hai."),
    (47.00, "Đầu tiên, lập A chuyển vị A được ma trận hai, một và một, hai có hai trị riêng ba và một, cho sigma một bằng căn ba và sigma hai bằng một."),
    (60.00, "Tiếp theo, lấy A nhân v một chia căn ba ra ngay u một; lấy A nhân v hai ra u hai. Cuối cùng bổ sung u ba vuông góc với cả hai để hoàn tất cơ sở trực chuẩn."),
    (83.00, "Phần ba: cảnh báo sống còn — tuyệt đối không tính U và V độc lập nhau!"),
    (89.00, "Mỗi véc tơ riêng luôn có thể đảo dấu dương hay âm. Nếu tính U từ A A chuyển vị rồi tính V riêng từ A chuyển vị A, rất dễ bị ngược dấu khiến U Sigma V chuyển vị ra âm A."),
    (104.50, "Hãy luôn tính một bên rồi suy bên kia bằng u i bằng A v i chia sigma i. Nếu ma trận nhiều cột hơn hàng, tính U từ A A chuyển vị nhỏ hơn rồi lấy v i bằng A chuyển vị u i chia sigma i."),
    (119.50, "Phần bốn: đẳng thức bảo toàn năng lượng Frobenius."),
    (125.00, "Tổng bình phương mọi phần tử của A trong ví dụ vừa rồi bằng bốn, đúng khít tổng bình phương các giá trị kỳ dị ba cộng một bằng bốn — vì các phép quay trực giao không làm đổi độ dài."),
    (152.50, "Phần năm: lý do máy tính không bao giờ lập A chuyển vị A khi tính SVD."),
    (159.00, "Số thực sáu mươi bốn bit chỉ có mười sáu chữ số chính xác. Lập A chuyển vị A làm bình phương chỉ số điều kiện lên mười mũ mười sáu, nuốt sạch chữ số nhỏ. Vì vậy NumPy dùng biến đổi Householder trực tiếp trên A!"),
]
