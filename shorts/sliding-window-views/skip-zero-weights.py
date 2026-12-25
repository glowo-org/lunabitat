"""Skip the shifted slices whose weights are zero."""
KIND = "multi"
SECONDS = 15
SEED = "shifted-slices/skip-zero-weights"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "The code filters an image by adding one shifted slice of it for each kernel entry. The 3 × 3 kernel, not flipped, has rows `[0, 1, 0]`, `[0, 2, -1]`, `[0, 0, 0]`. Which slices can be skipped, whatever the image? Tick all.",
    "vi": "Đoạn mã lọc ảnh bằng cách cộng các lát cắt lệch của ảnh, mỗi ô của kernel một lát cắt. Kernel 3 × 3 (không lật) có ba hàng `[0, 1, 0]`, `[0, 2, -1]`, `[0, 0, 0]`. Với mọi ảnh, có thể bỏ qua những lát cắt nào? Chọn tất cả.",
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
