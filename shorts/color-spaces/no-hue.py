"""Pixels whose hue means nothing."""
KIND = "multi"
SECONDS = 15
SEED = "hsv/no-hue"
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "For which $(R, G, B)$ does the hue say nothing about the colour? Tick all.",
    "vi": "Với những $(R, G, B)$ nào thì sắc độ (hue) không nói gì về màu? Chọn tất cả.",
}
RIGHT = ["$(0.5, 0.5, 0.5)$", "$(1, 1, 1)$", "$(0, 0, 0)$"]
WRONG = [
    ("$(0.2, 0, 0)$", {"en": "$(0.2, 0, 0)$ is dark, but it is a pure red.", "vi": "$(0.2, 0, 0)$ tối, nhưng là đỏ thuần."}),
    ("$(1, 0.9, 1)$", {"en": "$(1, 0.9, 1)$ is pale, but the channels differ: it leans to magenta.", "vi": "$(1, 0.9, 1)$ nhạt, nhưng các kênh khác nhau: nó ngả hồng tím."}),
]
WHY = {
    "en": "When all channels are equal, $\\max - \\min = 0$ and there is no direction on the colour circle. Code returns 0, which is also red: so check the saturation before you trust a hue.",
    "vi": "Khi mọi kênh bằng nhau, $\\max - \\min = 0$ và không có hướng nào trên vòng màu. Code trả về 0, mà 0 cũng là đỏ: nên xem độ bão hoà trước khi tin sắc độ.",
}
HINTS = [
    {"en": "Dark, pale, or no colour at all?", "vi": "Tối, nhạt, hay hoàn toàn không có màu?"},
    {"en": "What does the hue formula divide by?", "vi": "Công thức sắc độ chia cho cái gì?"},
]
