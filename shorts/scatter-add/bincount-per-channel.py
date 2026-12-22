"""Keep the bin counts for one channel separate from the others."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    target, other = rng.choice(4, 2, replace=False).tolist()
    red_count = int(rng.integers(1, 4))
    green_count = int(rng.choice([n for n in range(1, 4) if n != red_count]))
    red = rng.permutation([target] * red_count + [other] * (3 - red_count)).tolist()
    green = rng.permutation([target] * green_count + [other] * (3 - green_count)).tolist()
    return {"red": red, "green": green, "target": target,
            "answer": red.count(target), "other": green.count(target),
            "pooled": (red + green).count(target)}


def check(p):
    import numpy as np

    pixels = np.column_stack([p["red"], p["green"]])
    counts = np.stack([np.bincount(channel, minlength=4) for channel in pixels.T])
    got = counts[0, p["target"]]
    assert got == p["answer"]
    assert counts[1, p["target"]] == p["other"]
    assert counts[:, p["target"]].sum() == p["pooled"]
    assert len({p["answer"], p["other"], p["pooled"]}) == 3


ASK = {
    "en": "Three pixels have red bin indices [{{ red | join(', ') }}] and green bin indices [{{ green | join(', ') }}]. How many go into bin {{ target }} of the red histogram?",
    "vi": "Ba điểm ảnh có chỉ số khoảng (bin) ở kênh đỏ là [{{ red | join(', ') }}] và ở kênh lục là [{{ green | join(', ') }}]. Khoảng {{ target }} của biểu đồ tần suất kênh đỏ đếm được bao nhiêu điểm ảnh?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ other }}", {"en":"That counts the selected bin in the green channel.","vi":"Đó là số đếm của khoảng này ở kênh lục."}),
    ("{{ pooled }}", {"en":"That pools both channels. Each channel has its own counts.","vi":"Số này gộp cả hai kênh. Mỗi kênh có số đếm riêng."}),
]
WHY = {
    "en": "Count occurrences of {{ target }} in the red indices only.",
    "vi": "Chỉ đếm số lần {{ target }} xuất hiện trong dãy chỉ số của kênh đỏ.",
}
HINTS = [
    {"en": "The histogram of one channel never looks at the other channel. Which list do you need here, and which number do you look for in it?", "vi": "Biểu đồ tần suất của một kênh không hề nhìn sang kênh kia. Ở đây cần dãy nào, và tìm số nào trong dãy đó?"},
]
