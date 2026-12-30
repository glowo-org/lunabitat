"""Infer which edit changed bin counts and which changed only the pixel values."""
KIND = "choice"
SECONDS = 20
SEED = "histogram/missing-bin-count"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    edge = int(rng.choice([64, 128, 192]))
    step = int(rng.choice([-2, -1, 1, 2]))
    pixels = [edge - 1, edge, edge + 10]
    if step > 0:
        edits = [(pixels[0], pixels[0] + step), (pixels[1], pixels[1] + step), (pixels[2], pixels[2] + step)]
    else:
        edits = [(pixels[1], pixels[1] + step), (pixels[0], pixels[0] + step), (pixels[2], pixels[2] + step)]
    changed = [old // 64 != new // 64 for old, new in edits]
    return {"pixels": pixels, "pair": edits[changed.index(True)], "within": [edits[i] for i in range(3) if not changed[i]],
            "source": (edge - 1) // 64 if step > 0 else edge // 64,
            "target": edge // 64 if step > 0 else (edge - 1) // 64}


def check(p):
    import numpy as np

    pixels = np.array(p["pixels"])
    edges = [0, 64, 128, 192, 256]
    before, _ = np.histogram(pixels, edges)
    for i, (old, new) in enumerate([p["pair"], *p["within"]]):
        after, _ = np.histogram(np.where(pixels == old, new, pixels), edges)
        assert (not np.array_equal(after, before)) == (i == 0)
        if i == 0:
            assert after[p["source"]] == before[p["source"]] - 1
            assert after[p["target"]] == before[p["target"]] + 1


ASK = {
    "en": "One row has gray values {{ pixels | join(', ') }}. Its histogram divides 0–255 into four equal bins. Which single replacement changes the histogram?",
    "vi": "Một hàng có các mức xám {{ pixels | join(', ') }}. Biểu đồ tần suất chia dải 0–255 thành bốn khoảng bằng nhau. Thay một giá trị nào dưới đây sẽ làm biểu đồ đổi?",
}
RIGHT = "{{ pair[0] }} → {{ pair[1] }}"
WRONG = [
    ("{{ within[%d][0] }} → {{ within[%d][1] }}" % (i, i), {
        "en": "The old and new values fall in the same bin, so the count of that bin stays the same.",
        "vi": "Giá trị cũ và mới cùng thuộc một khoảng, nên số đếm của khoảng đó giữ nguyên.",
    })
    for i in range(2)
]
WHY = {
    "en": "{{ pair[0] }} and {{ pair[1] }} are on opposite sides of a bin boundary. Counting from 0, bin {{ source }} loses one and bin {{ target }} gains one.",
    "vi": "{{ pair[0] }} và {{ pair[1] }} nằm hai bên ranh giới giữa hai khoảng. Đánh số từ 0 thì khoảng {{ source }} mất một điểm ảnh, còn khoảng {{ target }} thêm một điểm.",
}


HINTS = [
    {"en": "Which bin contains each value?", "vi": "Mỗi giá trị thuộc khoảng nào?"},
]
