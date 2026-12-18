"""Erosion, dilation, opening and closing, from the idea of a square laid over each pixel."""
from draw import Widget, bitmap

TEXT = {
    "en": """A **mask** is an image of 0s and 1s. White pixels are 1, the object. Black ones are 0. Lay a small square, say $3 \\times 3$, over every pixel in turn:

- **Erosion**: the pixel stays white only if the **whole** square is white. Objects lose their outer layer.
- **Dilation**: the pixel turns white if **anything** in the square is white. Objects gain a layer.
- **Opening**: erosion, then dilation. White parts too thin for the square to fit into vanish. The rest gets its size back.
- **Closing**: dilation, then erosion. Black holes and gaps too narrow for the square fill up.

![](figure:try)""",
    "vi": """**Mask** là ảnh chỉ gồm 0 và 1. Điểm ảnh trắng là 1, tức là vật. Điểm ảnh đen là 0, tức là nền. Lần lượt đặt một hình vuông nhỏ, ví dụ $3 \\times 3$, lên từng điểm ảnh:

- **Phép co (erosion)**: điểm ảnh chỉ còn trắng nếu **cả** hình vuông đều trắng. Vật mất đi lớp ngoài cùng.
- **Phép giãn (dilation)**: điểm ảnh thành trắng nếu **có chỗ nào** trong hình vuông là trắng. Vật dày thêm một lớp.
- **Phép mở (opening)**: co rồi giãn. Phần trắng nào mảnh đến mức hình vuông không lọt vào được thì biến mất. Phần còn lại trở về kích thước cũ.
- **Phép đóng (closing)**: giãn rồi co. Lỗ đen và khe đen nào hẹp hơn hình vuông thì được lấp.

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
