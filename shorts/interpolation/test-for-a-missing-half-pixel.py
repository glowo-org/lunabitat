"""Choose a resize test that exposes the use of output edges."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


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
    "en": "A test row has {{ width }} distinct pixels. A nearest-neighbour resize may sample at each output pixel’s left edge. The correct version uses its centre. At boundaries both take the right pixel. Which listed output width exposes the bug?",
    "vi": "Một hàng thử có {{ width }} điểm ảnh với các giá trị khác nhau. Phép đổi kích thước bằng láng giềng gần nhất có thể lấy theo mép trái của từng điểm ảnh ra thay vì theo tâm. Gặp ranh giới, cả hai cách lấy bên phải. Chiều rộng nào dưới đây làm lộ lỗi?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong[0] }}", {"en": "At the original width, each left edge and its centre pick the same input pixel.", "vi": "Khi giữ chiều rộng ban đầu, mép trái và tâm của mỗi điểm ảnh đều chọn cùng một điểm ảnh vào."}),
    ("{{ wrong[1] }}", {"en": "This whole-number enlargement fits each output pixel entirely inside one input pixel.", "vi": "Khi phóng to theo hệ số nguyên này, mỗi điểm ảnh ra nằm trọn trong một điểm ảnh vào."}),
]
WHY = {
    "en": "At width {{ right }}, the first centre reads column {{ centre_first }} and the first left edge reads column 0. This also works at other widths, such as 1. Only {{ right }} exposes the difference among the options.",
    "vi": "Với chiều rộng {{ right }}, tâm đầu tiên lấy cột {{ centre_first }}, còn mép trái đầu tiên lấy cột 0. Chiều rộng khác, như 1, cũng làm lộ lỗi. Trong các phương án chỉ có {{ right }} làm được điều đó.",
}

HINTS = [
    {"en": "The first output pixel's left edge and centre.", "vi": "Mép trái và tâm của điểm ảnh ra đầu tiên."},
]
