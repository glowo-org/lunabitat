'Infer which edit changed bin counts and which changed only the pixel values.'
KIND = 'number'
SECONDS = 20
SEED = 'histogram/missing-bin-count'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    bins = int(rng.choice([4, 8]))
    width = 256 // bins
    edge = int(rng.integers(1, bins)) * width
    left = int(rng.integers(1, 4))
    right = int(rng.integers(1, 4))
    step = int(rng.choice([-1, 1]))
    pixels = [edge - 1] * left + [edge] * right
    old, new = (edge - 1, edge) if step > 0 else (edge, edge - 1)
    index = int(rng.choice([old // width, new // width]))
    before = sum(v // width == index for v in pixels)
    answer = before + int(new // width == index) - int(old // width == index)
    return {"bins": bins, "pixels": pixels, "old": old, "new": new, "index": index,
            "before": before, "answer": answer, "edge": edge}


def check(p):
    import numpy as np

    new = p["pixels"].copy()
    new[new.index(p["old"])] = p["new"]
    counts, _ = np.histogram(new, bins=p["bins"], range=(0, 256))
    assert counts[p["index"]] == p["answer"]


ASK = {
    'en': 'A row has gray values {{ pixels | join(", ") }}. Split 0–255 into {{ bins }} equal bins, numbered from 0. Change one {{ old }} to {{ new }}. What is the new count in bin {{ index }}?',
    'vi': 'Một hàng có các mức xám {{ pixels | join(", ") }}. Chia 0–255 thành {{ bins }} khoảng bằng nhau, đánh số từ 0. Đổi một điểm từ {{ old }} thành {{ new }}. Khoảng {{ index }} có bao nhiêu điểm?',
}
ANSWER = "answer"
SLIPS = [
    ('before', {'en': 'That is the original count, before the pixel crosses a bin edge.', 'vi': 'Đó là số cũ, trước khi điểm ảnh đổi khoảng.'}),
]
WHY = {
    'en': 'The change crosses the edge at {{ edge }}. Bin {{ index }} goes from {{ before }} to {{ answer }} pixels.',
    'vi': 'Giá trị đổi sang phía bên kia mốc {{ edge }}. Khoảng {{ index }} từ {{ before }} thành {{ answer }} điểm ảnh.',
}

HINTS = [
    {'en': 'Where is the bin edge?', 'vi': 'Ranh giới giữa hai khoảng ở đâu?'},
]
