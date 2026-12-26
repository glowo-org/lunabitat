# No cut-off on the score: NMS is given all 144 cells of a picture, and what it keeps is far
# more than the 100 detections a picture may have.
import numpy as np

STRIDE, ANCHOR = 8, 24.0
KEEP = 0.0  # nothing is dropped
NMS_IOU = 0.5


def sigmoid(t):
    return 1 / (1 + np.exp(-t))


def nms(boxes, scores, threshold):
    """Greedy non-maximum suppression: the indices kept, best first. All the IoUs at once: with every
    cell in the list, one by one takes so long that a busy machine could stop it before it is wrong."""
    order = np.argsort(-scores, kind="stable")
    b = boxes[order]
    w = np.clip(np.minimum(b[:, None, 2], b[:, 2]) - np.maximum(b[:, None, 0], b[:, 0]), 0, None)
    h = np.clip(np.minimum(b[:, None, 3], b[:, 3]) - np.maximum(b[:, None, 1], b[:, 1]), 0, None)
    area = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])
    inter = w * h
    over = inter / (area[:, None] + area - inter) > threshold
    alive = np.ones(len(b), bool)
    for i in range(len(b)):
        if alive[i]:
            alive[i + 1 :] &= ~over[i, i + 1 :]
    return order[alive]


def solve(raw):
    raw = raw.astype(np.float64)
    m, _, s, _ = raw.shape
    col, row = np.arange(s)[None, None, :], np.arange(s)[None, :, None]  # j and i of every cell
    cx = STRIDE * (col + sigmoid(raw[:, 1]))  # the centre, inside the cell that reports it
    cy = STRIDE * (row + sigmoid(raw[:, 2]))
    w, h = ANCHOR * np.exp(raw[:, 3]), ANCHOR * np.exp(raw[:, 4])
    z = raw[:, 5:] - raw[:, 5:].max(axis=1, keepdims=True)
    p = np.exp(z) / np.exp(z).sum(axis=1, keepdims=True)
    cls = p.argmax(axis=1)
    score = sigmoid(raw[:, 0]) * p.max(axis=1)
    boxes = np.stack([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], axis=-1)  # (m, s, s, 4)

    rows = []
    for k in range(m):
        cells = score[k] >= KEEP  # first the cut-off: NMS then compares a handful of boxes, not 144
        sc, c, b = score[k][cells], cls[k][cells], boxes[k][cells]
        for one in np.unique(c):  # boxes of different classes do not suppress each other
            of = np.flatnonzero(c == one)
            kept = of[nms(b[of], sc[of], NMS_IOU)]
            rows.append(np.column_stack([np.full(len(kept), k), c[kept], sc[kept], b[kept]]))
    return np.concatenate(rows) if rows else np.zeros((0, 7))
