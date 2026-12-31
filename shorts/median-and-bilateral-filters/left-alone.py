"""What a 3 by 3 median leaves exactly as it was."""
KIND = "multi"
SECONDS = 25
SEED = "rank-filter/left-alone"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Apply a $3 \\times 3$ median filter to a black and white image. Work far from image borders and from the ends of straight edges. Which features stay unchanged? Tick all.",
    "vi": "Dùng bộ lọc trung vị $3 \\times 3$ cho ảnh đen trắng. Xét xa biên ảnh và xa hai đầu của cạnh thẳng. Chi tiết nào giữ nguyên? Chọn tất cả.",
}
RIGHT = [
    {"en": "a straight horizontal or vertical edge", "vi": "một cạnh thẳng ngang hoặc dọc"},
    {"en": "a straight edge at 45°", "vi": "một cạnh thẳng nghiêng 45°"},
]
WRONG = [
    ({"en": "a black 2 × 2 hole in a white region", "vi": "một lỗ đen 2 × 2 trong vùng trắng"}, {"en": "At a black pixel in the hole, five of the nine cells are white.", "vi": "Trong cửa sổ đặt tâm vào một ô đen của lỗ, năm trong chín ô là trắng."}),
    ({"en": "the corner of a large white square on black", "vi": "góc của một hình vuông trắng lớn trên nền đen"}, {"en": "At the corner pixel only 4 of 9 are white, so it turns black.", "vi": "Ở điểm góc chỉ có 4 trong 9 điểm trắng, nên nó thành đen."}),
    ({"en": "an isolated white pixel on black", "vi": "một điểm trắng đơn lẻ trên nền đen"}, {"en": "The single pixel is 1 against 8.", "vi": "Điểm đơn lẻ là 1 chọi 8."}),
]
WHY = {
    "en": "On either straight edge, the centre’s own colour is the majority in its 3 × 3 window. A square corner, a small hole and a single bright pixel lose that majority.",
    "vi": "Với cả hai cạnh thẳng, màu của điểm ở tâm chiếm đa số trong cửa sổ 3 × 3. Màu của điểm ở góc vuông, trong lỗ nhỏ hoặc tại chấm trắng lẻ không chiếm đa số.",
}

HINTS = [
    {"en": "A window at each feature's edge.", "vi": "Cửa sổ đặt ở rìa của từng chi tiết."},
    {"en": "How many pixels of each colour?", "vi": "Có bao nhiêu điểm ảnh mỗi màu?"},
]
