(function () {
  "use strict";
  const STORAGE_KEY = "la-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (8)",
    "en": "Built-in Interactive Labs (8)"
  },
  "items": [
    {
      "vi": "Trực quan Vector & Phép toán",
      "en": "Vector & Operations",
      "url": "./labs/vector-illustration.html"
    },
    {
      "vi": "Ma trận & Phép nhân ma trận",
      "en": "Matrix & Multiplication",
      "url": "./labs/matrix-illustration.html"
    },
    {
      "vi": "Biến đổi tuyến tính 2D",
      "en": "2D Linear Transformations",
      "url": "./labs/matrix-transformations.html"
    },
    {
      "vi": "Giá trị riêng & Vector riêng",
      "en": "Eigenvalues & Eigenvectors",
      "url": "./labs/eigenvalues-eigenvectors.html"
    },
    {
      "vi": "Phân tích giá trị kỳ dị (SVD)",
      "en": "SVD Visualization",
      "url": "./labs/svd-visualization.html"
    },
    {
      "vi": "Biến đổi phi tuyến & Jacobian",
      "en": "Nonlinear Transformations",
      "url": "./labs/nonlinear-transformations.html"
    },
    {
      "vi": "Thuật toán nhân ma trận Strassen",
      "en": "Strassen Algorithm",
      "url": "./labs/strassen-algorithm.html"
    },
    {
      "vi": "Tensor & Quy ước tổng Einstein",
      "en": "Tensors & Einstein Notation",
      "url": "./labs/tensors-comprehensive.html"
    }
  ]
},

  {
    "title": {
      "vi": "CS Visual Lab",
      "en": "CS Visual Lab"
    },
    "items": [
      {
        "vi": "Đại số tuyến tính trực quan",
        "en": "Visual Linear Algebra",
        "url": "https://cs-visual-lab.vercel.app/modules/16-4-linear-algebra"
      },
      {
        "vi": "Gradient Descent",
        "en": "Gradient Descent",
        "url": "https://cs-visual-lab.vercel.app/modules/11-3-gradient-descent"
      },
      {
        "vi": "Vector hóa SIMD",
        "en": "SIMD Vectorization",
        "url": "https://cs-visual-lab.vercel.app/modules/2-10-simd"
      },
      {
        "vi": "GPU vs CPU",
        "en": "GPU vs CPU",
        "url": "https://cs-visual-lab.vercel.app/modules/10-1-gpu-vs-cpu"
      }
    ]
  },
  {
    "title": {
      "vi": "Interactive Math & Khác",
      "en": "Interactive Math & More"
    },
    "items": [
      {
        "vi": "Interactive Math — Linear Algebra",
        "en": "Interactive Math — Linear Algebra",
        "url": "https://github.com/nglelinh/interactive_math/tree/main/linear-algebra"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "Interactive labs for matrices, linear transforms, SIMD, and GPU acceleration." : "M\u00f4 ph\u1ecfng ma tr\u1eadn, bi\u1ebfn \u0111\u1ed5i tuy\u1ebfn t\u00ednh, SIMD v\u00e0 t\u0103ng t\u1ed1c GPU.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
