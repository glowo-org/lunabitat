"""The filter that no kernel can express."""
KIND = "choice"
SECONDS = 15
SEED = "rank-filter/no-kernel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Ignore image borders. Which operation cannot be computed by sliding a fixed set of weights and summing the products?",
    "vi": "Bỏ qua biên ảnh. Phép nào không thể tính bằng cách trượt một bộ trọng số cố định rồi cộng các tích?",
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
    {"en": "What decides a pixel's weight?", "vi": "Điều gì quyết định hệ số của một điểm ảnh?"},
]
