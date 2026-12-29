"""Choose a resize test that exposes the use of output edges."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(3, 9))
    grow = width * int(rng.choice([2, 3]))
    shrink = width // 2
    sizes = [width, grow, shrink]
    wrong = [n for n in sizes if all((2 * i + 1) * width // (2 * n) == i * width // n for i in range(n))]
    right, = set(sizes) - set(wrong)
    return {"width": width, "right": right, "wrong": wrong, "grow": grow, "centre_first": width // (2 * right)}


def check(p):
    from fractions import Fraction

    def detects(size):
        pixel_width = Fraction(p["width"], size)
        left = [int(i * pixel_width) for i in range(size)]
        centres = [int(i * pixel_width + pixel_width / 2) for i in range(size)]
        return left != centres

    assert detects(p["right"])
    assert not any(detects(size) for size in p["wrong"])


ASK = {
    "en": "A test row has {{ width }} different pixel values. You suspect a nearest-neighbour resize uses each output pixel’s left edge instead of its centre. At ties both methods take the pixel to the right. Which output width would reveal the bug?",
    "vi": "Một hàng thử có {{ width }} điểm ảnh mang các giá trị khác nhau. Bạn nghi phép đổi kích thước dùng mép trái thay cho tâm điểm ảnh ra. Cả hai cách đều lấy bên phải khi gặp ranh giới. Chiều rộng đầu ra nào sẽ lộ lỗi?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong[0] }}", {"en": "At the original width, each left edge and its centre pick the same input pixel.", "vi": "Khi giữ chiều rộng ban đầu, mép trái và tâm của mỗi điểm ảnh đều chọn cùng một điểm ảnh vào."}),
    ("{{ wrong[1] }}", {"en": "This whole-number enlargement fits each output pixel entirely inside one input pixel.", "vi": "Khi phóng to theo hệ số nguyên này, mỗi điểm ảnh ra nằm trọn trong một điểm ảnh vào."}),
]
WHY = {
    "en": "At width {{ right }}, the first centre picks input pixel {{ centre_first }}, while the first left edge picks pixel 0. The row's distinct values make that difference visible.",
    "vi": "Với chiều rộng {{ right }}, tâm đầu tiên chọn điểm ảnh vào {{ centre_first }}, còn mép trái đầu tiên chọn điểm ảnh 0. Các giá trị khác nhau làm lộ sự sai lệch.",
}

HINTS = [
    {"en": "The first output pixel's left edge and centre.", "vi": "Mép trái và tâm của điểm ảnh ra đầu tiên."},
]
