"""What reversing brightness does to signed Sobel components and magnitude."""
KIND = "multi"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "Make a photo negative by replacing every brightness $v$ with $1-v$. At a pixel where the Sobel components were unequal and nonzero, which statements are true? Tick all.",
    "vi": "Tạo ảnh âm bản bằng cách thay mỗi giá trị độ sáng $v$ bằng $1-v$. Tại một điểm ảnh mà cả hai thành phần Sobel ban đầu khác nhau và đều khác 0, phát biểu nào đúng? Chọn tất cả.",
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
    {"en": "A gradient arrow and its length.", "vi": "Mũi tên gradient và độ dài của nó."},
]
