"""For which kernels convolution and cross-correlation agree."""
KIND = "multi"
SECONDS = 30
SEED = "cross-correlation/same-either-way"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

SAME = [
    [[1, 2, 1], [2, 4, 2], [1, 2, 1]],
    [[0, 1, 0], [1, -4, 1], [0, 1, 0]],
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[0, 0, 0], [1, 1, 1], [0, 0, 0]],
    [[0, 0, 2], [0, 1, 0], [2, 0, 0]],
    [[1, 0, 2], [0, 3, 0], [2, 0, 1]],
]
OTHER = [
    [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]],
    [[-1, -2, -1], [0, 0, 0], [1, 2, 1]],
    [[0, 0, 0], [0, 0, 1], [0, 0, 0]],
    [[0, 1, 0], [1, 1, 0], [0, 0, 0]],
    [[1, 1, 1], [0, 1, 0], [0, 0, 0]],
    [[2, 0, 0], [0, 3, 0], [0, 0, 1]],
    [[0, 0, 0], [1, 2, 0], [0, 0, 0]],
]


def make(rng):
    same = [SAME[int(k)] for k in rng.choice(len(SAME), 2, replace=False)]
    other = [OTHER[int(k)] for k in rng.choice(len(OTHER), 2, replace=False)]
    swapped = []  # for each wrong kernel, two different weights that the flip puts in each other's place
    for K in other:
        i, j = next((i, j) for i in range(3) for j in range(3) if K[i][j] != K[2 - i][2 - j])
        swapped.append([K[i][j], K[2 - i][2 - j]])
    return {"same": same, "other": other, "swapped": swapped}


def check(p):
    import numpy as np

    image = np.random.default_rng(3).random((6, 6))
    slide = lambda K: np.array([[(image[y:y + 3, x:x + 3] * K).sum() for x in range(4)] for y in range(4)])  # noqa: E731
    agree = [np.allclose(slide(np.array(K)), slide(np.rot90(K, 2))) for K in p["same"] + p["other"]]
    assert agree == [True, True, False, False]


ASK = {
    "en": "Convolution flips the kernel top to bottom and left to right, then slides it. Cross-correlation slides it as it stands. For which kernels do both give the same result on every image? Tick all.",
    "vi": "Tích chập (convolution) lật kernel, cả trên xuống dưới lẫn trái sang phải, rồi mới trượt. Tương quan chéo (cross-correlation) để nguyên kernel mà trượt. Với kernel nào, hai phép cho cùng kết quả trên mọi ảnh? Chọn tất cả.",
}
RIGHT = ["${{ same[0] | tex }}$", "${{ same[1] | tex }}$"]
WRONG = [
    ("${{ other[%d] | tex }}$" % k,
     {"en": "In ${{ other[%d] | tex }}$, the flip swaps ${{ swapped[%d][0] }}$ and ${{ swapped[%d][1] }}$, two weights straight across the centre from each other." % (k, k, k),
      "vi": "Trong ${{ other[%d] | tex }}$, phép lật đổi chỗ ${{ swapped[%d][0] }}$ và ${{ swapped[%d][1] }}$, hai trọng số đối diện nhau qua tâm." % (k, k, k)})
    for k in range(2)
]
WHY = {
    "en": "The two flips together are half a turn: each weight changes places with the one straight across the centre. Both give the same when those pairs are equal.",
    "vi": "Hai lần lật gộp lại là quay nửa vòng: mỗi trọng số đổi chỗ với trọng số đối diện nó qua tâm. Hai phép cho cùng kết quả khi từng cặp như vậy bằng nhau.",
}
HINTS = [
    {"en": "When does flipping leave a kernel unchanged?", "vi": "Khi nào lật xong kernel vẫn y như cũ?"},
    {"en": "Where does each weight land after both flips?", "vi": "Sau cả hai lần lật, mỗi trọng số rơi vào đâu?"},
]
