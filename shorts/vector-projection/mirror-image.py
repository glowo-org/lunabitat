"""The mirror image of a vector across a line, from its projection."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        d = [int(v) for v in rng.integers(-3, 4, 2)]
        c, s = int(rng.choice([1, 2])), int(rng.choice([-2, -1, 1, 2]))
        shadow, rest = [c * d[0], c * d[1]], [-s * d[1], s * d[0]]
        v = [a + b for a, b in zip(shadow, rest)]
        image = [a - b for a, b in zip(shadow, rest)]
        options = [image, [-x for x in image], rest, [-x for x in v]]
        if 0 not in d and abs(d[0]) != abs(d[1]) and max(map(abs, v + image)) <= 9 and len({tuple(o) for o in [*options, v, shadow]}) == 6:
            return {"v": v, "shadow": shadow, "options": options}


def check(p):
    import numpy as np

    v, on, m = np.array(p["v"], float), np.array(p["shadow"], float), np.array(p["options"][0], float)
    # the middle between a point and its image is on the line, and the way between them is at a right angle to it
    fits = lambda m: np.allclose((v + m) / 2, on) and np.isclose((v - m) @ on, 0)  # noqa: E731
    assert [bool(fits(np.array(o, float))) for o in p["options"]] == [True, False, False, False]
    assert np.isclose(np.linalg.norm(m), np.linalg.norm(v))


ASK = {
    "en": "A mirror stands on a line through the origin. The projection of $v = ({{ v | join(', ') }})$ onto this line is $p = ({{ shadow | join(', ') }})$. What is the mirror image of $v$?",
    "vi": "Một tấm gương đặt trên một đường thẳng qua gốc toạ độ. Hình chiếu của $v = ({{ v | join(', ') }})$ lên đường thẳng này là $p = ({{ shadow | join(', ') }})$. Ảnh đối xứng của $v$ là vectơ nào?",
}
RIGHT = "$({{ options[0] | join(', ') }})$"
WRONG = [
    ("$({{ options[1] | join(', ') }})$", {"en": "This is $v - 2p$: it flips the part along the line. The mirror keeps that part and flips the other.", "vi": "Đây là $v - 2p$: nó lật phần dọc theo đường thẳng. Tấm gương giữ phần đó và lật phần kia."}),
    ("$({{ options[2] | join(', ') }})$", {"en": "This is only the rest $r = v - p$, the part away from the line.", "vi": "Đây chỉ là phần còn lại $r = v - p$, phần vuông góc với đường thẳng."}),
    ("$({{ options[3] | join(', ') }})$", {"en": "This is $-v$: it flips both parts. The part along the line has to stay.", "vi": "Đây là $-v$: nó lật cả hai phần. Phần dọc theo đường thẳng phải giữ nguyên."}),
]
WHY = {
    "en": "The mirror keeps $p$ and flips the rest $r = v - p$. So the image is $p - r = 2p - v$: on the other side of the line, just as far from it as $v$.",
    "vi": "Tấm gương giữ nguyên $p$ và lật phần còn lại $r = v - p$. Vậy ảnh là $p - r = 2p - v$: ở phía bên kia đường thẳng, cách nó đúng bằng $v$.",
}
HINTS = [
    {"en": "Split $v$ into $p$ and the rest $v - p$. What does the mirror do to each part?",
     "vi": "Tách $v$ thành $p$ và phần còn lại $v - p$. Tấm gương làm gì với từng phần?"},
    {"en": "The part along the line stays and the other part turns around. So start at $p$ and subtract $v - p$.",
     "vi": "Phần dọc theo đường thẳng giữ nguyên, phần kia đổi chiều. Vậy hãy đi từ $p$ rồi trừ đi $v - p$."},
]
