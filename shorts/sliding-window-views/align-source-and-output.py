"""Align the two horizontal slices for one signed offset."""
KIND = "choice"
SECONDS = 20
SEED = "shifted-slices/align-source-and-output"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    w = int(rng.integers(6, 10))
    dx = int(rng.choice([-3, -2, -1, 1, 2, 3]))
    first, stop = max(0, -dx), min(w, w - dx)
    out, image = f"{first}:{stop}", f"{first + dx}:{stop + dx}"
    return {"w": w, "dx": dx, "out": out, "image": image, "first": first, "read": first + dx}


def check(p):
    import numpy as np

    src = np.arange(1, p["w"] + 1)
    expected = [src[x + p["dx"]] if 0 <= x + p["dx"] < p["w"] else 0 for x in range(p["w"])]

    def copy(dst, values):
        out = np.zeros_like(src)
        exec(f"out[{dst}] = src[{values}]", {"out": out, "src": src})
        return out.tolist()

    assert copy(p["out"], p["image"]) == expected
    assert copy(p["image"], p["out"]) != expected
    assert copy(p["out"], p["out"]) != expected


ASK = {
    "en": "A row has {{ w }} columns. Start `out` at zero, then copy `image[x + ({{ dx }})]` into `out[x]` wherever the source index is in bounds. Which slice assignment does that?",
    "vi": "Một hàng có {{ w }} cột. Ban đầu `out` toàn số 0, sau đó chép `image[x + ({{ dx }})]` vào `out[x]` ở những vị trí có chỉ số nguồn nằm trong hàng. Lệnh gán lát cắt nào làm đúng?",
}
RIGHT = "`out[{{ out }}] = image[{{ image }}]`"
WRONG = [
    ("`out[{{ image }}] = image[{{ out }}]`", {"en": "Swapping the two slices reads from the opposite side.", "vi": "Đổi chỗ hai lát cắt làm ta đọc từ phía ngược lại."}),
    ("`out[{{ out }}] = image[{{ out }}]`", {"en": "The slices start at the same index here. This reads `image[x]` with no shift.", "vi": "Hai lát cắt bắt đầu ở cùng chỉ số. Cách này đọc `image[x]` mà không dịch."}),
]
WHY = {
    "en": "The first in-bounds pair writes to column {{ first }} and reads column {{ read }}. Consecutive columns keep that same offset of {{ dx }}.",
    "vi": "Cặp đầu tiên nằm trong hàng ghi vào cột {{ first }} và đọc cột {{ read }}. Các cột tiếp theo giữ nguyên độ lệch {{ dx }}.",
}
HINTS = [
    {"en": "Follow a single column of `out`.", "vi": "Lần theo đúng một cột của `out`."},
    {"en": "Which `x` keeps `x + ({{ dx }})` inside the row?", "vi": "Với `x` nào thì `x + ({{ dx }})` còn nằm trong hàng?"},
]
