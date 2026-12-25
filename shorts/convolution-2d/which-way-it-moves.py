"""Which way a kernel with a single 1 moves the image."""
KIND = "choice"
SECONDS = 20
SEED = "cross-correlation/which-way-it-moves"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8

# where the 1 stands (row, column) and how the image then moves, as (down, right)
SPOTS = [(0, 1), (2, 1), (1, 0), (1, 2), (0, 0), (0, 2), (2, 0), (2, 2)]
WAYS = {
    (-1, 0): ("one pixel up", "lên trên một điểm ảnh"), (1, 0): ("one pixel down", "xuống dưới một điểm ảnh"),
    (0, -1): ("one pixel to the left", "sang trái một điểm ảnh"), (0, 1): ("one pixel to the right", "sang phải một điểm ảnh"),
    (-1, -1): ("one pixel up and one to the left", "lên trên một điểm ảnh và sang trái một điểm ảnh"),
    (-1, 1): ("one pixel up and one to the right", "lên trên một điểm ảnh và sang phải một điểm ảnh"),
    (1, -1): ("one pixel down and one to the left", "xuống dưới một điểm ảnh và sang trái một điểm ảnh"),
    (1, 1): ("one pixel down and one to the right", "xuống dưới một điểm ảnh và sang phải một điểm ảnh"),
}
PLACES = {
    (0, 1): ("above it", "ngay phía trên"), (2, 1): ("below it", "ngay phía dưới"), (1, 0): ("to its left", "bên trái"), (1, 2): ("to its right", "bên phải"),
    (0, 0): ("above it to the left", "phía trên bên trái"), (0, 2): ("above it to the right", "phía trên bên phải"),
    (2, 0): ("below it to the left", "phía dưới bên trái"), (2, 2): ("below it to the right", "phía dưới bên phải"),
}


def make(rng):
    i, j = SPOTS[int(rng.integers(len(SPOTS)))]
    K = [[int((a, b) == (i, j)) for b in range(3)] for a in range(3)]
    move = (1 - i, 1 - j)
    back = (i - 1, j - 1)
    kind = [w for w in WAYS if (0 in w) == (0 in move) and w not in (move, back)]
    moves = [move, back, *kind]
    return {"K": K, "moves": [list(m) for m in moves], "en": [WAYS[m][0] for m in moves], "vi": [WAYS[m][1] for m in moves],
            "from_en": PLACES[(i, j)][0], "from_vi": PLACES[(i, j)][1]}


def check(p):
    import numpy as np

    # one white pixel in the middle of a black image: where does it go?
    image = np.zeros((7, 7))
    image[3, 3] = 1
    padded, K = np.pad(image, 1), np.array(p["K"])
    out = np.array([[(padded[y:y + 3, x:x + 3] * K).sum() for x in range(7)] for y in range(7)])
    y, x = np.argwhere(out == 1)[0]
    assert [m == [y - 3, x - 3] for m in p["moves"]] == [True, False, False, False]


ASK = {
    "en": "You cross-correlate an image with $K = {{ K | tex }}$, without flipping it. How does the picture move?",
    "vi": "Bạn tính tương quan chéo (cross-correlation) của một ảnh với $K = {{ K | tex }}$, không lật kernel. Hình trong ảnh dịch đi thế nào?",
}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [
    ({"en": "{{ en[1] }}", "vi": "{{ vi[1] }}"},
     {"en": "The 1 says where each pixel gets its value from, not where it goes. The picture moves the other way.", "vi": "Số 1 cho biết mỗi điểm ảnh lấy giá trị từ đâu, không phải nó đi đâu. Hình dịch theo hướng ngược lại."}),
    *(({"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k},
       {"en": "Look where the 1 stands: each output pixel copies the input pixel {{ from_en }}.", "vi": "Nhìn xem số 1 nằm ở đâu: mỗi điểm ảnh ra chép điểm ảnh vào ở {{ from_vi }} nó."}) for k in (2, 3)),
]
WHY = {
    "en": "Each output pixel copies the input pixel {{ from_en }}. So everything in the picture moves {{ en[0] }}.",
    "vi": "Mỗi điểm ảnh ra chép điểm ảnh vào ở {{ from_vi }} nó. Vì vậy mọi thứ trong hình dịch {{ vi[0] }}.",
}
HINTS = [
    {"en": "One output pixel: where does it read from?", "vi": "Một điểm ảnh ra: nó đọc giá trị từ đâu?"},
    {"en": "Try one white dot: where does it end up?", "vi": "Thử với một chấm trắng: nó sẽ nằm ở đâu?"},
]
