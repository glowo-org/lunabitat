import itertools


def solve(causes, chance, seen, ask):
    # takes what was seen of the causes of the asked thing (and of their causes), and drops every other sign: nothing
    # is learnt from an effect
    before, todo = set(), [ask]
    while todo:
        for c in causes[todo.pop()]:
            if c >= 0 and c not in before:
                before.add(int(c))
                todo.append(c)
    fits = asked = 0.0
    for world in itertools.product((0, 1), repeat=len(causes)):
        if any(seen[i] >= 0 and seen[i] != world[i] for i in before):
            continue
        p = 1.0
        for i, (a, b) in enumerate(causes):
            true = chance[i, world[a] if a >= 0 else 0, world[b] if b >= 0 else 0]
            p *= true if world[i] else 1 - true
        fits += p
        asked += p * world[ask]
    return asked / fits
