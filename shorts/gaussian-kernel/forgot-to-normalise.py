"""What a kernel that does not sum to 1 does to a photo."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    total = str(rng.choice(["0.5", "0.7", "0.8", "0.9", "1.2", "1.5", "2", "3"]))
    return {"total": total, "up": float(total) > 1}


def check(p):
    import numpy as np

    k = np.array([1, 2, 1]) / 4 * float(p["total"])
    assert (k @ [10, 10, 10] > 10) == p["up"]


ASK = {
    "en": "The entries of your Gaussian kernel add up to {{ total }}. What happens to the photo, besides the blur?",
    "vi": "Các hệ số của kernel Gauss cộng lại bằng {{ total }}. Ngoài bị mờ, ảnh còn bị sao nữa?",
}
RIGHT = {"en": "it gets {{ 'brighter' if up else 'darker' }}", "vi": "ảnh {{ 'sáng lên' if up else 'tối đi' }}"}
WRONG = [
    ({"en": "it gets {{ 'darker' if up else 'brighter' }}", "vi": "ảnh {{ 'tối đi' if up else 'sáng lên' }}"}, {"en": "The other way: every pixel is multiplied by about {{ total }}.", "vi": "Ngược lại: mọi điểm ảnh bị nhân với khoảng {{ total }}."}),
    ({"en": "it blurs {{ 'more' if up else 'less' }} than it should", "vi": "ảnh bị mờ {{ 'nhiều' if up else 'ít' }} hơn bình thường"}, {"en": "How much it blurs depends on $\\sigma$, not on the total.", "vi": "Mờ nhiều hay ít phụ thuộc vào $\\sigma$, không phải vào tổng."}),
    ({"en": "it shifts sideways", "vi": "ảnh bị dịch sang bên"}, {"en": "The kernel is still symmetric, so nothing moves.", "vi": "Kernel vẫn đối xứng, nên không có gì dịch chuyển."}),
]
WHY = {
    "en": "In a flat area the result is the pixel value times the sum of the kernel: {{ total }} times as bright. A blur should leave flat areas alone, so the sum must be 1.",
    "vi": "Ở vùng phẳng, kết quả là giá trị điểm ảnh nhân với tổng của kernel: độ sáng bị nhân với {{ total }}. Phép làm mờ phải giữ nguyên vùng phẳng, nên tổng phải bằng 1.",
}
HINTS = [
    {"en": "Think of a flat area where every pixel has the same value.", "vi": "Hãy nghĩ tới một vùng phẳng, nơi mọi điểm ảnh có cùng giá trị."},
    {"en": "There, the result is that value times the sum of the kernel.", "vi": "Ở đó, kết quả bằng giá trị ấy nhân với tổng của kernel."},
]
