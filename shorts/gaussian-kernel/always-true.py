"""What holds for every normalised Gaussian kernel."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "Which are true for every normalised Gaussian kernel of odd size? Tick all.",
    "vi": "Điều nào đúng với mọi kernel Gauss đã chuẩn hoá có kích thước lẻ? Chọn tất cả.",
}
RIGHT = [
    {"en": "a flat area keeps its value", "vi": "vùng phẳng giữ nguyên giá trị"},
    {"en": "the largest weight is in the centre", "vi": "hệ số lớn nhất nằm ở tâm"},
    {"en": "it looks the same after a quarter turn", "vi": "quay một phần tư vòng, nó vẫn như cũ"},
]
WRONG = [
    ({"en": "some weights far out are negative", "vi": "vài hệ số ở xa là số âm"}, {"en": "An exponential is never negative. Negative weights belong to sharpening and edge filters.", "vi": "Hàm mũ không bao giờ âm. Hệ số âm là của các bộ lọc làm nét và tìm cạnh."}),
    ({"en": "a single bright pixel keeps its value", "vi": "một điểm sáng đơn lẻ giữ nguyên giá trị"}, {"en": "A single bright pixel is spread over its neighbours.", "vi": "Một điểm sáng đơn lẻ bị dàn ra các điểm lân cận."}),
]
WHY = {
    "en": "The weights sum to 1, and each depends only on the distance to the centre. The first keeps flat areas, the second makes all directions equal.",
    "vi": "Các hệ số cộng lại bằng 1, và mỗi hệ số chỉ phụ thuộc khoảng cách tới tâm. Điều đầu giữ nguyên vùng phẳng, điều sau làm mọi hướng như nhau.",
}
HINTS = [
    {"en": "A Gaussian weight depends on one thing only: the distance from the centre.", "vi": "Hệ số Gauss chỉ phụ thuộc một thứ: khoảng cách tới tâm."},
    {"en": "And the weights add up to 1, and $e$ to any power is positive.", "vi": "Các hệ số cộng lại bằng 1, và $e$ mũ bao nhiêu cũng là số dương."},
]
