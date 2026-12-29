"""Work back from a rounded width after two pyramid reductions."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(3, 9))
    highest = 4 * width
    lowest = highest - 3
    return {"width": width, "lowest": lowest, "highest": highest, "right": [lowest, highest],
            "short": lowest - 1, "long": highest + 1}


def check(p):
    widths = p["right"] + [p["short"], p["long"]]
    assert [len(range(n)[::2][::2]) == p["width"] for n in widths] == [True, True, False, False]


ASK = {
    "en": "After two Gaussian pyramid reductions, an image is {{ width }} columns wide. Which listed original widths could give that result? Tick all.",
    "vi": "Sau hai lần giảm của kim tự tháp Gauss, ảnh rộng {{ width }} cột. Trong các chiều rộng ban đầu dưới đây, giá trị nào có thể cho kết quả đó? Chọn tất cả.",
}
RIGHT = ["{{ right[0] }}", "{{ right[1] }}"]
WRONG = [
    ("{{ short }}", {"en": "This is one pixel too short for the last required centre on the four-column grid.", "vi": "Chiều rộng này thiếu một điểm ảnh nên không tới được tâm cuối cần giữ trên lưới cách 4 cột."}),
    ("{{ long }}", {"en": "This adds one more centre on the four-column grid, so the reduced row is one column too wide.", "vi": "Chiều rộng này chứa thêm một tâm trên lưới cách 4 cột, nên ảnh thu được thừa một cột."}),
]
WHY = {
    "en": "After two reductions, retained centres are at original columns $0,4,8,\\ldots$. Widths {{ lowest }} through {{ highest }} retain {{ width }} columns. The options include {{ right[0] }} and {{ right[1] }} from that range.",
    "vi": "Sau hai lần giảm, các tâm được giữ ở cột $0,4,8,\\ldots$ của ảnh gốc. Chiều rộng từ {{ lowest }} đến {{ highest }} đều cho {{ width }} cột. Trong các phương án có {{ right[0] }} và {{ right[1] }} thuộc khoảng đó.",
}

HINTS = [
    {"en": "The last centre that still fits.", "vi": "Tâm cuối cùng còn nằm trong ảnh."},
]
