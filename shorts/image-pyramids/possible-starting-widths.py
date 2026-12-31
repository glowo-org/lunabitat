"""Work back from a rounded width after two pyramid reductions."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(3, 9))
    highest = 4 * width
    lowest = highest - 3
    right = sorted(int(n) for n in rng.choice(range(lowest, highest + 1), 2, replace=False))
    outside = [lowest - 3, lowest - 2, lowest - 1, highest + 1, highest + 2, highest + 3]
    wrong = sorted(int(n) for n in rng.choice(outside, 2, replace=False))
    return {"width": width, "lowest": lowest, "highest": highest, "right": right, "wrong": wrong}


def check(p):
    widths = p["right"] + p["wrong"]
    assert [len(range(n)[::2][::2]) == p["width"] for n in widths] == [True, True, False, False]


ASK = {
    "en": "After two Gaussian pyramid reductions, an image is {{ width }} columns wide. Which listed original widths could give that result? Tick all.",
    "vi": "Sau hai lần giảm của kim tự tháp Gauss, ảnh rộng {{ width }} cột. Trong các chiều rộng ban đầu dưới đây, giá trị nào có thể cho kết quả đó? Chọn tất cả.",
}
RIGHT = ["{{ right[0] }}", "{{ right[1] }}"]
WRONG = [
    ("{{ wrong[%d] }}" % i,
     {"en": "Keeping columns 0, 4, 8, … at this width gives {{ (wrong[%d] + 3) // 4 }} columns." % i,
      "vi": "Giữ các cột 0, 4, 8, … ở chiều rộng này thì được {{ (wrong[%d] + 3) // 4 }} cột." % i})
    for i in range(2)
]
WHY = {
    "en": "After two reductions, retained centres are at original columns $0,4,8,\\ldots$. Widths {{ lowest }} through {{ highest }} retain {{ width }} columns. The options include {{ right[0] }} and {{ right[1] }} from that range.",
    "vi": "Sau hai lần giảm, các tâm được giữ ở cột $0,4,8,\\ldots$ của ảnh gốc. Chiều rộng từ {{ lowest }} đến {{ highest }} đều cho {{ width }} cột. Trong các phương án có {{ right[0] }} và {{ right[1] }} thuộc khoảng đó.",
}

HINTS = [
    {"en": "The last centre that still fits.", "vi": "Tâm cuối cùng còn nằm trong ảnh."},
]
