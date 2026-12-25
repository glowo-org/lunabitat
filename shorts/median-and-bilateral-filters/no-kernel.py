"""The filter that no kernel can express."""
ALSO = ["convolution-2d"]
KIND = "choice"
SECONDS = 15
SEED = "rank-filter/no-kernel"
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "Which of these cannot be written as sliding one fixed kernel over the image?",
    "vi": "Phép nào không thể viết thành việc trượt một kernel cố định trên ảnh?",
}
RIGHT = {"en": "the median of a $3 \\times 3$ window", "vi": "trung vị của cửa sổ $3 \\times 3$"}
WRONG = [
    ({"en": "the mean of a $3 \\times 3$ window", "vi": "trung bình của cửa sổ $3 \\times 3$"}, {"en": "The kernel has $\\tfrac{1}{9}$ everywhere.", "vi": "Kernel có $\\tfrac{1}{9}$ ở mọi chỗ."}),
    ({"en": "the right neighbour minus the left one", "vi": "điểm bên phải trừ điểm bên trái"}, {"en": "The kernel is $(-1, 0, 1)$.", "vi": "Kernel là $(-1, 0, 1)$."}),
    ({"en": "moving the image by one pixel", "vi": "dịch ảnh đi một điểm ảnh"}, {"en": "The kernel has a single 1, next to the centre.", "vi": "Kernel có đúng một số 1, nằm cạnh tâm."}),
]
WHY = {
    "en": "A kernel gives each place in the window a fixed weight. The median gives all the weight to one pixel, and which one depends on the values.",
    "vi": "Kernel cho mỗi vị trí trong cửa sổ một hệ số cố định. Trung vị dồn hết cho một điểm, và điểm nào thì tuỳ vào các giá trị.",
}
HINTS = [
    {"en": "A kernel's weights never look at the pixels.", "vi": "Hệ số của kernel không bao giờ phụ thuộc vào giá trị điểm ảnh."},
]
