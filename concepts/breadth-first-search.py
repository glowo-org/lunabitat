"""breadth-first-search: visit all that can be reached from a start, level by level, with a queue."""
from collections import deque

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Breadth-first search", "vi": "Tìm kiếm theo chiều rộng (breadth-first search)"}
ALSO = ["BFS", "breadth-first traversal", "level-order traversal", "wavefront"]

TEXT = {
    "en": r"""**Breadth-first search (BFS)** visits everything that can be reached from a start, level by level: first its neighbours, then their new neighbours, and so on.

It works on any graph. In a grid, the nodes are the cells, with 4 (or 8) neighbours each.

![The level of each cell, with 4 neighbours. Dark cells are walls; the white cell cannot be reached.](figure:levels)

It uses a **queue** (first in, first out):

1. Mark the start and put it in the queue.
2. Take out the front node. Mark each unmarked neighbour and put it at the back.
3. Repeat step 2 until the queue is empty.

A node's level is the smallest number of steps from the start.

**Cost.** Each node enters once, and each edge is looked at once or twice: the time grows with nodes plus edges (in a grid, the cells).

**The trap.** Mark a node when it **enters** the queue, not when it leaves. Otherwise several neighbours add it, and the queue fills with repeats.""",
    "vi": r"""**Tìm kiếm theo chiều rộng (breadth-first search, BFS)** đi qua mọi thứ đến được từ một điểm xuất phát, theo từng mức: trước hết là các đỉnh kề với nó, rồi đến những đỉnh mới kề với các đỉnh đó, cứ thế tiếp tục.

Cách này dùng được cho mọi đồ thị. Trên lưới, mỗi ô là một đỉnh, có 4 (hoặc 8) ô kề.

![Mức của mỗi ô, khi mỗi ô có 4 ô kề. Ô tối là tường; ô trắng thì không đến được.](figure:levels)

BFS dùng một **hàng đợi (queue)**, vào trước thì ra trước:

1. Đánh dấu điểm xuất phát rồi cho nó vào hàng đợi.
2. Lấy đỉnh ở đầu hàng ra. Đánh dấu từng đỉnh kề chưa được đánh dấu và cho nó vào cuối hàng.
3. Lặp lại bước 2 cho đến khi hàng đợi rỗng.

Mức của một đỉnh là số bước ít nhất để đi từ điểm xuất phát đến nó.

**Chi phí.** Mỗi đỉnh vào hàng đợi một lần, mỗi cạnh được xét một hoặc hai lần: thời gian tỉ lệ với tổng số đỉnh và số cạnh (trên lưới là số ô).

**Chỗ dễ sai.** Hãy đánh dấu một đỉnh khi nó **vào** hàng đợi, đừng đợi đến lúc nó ra. Nếu không, nhiều đỉnh kề sẽ cùng thêm nó vào, và hàng đợi đầy những đỉnh lặp lại.""",
}

GRID = ["..#....",
        ".##.##.",
        "....#..",
        ".##..##",
        "...#.#."]
START = (2, 0)


def levels():
    """The level of every cell that can be reached, by the search itself."""
    out, queue = {START: 0}, deque([START])
    while queue:
        i, j = queue.popleft()
        for q in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= q[0] < len(GRID) and 0 <= q[1] < len(GRID[0]) and GRID[q[0]][q[1]] == "." and q not in out:
                out[q] = out[i, j] + 1
                queue.append(q)
    return out


def figures(p, lang):
    """The grid with the level of each cell, darker with each level."""
    level, cell = levels(), 36
    f = canvas(len(GRID[0]) * cell + 4, len(GRID) * cell + 4)
    for i, line in enumerate(GRID):
        for j, c in enumerate(line):
            x, y = 2 + j * cell, 2 + i * cell
            corners = [(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)]
            if c == "#":
                f.polygon(corners, "#4b5563", opacity=1, stroke=False)
            elif (i, j) in level:
                f.polygon(corners, "blue", opacity=0.05 + 0.04 * level[i, j], stroke=False)
                f.label((x + cell / 2, y + cell / 2), str(level[i, j]))
            f.polygon(corners, "light", opacity=0, width=1)
    x, y = 2 + START[1] * cell, 2 + START[0] * cell
    f.polygon([(x + 2, y + 2), (x + cell - 2, y + 2), (x + cell - 2, y + cell - 2), (x + 2, y + cell - 2)], "blue", opacity=0, width=2)
    return {"levels": f}
