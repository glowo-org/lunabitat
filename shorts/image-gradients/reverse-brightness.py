"""What reversing brightness does to signed Sobel components and magnitude."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Replace each brightness $v$ in a photo with $1-v$. At an interior pixel, both Sobel components were nonzero and unequal. What is true after the change? Tick all.",
    "vi": "Thay độ sáng $v$ của mỗi điểm ảnh bằng $1-v$. Tại một điểm ảnh xa biên, hai thành phần Sobel ban đầu đều khác 0 và khác nhau. Sau khi đổi, phát biểu nào đúng? Chọn tất cả.",
}
RIGHT = [
    {"en": "Both components change sign.", "vi": "Cả hai thành phần đều đổi dấu."},
    {"en": "The gradient magnitude stays the same.", "vi": "Độ lớn gradient giữ nguyên."},
]
WRONG = [
    ({"en": "The two components become equal.", "vi": "Hai thành phần trở nên bằng nhau."},
     {"en": "Reversing brightness negates each component, so unequal components stay unequal.", "vi": "Đảo độ sáng làm từng thành phần đổi dấu, nên nếu chúng khác nhau thì sau đó vẫn khác nhau."}),
    ({"en": "The gradient magnitude becomes negative.", "vi": "Độ lớn gradient trở thành số âm."},
     {"en": "The gradient magnitude is a length and is always nonnegative.", "vi": "Độ lớn gradient là một độ dài, nên luôn không âm."}),
]
WHY = {
    "en": "Bright and dark switch, so right minus left and below minus above both change sign. Squaring the components removes the signs.",
    "vi": "Sáng và tối đổi vai, nên hiệu giữa bên phải và bên trái cũng như hiệu giữa phía dưới và phía trên đều đổi dấu. Khi bình phương, dấu của mỗi thành phần biến mất.",
}

HINTS = [
    {"en": "The difference between opposite sides.", "vi": "Hiệu giữa hai bên đối diện."},
    {"en": "Reverse an arrow and compare its length.", "vi": "Đảo chiều mũi tên gradient rồi so độ dài."},
]
