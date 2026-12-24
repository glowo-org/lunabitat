"""Equal lengths hide the mistake of subtracting without making pairs."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "`a` and `b` each hold the widths of 3 boxes in a one-dimensional array. You want all pairwise width differences. Which differences does `a - b` actually give?",
    "vi": "`a` và `b` mỗi mảng chứa chiều rộng của 3 hộp dưới dạng mảng một chiều. Bạn muốn tính hiệu cho mọi cặp hộp. `a - b` thực tế cho những hiệu nào?",
}
RIGHT = {"en": "3 differences, one for each matching index", "vi": "3 hiệu, mỗi hiệu ứng với một cặp cùng chỉ số"}
WRONG = [
    (
        {"en": "9 differences, one for each pair of indices", "vi": "9 hiệu, mỗi hiệu ứng với một cặp chỉ số"},
        {"en": "All nine pairs need two separate box axes. These arrays share one axis.", "vi": "Muốn có đủ chín cặp thì cần hai trục riêng cho các hộp. Hai mảng này chỉ dùng chung một trục."},
    ),
    (
        {"en": "6 differences, one for each pair of distinct indices", "vi": "6 hiệu, mỗi hiệu ứng với một cặp khác chỉ số"},
        {"en": "Subtracting equal-length arrays uses matching indices without skipping any.", "vi": "Phép trừ hai mảng cùng độ dài ghép các phần tử cùng chỉ số và dùng đủ cả ba cặp."},
    ),
]
WHY = {
    "en": "`a - b` gives `[a[0]-b[0], a[1]-b[1], a[2]-b[2]]`. Both arrays already have length 3 on their only axis.",
    "vi": "`a - b` cho `[a[0]-b[0], a[1]-b[1], a[2]-b[2]]`. Trục duy nhất của cả hai mảng đều dài 3.",
}
HINTS = [
    {"en": "How many axes do `a` and `b` have?", "vi": "`a` và `b` có mấy trục?"},
]
