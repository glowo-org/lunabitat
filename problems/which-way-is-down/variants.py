"""Variants of which-way-is-down (F-011).

Two losses of a model with two weights per variant, both bowls, w1 to the right and w2 towards the top of the page.

The map, for steps 1 and 2: L(w) = (flat u^2 + steep v^2) / 2, where u and v are the distances of w from the lowest
point `centre` along two axes that are turned by `tilt` degrees. The learner sees only the level lines, one for every
`gap` that the loss climbs. (`flat`, `steep` and `tilt` stand on no page.)
1. `places`: four points, each on a level line. The learner turns an arrow at each to the steepest way down.
2. `starts`: three points A, B, C, and the learning rate `rate`. The learner places where one step of gradient descent
   lands. Every start is chosen so that the two lines around it, measured straight across through the start, are a round
   distance apart (`across`), and that the start is the middle of this stretch. On a bowl the slope at the middle is then
   exactly gap / across, so a careful reading has no error of its own, and slope and step are short decimals.

The valley, for step 3: L(w) = k[0] w1^2 + k[1] w2^2, given as a formula, with a `start` and a rate of its own. One step
keeps a share of the flat weight (0.7 to 0.9) and turns the sign of the steep one (-0.4 to -0.8). `larger` is the rate
that the page after shows: from the same start the loss climbs at every one of four steps.

What varies, besides the numbers. By the index: which way the map leans and how much (25 to 40 degrees), the gap and the
rate, a group of places for the lowest point, whether the valley runs along w1 or w2, and the quarter of the plane in
which the run of step 3 starts.

A map is drawn again until no wrong or lazy way passes; every rule stands below with the name of what it is there for. A
wrong place has to be further off than the form allows on more than one point where that is possible. For some indices few
draws pass, and a page should not wait for them: DRAWS holds the number of the first good draw of each index (zeros give
the same variants, only later). This file reads neither ref.py nor wrong/: the variants stay the same when one is edited
or added.
"""
import math
from fractions import Fraction as F
from itertools import combinations, product

import numpy as np

COUNT = 30
SEED = 20261228
WIDE, HIGH = 6.5, 4.0       # the map runs from -WIDE to WIDE and from -HIGH to HIGH
TURN, NEAR = 15, 0.5        # what the form allows: degrees in step 1, units of the map in step 2
SLIP = 28                   # from here on, "steepest" and "towards the lowest point" are different directions
RATES = ((3, F(1, 2)), (6, F(3, 10)), (15, F(1, 10)), (9, F(1, 5)), (6, F(1, 4)), (18, F(1, 10)), (30, F(1, 20)), (36, F(1, 20)))
#         gap times rate is 1.5 or 1.8, not near 1: else a step of 1 / across, with both forgotten, would pass
ACROSS = (F(3, 5), F(3, 4), F(4, 5), F(9, 10), F(1), F(6, 5), F(5, 4), F(3, 2), F(9, 5), F(2))
SCALE = 42                  # pixels in one unit of the map
ARROW, NAME = 52 / SCALE, 71 / SCALE   # how far from its point the tip of an arrow of step 1 is, and its name
TILTS = (25, 30, 35, 40)
DRAWS = (249, 99, 1034, 167, 322, 356, 1186, 754, 144, 0, 26, 70, 819, 3328, 140, 9, 26, 360, 166, 1576, 627, 44, 202, 63, 4184, 3038, 476, 112, 665, 20)


def _short(v, digits) -> bool:
    return (F(v) * 10**digits).denominator == 1


def _apart(a, b) -> float:
    """The angle between two directions in degrees."""
    return abs((a - b + 180) % 360 - 180)


def _angle(v) -> float:
    return math.degrees(math.atan2(v[1], v[0]))


def _inside(p, edge) -> bool:
    return abs(p[0]) <= WIDE - edge and abs(p[1]) <= HIGH - edge


class _Map:
    def __init__(self, centre, tilt, flat, steep):
        t = math.radians(tilt)
        self.c, self.tilt, self.flat, self.steep = centre, tilt, flat, steep
        self.long, self.short = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))  # the two axes of the bowl

    def _along(self, p):
        x, y = p[0] - self.c[0], p[1] - self.c[1]
        return [x * e[0] + y * e[1] for e in (self.long, self.short)]

    def loss(self, p):
        u, v = self._along(p)
        return (self.flat * u * u + self.steep * v * v) / 2

    def down(self, p):
        """The steepest way down, of length 1."""
        u, v = self._along(p)
        g = [self.flat * u * a + self.steep * v * b for a, b in zip(self.long, self.short)]
        return (-g[0] / math.hypot(*g), -g[1] / math.hypot(*g))

    def at(self, u, v):
        return tuple(c + u * a + v * b for c, a, b in zip(self.c, self.long, self.short))

    def floor(self, p, way):
        """Where the straight way from p meets the long axis of the bowl."""
        t = -self._along(p)[1] / (way[0] * self.short[0] + way[1] * self.short[1])
        return (p[0] + t * way[0], p[1] + t * way[1])


# ---- step 1: four places on level lines

def _places(rng, m, gap, starts, lands):
    """Four points on lines, or None. They keep away from the three starts of step 2 and from its answers."""
    every = []
    for k, turn in product(range(1, 9), range(0, 360, 4)):
        way = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
        r = math.sqrt(k * gap / m.loss((m.c[0] + way[0], m.c[1] + way[1])))
        p = (m.c[0] + r * way[0], m.c[1] + r * way[1])
        if r < 1.5 or not _inside(p, 1.4) or any(math.dist(p, q) < 1 for q in starts) or any(math.dist(p, q) < 0.6 for q in lands):
            continue
        way = m.down(p)
        down, tip = _angle(way), (p[0] + ARROW * way[0], p[1] + ARROW * way[1])
        if _apart(down, 0) > 25 and all(math.dist(tip, q) > 0.6 for q in lands):  # all arrows wait at 0 degrees
            every.append((p, down, _apart(down, turn + 180), k))
    for _ in range(100):
        pick = []
        for i in rng.permutation(len(every)):
            if all(math.dist(every[i][0], q[0]) >= 2 for q in pick):
                pick.append(every[i])
                if len(pick) == 4:
                    break
        if len(pick) == 4 and _turns_apart(m, *list(zip(*pick))[1:]) and _clear(*list(zip(*pick))[:2]) and all(_reads_well(m, gap, p, down, k) for p, down, _, k in pick):
            return [[round(x, 4) for x in q[0]] for q in pick]
    return None


def _reads_well(m, gap, p, down, k) -> bool:
    """Whether somebody who looks for the shortest way to the next smaller line, and not for the right angle at the point,
    is off by 9 degrees at most: where the lines bend, the two differ."""
    if k == 1:
        return True
    u, v = math.sqrt(2 * (k - 1) * gap / m.flat), math.sqrt(2 * (k - 1) * gap / m.steep)
    line = (m.at(u * math.cos(t * math.pi / 180), v * math.sin(t * math.pi / 180)) for t in range(360))
    q = min(line, key=lambda q: math.dist(p, q))
    return _apart(_angle((q[0] - p[0], q[1] - p[1])), down) <= 9


def _clear(places, down) -> bool:
    """Whether the arrows, once they are right, leave each other room: the tips, where the learner takes hold of them, and
    the names beyond them, which get a mark when they are judged."""
    at = lambda far: [(x + far * math.cos(math.radians(a)), y + far * math.sin(math.radians(a))) for (x, y), a in zip(places, down)]
    tips, names = at(ARROW), at(NAME)
    room = lambda a, b, pixels: math.dist(a, b) * SCALE >= pixels
    return (all(room(a, b, 35) for a, b in combinations(tips, 2)) and all(room(a, b, 26) for a, b in combinations(names, 2))
            and all(room(names[i], q[j], 22) for q in (tips, places) for i in range(4) for j in range(4) if i != j))


def _turns_apart(m, down, off, lines) -> bool:
    """Whether every wrong way of step 1 misses; `off` is how far "steepest" is from "towards the lowest point"."""
    off, turned, across = sorted(off), sorted(d % 360 for d in down), m.tilt + 90
    several = lambda guesses: sum(_apart(a, b) > TURN + 6 for a, b in zip(down, guesses)) >= 2
    return all((
        len(set(lines)) >= 2,                                                                  # not all four on one line
        off[1] >= SLIP and off[3] >= 40,                                                       # wa_towards_the_lowest_point, wa_half_way_between
        max(b - a for a, b in zip(turned, turned[1:] + [turned[0] + 360])) < 260,              # all alike, wa_down_the_page
        several([across if _apart(d, across) < 90 else across + 180 for d in down]),           # wa_across_the_valley
        several([90 * round(d / 90) for d in down]),                                           # wa_only_the_steeper_weight
        several([45 + 90 * math.floor((d % 360) / 90) for d in down]),                         # wa_both_weights_alike
    ))


# ---- step 2: three starts, each in the middle between two lines

def _middles(m, gap, rate):
    """Every place at which the two lines around it are one of the distances ACROSS apart, with the place in the middle."""
    a, b, out = m.flat, m.steep, []
    for across in ACROSS:
        slope = F(gap) / across
        if not (_short(slope, 1) and _short(slope * rate, 2)) or not F(4, 5) <= slope * rate <= F(5, 2):
            continue
        s, d = float(slope), float(across)
        # with X and Y the squares of the distances along the two axes, both conditions are linear:
        # the slope is s, and the loss lies half a gap above a line, less what the bend of the bowl adds at both ends
        bend = d * d / 8 / s / s
        m1, m2, m3, m4 = a / 2 + bend * a**3, b / 2 + bend * b**3, a * a, b * b
        for k in range(12):
            high = (k + 0.5) * gap
            X, Y = (high * m4 - s * s * m2) / (m1 * m4 - m2 * m3), (s * s * m1 - high * m3) / (m1 * m4 - m2 * m3)
            if X < 0 or Y < 0:
                continue
            for sx, sy in product((1, -1), (1, -1)):
                p = m.at(sx * math.sqrt(X), sy * math.sqrt(Y))
                way = m.down(p)
                ends = [(p[0] + t * d / 2 * way[0], p[1] + t * d / 2 * way[1]) for t in (-1, 1)]
                if _inside(p, 0.55) and all(_inside(q, 0.15) for q in ends):
                    out.append((p, across, slope * rate))
    return out


def _starts(rng, m, gap, rate):
    """Three of them with where their steps end, or None: the first good three in a random order."""
    every = []
    for p, across, step in _middles(m, gap, rate):
        way, s = m.down(p), float(step)
        land = (p[0] + s * way[0], p[1] + s * way[1])
        far = math.dist(p, m.c)
        low = ((m.c[0] - p[0]) / far, (m.c[1] - p[1]) / far)
        # clear of the edge, and of the name of the lowest point
        if _inside(land, 0.4) and min(far, math.dist(land, m.c)) > 0.9 and math.dist(p, land) > 0.75:
            every.append((p, float(across), s, way, land, far, low, _apart(_angle(way), _angle(low))))
    threes = list(combinations(range(len(every)), 3))
    for i in rng.permutation(len(threes)):
        pick = [every[k] for k in threes[int(i)]]
        P, D, step, way, land, far, low, off = zip(*pick)
        if len(set(D)) < 3 or max(step) < 2 * min(step) or sorted(off)[1] < SLIP:
            continue
        if far[step.index(min(step))] < far[step.index(max(step))] + 0.8:  # wa_longer_when_farther, and the page after says so
            continue
        if min(math.dist(P[a], P[b]) for a, b in ((0, 1), (0, 2), (1, 2))) < 2 or min(math.dist(a, b) for a, b in combinations(P + land, 2)) < 0.75:
            continue
        if _steps_apart(m, float(gap), float(rate), P, D, step, way, land, far, low):
            order = [int(k) for k in rng.permutation(3)]
            return [[pick[k][j] for k in order] for j in (0, 1, 4)]
    return None


def _steps_apart(m, gap, rate, P, D, step, way, land, far, low) -> bool:
    """Whether every wrong way of step 2 misses, by a tenth more than the form allows (the gap along the grid: by half of that)."""
    miss = lambda lands: sum(math.dist(a, b) > NEAR + 0.1 for a, b in zip(lands, land))
    go = lambda ways, lengths: [(p[0] + n * w[0], p[1] + n * w[1]) for p, n, w in zip(P, lengths, ways)]
    return all((
        max(step) - min(step) > 2 * (NEAR + 0.1),                  # wa_equal_steps, wa_the_rate_as_length: any one length
        miss(go(low, step)) >= 2,                                  # wa_towards_the_lowest_point
        miss([m.c] * 3) >= 2,                                      # wa_to_the_lowest_point
        miss([m.floor(p, w) for p, w in zip(P, way)]) >= 2,        # wa_to_the_valley_floor
        miss(go(way, [d / 2 for d in D])) >= 2,                    # wa_to_the_next_line
        miss(go(way, D)) >= 1,                                     # wa_as_long_as_the_gap
        miss(go(way, [rate * gap * d for d in D])) >= 1,           # wa_long_where_lines_are_far_apart
        miss(go(way, [gap / d for d in D])) >= 2,                  # wa_rate_forgotten
        miss(go(way, [rate / d for d in D])) >= 2,                 # wa_one_from_line_to_line
        miss(go(way, [1 / d for d in D])) >= 2,                    # wa_one_over_the_gap
        miss(go(way, [2 * rate * gap / d for d in D])) >= 2,       # wa_gap_from_the_start
        any(n * (1 - max(abs(x), abs(y))) > NEAR + 0.05 for n, (x, y) in zip(step, way)),   # wa_gap_along_the_grid: up and down, sideways, or the shorter
        all(miss(go(way, [t / 50 * f for f in far])) >= 1 for t in range(50)),   # wa_longer_when_farther, with any factor
        all(miss(go(low, [t / 50 * f for f in far])) >= 1 for t in range(51)),   # a part of the way to the lowest point
    ))


def _map(index, draw) -> dict | None:
    """The map of one draw, or None if it breaks a rule."""
    rng = np.random.default_rng([SEED, index, draw])
    gap, rate = RATES[index % len(RATES)]
    tilt = (1 if index % 2 == 0 else -1) * TILTS[(index // 2 + index // 8) % len(TILTS)]
    steep = float(rng.choice([0.5, 0.55, 0.6, 0.65, 0.7, 0.75])) / float(rate)  # below 1 / rate: no step crosses the valley yet
    flat = steep / float(rng.choice([4.5, 5, 5.5, 6, 6.5, 7]))
    # no two variants show the same lines: those that lean alike differ in index // 8, and so in the lowest point
    middles = [(x / 2, y / 2) for x in range(-3, 4) for y in (-2, -1, 0, 1, 2) if (x + y + 2) % 4 == index // 8]
    m = _Map(list(middles[int(rng.integers(len(middles)))]), tilt, flat, steep)
    found = _starts(rng, m, gap, rate)
    places = found and _places(rng, m, gap, found[0], found[2])
    if not places:
        return None
    starts, across, _ = found
    return {"centre": m.c, "tilt": tilt, "flat": round(flat, 6), "steep": round(steep, 6), "gap": gap, "rate": float(rate),
            "places": places, "starts": [[round(x, 4) for x in p] for p in starts], "across": across}


# ---- step 3: a valley with a formula

def _valleys():
    """The flat and the steep number of the formula, the rate, the start (flat, steep) and a larger rate."""
    out = []
    for rate, keep, turn in product((F(1, 20), F(1, 10), F(1, 5), F(1, 4)), (F(3, 5), F(7, 10), F(3, 4), F(4, 5), F(9, 10)),
                                    (F(-2, 5), F(-1, 2), F(-3, 5), F(-7, 10), F(-4, 5))):
        flat, steep = (1 - keep) / 2 / rate, (1 - turn) / 2 / rate
        if not (_short(flat, 1) and _short(steep, 1)) or steep < 5 * flat:
            continue
        for x, y in product((F(4), F(9, 2)), (F(2), F(5, 2), F(3))):
            if not _walk_apart(x, y, keep, turn, flat, steep, rate):
                continue
            low, high = math.ceil(105 / steep), math.floor(F(225, 2) / steep)  # in hundredths: a factor from -1.1 to -1.25
            larger = [r for r in (F(n, 100) for n in range(low, high + 1)) if _climbs(x, y, 1 - 2 * flat * r, 1 - 2 * steep * r, flat, steep)]
            if larger:
                out.append((flat, steep, rate, x, y, larger[0]))
    return out


def _climbs(x, y, keep, turn, flat, steep) -> bool:
    """Whether the loss climbs, to be seen, at every one of four steps, and the walk stays on the page."""
    if not F(-5, 4) <= turn <= F(-11, 10):
        return False
    loss = [flat * (x * keep**i) ** 2 + steep * (y * turn**i) ** 2 for i in range(5)]
    return all(b > a * F(26, 25) for a, b in zip(loss, loss[1:])) and abs(y * turn**4) <= F(27, 5)


def _walk_apart(x, y, keep, turn, flat, steep, rate) -> bool:
    """Whether the wrong ways of step 3 miss the first landing or a later one by enough (0.25 passes)."""
    much, at = 0.4, [(float(x * keep**i), float(y * turn**i)) for i in range(4)]
    x, y, keep, turn, flat, steep, rate = (float(v) for v in (x, y, keep, turn, flat, steep, rate))
    step = math.dist(at[0], at[1])
    first = [
        (x * keep, -y * turn),                                    # wa_no_change_of_side
        (x * keep, 0),                                            # wa_to_the_floor
        (x * keep, -y),                                           # wa_mirrored
        (x, y * turn),                                            # wa_only_across
        (x * (1 - step / math.hypot(x, y)), y * (1 - step / math.hypot(x, y))),  # wa_towards_the_lowest_point
        (x * (1 - flat * rate), y * (1 - steep * rate)),          # wa_power_without_its_two
        (x - 2 * rate * steep * y, y - 2 * rate * flat * x),      # wa_slopes_exchanged
        (x - rate * flat * x * x, y - rate * steep * y * y),      # wa_the_loss_as_slope
    ]
    second = (x + 2 * (at[1][0] - x), y + 2 * (at[1][1] - y))     # wa_slopes_of_the_start
    return (all(math.dist(at[1], w) > much for w in first) and math.dist(at[2], second) > much
            and min(math.dist(a, b) for a, b in zip(at, at[1:])) > 2 * much)


_DRAWN: list = []


def _valley(index):
    """The index picks from one shuffled list, so that no two variants share a formula with its rate."""
    if not _DRAWN:
        options, seen = _valleys(), set()
        for i in np.random.default_rng(SEED).permutation(len(options)):
            v = options[int(i)]
            if v[:3] not in seen:
                seen.add(v[:3])
                _DRAWN.append(v)
    flat, steep, rate, x, y, larger = (float(v) for v in _DRAWN[index])
    along = index // 2 % 2                                         # 0: the valley runs along w1, 1: along w2
    sx, sy = (1, -1, -1, 1)[index % 4], (1, 1, -1, -1)[index // 4 % 4]
    pair = lambda a, b: [b, a] if along else [a, b]
    return {"k": pair(flat, steep), "start": pair(sx * x, sy * y), "rate": rate, "larger": larger}


def make(rng, index) -> dict:
    """`rng` is not used: a map is known by its index and its draw."""
    draw = DRAWS[index]
    while not (found := _map(index, draw)):
        draw += 1
    return {**found, "valley": _valley(index)}
