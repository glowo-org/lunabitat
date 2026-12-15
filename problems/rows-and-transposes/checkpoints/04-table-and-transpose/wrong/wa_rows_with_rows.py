# The factors the other way round: D D^T, every row of D dotted with every row. Three samples
# give a matrix with three rows and three columns, where D^T D has two and two.
def answer(p):
    D = p["D"]
    return {"G": [[sum(a * b for a, b in zip(ri, rj)) for rj in D] for ri in D]}
