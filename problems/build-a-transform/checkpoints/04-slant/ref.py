def answer(p):
    """Along x, a point slides by k times its y. The end of the stroke has to slide by -tip_x to
    reach the y axis, so k tip_y = -tip_x. e_1 lies on the fixed axis and stays; e_2 has y = 1 and
    lands on (k, 1). Along y the two coordinates exchange their roles: k tip_x = -tip_y, e_2 stays
    and e_1 lands on (1, k). The two landing points are the columns of S, and Q follows them."""
    slant = p["slant"]
    tip, q = slant["tip"], slant["point"]
    if slant["axis"] == "x":
        k = -tip[0] / tip[1]
        e1, e2 = [1, 0], [k, 1]
    else:
        k = -tip[1] / tip[0]
        e1, e2 = [1, k], [0, 1]
    return {"S": [[e1[0], e2[0]],
                  [e1[1], e2[1]]],
            "q": [q[0] * e1[r] + q[1] * e2[r] for r in range(2)]}
