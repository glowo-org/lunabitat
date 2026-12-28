"""A padded median window also has a position at each image corner."""
KIND = "choice"
SECONDS = 15
SEED = "sliding-windows/filter-keeps-border"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A 3 × 3 median filter centres its window on a pixel and writes the median there. The image has 2 rows and 3 columns; outside it, the nearest border pixel is copied. At which positions of the image is there an output?",
    "vi": "Bộ lọc trung vị đặt tâm cửa sổ 3 × 3 vào một điểm ảnh rồi ghi trung vị ở đúng vị trí đó. Ảnh có 2 hàng và 3 cột; vị trí ngoài ảnh lấy giá trị của điểm ảnh biên gần nhất. Những vị trí nào của ảnh có đầu ra?",
}
RIGHT = {"en": "All 6 positions", "vi": "Cả 6 vị trí"}
WRONG = [
    ({"en": "The 2 positions in the middle column", "vi": "2 vị trí ở cột giữa"}, {"en": "The border rule supplies missing columns too, so the first and last columns also have outputs.", "vi": "Quy tắc ở biên bù cả các cột còn thiếu, nên cột đầu và cột cuối cũng có đầu ra."}),
    ({"en": "None of the 6 positions", "vi": "Không có vị trí nào trong 6 vị trí"}, {"en": "An unpadded window would not fit. Copying border pixels supplies the missing space.", "vi": "Cửa sổ sẽ không vừa nếu để nguyên ảnh. Việc chép điểm ảnh biên bù đủ phần còn thiếu."}),
]
WHY = {
    "en": "Each centred window can read one row or column beyond the image by copying border values. The 2 × 3 image therefore gives 2 × 3 outputs.",
    "vi": "Cửa sổ quanh mỗi điểm ảnh có thể đọc thêm một hàng hoặc một cột ngoài ảnh nhờ chép giá trị biên. Vì vậy ảnh 2 × 3 cho kết quả 2 × 3.",
}
HINTS = [
    {"en": "What is the copied border for?", "vi": "Chép thêm giá trị ở biên để làm gì?"},
]
