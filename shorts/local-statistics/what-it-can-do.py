"""Which window statistics come from integral images in constant time."""
KIND = "multi"
SECONDS = 25
ALSO = ["integral-images"]
SEED = "integral-image/what-it-can-do"
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "The pixels are real numbers. For each quantity you may build up to two integral images. Each adds up the pixels, or some value computed from each pixel on its own. Which quantities can you then read in constant time, for any window? Tick all.",
    "vi": "Các điểm ảnh là số thực. Với mỗi đại lượng, bạn được dựng tối đa hai ảnh tích phân. Mỗi ảnh cộng các điểm ảnh, hoặc một giá trị tính từ riêng từng điểm ảnh. Khi đó đại lượng nào đọc được trong thời gian không đổi, với mọi cửa sổ? Chọn tất cả.",
}
RIGHT = [
    {"en": "the mean", "vi": "trung bình"},
    {"en": "how many pixels are above 0.5", "vi": "số điểm ảnh lớn hơn 0.5"},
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
HINTS = [
    {"en": "A table only ever gives sums.", "vi": "Bảng chỉ cho ra được các tổng."},
    {"en": "For each one: which sums would it take?", "vi": "Với từng đại lượng: cần những tổng nào?"},
]
