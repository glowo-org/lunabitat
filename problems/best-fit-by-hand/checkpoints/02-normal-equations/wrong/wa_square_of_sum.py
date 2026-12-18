# Sums taken before the products: (sum of x)^2 where the sum of the x^2 belongs, and
# (sum of x)(sum of y) where the sum of the x y belongs. The other entries are right.
def answer(p):
    xs, ys = p["xs"], p["ys"]
    sx, sy = sum(xs), sum(ys)
    return {"N": [[sx * sx, sx], [sx, len(xs)]], "r": [sx * sy, sy]}
