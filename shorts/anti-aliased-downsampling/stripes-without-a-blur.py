"""What the finest stripes become when an image is halved without a blur."""
KIND = "choice"
SECONDS = 20
SEED = "image-pyramid/stripes-without-a-blur"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 6


def make(rng):
    return {"pattern": str(rng.choice(["columns", "rows", "board"])), "white": bool(rng.integers(2))}


def check(p):
    import numpy as np

    y, x = np.mgrid[0:8, 0:8]
    on = {"columns": x, "rows": y, "board": x + y}[p["pattern"]] % 2 == 0
    image = np.where(on == p["white"], 1, 0)
    assert set(image.ravel()) == {0, 1} and (image[::2, ::2] == int(p["white"])).all()


ASK = {
    "en": "{% set a, b = ('white', 'black') if white else ('black', 'white') %}{% if pattern == 'board' %}An image is a chessboard with squares of one pixel, and pixel (0, 0) is {{ a }}.{% else %}{{ pattern | capitalize }} 0, 1, 2, 3, … of an image are {{ a }}, {{ b }}, {{ a }}, {{ b }}, ….{% endif %} You keep only rows and columns 0, 2, 4, …, **without** blurring first. What is the small image like?",
    "vi": "{% set a, b = ('trắng', 'đen') if white else ('đen', 'trắng') %}{% if pattern == 'board' %}Ảnh là một bàn cờ có mỗi ô đúng một điểm ảnh, và điểm ảnh (0, 0) màu {{ a }}.{% else %}Các {{ 'cột' if pattern == 'columns' else 'hàng' }} 0, 1, 2, 3, … của một ảnh lần lượt có màu {{ a }}, {{ b }}, {{ a }}, {{ b }}, ….{% endif %} Bạn chỉ giữ các hàng và cột 0, 2, 4, …, **không** làm mờ trước. Ảnh nhỏ trông thế nào?",
}
RIGHT = {"en": "all {{ 'white' if white else 'black' }}", "vi": "toàn màu {{ 'trắng' if white else 'đen' }}"}
WRONG = [
    ({"en": "all {{ 'black' if white else 'white' }}", "vi": "toàn màu {{ 'đen' if white else 'trắng' }}"},
     {"en": "Pixel (0, 0) is kept, and it is {{ 'white' if white else 'black' }}.", "vi": "Điểm ảnh (0, 0) được giữ lại, và nó màu {{ 'trắng' if white else 'đen' }}."}),
    ({"en": "all gray", "vi": "toàn màu xám"},
     {"en": "Blurring first would give that. Here every kept pixel is copied as it is, black or white.", "vi": "Làm mờ trước thì mới ra như vậy. Ở đây mỗi điểm được giữ lại chép nguyên giá trị, đen hoặc trắng."}),
    ({"en": "the same pattern, with fewer {{ 'squares' if pattern == 'board' else 'stripes' }}", "vi": "hoa văn như cũ, chỉ ít {{ 'ô' if pattern == 'board' else 'sọc' }} hơn"},
     {"en": "Two neighbours in the small image were two pixels apart in the large one, and those have the same colour.", "vi": "Hai điểm cạnh nhau trong ảnh nhỏ vốn cách nhau hai điểm ảnh trong ảnh lớn, mà hai điểm như thế cùng màu."}),
]
WHY = {
    "en": "{% if pattern == 'board' %}Where row and column are both even, the chessboard{% else %}Every even-numbered {{ 'column' if pattern == 'columns' else 'row' }}{% endif %} is {{ 'white' if white else 'black' }}, and only those pixels are kept. The fine pattern turns into something false: aliasing. A blur first would give the true average, gray.",
    "vi": "{% if pattern == 'board' %}Mọi ô có hàng và cột cùng chẵn{% else %}Mọi {{ 'cột' if pattern == 'columns' else 'hàng' }} chẵn{% endif %} đều màu {{ 'trắng' if white else 'đen' }}, và chỉ các điểm ảnh ở đó được giữ. Hoa văn mịn biến thành thứ không có thật: hiện tượng răng cưa (aliasing). Làm mờ trước thì được đúng mức trung bình, màu xám.",
}
HINTS = [
    {"en": "Look only at the pixels you keep.", "vi": "Chỉ nhìn vào những điểm ảnh được giữ lại."},
]
