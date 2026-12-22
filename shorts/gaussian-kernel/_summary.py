"""gaussian-kernel, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Gaussian kernel", "vi": "Kernel Gauss"}
ALSO = ["Gaussian blur", "Gaussian filter", "smoothing"]

TEXT = {
    "en": r"""A blur that weighs the neighbours by their distance: $e^{-d^2 / 2\sigma^2}$, divided by the sum so that the weights add up to 1. Without that, the photo gets brighter or darker.

- Larger $\sigma$: wider and flatter, a stronger blur.
- Beyond $3\sigma$ almost nothing is left, so the radius is $r = \lceil 3\sigma \rceil$, with $2r + 1$ taps.
- It splits into one pass along the rows and one along the columns: for an $n \times n$ kernel, $2n$ multiplications per pixel instead of $n^2$.

![](figure:try)""",
    "vi": r"""Phép làm mờ cho các điểm lân cận hệ số theo khoảng cách: $e^{-d^2 / 2\sigma^2}$, rồi chia cho tổng để các hệ số cộng lại bằng 1. Không chia thì ảnh sáng lên hoặc tối đi.

- $\sigma$ lớn hơn: chuông rộng và bẹt hơn, mờ mạnh hơn.
- Quá $3\sigma$ thì gần như không còn gì, nên bán kính là $r = \lceil 3\sigma \rceil$, với $2r + 1$ hệ số.
- Nó tách được thành một lượt theo hàng và một lượt theo cột: với kernel $n \times n$, mỗi điểm ảnh tốn $2n$ phép nhân thay vì $n^2$.

![](figure:try)""",
}

LABELS = {
    "en": {"radius": "radius", "taps": "taps", "centre": "centre weight", "hint": "Move σ. The bars always add up to 1."},
    "vi": {"radius": "bán kính", "taps": "số hệ số", "centre": "hệ số ở tâm", "hint": "Kéo σ. Các cột luôn cộng lại bằng 1."},
}


def figures(p, lang):
    return {"try": Widget("gaussian", {"sigma": 1.5, "labels": LABELS[lang]})}
