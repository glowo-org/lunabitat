"""Diagnose a missing stripe in the first pyramid reduction."""
KIND = "multi"
SECONDS = 25
SEED = "image-pyramid/size-after-levels"
COMPOSER = "GPT-6.2 Sol"

PIPELINES = [
    {"en": "Sample without blurring.", "vi": "Lấy mẫu mà không làm mờ."},
    {"en": "Sample, then blur.", "vi": "Lấy mẫu rồi làm mờ."},
    {"en": "Blur, then sample.", "vi": "Làm mờ rồi lấy mẫu."},
    {"en": "Blur without sampling.", "vi": "Làm mờ mà không lấy mẫu."},
]


def make(rng):
    width = int(rng.choice([9, 11, 13]))
    column = int(rng.choice(range(1, width - 1, 2)))
    sampled = range(0, width, 2)
    disappears = column not in sampled and any(abs(x - column) <= 2 for x in sampled)
    fits = [disappears, disappears, False, False]
    return {"width": width, "column": column, "key": [PIPELINES[i] for i, fit in enumerate(fits) if fit]}


def check(p):
    import numpy as np

    row = np.zeros(p["width"])
    row[p["column"]] = 1
    weights = np.array([1, 4, 6, 4, 1]) / 16

    def blur(samples):
        return np.convolve(np.pad(samples, 2, mode="reflect"), weights, mode="valid")

    paths = [row[::2], blur(row[::2]), blur(row)[::2], blur(row)]
    assert [i for i, result in enumerate(paths) if not result.any()] == [PIPELINES.index(option) for option in p["key"]]


ASK = {
    "en": "A black image {{ width }} columns wide has a white stripe in column {{ column }} (from 0). A faulty Gaussian pyramid step gives an all-black image. Which implementations could do that? Tick all.",
    "vi": "Ảnh đen rộng {{ width }} cột có vạch trắng ở cột {{ column }} (đánh số từ 0). Một bước giảm mức của kim tự tháp Gauss bị lỗi, cho ảnh đen hết. Những cách làm nào có thể gây ra lỗi này? Chọn tất cả.",
}
RIGHT = [{lang: "{{ key[%d].%s }}" % (i, lang) for lang in ("en", "vi")} for i in range(2)]
WRONG = [
    (PIPELINES[2], {"en": "Blurring first spreads brightness to even columns, which survive sampling.",
                    "vi": "Làm mờ trước sẽ lan độ sáng sang các cột chẵn được giữ khi lấy mẫu."}),
    (PIPELINES[3], {"en": "A blur spreads the stripe and leaves nonzero pixels behind.",
                    "vi": "Làm mờ sẽ lan vạch trắng ra và vẫn để lại các điểm ảnh khác 0."}),
]
WHY = {
    "en": "Sampling keeps columns 0, 2, 4 and so on. Before any blur, that skips the white stripe at {{ column }}. Blurring afterwards cannot bring it back.",
    "vi": "Lấy mẫu giữ các cột 0, 2, 4,… Nếu lấy mẫu trước khi làm mờ, vạch ở cột {{ column }} sẽ mất. Làm mờ sau đó không lấy lại được vạch.",
}


HINTS = [
    {"en": "Where does the sampling grid land?", "vi": "Lưới lấy mẫu rơi vào những cột nào?"},
    {"en": "Can the stripe affect nearby pixels?", "vi": "Vạch trắng có ảnh hưởng đến các điểm ảnh lân cận không?"},
]
