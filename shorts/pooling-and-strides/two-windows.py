"""Infer the stride from the second pooled response."""
KIND = "choice"
SECONDS = 20
SEED = "pooling/two-windows"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    while True:
        tail = rng.choice(range(2, 10), 4, replace=False).tolist()
        row = [0, 1, 0, *tail]
        if len({max(row[s:s + 2]) for s in (3, 4, 5)}) == 3:
            break
    strides = [3, 4, 5]
    answer = int(rng.choice(strides))
    wrong = [s for s in strides if s != answer]
    return {"row": row, "second": max(row[answer:answer + 2]), "answer": answer, "wrong": wrong,
            "other": [max(row[s:s + 2]) for s in wrong]}


def check(p):
    import numpy as np

    windows = np.lib.stride_tricks.sliding_window_view(np.tile(p["row"], (2, 1)), (2, 2))[0]
    outputs = {s: windows[::s].max(axis=(1, 2)).tolist() for s in range(1, len(p["row"]) + 1)}
    assert [s for s, row in outputs.items() if row == [1, p["second"]]] == [p["answer"]]
    assert [outputs[s][1] for s in p["wrong"]] == p["other"]


ASK = {
    "en": "Both rows of a map are $[{{ row | join(', ') }}]$. Max pooling with full $2 × 2$ windows gives $[1, {{ second }}]$. Which stride was used?",
    "vi": "Hai hàng của bản đồ đều là $[{{ row | join(', ') }}]$. Max pooling $2 × 2$ chỉ lấy cửa sổ nằm trọn bên trong và cho kết quả $[1, {{ second }}]$. Bước trượt bằng bao nhiêu?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ wrong[%d] }}" % i, {
        "en": "With that stride, the second window returns {{ other[%d] }}." % i,
        "vi": "Với bước trượt đó, cửa sổ thứ hai cho giá trị {{ other[%d] }}." % i,
    })
    for i in range(2)
]
WHY = {
    "en": "The second window starts {{ answer }} columns to the right of the first. Its two columns have values {{ row[answer] }} and {{ row[answer + 1] }}, so it returns {{ second }}.",
    "vi": "Cửa sổ thứ hai bắt đầu cách cửa sổ đầu {{ answer }} cột về bên phải. Hai cột của nó có giá trị {{ row[answer] }} và {{ row[answer + 1] }}, nên kết quả là {{ second }}.",
}


HINTS = [
    {"en": "What sets the second window's start?", "vi": "Vị trí bắt đầu của cửa sổ thứ hai do đâu?"},
]
