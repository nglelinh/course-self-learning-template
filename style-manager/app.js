/* Template Style Manager — No-login static Cloudflare Pages app
 * Manages all style tokens, content boxes, Explorer themes, and 110 SVG blocks
 * for nglelinh/course-self-learning-template.
 */
(function () {
  const STORAGE_KEY = "csl-template-style-manager-v1";
  const GITHUB_RAW_SVG_BASE = "https://cdn.jsdelivr.net/gh/nglelinh/course-self-learning-template@main/public/blocks/";

  /* ==================== 1. DEFAULT DEFINITIONS (FROM REPO) ==================== */
  const THEME_GROUPS = [
    {
      title: "Nền & Văn bản (course-theme.css)",
      tokens: [
        { key: "--course-bg", label: "Nền trang chính", def: "#ffffff" },
        { key: "--course-bg-subtle", label: "Nền phụ / trích dẫn", def: "#f7f7f5" },
        { key: "--course-text", label: "Màu chữ chính", def: "#1a1a1a" },
        { key: "--course-muted", label: "Màu chữ phụ / chú thích", def: "#525252" },
        { key: "--course-border", label: "Viền mảnh", def: "#e5e5e5" },
        { key: "--course-border-strong", label: "Viền đậm", def: "#c8c8c8" }
      ]
    },
    {
      title: "Màu điểm nhấn (Accent)",
      tokens: [
        { key: "--course-accent", label: "Màu liên kết & điểm nhấn", def: "#2c5282" },
        { key: "--course-accent-hover", label: "Màu khi hover liên kết", def: "#1a365d" }
      ]
    },
    {
      title: "Thanh bên (Sidebar)",
      tokens: [
        { key: "--course-sidebar-bg", label: "Nền Sidebar", def: "#202020" },
        { key: "--course-sidebar-text-strong", label: "Chữ nổi bật Sidebar", def: "#ffffff" }
      ]
    }
  ];

  const THEME_PRESETS = [
    {
      name: "Academic Monochrome (Gốc)",
      dot: "#2c5282",
      values: {
        "--course-bg": "#ffffff", "--course-bg-subtle": "#f7f7f5", "--course-text": "#1a1a1a",
        "--course-muted": "#525252", "--course-border": "#e5e5e5", "--course-border-strong": "#c8c8c8",
        "--course-accent": "#2c5282", "--course-accent-hover": "#1a365d",
        "--course-sidebar-bg": "#202020", "--course-sidebar-text-strong": "#ffffff"
      }
    },
    {
      name: "Emerald STEM",
      dot: "#047857",
      values: {
        "--course-bg": "#ffffff", "--course-bg-subtle": "#f0fdf4", "--course-text": "#0f172a",
        "--course-muted": "#475569", "--course-border": "#d1fae5", "--course-border-strong": "#a7f3d0",
        "--course-accent": "#047857", "--course-accent-hover": "#065f46",
        "--course-sidebar-bg": "#0f2922", "--course-sidebar-text-strong": "#ecfdf5"
      }
    },
    {
      name: "Warm Textbook Paper",
      dot: "#9c4221",
      values: {
        "--course-bg": "#fcfaf5", "--course-bg-subtle": "#f3eee3", "--course-text": "#231f1a",
        "--course-muted": "#5c5346", "--course-border": "#e4dccb", "--course-border-strong": "#cbbda3",
        "--course-accent": "#9c4221", "--course-accent-hover": "#7b341e",
        "--course-sidebar-bg": "#2b241d", "--course-sidebar-text-strong": "#faf6ee"
      }
    },
    {
      name: "Deep Slate Indigo",
      dot: "#4338ca",
      values: {
        "--course-bg": "#ffffff", "--course-bg-subtle": "#eef2ff", "--course-text": "#111827",
        "--course-muted": "#4b5563", "--course-border": "#e5e7eb", "--course-border-strong": "#c7d2fe",
        "--course-accent": "#4338ca", "--course-accent-hover": "#312e81",
        "--course-sidebar-bg": "#111827", "--course-sidebar-text-strong": "#f9fafb"
      }
    }
  ];

  const TYPO_DEFAULTS = {
    serif: '"Source Serif 4", "Iowan Old Style", Georgia, serif',
    sans: '"Source Sans 3", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
    mono: 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace',
    bodySize: 1.05,
    lineHeight: 1.7,
    maxWidth: 48,
    h1Size: 2.0,
    h2Size: 1.45
  };

  const FONT_OPTIONS = {
    serif: [
      { label: "Source Serif 4 (Mặc định)", val: '"Source Serif 4", "Iowan Old Style", Georgia, serif' },
      { label: "Georgia / Palatino", val: 'Georgia, "Palatino Linotype", Palatino, serif' },
      { label: "Crimson / Times Academic", val: '"Crimson Pro", "Times New Roman", Times, serif' },
      { label: "Sans-serif toàn bộ (Hiện đại)", val: '"Source Sans 3", system-ui, -apple-system, sans-serif' }
    ],
    sans: [
      { label: "Source Sans 3 (Mặc định)", val: '"Source Sans 3", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif' },
      { label: "Inter / System UI", val: 'Inter, system-ui, -apple-system, "Segoe UI", sans-serif' },
      { label: "IBM Plex Sans", val: '"IBM Plex Sans", system-ui, sans-serif' }
    ],
    mono: [
      { label: "SF Mono / Menlo (Mặc định)", val: 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace' },
      { label: "JetBrains Mono / Fira Code", val: '"JetBrains Mono", "Fira Code", ui-monospace, monospace' }
    ]
  };

  const BOX_DEFAULTS = [
    // Academic 4
    { id: "textbook-definition", group: "academic", name: "Định nghĩa (Definition)", bg: "#eef4fb", border: "#2c5282", sampleTitle: "Định nghĩa 1.1 (Không gian vectơ)", sampleBody: "Một tập hợp V cùng hai phép toán cộng và nhân vô hướng thỏa mãn 8 tiên đề..." },
    { id: "textbook-theorem", group: "academic", name: "Định lý (Theorem)", bg: "#fdf3ec", border: "#9c4221", sampleTitle: "Định lý 1.2 (Stokes tổng quát)", sampleBody: "Với mọi đa tạp định hướng trơn Ω, tích phân trên biên bằng tích phân vi phân ngoài." },
    { id: "textbook-lemma", group: "academic", name: "Bổ đề (Lemma)", bg: "#fdf3ec", border: "#9c4221", sampleTitle: "Bổ đề 1.3 (Tính trực giao)", sampleBody: "Các vectơ riêng ứng với các trị riêng phân biệt của ma trận đối xứng thì trực giao." },
    { id: "textbook-proof", group: "academic", name: "Chứng minh (Proof + ∎)", bg: "#f7f7f5", border: "#718096", isProof: true, sampleTitle: "Chứng minh.", sampleBody: "Giả sử v1, v2 là hai vectơ riêng ứng với λ1 ≠ λ2. Xét tích vô hướng ⟨Av1, v2⟩..." },
    // Content 8
    { id: "insight-box", group: "content", name: "Điểm mấu chốt (Insight)", bg: "#fff8dc", border: "#f4a261", sampleTitle: "💡 Điểm mấu chốt", sampleBody: "Trực giác hình học giúp nhớ công thức nhanh hơn học thuộc máy móc." },
    { id: "exercise-box", group: "content", name: "Bài tập thực hành (Exercise)", bg: "#f0f8ff", border: "#2a9d8f", sampleTitle: "✍️ Bài tập tự luyện", sampleBody: "Chứng minh bất đẳng thức Cauchy–Schwarz cho không gian tích trong thực." },
    { id: "summary-box", group: "content", name: "Tóm tắt (Summary)", bg: "#e8f5e8", border: "#52b788", sampleTitle: "✅ Tóm tắt chương", sampleBody: "Ba ý cốt lõi cần mang theo trước khi chuyển sang chương tiếp theo." },
    { id: "warning-box", group: "content", name: "Cảnh báo lỗi sai (Warning)", bg: "#ffebee", border: "#e63946", sampleTitle: "⚠️ Lỗi thường gặp", sampleBody: "Không được đổi thứ tự tích ma trận vì phép nhân ma trận không giao hoán." },
    { id: "info-box", group: "content", name: "Thông tin bổ sung (Info)", bg: "#f8f9fa", border: "#6c757d", sampleTitle: "ℹ️ Thông tin thêm", sampleBody: "Tham khảo thêm tài liệu gốc ở mục Reference cuối khóa học." },
    { id: "note-box", group: "content", name: "Ghi chú bên lề (Note)", bg: "#f3e5f5", border: "#9c27b0", sampleTitle: "📌 Ghi chú", sampleBody: "Ký hiệu ∇f chỉ vectơ gradient của hàm khả vi f." },
    { id: "example-box", group: "content", name: "Ví dụ minh họa (Example)", bg: "#fff3e0", border: "#ff9800", sampleTitle: "🔎 Ví dụ", sampleBody: "Xét ma trận xoay 2D với góc θ = π/2: mọi vectơ đều quay ngược chiều kim đồng hồ 90°." },
    { id: "question-box", group: "content", name: "Câu hỏi tự kiểm tra (Question)", bg: "#e0f7fa", border: "#00acc1", sampleTitle: "❓ Tự kiểm tra", sampleBody: "Điều gì xảy ra nếu định thức det(A) = 0 khi giải hệ phương trình Ax = b?" }
  ];

  const EXPLORER_TOKENS = [
    { key: "--bg", label: "Nền ngoài trang", light: "#eef3f7", dark: "#05090e" },
    { key: "--surface", label: "Nền thẻ & panel", light: "#ffffff", dark: "#0f1720" },
    { key: "--border", label: "Viền thẻ", light: "#cbd5e1", dark: "#263547" },
    { key: "--ink", label: "Chữ chính", light: "#0f172a", dark: "#e2e8f0" },
    { key: "--ink-2", label: "Chữ phụ", light: "#334155", dark: "#cbd5e1" },
    { key: "--accent", label: "Điểm nhấn chính", light: "#047857", dark: "#34d399" },
    { key: "--accent-bright", label: "Điểm nhấn hover/glow", light: "#10b981", dark: "#34d399" },
    { key: "--blue", label: "Màu xanh phụ", light: "#2563eb", dark: "#60a5fa" },
    { key: "--svg-bg", label: "Nền sân khấu SVG", light: "#fcfefd", dark: "#0b121a" },
    { key: "--svg-board", label: "Màu bo mạch PCB", light: "#0f5132", dark: "#0b4128" },
    { key: "--svg-chip", label: "Màu chip/IC", light: "#1e293b", dark: "#0a0f16" },
    { key: "--wire-on", label: "Màu dây dẫn hoạt động", light: "#10b981", dark: "#34d399" }
  ];

  const BLOCK_CAT_LABELS = {
    all: "Tất cả",
    compute: "Compute & CPU/GPU",
    memory: "Memory & Storage",
    system: "System & Power",
    peripheral: "Peripherals & I/O",
    network: "Network & Cloud",
    cs: "CS & Security",
    ai: "AI & Deep Learning",
    calculus: "Giải tích & ODE/PDE",
    math: "Đại số, Tô-pô & Tối ưu",
    stats: "Xác suất & Thống kê"
  };

  /* ==================== 2. STATE MANAGEMENT ==================== */
  function createDefaultState() {
    const theme = {};
    THEME_GROUPS.forEach((g) => g.tokens.forEach((t) => { theme[t.key] = t.def; }));
    const boxes = {};
    BOX_DEFAULTS.forEach((b) => { boxes[b.id] = { bg: b.bg, border: b.border }; });
    const explorer = { light: {}, dark: {} };
    EXPLORER_TOKENS.forEach((t) => {
      explorer.light[t.key] = t.light;
      explorer.dark[t.key] = t.dark;
    });
    return {
      theme,
      typo: Object.assign({}, TYPO_DEFAULTS),
      boxRadius: 8,
      boxBorderW: 4,
      boxes,
      explorer
    };
  }

  function loadState() {
    const base = createDefaultState();
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return base;
      const saved = JSON.parse(raw);
      if (saved.theme) Object.assign(base.theme, saved.theme);
      if (saved.typo) Object.assign(base.typo, saved.typo);
      if (typeof saved.boxRadius === "number") base.boxRadius = saved.boxRadius;
      if (typeof saved.boxBorderW === "number") base.boxBorderW = saved.boxBorderW;
      if (saved.boxes) {
        Object.keys(base.boxes).forEach((k) => {
          if (saved.boxes[k]) Object.assign(base.boxes[k], saved.boxes[k]);
        });
      }
      if (saved.explorer) {
        if (saved.explorer.light) Object.assign(base.explorer.light, saved.explorer.light);
        if (saved.explorer.dark) Object.assign(base.explorer.dark, saved.explorer.dark);
      }
    } catch (e) {}
    return base;
  }

  let state = loadState();
  let activeSection = "theme";
  let explorerMode = "light";
  let blockFilter = "all";
  let searchQuery = "";
  let stepDemoIdx = -1;

  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
    updateChangedBadge();
    renderExportCSS();
  }

  function toast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 2000);
  }

  function copyText(text, label) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => toast("Đã sao chép " + label));
    } else {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      toast("Đã sao chép " + label);
    }
  }

  function countChanges() {
    const def = createDefaultState();
    let n = 0;
    Object.keys(def.theme).forEach((k) => { if (state.theme[k] !== def.theme[k]) n++; });
    Object.keys(def.typo).forEach((k) => { if (String(state.typo[k]) !== String(def.typo[k])) n++; });
    if (state.boxRadius !== def.boxRadius) n++;
    if (state.boxBorderW !== def.boxBorderW) n++;
    Object.keys(def.boxes).forEach((k) => {
      if (state.boxes[k].bg !== def.boxes[k].bg) n++;
      if (state.boxes[k].border !== def.boxes[k].border) n++;
    });
    ["light", "dark"].forEach((m) => {
      Object.keys(def.explorer[m]).forEach((k) => {
        if (state.explorer[m][k] !== def.explorer[m][k]) n++;
      });
    });
    return n;
  }

  function updateChangedBadge() {
    const n = countChanges();
    const badge = document.getElementById("changed-badge");
    badge.hidden = n === 0;
    badge.textContent = n + " thay đổi";
  }

  /* ==================== 3. NAVIGATION ==================== */
  function switchSection(sec) {
    activeSection = sec;
    document.querySelectorAll(".nav-item").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.section === sec);
    });
    document.querySelectorAll(".panel").forEach((p) => {
      p.classList.toggle("active", p.id === "sec-" + sec);
    });
    if (sec === "export") renderExportCSS();
  }

  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.addEventListener("click", () => switchSection(btn.dataset.section));
  });

  document.getElementById("btn-export-quick").addEventListener("click", () => switchSection("export"));
  document.getElementById("btn-reset-all").addEventListener("click", () => {
    state = createDefaultState();
    saveState();
    renderAll();
    toast("Đã khôi phục toàn bộ style mặc định");
  });

  /* ==================== 4. SECTION 1: THEME & COLORS ==================== */
  function renderThemePresets() {
    const wrap = document.getElementById("theme-presets");
    wrap.innerHTML = "";
    THEME_PRESETS.forEach((p) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "preset-chip";
      btn.innerHTML = `<span class="preset-dot" style="background:${p.dot}"></span>${p.name}`;
      btn.addEventListener("click", () => {
        Object.assign(state.theme, p.values);
        saveState();
        renderThemeControls();
        applyThemePreview();
        toast("Đã áp dụng preset: " + p.name);
      });
      wrap.appendChild(btn);
    });
  }

  function renderThemeControls() {
    const wrap = document.getElementById("theme-controls");
    wrap.innerHTML = "";
    const q = searchQuery.toLowerCase();

    THEME_GROUPS.forEach((g) => {
      const filtered = g.tokens.filter((t) => !q || t.label.toLowerCase().includes(q) || t.key.toLowerCase().includes(q));
      if (!filtered.length) return;
      const card = document.createElement("div");
      card.className = "group-card";
      card.innerHTML = `<div class="group-title">${g.title}</div>`;
      filtered.forEach((t) => {
        const val = state.theme[t.key];
        const row = document.createElement("div");
        row.className = "token-row";
        row.innerHTML = `
          <div class="token-meta"><strong>${t.label}</strong><code>${t.key}</code></div>
          <div class="token-input-wrap">
            <input type="color" class="color-swatch" value="${val}">
            <input type="text" class="text-input" value="${val}" spellcheck="false">
          </div>
        `;
        const colIn = row.querySelector('input[type="color"]');
        const txtIn = row.querySelector('input[type="text"]');
        colIn.addEventListener("input", () => {
          state.theme[t.key] = colIn.value;
          txtIn.value = colIn.value;
          applyThemePreview();
          saveState();
        });
        txtIn.addEventListener("change", () => {
          const v = txtIn.value.trim();
          if (/^#[0-9a-fA-F]{6}$/.test(v)) {
            state.theme[t.key] = v;
            colIn.value = v;
            applyThemePreview();
            saveState();
          } else {
            txtIn.value = state.theme[t.key];
          }
        });
        card.appendChild(row);
      });
      wrap.appendChild(card);
    });
  }

  function applyThemePreview() {
    const pv = document.getElementById("preview-course");
    const t = state.theme;
    pv.style.setProperty("--pv-bg", t["--course-bg"]);
    pv.style.setProperty("--pv-bg-subtle", t["--course-bg-subtle"]);
    pv.style.setProperty("--pv-text", t["--course-text"]);
    pv.style.setProperty("--pv-muted", t["--course-muted"]);
    pv.style.setProperty("--pv-border", t["--course-border"]);
    pv.style.setProperty("--pv-accent", t["--course-accent"]);
    pv.style.setProperty("--pv-accent-hover", t["--course-accent-hover"]);
    pv.style.setProperty("--pv-sb-bg", t["--course-sidebar-bg"]);
    pv.style.setProperty("--pv-sb-strong", t["--course-sidebar-text-strong"]);
    pv.style.setProperty("--pv-serif", state.typo.serif);
    pv.style.setProperty("--pv-sans", state.typo.sans);
    pv.style.setProperty("--pv-mono", state.typo.mono);
  }

  /* ==================== 5. SECTION 2: TYPOGRAPHY ==================== */
  function renderTypoControls() {
    const wrap = document.getElementById("typo-controls");
    wrap.innerHTML = "";

    const fontCard = document.createElement("div");
    fontCard.className = "group-card";
    fontCard.innerHTML = `<div class="group-title">Bộ Font chữ (course-theme.css)</div>`;
    [
      { key: "serif", label: "Font văn bản đọc", css: "--course-serif", opts: FONT_OPTIONS.serif },
      { key: "sans", label: "Font tiêu đề & UI", css: "--course-sans", opts: FONT_OPTIONS.sans },
      { key: "mono", label: "Font mã nguồn", css: "--course-mono", opts: FONT_OPTIONS.mono }
    ].forEach((f) => {
      const row = document.createElement("div");
      row.className = "token-row";
      const sel = document.createElement("select");
      sel.className = "select-input";
      f.opts.forEach((o) => {
        const opt = document.createElement("option");
        opt.value = o.val;
        opt.textContent = o.label;
        if (state.typo[f.key] === o.val) opt.selected = true;
        sel.appendChild(opt);
      });
      sel.addEventListener("change", () => {
        state.typo[f.key] = sel.value;
        applyTypoPreview();
        applyThemePreview();
        saveState();
      });
      row.innerHTML = `<div class="token-meta"><strong>${f.label}</strong><code>${f.css}</code></div>`;
      row.appendChild(sel);
      fontCard.appendChild(row);
    });
    wrap.appendChild(fontCard);

    const sizeCard = document.createElement("div");
    sizeCard.className = "group-card";
    sizeCard.innerHTML = `<div class="group-title">Kích thước &amp; Bố cục đọc</div>`;
    [
      { key: "bodySize", label: "Cỡ chữ nội dung", css: ".container.content font-size", min: 0.9, max: 1.25, step: 0.05, unit: "rem" },
      { key: "lineHeight", label: "Giãn dòng (line-height)", css: ".container.content line-height", min: 1.45, max: 1.95, step: 0.05, unit: "" },
      { key: "maxWidth", label: "Độ rộng cột đọc", css: ".container max-width", min: 38, max: 58, step: 1, unit: "rem" },
      { key: "h1Size", label: "Cỡ tiêu đề H1", css: ".container.content h1", min: 1.6, max: 2.5, step: 0.05, unit: "rem" },
      { key: "h2Size", label: "Cỡ tiêu đề H2", css: ".container.content h2", min: 1.2, max: 1.9, step: 0.05, unit: "rem" }
    ].forEach((s) => {
      const row = document.createElement("div");
      row.className = "token-row";
      row.innerHTML = `
        <div class="token-meta"><strong>${s.label}</strong><code>${s.css}</code></div>
        <div class="range-row">
          <input type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${state.typo[s.key]}">
          <span class="range-val">${state.typo[s.key]}${s.unit}</span>
        </div>
      `;
      const inp = row.querySelector("input");
      const valEl = row.querySelector(".range-val");
      inp.addEventListener("input", () => {
        state.typo[s.key] = Number(inp.value);
        valEl.textContent = inp.value + s.unit;
        applyTypoPreview();
        saveState();
      });
      sizeCard.appendChild(row);
    });
    wrap.appendChild(sizeCard);
  }

  function applyTypoPreview() {
    const pv = document.getElementById("preview-typo");
    const tp = state.typo;
    pv.style.fontFamily = tp.serif;
    pv.style.fontSize = tp.bodySize + "rem";
    pv.style.lineHeight = String(tp.lineHeight);
    pv.style.maxWidth = tp.maxWidth + "rem";
    pv.querySelectorAll(".tp-h1, .tp-h2, .tp-chapter").forEach((el) => { el.style.fontFamily = tp.sans; });
    pv.querySelector(".tp-h1").style.fontSize = tp.h1Size + "rem";
    pv.querySelector(".tp-h2").style.fontSize = tp.h2Size + "rem";
    pv.querySelectorAll("code").forEach((el) => { el.style.fontFamily = tp.mono; });
  }

  /* ==================== 6. SECTION 3: CONTENT BOXES ==================== */
  function renderBoxes() {
    const acadGrid = document.getElementById("academic-boxes-grid");
    const contGrid = document.getElementById("content-boxes-grid");
    acadGrid.innerHTML = "";
    contGrid.innerHTML = "";
    const q = searchQuery.toLowerCase();

    document.getElementById("box-radius").value = state.boxRadius;
    document.getElementById("box-radius-val").textContent = state.boxRadius + "px";
    document.getElementById("box-border-w").value = state.boxBorderW;
    document.getElementById("box-border-w-val").textContent = state.boxBorderW + "px";

    BOX_DEFAULTS.forEach((b) => {
      if (q && !b.id.toLowerCase().includes(q) && !b.name.toLowerCase().includes(q)) return;
      const cur = state.boxes[b.id];
      const item = document.createElement("div");
      item.className = "box-item";
      const snippet = b.group === "academic"
        ? `<div class="${b.id}" markdown="1">\n**${b.sampleTitle}**\n\n${b.sampleBody}\n</div>`
        : `<div class="content-box ${b.id}" markdown="1">\n**${b.sampleTitle}**\n\n${b.sampleBody}\n</div>`;

      item.innerHTML = `
        <div class="box-head">
          <code>.${b.id}</code>
          <button class="btn btn-sm" type="button">Copy Markdown</button>
        </div>
        <div class="box-preview ${b.isProof ? "is-proof" : ""}" style="background:${cur.bg}; border-left:${state.boxBorderW}px solid ${cur.border}; border-radius:${state.boxRadius}px;">
          <strong style="color:${b.group === "academic" ? cur.border : "#1e293b"}">${b.sampleTitle}</strong>
          <span>${b.sampleBody}</span>
        </div>
        <div class="box-controls">
          <label class="mini-color-group">Nền <input type="color" class="color-swatch" data-prop="bg" value="${cur.bg}"></label>
          <label class="mini-color-group">Viền trái <input type="color" class="color-swatch" data-prop="border" value="${cur.border}"></label>
        </div>
      `;

      item.querySelector("button").addEventListener("click", () => copyText(snippet, "." + b.id));
      const pv = item.querySelector(".box-preview");
      const strong = pv.querySelector("strong");
      item.querySelectorAll('input[type="color"]').forEach((inp) => {
        inp.addEventListener("input", () => {
          state.boxes[b.id][inp.dataset.prop] = inp.value;
          pv.style.background = state.boxes[b.id].bg;
          pv.style.borderLeftColor = state.boxes[b.id].border;
          if (b.group === "academic") strong.style.color = state.boxes[b.id].border;
          saveState();
        });
      });

      (b.group === "academic" ? acadGrid : contGrid).appendChild(item);
    });
  }

  document.getElementById("box-radius").addEventListener("input", (e) => {
    state.boxRadius = Number(e.target.value);
    renderBoxes();
    saveState();
  });
  document.getElementById("box-border-w").addEventListener("input", (e) => {
    state.boxBorderW = Number(e.target.value);
    renderBoxes();
    saveState();
  });

  /* ==================== 7. SECTION 4: EXPLORER STYLES ==================== */
  document.querySelectorAll(".seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      explorerMode = btn.dataset.exMode;
      document.querySelectorAll(".seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderExplorerControls();
      applyExplorerPreview();
    });
  });

  document.getElementById("btn-toggle-step").addEventListener("click", () => {
    stepDemoIdx = (stepDemoIdx + 2) % 3 - 1; // -1, 0, 1
    const c1 = document.getElementById("ex-card-1");
    const c2 = document.getElementById("ex-card-2");
    c1.classList.remove("is-active", "is-dim");
    c2.classList.remove("is-active", "is-dim");
    if (stepDemoIdx === 0) { c1.classList.add("is-active"); c2.classList.add("is-dim"); }
    if (stepDemoIdx === 1) { c2.classList.add("is-active"); c1.classList.add("is-dim"); }
  });

  function renderExplorerControls() {
    const wrap = document.getElementById("explorer-controls");
    wrap.innerHTML = "";
    const q = searchQuery.toLowerCase();
    const card = document.createElement("div");
    card.className = "group-card";
    card.innerHTML = `<div class="group-title">Biến màu Explorer (${explorerMode === "light" ? "Light Mode" : "Dark Mode"})</div>`;

    EXPLORER_TOKENS.forEach((t) => {
      if (q && !t.label.toLowerCase().includes(q) && !t.key.toLowerCase().includes(q)) return;
      const val = state.explorer[explorerMode][t.key];
      const row = document.createElement("div");
      row.className = "token-row";
      row.innerHTML = `
        <div class="token-meta"><strong>${t.label}</strong><code>${t.key}</code></div>
        <div class="token-input-wrap">
          <input type="color" class="color-swatch" value="${val}">
          <input type="text" class="text-input" value="${val}" spellcheck="false">
        </div>
      `;
      const colIn = row.querySelector('input[type="color"]');
      const txtIn = row.querySelector('input[type="text"]');
      colIn.addEventListener("input", () => {
        state.explorer[explorerMode][t.key] = colIn.value;
        txtIn.value = colIn.value;
        applyExplorerPreview();
        saveState();
      });
      txtIn.addEventListener("change", () => {
        const v = txtIn.value.trim();
        if (/^#[0-9a-fA-F]{6}$/.test(v)) {
          state.explorer[explorerMode][t.key] = v;
          colIn.value = v;
          applyExplorerPreview();
          saveState();
        } else {
          txtIn.value = state.explorer[explorerMode][t.key];
        }
      });
      card.appendChild(row);
    });
    wrap.appendChild(card);
  }

  function hexToRgba(hex, alpha) {
    const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex);
    if (!m) return `rgba(16, 185, 129, ${alpha})`;
    return `rgba(${parseInt(m[1], 16)}, ${parseInt(m[2], 16)}, ${parseInt(m[3], 16)}, ${alpha})`;
  }

  function applyExplorerPreview() {
    const pv = document.getElementById("preview-explorer");
    const m = state.explorer[explorerMode];
    pv.style.setProperty("--ex-bg", m["--bg"]);
    pv.style.setProperty("--ex-surface", m["--surface"]);
    pv.style.setProperty("--ex-border", m["--border"]);
    pv.style.setProperty("--ex-ink", m["--ink"]);
    pv.style.setProperty("--ex-ink-2", m["--ink-2"]);
    pv.style.setProperty("--ex-accent", m["--accent"]);
    pv.style.setProperty("--ex-accent-bright", m["--accent-bright"]);
    pv.style.setProperty("--ex-accent-soft", hexToRgba(m["--accent-bright"], 0.14));
    pv.style.setProperty("--ex-accent-glow", hexToRgba(m["--accent-bright"], 0.38));
    pv.style.setProperty("--ex-blue", m["--blue"]);
    pv.style.setProperty("--ex-svg-bg", m["--svg-bg"]);
    pv.style.setProperty("--ex-svg-board", m["--svg-board"]);
    pv.style.setProperty("--ex-svg-chip", m["--svg-chip"]);
    pv.style.setProperty("--ex-svg-chip-text", "#f8fafc");
    pv.style.setProperty("--ex-wire-on", m["--wire-on"]);
    pv.style.setProperty("--ex-dot", explorerMode === "light" ? "rgba(15,23,42,0.12)" : "rgba(226,232,240,0.09)");
  }

  /* ==================== 8. SECTION 5: 110 SVG BLOCKS ==================== */
  function getBlocksList() {
    if (window.CourseBlocks && Array.isArray(window.CourseBlocks.CATALOG)) {
      return window.CourseBlocks.CATALOG;
    }
    return [];
  }

  function renderBlocksFilters() {
    const bar = document.getElementById("blocks-filters");
    const list = getBlocksList();
    bar.innerHTML = "";
    const cats = ["all"].concat(Array.from(new Set(list.map((b) => b.category))));
    cats.forEach((cat) => {
      const count = cat === "all" ? list.length : list.filter((b) => b.category === cat).length;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "filter-chip" + (blockFilter === cat ? " active" : "");
      btn.textContent = (BLOCK_CAT_LABELS[cat] || cat) + ` (${count})`;
      btn.addEventListener("click", () => {
        blockFilter = cat;
        renderBlocksFilters();
        renderBlocksGrid();
      });
      bar.appendChild(btn);
    });
  }

  function renderBlocksGrid() {
    const grid = document.getElementById("blocks-grid");
    const list = getBlocksList();
    const q = searchQuery.toLowerCase();
    const filtered = list.filter((b) => {
      if (blockFilter !== "all" && b.category !== blockFilter) return false;
      if (!q) return true;
      return b.id.toLowerCase().includes(q) || b.vi.toLowerCase().includes(q) || b.en.toLowerCase().includes(q) || b.category.toLowerCase().includes(q);
    });
    document.getElementById("blocks-count").textContent = filtered.length + " / " + list.length + " blocks";
    grid.innerHTML = "";

    if (!filtered.length) {
      grid.innerHTML = `<p style="color:var(--ui-ink-3);grid-column:1/-1;">Không tìm thấy block phù hợp${list.length === 0 ? " (chưa nạp được ../public/blocks/blocks.js)" : ""}.</p>`;
      return;
    }

    filtered.forEach((b) => {
      const card = document.createElement("div");
      card.className = "block-card";
      const localSrc = "../public/blocks/" + b.file;
      const fallbackSrc = GITHUB_RAW_SVG_BASE + b.file;
      card.innerHTML = `
        <div class="block-thumb">
          <img src="${localSrc}" alt="${b.en}" loading="lazy" onerror="this.onerror=null;this.src='${fallbackSrc}';">
        </div>
        <div class="block-id">${b.id}</div>
        <div class="block-title">${b.vi}</div>
        <div class="block-dim">${b.en} · ${b.w}×${b.h}</div>
        <div class="block-actions">
          <button class="btn" data-copy="ek" type="button">Copy ExploreKit</button>
          <button class="btn" data-copy="img" type="button">Copy &lt;img&gt;</button>
        </div>
      `;
      card.querySelector('[data-copy="ek"]').addEventListener("click", () => {
        copyText(`K.block(svg, "${b.id}", 100, 120, ${b.w}, ${b.h}, { label: "${b.en}" });`, "ExploreKit: " + b.id);
      });
      card.querySelector('[data-copy="img"]').addEventListener("click", () => {
        copyText(`<img src="/public/blocks/${b.file}" alt="${b.en}" width="${b.w}">`, "<img>: " + b.id);
      });
      grid.appendChild(card);
    });
  }

  /* ==================== 9. SECTION 6: EXPORT CSS & JSON ==================== */
  function generateCSS(onlyChanged) {
    const def = createDefaultState();
    const lines = ["/* Generated by Template Style Manager (course-self-learning-template) */"];

    // 1. course-theme.css :root
    const rootLines = [];
    Object.keys(state.theme).forEach((k) => {
      if (!onlyChanged || state.theme[k] !== def.theme[k]) {
        rootLines.push(`  ${k}: ${state.theme[k]};`);
      }
    });
    if (!onlyChanged || state.typo.serif !== def.typo.serif) rootLines.push(`  --course-serif: ${state.typo.serif};`);
    if (!onlyChanged || state.typo.sans !== def.typo.sans) rootLines.push(`  --course-sans: ${state.typo.sans};`);
    if (!onlyChanged || state.typo.mono !== def.typo.mono) rootLines.push(`  --course-mono: ${state.typo.mono};`);
    if (rootLines.length) {
      lines.push("", "/* 1. public/css/course-theme.css */", ":root {", ...rootLines, "}");
    }

    // 2. Typography rules
    const typoLines = [];
    if (!onlyChanged || state.typo.maxWidth !== def.typo.maxWidth) {
      typoLines.push(`.container { max-width: ${state.typo.maxWidth}rem; }`);
    }
    if (!onlyChanged || state.typo.bodySize !== def.typo.bodySize || state.typo.lineHeight !== def.typo.lineHeight) {
      typoLines.push(`.container.content { font-size: ${state.typo.bodySize}rem; line-height: ${state.typo.lineHeight}; }`);
    }
    if (!onlyChanged || state.typo.h1Size !== def.typo.h1Size) {
      typoLines.push(`.container.content h1 { font-size: ${state.typo.h1Size}rem; }`);
    }
    if (!onlyChanged || state.typo.h2Size !== def.typo.h2Size) {
      typoLines.push(`.container.content h2 { font-size: ${state.typo.h2Size}rem; }`);
    }
    if (typoLines.length) {
      lines.push("", "/* 2. Typography & Layout overrides */", ...typoLines);
    }

    // 3. Content Boxes
    const boxLines = [];
    if (!onlyChanged || state.boxRadius !== def.boxRadius || state.boxBorderW !== def.boxBorderW) {
      boxLines.push(`.content-box { border-radius: ${state.boxRadius}px; border-left-width: ${state.boxBorderW}px; }`);
    }
    BOX_DEFAULTS.forEach((b) => {
      const c = state.boxes[b.id];
      const d = def.boxes[b.id];
      if (!onlyChanged || c.bg !== d.bg || c.border !== d.border) {
        if (b.group === "academic") {
          boxLines.push(`.${b.id} { --blk: ${c.border}; --blk-bg: ${c.bg}; border-left-color: ${c.border}; }`);
        } else {
          boxLines.push(`.${b.id} { background-color: ${c.bg}; border-left-color: ${c.border}; }`);
        }
      }
    });
    if (boxLines.length) {
      lines.push("", "/* 3. public/css/content-boxes.css */", ...boxLines);
    }

    // 4. Explorer Light & Dark
    const exLight = [];
    const exDark = [];
    EXPLORER_TOKENS.forEach((t) => {
      if (!onlyChanged || state.explorer.light[t.key] !== def.explorer.light[t.key]) {
        exLight.push(`  ${t.key}: ${state.explorer.light[t.key]};`);
      }
      if (!onlyChanged || state.explorer.dark[t.key] !== def.explorer.dark[t.key]) {
        exDark.push(`  ${t.key}: ${state.explorer.dark[t.key]};`);
      }
    });
    if (exLight.length || exDark.length) {
      lines.push("", "/* 4. explore/explore.css */");
      if (exLight.length) lines.push(":root {", ...exLight, "}");
      if (exDark.length) lines.push('[data-theme="dark"] {', ...exDark, "}");
    }

    if (lines.length === 1) {
      lines.push("", "/* Chưa có thay đổi nào so với cấu hình mặc định của repo template. */");
    }
    return lines.join("\n");
  }

  function renderExportCSS() {
    const onlyChanged = document.getElementById("export-only-changed").checked;
    document.getElementById("css-output").textContent = generateCSS(onlyChanged);
  }

  document.getElementById("export-only-changed").addEventListener("change", renderExportCSS);
  document.getElementById("btn-copy-css").addEventListener("click", () => {
    copyText(document.getElementById("css-output").textContent, "CSS overrides");
  });
  document.getElementById("btn-download-css").addEventListener("click", () => {
    const blob = new Blob([document.getElementById("css-output").textContent], { type: "text/css;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "template-styles.css";
    a.click();
    URL.revokeObjectURL(a.href);
    toast("Đã tải template-styles.css");
  });
  document.getElementById("btn-export-json").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "template-style-config.json";
    a.click();
    URL.revokeObjectURL(a.href);
    toast("Đã xuất template-style-config.json");
  });
  document.getElementById("input-import-json").addEventListener("change", (e) => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result));
        localStorage.setItem(STORAGE_KEY, JSON.stringify(parsed));
        state = loadState();
        renderAll();
        toast("Đã nhập cấu hình JSON thành công");
      } catch (err) {
        toast("Tệp JSON không hợp lệ");
      }
    };
    reader.readAsText(file);
    e.target.value = "";
  });

  /* ==================== 10. GLOBAL SEARCH & BOOT ==================== */
  document.getElementById("global-search").addEventListener("input", (e) => {
    searchQuery = e.target.value.trim();
    renderThemeControls();
    renderBoxes();
    renderExplorerControls();
    renderBlocksGrid();
  });

  function renderAll() {
    renderThemePresets();
    renderThemeControls();
    applyThemePreview();
    renderTypoControls();
    applyTypoPreview();
    renderBoxes();
    renderExplorerControls();
    applyExplorerPreview();
    renderBlocksFilters();
    renderBlocksGrid();
    updateChangedBadge();
    renderExportCSS();
  }

  renderAll();

  window.addEventListener("load", () => {
    if (typeof window.renderMathInElement === "function") {
      try {
        window.renderMathInElement(document.getElementById("preview-typo"), {
          delimiters: [
            { left: "$$", right: "$$", display: true },
            { left: "$", right: "$", display: false }
          ],
          throwOnError: false
        });
      } catch (e) {}
    }
  });
})();
