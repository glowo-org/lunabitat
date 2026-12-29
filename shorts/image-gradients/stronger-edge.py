"""Compare an edge with one nonzero component to one with two."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    axis, diagonal = [(4, 3), (5, 4), (6, 5), (3, 2), (5, 3), (6, 4)][int(rng.integers(6))]
    axis_pair = [axis, 0]
    if rng.integers(2):
        axis_pair.reverse()
    pairs = [axis_pair, [diagonal, -diagonal]]
    if rng.integers(2):
        pairs.reverse()
    squares = [sum(value * value for value in pair) for pair in pairs]
    winner = max(range(2), key=squares.__getitem__)
    return {"pairs": pairs, "squares": squares, "best": "AB"[winner], "other": "BA"[winner],
            "both_win": 0 not in pairs[winner]}


def check(p):
    import numpy as np

    a, b = np.linalg.norm(np.array(p["pairs"]), axis=1)
    assert a != b
    assert (p["best"], p["other"]) == (("A", "B") if a > b else ("B", "A"))


ASK = {
    "en": "The Sobel components $(g_x,g_y)$ are $({{ pairs[0] | join(', ') }})$ at A and $({{ pairs[1] | join(', ') }})$ at B. Which point has the stronger edge?",
    "vi": "Hai thành phần Sobel $(g_x,g_y)$ là $({{ pairs[0] | join(', ') }})$ tại A và $({{ pairs[1] | join(', ') }})$ tại B. Cạnh ở điểm nào mạnh hơn?",
}
RIGHT = "{{ best }}"
WRONG = [
    ("{{ other }}", {"en": "{% if both_win %}The largest single component misses the contribution from the second component.{% else %}Adding the absolute components can give a different winner from comparing their squared sums.{% endif %}", "vi": "{% if both_win %}Chỉ nhìn thành phần lớn nhất sẽ bỏ qua phần đóng góp của thành phần còn lại.{% else %}Cộng trị tuyệt đối có thể cho kết quả khác với khi so tổng bình phương.{% endif %}"}),
    ({"en": "Same strength", "vi": "Mạnh bằng nhau"}, {"en": "Equal strength requires equal sums of squares.", "vi": "Hai cạnh mạnh bằng nhau khi tổng bình phương hai thành phần bằng nhau."}),
]
WHY = {
    "en": "The squared magnitude is {{ squares[0] }} at A and {{ squares[1] }} at B. The larger one also has the larger square root.",
    "vi": "Bình phương độ lớn gradient tại A là {{ squares[0] }}, còn tại B là {{ squares[1] }}. Số lớn hơn cũng có căn bậc hai lớn hơn.",
}

HINTS = [
    {"en": "The length of a gradient arrow.", "vi": "Độ dài của mũi tên gradient."},
]
