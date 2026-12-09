"""Lời dẫn tiếng Việt cho reel la_1405_tensors_shapes_einsum.py."""

SEGMENTS = [
    (0.40, "Trong học sâu hiện đại, dữ liệu không chỉ là véc tơ hay ma trận hai chiều, mà là các khối Tensor nhiều chiều chuyển động liên tục!"),
    (4.60, "Phần một: từ số vô hướng không chiều đến lô ảnh bốn chiều."),
    (10.00, "Một lô ba mươi hai ảnh màu kích thước hai trăm hai mươi bốn nhân hai trăm hai mươi bốn có hình dạng ba mươi hai, ba, hai hai bốn, hai hai bốn, chứa hơn bốn phẩy tám triệu số thực, chiếm khoảng mười chín phẩy ba megabyte bộ nhớ."),
    (26.00, "Hiểu rõ kích thước từng trục giúp ta tính chính xác bộ nhớ và thiết kế mạng nơ ron không bị lỗi hình dạng."),
    (42.50, "Phần hai: cái bẫy kinh điển giữa reshape và permute."),
    (48.50, "Reshape giữ nguyên thứ tự các phần tử trong bộ nhớ phẳng nên nếu dùng để đổi từ kênh trước sang kênh sau, ba kênh màu đỏ, lục, lam sẽ bị xé thành các sọc nhiễu loạn!"),
    (64.00, "Muốn hoán vị chiều dữ liệu mà vẫn giữ nguyên ý nghĩa từng điểm ảnh, bắt buộc phải dùng permute."),
    (79.50, "Phần ba: quy tắc Broadcasting căn lề từ phải sang trái."),
    (85.00, "Khi cộng hai tensor có hình dạng tám, một, sáu, một và bảy, một, năm, ta so sánh từng trục từ phải qua trái: hai trục khớp nếu bằng nhau hoặc một trong hai bằng một, cho ra kết quả tám, bảy, sáu, năm."),
    (103.00, "Nhờ vậy ta cộng bias hay chuẩn hóa dữ liệu mà không cần sao chép tốn bộ nhớ."),
    (116.50, "Phần bốn: cú pháp Einsum thống nhất mọi phép toán tensor."),
    (122.50, "Nhân ma trận, vết ma trận, tích Frobenius hay nhân ma trận theo lô chỉ cần viết đúng tên chỉ số. Quy tắc vàng là: chỉ số nào xuất hiện ở đầu vào mà biến mất ở đầu ra thì sẽ được lấy tổng theo chỉ số đó."),
    (153.50, "Phần năm: đường ống hình dạng trong Transformer Attention."),
    (159.50, "Từ đầu vào B, T, d chiếu thành Q, K, V, rồi dùng einsum tạo ma trận điểm chú ý B, T, T. Với tám câu và một nghìn không trăm hai mươi bốn từ, mỗi đầu chú ý đã tính tới hơn tám triệu ba trăm nghìn điểm tương tác!"),
]
