"""Lời dẫn tiếng Việt cho reel la_1103_low_rank_eckart_young.py: Xấp xỉ hạng thấp và định lý Eckart-Young."""

SEGMENTS = [
    (0.40, "Một bảng điểm nửa triệu con số có thể thu gọn xuống chỉ còn vài chục nghìn số mà gần như không mất thông tin? Định lý Eckart Young giải thích vì sao!"),
    (4.60, "Phần một: xếp lớp các ma trận hạng một theo giá trị kỳ dị giảm dần."),
    (10.00, "Phân rã SVD viết ma trận A thành tổng các lớp hạng một, xếp từ quan trọng nhất đến ít quan trọng nhất. Nếu giữ lại k lớp đầu tiên, ta thu được xấp xỉ hạng k chỉ tốn k nhân m cộng n cộng một con số."),
    (25.50, "Với bảng một nghìn người dùng nhân năm trăm bộ phim, giữ hạng hai mươi chỉ cần ba mươi nghìn số, tiết kiệm tới chín mươi bốn phần trăm bộ nhớ."),
    (41.50, "Phần hai: định lý Eckart Young và hình học ép elip."),
    (47.50, "Định lý khẳng định: trong mọi ma trận có hạng không vượt quá k, A k chính là ma trận gần A nhất, bất kể đo bằng chuẩn phổ hay chuẩn Frobenius."),
    (61.50, "Quan sát biến đổi hạng hai ép dẹt về đoạn thẳng hạng một A một: ta giữ lại tới chín mươi phần trăm năng lượng, và phần sai số còn lại đúng bằng giá trị kỳ dị thứ hai căn năm."),
    (81.50, "Phần ba: cách chọn hạng k qua đường cong năng lượng tích lũy."),
    (87.50, "Với năm giá trị kỳ dị mười, năm, hai, một và không phẩy năm, lớp đầu tiên giữ bảy mươi sáu phẩy tám phần trăm. Chỉ cần thêm lớp thứ hai, năng lượng vọt lên chín mươi sáu phần trăm, vượt xa ngưỡng chín mươi lăm phần trăm!"),
    (118.50, "Phần bốn: hai ứng dụng kinh điển trong AI hiện đại."),
    (124.50, "Trong hệ gợi ý phim, xấp xỉ hạng thấp gán cho mỗi người dùng và mỗi bộ phim một véc tơ sở thích ẩn chiều k. Còn trong tinh chỉnh mô hình ngôn ngữ lớn LoRA, thay vì sửa mười sáu phẩy bảy triệu trọng số, ta chỉ học một cập nhật hạng tám giúp giảm tham số gấp hai trăm năm mươi lần!"),
    (155.50, "Phần năm: phân biệt chuẩn phổ và chuẩn Frobenius khi gặp nhiễu trắng."),
    (162.50, "Nếu một ma trận một nghìn chiều có chín trăm chín mươi chín đuôi nhỏ bằng không phẩy một, chuẩn phổ báo sai số chỉ một phần trăm, nhưng chuẩn Frobenius đo tổng năng lượng đuôi lại vọt lên hơn ba mươi phần trăm!"),
]
