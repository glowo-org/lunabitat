"""What a 3 by 3 median leaves exactly as it was."""
KIND = "multi"
SECONDS = 25
SEED = "rank-filter/left-alone"
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "Apply a $3 \\times 3$ median filter to a black and white image. All features are far from image borders. Which features stay unchanged? Tick all.",
    "vi": "Dùng bộ lọc trung vị $3 \\times 3$ cho ảnh đen trắng. Các chi tiết đều ở xa biên ảnh. Chi tiết nào giữ nguyên? Chọn tất cả.",
}
RIGHT = [
    {"en": "a straight edge along a row or column, away from corners", "vi": "một cạnh thẳng song song với hàng hoặc cột, xa các góc"},
    {"en": "a vertical white strip, 2 pixels wide on black, far from its ends", "vi": "một dải trắng dọc rộng 2 điểm ảnh trên nền đen, ở xa hai đầu dải"},
]
WRONG = [
    ({"en": "a vertical white strip, 1 pixel wide on black, far from its ends", "vi": "một dải trắng dọc rộng 1 điểm ảnh trên nền đen, ở xa hai đầu dải"}, {"en": "The thin line fills 3 of the 9 pixels, so black wins.", "vi": "Đường mảnh chiếm 3 trong 9 điểm, nên đen thắng."}),
    ({"en": "the corner of a large white square on black", "vi": "góc của một hình vuông trắng lớn trên nền đen"}, {"en": "At the corner pixel only 4 of 9 are white, so it turns black.", "vi": "Ở điểm góc chỉ có 4 trong 9 điểm trắng, nên nó thành đen."}),
    ({"en": "an isolated white pixel on black", "vi": "một điểm trắng đơn lẻ trên nền đen"}, {"en": "The single pixel is 1 against 8.", "vi": "Điểm đơn lẻ là 1 chọi 8."}),
]
WHY = {
    "en": "The median takes the majority of the 9 pixels. On an aligned edge or a 2-pixel strip, every white pixel still sees at least 6 white pixels, and black pixels see at most 3.",
    "vi": "Trung vị lấy màu chiếm đa số trong 9 điểm. Ở cạnh thẳng song song với hàng hoặc cột, hay dải rộng 2 điểm, mỗi điểm trắng vẫn thấy ít nhất 6 điểm trắng, còn điểm đen thấy nhiều nhất 3.",
}

HINTS = [
    {"en": "A window at each feature's edge.", "vi": "Cửa sổ đặt ở rìa của từng chi tiết."},
    {"en": "How many pixels of each colour?", "vi": "Có bao nhiêu điểm ảnh mỗi màu?"},
]
