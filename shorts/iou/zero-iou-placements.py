"""Distinguish boundary contact from overlap with positive area."""
KIND = "multi"
SECONDS = 20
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
    {"en": "IoU is 0 when the shared part has no area. How wide and how high is the shared part after each move?", "vi": "IoU bằng 0 khi phần giao không có diện tích. Sau mỗi cách dịch, phần giao rộng bao nhiêu và cao bao nhiêu?"},
    {"en": "The shared width is {{ side }} minus the move to the right, but never below 0. The height works the same way with the move down.", "vi": "Bề rộng phần giao bằng {{ side }} trừ đi số đơn vị dịch sang phải, nhưng không nhỏ hơn 0. Chiều cao cũng tính như vậy với số đơn vị dịch xuống."},
]
