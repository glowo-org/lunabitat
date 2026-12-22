"""Edits of an image that leave its gray-level histogram as it was."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

# The edits on offer: the text of each and, where it can change the histogram, its slip.
EDITS = {
    "mirror": ({"en": "Flip the image left to right.", "vi": "Lật ảnh từ trái sang phải."}, None),
    "turn": ({"en": "Turn the image by 90°.", "vi": "Quay ảnh 90°."}, None),
    "shuffle": ({"en": "Put all the pixels in a random order.", "vi": "Xáo trộn vị trí của mọi điểm ảnh."}, None),
    "column": ({"en": "Move the rightmost column to the left edge.", "vi": "Chuyển cột ngoài cùng bên phải sang mép trái."}, None),
    "swap": ({"en": "Swap the two values: every {low} becomes {high}, every {high} becomes {low}.", "vi": "Đổi hai giá trị cho nhau: mọi {low} thành {high}, mọi {high} thành {low}."},
             {"en": "Swapping the two values also swaps their counts: bin {low} now gets {b} pixels per row, not {a}.",
              "vi": "Đổi hai giá trị cho nhau thì số đếm cũng đổi theo: khoảng {low} giờ có {b} điểm ảnh mỗi hàng, không còn là {a}."}),
    "blur": ({"en": "Blur the image with a 3×3 mean filter.", "vi": "Làm mờ ảnh bằng bộ lọc trung bình 3×3."},
             {"en": "A blur does more than move pixels: where the {low}s meet the {high}s, it makes new values in between.",
              "vi": "Làm mờ không chỉ dời chỗ điểm ảnh: ở chỗ mức {low} giáp mức {high}, nó tạo ra các giá trị mới nằm giữa hai mức này."}),
    "brighter": ({"en": "Add 1 to every pixel.", "vi": "Cộng 1 vào mọi điểm ảnh."},
                 {"en": "Adding 1 looks like nothing, but each level has its own bin: the {low}s are now counted in bin {low_up}.",
                  "vi": "Cộng 1 trông như không đổi gì, nhưng mỗi mức xám có khoảng riêng: các điểm ảnh giá trị {low} giờ được đếm vào khoảng {low_up}."}),
    "wider": ({"en": "Make the image twice as wide by repeating every column.", "vi": "Lặp lại mỗi cột một lần để ảnh rộng gấp đôi."},
              {"en": "Repeating every column keeps the proportions, but a histogram counts pixels, and there are now twice as many.",
               "vi": "Lặp lại mỗi cột thì tỉ lệ giữa các mức vẫn giữ nguyên, nhưng biểu đồ tần suất đếm số điểm ảnh, và số đó đã gấp đôi."}),
}


def make(rng):
    low, high = 10 * int(rng.integers(2, 7)), 10 * int(rng.integers(18, 23))
    a, b = [(10, 10), (20, 20), (30, 30), (10, 30), (30, 10), (20, 40)][int(rng.integers(6))]
    before = {low: a, high: b}  # pixels per row at each level
    after = {
        **dict.fromkeys(("mirror", "turn", "shuffle", "column"), before),
        "swap": {low: b, high: a},
        "blur": {low: a - 1, (2 * low + high) // 3: 1, (low + 2 * high) // 3: 1, high: b - 1},
        "brighter": {low + 1: a, high + 1: b},
        "wider": {low: 2 * a, high: 2 * b},
    }
    numbers = {"low": low, "high": high, "a": a, "b": b, "low_up": low + 1}

    def drawn(keeps):
        # The swap is always on offer: whether it belongs to the key depends on the counts.
        pool = [e for e in EDITS if (after[e] == before) == keeps]
        first = [e for e in pool if e == "swap"]
        rest = [e for e in pool if e != "swap"]
        out = []
        for i in [*first, *(rest[int(k)] for k in rng.permutation(len(rest)))][:2]:
            text, slip = EDITS[i]
            out.append({"edit": i, **{lang: t.format(**numbers) for lang, t in text.items()},
                        "slip": {lang: t.format(**numbers) for lang, t in (slip or {}).items()}})
        return sorted(out, key=lambda e: e["edit"])

    return {**numbers, "even": a == b, "same": drawn(True), "changed": drawn(False)}


def check(p):
    import numpy as np

    def counts(image):
        return np.bincount(image.ravel(), minlength=256).tolist()

    def blurred(image, **border):
        wide = np.pad(image, 1, **border) if border else image
        means = np.lib.stride_tricks.sliding_window_view(wide, (3, 3)).mean(axis=(2, 3))
        return means.round().astype(int)

    for rows in (3, 8):
        image = np.array([[p["low"]] * p["a"] + [p["high"]] * p["b"]] * rows)
        results = {  # a list where an edit can be done in more than one way
            "mirror": [image[:, ::-1]],
            "turn": [np.rot90(image), np.rot90(image, -1)],
            "shuffle": [np.random.default_rng(s).permutation(image.ravel()).reshape(image.shape) for s in range(3)],
            "column": [np.roll(image, 1, axis=1)],
            "swap": [np.where(image == p["low"], p["high"], p["low"])],
            "blur": [blurred(image), *(blurred(image, mode=m) for m in ("constant", "edge", "reflect", "wrap"))],
            "brighter": [image + 1],
            "wider": [np.repeat(image, 2, axis=1)],
        }
        assert all(counts(r) == counts(image) for e in p["same"] for r in results[e["edit"]])
        assert all(counts(r) != counts(image) for e in p["changed"] for r in results[e["edit"]])


ASK = {
    "en": "Each row of a gray image has {{ a }} pixels of value {{ low }}, then {{ b }} of value {{ high }}. Its histogram has one bin per gray level. Which edits, each done alone, leave the count in every bin as it was? Tick all.",
    "vi": "Mỗi hàng của một ảnh xám gồm {{ a }} điểm ảnh giá trị {{ low }}, rồi đến {{ b }} điểm ảnh giá trị {{ high }}. Biểu đồ tần suất của ảnh có một khoảng (bin) cho mỗi mức xám. Thao tác nào, khi làm riêng lẻ, giữ nguyên số đếm ở mọi khoảng? Chọn tất cả.",
}
RIGHT = [{"en": "{{ same[%d].en }}" % i, "vi": "{{ same[%d].vi }}" % i} for i in range(2)]
WRONG = [({"en": "{{ changed[%d].en }}" % i, "vi": "{{ changed[%d].vi }}" % i},
          {"en": "{{ changed[%d].slip.en }}" % i, "vi": "{{ changed[%d].slip.vi }}" % i}) for i in range(2)]
WHY = {
    "en": "A histogram only says how many pixels have each value, not where they are, so moving pixels changes no count. {% if even %}Swapping {{ low }} and {{ high }} changes none here either: both have the same number of pixels.{% else %}Swapping {{ low }} and {{ high }} changes them here: the two have different numbers of pixels.{% endif %}",
    "vi": "Biểu đồ tần suất chỉ cho biết mỗi giá trị có bao nhiêu điểm ảnh, không cho biết chúng nằm ở đâu, nên dời chỗ điểm ảnh không làm số đếm thay đổi. {% if even %}Ở đây, đổi {{ low }} và {{ high }} cho nhau cũng không làm số đếm thay đổi, vì hai giá trị có số điểm ảnh bằng nhau.{% else %}Ở đây, đổi {{ low }} và {{ high }} cho nhau thì số đếm thay đổi, vì hai giá trị có số điểm ảnh khác nhau.{% endif %}",
}
HINTS = [
    {"en": "A histogram counts how many pixels have each value. Does it matter where in the image those pixels are?", "vi": "Biểu đồ tần suất đếm xem mỗi giá trị có bao nhiêu điểm ảnh. Các điểm ảnh đó nằm ở đâu trong ảnh có quan trọng không?"},
    {"en": "Count again after each edit. Which values are in the image now, and does each one have as many pixels as before?", "vi": "Hãy đếm lại sau mỗi thao tác. Giờ trong ảnh có những giá trị nào, và mỗi giá trị có còn đúng số điểm ảnh như trước không?"},
]
