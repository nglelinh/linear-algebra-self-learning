window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Linear Algebra \u2014 From Vectors to SVD" : "\u0110\u1ea1i s\u1ed1 tuy\u1ebfn t\u00ednh \u2014 T\u1eeb Vector \u0111\u1ebfn SVD", L === "en" ? "Click each pillar (\u2197) to explore geometric and algebraic intuition" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 \u00fd ngh\u0129a h\u00ecnh h\u1ecdc v\u00e0 \u0111\u1ea1i s\u1ed1");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 FOUNDATIONS" : "TR\u1ee4 C\u1ed8T 1 \u00b7 N\u1ec0N T\u1ea2NG",
      title: L === "en" ? "Vectors, Ax=b & Matrices" : "Vector, H\u1ec7 Ax=b & Ma tr\u1eadn",
      sub: "Span \u00b7 Rank \u00b7 Nullspace",
      formula: "Ax = b, dim C(A)+dim N(A)=n",
      targetId: "spaces-matrices", go: go
    });
    K.block(svg, "vector-space", 66, 212, 104, 92, { label: "Vector Space", targetId: "spaces-matrices", go: go });
    K.block(svg, "matrix-grid", 188, 212, 104, 92, { label: "Matrix A", targetId: "spaces-matrices", go: go });
    K.block(svg, "eigen-transform", 94, 344, 170, 108, { label: "Linear Map", targetId: "spaces-matrices", go: go });
    K.mathPill(svg, 179, 498, 224, "Rank-Nullity Theorem", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 EIGEN" : "TR\u1ee4 C\u1ed8T 2 \u00b7 TR\u1eca RI\u00caNG",
      title: L === "en" ? "Eigenvalues & Orthogonality" : "Tr\u1ecb ri\u00eang & Tr\u1ef1c giao h\u00f3a",
      sub: "Av = \u03bbv \u00b7 Gram-Schmidt \u00b7 QR",
      formula: "det(A - \u03bbI) = 0",
      targetId: "eigen-ortho", go: go
    });
    K.block(svg, "eigen-transform", 367, 212, 104, 92, { label: "Eigenvectors", targetId: "eigen-ortho", go: go });
    K.block(svg, "vector-space", 489, 212, 104, 92, { label: "Orthogonal", targetId: "eigen-ortho", go: go });
    K.block(svg, "optimization-valley", 395, 344, 170, 108, { label: "Least Squares", targetId: "eigen-ortho", go: go });
    K.mathPill(svg, 480, 498, 224, "Symmetric: A = Q\u039bQ\u1d40", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 SVD & AI" : "TR\u1ee4 C\u1ed8T 3 \u00b7 SVD & AI",
      title: L === "en" ? "SVD, PCA & Compression" : "SVD, PCA & N\u00e9n d\u1eef li\u1ec7u",
      sub: "A = U\u03a3V\u1d40 \u00b7 Low-Rank \u00b7 Tensor",
      formula: "A_k = \u2211_{i=1}^k \u03c3_i u_i v_i\u1d40",
      targetId: "svd-pca", go: go
    });
    K.block(svg, "svd-decompose", 668, 212, 104, 92, { label: "U \u03a3 V\u1d40", targetId: "svd-pca", go: go });
    K.block(svg, "tensor-core", 790, 212, 104, 92, { label: "Tensor GEMM", targetId: "svd-pca", go: go });
    K.block(svg, "neural-net", 696, 344, 170, 108, { label: "ML / PCA", targetId: "svd-pca", go: go });
    K.mathPill(svg, 781, 498, 224, "Eckart\u2013Young optimal rank-k", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Không gian & Ma trận",
                  "en": "Spaces & Matrices"
            },
            "desc": {
                  "vi": "Ma trận là ánh xạ tuyến tính biến đổi lưới tọa độ $Ax = b$.",
                  "en": "Matrices act as linear maps transforming coordinate grids $Ax = b$."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Trị riêng & Trực giao",
                  "en": "Eigen & Orthogonality"
            },
            "desc": {
                  "vi": "Vector riêng giữ nguyên phương khi qua ma trận: $Av = \\lambda v$.",
                  "en": "Eigenvectors keep their direction under transformation: $Av = \\lambda v$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "SVD & PCA",
                  "en": "SVD & PCA"
            },
            "desc": {
                  "vi": "Mọi ma trận đều phân rã thành xoay – co giãn – xoay: $U\\Sigma V^\\top$.",
                  "en": "Every matrix decomposes into rotate–stretch–rotate: $U\\Sigma V^\\top$."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["spaces-matrices"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Vectors, Ax=b & Matrices" : "Vector, H\u1ec7 Ax=b & Ma tr\u1eadn", L === "en" ? "From linear combinations to the Rank\u2013Nullity Theorem" : "T\u1eeb t\u1ed5 h\u1ee3p tuy\u1ebfn t\u00ednh \u0111\u1ebfn \u0111\u1ecbnh l\u00fd h\u1ea1ng\u2013s\u1ed1 chi\u1ec1u h\u1ea1t nh\u00e2n");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Span & Basis" : "Span & C\u01a1 s\u1edf",
      sub: "\u0110\u1ed9c l\u1eadp tuy\u1ebfn t\u00ednh",
      formula: "\u2211 c_i v_i = b"
    });
    K.block(svg, "vector-space", 102, 256, 140, 118, { label: "Basis" });
    K.mathPill(svg, 172, 428, 208, "Coordinate frame", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Gauss / LU" : "Kh\u1eed Gauss / LU",
      sub: "D\u1ea1ng b\u1eadc thang",
      formula: "PA = LU"
    });
    K.block(svg, "matrix-grid", 410, 256, 140, 118, { label: "Elimination" });
    K.mathPill(svg, 480, 428, 208, "Pivot & rank", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Determinant" : "\u0110\u1ecbnh th\u1ee9c & Th\u1ec3 t\u00edch",
      sub: "Co gi\u00e3n kh\u00f4ng gian",
      formula: "det(AB)=det(A)det(B)"
    });
    K.block(svg, "eigen-transform", 718, 256, 140, 118, { label: "Volume Scale" });
    K.mathPill(svg, 788, 428, 208, "Area / Vol factor", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "det(A) = signed volume scaling factor", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Cơ sở",
                  "en": "Basis"
            },
            "desc": {
                  "vi": "Tập sinh nhỏ nhất, độc lập tuyến tính của không gian vector.",
                  "en": "Minimal linearly independent spanning set for a space."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Khử Gauss",
                  "en": "Elimination"
            },
            "desc": {
                  "vi": "Đưa ma trận về dạng tam giác để đọc ngay hạng $r$ và nghiệm tổng quát.",
                  "en": "Reduces to triangular form to reveal rank $r$ and solutions."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Thể tích",
                  "en": "Volume"
            },
            "desc": {
                  "vi": "$|\\det(A)|$ cho biết hình hộp đơn vị bị phóng đại bao nhiêu lần.",
                  "en": "$|\\det(A)|$ gives the unit-box volume scaling factor."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["eigen-ortho"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Eigenvalues & Orthogonality" : "Tr\u1ecb ri\u00eang & Tr\u1ef1c giao h\u00f3a", L === "en" ? "Invariant axes, orthogonal diagonalization, and least squares" : "T\u00ecm tr\u1ee5c b\u1ea5t bi\u1ebfn, ch\u00e9o h\u00f3a tr\u1ef1c giao v\u00e0 b\u00ecnh ph\u01b0\u01a1ng t\u1ed1i thi\u1ec3u");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Orthogonal Proj" : "Tr\u1ef1c giao & Chi\u1ebfu",
      sub: "Gram-Schmidt / QR",
      formula: "A = QR"
    });
    K.block(svg, "vector-space", 102, 256, 140, 118, { label: "Orthonormal" });
    K.mathPill(svg, 172, 428, 208, "Q\u1d40Q = I", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Eigen / Spectral" : "Tr\u1ecb ri\u00eang & Ph\u1ed5",
      sub: "Tr\u1ee5c ch\u00ednh",
      formula: "Av = \u03bbv"
    });
    K.block(svg, "eigen-transform", 410, 256, 140, 118, { label: "Spectral" });
    K.mathPill(svg, 480, 428, 208, "Invariant axes", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Least Squares" : "B\u00ecnh ph\u01b0\u01a1ng t\u1ed1i thi\u1ec3u",
      sub: "T\u1ed1i thi\u1ec3u h\u00f3a sai s\u1ed1",
      formula: "min \u2016Ax - b\u2016\u2082"
    });
    K.block(svg, "optimization-valley", 718, 256, 140, 118, { label: "Projection" });
    K.mathPill(svg, 788, 428, 208, "e \u22a5 C(A)", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Normal Eq: A\u1d40Ax\u0302 = A\u1d40b  (QR stable)", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Trực giao",
                  "en": "Orthogonality"
            },
            "desc": {
                  "vi": "Chiếu $b$ xuống không gian con $C(A)$ để giảm sai số bình phương nhỏ nhất.",
                  "en": "Projects $b$ onto $C(A)$ so error vector $e$ is orthogonal."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Phổ",
                  "en": "Spectrum"
            },
            "desc": {
                  "vi": "Ma trận đối xứng phân rã thành tổng các phép chiếu hạng 1 vuông góc.",
                  "en": "Symmetric matrices decompose into orthogonal rank-1 projections."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Hồi quy",
                  "en": "Regression"
            },
            "desc": {
                  "vi": "Đường thẳng khớp tốt nhất chính là nghiệm $A^\\top A\\hat{x} = A^\\top b$.",
                  "en": "Best-fit regression solves the normal equations $A^\\top A\\hat{x} = A^\\top b$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["svd-pca"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "SVD, PCA & Compression" : "SVD, PCA & N\u00e9n d\u1eef li\u1ec7u", L === "en" ? "Universal rectangular factorization and ML compression" : "Ph\u00e2n r\u00e3 ph\u1ed5 qu\u00e1t cho m\u1ecdi ma tr\u1eadn ch\u1eef nh\u1eadt v\u00e0 \u1ee9ng d\u1ee5ng ML");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Rotate V\u1d40" : "Xoay \u0111\u1ea7u v\u00e0o",
      sub: "Tr\u1ee5c ch\u00ednh mi\u1ec1n v\u00e0o",
      formula: "V\u1d40V = I"
    });
    K.block(svg, "vector-space", 102, 256, 140, 118, { label: "Input Axes" });
    K.mathPill(svg, 172, 428, 208, "Right singular vecs", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Scale \u03a3" : "Co gi\u00e3n \u03a3",
      sub: "\u03c3\u2081 \u2265 \u03c3\u2082 \u2265 ... \u2265 0",
      formula: "Truncate top-k"
    });
    K.block(svg, "matrix-grid", 410, 256, 140, 118, { label: "Singular \u03c3\u1d62" });
    K.mathPill(svg, 480, 428, 208, "Keep energy", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Project U" : "T\u00e1i t\u1ea1o / PCA",
      sub: "N\u00e9n & gi\u1ea3m chi\u1ec1u",
      formula: "Z = X V_k"
    });
    K.block(svg, "tensor-core", 718, 256, 140, 118, { label: "Rank-k / PCA" });
    K.mathPill(svg, 788, 428, 208, "Optimal L2 error", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "PCA = top-k right singular vectors of centered X", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Hệ trục chính",
                  "en": "Principal Axes"
            },
            "desc": {
                  "vi": "Tìm hướng biến thiên lớn nhất của dữ liệu $V^\\top$.",
                  "en": "Finds orthogonal directions of maximal variance $V^\\top$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Giữ hạng k",
                  "en": "Rank-k Truncation"
            },
            "desc": {
                  "vi": "Bỏ qua các $\\sigma_i$ nhỏ giúp nén mạnh dữ liệu mà vẫn giữ thông tin cốt lõi.",
                  "en": "Drops small $\\sigma_i$ to compress aggressively while preserving signal."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Ứng dụng ML",
                  "en": "ML Applications"
            },
            "desc": {
                  "vi": "Chuyển đổi mượt mà sang PCA, khử nhiễu ảnh và nén trọng số AI.",
                  "en": "Drives PCA, denoising, and low-rank neural weight compression."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "la-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 \u0110\u1ea1i s\u1ed1 tuy\u1ebfn t\u00ednh", en: "Linear Algebra Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 \u0110\u1ea1i s\u1ed1 tuy\u1ebfn t\u00ednh \u2014 Interactive Explorer", en: "Linear Algebra Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
