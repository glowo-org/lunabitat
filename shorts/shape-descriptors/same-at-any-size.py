"""The measure that stays the same when a shape turns and grows."""
KIND = "choice"
SECONDS = 25
SEED = "image-moments/same-at-any-size"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A white shape has $N$ pixels, and its farthest pixel lies at distance $r$ from the centroid. Which number stays about the same when the shape is turned by any angle and made larger?",
    "vi": "Một hình trắng có $N$ điểm ảnh, và điểm ảnh xa nhất cách trọng tâm (centroid) một khoảng $r$. Số nào gần như không đổi khi xoay hình một góc bất kỳ và phóng to nó?",
}
RIGHT = "$N / r^2$"
WRONG = [
    ("$N / r$", {"en": "Twice as wide and high means 4 times the pixels but only 2 times the distance. This number doubles.", "vi": "Rộng và cao gấp đôi thì số điểm ảnh gấp 4 nhưng khoảng cách chỉ gấp 2. Số này tăng gấp đôi."}),
    ({"en": "$N$ / area of its bounding box, with sides along rows and columns", "vi": "$N$ / diện tích hộp bao, có cạnh theo hàng và cột"}, {"en": "The box changes as the shape turns: a square fills all of it, but only half when turned by $45^\\circ$.", "vi": "Hộp bao thay đổi khi hình xoay: hình vuông lấp đầy hộp, nhưng xoay $45^\\circ$ thì chỉ còn một nửa."}),
    ({"en": "the angle of its long axis", "vi": "góc của trục dài"}, {"en": "Size leaves that angle alone, but it turns with the shape.", "vi": "Phóng to thì góc này không đổi, nhưng nó xoay theo hình."}),
]
WHY = {
    "en": "Make the shape 3 times as wide and high: $N$ grows 9 times, and so does $r^2$. A turn changes neither the number of pixels nor their distances from the centroid.",
    "vi": "Phóng hình rộng và cao gấp 3: $N$ gấp 9 lần, và $r^2$ cũng vậy. Còn khi xoay thì cả số điểm ảnh lẫn khoảng cách tới trọng tâm đều không đổi.",
}
HINTS = [
    {"en": "Twice as wide and high: what grows how fast?", "vi": "Rộng và cao gấp đôi: cái gì tăng mấy lần?"},
    {"en": "And what does turning change?", "vi": "Còn xoay hình thì cái gì đổi?"},
]
