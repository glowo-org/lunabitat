"""morphology, in short: what See why opens, with a mask to try the four operations on."""
from draw import Widget, bitmap

TEXT = {
    "en": r"""On a mask (white is 1), lay a small square over every pixel:

- **Erosion**: the pixel stays white only if the whole square is white. White loses a layer.
- **Dilation**: it turns white if anything in the square is. White gains a layer.
- **Opening**, erosion then dilation: white parts that the square does not fit into vanish.
- **Closing**, dilation then erosion: black parts that it does not fit into fill up.

![](figure:try)""",
    "vi": r"""Trên mask (trắng là 1), đặt một hình vuông nhỏ lên từng điểm ảnh:

- **Phép co (erosion)**: điểm ảnh chỉ còn trắng nếu cả hình vuông đều trắng. Phần trắng mất một lớp.
- **Phép giãn (dilation)**: nó thành trắng nếu trong hình vuông có chỗ nào trắng. Phần trắng dày thêm một lớp.
- **Phép mở (opening)**, co rồi giãn: phần trắng mà hình vuông không lọt vào được thì biến mất.
- **Phép đóng (closing)**, giãn rồi co: phần đen mà hình vuông không lọt vào được thì được lấp.

![](figure:try)""",
}

# two blocks with a narrow gap, a hair and a speck, far enough from each other and from the border
MASK = [
    "................",
    "................",
    "..###.####...#..",
    "..###.####......",
    "..###.####......",
    "..###.####......",
    "..###.#######...",
    "................",
    "................",
]
LABELS = {
    "en": {"start": "Start", "erosion": "Erosion", "dilation": "Dilation", "opening": "Opening", "closing": "Closing", "gone": "removed", "new": "added",
           "square": "Square:", "hint": "Pick an operation. Point at a pixel to lay the square over it, click to switch it on or off."},
    "vi": {"start": "Ban đầu", "erosion": "Co", "dilation": "Giãn", "opening": "Mở", "closing": "Đóng", "gone": "bị xoá", "new": "được thêm",
           "square": "Hình vuông:", "hint": "Chọn một phép. Rê chuột lên một điểm ảnh để đặt hình vuông lên đó, bấm để bật hoặc tắt nó."},
}


def figures(p, lang):
    rows = [[int(c == "#") for c in r] for r in MASK]
    return {"try": Widget("morphology", {"mask": MASK, "op": "opening", "size": 3, "labels": LABELS[lang]}, bitmap(rows))}
