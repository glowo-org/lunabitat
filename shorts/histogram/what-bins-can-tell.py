"""Distinguish histogram counts from exact values and pixel locations."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    counts = rng.choice(range(1, 6), 4, replace=False).tolist()
    return {"counts": counts, "total": sum(counts), "most": counts.index(max(counts))}


def check(p):
    import numpy as np

    low = np.repeat([0, 64, 128, 192], p["counts"])
    high = (low + 63)[::-1]
    for image in (low, high):
        counts, _ = np.histogram(image, [0, 64, 128, 192, 256])
        assert counts.sum() == p["total"]
        assert counts.argmax() == p["most"]
    assert low.max() != high.max()
    assert low[0] // 64 != high[0] // 64


ASK = {
    "en": "A row's four equal bin counts from dark to bright are [{{ counts | join(', ') }}]. Which facts can you determine from these counts alone? Tick all.",
    "vi": "Số đếm ở bốn khoảng (bin) bằng nhau của một hàng, từ tối đến sáng, là [{{ counts | join(', ') }}]. Chỉ từ các số đếm này, bạn xác định được những gì? Chọn tất cả.",
}
RIGHT = [
    {"en":"The row has {{ total }} pixels.","vi":"Hàng có {{ total }} điểm ảnh."},
    {"en":"Bin {{ most }} (numbered from 0) has the most pixels.","vi":"Khoảng {{ most }} (đánh số từ 0) có nhiều điểm ảnh nhất."},
]
WRONG = [
    ({"en":"The exact value of the brightest pixel.","vi":"Giá trị chính xác của điểm ảnh sáng nhất."}, {"en":"The brightest occupied bin can contain several different values.","vi":"Khoảng sáng nhất có điểm ảnh vẫn chứa được nhiều giá trị khác nhau."}),
    ({"en":"The bin of the leftmost pixel.","vi":"Khoảng chứa điểm ảnh ngoài cùng bên trái."}, {"en":"The counts do not record where pixels are in the row.","vi":"Số đếm không lưu vị trí của các điểm ảnh trong hàng."}),
]
WHY = {
    "en": "The histogram counts pixels in each range. Values within a range and the order of the pixels can change without changing those counts.",
    "vi": "Biểu đồ tần suất đếm điểm ảnh theo khoảng. Đổi giá trị trong cùng khoảng hoặc đổi vị trí các điểm ảnh vẫn có thể giữ nguyên số đếm.",
}
HINTS = [
    {"en": "When a pixel is counted in a bin, what is noted about it, and what is lost?", "vi": "Khi một điểm ảnh được đếm vào một khoảng, điều gì về nó được ghi lại, và điều gì bị mất?"},
    {"en": "Shuffle the pixels of the row, or make one a little brighter inside its bin: the counts stay the same. Which of the facts could now be different?", "vi": "Xáo trộn các điểm ảnh trong hàng, hoặc làm một điểm sáng hơn chút ít mà vẫn trong khoảng cũ: số đếm không đổi. Điều nào trong các lựa chọn có thể đã khác đi?"},
]
