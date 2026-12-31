'Identify what leaks into a bright-red mask when AND becomes OR.'
KIND = 'number'
SECONDS = 20
SEED = 'color-segmentation/two-rules-joined'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 9


def make(rng):
    threshold = int(rng.choice([3, 4, 5]))
    op = str(rng.choice(["AND", "OR"]))
    a, b, c = rng.integers(0, 2, size=3).tolist()
    if a and not (b or c):
        c = 1
    pixels = [[9, 1, 2], [8, 1, 8 - threshold - a],
              [7, 7 - threshold - b, 1], [6, 6 - threshold - c, 0]]
    r_ok = [r > 7 for r, _, _ in pixels]
    red_ok = [r - max(g, b) > threshold for r, g, b in pixels]
    both = sum(a and b for a, b in zip(r_ok, red_ok))
    either = sum(a or b for a, b in zip(r_ok, red_ok))
    return {"pixels": [[c / 10 for c in pixel] for pixel in pixels], "threshold": threshold / 10,
            "op": op, "vi_op": "VÀ" if op == "AND" else "HOẶC",
            "answer": both if op == "AND" else either, "other": either if op == "AND" else both,
            "redness": [(r - max(g, b)) / 10 for r, g, b in pixels]}


def check(p):
    import numpy as np

    rgb = np.rint(np.array(p["pixels"]) * 10).astype(int)
    r, g, b = rgb.T
    u = round(p["threshold"] * 10)
    a = r > 7
    b = (r - g > u) & (r - b > u)
    fn = np.logical_and if p["op"] == "AND" else np.logical_or
    other = np.logical_or if p["op"] == "AND" else np.logical_and
    assert fn(a, b).sum() == p["answer"] and other(a, b).sum() == p["other"]
    assert p["answer"] != p["other"]


ASK = {
    'en': 'Each RGB triple is one pixel: ${{ pixels | tex }}$. A laser mask joins $R > 0.7$ {{ op }} redness $> {{ threshold }}$. How many pixels pass?',
    'vi': 'Mỗi bộ RGB là một điểm ảnh: ${{ pixels | tex }}$. Mask dò laser ghép hai điều kiện $R > 0.7$ {{ vi_op }} độ đỏ $> {{ threshold }}$. Có bao nhiêu điểm ảnh đạt?',
}
ANSWER = "answer"
SLIPS = [
    ('other', {'en': 'That uses the other join.', 'vi': 'Bạn đã dùng cách ghép còn lại.'}),
]
WHY = {
    'en': 'The redness scores are {{ redness | join(", ") }}. Count pixels that pass {% if op == "AND" %}both tests{% else %}at least one test{% endif %}: {{ answer }}.',
    'vi': 'Độ đỏ lần lượt là {{ redness | join(", ") }}. Có {{ answer }} điểm ảnh đạt {% if op == "AND" %}cả hai điều kiện{% else %}ít nhất một điều kiện{% endif %}.',
}

HINTS = [
    {'en': 'Which pixels sit right at a cutoff?', 'vi': 'Điểm ảnh nào có giá trị đúng bằng ngưỡng?'},
]
