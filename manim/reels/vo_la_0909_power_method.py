# -*- coding: utf-8 -*-
"""Voiceover segments for la_0909_power_method (no chapter/lesson numbers)."""

SEGMENTS = [
    (
        "s01",
        "Với ma trận hai nhân hai hay ba nhân ba, ta giải đa thức đặc trưng định thức của A trừ lam-đa I bằng không để tìm trị riêng. Nhưng với ma trận mười nghìn nhân mười nghìn trong mô phỏng cầu hay xếp hạng trang web, cách này vừa tốn chi phí khổng lồ vừa mất ổn định số học nghiêm trọng.",
        "Ma trận 10.000×10.000: giải det(A − λI) = 0 quá đắt và mất ổn định số học.",
    ),
    (
        "s02",
        "Thay vì giải đa thức, hãy nhân lặp một véc-tơ xuất phát với ma trận A. Với A gồm hai hàng hai, một và một, hai cùng véc-tơ đầu một, không, bốn bước nhân liên tiếp cho ra hai, một; năm, bốn; mười bốn, mười ba; và bốn mươi mốt, bốn mươi. Tỉ số hai tọa độ tiến rất nhanh về một, đúng hướng véc-tơ riêng một, một.",
        "A = [[2,1],[1,2]], x₀ = [1,0]ᵀ → [2,1], [5,4], [14,13], [41,40]: tỉ số tiến về 1.",
    ),
    (
        "s03",
        "Vì sao lại như vậy? Khi khai triển véc-tơ ban đầu theo cơ sở các véc-tơ riêng, mỗi lần nhân A sẽ nhân thành phần thứ i thêm lam-đa i. Sau k bước, các thành phần ứng với trị riêng nhỏ bị dập tắt theo tỉ số lam-đa i chia lam-đa một mũ k, chỉ còn lại phương của trị riêng trội.",
        "Aᵏx₀ = λ₁ᵏ[c₁v₁ + Σ cᵢ(λᵢ/λ₁)ᵏvᵢ]: thành phần phụ tắt dần theo cấp số nhân.",
    ),
    (
        "s04",
        "Để tránh tràn số khi lam-đa một lớn hơn một, hoặc triệt tiêu về không khi nhỏ hơn một, ta chuẩn hóa sau mỗi bước. Cách tiện khi tính tay là chia véc-tơ cho tọa độ có trị tuyệt đối lớn nhất m k. Khi hội tụ, chính hệ số m k tiến về trị riêng trội.",
        "Chuẩn hóa ℓ∞ sau mỗi bước: mₖ = max|yₖ|, x̄ₖ = yₖ / mₖ để tránh tràn số.",
    ),
    (
        "s05",
        "Còn muốn ước lượng trị riêng chính xác hơn gấp bội, hãy dùng thương Rây-lây: x chuyển vị nhân A x chia cho x chuyển vị nhân x. Với ma trận đối xứng, nếu véc-tơ riêng còn sai số bậc ép-xi-lon thì thương Rây-lây chỉ sai bậc ép-xi-lon bình phương.",
        "Thương Rayleigh R(x) = (xᵀAx)/(xᵀx): ma trận đối xứng đạt sai số O(ε²).",
    ),
    (
        "s06",
        "Kiểm chứng trên ví dụ hai, một; một, hai: bước một cho R bằng hai phẩy tám; bước hai đạt hai phẩy chín bảy năm sáu; bước ba đã tới hai phẩy chín chín bảy ba. Chỉ sau ba vòng lặp, sai số so với trị riêng đúng bằng ba đã nhỏ hơn không phẩy một phần trăm.",
        "Sau 3 bước: R(x̄₁) = 2,8 → R(x̄₂) ≈ 2,9756 → R(x̄₃) ≈ 2,9973 (sai số < 0,1% so với λ₁ = 3).",
    ),
    (
        "s07",
        "Làm sao tìm trị riêng nhỏ nhất? Vì trị riêng của A nghịch đảo là một trên lam-đa, trị riêng nhỏ nhất của A chính là trị riêng trội của A nghịch đảo. Mỗi bước ta giải hệ A y k bằng x chuẩn hóa trước đó, mà không bao giờ cần tính ma trận nghịch đảo tường minh.",
        "Lũy thừa nghịch đảo: giải Ayₖ = x̄ₖ₋₁ mỗi bước để tìm trị riêng |λ| nhỏ nhất.",
    ),
    (
        "s08",
        "Tổng quát hơn, để tìm trị riêng gần một số xích-ma tùy ý, ta dịch chuyển thành A trừ xích-ma I rồi giải hệ lặp. Ví dụ với ma trận có trị riêng năm và hai, chọn xích-ma bằng một phẩy tám, tỉ số hội tụ chỉ là không phẩy hai chia ba phẩy hai bằng một phần mười sáu, mỗi bước giảm sai số mười sáu lần.",
        "Dịch chuyển (A − σI)yₖ = x̄ₖ₋₁: với σ = 1,8, sai số giảm 16 lần mỗi vòng lặp.",
    ),
    (
        "s09",
        "Mẹo thực hành quan trọng là phân tích L-U một lần duy nhất cho A hoặc A trừ xích-ma I. Sau đó mỗi vòng lặp thế xuôi, thế ngược chỉ tốn cỡ n bình phương phép tính thay vì n lập phương.",
        "Mẹo: phân tích PA = LU một lần, mỗi vòng lặp sau chỉ tốn O(n²) phép tính.",
    ),
    (
        "s10",
        "Từ xếp hạng trang web Gu-gồ Pết-Ranh với ma trận hàng tỉ trang, đến tìm tần số dao động thấp nhất của cầu và cánh máy bay, hay tính thành phần chính cho dữ liệu khổng lồ, phương pháp lũy thừa chính là cầu nối giữa đại số tuyến tính lý thuyết và tính toán khoa học.",
        "Ứng dụng: PageRank, dao động kết cấu FEM, PCA dữ liệu lớn và Lanczos/Arnoldi.",
    ),
]
