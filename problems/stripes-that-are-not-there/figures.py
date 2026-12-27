"""The figures of stripes-that-are-not-there (D-020). The problem has no variants: every function gets p = None.

The subject is brightness, so the pixels are the data, and every one of them is computed: the photo is drawn here,
and the small pictures are made from it as the program of the page does it, or as the page after repairs it
(selfcheck.py compares them). A pixel of a photo is 2 or 3 pixels of the page, one of a small picture four times
as wide, so that nothing is resampled on the way to the screen. Orange marks the pixels that the program keeps.
"""
import numpy as np
from draw import canvas, row

LUMA = np.array([0.299, 0.587, 0.114])
HIGH, WIDE = 160, 176  # the photo of the shirt

# must_be: two pieces of cloth, in gray levels; the dark share is half, so the striped one must come out halfway
TABLE, DARK, LIGHT, PLAIN = 176, 40, 212, 80

# picked: one row of a photo, 32 pixels with nine pairs of stripes
ROW, PAIRS = 32, 9

WORDS = {
    "en": {"photo": "the photo", "small": "the training picture", "given": "from the program as it is", "must": "how they must come out",
           "large": "two pieces of cloth", "repaired": "from the repaired program",
           "row": "photo", "kept": "one of four", "mean": "mean of four"},
    "vi": {"photo": "ảnh chụp", "small": "ảnh huấn luyện", "given": "từ chương trình khi chưa sửa", "must": "cần hiện ra thế này",
           "large": "hai mảnh vải", "repaired": "từ chương trình đã sửa",
           "row": "ảnh chụp", "kept": "bốn giữ một", "mean": "trung bình bốn"},
}


def small_given(gray):
    """What the program of the page makes of a gray picture."""
    return gray[::4, ::4]


def small_repaired(gray):
    """What the repaired program makes of it."""
    h, w = gray.shape
    return gray.reshape(h // 4, 4, w // 4, 4).mean(axis=(1, 3))


def shirt_photo():
    """A person in a shirt with thin stripes, from the chin to the belt, as an RGB photo (uint8)."""
    y, x = np.mgrid[:HIGH, :WIDE].astype(float)
    x -= (WIDE - 1) / 2
    photo = np.empty((HIGH, WIDE, 3))
    photo[:] = (np.array([176, 182, 178]) - 18 * (y / HIGH)[..., None])
    side = np.abs(x)
    skin = np.array([205, 160, 132])

    def paint(where, colour):
        photo[where] = np.broadcast_to(colour, photo.shape)[where]

    def cloth(across, along, light):
        """Navy stripes on white, along the direction given, with soft folds."""
        wave = 0.274 * across + 0.45 * np.sin(along / 21) + 0.2 * np.sin(across / 12 + along / 40)
        shade = (light + 0.05 * np.sin(across / 9 + along / 30))[..., None]
        dark = np.clip(0.5 + 1.1 * np.sin(2 * np.pi * wave), 0, 1)[..., None]
        return (dark * np.array([42, 56, 104]) + (1 - dark) * np.array([240, 240, 236])) * shade

    paint((side < 15) & (y < 34), skin * 0.86)  # the neck
    paint((x / 25) ** 2 + ((y + 9) / 27) ** 2 < 1, skin)  # the chin
    shoulder = 27 + 0.0052 * side**2 + 0.12 * side
    sleeve = (side > 44 + 0.02 * y) & (side < 70 + 0.09 * (y - 40)) & (y > shoulder) & (y < 112 - 0.25 * (side - 44))
    lean = 0.17  # the sleeves hang a little outwards
    paint(sleeve, cloth(np.sign(x) * (side - 57) - lean * np.sign(x) * (y - 40), y + lean * side, 0.86 + 0 * y))
    paint((side > 50) & (side < 71) & (y >= 112 - 0.25 * (side - 44)) & (side < 70 + 0.05 * (y - 40)), skin * 0.95)  # the arms
    body = (side < 45 - 4 * np.sin(np.pi * np.clip((y - 60) / 90, 0, 1))) & (y > shoulder) & (y < 150)
    paint(body, cloth(x, y, 0.98 - 0.0016 * side))
    paint(body & (side + 0.9 * (y - 27) < 17), skin * 0.86)  # the open collar
    paint((side < 41) & (y >= 150), np.array([52, 48, 46]))  # the belt
    return np.clip(np.rint(photo), 0, 255).astype(np.uint8)


def shirt_gray():
    """The square that the program cuts out of the photo, in gray."""
    left = (WIDE - HIGH) // 2
    return shirt_photo()[:, left : left + HIGH] @ LUMA


def cloths():
    """A striped cloth and a plain one on a table, in gray, and which pixels are the striped one's."""
    y, x = np.mgrid[:56, :76]
    striped = (y >= 8) & (y < 48) & (x >= 8) & (x < 44)
    plain = (y >= 16) & (y < 40) & (x >= 52) & (x < 68)
    dark = (0.27 * x + 0.03 * y + 0.1) % 1 < 0.5
    return np.where(striped, np.where(dark, DARK, LIGHT), np.where(plain, PLAIN, TABLE)).astype(float), striped


def _panel(picture, cell):
    """A picture with pixels of `cell` page pixels: gray levels from 0 to 255, or RGB."""
    h, w = picture.shape[0] * cell, picture.shape[1] * cell
    f = canvas(w + 2, h + 2)
    f.picture(np.clip(np.rint(picture), 0, 255).astype(np.uint8), (1, 1), (w + 1, h + 1))
    f.polygon([(1, 1), (w + 1, 1), (w + 1, h + 1), (1, h + 1)], "gray", opacity=0, width=1)
    return f


def shirt(p, lang="en"):
    """The photo, and the training picture that the program makes of it."""
    words = WORDS[lang]
    return row(_panel(shirt_photo(), 2), _panel(small_given(shirt_gray()), 8), gap=24, captions=[words["photo"], words["small"]])


def must_be(p, lang="en"):
    """Two pieces of cloth, what the program makes of them, and how they must come out."""
    words, (gray, striped) = WORDS[lang], cloths()
    must = np.where(striped, (DARK + LIGHT) / 2, gray)
    return row(_panel(gray, 3), _panel(small_given(gray), 12), _panel(small_given(must), 12), gap=16,
               captions=[words["large"], words["given"], words["must"]])


def one_row():
    """The gray levels of the row in `picked`."""
    return np.where((np.arange(ROW) * PAIRS / ROW + 0.01) % 1 < 0.5, DARK, LIGHT).astype(float)


def picked(p, lang="en"):
    """A row of a photo, the pixels that the program keeps, and the means of four."""
    words, cell, left, gray = WORDS[lang], 18, 96, one_row()
    f = canvas(left + ROW * cell + 4, 150)
    lines = [(words["row"], gray, 1, 10), (words["kept"], gray[::4], 4, 62), (words["mean"], gray.reshape(-1, 4).mean(axis=1), 4, 114)]
    for name, values, wide, top in lines:
        f.note((left - 10, top + 13), name, anchor="end", color="ink")
        f.picture(np.rint(values)[None].astype(np.uint8), (left, top), (left + ROW * cell, top + 26))
        for k in range(len(values) + 1):
            f.segment((left + k * wide * cell, top), (left + k * wide * cell, top + 26), "gray", 1)
        for y in (top, top + 26):
            f.segment((left, y), (left + ROW * cell, y), "gray", 1)
    for k in range(0, ROW, 4):
        f.window((left + k * cell, 10), (left + (k + 1) * cell, 36), "orange", 3)
        f.arrow((left + (k + 0.5) * cell, 39), (left + (k + 0.5) * cell, 59), "orange", width=1.6)
    return f


def both(p, lang="en"):
    """The training picture of the shirt before the repair and after it."""
    words, gray = WORDS[lang], shirt_gray()
    return row(_panel(small_given(gray), 8), _panel(small_repaired(gray), 8), gap=24, captions=[words["given"], words["repaired"]])
