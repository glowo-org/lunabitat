"""Align two weighted slices over the same valid windows."""
KIND = "choice"
SECONDS = 20
SEED = "shifted-slices/two-kernel-weights"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    a, b = rng.choice([2, 3, 4], 2, replace=False).tolist()
    side = int(rng.choice([0, 2]))
    parts = ["r[:-2]", "r[1:-1]", "r[2:]"]
    term = lambda first, second: f"{a}*{parts[first]} + {b}*{parts[second]}"
    return {"a": a, "b": b, "side": side, "kernel": [b, a, 0] if side == 0 else [0, a, b],
            "right": term(1, side), "wrong": [term(1, 2 - side), term(side, 1), term(1, 1)]}


def check(p):
    import numpy as np

    row = np.arange(1, 7) ** 2
    expected = np.correlate(row, p["kernel"], mode="valid")
    for option in [p["right"], *p["wrong"]]:
        assert np.array_equal(eval(option, {"r": row}), expected) == (option == p["right"])


ASK = {
    "en": "Slide the three weights `{{ kernel }}` along a whole row `r`, starting on the left. Keep only full windows and use the weights in the given order. Which expression computes the weighted sums for all windows?",
    "vi": "Trượt ba trọng số `{{ kernel }}` dọc hàng `r` từ trái sang phải. Chỉ lấy cửa sổ trọn vẹn và giữ nguyên thứ tự trọng số. Biểu thức nào tính tổng có trọng số cho mọi cửa sổ?",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ wrong[0] }}`", {"en": "The off-centre slice comes from the opposite side of each window.", "vi": "Lát cắt lệch lấy giá trị ở phía đối diện trong mỗi cửa sổ."}),
    ("`{{ wrong[1] }}`", {"en": "The centre and its neighbour have swapped weights.", "vi": "Trọng số của ô giữa và ô bên cạnh bị đổi chỗ."}),
    ("`{{ wrong[2] }}`", {"en": "This takes both contributions from the centre slice.", "vi": "Cách này lấy cả hai phần đóng góp từ lát cắt ở giữa."}),
]
WHY = {
    "en": "The centres form `r[1:-1]`. The second slice starts at index {{ side }} to pick the other weighted position in each window.",
    "vi": "Các ô giữa tạo thành `r[1:-1]`. Lát cắt thứ hai bắt đầu ở chỉ số {{ side }} để lấy ô có trọng số còn lại trong mỗi cửa sổ.",
}


HINTS = [
    {"en": "The weighted pixels in the first window.", "vi": "Các điểm ảnh có trọng số trong cửa sổ đầu tiên."},
]
