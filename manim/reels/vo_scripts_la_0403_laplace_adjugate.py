"""Lời dẫn tiếng Việt cho reel la_0403_laplace_adjugate.py: Khai triển Laplace và ma trận phụ hợp."""

# (start_sec, narration)
SEGMENTS = [
    (0.40, "Làm sao tính định thức theo bất kỳ hàng hay cột nào và tìm ma trận nghịch đảo mà không cần chia từng bước?"),
    (4.90, "Phần một: bảng dấu bàn cờ và khái niệm phần bù đại số."),
    (12.50, "Định thức con M i j thu được bằng cách xoá đi hàng i và cột j của ma trận vuông cấp n, rồi tính định thức phần còn lại."),
    (21.70, "Gắn thêm dấu âm một mũ i cộng j, ta được phần bù đại số C i j. Các dấu xếp thành hình bàn cờ, góc trên trái luôn là dấu cộng."),
    (30.80, "Khai triển Laplace cho phép chọn bất kỳ hàng hay cột nào để tính định thức. Mẹo vàng là luôn chọn hàng hoặc cột có nhiều số không nhất."),
    (40.50, "Phần hai: quan sát hoạt ảnh khai triển theo hàng hai của ma trận A."),
    (47.20, "Hàng hai gồm các số bốn, không, một, ứng với bộ dấu bàn cờ là trừ, cộng, trừ."),
    (53.20, "Với phần tử bốn ở đầu hàng hai, ta xoá hàng hai và cột một, lấy trừ bốn nhân định thức ma trận con hai ba một năm, bằng âm hai mươi tám."),
    (60.80, "Sang phần tử giữa là số không, cả số hạng lập tức bằng không, ta bỏ qua ngay mà không cần tính định thức con."),
    (66.80, "Với phần tử một ở cuối hàng hai, xoá hàng hai và cột ba, lấy trừ một nhân định thức một hai hai một, bằng dương ba."),
    (74.40, "Cộng cả ba số hạng lại: âm hai mươi tám cộng không cộng ba, ta được định thức của A bằng âm hai mươi lăm."),
    (81.90, "Phần ba: ma trận phụ hợp và công thức nghịch đảo không dùng phép chia."),
    (88.90, "Xét ma trận đối xứng C có định thức bằng tám. Ta tính đủ chín phần bù đại số rồi chuyển vị để được ma trận phụ hợp a đê gi của C."),
    (95.20, "Khi nhân C với ma trận phụ hợp, trên đường chéo chính là khai triển Laplace đúng hàng nên ra tám, còn ngoài đường chéo là hai hàng trùng nhau nên bằng không."),
    (106.10, "Vì C nhân ma trận phụ hợp bằng tám lần ma trận đơn vị, ta suy ngay ra C nghịch đảo bằng một phần tám nhân ma trận phụ hợp của C."),
    (116.20, "Phần bốn: ba ứng dụng quan trọng và giới hạn thực tế của khai triển Laplace."),
    (123.50, "Định thức Vandermonde cấp ba bằng b trừ a nhân c trừ a nhân c trừ b. Nó khác không khi a, b, c đôi một khác nhau, bảo đảm có duy nhất một parabol đi qua ba điểm."),
    (132.50, "Trong mật mã Hill mô đu lô hai mươi sáu, ma trận phụ hợp chỉ dùng cộng và nhân số nguyên, không chia phân số, nên giải mã rất gọn."),
    (141.40, "Tuy nhiên khai triển Laplace tốn cỡ n giai thừa phép tính. Với ma trận lớn và đặc, ta luôn dùng khử Gauss thay vì Laplace."),
    (150.90, "Phần năm: câu hỏi tự kiểm nhanh."),
    (157.80, "Trong ma trận A cấp bốn, phần bù đại số C hai ba mang dấu cộng hay trừ so với định thức con M hai ba? Và vì sao ma trận phụ hợp phải lấy chuyển vị?"),
    (169.20, "Tổng chỉ số hai cộng ba bằng năm là số lẻ nên C hai ba bằng trừ M hai ba. Còn phép chuyển vị giúp hàng i của A nhân cột i của ma trận phụ hợp ra đúng định thức A."),
]
