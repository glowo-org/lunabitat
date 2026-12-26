def answer(p):
    shares, table = p["photos"]["shares"], p["photos"]["table"]
    fox = [s * row[2] for s, row in zip(shares, table)]                    # labelled fox, by what the photo shows
    right = sum(s * row[k] for k, (s, row) in enumerate(zip(shares, table)))
    return {"labelled": sum(fox) / 10000, "trust": fox[2] / sum(fox), "mislabelled": (10000 - right) / 10000}
