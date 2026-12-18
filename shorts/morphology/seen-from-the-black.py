"""Erosion of the white as dilation of the black."""
from draw import bitmap

KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"

MASK = ["..............", ".############.", ".####..######.", ".####..######.", ".############.", ".############.", ".............."]


def figures(p, lang):
    m = [[int(c == "#") for c in r] for r in MASK]
    keep = [[int(all(0 <= i + a < 7 and 0 <= j + b < 14 and m[i + a][j + b] for a in (-1, 0, 1) for b in (-1, 0, 1))) for j in range(14)] for i in range(7)]
    gone = {(i, j) for i in range(7) for j in range(14) if m[i][j] and not keep[i][j]}
    return {"mask": bitmap(m, cell=18), "after": bitmap(m, cell=18, gone=gone)}


ASK = {
    "en": "![](figure:mask)\n\nYou apply an **erosion** to the white part of this mask. What happens to the black part, the hole included?",
    "vi": "![](figure:mask)\n\nBạn dùng **phép co (erosion)** cho phần trắng của mask này. Phần đen, kể cả cái lỗ, sẽ thế nào?",
}
RIGHT = {"en": "it grows, as in a dilation", "vi": "nó to ra, như khi dùng phép giãn (dilation)"}
WRONG = [
    ({"en": "it shrinks too", "vi": "nó cũng nhỏ đi"}, {"en": "Both cannot shrink: every pixel is either white or black.", "vi": "Không thể cả hai cùng nhỏ đi: điểm ảnh nào cũng hoặc trắng hoặc đen."}),
    ({"en": "it stays as it is", "vi": "nó giữ nguyên"}, {"en": "The white that is lost turns black.", "vi": "Phần trắng mất đi trở thành đen."}),
    ({"en": "the hole fills up", "vi": "cái lỗ được lấp"}, {"en": "The white around the hole loses a layer, so the hole gets larger.", "vi": "Phần trắng quanh lỗ mất một lớp, nên lỗ to ra."}),
]
WHY = {
    "en": "![](figure:after)\n\nThe red pixels turn black. A pixel turns black as soon as the square around it holds a black one: that is the rule of dilation, read for black.",
    "vi": "![](figure:after)\n\nCác điểm ảnh đỏ thành đen. Một điểm ảnh thành đen ngay khi hình vuông quanh nó có một điểm đen: đó chính là quy tắc của phép giãn, đọc cho màu đen.",
}
