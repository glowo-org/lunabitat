# The column of ones dotted with itself written as 1 ("1 times 1"), not as the number of points.
# The rest is right.
def answer(p):
    xs, ys = p["xs"], p["ys"]
    return {"N": [[sum(x * x for x in xs), sum(xs)], [sum(xs), 1]],
            "r": [sum(x * y for x, y in zip(xs, ys)), sum(ys)]}
