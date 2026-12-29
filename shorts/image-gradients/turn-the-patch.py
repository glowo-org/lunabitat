"""Track the two signed components through a clockwise quarter turn."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    gx = int(rng.choice([-3, -2, 2, 3]))
    gy = int(rng.choice([-1, 1]))
    return {"gx": gx, "gy": gy, "right": [-gy, gx], "swapped": [gy, gx],
            "reverse": [gy, -gx], "same_axes": [-gx, -gy]}


def check(p):
    import numpy as np

    y, x = np.indices((3, 3))
    rotated = np.rot90((p["gx"] * x + p["gy"] * y) / 8, -1)
    k = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    actual = [np.sum(rotated * k), np.sum(rotated * k.T)]
    assert [p[tag] == actual for tag in ("right", "swapped", "reverse", "same_axes")] == [True, False, False, False]


ASK = {
    "en": "A patch has Sobel components $(g_x,g_y)=({{ gx }},{{ gy }})$ at its centre. Positive directions are right and down, respectively. Turn the patch a quarter turn clockwise. What are the new $(g_x,g_y)$?",
    "vi": "Tại tâm vùng ảnh, hai thành phần Sobel là $(g_x,g_y)=({{ gx }},{{ gy }})$. Chiều dương lần lượt hướng sang phải và xuống dưới. Xoay vùng ảnh một phần tư vòng theo chiều kim đồng hồ. Cặp $(g_x,g_y)$ mới là gì?",
}
RIGHT = "$({{ right | join(', ') }})$"
WRONG = [
    ("$({{ swapped | join(', ') }})$", {"en": "The old downward direction now points left, so its component changes sign.", "vi": "Chiều đi xuống trước đây giờ hướng sang trái, nên thành phần đó đổi dấu."}),
    ("$({{ reverse | join(', ') }})$", {"en": "That is the pair for a counterclockwise turn.", "vi": "Đây là cặp thành phần khi xoay ngược chiều kim đồng hồ."}),
    ("$({{ same_axes | join(', ') }})$", {"en": "Changing both signs without swapping axes describes a half turn.", "vi": "Đổi cả hai dấu mà giữ nguyên hai trục tương ứng với xoay nửa vòng."}),
]
WHY = {
    "en": "The old downward change now points left, giving $g_x={{ right[0] }}$. The old rightward change now points down, giving $g_y={{ right[1] }}$.",
    "vi": "Thay đổi theo chiều xuống trước đây giờ hướng sang trái, nên $g_x={{ right[0] }}$. Thay đổi theo chiều sang phải giờ hướng xuống, nên $g_y={{ right[1] }}$.",
}

HINTS = [
    {"en": "The gradient arrow turns with the patch.", "vi": "Mũi tên gradient xoay cùng vùng ảnh."},
    {"en": "Where does the old down direction point?", "vi": "Chiều hướng xuống ban đầu quay về phía nào?"},
]
