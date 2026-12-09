"""Lời dẫn tiếng Việt cho reel la_0301_matrix_operations.py: Các phép toán trên ma trận."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, "Tại sao nhân hai ma trận lại không phải là nhân từng ô tương ứng với nhau?"),
    (4.90, "Phần một: bốn phép toán cốt lõi trên ma trận và quy tắc kích thước."),
    (12.60, "Cộng và nhân vô hướng yêu cầu hai ma trận có cùng kích thước m nhân n, thực hiện trên từng phần tử tương ứng."),
    (22.00, "Nhân hai ma trận A cỡ m nhân k với B cỡ k nhân n: số cột của A bắt buộc bằng số hàng của B, mỗi ô kết quả là tích vô hướng hàng nhân cột."),
    (31.40, "Phép chuyển vị A T lật các hàng thành cột. Khi chuyển vị một tích, thứ tự bị đảo ngược: A B tất cả chuyển vị bằng B chuyển vị nhân A chuyển vị."),
    (41.60, "Phần hai: quan sát hoạt ảnh quét hàng nhân cột giữa ma trận C hai nhân ba và D ba nhân hai."),
    (48.30, "Ta xếp C bên trái và D bên phải. Kết quả C D sẽ có cỡ hai nhân hai."),
    (51.50, "Ô một, một: lấy hàng một của C nhân cột một của D: một nhân ba cộng không nhân hai cộng hai nhân một bằng năm."),
    (56.80, "Ô một, hai: hàng một của C nhân cột hai của D: một nhân một cộng không nhân một cộng hai nhân không bằng một."),
    (62.10, "Ô hai, một: hàng hai của C nhân cột một của D ra bốn."),
    (67.40, "Ô hai, hai: hàng hai của C nhân cột hai của D ra hai."),
    (72.70, "Chú ý nếu đảo thứ tự thành D nhân C, kết quả có cỡ ba nhân ba. Ngay cả khi cùng cỡ vuông, A B vẫn thường khác B A."),
    (79.90, "Phần ba: hai góc nhìn bổ sung cho tích ma trận với vectơ A x."),
    (87.10, "Cách một nhìn theo cột: A x là tổ hợp tuyến tính các cột của A với hệ số lấy từ x, ra không, hai, một."),
    (96.50, "Cách hai nhìn theo hàng: lấy từng hàng của A nhân vô hướng với x, cũng cho đúng kết quả không, hai, một."),
    (105.90, "Với hai ma trận vuông hai nhân hai, A B ra mười chín, hai hai, bốn ba, năm mươi, còn B A lại ra hai ba, ba bốn, ba mốt, bốn sáu."),
    (116.10, "Phần bốn: ba bẫy kinh điển và mẹo tối ưu khi tính toán."),
    (123.30, "Quy tắc cởi tất đi giày: A B chuyển vị bằng B chuyển vị nhân A chuyển vị thì kích thước hai bên mới khớp nhau."),
    (132.70, "Thứ hai, tích hai ma trận khác không vẫn có thể bằng ma trận không, nên tuyệt đối không được rút gọn hai vế."),
    (142.10, "Thứ ba, nhờ tính kết hợp, khi nhân chuỗi nhiều ma trận ta luôn đặt ngoặc sao cho kích thước trung gian nhỏ nhất."),
    (152.30, "Phần năm: câu hỏi tự kiểm nhanh."),
    (159.00, "Cho P cỡ ba nhân năm, Q cỡ năm nhân hai và R cỡ hai nhân ba. Tích P Q R có hợp lệ không và kết quả cỡ bao nhiêu?"),
    (170.90, "Hợp lệ. P nhân Q ra ma trận ba nhân hai, nhân tiếp với R cỡ hai nhân ba cho kết quả là ma trận vuông cỡ ba nhân ba."),
]
