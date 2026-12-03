# Reel Manim (video dọc 9:16)

Video dọc khoảng 3 phút (1080×1920, nền tối) minh hoạ bài học bằng [Manim Community](https://www.manim.community/).
Mỗi reel: kịch bản mô phỏng và chuyển động là chính, công thức chỉ xuất hiện ngắn ở cuối.

## Quy ước
- **Chỉ render trên máy dựng của giảng viên** (Mac, môi trường `~/teaching/.venv-manim`). Không render trên máy agent hay máy chủ.
- Máy dựng không có `dvisvgm`/LaTeX: mọi chữ dùng `Text` (Arial trên macOS, `REEL_FONT` để đổi). Không dùng `MathTex`, `Tex`, `Integer`, `DecimalNumber`.
- Khung 9×16 đơn vị (1 đơn vị = 120 px), vùng an toàn |x| ≤ 4, −6,5 ≤ y ≤ 6,8. Phụ đề ở `CAP_Y = 6.3` (`cap`, `swap_cap` trong `common.py`).
- Kiểu glow-pen (`fx_glow.py`): nền tối, bảng màu phổ, `glow_dot`, `comet_trail`, `lit_path`, một `ValueTracker` cho mọi chuyển động, tốc độ đều theo độ dài cung, `TimedPulse` ở các mốc đồng bộ.
- Kiểm tra mọi con số bằng `assert` ngay trong file reel trước khi dựng.
- Phát hành bản **không tiếng** trước. Lời dẫn viết sẵn trong `vo_scripts_<tên>.py` (6–10 đoạn, kèm mốc giây).
- Nhạc nền chỉ dùng bản miễn phí bản quyền và ghi nguồn.
- `media/` là thư mục render, không commit. Chỉ commit mp4 đã nén trong `public/videos/reels/`.

## Render và nén
```bash
cd manim/reels
manim -qh --disable_caching sample_reel.py SampleReel      # -> media/videos/sample_reel/1920p60/SampleReel.mp4
ffmpeg -i media/videos/sample_reel/1920p60/SampleReel.mp4 -c:v libx264 -crf 22 -preset slow \
  -pix_fmt yuv420p -movflags +faststart -an ../../public/videos/reels/sample-reel.mp4
```
- Nền gradient bị sọc (banding): dùng gradient có dither, thêm grain nhẹ, nén crf 22–24.
- Bloom tuỳ chọn: thêm `-vf "$BLOOM_VF"` (chuỗi trong `fx_glow.py`). Chuỗi này bắt đầu bằng `format=gbrp,`. Bỏ phần đó thì blend chạy trên yuv420p và cả khung bị ám tím.

Nhúng vào bài: `{% include reel.html src="sample-reel.mp4" caption="..." %}`.

## Lồng tiếng (`vo/`)
ElevenLabs khi còn credit, sau đó Gemini TTS. Khoá API đọc từ `~/.config/gemini/tts.env` trên máy dựng: không in ra, không commit.

| Lệnh | Việc |
|---|---|
| `python vo/reel_vo.py probe <tên>` | dò mốc phụ đề, không render |
| `python vo/reel_vo.py plan <tên>` | xếp lịch các đoạn thu, báo đoạn bị tràn |
| `vo/gm.sh <tên>` | thu bằng Gemini (thoát mã 9 khi hết hạn mức) |
| `python vo/freeze.py <tên> <giây>:<dài>` | chèn khung dừng vào bản không tiếng, dịch mốc lời dẫn |
| `python vo/shift_beats.py <mod> <giây>:<dài>` | dịch mốc trong `vo_scripts_<mod>.py` sau khi chèn khung dừng |
| `vo/run_reel.sh <tên> <video.mp4> "<tên hiển thị>"` | ghép tiếng, kiểm tra, commit và push |

Lời dẫn cho pipeline nằm ở `vo/narration.py`. `vo/commit_reel.sh` chặn commit nếu diff có dạng khoá API.
`reel_vo.py` cần `vo_gemini.py` trong `~/teaching/skills/course-manim-voice/scripts`.

## Danh sách reel
| File | Scene | Video | Bài |
|---|---|---|---|
| `sample_reel.py` | `SampleReel` | `sample-reel.mp4` (mẫu, chưa render) | 00-01 |
