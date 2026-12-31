"""Trace the source index through two nearest-neighbour resizes."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(6, 2), (8, 2), (10, 2), (8, 4), (10, 4), (12, 4), (7, 3), (8, 3), (9, 3), (11, 5)]


def make(rng):
    source, middle = SIZES[int(rng.integers(len(SIZES)))]
    selected = middle // 2
    answer = ((2 * selected + 1) * source) // (2 * middle)
    tie = middle % 2 == 0
    return {"source": source, "middle": middle, "selected": selected, "answer": answer,
            "tie": tie, "shortcut": source // 2 if tie else answer + 1,
            "previous": ((2 * selected - 1) * source) // (2 * middle)}


def check(p):
    from bisect import bisect_right
    from fractions import Fraction

    def shrink(row, n):
        borders = [Fraction(i, len(row)) for i in range(1, len(row))]
        centres = [Fraction(2 * i + 1, 2 * n) for i in range(n)]
        return [row[bisect_right(borders, c)] for c in centres]

    row = list(range(p["source"]))
    first = shrink(row, p["middle"])
    assert shrink(first, 1) == [p["answer"]]
    assert shrink(row, 1) == [p["shortcut"] if p["tie"] else p["answer"]]
    assert shrink(list(range(p["middle"])), 1) == [p["selected"]]
    assert first[p["selected"] - 1] == p["previous"]


ASK = {
    "en": "Resize a row from {{ source }} pixels to {{ middle }}, then resize that result to 1 pixel. Use nearest neighbour with half-pixel centres at both steps, taking the right pixel at a tie. Which original index is copied? Count from 0.",
    "vi": "Đổi kích thước một hàng từ {{ source }} xuống {{ middle }} điểm ảnh, rồi thu kết quả còn 1 điểm ảnh. Cả hai lần đều dùng láng giềng gần nhất theo tâm, gặp ranh giới thì lấy bên phải. Điểm ảnh duy nhất ở đầu ra chép điểm ảnh có chỉ số nào của hàng ban đầu? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("shortcut", {"en": "{% if tie %}Going straight to one pixel skips the intermediate row, whose pixel centres are different.{% else %}Count the original columns from zero, not one.{% endif %}",
                  "vi": "{% if tie %}Thu thẳng còn một điểm ảnh sẽ bỏ qua các tâm của hàng trung gian.{% else %}Hãy đánh số cột của hàng ban đầu từ 0.{% endif %}"}),
    ("previous", {"en": "{% if tie %}At the second resize, the centre on the boundary takes the pixel on the right.{% else %}The final centre lands in the middle pixel of the intermediate row. Use that pixel's source.{% endif %}",
                  "vi": "{% if tie %}Ở lần thu thứ hai, tâm nằm trên ranh giới nên lấy điểm ảnh bên phải.{% else %}Tâm cuối nằm trong điểm chính giữa của hàng trung gian. Lần ngược từ điểm đó.{% endif %}"}),
]
WHY = {
    "en": "The final centre {% if tie %}lies on the left border of{% else %}lies in the middle of{% endif %} intermediate pixel {{ selected }}. That pixel copied original pixel {{ answer }}.",
    "vi": "Tâm cuối nằm {% if tie %}ngay mép trái{% else %}ở chính giữa{% endif %} điểm ảnh {{ selected }} trong hàng trung gian. Điểm đó chép điểm ảnh {{ answer }} của hàng ban đầu.",
}

HINTS = [
    {"en": "The midpoint of the {{ middle }}-pixel row.", "vi": "Trung điểm của hàng {{ middle }} điểm ảnh."},
    {"en": "The source of that middle-row pixel.", "vi": "Điểm đó trong hàng trung gian đã chép từ đâu?"},
]
