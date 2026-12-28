"""Count the columns or rows between two inclusive box bounds."""
KIND = "number"
SECONDS = 15
SEED = "region-stats/width-or-height"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    span, other = rng.choice([2, 4, 6, 8], size=2, replace=False).tolist()
    x0, y0 = rng.integers(0, 5, size=2).tolist()
    width = bool(rng.integers(2))
    w, h = (span, other) if width else (other, span)
    box = [x0, y0, x0 + w - 1, y0 + h - 1]
    lo, hi = box[::2] if width else box[1::2]
    return {"box": box, "width": width, "lo": lo, "hi": hi,
            "answer": hi - lo + 1, "gap": hi - lo, "other": other}


def check(p):
    x0, y0, x1, y1 = p["box"]
    points = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    axis = 0 if p["width"] else 1
    occupied = len({xy[axis] for xy in points})
    assert occupied == p["answer"] and occupied not in (p["gap"], p["other"])


ASK = {
    "en": "A box covers columns $x_0$ to $x_1$ and rows $y_0$ to $y_1$, both ends included. Here $[x_0,y_0,x_1,y_1] = [{{ box | join(', ') }}]$. What is its {{ 'width in columns' if width else 'height in rows' }}?",
    "vi": "Một hộp gồm các cột từ $x_0$ đến $x_1$ và các hàng từ $y_0$ đến $y_1$, kể cả hai đầu. Ở đây $[x_0,y_0,x_1,y_1] = [{{ box | join(', ') }}]$. Hộp {{ 'rộng bao nhiêu cột' if width else 'cao bao nhiêu hàng' }}?",
}
ANSWER = "answer"
SLIPS = [
    ("gap", {"en": "Subtracting the bounds alone leaves out one end of the box.",
             "vi": "Chỉ lấy hiệu hai biên thì thiếu mất một đầu của hộp."}),
    ("other", {"en": "That counts the {{ 'rows' if width else 'columns' }}. The question asks for {{ 'columns' if width else 'rows' }}.",
               "vi": "Đó là số {{ 'hàng' if width else 'cột' }}. Câu hỏi cần số {{ 'cột' if width else 'hàng' }}."}),
]
WHY = {
    "en": "Count from {{ lo }} through {{ hi }}, including both ends: ${{ hi }} - {{ lo }} + 1 = {{ answer }}$.",
    "vi": "Đếm từ {{ lo }} đến {{ hi }}, kể cả hai đầu: ${{ hi }} - {{ lo }} + 1 = {{ answer }}$.",
}
HINTS = [
    {"en": "{% if width %}Width{% else %}Height{% endif %}: which two of the four numbers?", "vi": "{% if width %}Chiều rộng{% else %}Chiều cao{% endif %}: cần hai số nào trong bốn số?"},
    {"en": "{% if width %}A box with $x_0 = x_1$: how wide?{% else %}A box with $y_0 = y_1$: how tall?{% endif %}", "vi": "{% if width %}Hộp có $x_0 = x_1$ thì rộng mấy cột?{% else %}Hộp có $y_0 = y_1$ thì cao mấy hàng?{% endif %}"},
]
