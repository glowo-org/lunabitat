"""See how replacing luma weights by a mean erases a difference."""
KIND = "choice"
SECONDS = 15
SEED = "luma/what-a-mean-loses"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A pure red pixel $(90,0,0)$ and a pure blue pixel $(0,0,90)$ give different grayscale values with luma weights. What happens if you use the mean of the three channels instead?",
    "vi": "Điểm ảnh đỏ thuần $(90,0,0)$ và xanh dương thuần $(0,0,90)$ cho hai mức xám khác nhau khi dùng trọng số luma. Nếu lấy trung bình ba kênh thì sao?",
}
RIGHT = {"en": "The two grayscale values become equal.", "vi": "Hai điểm ảnh cho cùng mức xám."}
WRONG = [
    ({"en": "The red pixel still gives a higher grayscale value.", "vi": "Điểm ảnh đỏ vẫn cho mức xám cao hơn."},
     {"en": "Red has more weight in luma. The mean gives all channels equal weight.",
      "vi": "Trong luma, đỏ có trọng số cao hơn. Phép lấy trung bình cho ba kênh trọng số như nhau."}),
    ({"en": "The blue pixel now gives a higher grayscale value.", "vi": "Điểm ảnh xanh dương chuyển sang có mức xám cao hơn."},
     {"en": "Blue loses its smaller weight in the mean, but it does not get more weight than red.",
      "vi": "Khi lấy trung bình, kênh xanh dương có trọng số bằng kênh đỏ."}),
]
WHY = {
    "en": "Both pixels have a channel sum of 90, so the mean gives $90/3 = 30$ for both.",
    "vi": "Tổng ba kênh của cả hai điểm ảnh đều bằng 90, nên đều có trung bình là $90/3 = 30$.",
}
HINTS = [
    {"en": "What weight does a mean give each channel?", "vi": "Phép trung bình cho mỗi kênh trọng số bao nhiêu?"},
]
