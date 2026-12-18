# S R: only the result of the motion is renamed, the point that goes in is still read in the old
# axes. (The translation S t is right.) Right for a pose from world to camera, where only the
# camera's side changes its axes; wrong here, where both sides do.
from fractions import Fraction

# the axes x, y, z of each convention, as (right, up, forward) of the camera
AXES = {
    "cv": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],    # OpenCV: x right, y down, z forward
    "gl": [[1, 0, 0], [0, 1, 0], [0, 0, -1]],    # OpenGL: x right, y up, z backward
    "ros": [[0, 0, 1], [-1, 0, 0], [0, 1, 0]],   # ROS: x forward, y left, z up
}


def times(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def parts(p):
    """S, R and t: S turns coordinates in the old axes into coordinates in the new ones. Its entry
    (i, j) is the new axis i dotted with the old axis j."""
    pose = p["pose"]
    new, old = AXES[pose["dst"]], AXES[pose["src"]]
    S = [[sum(a * b for a, b in zip(new[i], old[j])) for j in range(3)] for i in range(3)]
    R = [[Fraction(v, pose["den"]) for v in row] for row in pose["N"]]
    return S, R, pose["t"]


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)


def answer(p):
    S, R, t = parts(p)
    return {"R2": floats(times(S, R)), "t2": floats(apply(S, t))}
