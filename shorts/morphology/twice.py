"""Opening a mask that was already opened."""
from draw import bitmap, row

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"

MASK = ["..............", ".######....#..", ".######.......", ".#########....", ".######.......", ".######..#....", ".............."]


def figures(p, lang):
    m = [[int(c == "#") for c in r] for r in MASK]
    once = [[int(1 <= i <= 5 and 1 <= j <= 6) for j in range(14)] for i in range(7)]
    words = ("the mask", "after one opening") if lang == "en" else ("mask ban đầu", "sau một lần mở")
    return {"steps": row(bitmap(m, cell=14), bitmap(once, cell=14), captions=words, between="→")}


ASK = {
    "en": "![](figure:steps)\n\nAn **opening** with a $3 \\times 3$ square has cleaned this mask. You open the result again with the same square. What changes?",
    "vi": "![](figure:steps)\n\n**Phép mở (opening)** với hình vuông $3 \\times 3$ đã làm sạch mask này. Bạn mở kết quả thêm lần nữa bằng chính hình vuông đó. Điều gì thay đổi?",
}
RIGHT = {"en": "nothing", "vi": "không gì cả"}
WRONG = [
    ({"en": "the corners of the block go", "vi": "khối trắng mất các góc"}, {"en": "The square fits into each corner of the block, so the corners stay.", "vi": "Hình vuông nằm lọt vào từng góc của khối, nên các góc vẫn còn."}),
    ({"en": "the block shrinks by one layer", "vi": "khối trắng mất một lớp"}, {"en": "That is erosion alone. The dilation after it puts the layer back.", "vi": "Đó là khi chỉ co. Phép giãn theo sau trả lại lớp đó."}),
    ({"en": "the specks come back", "vi": "các đốm xuất hiện lại"}, {"en": "What is gone is gone: nothing is left to grow back.", "vi": "Đã mất là mất: không còn gì để nở lại."}),
]
WHY = {
    "en": "After the first opening, every white pixel lies somewhere the whole square fits. So the second one finds nothing to remove.",
    "vi": "Sau lần mở đầu tiên, điểm ảnh trắng nào cũng nằm ở chỗ mà cả hình vuông lọt vào được. Nên lần thứ hai không còn gì để xoá.",
}
