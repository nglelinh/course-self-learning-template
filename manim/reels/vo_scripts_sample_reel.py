"""Lời dẫn tiếng Việt cho reel sample_reel.py (bài 0.1).

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs khi còn credit, sau đó Gemini TTS). Không nằm trong bước dựng video.
Mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên. 6–10 nhịp cho reel 3 phút.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.40, "title",
     "Cộng các số lẻ liên tiếp: một, ba, năm, bảy, chín. Kết quả có gì đặc biệt?"),
    (2.50, "layers",
     "Mỗi số lẻ là một lớp hình chữ L. Ghép lớp mới vào góc, hình vuông lớn thêm một hàng và một cột."),
    (12.50, "result",
     "Năm số lẻ đầu tiên ghép thành hình vuông năm nhân năm. Tổng en số lẻ đầu tiên luôn là en bình phương."),
]
