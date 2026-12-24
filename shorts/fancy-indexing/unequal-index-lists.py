"""Two unequal index lists can select a grid even when they cannot pair up."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "`rows=[0, 2]` and `cols=[1, 3, 4]` are valid indices into `image`. Which statements are true? Tick all.",
    "vi": "`rows=[0, 2]` và `cols=[1, 3, 4]` là các chỉ số hợp lệ trong `image`. Phát biểu nào đúng? Chọn tất cả.",
}
RIGHT = [
    {"en": "`image[rows, cols]` raises an error.", "vi": "`image[rows, cols]` báo lỗi."},
    {"en": "`image[rows][:, cols]` gives 6 pixels.", "vi": "`image[rows][:, cols]` cho 6 điểm ảnh."},
]
WRONG = [
    (
        {"en": "`image[rows, cols]` silently drops column 4.", "vi": "`image[rows, cols]` bỏ cột 4 mà không báo lỗi."},
        {"en": "For paired indexing, NumPy does not stop at the shorter list. Here lengths 2 and 3 cannot match.", "vi": "Khi lấy theo cặp, NumPy không tự dừng ở danh sách ngắn hơn. Hai độ dài 2 và 3 không ghép được."},
    ),
    (
        {"en": "`image[rows][:, cols]` reads row 1.", "vi": "`image[rows][:, cols]` đọc hàng 1."},
        {"en": "The first indexing keeps only rows 0 and 2. Here 1 is a column index.", "vi": "Lần lấy chỉ số đầu chỉ giữ hàng 0 và 2. Số 1 ở đây là chỉ số cột."},
    ),
]
WHY = {
    "en": "Two row indices cannot pair with three column indices here. The two separate reads take columns 1, 3 and 4 of both rows 0 and 2: 6 pixels.",
    "vi": "Ở đây hai chỉ số hàng không ghép cặp được với ba chỉ số cột. Hai lần lấy chỉ số riêng sẽ lấy các cột 1, 3 và 4 ở cả hàng 0 lẫn hàng 2: 6 điểm ảnh.",
}
HINTS = [
    {"en": "`[rows, cols]` and `[rows][:, cols]`: the same?", "vi": "`[rows, cols]` và `[rows][:, cols]`: có giống nhau không?"},
    {"en": "Shapes `(2,)` and `(3,)`: do they broadcast?", "vi": "Kích thước `(2,)` và `(3,)` có broadcast được không?"},
]
