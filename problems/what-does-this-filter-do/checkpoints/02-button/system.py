"""The hidden filter of game g behind `act`, as the button in the app: rounded, cut to 0..255, three calls per filter."""
import numpy as np

CALLS, SIDE, WHITE = 3, 32, 255


def filtered(picture, weights):
    """The sum of the nine products at every pixel, not flipped, with 0 outside: conv2d-same's definition."""
    (h, w), padded = picture.shape, np.pad(picture, 1)
    return sum(weights[i, j] * padded[i : i + h, j : j + w] for i in range(3) for j in range(3))


def cut(sums):
    """What a screen can show. The sums are freed of float noise first, so that a half rounds alike on every machine."""
    return np.clip(np.rint(np.round(sums, 6)), 0, WHITE).astype(int)


def checked(action):
    """The picture as an array of floats, or a ValueError that says which rule it breaks."""
    try:
        picture = np.asarray(action, dtype=float)
    except (TypeError, ValueError):
        raise ValueError("act takes a picture: a 2D array of numbers, with rows of equal length") from None
    if picture.ndim != 2 or picture.size == 0:
        raise ValueError(f"act takes a picture: a 2D array with at least one pixel, not an array of shape {picture.shape}")
    if max(picture.shape) > SIDE:
        raise ValueError(f"the picture is {picture.shape[0]} pixels high and {picture.shape[1]} wide: at most {SIDE} are allowed each way")
    outside = np.argwhere(~((picture >= 0) & (picture <= WHITE)))  # NaN is outside too
    if len(outside):
        y, x = outside[0].tolist()
        raise ValueError(f"picture[{y}, {x}] is {float(picture[y, x])}: every pixel must be from 0 to {WHITE}")
    return picture


class System:
    def __init__(self, args):
        self.weights = args["_weights"]
        self.games = len(self.weights)
        self.calls = [0] * self.games

    def act(self, g, action):
        if self.calls[g] == CALLS:
            raise ValueError("act was called a fourth time for the same filter: the button takes three pictures")
        picture = checked(action)
        self.calls[g] += 1
        return cut(filtered(picture, self.weights[g]))
