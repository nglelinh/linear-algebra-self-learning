window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Vector, Hệ phương trình & Ma trận",
    "en": "Vectors, Systems & Matrices"
  },
  "02": {
    "vi": "Trị riêng, Chéo hóa & Phép chiếu",
    "en": "Eigenvalues, Diagonalization & Projections"
  },
  "03": {
    "vi": "SVD, PCA & Ứng dụng ML",
    "en": "SVD, PCA & ML Applications"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "spaces-matrices",
      "eigen-ortho",
      "svd-pca"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Đại số tuyến tính trực quan",
      "en": "Visual Linear Algebra Concept Map"
    },
    "lead": {
      "vi": "Kết nối hình học vector, phép biến đổi ma trận, trị riêng và phân rã SVD cho khoa học dữ liệu & AI.",
      "en": "Connects vector geometry, matrix transforms, eigenvalues, and SVD for data science & AI."
    },
    "what": {
      "vi": "Đại số tuyến tính biến bài toán hệ phương trình và dữ liệu nhiều chiều thành hình học của không gian vector.",
      "en": "Linear algebra turns systems of equations and high-dimensional data into vector-space geometry."
    },
    "how": {
      "vi": "Bốn không gian con cơ bản và phân rã giá trị kỳ dị chi phối toàn bộ giải tích ma trận: $$A = U\\Sigma V^\\top$$",
      "en": "The four fundamental subspaces and singular value decomposition govern matrix analysis: $$A = U\\Sigma V^\\top$$"
    },
    "why": {
      "vi": "Nền tảng trực tiếp của hồi quy tuyến tính, PCA, đồ họa 3D, vật lý lượng tử và Deep Learning.",
      "en": "Core foundation for regression, PCA, 3D graphics, quantum mechanics, and deep learning."
    },
    "specs": [
      [
        {
          "vi": "Bốn không gian con",
          "en": "Four subspaces"
        },
        "$C(A), N(A), C(A^\\top), N(A^\\top)$"
      ],
      [
        {
          "vi": "Phân rã chủ lực",
          "en": "Key factorizations"
        },
        "LU, QR, $Q\\Lambda Q^\\top$, SVD"
      ]
    ],
    "fact": {
      "vi": "Mở ↗ Interactive Labs để thao tác trực tiếp trên ma trận biến đổi 2D/3D ở CS Visual Lab.",
      "en": "Open ↗ Interactive Labs to manipulate live 2D/3D matrix transforms in CS Visual Lab."
    }
  },
  "spaces-matrices": {
    "id": "spaces-matrices",
    "level": 2,
    "parent": "overview",
    "scene": "spaces-matrices",
    "children": [],
    "rel": [
      "eigen-ortho",
      "svd-pca"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Vector, Hệ Ax=b & Ma trận",
      "en": "Vectors, Ax=b & Matrices"
    },
    "lead": {
      "vi": "Nhìn $Ax$ theo cột giúp hiểu ngay $b$ phải nằm trong không gian cột $C(A)$ thì hệ mới có nghiệm.",
      "en": "The column picture shows $Ax = b$ has a solution iff $b$ lies in column space $C(A)$."
    },
    "what": {
      "vi": "Hạng $r = \\mathrm{rank}(A)$ đo số chiều thực sự của ánh xạ; định thức $\\det(A)$ đo hệ số co giãn thể tích.",
      "en": "Rank $r$ measures the effective output dimension; $\\det(A)$ measures signed volume scaling."
    },
    "how": {
      "vi": "Định lý hạng–hạt nhân liên kết hai không gian cơ bản: $$\\mathrm{rank}(A) + \\dim N(A) = n$$",
      "en": "Rank–Nullity connects dimension of column space and null space: $$\\mathrm{rank}(A) + \\dim N(A) = n$$"
    },
    "why": {
      "vi": "Giúp giải nhanh hệ lớn bằng khử Gauss/LU và xác định tính khả nghịch của ma trận.",
      "en": "Guides fast Gaussian/LU solvers and invertibility checks."
    },
    "specs": [
      [
        {
          "vi": "Khả nghịch",
          "en": "Invertible"
        },
        "$\\det(A) \\ne 0 \\iff r = n$"
      ],
      [
        {
          "vi": "Phân rã LU",
          "en": "LU cost"
        },
        "$\\approx \\frac{2}{3}n^3$ FLOPs"
      ]
    ],
    "fact": {
      "vi": "Phân rã $A=LU$ cho phép giải nhiều vế phải $b$ khác nhau chỉ với $O(n^2)$ mỗi vế.",
      "en": "Once factored as $A=LU$, each new right-hand side $b$ solves in $O(n^2)$."
    }
  },
  "eigen-ortho": {
    "id": "eigen-ortho",
    "level": 2,
    "parent": "overview",
    "scene": "eigen-ortho",
    "children": [],
    "rel": [
      "spaces-matrices",
      "svd-pca"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Trị riêng & Trực giao hóa",
      "en": "Eigenvalues & Orthogonality"
    },
    "lead": {
      "vi": "Khi ma trận đối xứng thực $A = A^\\top$, mọi trị riêng đều thực và các vector riêng vuông góc nhau.",
      "en": "Real symmetric matrices ($A = A^\\top$) have real eigenvalues and mutually orthogonal eigenvectors."
    },
    "what": {
      "vi": "Chéo hóa $A = S\\Lambda S^{-1}$ biến lũy thừa ma trận thành nâng lũy thừa đường chéo đơn giản; trực giao hóa tạo cơ sở chuẩn $Q$.",
      "en": "Diagonalization turns matrix powers into scalar diagonal powers; Gram–Schmidt builds orthonormal basis $Q$."
    },
    "how": {
      "vi": "Phương trình đặc trưng và bài toán bình phương tối thiểu: $$\\det(A - \\lambda I) = 0,\\quad \\hat{x} = (A^\\top A)^{-1}A^\\top b$$",
      "en": "Characteristic polynomial and least squares: $$\\det(A - \\lambda I) = 0,\\quad \\hat{x} = (A^\\top A)^{-1}A^\\top b$$"
    },
    "why": {
      "vi": "Chìa khóa phân tích ổn định hệ phương trình vi phân, xích Markov, PageRank và hồi quy.",
      "en": "Unlocks ODE stability, Markov chains, PageRank, and linear regression."
    },
    "specs": [
      [
        {
          "vi": "Định lý phổ",
          "en": "Spectral Theorem"
        },
        "$A=A^\\top \\implies A = Q\\Lambda Q^\\top$"
      ],
      [
        {
          "vi": "Phân rã QR",
          "en": "QR"
        },
        "$A = QR$, giải bình phương tối thiểu ổn định"
      ]
    ],
    "fact": {
      "vi": "Trong thực tế số học, giải bình phương tối thiểu bằng QR tránh bình phương số điều kiện $\\kappa(A)^2$.",
      "en": "Solving least squares via QR avoids squaring the condition number $\\kappa(A)^2$."
    }
  },
  "svd-pca": {
    "id": "svd-pca",
    "level": 2,
    "parent": "overview",
    "scene": "svd-pca",
    "children": [],
    "rel": [
      "spaces-matrices",
      "eigen-ortho"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "SVD, PCA & Nén dữ liệu",
      "en": "SVD, PCA & Compression"
    },
    "lead": {
      "vi": "SVD tồn tại cho MỌI ma trận thực $m \\times n$ — là viên kim cương của đại số tuyến tính ứng dụng.",
      "en": "SVD exists for EVERY real $m \\times n$ matrix — the crown jewel of applied linear algebra."
    },
    "what": {
      "vi": "Biểu diễn ma trận $A$ thành phép xoay $V^\\top$, co giãn theo trục chính $\\Sigma$ (giá trị kỳ dị $\\sigma_i \\ge 0$) và xoay $U$.",
      "en": "Factors $A$ into input rotation $V^\\top$, diagonal scaling $\\Sigma$ ($\\sigma_i \\ge 0$), and output rotation $U$."
    },
    "how": {
      "vi": "Xấp xỉ hạng thấp tối ưu theo chuẩn Frobenius (Eckart–Young): $$A_k = \\sum_{i=1}^k \\sigma_i u_i v_i^\\top$$",
      "en": "Best rank-$k$ approximation by Eckart–Young: $$A_k = \\sum_{i=1}^k \\sigma_i u_i v_i^\\top$$"
    },
    "why": {
      "vi": "Dùng trực tiếp cho PCA giảm chiều, nén ảnh, hệ gợi ý, LoRA (fine-tuning LLM) và giả nghịch đảo $A^+$.",
      "en": "Powers PCA, image compression, recommenders, LoRA fine-tuning, and pseudoinverse $A^+$."
    },
    "specs": [
      [
        {
          "vi": "Giả nghịch đảo",
          "en": "Pseudoinverse"
        },
        "$A^+ = V\\Sigma^+ U^\\top$"
      ],
      [
        {
          "vi": "Ứng dụng AI",
          "en": "AI uses"
        },
        "PCA, LoRA, Embeddings, RecSys"
      ]
    ],
    "fact": {
      "vi": "LoRA giảm chi phí fine-tune LLM bằng cách cập nhật phần dư hạng thấp $\\Delta W = BA$ lấy cảm hứng từ SVD.",
      "en": "LoRA cuts LLM fine-tuning cost using low-rank updates $\\Delta W = BA$ inspired by SVD."
    }
  }
};
