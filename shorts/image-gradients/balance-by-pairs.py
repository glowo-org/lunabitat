"""Which pairs of pixels can brighten without changing either Sobel component."""
from draw import canvas

KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Each option adds 1 to both named pixels. Which edits leave both Sobel components at E unchanged? Tick all.\n\n![](figure:patch)",
    "vi": "Mỗi phương án tăng giá trị của cả hai điểm ảnh được nêu thêm 1. Phương án nào giữ nguyên cả hai thành phần Sobel tại E? Chọn tất cả.\n\n![](figure:patch)",
}
RIGHT = ["A + I", "D + F"]
WRONG = [
    ("A + C", {"en": "Both pixels are in the upper row, so the vertical component drops.", "vi": "Cả hai điểm đều nằm ở hàng trên, nên thành phần dọc giảm."}),
    ("C + I", {"en": "Both pixels are on the right, so the horizontal component rises.", "vi": "Cả hai điểm đều nằm bên phải, nên thành phần ngang tăng."}),
]
WHY = {
    "en": "An equal increase at opposite pixels cancels both Sobel responses. The four pairs are A + I, B + H, C + G and D + F. Of those, the options show A + I and D + F.",
    "vi": "Tăng đều hai điểm đối xứng qua E thì hai phần tăng triệt tiêu nhau trong cả hai thành phần Sobel. Có bốn cặp: A + I, B + H, C + G và D + F. Trong các phương án có A + I và D + F.",
}


def figures(p, lang):
    f = canvas(212, 166)
    f.note((106, 15), "Pixel labels" if lang == "en" else "Tên các điểm ảnh")
    f.matrix([list("ABC"), list("DEF"), list("GHI")], at=(40, 29), cell=44,
             brackets=False, fills={(1, 1): "blue"})
    return {"patch": f}

HINTS = [
    {"en": "The two pixels' weights in each kernel.", "vi": "Trọng số của hai điểm ảnh trong từng kernel."},
]
