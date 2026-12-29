"""Which changes leave a box filter's integral image usable as it stands."""
KIND = "multi"
SECONDS = 15
ALSO = ["integral-images"]
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "You built the integral image of a photo for a box filter. After which changes does the usual four-corner formula still give the right window sums using that table? Tick all.",
    "vi": "Bạn đã lập ảnh tích phân của một bức ảnh để chạy bộ lọc hộp. Sau những thay đổi nào công thức bốn góc vẫn cho tổng đúng khi dùng bảng đó? Chọn tất cả.",
}
RIGHT = [
    {"en": "Change the box radius.", "vi": "Đổi bán kính cửa sổ."},
    {"en": "Move the window centre to a corner.", "vi": "Dời tâm cửa sổ đến một góc ảnh."},
]
WRONG = [
    ({"en": "Brighten every pixel in the photo.", "vi": "Tăng độ sáng của mọi điểm ảnh."},
     {"en": "The bigger pixel values change the sums stored in the table.", "vi": "Giá trị điểm ảnh tăng làm các tổng trong bảng thay đổi."}),
    ({"en": "Set just the top-left pixel to a different value.", "vi": "Chỉ đổi giá trị của điểm ảnh góc trên trái."},
     {"en": "Even editing one pixel changes every stored sum that includes it.", "vi": "Đổi một điểm ảnh cũng làm thay đổi mọi tổng trong bảng có chứa điểm đó."}),
]
WHY = {
    "en": "The table stores sums of the input pixels. A new radius or centre asks for a different rectangle in that same input.",
    "vi": "Bảng lưu các tổng của điểm ảnh đầu vào. Đổi bán kính hoặc dời tâm chỉ đổi hình chữ nhật cần tính tổng trên cùng ảnh đó.",
}

HINTS = [
    {"en": "What does the integral image store?", "vi": "Ảnh tích phân lưu những gì?"},
]
