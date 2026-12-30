"""Find the off-diagonal confusion count that gets the largest update."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    i, j, k = rng.permutation(3).tolist()
    added = int(rng.integers(2, 4))
    pairs = [(i, j)] * added + [(j, i), (i, i), (k, j)]
    order = rng.permutation(len(pairs))
    truth, pred = zip(*(pairs[t] for t in order))
    return {"truth": truth, "pred": pred, "i": i, "j": j, "added": added,
            "wrong_count": pairs.count((j, i))}


def check(p):
    import numpy as np

    encoded = 3 * np.array(p["truth"]) + np.array(p["pred"])
    m = np.bincount(encoded, minlength=9).reshape(3, 3)
    np.fill_diagonal(m, 0)
    best = np.argwhere(m == m.max()).tolist()
    assert best == [[p["i"], p["j"]]]
    assert m[p["i"], p["j"]] == p["added"]
    assert m[p["j"], p["i"]] == p["wrong_count"]


ASK = {
    "en": "Add these pixels to a confusion matrix, with true classes on rows. True labels: `{{ truth | join(', ') }}`. Predicted labels in the same order: `{{ pred | join(', ') }}`. Which off-diagonal entry increases most, and by how much?",
    "vi": "Thêm các điểm ảnh sau vào ma trận nhầm lẫn, với nhãn thật theo hàng. Nhãn thật: `{{ truth | join(', ') }}`. Nhãn dự đoán theo cùng thứ tự: `{{ pred | join(', ') }}`. Ô nào ngoài đường chéo tăng nhiều nhất, và tăng bao nhiêu?",
}
RIGHT = "$M[{{ i }},{{ j }}]$: +{{ added }}"
WRONG = [
    ("$M[{{ j }},{{ i }}]$: +{{ added }}", {"en": "This swaps true and predicted labels. The repeated mistake has true class {{ i }}.", "vi": "Cách này đổi chỗ nhãn thật và nhãn dự đoán. Lỗi lặp lại có nhãn thật là {{ i }}."}),
    ("$M[{{ i }},{{ j }}]$: +1", {"en": "Every pixel contributes, even when several pixels make the same mistake.", "vi": "Mỗi điểm ảnh đều được tính, kể cả khi nhiều điểm ảnh cùng bị nhầm theo một cách."}),
    ("$M[{{ j }},{{ i }}]$: +1", {"en": "This cell does increase by 1, but the reverse mistake occurs more often.", "vi": "Ô này đúng là tăng 1, nhưng lỗi theo chiều ngược lại xảy ra nhiều hơn."}),
]
WHY = {
    "en": "{{ added }} pixels of true class {{ i }} were predicted as {{ j }}. They all add to row {{ i }}, column {{ j }}.",
    "vi": "Có {{ added }} điểm ảnh mang nhãn thật {{ i }} được dự đoán thành {{ j }}. Tất cả cùng được cộng vào hàng {{ i }}, cột {{ j }}.",
}


HINTS = [
    {"en": "The same ordered pair of labels.", "vi": "Cùng một cặp nhãn, theo đúng thứ tự."},
]
