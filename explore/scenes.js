/* Cảnh tương tác mẫu dựng từ ExploreKit & thư viện 56 Block SVG (public/blocks/) */
window.EXPLORE_SCENES = {};

(function () {
  const K = window.ExploreKit;

  /* 1. LEVEL 1: OVERVIEW (IT Hardware + CS/AI + Math Pillars) */
  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg,
      L === "en" ? "Course Explorer Template — Powered by 56 Shared SVG Blocks" : "Khung Khám phá Khóa học — Dựng từ 56 Block SVG Dùng chung",
      L === "en" ? "Click any domain card with ↗ to see live scenes composed with ExploreKit.block()" : "Bấm vào từng nhóm có dấu ↗ để xem các sơ đồ ghép trực tiếp bằng ExploreKit.block()"
    );

    const c1 = K.card(svg, 42, 100, 274, 466, {
      accent: "#10b981", badge: L === "en" ? "DOMAIN 1 · HARDWARE" : "LĨNH VỰC 1 · PHẦN CỨNG",
      title: L === "en" ? "Systems & Hardware" : "Hệ thống & Phần cứng",
      sub: "CPU · GPU · RAM · PCIe · I/O",
      targetId: "systems-stack", go: go
    });
    K.block(svg, "cpu", 70, 200, 100, 100, { label: "CPU", targetId: "systems-stack", go: go });
    K.block(svg, "ram", 190, 200, 96, 100, { label: "RAM", targetId: "systems-stack", go: go });
    K.block(svg, "gpu", 64, 344, 230, 100, { label: "GPU (PCIe x16)", targetId: "systems-stack", go: go });

    const c2 = K.card(svg, 343, 100, 274, 466, {
      accent: "#2563eb", badge: L === "en" ? "DOMAIN 2 · CS & AI" : "LĨNH VỰC 2 · CS & AI",
      title: L === "en" ? "CS, Cloud & AI" : "Thuật toán, Cloud & AI",
      sub: "Tree · Graph · DB · Neural Net",
      targetId: "cs-ai-stack", go: go
    });
    K.block(svg, "binary-tree", 368, 200, 106, 94, { label: "BST", targetId: "cs-ai-stack", go: go });
    K.block(svg, "database", 492, 200, 96, 94, { label: "Database", targetId: "cs-ai-stack", go: go });
    K.block(svg, "neural-net", 390, 344, 180, 118, { label: "Neural Net", targetId: "cs-ai-stack", go: go });

    const c3 = K.card(svg, 644, 100, 274, 466, {
      accent: "#7c3aed", badge: L === "en" ? "DOMAIN 3 · MATH" : "LĨNH VỰC 3 · TOÁN HỌC",
      title: L === "en" ? "Calculus & Math" : "Giải tích & Toán ĐH",
      sub: "∫ Riemann · Matrix · Stokes",
      targetId: "math-stack", go: go
    });
    K.block(svg, "integral-riemann", 670, 200, 106, 94, { label: "Riemann", targetId: "math-stack", go: go });
    K.block(svg, "matrix-grid", 790, 200, 106, 94, { label: "Matrix", targetId: "math-stack", go: go });
    K.block(svg, "stokes-boundary", 698, 344, 166, 118, { label: "Stokes ∫∂Ω ω", targetId: "math-stack", go: go });

    const steps = [
      { ch: "01", title: { vi: "Phần cứng & Hệ thống", en: "Hardware & Systems" }, desc: { vi: "Ghép nhanh sơ đồ máy tính, GPU, bộ nhớ và cụm HPC từ block có sẵn.", en: "Assemble PC, GPU, memory, and HPC diagrams from ready-made blocks." } },
      { ch: "02", title: { vi: "CS, Cloud & AI", en: "CS, Cloud & AI" }, desc: { vi: "Minh họa cấu trúc dữ liệu, mạng dịch vụ, cơ sở dữ liệu và mạng nơ-ron.", en: "Illustrate data structures, cloud pipelines, databases, and neural nets." } },
      { ch: "03", title: { vi: "Toán học trực quan", en: "Visual Mathematics" }, desc: { vi: "Dựng bản đồ Giải tích, Đại số tuyến tính, Xác suất, Tô-pô và Tối ưu hóa.", en: "Build concept maps for Calculus, Linear Algebra, Probability, Topology & Optimization." } }
    ];
    const cards = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) {
      cards.forEach(function (c, idx) { c.style.opacity = (i < 0 || i === idx) ? "1" : "0.35"; });
    });
  };

  /* 2. LEVEL 2: SYSTEMS-STACK (Inside-the-Computer composed via shared blocks) */
  window.EXPLORE_SCENES["systems-stack"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg,
      L === "en" ? "Desktop Computer — Composed from Shared SVG Blocks" : "Hệ thống Máy tính — Ghép trực tiếp từ Block SVG Dùng chung",
      L === "en" ? "Click the CPU block (↗) to zoom inside to Level 3: Control Unit, Registers, ALU & Cache" : "Bấm vào block CPU (↗) để phóng sâu vào Cấp 3: Control Unit, Thanh ghi, ALU & Cache"
    );

    // Peripherals on left
    const bMon = K.block(svg, "monitor", 42, 116, 196, 152, { label: L === "en" ? "Monitor" : "Màn hình" });
    const bCam = K.block(svg, "webcam", 96, 78, 86, 44);
    const bSpk = K.block(svg, "speaker", 252, 128, 72, 126, { label: L === "en" ? "Speaker" : "Loa" });
    const bKey = K.block(svg, "keyboard", 42, 316, 180, 74, { label: L === "en" ? "Keyboard" : "Bàn phím" });
    const bMou = K.block(svg, "mouse", 242, 306, 68, 92, { label: L === "en" ? "Mouse" : "Chuột" });
    const bPrt = K.block(svg, "printer", 42, 434, 118, 100, { label: L === "en" ? "Printer" : "Máy in" });
    const bPad = K.block(svg, "gamepad", 180, 446, 122, 86, { label: L === "en" ? "Gamepad" : "Tay cầm" });

    // Dashed cables into PC case
    K.connector(svg, 238, 192, 366, 192, { color: "slate", dashed: true });
    K.connector(svg, 310, 352, 366, 310, { color: "slate", dashed: true });
    K.connector(svg, 302, 488, 366, 360, { color: "slate", dashed: true });

    // PC Tower Case & Emerald Motherboard
    svg.appendChild(K.el("rect", { x: 366, y: 92, width: 554, height: 492, rx: 20, fill: "#f1f5f9", stroke: "#94a3b8", "stroke-width": "2.4" }));
    svg.appendChild(K.el("rect", { x: 388, y: 114, width: 510, height: 342, rx: 14, fill: "#0f5132", stroke: "#0a3d2e", "stroke-width": "2.2" }));

    const bIO = K.block(svg, "io-ports", 402, 138, 56, 148, { label: "I/O", labelColor: "#f8fafc" });
    const bCPU = K.block(svg, "cpu", 476, 134, 146, 146, { label: "CPU", labelColor: "#f8fafc", targetId: "cpu-internals", go: go });
    const bRAM = K.block(svg, "ram", 644, 136, 126, 142, { label: "RAM", labelColor: "#f8fafc" });
    const bFan = K.block(svg, "cooling-fan", 788, 148, 92, 92, { label: L === "en" ? "Fan" : "Tản nhiệt", labelColor: "#f8fafc" });
    const bGPU = K.block(svg, "gpu", 454, 318, 390, 118, { label: "GPU (PCIe x16)", labelColor: "#f8fafc" });

    // Bottom PSU & SSD
    const bPSU = K.block(svg, "psu", 392, 472, 232, 96, { label: "PSU" });
    const bSSD = K.block(svg, "ssd", 652, 474, 240, 92, { label: "NVMe SSD" });

    const steps = [
      { ch: "01", title: { vi: "Thiết bị ngoại vi (I/O)", en: "Input/Output Peripherals" }, desc: { vi: "Tín hiệu từ bàn phím, chuột, webcam đi vào cổng I/O của thùng máy.", en: "Signals from keyboard, mouse, and webcam enter the chassis via I/O Ports." } },
      { ch: "01", title: { vi: "CPU & RAM trên Bo mạch chủ", en: "CPU & RAM on Motherboard" }, desc: { vi: "CPU nạp lệnh và dữ liệu từ RAM qua bus tốc độ cao để xử lý.", en: "CPU fetches instructions and data from RAM over high-speed buses." } },
      { ch: "02", title: { vi: "Tăng tốc song song bằng GPU", en: "GPU Parallel Acceleration" }, desc: { vi: "Tác vụ đồ họa và ma trận AI được đẩy sang GPU qua khe PCIe x16.", en: "Graphics and AI matrix workloads offload to the GPU over PCIe x16." } },
      { ch: "02", title: { vi: "Phóng sâu vào bên trong CPU", en: "Zoom inside the CPU" }, desc: { vi: "Bấm vào block CPU ↗ để xem chu trình Fetch–Decode–Execute ở Cấp 3.", en: "Click the CPU ↗ block to animate the Level 3 Fetch–Decode–Execute cycle." } }
    ];
    return K.stepController(ctx, steps, function (i) {
      [bMon, bCam, bSpk, bKey, bMou, bPrt, bPad, bIO].forEach(function (g) { g.style.opacity = (i < 0 || i === 0) ? "1" : "0.35"; });
      [bCPU, bRAM, bFan].forEach(function (g) { g.style.opacity = (i < 0 || i === 1 || i === 3) ? "1" : "0.35"; });
      bGPU.style.opacity = (i < 0 || i === 2) ? "1" : "0.35";
      [bPSU, bSSD].forEach(function (g) { g.style.opacity = (i < 0) ? "1" : "0.45"; });
    });
  };

  /* 3. LEVEL 3: CPU-INTERNALS (Control Unit -> Registers -> ALU -> Cache) */
  window.EXPLORE_SCENES["cpu-internals"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg,
      L === "en" ? "Inside the CPU: Fetch → Decode → Execute → Writeback" : "Bên trong CPU: Nạp lệnh → Giải mã → Thực thi → Ghi kết quả",
      L === "en" ? "Built in 6 lines using ExploreKit.block() with control-unit, registers, alu, and cache" : "Dựng gọn chỉ với 4 lời gọi ExploreKit.block(): control-unit, registers, alu và cache"
    );

    const bCU = K.block(svg, "control-unit", 72, 160, 180, 140, { label: "1. Control Unit" });
    const bReg = K.block(svg, "registers", 360, 160, 180, 140, { label: "2. Register File" });
    const bALU = K.block(svg, "alu", 660, 150, 180, 156, { label: "3. ALU" });
    const bCache = K.block(svg, "cache", 360, 386, 220, 156, { label: "4. L1 / L2 / L3 Cache" });

    K.connector(svg, 256, 230, 352, 230, { color: "amber", arrow: true });
    K.connector(svg, 544, 230, 652, 230, { color: "blue", arrow: true });
    K.connector(svg, 750, 336, 588, 456, { color: "emerald", arrow: true, dashed: true });
    K.connector(svg, 354, 456, 162, 332, { color: "violet", arrow: true, dashed: true });

    const steps = [
      { ch: "02", title: { vi: "Fetch & Decode (Control Unit)", en: "Fetch & Decode (Control Unit)" }, desc: { vi: "Khối điều khiển giải mã opcode và phát tín hiệu điều khiển đường dữ liệu.", en: "Control Unit decodes the opcode and asserts datapath control signals." } },
      { ch: "02", title: { vi: "Đọc toán hạng (Register File)", en: "Read Operands (Register File)" }, desc: { vi: "Thanh ghi cấp hai toán hạng nguồn chỉ trong ~1 chu kỳ xung nhịp.", en: "Register File supplies two source operands in ~1 clock cycle." } },
      { ch: "02", title: { vi: "Tính toán (ALU)", en: "Compute (ALU)" }, desc: { vi: "ALU thực hiện phép cộng/trừ/logic/so sánh và cập nhật cờ trạng thái.", en: "ALU executes arithmetic/logic operations and updates condition flags." } },
      { ch: "02", title: { vi: "Truy cập bộ nhớ đệm (Cache)", en: "Memory Access (Cache)" }, desc: { vi: "Lệnh Load/Store đọc ghi nhanh vào L1/L2 Cache thay vì chờ RAM chậm.", en: "Load/Store instructions hit L1/L2 Cache instead of stalling on main RAM." } }
    ];
    const items = [bCU, bReg, bALU, bCache];
    return K.stepController(ctx, steps, function (i) {
      items.forEach(function (g, idx) { g.style.opacity = (i < 0 || i === idx) ? "1" : "0.28"; });
    });
  };

  /* 4. LEVEL 2: CS-AI-STACK */
  window.EXPLORE_SCENES["cs-ai-stack"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg,
      L === "en" ? "CS, Cloud, AI & Security Pipeline" : "Kiến trúc Phần mềm, Cloud, AI & Bảo mật",
      L === "en" ? "End-to-end encrypted request flow composed from shared CS & Network SVG blocks" : "Luồng yêu cầu mã hóa đầu-cuối ghép từ các block Mạng, Cấu trúc dữ liệu, AI & Bảo mật"
    );

    const bCloud = K.block(svg, "cloud-network", 44, 150, 150, 108, { label: "Client / Cloud" });
    const bLock = K.block(svg, "lock-crypto", 84, 340, 110, 118, { label: "TLS / AES" });
    const bGW = K.block(svg, "api-gateway", 256, 150, 150, 112, { label: "API Gateway" });
    const bLB = K.block(svg, "load-balancer", 256, 340, 150, 112, { label: "Load Balancer" });
    const bTree = K.block(svg, "binary-tree", 476, 130, 148, 128, { label: "Index / BST" });
    const bNN = K.block(svg, "neural-net", 468, 336, 166, 128, { label: "Neural Net" });
    const bDB = K.block(svg, "database", 726, 224, 146, 156, { label: "Database" });

    K.connector(svg, 198, 204, 250, 204, { color: "blue", arrow: true });
    K.connector(svg, 331, 286, 331, 334, { color: "amber", arrow: true });
    K.connector(svg, 410, 204, 470, 194, { color: "emerald", arrow: true });
    K.connector(svg, 410, 396, 464, 396, { color: "violet", arrow: true });
    K.connector(svg, 636, 194, 720, 280, { color: "blue", arrow: true });
    K.connector(svg, 636, 396, 720, 330, { color: "emerald", arrow: true });

    const steps = [
      { ch: "01", title: { vi: "Kết nối & Mã hóa TLS", en: "Client & TLS Encryption" }, desc: { vi: "Lưu lượng từ Internet được xác thực và mã hóa trước khi vào hệ thống.", en: "Internet traffic is authenticated and encrypted before entering the backend." } },
      { ch: "02", title: { vi: "API Gateway & Cân bằng tải", en: "API Gateway & Load Balancer" }, desc: { vi: "Phân tuyến yêu cầu đều tới các cụm xử lý dịch vụ bên trong.", en: "Routes and balances incoming requests across backend worker pods." } },
      { ch: "02", title: { vi: "Thuật toán & Suy luận AI", en: "Algorithms & AI Inference" }, desc: { vi: "Tra cứu chỉ mục O(log n) trên cây BST và chạy suy luận mạng nơ-ron.", en: "Performs O(log n) tree lookups and deep neural network inference." } },
      { ch: "03", title: { vi: "Lưu trữ bền vững (Database)", en: "Persistent Storage (Database)" }, desc: { vi: "Ghi kết quả nhất quán xuống cơ sở dữ liệu quan hệ hoặc Key-Value.", en: "Persists consistent results into relational or key-value storage." } }
    ];
    return K.stepController(ctx, steps, function (i) {
      [bCloud, bLock].forEach(function (g) { g.style.opacity = (i < 0 || i === 0) ? "1" : "0.28"; });
      [bGW, bLB].forEach(function (g) { g.style.opacity = (i < 0 || i === 1) ? "1" : "0.28"; });
      [bTree, bNN].forEach(function (g) { g.style.opacity = (i < 0 || i === 2) ? "1" : "0.28"; });
      bDB.style.opacity = (i < 0 || i === 3) ? "1" : "0.28";
    });
  };

  /* 5. LEVEL 2: MATH-STACK */
  window.EXPLORE_SCENES["math-stack"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg,
      L === "en" ? "Mathematics Concept Map — Calculus, Algebra, Probability & Topology" : "Bản đồ Toán học — Giải tích, Đại số, Xác suất, Tô-pô & Tối ưu",
      L === "en" ? "Composed with shared Math SVG blocks: ready for any math course /explore/ page" : "Ghép từ các block Toán học dùng chung — sẵn sàng nhân bản cho mọi khóa Toán"
    );

    const bLim = K.block(svg, "limit-eps-delta", 56, 124, 156, 136, { label: "ε–δ Limits" });
    const bDer = K.block(svg, "derivative-tangent", 286, 124, 156, 136, { label: "Derivatives" });
    const bInt = K.block(svg, "integral-riemann", 516, 124, 156, 136, { label: "Riemann ∫" });
    const bStk = K.block(svg, "stokes-boundary", 746, 124, 156, 136, { label: "Stokes ∂Ω" });

    const bMat = K.block(svg, "matrix-grid", 56, 360, 156, 136, { label: "Linear Algebra" });
    const bEig = K.block(svg, "eigen-transform", 286, 360, 156, 136, { label: "Eigen Av=λv" });
    const bPrb = K.block(svg, "bell-curve", 516, 360, 156, 136, { label: "Probability" });
    const bOpt = K.block(svg, "optimization-valley", 746, 360, 156, 136, { label: "Optimization" });

    K.connector(svg, 218, 192, 280, 192, { color: "emerald", arrow: true });
    K.connector(svg, 448, 192, 510, 192, { color: "amber", arrow: true });
    K.connector(svg, 678, 192, 740, 192, { color: "violet", arrow: true });
    K.connector(svg, 218, 428, 280, 428, { color: "blue", arrow: true });
    K.connector(svg, 448, 428, 510, 428, { color: "blue", arrow: true });
    K.connector(svg, 678, 428, 740, 428, { color: "rose", arrow: true });

    const steps = [
      { ch: "01", title: { vi: "Trục Giải tích (Hàng trên)", en: "Calculus Axis (Top Row)" }, desc: { vi: "Đi từ Giới hạn ε–δ → Đạo hàm → Tích phân Riemann → Công thức Stokes.", en: "Flows from ε–δ Limits → Derivatives → Riemann Integrals → Generalized Stokes." } },
      { ch: "02", title: { vi: "Trục Đại số & Xác suất (Hàng dưới)", en: "Algebra & Probability Axis (Bottom)" }, desc: { vi: "Ma trận và Trị riêng tạo nền tảng cho Phân phối xác suất và Tối ưu lồi.", en: "Matrices and Eigenvalues power Probability distributions and Convex Optimization." } },
      { ch: "03", title: { vi: "Tích hợp vào mọi khóa học", en: "Ready for Every Course" }, desc: { vi: "Mỗi khóa Toán chỉ cần chỉnh data.js và scenes.js để dựng trang /explore/ riêng.", en: "Each Math course simply customizes data.js and scenes.js to ship its own /explore/." } }
    ];
    return K.stepController(ctx, steps, function (i) {
      [bLim, bDer, bInt, bStk].forEach(function (g) { g.style.opacity = (i < 0 || i === 0 || i === 2) ? "1" : "0.28"; });
      [bMat, bEig, bPrb, bOpt].forEach(function (g) { g.style.opacity = (i < 0 || i === 1 || i === 2) ? "1" : "0.28"; });
    });
  };

  /* Boot the reusable Explorer Engine */
  window.CourseExplorer.init({
    storagePrefix: "template-explore",
    rootId: "overview",
    brand: { vi: "Khám phá Khóa học", en: "Course Explorer" },
    pageTitle: { vi: "Khám phá Khóa học — Course Explorer", en: "Course Explorer — Self-Learning Template" },
    ovTitle: { vi: "Bản đồ tổng quan 3 cấp", en: "3-Level Overview Map" },
    ovSub: { vi: "Bấm vào bất kỳ chủ đề mẫu nào để kiểm thử Engine Explorer & Thư viện Block SVG.", en: "Click any starter node to preview the Explorer Engine & Shared SVG Block Library." },
    ovPh: { vi: "Tìm nhanh (CPU, GPU, ALU, Database, Neural, Calculus, Matrix...)", en: "Quick filter (CPU, GPU, ALU, Database, Neural, Calculus, Matrix...)" },
    chapters: window.EXPLORE_CHAPTERS,
    nodes: window.EXPLORE_NODES,
    scenes: window.EXPLORE_SCENES
  });
})();
