"""Separate common coordinate changes from edits to one box."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    shift = int(rng.integers(3, 10))
    zoom = int(rng.integers(2, 5))
    return {"shift": shift, "zoom": zoom}


def check(p):
    def cells(box):
        x1, y1, x2, y2 = box
        return {(x, y) for x in range(x1, x2) for y in range(y1, y2)}

    def iou(a, b):
        aa, bb = cells(a), cells(b)
        return len(aa & bb) / len(aa | bb)

    a, b = (0, 0, 2, 2), (1, 0, 3, 2)
    shift, zoom = p["shift"], p["zoom"]

    def move(box):
        x, y, right, bottom = box
        return x + shift, y, right + shift, bottom

    def scale(box):
        return tuple(zoom * v for v in box)

    assert iou(move(a), move(b)) == iou(a, b)
    assert iou(scale(a), scale(b)) == iou(a, b)
    assert iou(move(a), b) != iou(a, b)
    assert iou(scale(a), b) != iou(a, b)


ASK = {
    "en": "Two boxes are on an unlimited plane. Which edits always leave their IoU unchanged? Tick all.",
    "vi": "Hai hộp nằm trên một mặt phẳng không giới hạn. Những thay đổi nào luôn giữ nguyên IoU của hai hộp? Chọn tất cả.",
}
RIGHT = [
    {"en":"Move both boxes right by {{ shift }}.","vi":"Dịch cả hai hộp sang phải {{ shift }} đơn vị."},
    {"en":"Multiply all coordinates of both boxes by {{ zoom }}.","vi":"Nhân mọi toạ độ của cả hai hộp với {{ zoom }}."},
]
WRONG = [
    ({"en":"Move just one box right by {{ shift }}.","vi":"Chỉ dịch một hộp sang phải {{ shift }} đơn vị."}, {"en":"Moving one box can change how much the two boxes share.","vi":"Dịch một hộp có thể làm phần giao của hai hộp thay đổi."}),
    ({"en":"Multiply all coordinates of just one box by {{ zoom }}.","vi":"Chỉ nhân mọi toạ độ của một hộp với {{ zoom }}."}, {"en":"Scaling just one box can change the ratio of the two areas.","vi":"Chỉ phóng to một hộp có thể làm tỉ lệ hai diện tích thay đổi."}),
]
WHY = {
    "en": "Moving both preserves both areas. Scaling both multiplies the intersection and union by the same factor.",
    "vi": "Dịch cả hai hộp thì hai diện tích giữ nguyên. Phóng to cả hai làm diện tích phần giao và phần hợp tăng cùng tỉ lệ.",
}
HINTS = [
    {"en": "IoU is the shared area divided by the area of the union. What does each edit do to these two areas?", "vi": "IoU là diện tích phần giao chia cho diện tích phần hợp. Mỗi thay đổi làm gì với hai diện tích này?"},
    {"en": "Try two boxes that lie exactly on each other, so their IoU is 1. After which edits do they still lie exactly on each other?", "vi": "Thử với hai hộp trùng khít nhau, tức IoU bằng 1. Sau những thay đổi nào thì chúng vẫn trùng khít?"},
]
