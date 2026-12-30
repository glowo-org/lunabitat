"""Update a box-filter mean after moving its centre by one column."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    mean = int(rng.integers(4, 7))
    leave = int(rng.integers(3, 6))
    diff = int(rng.choice([-3, 3, 6]))
    enter = leave + diff
    moved_right = bool(rng.integers(2))
    values = [(1, leave), (4, enter), (0, int(rng.integers(1, 8)))]
    if not moved_right:
        values = [(5 - i, v) for i, v in values]
    return {"mean": mean, "leave": leave, "enter": enter, "diff": diff,
            "start": 2 if moved_right else 3, "end": 3 if moved_right else 2,
            "given": sorted(values), "leaving_col": 1 if moved_right else 4,
            "entering_col": 4 if moved_right else 1,
            "answer": mean + diff // 3, "all": mean + diff, "backwards": mean - diff // 3}


def check(p):
    import numpy as np

    row = np.zeros(6)
    for column, value in p["given"]:
        row[column] = value
    row[2], row[3] = 4, 3 * p["mean"] - p["leave"] - 4
    assert row[p["start"] - 1:p["start"] + 2].mean() == p["mean"]
    assert row[p["end"] - 1:p["end"] + 2].mean() == p["answer"]


ASK = {
    "en": "A radius-1 box filter on one row gives {{ mean }} at column {{ start }}. The input has values {{ given | map(attribute=1) | join(', ') }} at columns {{ given | map(attribute=0) | join(', ') }}, respectively. What is the output at column {{ end }}? Count from 0.",
    "vi": "Lọc hộp bán kính 1 trên một hàng cho {{ mean }} ở cột {{ start }}. Ở đầu vào, {% for i, v in given %}cột {{ i }} có giá trị {{ v }}{% if not loop.last %}, {% endif %}{% endfor %}. Đầu ra ở cột {{ end }} bằng bao nhiêu? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("all", {"en": "Divide the change in the sum by the three pixels in the window.",
             "vi": "Chia mức thay đổi của tổng cho ba điểm ảnh trong cửa sổ."}),
    ("backwards", {"en": "Subtract the value in column {{ leaving_col }} and add the one in {{ entering_col }}.",
                   "vi": "Trừ giá trị ở cột {{ leaving_col }} rồi cộng giá trị ở cột {{ entering_col }}."}),
]
WHY = {
    "en": "Column {{ leaving_col }} leaves the window and column {{ entering_col }} enters. The sum changes by $ {{ enter }} - {{ leave }} = {{ diff }}$, so the three-pixel mean becomes {{ answer }}.",
    "vi": "Cột {{ leaving_col }} ra khỏi cửa sổ và cột {{ entering_col }} đi vào. Tổng thay đổi $ {{ enter }} - {{ leave }} = {{ diff }}$, nên giá trị trung bình của ba điểm ảnh là {{ answer }}.",
}
HINTS = [
    {"en": "Which columns are in just one window?", "vi": "Cột nào chỉ nằm trong một cửa sổ?"},
]
