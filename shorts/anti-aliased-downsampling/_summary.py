"""anti-aliased-downsampling, in short: what See why opens, with stripes to halve with and without the blur."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Blur before you shrink", "vi": "Làm mờ trước khi thu nhỏ"}
ALSO = ["anti-aliasing", "antialiasing", "downsampling", "subsampling", "decimation"]

TEXT = {
    "en": r"""**Downsampling** keeps only some of the pixels, such as rows and columns 0, 2, 4, …. **Blur first**, so that the dropped pixels still count.

To halve: blur with $(1, 4, 6, 4, 1) / 16$ along the rows, then the columns, then keep every second one. A larger step needs a wider blur.

- Small pixel $(i, j)$ was $(2i, 2j)$. The blur reaches 2 pixels further each way.
- Reflect at the [border](concept:boundary-handling): for column 0, columns 1 and 2 count twice.

**The trap.** Without the blur, fine detail vanishes or becomes false patterns: **aliasing**.

![](figure:try)""",
    "vi": r"""**Giảm mẫu (downsampling)** chỉ giữ lại một số điểm ảnh, chẳng hạn các hàng và cột 0, 2, 4, …. **Làm mờ trước** thì những điểm bị bỏ vẫn góp phần.

Để giảm nửa: làm mờ bằng $(1, 4, 6, 4, 1) / 16$ theo hàng, theo cột, rồi cứ hai điểm giữ một. Bước càng lớn thì phải làm mờ càng rộng.

- Điểm $(i, j)$ của ảnh nhỏ vốn là $(2i, 2j)$. Phép làm mờ với thêm 2 điểm ảnh về mỗi phía.
- Đệm phản chiếu ở [biên](concept:boundary-handling): với cột 0, cột 1 và 2 được tính hai lần.

**Chỗ dễ sai.** Không làm mờ thì chi tiết mịn biến mất hoặc thành hoa văn không có thật: **răng cưa (aliasing)**.

![](figure:try)""",
}

LABELS = {
    "en": {"image": "image", "bare": "halved without a blur", "blurred": "blurred before each halving", "columns": "{n} columns", "width": "stripe width",
           "times": "halvings", "pixel": "1 small pixel = {n} columns", "stripe": "1 stripe, in small pixels: {n}",
           "hint": "Orange dots: the columns that are kept. Make the stripes wider: when do both small images show them?"},
    "vi": {"image": "ảnh gốc", "bare": "giảm nửa, không làm mờ", "blurred": "làm mờ trước mỗi lần giảm nửa", "columns": "{n} cột", "width": "độ rộng sọc",
           "times": "số lần giảm nửa", "pixel": "1 điểm ảnh nhỏ = {n} cột", "stripe": "1 sọc = {n} điểm ảnh nhỏ",
           "hint": "Chấm cam: các cột được giữ lại. Thử cho sọc rộng hơn: khi nào cả hai ảnh nhỏ đều còn thấy sọc?"},
}


def figures(p, lang):
    return {"try": Widget("halving", {"columns": 80, "width": 1, "widths": [1, 16], "times": 1, "labels": LABELS[lang]})}
