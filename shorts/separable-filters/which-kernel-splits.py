"""Which 2D kernel can be run as two 1D passes."""
KIND = "choice"
SECONDS = 25
SEED = "separable-filter/which-kernel-splits"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

COLUMNS = [[1, 2, 1], [1, 1, 1], [-1, 0, 1], [1, 3, 1], [1, 2, 3], [2, 1, 0]]
ROWS = [[1, 2, 1], [1, 1, 1], [-1, 0, 1], [1, 0, 1], [0, 1, 2], [1, 3, 1]]
WHOLE = [
    [[0, 1, 0], [1, 4, 1], [0, 1, 0]],
    [[0, 1, 0], [1, -4, 1], [0, 1, 0]],
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
    [[1, 2, 1], [2, 3, 2], [1, 2, 1]],
    [[0, 1, 2], [-1, 0, 1], [-2, -1, 0]],
    [[1, 2, 1], [1, 1, 1], [1, 2, 1]],
    [[2, 1, 0], [1, 2, 1], [0, 1, 2]],
]


def make(rng):
    c, r = COLUMNS[int(rng.integers(len(COLUMNS)))], ROWS[int(rng.integers(len(ROWS)))]
    wrong = [WHOLE[int(k)] for k in rng.choice(len(WHOLE), 3, replace=False)]
    return {"K": [[a * b for b in r] for a in c], "c": c, "r": r, "wrong": wrong}


def check(p):
    import numpy as np

    assert [int(np.linalg.matrix_rank(np.array(K))) == 1 for K in [p["K"], *p["wrong"]]] == [True, False, False, False]
    for K in p["wrong"]:  # what the slip says of its first two rows
        assert np.linalg.matrix_rank(np.array(K[:2])) == 2


ASK = {
    "en": "Only one of these kernels can be replaced by two 1D passes, one along the rows and then one along the columns. Which one?",
    "vi": "Chỉ một trong các kernel này thay được bằng hai lượt 1D, một lượt theo hàng rồi một lượt theo cột. Đó là kernel nào?",
}
RIGHT = "${{ K | tex }}$"
WRONG = [
    ("${{ wrong[%d] | tex }}$" % k,
     {"en": "Its first two rows are $({{ wrong[%d][0] | join(', ') }})$ and $({{ wrong[%d][1] | join(', ') }})$. Neither is a multiple of the other." % (k, k),
      "vi": "Hai hàng đầu của nó là $({{ wrong[%d][0] | join(', ') }})$ và $({{ wrong[%d][1] | join(', ') }})$. Không hàng nào là bội của hàng kia." % (k, k)})
    for k in range(3)
]
WHY = {
    "en": "Two passes give a column of weights times a row of weights. So every row of the kernel is a multiple of one row, here $({{ r | join(', ') }})$ times ${{ c[0] }}$, ${{ c[1] }}$ and ${{ c[2] }}$.",
    "vi": "Hai lượt 1D cho ra một cột trọng số nhân với một hàng trọng số. Nên mọi hàng của kernel đều là bội của cùng một hàng, ở đây là $({{ r | join(', ') }})$ nhân với ${{ c[0] }}$, ${{ c[1] }}$ và ${{ c[2] }}$.",
}
HINTS = [
    {"en": "What does a column times a row look like?", "vi": "Một cột nhân một hàng trông thế nào?"},
    {"en": "How are its rows related to each other?", "vi": "Các hàng của nó liên hệ với nhau ra sao?"},
]
