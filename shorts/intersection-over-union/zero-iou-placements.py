"""Distinguish boundary contact from overlap with positive area."""
KIND = "multi"
SECONDS = 20
SEED = "iou/zero-iou-placements"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    side = int(rng.integers(2, 6))
    gap = int(rng.integers(1, 4))
    positions = [(side, 0), (side, side + gap), (side - 1, 0), (side - 1, side - 1)]
    zeros = [i for i, (x, y) in enumerate(positions)
             if max(0, side - x) * max(0, side - y) == 0]
    return {"side": side, "gap": gap, "zeros": zeros, "positions": positions}


def check(p):
    side = p["side"]
    a = {(x, y) for x in range(side) for y in range(side)}
    zeros = []
    for i, (dx, dy) in enumerate(p["positions"]):
        b = {(x + dx, y + dy) for x, y in a}
        if not a & b:
            zeros.append(i)
    assert zeros == p["zeros"] == [0, 1]


ASK = {
    "en": "Two boxes are {{ side }} by {{ side }}. Start with B exactly on A. Which moves of B give IoU 0? Tick all.",
    "vi": "Hai hộp đều có kích thước {{ side }} × {{ side }}. Ban đầu B trùng khít với A. Dịch B theo cách nào thì IoU bằng 0? Chọn tất cả.",
}
RIGHT = [
    {"en":"{{ side }} right.","vi":"Sang phải {{ side }} đơn vị."},
    {"en":"{{ side }} right and {{ side + gap }} down.","vi":"Sang phải {{ side }} và xuống {{ side + gap }} đơn vị."},
]
WRONG = [
    ({"en":"{{ side - 1 }} right.","vi":"Sang phải {{ side - 1 }} đơn vị."}, {"en":"A full-height strip one unit wide is still shared.","vi":"Hai hộp vẫn chung một dải rộng một đơn vị, kéo dài hết chiều cao hộp."}),
    ({"en":"{{ side - 1 }} right and {{ side - 1 }} down.","vi":"Sang phải {{ side - 1 }} và xuống {{ side - 1 }} đơn vị."}, {"en":"A shared square of area one remains at the corner.","vi":"Hai hộp vẫn chung một ô vuông diện tích 1 ở góc."}),
]
WHY = {
    "en": "A gap and a touching edge both give zero intersection area. Even a small shared square gives a positive IoU.",
    "vi": "Có khoảng hở hay chỉ chạm cạnh thì diện tích phần giao đều bằng 0. Chỉ cần chung một ô vuông nhỏ thì IoU đã lớn hơn 0.",
}
HINTS = [
    {"en": "The shared part: how wide now, how high?", "vi": "Phần giao còn rộng bao nhiêu, cao bao nhiêu?"},
]
