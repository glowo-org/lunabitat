"""How many pixels all the smaller levels of a pyramid hold."""
KIND = "number"
SECONDS = 20
SEED = "image-pyramid/all-the-levels"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8


def make(rng):
    n = 12 * int(rng.integers(1, 11))
    return {"n": n, "answer": n // 3, "halves": n, "first": n // 4}


def check(p):
    h, w = 3000, 1000 * p["n"] // 3  # an image of n million pixels
    assert h * w == p["n"] * 10**6
    total = 0
    while min(h, w) > 1:
        h, w = (h + 1) // 2, (w + 1) // 2
        total += h * w
    assert round(total / 10**6) == p["answer"]


ASK = {
    "en": "An image has {{ n }} million pixels. You build its pyramid: each level has half the height and half the width of the one before, down to a few pixels. To the nearest million, how many million pixels do all the **smaller** levels hold together?",
    "vi": "Một ảnh có {{ n }} triệu điểm ảnh. Bạn dựng kim tự tháp ảnh (image pyramid) của nó: mỗi tầng cao bằng một nửa và rộng bằng một nửa tầng trước, đến khi chỉ còn vài điểm ảnh. Tất cả các tầng **nhỏ hơn** cộng lại có bao nhiêu triệu điểm ảnh, làm tròn đến triệu?",
}
ANSWER = "answer"
SLIPS = [
    ("halves", {"en": "That would be right if each level had half the pixels. Half the height and half the width leave a quarter.", "vi": "Điều đó đúng nếu mỗi tầng còn một nửa số điểm ảnh. Cao một nửa và rộng một nửa thì chỉ còn một phần tư."}),
    ("first", {"en": "That is the first smaller level alone. The others add a little more.", "vi": "Đó mới là tầng nhỏ đầu tiên. Các tầng sau còn thêm một ít nữa."}),
]
WHY = {
    "en": "Each level has a quarter of the pixels of the one before, and $\\tfrac14 + \\tfrac1{16} + \\tfrac1{64} + \\dots = \\tfrac13$. A whole pyramid costs only a third more than the image: ${{ n }} / 3 = {{ answer }}$.",
    "vi": "Mỗi tầng có số điểm ảnh bằng một phần tư tầng trước, và $\\tfrac14 + \\tfrac1{16} + \\tfrac1{64} + \\dots = \\tfrac13$. Cả kim tự tháp chỉ tốn thêm một phần ba so với ảnh gốc: ${{ n }} / 3 = {{ answer }}$.",
}
HINTS = [
    {"en": "Each level: what share of the one before?", "vi": "Mỗi tầng bằng bao nhiêu phần của tầng trước?"},
    {"en": "As shares of the image, they get smaller and smaller: where does their sum stop?", "vi": "So với ảnh gốc, các phần cứ nhỏ dần: tổng của chúng tiến tới đâu?"},
]
