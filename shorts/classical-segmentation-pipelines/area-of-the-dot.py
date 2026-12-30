"""Choose a cleanup and measurement for a dot with isolated specks."""
KIND = "choice"
SECONDS = 23
ALSO = ['morphological-operations']
SEED = "color-segmentation/area-of-the-dot"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    radius = int(rng.integers(7, 14))
    k = int(rng.choice([3, 5]))
    # Select the cleanup with the closest area among those removing all specks.
    r = k // 2
    disk = {(y, x) for y in range(-radius, radius + 1) for x in range(-radius, radius + 1)
            if y * y + x * x <= radius * radius}
    specks = {(-2 * radius, 0), (2 * radius, 0)}
    mask = disk | specks
    square = {(y, x) for y in range(-r, r + 1) for x in range(-r, r + 1)}

    def shifted(dots, y, x):
        return {(a + y, b + x) for a, b in dots}

    def erode(dots):
        return set.intersection(*(shifted(dots, y, x) for y, x in square))

    def dilate(dots):
        return set.union(*(shifted(dots, y, x) for y, x in square))

    results = [dilate(erode(mask)), erode(dilate(mask)), erode(mask), mask]
    possible = [i for i, dots in enumerate(results) if not dots & specks]
    answer = min(possible, key=lambda i: abs(len(results[i]) - len(disk)))
    return {"diameter": 2 * radius + 1, "k": k, "answer": answer}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    radius, k = (p["diameter"] - 1) // 2, p["k"]
    y, x = np.mgrid[-3 * radius:3 * radius + 1, -3 * radius:3 * radius + 1]
    disk = y * y + x * x <= radius * radius
    specks = (abs(y) == 2 * radius) & (x == 0)
    mask = disk | specks

    def morph(m, erosion):
        windows = sliding_window_view(np.pad(m, k // 2), (k, k))
        return windows.all(axis=(-1, -2)) if erosion else windows.any(axis=(-1, -2))

    contracted = morph(mask, True)
    results = [morph(contracted, False), morph(morph(mask, False), True), contracted, mask]
    winner = results[p["answer"]]
    assert not (winner & specks).any()
    def error(m):
        return abs(int(m.sum()) - int(disk.sum()))

    assert all(i == p["answer"] or (result & specks).any() or error(result) > error(winner)
               for i, result in enumerate(results))


ASK = {
    "en": "A mask has a white disk {{ diameter }} pixels across and scattered white specks one pixel wide. All are far apart, away from borders. Which route removes specks and best estimates the disk's area? Both operations use {{ k }} × {{ k }} squares.",
    "vi": "Trong mask nhị phân, một chấm tròn rộng {{ diameter }} điểm ảnh và vài điểm nhiễu lẻ có màu trắng. Chúng nằm xa nhau và xa biên ảnh. Cách nào vừa xoá nhiễu vừa ước lượng diện tích chấm sát nhất? Phép co và phép giãn đều dùng hình vuông {{ k }} × {{ k }}.",
}
OPTIONS = {
    "en": ["erode, dilate, then count white pixels",
           "dilate, erode, then count white pixels",
           "erode, then count white pixels",
           "count white pixels, then clean the mask"],
    "vi": ["co, giãn, rồi đếm điểm ảnh trắng",
           "giãn, co, rồi đếm điểm ảnh trắng",
           "co rồi đếm điểm ảnh trắng",
           "đếm điểm ảnh trắng rồi làm sạch mask"],
}
RIGHT = {lang: "{% set options = " + repr(options) + " %}{{ options[answer] }}" for lang, options in OPTIONS.items()}
WRONG = [
    ({lang: options[1] for lang, options in OPTIONS.items()},
     {"en": "Dilation expands each speck to a square. The following erosion shrinks it back to one pixel.",
      "vi": "Phép giãn nở mỗi điểm nhiễu thành hình vuông. Phép co sau đó thu nó lại thành một điểm."}),
    ({lang: options[2] for lang, options in OPTIONS.items()},
     {"en": "That removes the specks but also leaves the round dot too small.",
      "vi": "Cách đó xoá nhiễu nhưng cũng làm chấm tròn nhỏ đi."}),
    ({lang: options[3] for lang, options in OPTIONS.items()},
     {"en": "Counting before cleanup includes the isolated specks in the area.",
      "vi": "Đếm trước khi làm sạch sẽ tính cả các điểm nhiễu vào diện tích."}),
]
WHY = {
    "en": "Erosion removes the specks. Dilation regrows the part of the dot that remains, so counting afterward gives a closer area estimate.",
    "vi": "Phép co xoá các điểm nhiễu. Phép giãn làm phần còn lại của chấm nở ra, nên đếm sau đó cho diện tích sát hơn.",
}

HINTS = [
    {"en": "A speck inside the square window.", "vi": "Một điểm nhiễu trong cửa sổ vuông."},
    {"en": "How much of the disk is left?", "vi": "Chấm tròn còn lại diện tích bao nhiêu?"},
]
