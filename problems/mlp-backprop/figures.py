"""The figure of mlp-backprop (D-020, D-022). The problem has no variants: the function gets p = None.

The numbers are worked out from the one point and the weights of the Example.
"""
import math

from draw import canvas

X, TRUE = [1.0, 2.0], 1
W1, B1 = [[0.5, -1.0, 0.2], [0.25, 0.5, -0.4]], [0.0, 0.5, 0.1]
W2, B2 = [[1.0, -1.0], [2.0, 1.0], [-3.0, 1.0]], [0.0, 0.0]


def _passes():
    """a, h, z and the loss; then the gradient of the loss with respect to z, h and a."""
    a = [sum(X[i] * W1[i][j] for i in range(2)) + B1[j] for j in range(3)]
    h = [max(v, 0.0) for v in a]
    z = [sum(h[j] * W2[j][k] for j in range(3)) + B2[k] for k in range(2)]
    total = sum(math.exp(v) for v in z)
    p = [math.exp(v) / total for v in z]
    dz = [p[k] - (k == TRUE) for k in range(2)]
    dh = [sum(dz[k] * W2[j][k] for k in range(2)) for j in range(3)]
    da = [dh[j] if a[j] > 0 else 0.0 for j in range(3)]
    return a, h, z, -math.log(p[TRUE]), dz, dh, da


def _number(v, digits=None):
    return (f"{v:g}" if digits is None else f"{v:.{digits}f}").replace("-", "−")


def network(p):
    """The network of the Example, left to right. In every box the value (black) and, under it, what comes
    back (orange); a hidden unit is one box, a on the left and h on the right. Under the two layers with
    parameters, the arrow down is the other gradient, the one with respect to the parameters."""
    a, h, z, loss, dz, dh, da = _passes()
    f = canvas(690, 312)
    top, bottom, tall = 28, 262, 48
    units = [66, 142, 218]  # the middle of each hidden unit
    pair = [104, 180]  # of the two inputs, and of the two scores
    inputs, hidden, scores, end = (8, 48), (186, 346), (474, 544), (612, 682)  # left and right edges

    def box(edges, y, color="gray", opacity=0.08):
        (x0, x1), up = edges, tall / 2
        f.polygon([(x0, y - up), (x1, y - up), (x1, y + up), (x0, y + up)], color, opacity=opacity, width=1)

    def pair_of(x, y, value, back, color="ink"):
        f.label((x, y - 10), value, color, upright=True)
        f.label((x, y + 11), back, "orange", upright=True)

    for (left, right), text in ((inputs, "x"), ((186, 266), "a"), ((266, 346), "h"), (scores, "z"), (end, "L")):
        f.label(((left + right) / 2, top - 12), text)
    for i, y in enumerate(pair):
        box(inputs, y)
        f.label((sum(inputs) / 2, y), _number(X[i]), upright=True)
    for j, y in enumerate(units):
        off = a[j] <= 0
        for i in range(2):
            f.segment((inputs[1], pair[i]), (hidden[0], y), "light" if off else "gray", width=1.2, dashed=off)
        for k in range(2):
            f.segment((hidden[1], y), (scores[0], pair[k]), "light" if off else "gray", width=1.2, dashed=off)
        box(hidden, y, opacity=0 if off else 0.08)
        f.segment((266, y - tall / 2), (266, y + tall / 2), "light", width=1)
        pair_of(226, y, _number(a[j]), _number(da[j], 4 if da[j] else 0))
        pair_of(306, y, _number(h[j]), _number(dh[j], 4))
    for k, y in enumerate(pair):
        box(scores, y)
        pair_of(sum(scores) / 2, y, _number(z[k]), _number(dz[k], 4))
        f.segment((scores[1], y), (end[0], sum(pair) / 2), "gray", width=1.2)
    box(end, sum(pair) / 2)
    f.label((sum(end) / 2, sum(pair) / 2), _number(loss, 4), upright=True)
    # the way back, under the network
    f.arrow((end[1], bottom), (hidden[0] - 69, bottom), "orange", width=1.8)
    for x, name in (((inputs[1] + hidden[0]) / 2, "1"), ((hidden[1] + scores[0]) / 2, "2")):
        f.arrow((x, bottom), (x, bottom + 26), "orange", width=1.8)
        f.label((x, bottom + 39), f"W_{name}, b_{name}", "orange")
    return f
