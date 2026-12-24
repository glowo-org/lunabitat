"""Skip the shifted slices whose weights are zero."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "A 3 × 3 kernel on a 4 × 4 image has rows `[0, 1, 0]`, `[0, 2, -1]`, `[0, 0, 0]`. Use the kernel as written, without flipping it. Which slices can always be skipped? Tick all.",
    "vi": "Nhân lọc 3 × 3 trên ảnh 4 × 4 có ba hàng `[0, 1, 0]`, `[0, 2, -1]`, `[0, 0, 0]`. Giữ nguyên chiều của nhân lọc. Những lát cắt nào luôn có thể bỏ qua? Chọn tất cả.",
}
RIGHT = [
    {"en": "The top-left entry's slice", "vi": "Lát cắt ứng với ô trên cùng bên trái"},
    {"en": "The bottom-middle entry's slice", "vi": "Lát cắt ứng với ô ở giữa hàng cuối"},
]
WRONG = [
    (
        {"en": "The top-middle entry's slice", "vi": "Lát cắt ứng với ô ở giữa hàng đầu"},
        {"en": "Its weight is 1. This slice adds the pixels one row above wherever they exist.", "vi": "Trọng số là 1. Lát cắt này cộng các điểm ảnh ở hàng trên tại những nơi có điểm ảnh."},
    ),
    (
        {"en": "The middle-right entry's slice", "vi": "Lát cắt ứng với ô bên phải của hàng giữa"},
        {"en": "Its weight is −1. This slice subtracts pixels from the right wherever they exist.", "vi": "Trọng số là −1. Lát cắt này trừ các điểm ảnh bên phải tại những nơi có điểm ảnh."},
    ),
]
WHY = {
    "en": "The top-left and bottom-middle weights are 0. Each of their image slices is multiplied by 0 before adding, so it contributes nothing.",
    "vi": "Trọng số của ô trên cùng bên trái và ô giữa hàng cuối đều bằng 0. Hai lát cắt này được nhân với 0 trước khi cộng, nên không đóng góp gì.",
}
HINTS = [
    {"en": "What is each slice multiplied by?", "vi": "Mỗi lát cắt được nhân với số nào?"},
]
