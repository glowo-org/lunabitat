"""Count pixels with one particular true and predicted class."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    counts = rng.permutation([0, 1, 2, 3]).tolist()
    pairs = [(i, j) for i in range(2) for j in range(2) for _ in range(counts[2 * i + j])]
    shuffled = [pairs[k] for k in rng.permutation(len(pairs))]
    true = int(rng.integers(2))
    pred = 1 - true
    return {"truth": [i for i, _ in shuffled], "preds": [j for _, j in shuffled],
            "source": true, "pred": pred, "answer": counts[2 * true + pred],
            "reverse": counts[2 * pred + true]}


def check(p):
    import numpy as np

    table = np.zeros((2, 2), dtype=int)
    np.add.at(table, (p["truth"], p["preds"]), 1)
    i, j = p["source"], p["pred"]
    assert table[i, j] == p["answer"]
    assert table[j, i] == p["reverse"] != p["answer"]


ASK = {
    "en": "True labels: `[{{ truth | join(', ') }}]`. Predicted labels, in the same order: `[{{ preds | join(', ') }}]`. The confusion matrix $M$ counts these pairs, with true labels on rows and predicted ones on columns. What is $M[{{ source }},{{ pred }}]$?",
    "vi": "Nhãn thật: `[{{ truth | join(', ') }}]`. Nhãn dự đoán theo cùng thứ tự: `[{{ preds | join(', ') }}]`. Ma trận nhầm lẫn $M$ đếm các cặp này, hàng là nhãn thật, cột là nhãn dự đoán. $M[{{ source }},{{ pred }}]$ bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("reverse", {"en": "You counted true {{ pred }} predicted as {{ source }}, the reverse pair.",
                 "vi": "Bạn đếm nhãn thật {{ pred }} bị đoán thành {{ source }}, tức là cặp ngược lại."}),
]
WHY = {
    "en": "Match the lists position by position. The pair (true {{ source }}, predicted {{ pred }}) occurs {{ answer }} time{% if answer != 1 %}s{% endif %}.",
    "vi": "Ghép hai dãy theo từng vị trí. Cặp (nhãn thật {{ source }}, dự đoán {{ pred }}) xuất hiện {{ answer }} lần.",
}
HINTS = [
    {"en": "$M[{{ source }},{{ pred }}]$: which number is the true label?", "vi": "$M[{{ source }},{{ pred }}]$: số nào là nhãn thật?"},
    {"en": "One pixel: the same place in both lists.", "vi": "Mỗi điểm ảnh nằm ở cùng một vị trí trong hai dãy."},
]
