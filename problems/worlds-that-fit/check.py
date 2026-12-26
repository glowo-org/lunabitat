import numpy as np

TOL = 0.02     # the statement's; 100,000 played rounds have a standard error of at most 0.005 on these tests
SAME = 0.005   # this near to the value of a known mistake, the message names the mistake

WORD = {0: "false", 1: "true"}


def _name(args, i):
    name = str(args["_names"][i])
    return f"thing {i} ({name})" if name else f"thing {i}"


def _question(args):
    """What was seen and what was asked, in words."""
    seen = [f"{_name(args, i)} is {WORD[int(s)]}" for i, s in enumerate(args["seen"]) if s >= 0]
    asked = f"how likely it is that {_name(args, int(args['ask']))} is true"
    return f"You saw that {' and '.join(seen)}, and were asked {asked}." if seen else f"You saw nothing, and were asked {asked}."


def _reason(e, g, args):
    """What the wrong value `g` is, when it is the value of a known mistake."""
    near = lambda v: abs(g - float(v)) < SAME
    looked = bool((np.asarray(args["seen"]) >= 0).any())
    before = float(args["_before"][int(args["ask"])])
    if looked and near(before) and near(args["_set"]):
        return "That is the chance of this thing before you saw anything. It also comes out when you only set the things you saw to their values: then they say nothing about their causes."
    if looked and near(before):
        return "That is the chance of this thing before you saw anything: what you saw has changed nothing in your answer."
    if looked and near(args["_set"]):
        return "That comes out when the things you saw are set to their values: then they say nothing about their causes."
    if looked and near(e * args["_fits"]):
        return "That is the chance of both together: you see what you saw, and this thing is true. But you have already seen it, so only the cases that fit are left. They are the whole now."
    if looked and before > 0 and near(e * args["_fits"] / before):
        return "That is the other way round: how likely what you saw is, if this thing is true."
    if near(1 - e):
        return "That is the chance that this thing is false."
    if abs(g - e) < 3 * TOL:
        return "That is close. If your answer is an estimate, it is too rough. If it should be exact, something is still wrong."
    return ""


def check(expected, got, args):
    if got.size != 1:
        return False, f"return one number, the chance that thing {int(args['ask'])} is true; got an array of shape {got.shape}"
    if got.dtype.kind not in "biuf":
        return False, f"return one real number; got the type {got.dtype}"
    e, g = float(expected), float(got.reshape(()))
    if not np.isfinite(g):
        return False, (f"your answer is {g}: was something divided by 0? What was seen always has a chance of at least 1/10, "
                       f"so there is always something that fits it. {_question(args)}")
    if abs(g - e) <= TOL:
        return True, ""
    if not 0 <= g <= 1:
        return False, f"your answer is {g:.4g}, but a chance lies between 0 and 1. {_question(args)}"
    return False, " ".join(filter(None, [
        f"your answer is {g:.4f}, and the exact value is {e:.4f}: {abs(g - e):.4f} apart, where {TOL} is allowed.",
        _question(args), _reason(e, g, args)]))
