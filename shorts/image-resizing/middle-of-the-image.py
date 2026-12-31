"""Find the output centre that stays at the input midpoint for two resize maps."""
KIND = "multi"
SECONDS = 20
SEED = "pixel-centres/middle-of-the-image"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8
COUNT = 8


def make(rng):
    n = int(rng.choice([6, 8, 9, 10, 11, 12]))
    odd = rng.choice([3, 5, 7, 9, 11], size=2, replace=False).tolist()
    even = rng.choice([2, 4, 6, 8, 10], size=2, replace=False).tolist()
    return {"n": n, "odd": sorted(odd), "even": sorted(even)}


def check(p):
    from fractions import Fraction

    for m in p["odd"] + p["even"]:
        starts = [Fraction(i * p["n"], m) for i in range(m + 1)]
        centres = [(a + b) / 2 for a, b in zip(starts, starts[1:])]
        assert (Fraction(p["n"], 2) in centres) == (m in p["odd"])


ASK = {
    "en": "Resize a {{ n }}-pixel row with half-pixel centres. For which output widths does a sample land exactly at the input midpoint? Tick all.",
    "vi": "Đổi cỡ một hàng {{ n }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. Với những chiều rộng đầu ra nào, một vị trí lấy mẫu rơi đúng giữa hàng vào? Chọn tất cả.",
}
RIGHT = ["{{ odd[0] }}", "{{ odd[1] }}"]
WRONG = [
    ("{{ even[%d] }}" % i, {"en": "The midpoint is between the two middle output centres.",
                           "vi": "Điểm giữa nằm giữa hai tâm của hai điểm ảnh ra ở giữa hàng."})
    for i in range(2)
]
WHY = {
    "en": "The input and output midpoints line up. With an odd width, the middle output centre is at that point. With an even width, that point lies on a pixel boundary.",
    "vi": "Điểm giữa của hai hàng trùng nhau. Nếu số điểm ảnh ra lẻ, có một tâm rơi đúng vào đó. Nếu số điểm ảnh ra chẵn, chỗ đó là ranh giới giữa hai điểm ảnh.",
}
HINTS = [
    {"en": "Picture the output grid halfway across the input.", "vi": "Hình dung lưới ảnh ra ở giữa hàng vào."},
]
