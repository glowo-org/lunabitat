"""What a 3 by 3 median leaves exactly as it was."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "Black and white image, $3 \\times 3$ median. What comes out exactly as it went in? Tick all.",
    "vi": "Ảnh đen trắng, bộ lọc trung vị $3 \\times 3$. Cái gì đi ra y như lúc đi vào? Chọn tất cả.",
}
RIGHT = [
    {"en": "a straight edge between two large areas", "vi": "cạnh thẳng giữa hai vùng lớn"},
    {"en": "the middle of a long vertical white line, 2 pixels thick", "vi": "phần giữa của một đường trắng dọc, dài, dày 2 điểm ảnh"},
]
WRONG = [
    ({"en": "the middle of a long vertical white line, 1 pixel thick", "vi": "phần giữa của một đường trắng dọc, dài, dày 1 điểm ảnh"}, {"en": "The thin line fills 3 of the 9 pixels, so black wins.", "vi": "Đường mảnh chiếm 3 trong 9 điểm, nên đen thắng."}),
    ({"en": "the corner of a large white square", "vi": "góc của một hình vuông trắng lớn"}, {"en": "At the corner pixel only 4 of 9 are white, so it turns black.", "vi": "Ở điểm góc chỉ có 4 trong 9 điểm trắng, nên nó thành đen."}),
    ({"en": "a single white pixel", "vi": "một điểm trắng đơn lẻ"}, {"en": "The single pixel is 1 against 8.", "vi": "Điểm đơn lẻ là 1 chọi 8."}),
]
WHY = {
    "en": "Ask for each white pixel whether at least 5 of the 9 pixels around it are white. On a straight edge it is 6.",
    "vi": "Với mỗi điểm trắng, hãy hỏi trong 9 điểm quanh nó có ít nhất 5 điểm trắng không. Trên cạnh thẳng là 6.",
}
HINTS = [
    {"en": "With only black and white, the median is a majority vote: 5 of 9.", "vi": "Khi chỉ có đen và trắng, trung vị là bỏ phiếu theo đa số: 5 trên 9."},
    {"en": "Put the window on a white pixel of each shape and count the white ones.", "vi": "Đặt cửa sổ lên một điểm trắng của mỗi hình rồi đếm số điểm trắng."},
]
