"""Which shapes an opening gives back unchanged, as pictures."""
from draw import bitmap

KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ROWS, COLS = 11, 13


def block(h, w):
    top, left = (ROWS - h) // 2, (COLS - w) // 2
    return [[int(top <= i < top + h and left <= j < left + w) for j in range(COLS)] for i in range(ROWS)]


SHAPES = {
    "square": block(3, 3),
    "tall": block(7, 4),
    "bar": block(2, 11),
    "spike": [[v or int((i, j) == (5, 10)) for j, v in enumerate(r)] for i, r in enumerate(block(5, 7))],
    "diamond": [[int(abs(i - 5) + abs(j - 6) <= 4) for j in range(COLS)] for i in range(ROWS)],
}


def opened(m):
    """Every place the whole 3 by 3 square fits, painted."""
    out = [[0] * COLS for _ in range(ROWS)]
    for i in range(ROWS - 2):
        for j in range(COLS - 2):
            if all(m[i + a][j + b] for a in range(3) for b in range(3)):
                for a in range(3):
                    for b in range(3):
                        out[i + a][j + b] = 1
    return out


assert [k for k, m in SHAPES.items() if opened(m) == m] == ["square", "tall"]


def figures(p, lang):
    return {k: bitmap(m, cell=13) for k, m in SHAPES.items()}


ASK = {
    "en": "You apply an **opening** with a $3 \\times 3$ square to each of these. Which come back exactly as they were? Tick all.",
    "vi": "Bạn dùng **phép mở (opening)** với hình vuông $3 \\times 3$ cho từng hình dưới đây. Hình nào trở lại y như cũ? Chọn tất cả.",
}
RIGHT = ["![](figure:square)", "![](figure:tall)"]
WRONG = [
    ("![](figure:bar)", {"en": "The long bar is only 2 pixels high: the square does not fit in anywhere, so all of it goes.", "vi": "Thanh dài chỉ cao 2 điểm ảnh: hình vuông không lọt vào đâu cả, nên nó mất hết."}),
    ("![](figure:spike)", {"en": "The pixel that sticks out goes: no square inside the shape covers it.", "vi": "Điểm ảnh thò ra bị mất: không hình vuông nào nằm trong hình mà phủ được nó."}),
    ("![](figure:diamond)", {"en": "The diamond loses its four tips: the square does not fit into them.", "vi": "Hình thoi mất bốn đỉnh nhọn: hình vuông không lọt vào đó được."}),
]
WHY = {
    "en": "Slide the square around inside the white shape. The opening keeps exactly the pixels it can cover without sticking out.",
    "vi": "Hãy trượt hình vuông bên trong phần trắng. Phép mở giữ lại đúng những điểm ảnh mà hình vuông phủ được khi không thò ra ngoài.",
}
HINTS = [
    {"en": "Put the square inside a white shape and slide it around, without leaving the white. Which white pixels does it never cover?", "vi": "Đặt hình vuông vào trong phần trắng rồi trượt nó đi khắp nơi, không ra khỏi phần trắng. Những điểm trắng nào nó không bao giờ phủ được?"},
    {"en": "Those pixels are lost. They are in places thinner than 3 pixels, and at tips that stick out.", "vi": "Những điểm đó bị mất. Chúng nằm ở chỗ mỏng hơn 3 điểm ảnh, và ở các đầu nhọn thò ra."},
]
