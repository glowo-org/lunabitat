"""The steps from a colour image to the area of a red dot, with specks to remove on the way."""
ALSO = ["color-thresholding", "morphological-operations"]
KIND = "order"
SECONDS = 30
SEED = "color-segmentation/area-of-the-dot"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A large red dot lies on a gray wall. Noise has turned a few single wall pixels red too. Put the steps in order to find about how many pixels the dot has.",
    "vi": "Trên bức tường xám có một chấm đỏ lớn. Nhiễu làm vài điểm ảnh lẻ của tường cũng thành đỏ. Xếp các bước theo đúng thứ tự để biết chấm đỏ có khoảng bao nhiêu điểm ảnh.",
}
STEPS = [
    {"en": r"at every pixel, compute $R - \max(G, B)$", "vi": r"tại mỗi điểm ảnh, tính $R - \max(G, B)$"},
    {"en": "compare it with a threshold to get a mask", "vi": "so kết quả với một ngưỡng để được mask"},
    {"en": "erode the mask with a $3 \\times 3$ square", "vi": "áp dụng phép co (erosion) lên mask với hình vuông $3 \\times 3$"},
    {"en": "dilate the mask with the same square", "vi": "áp dụng phép giãn (dilation) lên mask với cùng hình vuông đó"},
    {"en": "count the white pixels", "vi": "đếm số điểm ảnh trắng"},
]
WHY = {
    "en": "First turn colour into one number, then into a mask. Erosion wipes out the single pixels, and dilation gives the dot its size back. Dilating first makes each speck $3 \\times 3$, and the erosion only brings it back to one pixel.",
    "vi": "Trước hết đổi màu thành một con số, rồi thành mask. Phép co xoá các điểm lẻ, phép giãn trả lại kích thước cho chấm đỏ. Nếu giãn trước thì mỗi điểm lẻ nở thành $3 \\times 3$, và phép co chỉ đưa nó về lại một điểm.",
}
HINTS = [
    {"en": "What does each step need as input?", "vi": "Mỗi bước cần đầu vào là gì?"},
    {"en": "Which removes a lone pixel: erode or dilate?", "vi": "Phép nào xoá được điểm ảnh lẻ: co hay giãn?"},
]
