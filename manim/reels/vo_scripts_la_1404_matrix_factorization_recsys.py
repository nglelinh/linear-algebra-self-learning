"""Lời dẫn tiếng Việt cho reel la_1404_matrix_factorization_recsys.py."""

SEGMENTS = [
    (0.40, "Làm sao Netflix đoán đúng bộ phim bạn sắp thích khi bảng đánh giá khổng lồ bị trống tới chín mươi chín phần trăm?"),
    (4.60, "Phần một: điền các ô trống bằng phân rã nhân tử ẩn hạng hai."),
    (10.00, "Xét bảng bốn người An, Bình, Chi, Dũng xem bốn bộ phim. Dù thiếu nhiều ô, giả sử chỉ có hai gu ẩn là Hành động và Tình cảm."),
    (24.00, "Nhân hai ma trận U và V chuyển vị, ta suy ra ngay An chấm phim bốn hai điểm, Bình chấm phim một một điểm và Dũng chấm phim ba một phẩy tám điểm!"),
    (42.50, "Phần hai: hình học của không gian gu ẩn hai chiều."),
    (48.50, "Mỗi bộ phim và mỗi người dùng là một véc tơ trong không gian hai chiều. Khi người dùng mới chấm phim một năm điểm và phim ba hai điểm, giải hồi quy cho ngay véc tơ gu hai mươi ba phần hai tư, năm phần hai tư."),
    (66.00, "Điểm dự đoán cho phim mới chính là tích vô hướng giữa véc tơ người dùng và véc tơ phim đó."),
    (79.50, "Phần ba: thuật toán bình phương tối thiểu luân phiên ALS."),
    (85.00, "Vì U và V nhân với nhau tạo bài toán không lồi, ta khóa V lại để giải bài toán hồi quy Ridge lồi cho từng véc tơ u i, rồi khóa U để giải lại cho từng v j."),
    (101.00, "Mỗi bước đều tìm nghiệm chính xác trên các ô đã quan sát, đảm bảo hàm mục tiêu giảm đơn điệu sau từng vòng lặp."),
    (116.50, "Phần bốn: tính không duy nhất và điều chuẩn L hai."),
    (122.50, "Vì U nhân A nhân A nghịch đảo V chuyển vị vẫn cho đúng tích cũ, phân rã ma trận không duy nhất nếu thiếu ràng buộc. Thêm phạt lambda nhân tổng bình phương chuẩn giúp chống quá khớp khi người dùng mới xem rất ít phim."),
    (153.50, "Phần năm: sức mạnh trên quy mô Netflix Prize."),
    (159.50, "Với bốn trăm tám mươi nghìn người dùng và mười bảy nghìn phim mà chỉ có một phần trăm dữ liệu, phân rã hạng thấp k bằng năm mươi đến một trăm giúp nén toàn bộ bảng khổng lồ và gợi ý chính xác theo thời gian thực!"),
]
