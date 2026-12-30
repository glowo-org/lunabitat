"""Compare two clipped box-filter windows with the same centre."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

OUTCOMES = ["lower", "same", "higher"]
LABELS = {
    "en": {"lower": "It falls.", "same": "It stays the same.", "higher": "It rises."},
    "vi": {"lower": "Giảm.", "same": "Giữ nguyên.", "higher": "Tăng."},
}


def make(rng):
    centre = int(rng.choice([1, 2, 3]))
    old = int(rng.integers(3, 6))
    diff = int(rng.choice([-1, 0, 1]))
    added = old + diff
    row = [int(v) for v in rng.integers(1, 8, size=5)]
    row[centre - 1:centre + 2] = [int(v) for v in rng.permutation([old - 2, old, old + 2])]
    added_cols = [x for x in (centre - 2, centre + 2) if 0 <= x < len(row)]
    if len(added_cols) == 1:
        row[added_cols[0]] = added
    else:
        row[added_cols[0]], row[added_cols[1]] = added - 1, added + 1
    right = OUTCOMES[diff + 1]
    order = [right] + [label for label in OUTCOMES if label != right]
    return {"row": row, "centre": centre, "old": old, "added": added, "added_cols": added_cols, "order": order,
            **{lang: [labels[tag] for tag in order] for lang, labels in LABELS.items()}}


def check(p):
    from fractions import Fraction

    def mean(radius):
        values = [v for i, v in enumerate(p["row"]) if abs(i - p["centre"]) <= radius]
        return Fraction(sum(values), len(values))

    a, b = mean(1), mean(2)
    claims = {"lower": b < a, "same": b == a, "higher": b > a}
    assert a == p["old"]
    assert [claims[tag] for tag in p["order"]] == [True, False, False]


ASK = {
    "en": "Apply a box filter to the row `{{ row }}`. At column {{ centre }} (counting from 0), what happens to the output when the radius grows from 1 to 2? Clip at the ends of the row.",
    "vi": "Áp dụng bộ lọc hộp cho hàng `{{ row }}`. Đầu ra tại cột {{ centre }} (đếm từ 0) thay đổi thế nào khi tăng bán kính từ 1 lên 2? Cắt cửa sổ theo hai đầu hàng.",
}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [
    ({"en": "{{ en[%d] }}" % i, "vi": "{{ vi[%d] }}" % i},
     {"en": "The original mean is {{ old }} and the newly included pixels have mean {{ added }}. Compare those two means.",
      "vi": "Giá trị trung bình ban đầu là {{ old }}, còn các điểm ảnh mới vào cửa sổ có giá trị trung bình {{ added }}. So hai giá trị đó."})
    for i in range(1, 3)
]
WHY = {
    "en": "Radius 1 gives mean {{ old }}. Radius 2 adds {% if added_cols | length == 1 %}column{% else %}columns{% endif %} {{ added_cols | join(' and ') }}, with mean {{ added }}, so the output {% if added > old %}rises{% elif added < old %}falls{% else %}stays the same{% endif %}.",
    "vi": "Với bán kính 1, giá trị trung bình là {{ old }}. Bán kính 2 lấy thêm cột {{ added_cols | join(' và ') }}, với giá trị trung bình {{ added }}, nên đầu ra {% if added > old %}tăng{% elif added < old %}giảm{% else %}giữ nguyên{% endif %}.",
}
HINTS = [
    {"en": "Which pixels enter the window?", "vi": "Những điểm ảnh nào được thêm vào cửa sổ?"},
]
