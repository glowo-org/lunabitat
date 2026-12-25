"""A final integer cast cannot recover labels already lost in a float."""
KIND = "multi"
SECONDS = 20
SEED = "dtype-care/lost-label"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A nearest resize must keep two distinct `int32` labels. Both become 16 777 216 if cast to `float32`. Which sequences preserve the labels and return an `int32` image? Tick all.",
    "vi": "Đổi cỡ theo điểm gần nhất phải giữ hai nhãn `int32` khác nhau. Cả hai thành 16 777 216 nếu đổi sang `float32`. Những cách nào giữ nguyên nhãn và trả ảnh kiểu `int32`? Chọn tất cả.",
}
RIGHT = [
    {"en": "Copy the pixels directly in `int32`.", "vi": "Chép trực tiếp các điểm ảnh kiểu `int32`."},
    {"en": "Copy in `int64`, then cast to `int32`.", "vi": "Chép bằng `int64`, rồi đổi về `int32`."},
]
WRONG = [
    (
        {"en": "Copy in `float32`, then cast to `int32`.", "vi": "Chép bằng `float32`, rồi đổi về `int32`."},
        {"en": "The cast back gives two copies of the same integer. The earlier cast erased the difference.", "vi": "Đổi kiểu trở lại cho hai bản chép của cùng một số nguyên. Lần đổi kiểu trước đã làm mất sự khác biệt."},
    ),
    (
        {"en": "Copy in `int32`, then cast to `float32`.", "vi": "Chép bằng `int32`, rồi đổi sang `float32`."},
        {"en": "The final cast makes both labels equal and changes the requested output type.", "vi": "Lần đổi kiểu cuối làm hai nhãn bằng nhau và đổi cả kiểu số đầu ra."},
    ),
]
WHY = {
    "en": "Both labels fit exactly in `int32` and in the wider `int64`. Any step through `float32` turns both into the same 16 777 216.",
    "vi": "Cả hai nhãn đều giữ nguyên trong `int32` và kiểu rộng hơn là `int64`. Qua `float32` thì cả hai thành cùng một số 16 777 216.",
}
HINTS = [
    {"en": "At which step could the two labels merge?", "vi": "Ở bước nào hai nhãn có thể nhập làm một?"},
    {"en": "The type that comes out matters too.", "vi": "Kiểu số ở đầu ra cũng quan trọng."},
]
