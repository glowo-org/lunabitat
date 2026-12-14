def answer(p):
    """D^T has the columns of D as its rows, so entry (i, j) of D^T D is column i of D dotted
    with column j of D: two columns, hence 2 rows and 2 columns."""
    D = p["D"]
    columns = [list(c) for c in zip(*D)]
    return {"G": [[sum(a * b for a, b in zip(ci, cj)) for cj in columns] for ci in columns]}
