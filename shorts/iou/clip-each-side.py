"""Find the slip in one side of the intersection of two boxes."""
KIND = "line"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

SIDES = [("left", "right", "w", "x"), ("top", "bottom", "h", "y")]


def make(rng):
    axis, bad = int(rng.integers(2)), int(rng.integers(3))
    first, last, size, c = SIDES[axis]
    right = [f"{first} = max(a{c}1, b{c}1)", f"{last} = min(a{c}2, b{c}2)", f"{size} = max(0, {last} - {first})"]
    slipped = [f"{first} = min(a{c}1, b{c}1)", f"{last} = max(a{c}2, b{c}2)", f"{size} = {last} - {first}"]
    lines = [slipped[i] if i == bad else line for i, line in enumerate(right)]
    return {"axis": axis, "bad": bad, "lines": lines, "right": right, "fixed": right[bad], "c": c}


def check(p):
    c, size = p["c"], SIDES[p["axis"]][2]
    cases = [((0, 4), (2, 6)), ((3, 7), (1, 5)), ((0, 6), (2, 4)), ((0, 2), (5, 7)), ((5, 7), (0, 2)), ((0, 3), (3, 5))]

    def correct(lines):
        for a, b in cases:
            scope = {f"a{c}1": a[0], f"a{c}2": a[1], f"b{c}1": b[0], f"b{c}2": b[1]}
            exec("\n".join(lines), scope)
            if scope[size] != len(set(range(*a)) & set(range(*b))):
                return False
        return True

    assert not correct(p["lines"])
    assert [i for i in range(3) if correct(p["lines"][:i] + [p["right"][i]] + p["lines"][i + 1:])] == [p["bad"]]


ASK = {
    "en": "These lines should give the {{ 'height' if axis else 'width' }} of the intersection of boxes A and B, or 0 where there is a gap. `a{{ c }}1`, `b{{ c }}1` are their {{ 'top' if axis else 'left' }} edges, `a{{ c }}2`, `b{{ c }}2` their {{ 'bottom' if axis else 'right' }} edges. Which line has the mistake?",
    "vi": "Các dòng này phải cho {{ 'chiều cao' if axis else 'bề rộng' }} phần giao của hai hộp A và B, hoặc 0 nếu có khoảng hở. `a{{ c }}1`, `b{{ c }}1` là mép {{ 'trên' if axis else 'trái' }} của hai hộp, `a{{ c }}2`, `b{{ c }}2` là mép {{ 'dưới' if axis else 'phải' }}. Dòng nào sai?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The shared part runs from the larger {{ 'top' if axis else 'left' }} edge to the smaller {{ 'bottom' if axis else 'right' }} edge. Where there is a gap that length would be negative, so it stops at 0.",
    "vi": "Dòng đúng là `{{ fixed }}`. Phần giao chạy từ mép {{ 'trên' if axis else 'trái' }} lớn hơn đến mép {{ 'dưới' if axis else 'phải' }} nhỏ hơn. Khi có khoảng hở, độ dài đó sẽ âm, nên phải chặn ở 0.",
}
HINTS = [
    {"en": "Picture two boxes that overlap a little, then two with a gap between them. Where does the shared part start, and where does it end?", "vi": "Hình dung hai hộp chồng nhau một chút, rồi hai hộp có khoảng hở ở giữa. Phần giao bắt đầu ở đâu và kết thúc ở đâu?"},
    {"en": "The shared part starts once both boxes have started, and ends as soon as one of them ends. And what does the last line give when there is a gap?", "vi": "Phần giao bắt đầu khi cả hai hộp đều đã bắt đầu, và kết thúc ngay khi một hộp kết thúc. Còn khi có khoảng hở thì dòng cuối cho kết quả gì?"},
]
