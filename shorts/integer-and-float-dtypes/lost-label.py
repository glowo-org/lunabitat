"""Find the round trip that merges adjacent integer labels."""
KIND = "choice"
SECONDS = 20
SEED = "dtype-care/lost-label"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    step = 4 * int(rng.integers(10))
    low = 2**24 + step
    types = ["float32", "float64", "int64"]
    # At this magnitude float32 has only one value for every two integers.
    spacing = 2 ** (low.bit_length() - 24)
    exact = [low, low + 1]
    results = [[spacing * round(v / spacing) for v in exact], exact, exact]
    collapsed = [i for i, values in enumerate(results) if values[0] == values[1]]
    return {"low": low, "high": low + 1, "types": types, "answer": collapsed[0],
            "stored": results[collapsed[0]][0]}


def check(p):
    import numpy as np

    labels = np.array([p["low"], p["high"]], dtype=np.int32)
    for i, dtype in enumerate(p["types"]):
        restored = labels.astype(dtype).astype(np.int32)
        assert (restored[0] == restored[1]) == (i == p["answer"])
        if i == p["answer"]:
            assert restored.tolist() == [p["stored"]] * 2


ASK = {
    "en": "A mask has two `int32` labels, `{{ low }}` and `{{ high }}`. Which intermediate dtype merges them when you convert the mask there and back to `int32`?",
    "vi": "Một mask có hai nhãn kiểu `int32`, `{{ low }}` và `{{ high }}`. Khi đổi mask sang một kiểu trung gian rồi đổi về `int32`, kiểu nào làm hai nhãn thành một?",
}
RIGHT = "`{{ types[answer] }}`"
WRONG = [
    ("`float64`", {"en": "Float64 has enough significant bits to represent both integers exactly.",
                   "vi": "Kiểu float64 có đủ bit có nghĩa để biểu diễn chính xác cả hai số nguyên."}),
    ("`int64`", {"en": "Both labels fit exactly in the wider integer type.",
                 "vi": "Kiểu số nguyên rộng hơn giữ được chính xác cả hai nhãn."}),
]
WHY = {
    "en": "Above $2^{24}$, consecutive `float32` values are two integers apart here. Both labels round to `{{ stored }}`, so the final cast cannot tell them apart.",
    "vi": "Trong khoảng này trên $2^{24}$, hai giá trị `float32` liên tiếp cách nhau 2. Cả hai nhãn cùng được làm tròn thành `{{ stored }}`, nên đổi về kiểu cũ cũng không tách được chúng.",
}

HINTS = [
    {"en": "Gaps between nearby representable numbers.", "vi": "Khoảng cách giữa các số biểu diễn được."},
]
