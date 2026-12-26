def solve(causes, chance, seen, ask):
    # one overall chance for each thing, from the overall chances of its two causes multiplied, as if the causes were
    # independent; a seen thing has the chance 1 or 0
    overall = []
    for i, (a, b) in enumerate(causes):
        p = overall[a] if a >= 0 else 0.0
        q = overall[b] if b >= 0 else 0.0
        c = chance[i]
        true = (1 - p) * (1 - q) * c[0, 0] + (1 - p) * q * c[0, 1] + p * (1 - q) * c[1, 0] + p * q * c[1, 1]
        overall.append(float(seen[i]) if seen[i] >= 0 else true)
    return overall[ask]
