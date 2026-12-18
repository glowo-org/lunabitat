"""Which point two parallel arrows can reach."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        u = [int(rng.choice([1, 2, 3])), int(rng.choice([-3, -2, -1, 1, 2, 3]))]
        if abs(u[0]) == abs(u[1]):
            continue
        j, k = [int(v) for v in rng.choice([2, 3, -1, -2], 2, replace=False)]
        m = int(rng.choice([v for v in (-3, 4, 5) if v not in (j, k)]))
        a1, a2 = [j * v for v in u], [k * v for v in u]
        right = [m * v for v in u]
        wrong = [[right[1], right[0]], [right[0], -right[1]], [right[0] + 1, right[1] + 1]]
        if max(map(abs, right + a1 + a2)) <= 12 and len({tuple(w) for w in [right, *wrong]}) == 4:
            return {"a1": a1, "a2": a2, "right": right, "wrong": wrong, "u": u}


def check(p):
    on = lambda q: p["a1"][0] * q[1] == p["a1"][1] * q[0]  # noqa: E731
    assert on(p["a2"]) and on(p["right"]) and not any(on(w) for w in p["wrong"])


ASK = {
    "en": r"Walk only along $a_1 = {{ a1 | tex }}$ and $a_2 = {{ a2 | tex }}$, forwards or backwards, as far as you like. Which point can you reach?",
    "vi": r"Chỉ đi dọc theo $a_1 = {{ a1 | tex }}$ và $a_2 = {{ a2 | tex }}$, xuôi hay ngược, xa bao nhiêu tuỳ ý. Bạn tới được điểm nào?",
}
RIGHT = "$({{ right | join(', ') }})$"
WRONG = [
    ("$({{ wrong[0] | join(', ') }})$", {"en": "The two coordinates changed places.", "vi": "Hai toạ độ bị đổi chỗ."}),
    ("$({{ wrong[1] | join(', ') }})$", {"en": "One sign is off, and that leaves the line.", "vi": "Sai một dấu, và thế là ra khỏi đường thẳng."}),
    ("$({{ wrong[2] | join(', ') }})$", {"en": "Close, but it is not a multiple of $({{ u | join(', ') }})$.", "vi": "Gần, nhưng nó không phải là bội của $({{ u | join(', ') }})$."}),
]
WHY = {
    "en": "Both arrows are multiples of $({{ u | join(', ') }})$. They lie on one line, and only multiples of that vector are on it.",
    "vi": "Cả hai mũi tên đều là bội của $({{ u | join(', ') }})$. Chúng nằm trên cùng một đường thẳng, và chỉ các bội của vectơ đó nằm trên nó.",
}
HINTS = [
    {"en": "Look at the two arrows first. Do they really point along two different lines?", "vi": "Trước hết hãy nhìn hai mũi tên. Chúng có thật sự nằm trên hai đường thẳng khác nhau không?"},
    {"en": "Both are multiples of $({{ u | join(', ') }})$. So every walk ends at a multiple of it, too.", "vi": "Cả hai đều là bội của $({{ u | join(', ') }})$. Nên đi kiểu gì cũng dừng ở một bội của nó."},
]
