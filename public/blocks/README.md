# Shared IT & Mathematics SVG Block Library (`public/blocks/`)

Bộ **56 block SVG phẳng sáng** thống nhất phong cách *Inside-the-Computer* dùng chung cho toàn bộ hệ sinh thái khóa học tự học (IT, Kiến trúc Máy tính, Tính toán Song song, Khoa học Máy tính, AI, Bảo mật, Giải tích, Đại số tuyến tính, Xác suất, Tô-pô và Tối ưu hóa).

## Cấu trúc

- `svg/<id>.svg` — 56 file SVG độc lập, nhẹ (< 2 KB/file), sắc nét ở mọi độ phóng đại.
- `sprites.svg` — Sprite sheet hợp nhất chứa toàn bộ `<symbol id="blk-<id>">`.
- `blocks.js` — Helper JS `window.CourseBlocks.place(svg, id, x, y, w, h, opts)` (có alias `window.HWBlocks`) để ghép nhanh block vào bất kỳ canvas SVG hay trang `/explore/` nào.
- `index.html` — Trang catalog tương tác cho phép tìm kiếm, lọc theo 8 lĩnh vực và copy nhanh snippet (`<img>`, `<use>`, `JS`).

## Danh mục 56 blocks theo 8 lĩnh vực

| Lĩnh vực | Danh sách ID |
|---|---|
| **Phần cứng Tính toán (Compute)** | `cpu`, `gpu`, `alu`, `control-unit`, `registers`, `tensor-core` |
| **Bộ nhớ & Lưu trữ (Memory)** | `ram`, `cache`, `hbm`, `ssd`, `hdd`, `rom-bios` |
| **Bo mạch & Hệ thống (System)** | `motherboard`, `chassis`, `psu`, `cooling-fan`, `io-ports`, `bus-pcie` |
| **Ngoại vi (Peripherals I/O)** | `monitor`, `keyboard`, `mouse`, `webcam`, `speaker`, `mic`, `printer`, `gamepad`, `joystick` |
| **Mạng, Cloud & Phân tán (Network & Cloud)** | `server-node`, `network-switch`, `cluster-rack`, `cloud-network`, `database`, `api-gateway`, `container-pod`, `load-balancer` |
| **Khoa học Máy tính, AI & Bảo mật (CS, AI & Security)** | `binary-tree`, `graph-network`, `hash-table`, `stack-queue`, `linked-list`, `neural-net`, `lock-crypto`, `key-pair` |
| **Giải tích & Phân tích (Calculus & Analysis)** | `limit-eps-delta`, `derivative-tangent`, `integral-riemann`, `taylor-series`, `vector-field`, `stokes-boundary` |
| **Đại số, Xác suất, Tô-pô & Tối ưu (Algebra & Math)** | `matrix-grid`, `vector-space`, `eigen-transform`, `bell-curve`, `venn-sets`, `manifold-torus`, `optimization-valley` |

## Cách dùng nhanh

1. **Trong bài giảng Markdown / Jekyll**:
   ```html
   <img src="{{ '/public/blocks/svg/cpu.svg' | relative_url }}" alt="CPU" width="140">
   ```
2. **Trong SVG sprite (`<use>`)**:
   ```xml
   <use href="../public/blocks/sprites.svg#blk-integral-riemann" x="120" y="80" width="160" height="140" />
   ```
3. **Trong trang `/explore/` hoặc ứng dụng JS tương tác**:
   ```html
   <script src="../public/blocks/blocks.js"></script>
   <script>
     CourseBlocks.place(svg, "neural-net", 100, 120, 180, 140, {
       label: "Mạng Nơ-ron", zoomable: true, onClick: () => go("neural-net")
     });
   </script>
   ```

## Tái sinh hoặc mở rộng thêm block mới

Thêm mục mới vào danh sách `BLOCKS` trong `scripts/build_blocks.py` và chạy:

```bash
python3 scripts/build_blocks.py
```
