"""The first wrong line of a combination worked by hand."""
KIND = "line"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        c = int(rng.choice([2, 3]))
        u = [int(v) for v in rng.integers(1, 5, 2)]
        v = [int(rng.integers(1, 5)), -int(rng.integers(1, 5))]
        bad = int(rng.integers(3))
        scaled = [c * u[0], u[1]] if bad == 0 else [c * t for t in u]
        split = [scaled[0] - v[0], scaled[1] + v[1] if bad == 1 else scaled[1] - v[1]]
        last = [split[0], split[1]] if bad != 2 else [-split[0], split[1]]
        signs = [f"{scaled[0]} - {v[0]}", f"{scaled[1]} - {-v[1]}" if bad == 1 else f"{scaled[1]} + {-v[1]}"]
        if split[0] != 0 and split[1] != 0:
            return {"c": c, "u": u, "v": v, "scaled": scaled, "signs": signs, "last": last, "bad": bad,
                    "answer": [c * a - b for a, b in zip(u, v)]}


def check(p):
    c, u, v = p["c"], p["u"], p["v"]
    first = p["scaled"] == [c * t for t in u]
    second = [eval(s) for s in p["signs"]] == [a - b for a, b in zip(p["scaled"], v)]
    third = p["last"] == [eval(s) for s in p["signs"]]
    assert [first, second, third] == [k != p["bad"] for k in range(3)]


ASK = {
    "en": r"Someone works out ${{ c }}{{ u | tex }} - {{ v | tex }}$. Which line makes the mistake?",
    "vi": r"Một người tính ${{ c }}{{ u | tex }} - {{ v | tex }}$. Lỗi nằm ở dòng nào?",
}
LINES = [
    r"$= {{ scaled | tex }} - {{ v | tex }}$",
    r"$= {{ signs | tex }}$",
    r"$= {{ last | tex }}$",
]
BAD = "bad"
WHY = {
    "en": r"{% if bad == 0 %}${{ c }}$ multiplies both entries, not only the first.{% elif bad == 1 %}Taking away ${{ v[1] }}$ is adding ${{ -v[1] }}$.{% else %}The sign of the first entry flipped.{% endif %} The right answer is $({{ answer | join(', ') }})$.",
    "vi": r"{% if bad == 0 %}${{ c }}$ nhân vào cả hai phần tử, không chỉ phần tử đầu.{% elif bad == 1 %}Trừ đi ${{ v[1] }}$ là cộng thêm ${{ -v[1] }}$.{% else %}Phần tử thứ nhất bị lật dấu.{% endif %} Kết quả đúng là $({{ answer | join(', ') }})$.",
}
HINTS = [
    {"en": "Compare each line with the one before it, one entry at a time. Watch the factor and the signs.", "vi": "So từng dòng với dòng ngay trước nó, mỗi lần một phần tử. Để ý hệ số nhân và các dấu."},
    {"en": "Do it yourself: the first entry is ${{ c }} \\cdot {{ u[0] }} - {{ v[0] }}$, the second is ${{ c }} \\cdot {{ u[1] }} - ({{ v[1] }})$. Where does the work stop agreeing?", "vi": "Tự tính thử: phần tử thứ nhất là ${{ c }} \\cdot {{ u[0] }} - {{ v[0] }}$, phần tử thứ hai là ${{ c }} \\cdot {{ u[1] }} - ({{ v[1] }})$. Từ dòng nào thì bài làm không còn khớp?"},
]
