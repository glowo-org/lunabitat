"""connected-components: the separate pieces of a mask, with 4 or 8 neighbours, and how they are labelled."""
from draw import canvas, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Connected components", "vi": "Thành phần liên thông (connected components)"}
ALSO = ["blobs", "labelling", "labeling", "flood fill", "union-find"]

TEXT = {
    "en": r"""The **connected components** of a mask are its separate pieces. Two foreground pixels are in the same piece if a path of neighbouring foreground pixels joins them.

**Neighbours** are either the 4 pixels up, down, left and right, or all 8 around. Parts that touch only at a corner are two pieces with 4, and one with 8.

![One mask, labelled in two ways.](figure:neighbours)

**Labelling** gives every foreground pixel the number of its piece. Two common ways:

- **Flood**: give a new label to an unlabelled foreground pixel, spread it from neighbour to neighbour, and repeat.
- **Union-find**: go over the pixels once and merge each one's group with those of its neighbours. Each group is a piece.

**Cost.** In practice, both take time proportional to the number of pixels.

Libraries give the number of pieces and the size of each. **The trap:** some count the background (label 0) as a piece, as `cv2.connectedComponents` does.""",
    "vi": r"""**Thành phần liên thông (connected components)** của một mặt nạ (mask) là các mảnh rời nhau của nó. Hai điểm ảnh tiền cảnh (foreground) thuộc cùng một mảnh nếu có một đường đi nối chúng qua các điểm ảnh tiền cảnh kề nhau.

**Điểm ảnh kề** là 4 điểm ảnh ở trên, dưới, trái, phải, hoặc là cả 8 điểm ảnh xung quanh. Hai phần chỉ chạm nhau ở góc là hai mảnh nếu dùng 4, và là một mảnh nếu dùng 8.

![Cùng một mặt nạ, gán nhãn theo hai cách.](figure:neighbours)

**Gán nhãn (labelling)** là cho mỗi điểm ảnh tiền cảnh số thứ tự của mảnh chứa nó. Có hai cách thường dùng:

- **Loang (flood fill)**: đặt một nhãn mới cho một điểm ảnh tiền cảnh chưa có nhãn, lan nhãn đó sang các điểm ảnh kề, rồi lặp lại.
- **Union-find**: duyệt các điểm ảnh một lần, gộp nhóm của mỗi điểm ảnh với nhóm của các điểm ảnh kề. Mỗi nhóm là một mảnh.

**Chi phí.** Trong thực tế, cả hai đều tốn thời gian tỉ lệ với số điểm ảnh.

Các thư viện cho biết số mảnh và kích thước từng mảnh. **Chỗ dễ sai:** có thư viện tính cả nền (nhãn 0) là một mảnh, như `cv2.connectedComponents`.""",
}

WORDS = {
    "en": ("4 neighbours: {n} pieces", "8 neighbours: {n} pieces"),
    "vi": ("4 điểm ảnh kề: {n} mảnh", "8 điểm ảnh kề: {n} mảnh"),
}

MASK = ["##..##",
        "##...#",
        "..##.#",
        "..##.#"]
INKS = ["blue", "orange", "green"]


def label(steps):
    """The number of its piece for every foreground cell, by flooding."""
    cells = [(i, j) for i, line in enumerate(MASK) for j, c in enumerate(line) if c == "#"]
    out, count = {}, 0
    for start in cells:
        if start in out:
            continue
        count += 1
        out[start], todo = count, [start]
        while todo:
            i, j = todo.pop()
            for a, b in steps:
                q = (i + a, j + b)
                if q in cells and q not in out:
                    out[q] = count
                    todo.append(q)
    return out, count


def figures(p, lang):
    """The same mask with the labels that 4 and 8 neighbours give."""
    cell, near = 26, [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
    drawings, captions = [], []
    for steps, caption in zip(([s for s in near if 0 in s], near), WORDS[lang]):
        labels, count = label(steps)
        f = canvas(len(MASK[0]) * cell + 4, len(MASK) * cell + 4)
        f.matrix([[labels.get((i, j), "") for j in range(len(MASK[0]))] for i in range(len(MASK))], at=(2, 2), cell=cell,
                 brackets=False, shade=0.35, fills={q: INKS[k - 1] for q, k in labels.items()})
        drawings.append(f)
        captions.append(caption.format(n=count))
    return {"neighbours": row(*drawings, gap=22, captions=captions)}
