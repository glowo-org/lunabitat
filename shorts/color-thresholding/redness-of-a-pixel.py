"""Recall which rival channel limits a red mask's contrast score."""
KIND = "choice"
SECONDS = 20
SEED = "color-segmentation/redness-of-a-pixel"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    rival = int(rng.integers(1, 3))
    rgb = [0.8, 0.2, 0.2]
    rgb[rival] = float(rng.choice([0.4, 0.5, 0.6]))
    scores = [round(rgb[0] - max(rgb[i] - 0.1 if i == c else rgb[i] for i in (1, 2)), 2)
              for c in (1, 2)]
    improves = [name for name, score in zip("GB", scores) if score > rgb[0] - max(rgb[1:])]
    return {"rgb": rgb, "rival": "RGB"[rival], "right": improves[0], "other": "RGB"[3 - rival]}


def check(p):
    import numpy as np

    r, g, b = p["rgb"]
    # Red must clear both channel gaps.
    original = min(r - g, r - b)
    changed = np.array([[r - g + 0.1, r - b], [r - g, r - b + 0.1]]).min(axis=1)
    assert [c for c, score in zip("GB", changed) if score > original + 1e-9] == [p["right"]]


ASK = {
    "en": "A pixel is $(R,G,B) = ({{ rgb | join(', ') }})$. For the red laser mask's redness score, which single change raises the score: lowering $G$ by 0.1 or lowering $B$ by 0.1?",
    "vi": "Một điểm ảnh có $(R,G,B) = ({{ rgb | join(', ') }})$. Để tăng độ đỏ dùng trong mask chấm laser, cần thay đổi gì: giảm $G$ đi 0.1 hay giảm $B$ đi 0.1?",
}
RIGHT = {"en": "Only lower {{ right }}.", "vi": "Chỉ giảm {{ right }}."}
WRONG = [
    ({"en": "Only lower {{ other }}.", "vi": "Chỉ giảm {{ other }}."},
     {"en": "{{ other }} is already the lower rival channel. It does not limit the score.",
      "vi": "{{ other }} vốn đã là kênh đối thủ thấp hơn, nên không quyết định điểm độ đỏ."}),
    ({"en": "Either change raises it.", "vi": "Giảm kênh nào điểm cũng tăng."},
     {"en": "Lowering the smaller rival channel leaves the strongest rival unchanged.",
      "vi": "Giảm kênh đối thủ thấp hơn vẫn giữ nguyên kênh đối thủ mạnh nhất."}),
    ({"en": "Neither change raises it.", "vi": "Giảm kênh nào điểm cũng không tăng."},
     {"en": "A red score compares channels, so it can rise even when $R$ stays fixed.",
      "vi": "Điểm độ đỏ so sánh các kênh, nên vẫn có thể tăng khi $R$ giữ nguyên."}),
]
WHY = {
    "en": "The score is $R - \\max(G,B)$. Only lowering {{ rival }} lowers the larger rival channel.",
    "vi": "Điểm độ đỏ là $R - \\max(G,B)$. Chỉ khi giảm {{ rival }} thì giá trị lớn hơn trong hai kênh đối thủ mới giảm.",
}


HINTS = [
    {"en": "The two channels competing with red.", "vi": "Hai kênh cạnh tranh với kênh đỏ."},
]
