"""What holds for every normalised Gaussian kernel."""
KIND = "multi"
SECONDS = 25
SEED = "gaussian-kernel/always-true"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Consider a centred, normalised, isotropic Gaussian kernel on an odd square, at least $3 \\times 3$. Ignore image borders. Which statements are true? Tick all.",
    "vi": "Xét một kernel Gauss đẳng hướng đã chuẩn hoá, đặt tâm ở giữa hình vuông có cạnh lẻ, ít nhất $3 \\times 3$. Bỏ qua biên ảnh. Chọn mọi nhận xét đúng.",
}
RIGHT = [
    {"en": "a constant image keeps its value", "vi": "ảnh có giá trị đồng nhất giữ nguyên giá trị đó"},
    {"en": "the largest weight is in the centre", "vi": "hệ số lớn nhất nằm ở tâm"},
    {"en": "the kernel looks the same after a quarter turn", "vi": "kernel giữ nguyên khi quay một phần tư vòng"},
]
WRONG = [
    ({"en": "some weights far out are negative", "vi": "vài hệ số ở xa là số âm"}, {"en": "An exponential is never negative. Every Gaussian weight is positive.", "vi": "Hàm mũ không bao giờ âm. Mọi trọng số Gauss đều dương."}),
    ({"en": "an isolated bright pixel on black keeps its value", "vi": "một điểm sáng đơn lẻ trên nền đen giữ nguyên giá trị"}, {"en": "A single bright pixel is spread over its neighbours.", "vi": "Một điểm sáng đơn lẻ bị dàn ra các điểm lân cận."}),
]
WHY = {
    "en": "The weights sum to 1, and each depends only on the distance to the centre. Unit sum keeps a constant image unchanged. The centre is closest, and a quarter turn preserves all distances.",
    "vi": "Các hệ số cộng lại bằng 1, và mỗi hệ số chỉ phụ thuộc khoảng cách tới tâm. Tổng bằng 1 giữ nguyên ảnh đồng nhất. Tâm có khoảng cách nhỏ nhất, còn phép quay một phần tư vòng giữ nguyên mọi khoảng cách.",
}

HINTS = [
    {"en": "The shape of the Gaussian bell.", "vi": "Hình dạng của chuông Gauss."},
    {"en": "The total weight of the kernel.", "vi": "Tổng các hệ số của kernel."},
]
