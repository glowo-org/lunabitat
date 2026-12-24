"""Track a peak moving into or out of a stride-2 pooling window."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
ALSO = ["sliding-windows"]


def make(rng):
    base = int(rng.integers(0, 4))
    peak = base + int(rng.integers(2, 7))
    old, new = (1, 2) if rng.integers(2) else (2, 1)
    old_right = peak if old >= 2 else base
    new_right = peak if new >= 2 else base
    return {"base": base, "peak": peak, "old": old, "new": new,
            "before": old_right, "after": new_right, "zero": 0, "answer": new_right - old_right}


def check(p):
    import numpy as np

    images = np.full((2, 2, 4), p["base"])
    images[0, 0, p["old"]] = p["peak"]
    images[1, 0, p["new"]] = p["peak"]
    right = np.lib.stride_tricks.sliding_window_view(images, (2, 2), axis=(1, 2))[:, :, ::2]
    before, after = right[:, 0, 1].max(axis=(1, 2))
    assert (before, after) == (p["before"], p["after"])
    assert after - before == p["answer"] != p["zero"]


ASK = {
    "en": "A $2 \\times 4$ map is all {{ base }} except a {{ peak }} in column {{ old }}. Move that peak to column {{ new }}. With $2 \\times 2$ max pooling, stride 2 and indices from 0, subtract the old right output from the new one.",
    "vi": "Ảnh $2 \\times 4$ toàn số {{ base }}, trừ một ô {{ peak }} ở cột {{ old }}. Dời đỉnh sang cột {{ new }}. Với max pooling $2 \\times 2$, bước 2, cột đánh số từ 0, lấy kết quả mới trừ kết quả cũ ở cửa sổ bên phải.",
}
ANSWER = "answer"
SLIPS = [
    ("zero", {"en": "Moving within one window can leave its maximum unchanged. This move crosses into another window.",
              "vi": "Dời trong cùng cửa sổ có thể giữ nguyên giá trị lớn nhất. Lần này đỉnh đi sang cửa sổ khác."}),
]
WHY = {
    "en": "The right window covers columns 2 and 3. Its maximum goes from {{ before }} to {{ after }}, a change of {{ answer }}.",
    "vi": "Cửa sổ bên phải phủ cột 2 và 3. Giá trị lớn nhất đổi từ {{ before }} thành {{ after }}, nên hiệu là {{ answer }}.",
}
HINTS = [
    {"en": "Which columns does the right window cover?", "vi": "Cửa sổ bên phải phủ những cột nào?"},
    {"en": "Is the peak in it before the move? After?", "vi": "Trước khi dời, đỉnh có ở trong cửa sổ đó không? Sau khi dời thì sao?"},
]
