"""Trace the source index through two nearest-neighbour resizes."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    source, middle = [(6, 2), (8, 2), (10, 2), (8, 4), (10, 4), (12, 4)][int(rng.integers(6))]
    selected = middle // 2
    answer = ((2 * selected + 1) * source) // (2 * middle)
    return {"source": source, "middle": middle, "selected": selected, "answer": answer,
            "direct": source // 2, "left_tie": ((2 * selected - 1) * source) // (2 * middle)}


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
    assert shrink(row, 1) == [p["direct"]]
    assert first[p["selected"] - 1] == p["left_tie"]


ASK = {
    "en": "Resize a row from {{ source }} pixels to {{ middle }}, then resize that result to 1 pixel. Use nearest neighbour with half-pixel centres at both steps, taking the right pixel at a tie. Which original index is copied? Count from 0.",
    "vi": "Đổi kích thước một hàng từ {{ source }} xuống {{ middle }} điểm ảnh, rồi thu kết quả còn 1 điểm ảnh. Cả hai lần đều dùng láng giềng gần nhất theo tâm, gặp ranh giới thì lấy bên phải. Điểm ảnh duy nhất ở đầu ra chép điểm ảnh có chỉ số nào của hàng ban đầu? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("direct", {"en": "Going straight to one pixel skips the intermediate row, whose pixel centres are different.", "vi": "Thu thẳng còn một điểm ảnh bỏ qua hàng trung gian, vốn có các tâm ở vị trí khác."}),
    ("left_tie", {"en": "At the second resize the centre lands between two pixels and takes the one on the right.", "vi": "Ở lần thu thứ hai, tâm nằm giữa hai điểm ảnh và chọn điểm bên phải."}),
]
WHY = {
    "en": "The final centre is on the left border of pixel {{ selected }} of the middle row. That pixel copied original pixel {{ answer }}.",
    "vi": "Tâm cuối cùng nằm ngay mép trái của điểm ảnh {{ selected }} trong hàng trung gian. Điểm đó đã chép điểm ảnh {{ answer }} của hàng ban đầu.",
}

HINTS = [
    {"en": "The midpoint of the {{ middle }}-pixel row.", "vi": "Trung điểm của hàng {{ middle }} điểm ảnh."},
    {"en": "The source of that middle-row pixel.", "vi": "Điểm đó trong hàng trung gian đã chép từ đâu?"},
]
