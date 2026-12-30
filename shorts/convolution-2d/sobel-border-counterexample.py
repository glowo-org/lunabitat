"""Find an image where zero padding changes the Sobel border response."""
KIND = "choice"
SECONDS = 28
COMPOSER = "GPT-6.2 Sol"
ALSO = ["boundary-handling"]

GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]


def make(rng):
    y = int(rng.choice([0, 2]))
    bright = int(rng.integers(1, 5))
    cases = [[bright if i == j else 0 for i in range(3)] for j in range(3)]
    right, = [rows for rows in cases if rows[y] != 0]
    code = f"p = np.pad(I, 1)\ngy = (p[{y}:{y + 3}, 1:4] * Gy).sum()"
    return {"y": y, "code": code, "right": right, "wrong": [cases[1], cases[2 - y]],
            "got": 0, "want": 4 * bright * (-1 if y == 0 else 1)}


def check(p):
    import numpy as np

    for rows, fails in [(p["right"], True), *((v, False) for v in p["wrong"])]:
        image = np.repeat(np.array(rows)[:, None], 3, axis=1)
        kernel = np.array(GY)
        scope = {"np": np, "I": image, "Gy": kernel}
        exec(p["code"], scope)
        y = p["y"]
        # Apply the correct kernel with each outside row clamped to the border.
        patch = image[[min(max(y + offset, 0), 2) for offset in (-1, 0, 1)]]
        want = int((patch * kernel).sum())
        assert (scope["gy"] != want) == fails
        if fails:
            assert scope["gy"] == p["got"] and want == p["want"]


ASK = {
    "en": "Sobel’s `gy` at row {{ y }}, column 1 (from 0): outside `I`, it should read the nearest border pixel. Each option gives `I` (3×3), one value per row, top first. Which makes `gy` wrong?\n\n```python\n{{ code }}\n```",
    "vi": "Ngoài ảnh, Sobel cần lấy điểm ảnh biên gần nhất. Ảnh nào làm mã tính sai? Mỗi giá trị ứng với cả một hàng của ảnh, từ trên xuống.\n\n```python\n{{ code }}\n```",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ wrong[0] }}`", {"en": "This bright row is read from inside the image, so both padding rules give the same result.",
                         "vi": "Hàng sáng này được đọc từ trong ảnh, nên cách đệm nào cũng cho cùng kết quả."}),
    ("`{{ wrong[1] }}`", {"en": "The bright row is at the other border, outside this window.",
                         "vi": "Hàng sáng nằm ở biên bên kia, ngoài cửa sổ đang xét."}),
]
WHY = {
    "en": "At this border the outside row should copy {{ right[y] }}, but `np.pad(I, 1)` inserts 0. The code gives {{ got }} instead of {{ want }}.",
    "vi": "Ở biên này, hàng ngoài ảnh phải chép giá trị {{ right[y] }}, nhưng `np.pad(I, 1)` chèn số 0. Kết quả ra {{ got }}, trong khi đúng là {{ want }}.",
}


HINTS = [
    {"en": "What does the window read outside `I`?", "vi": "Cửa sổ đọc gì ở ngoài ảnh `I`?"},
]
