"""Map an output position to the bottom row of its input window."""
KIND = "number"
SECONDS = 20
SEED = "sliding-windows/source-corner"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    i, s = rng.integers(2, 5, 2).tolist()
    k = int(rng.choice([size for size in range(2, 6) if size - 1 != i * (s - 1)]))
    top = i * s
    return {"i": i, "s": s, "k": k, "top": top, "answer": top + k - 1, "stride_one": i + k - 1, "below": top + k}


def check(p):
    import numpy as np

    row_indices = np.arange(p["answer"] + p["k"])
    windows = np.lib.stride_tricks.sliding_window_view(row_indices, p["k"])[::p["s"]]
    assert windows[p["i"], -1] == p["answer"]
    assert len({p["answer"], p["top"], p["stride_one"], p["below"]}) == 4


ASK = {
    "en": "Pool with {{ k }} × {{ k }} windows, a step of {{ s }} and no padding. Input and output rows count from 0. What input row is at the bottom of the window for output row {{ i }}?",
    "vi": "Pooling dùng cửa sổ {{ k }} × {{ k }}, bước {{ s }}, không đệm. Hàng của cả ảnh vào lẫn ảnh ra đều đếm từ 0. Cửa sổ cho hàng ra {{ i }} kết thúc ở hàng nào của ảnh vào?",
}
ANSWER = "answer"
SLIPS = [
    ("top", {"en": "That is the top row. Move down another {{ k - 1 }} row{% if k > 2 %}s{% endif %} to reach the bottom.", "vi": "Đó là hàng trên cùng. Đi xuống thêm {{ k - 1 }} hàng mới tới đáy cửa sổ."}),
    ("stride_one", {"en": "That uses a step of 1. The top row advances by {{ s }} each time.", "vi": "Cách này dùng bước 1. Hàng trên cùng tiến {{ s }} hàng mỗi lần."}),
    ("below", {"en": "That is the row just below the window. The top row is already the first of its {{ k }} rows.", "vi": "Đó là hàng ngay dưới cửa sổ. Hàng trên cùng đã là hàng đầu tiên trong {{ k }} hàng của nó."}),
]
WHY = {
    "en": "The window starts at row {{ i }} × {{ s }} = {{ top }}. Including that row, its {{ k }} rows end at row {{ answer }}.",
    "vi": "Cửa sổ bắt đầu ở hàng {{ i }} × {{ s }} = {{ top }}. Đếm {{ k }} hàng kể từ hàng này thì đến hàng {{ answer }}.",
}
HINTS = [
    {"en": "First, where does that window start?", "vi": "Trước hết, cửa sổ đó bắt đầu ở đâu?"},
    {"en": "The starting row is already one of the {{ k }}.", "vi": "Hàng bắt đầu đã là một trong {{ k }} hàng."},
]
