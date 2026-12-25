"""A single Python if cannot choose a different branch for each pixel."""
KIND = "choice"
SECONDS = 15
SEED = "vector-branches/one-if-for-a-mask"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "`d` is a NumPy array with values `[0, 2]`. You want to branch separately on `d > 0` at each pixel. What happens if you write a single Python `if d > 0:`?",
    "vi": "`d` là mảng NumPy có giá trị `[0, 2]`. Bạn muốn chọn nhánh theo `d > 0` riêng cho từng điểm ảnh. Nếu dùng một lệnh Python `if d > 0:` thì sao?",
}
RIGHT = {"en": "It raises an error because the condition has more than one value.",
         "vi": "Lệnh báo lỗi vì điều kiện có nhiều hơn một giá trị."}
WRONG = [
    ({"en": "It runs the branch only for the second pixel.",
      "vi": "Lệnh chỉ chạy nhánh đó cho điểm ảnh thứ hai."},
     {"en": "A Python `if` makes one decision. `np.where` makes it for each position.",
      "vi": "`if` của Python chỉ chọn nhánh một lần. `np.where` chọn theo từng vị trí."}),
    ({"en": "It runs the branch because at least one pixel matches.",
      "vi": "Lệnh chạy nhánh đó vì có ít nhất một điểm ảnh thoả điều kiện."},
     {"en": "The `if` does not reduce the two Boolean values to a single one for you.",
      "vi": "`if` không tự gộp hai giá trị đúng sai thành một."}),
]
WHY = {
    "en": "The comparison gives `[False, True]`. Python `if` needs a single true or false value, so NumPy raises an error.",
    "vi": "Phép so sánh cho `[False, True]`. Lệnh `if` của Python cần một giá trị đúng sai duy nhất, nên NumPy báo lỗi.",
}
HINTS = [
    {"en": "How many answers does `d > 0` give here?", "vi": "`d > 0` ở đây cho mấy câu trả lời?"},
]
