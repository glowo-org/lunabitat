"""Erosion of the white as dilation of the black."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"

ASK = {
    "en": "A white object has a black hole in it. You apply an **erosion** to the white. What happens to the black, the hole included?",
    "vi": "Một vật trắng có một lỗ đen bên trong. Bạn dùng **phép co (erosion)** cho phần trắng. Phần đen, kể cả cái lỗ, sẽ thế nào?",
}
RIGHT = {"en": "it grows, as in a dilation", "vi": "nó to ra, như khi dùng phép giãn (dilation)"}
WRONG = [
    ({"en": "it shrinks too", "vi": "nó cũng nhỏ đi"}, {"en": "Both cannot shrink: every pixel is either white or black.", "vi": "Không thể cả hai cùng nhỏ đi: điểm ảnh nào cũng hoặc trắng hoặc đen."}),
    ({"en": "it stays as it is", "vi": "nó giữ nguyên"}, {"en": "The white that is lost turns black.", "vi": "Phần trắng mất đi trở thành đen."}),
    ({"en": "the hole fills up", "vi": "cái lỗ được lấp"}, {"en": "The white around the hole loses a layer, so the hole gets larger.", "vi": "Phần trắng quanh lỗ mất một lớp, nên lỗ to ra."}),
]
WHY = {
    "en": "A pixel turns black as soon as the square around it holds a black one: that is the rule of dilation, read for black.",
    "vi": "Một điểm ảnh thành đen ngay khi hình vuông quanh nó có một điểm đen: đó chính là quy tắc của phép giãn, đọc cho màu đen.",
}
HINTS = [
    {"en": "Every pixel is either white or black.", "vi": "Điểm ảnh nào cũng hoặc trắng hoặc đen."},
    {"en": "Erosion takes a layer off the white, also around the hole. What colour do those pixels get?", "vi": "Phép co lấy đi một lớp của phần trắng, kể cả quanh cái lỗ. Các điểm ảnh đó thành màu gì?"},
]
