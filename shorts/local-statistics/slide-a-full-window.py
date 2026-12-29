"""Update a window mean using just the value that leaves and the one that enters."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    mean = int(rng.integers(4, 7))
    leave = int(rng.integers(3, 6))
    diff = int(rng.choice([-3, 3, 6]))
    enter = leave + diff
    return {"mean": mean, "leave": leave, "enter": enter, "diff": diff,
            "answer": mean + diff // 3, "all": mean + diff, "backwards": mean - diff // 3}


def check(p):
    import numpy as np

    window = np.array([p["leave"], 4, 3 * p["mean"] - p["leave"] - 4, p["enter"]])
    assert window[:3].mean() == p["mean"]
    assert window[1:].mean() == p["answer"]


ASK = {
    "en": "A box filter along one row has a full 3-pixel window with mean {{ mean }}. The window slides one column. A pixel of value {{ leave }} leaves and one of value {{ enter }} enters. What is the new mean?",
    "vi": "Một bộ lọc hộp chạy trên một hàng. Cửa sổ đủ 3 điểm ảnh có giá trị trung bình {{ mean }}. Khi cửa sổ trượt một cột, điểm có giá trị {{ leave }} ra ngoài và điểm có giá trị {{ enter }} đi vào. Giá trị trung bình mới là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("all", {"en": "The entering pixel minus the leaving pixel changes the sum. Divide that change by 3 to update the mean.", "vi": "Lấy giá trị điểm đi vào trừ giá trị điểm đi ra thì được mức thay đổi của tổng. Chia mức đó cho 3 để cập nhật trung bình."}),
    ("backwards", {"en": "The new sum adds the entering pixel and subtracts the leaving pixel.", "vi": "Tổng mới cộng giá trị điểm đi vào và trừ giá trị điểm đi ra."}),
]
WHY = {
    "en": "The sum changes by $ {{ enter }} - {{ leave }} = {{ diff }}$. The mean changes by a third of that, giving {{ answer }}.",
    "vi": "Tổng thay đổi $ {{ enter }} - {{ leave }} = {{ diff }}$. Giá trị trung bình thay đổi một phần ba lượng đó, thành {{ answer }}.",
}

HINTS = [
    {"en": "The window sum before and after.", "vi": "Tổng trong cửa sổ trước và sau khi trượt."},
]
