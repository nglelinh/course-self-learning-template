/* Dữ liệu mẫu 3 cấp cho Course Explorer — thay nội dung theo từng khóa học cụ thể */
window.EXPLORE_CHAPTERS = {
  "01": { vi: "Tổng quan & Nền tảng", en: "Overview & Foundations" },
  "02": { vi: "Cấu trúc cốt lõi", en: "Core Structures" },
  "03": { vi: "Ứng dụng & Tổng hợp", en: "Applications & Synthesis" }
};

window.EXPLORE_NODES = {
  "overview": {
    id: "overview",
    level: 1,
    parent: null,
    scene: "overview",
    children: ["systems-stack", "cs-ai-stack", "math-stack"],
    rel: [],
    chapters: ["01", "02", "03"],
    title: {
      vi: "Bản đồ Khám phá — Mẫu chuẩn IT & Toán học",
      en: "Course Explorer — IT & Math Starter Blueprint"
    },
    lead: {
      vi: "Mẫu Explorer 3 cấp dựng trực tiếp từ thư viện 56 Block SVG dùng chung (public/blocks/). Bấm vào từng nhóm có dấu ↗ để xem cách ghép block thành sơ đồ tương tác.",
      en: "A 3-level starter Explorer built directly with the shared 56-block SVG library (public/blocks/). Click any ↗ group to inspect live block-composed diagrams."
    },
    what: {
      vi: "Khung Explore cho phép người học phóng sâu từ bức tranh toàn cảnh xuống từng cơ chế chi tiết mà không bị ngợp chữ, kết hợp sơ đồ SVG tương tác bên trái và bảng giải thích 5 mục bên phải.",
      en: "The Explorer framework lets learners zoom from high-level architecture down to inner mechanisms, pairing an interactive SVG stage on the left with a 5-section guide on the right."
    },
    how: {
      vi: "Mỗi cảnh chỉ cần vài dòng gọi ExploreKit.block(svg, 'cpu', ...) và ExploreKit.connector(...) thay vì vẽ tay hàng trăm dòng SVG lặp lại.",
      en: "Each scene needs only a few calls to ExploreKit.block(svg, 'cpu', ...) and ExploreKit.connector(...) instead of hand-coding hundreds of repetitive SVG paths."
    },
    why: {
      vi: "Tách riêng dữ liệu (data.js) và cảnh vẽ (scenes.js) khỏi engine dùng chung (explore-engine.js) giúp mọi khóa học mới triển khai trang /explore/ nhất quán chỉ trong vài phút.",
      en: "Separating data (data.js) and scenes (scenes.js) from the shared engine (explore-engine.js) lets any new course launch a consistent /explore/ page in minutes."
    },
    specs: [
      [{ vi: "Thư viện hình khối", en: "Shared Block Library" }, { vi: "56 block SVG (IT, Phần cứng, Mạng, CS, AI, Toán)", en: "56 SVG blocks (IT, Hardware, Network, CS, AI, Math)" }],
      [{ vi: "Điều hướng", en: "Navigation" }, { vi: "Breadcrumb · Chipbar · Overview Map tìm tức thì", en: "Breadcrumb · Chipbar · Instant Overview Map" }],
      [{ vi: "Chế độ hiển thị", en: "Display modes" }, { vi: "Song ngữ VI/EN (?lang=en) · Sáng/Tối", en: "Bilingual VI/EN (?lang=en) · Light/Dark" }]
    ],
    fact: {
      vi: "Mở trang ../public/blocks/index.html để xem toàn bộ 56 block SVG và bấm copy nhanh mã ExploreKit.block(...) cho khóa học của bạn.",
      en: "Open ../public/blocks/index.html to browse all 56 SVG blocks and 1-click copy ExploreKit.block(...) snippets for your course."
    }
  },

  "systems-stack": {
    id: "systems-stack",
    level: 2,
    parent: "overview",
    scene: "systems-stack",
    children: ["cpu-internals"],
    rel: ["cs-ai-stack"],
    chapters: ["01", "02"],
    title: {
      vi: "Kiến trúc Máy tính & Hệ thống Song song",
      en: "Computer Architecture & Parallel Systems"
    },
    lead: {
      vi: "Sơ đồ ghép trực tiếp từ các block cpu, ram, gpu, ssd, psu, monitor, mouse, keyboard trong public/blocks/.",
      en: "Diagram composed directly from shared cpu, ram, gpu, ssd, psu, monitor, mouse, and keyboard blocks in public/blocks/."
    },
    what: {
      vi: "Minh họa cách một hệ thống máy tính hoàn chỉnh nối thiết bị ngoại vi (Monitor, Keyboard, Mouse) với khối tính toán trung tâm (CPU, RAM, GPU, SSD).",
      en: "Demonstrates how a complete computer connects peripherals (Monitor, Keyboard, Mouse) with core compute and memory units (CPU, RAM, GPU, SSD)."
    },
    how: {
      vi: "Dữ liệu đi từ thiết bị nhập qua I/O Ports vào RAM, được CPU/GPU xử lý song song và xuất ra màn hình hoặc lưu xuống NVMe SSD.",
      en: "Data flows from input devices through I/O Ports into RAM, gets processed by CPU/GPU, and outputs to the display or NVMe SSD."
    },
    why: {
      vi: "Dùng chung đúng một bộ block đảm bảo khóa Kiến trúc Máy tính, Hệ điều hành, Mạng và Tính toán Song song có ngôn ngữ hình ảnh thống nhất 100%.",
      en: "Sharing one block set guarantees 100% visual consistency across Computer Architecture, OS, Networking, and Parallel Computing courses."
    },
    specs: [
      [{ vi: "Block sử dụng", en: "Blocks used" }, "monitor, keyboard, mouse, cpu, ram, gpu, ssd, psu"],
      [{ vi: "Phóng sâu Cấp 3", en: "Level 3 drill-down" }, { vi: "Bấm vào block CPU ↗ để xem ALU, CU & Registers", en: "Click the CPU ↗ block to inspect ALU, CU & Registers" }]
    ],
    fact: {
      vi: "Bấm trực tiếp vào khối CPU trên sơ đồ để xem ví dụ phóng to Cấp 3 vào bên trong vi kiến trúc!",
      en: "Click the CPU block right on the canvas to test Level 3 micro-architecture zoom!"
    }
  },

  "cpu-internals": {
    id: "cpu-internals",
    level: 3,
    parent: "systems-stack",
    scene: "cpu-internals",
    children: [],
    rel: ["systems-stack"],
    chapters: ["02"],
    title: {
      vi: "Bên trong CPU — Control Unit, ALU, Registers & Cache",
      en: "Inside the CPU — Control Unit, ALU, Registers & Cache"
    },
    lead: {
      vi: "Chu trình Fetch → Decode → Execute → Writeback dựng từ các block control-unit, registers, alu và cache.",
      en: "Fetch → Decode → Execute → Writeback cycle composed from control-unit, registers, alu, and cache blocks."
    },
    what: {
      vi: "Mọi lệnh máy đều đi qua 4 thành phần cơ bản: Control Unit giải mã lệnh, Register File cung cấp toán hạng tức thì (~1 chu kỳ), ALU thực hiện phép tính số học/logic và Cache lưu đệm dữ liệu gần nhân nhất.",
      en: "Every machine instruction flows through four core blocks: Control Unit decodes, Register File supplies instant operands (~1 cycle), ALU computes, and Cache buffers nearby memory."
    },
    how: {
      vi: "Chạy nút '▶ Chạy mô phỏng' bên dưới để theo dõi 4 bước chu trình lệnh sáng lần lượt qua từng block.",
      en: "Press '▶ Animate' below to watch the 4-stage instruction cycle highlight each block in sequence."
    },
    why: {
      vi: "Hiểu đường đi dữ liệu (datapath) trong CPU giúp giải thích vì sao tối ưu cache locality và pipelining tăng tốc chương trình hàng chục lần.",
      en: "Understanding the CPU datapath explains why cache locality and pipelining yield order-of-magnitude speedups."
    },
    specs: [
      [{ vi: "Độ trễ Thanh ghi", en: "Register latency" }, "~1 cycle"],
      [{ vi: "Độ trễ L1 Cache", en: "L1 Cache latency" }, "~4 cycles"],
      [{ vi: "Block sử dụng", en: "Blocks used" }, "control-unit, registers, alu, cache"]
    ],
    fact: {
      vi: "Mỗi block SVG đều giữ nguyên sắc nét dù phóng to lên màn hình 4K hay thu nhỏ trên điện thoại.",
      en: "Every SVG block stays razor-sharp whether scaled up on a 4K monitor or down on a phone."
    }
  },

  "cs-ai-stack": {
    id: "cs-ai-stack",
    level: 2,
    parent: "overview",
    scene: "cs-ai-stack",
    children: [],
    rel: ["systems-stack", "math-stack"],
    chapters: ["02", "03"],
    title: {
      vi: "Khoa học Máy tính, Mạng, AI & Bảo mật",
      en: "Computer Science, Cloud, AI & Security"
    },
    lead: {
      vi: "Ghép nhanh sơ đồ kiến trúc phần mềm, cấu trúc dữ liệu và pipeline AI từ các block database, api-gateway, binary-tree, neural-net, lock-crypto.",
      en: "Compose software architectures, data structures, and AI pipelines from database, api-gateway, binary-tree, neural-net, and lock-crypto blocks."
    },
    what: {
      vi: "Thư viện mở rộng vượt ra ngoài phần cứng để phục vụ các khóa Thuật toán, Cơ sở dữ liệu, Hệ phân tán, Học sâu và Mật mã học.",
      en: "The library extends far beyond hardware to support Algorithms, Databases, Distributed Systems, Deep Learning, and Cryptography courses."
    },
    how: {
      vi: "Người dùng gửi yêu cầu qua API Gateway được mã hóa (Lock/Key), Load Balancer điều phối tới dịch vụ chứa cấu trúc dữ liệu (Hash Table, Tree) hoặc mô hình Neural Network và lưu vào Database.",
      en: "Requests enter via an encrypted API Gateway, pass through a Load Balancer into services powered by Data Structures or Neural Networks, and persist to a Database."
    },
    why: {
      vi: "Giúp sinh viên thấy rõ bức tranh nối liền từ toán học nền tảng → thuật toán → dịch vụ phần mềm → phần cứng thực thi.",
      en: "Shows learners the continuous stack from mathematical foundations → algorithms → cloud services → physical hardware."
    },
    specs: [
      [{ vi: "Block Mạng & Cloud", en: "Network & Cloud blocks" }, "api-gateway, load-balancer, container-pod, database, cloud-network"],
      [{ vi: "Block CS, AI & Bảo mật", en: "CS, AI & Security blocks" }, "binary-tree, graph-network, hash-table, neural-net, lock-crypto, key-pair"]
    ],
    fact: {
      vi: "Mọi block đều có chế độ Sáng/Tối hài hòa vì viền và nền được cân chỉnh theo hệ màu slate/emerald.",
      en: "All blocks harmonize in both Light and Dark themes thanks to balanced slate/emerald contrast tokens."
    }
  },

  "math-stack": {
    id: "math-stack",
    level: 2,
    parent: "overview",
    scene: "math-stack",
    children: [],
    rel: ["cs-ai-stack"],
    chapters: ["01", "02", "03"],
    title: {
      vi: "Hệ sinh thái Toán học — Giải tích, Đại số, Xác suất & Tô-pô",
      en: "Mathematics Ecosystem — Calculus, Algebra, Probability & Topology"
    },
    lead: {
      vi: "Các block trực quan cho Giải tích (ε–δ, Tiếp tuyến, Riemann, Stokes) và Toán đại học (Ma trận, Trị riêng, Phân phối Gauss, Đa tạp, Tối ưu lồi).",
      en: "Visual blocks for Calculus (ε–δ, Tangents, Riemann, Stokes) and University Math (Matrices, Eigenvalues, Gaussian, Manifolds, Convex Optimization)."
    },
    what: {
      vi: "Biến các khái niệm toán học trừu tượng thành những khối trực quan thống nhất để dựng bản đồ liên kết kiến thức giữa Giải tích, Đại số tuyến tính, Xác suất và Tối ưu hóa.",
      en: "Turns abstract mathematical ideas into unified visual blocks for concept maps spanning Calculus, Linear Algebra, Probability, and Optimization."
    },
    how: {
      vi: "Kết nối các block toán học bằng mũi tên có hướng (ExploreKit.connector) để chỉ rõ mối quan hệ kế thừa giữa các định lý và chuyên đề.",
      en: "Link math blocks with directional arrows (ExploreKit.connector) to highlight theorem dependencies across chapters."
    },
    why: {
      vi: "Giúp người học Toán nhìn thấy 'rừng cây trước khi đi vào từng cái cây' — biết chính xác mỗi chương đóng vai trò gì trong toàn bộ khóa học.",
      en: "Gives math learners the big-picture map before diving into proofs — clarifying how every chapter fits the whole."
    },
    specs: [
      [{ vi: "Block Giải tích", en: "Calculus blocks" }, "limit-eps-delta, derivative-tangent, integral-riemann, taylor-series, vector-field, stokes-boundary"],
      [{ vi: "Block Toán tổng hợp", en: "General Math blocks" }, "matrix-grid, vector-space, eigen-transform, bell-curve, venn-sets, manifold-torus, optimization-valley"]
    ],
    fact: {
      vi: "Bạn có thể trộn tự do các block Toán và IT trong cùng một cảnh — ví dụ nối matrix-grid và optimization-valley trực tiếp vào tensor-core và neural-net!",
      en: "You can freely mix Math and IT blocks in one scene — e.g. wiring matrix-grid and optimization-valley straight into tensor-core and neural-net!"
    }
  }
};
