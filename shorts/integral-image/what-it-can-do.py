"""Which window statistics come from integral images in constant time."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"

ASK = {
    "en": "You may build integral images of anything you like. Which of these can you then read for any window in constant time? Tick all.",
    "vi": "Bạn được dựng ảnh tích phân của bất cứ thứ gì. Sau đó, đại lượng nào đọc được trong thời gian không đổi với mọi cửa sổ? Chọn tất cả.",
}
RIGHT = [
    {"en": "the mean", "vi": "trung bình"},
    {"en": "how many pixels of a mask are on", "vi": "số điểm ảnh đang bật của một mask"},
    {"en": "the variance", "vi": "phương sai"},
]
WRONG = [
    ({"en": "the maximum", "vi": "giá trị lớn nhất"}, {"en": "Maximum: you cannot subtract the part outside the window again.", "vi": "Giá trị lớn nhất: không thể trừ bỏ phần nằm ngoài cửa sổ."}),
    ({"en": "the median", "vi": "trung vị"}, {"en": "Median: it depends on the order of the values, not on a sum.", "vi": "Trung vị: nó phụ thuộc thứ tự các giá trị, không phải một tổng."}),
]
WHY = {
    "en": "Whatever is made of sums works. The variance is the mean of the squares minus the squared mean, so it needs one more table, of the squared image.",
    "vi": "Cái gì dựng từ các tổng thì làm được. Phương sai là trung bình của bình phương trừ bình phương của trung bình, nên chỉ cần thêm một bảng của ảnh bình phương.",
}
