"""How many ways three arrows of the plane make the same vector."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "Three arrows in the plane, no two on the same line. In how many ways can you write a given $b$ as $c_1 a_1 + c_2 a_2 + c_3 a_3$?",
    "vi": "Ba mũi tên trong mặt phẳng, không có hai mũi tên nào cùng nằm trên một đường thẳng. Có bao nhiêu cách viết một vectơ $b$ cho trước thành $c_1 a_1 + c_2 a_2 + c_3 a_3$?",
}
RIGHT = {"en": "infinitely many", "vi": "vô số cách"}
WRONG = [
    ({"en": "exactly one", "vi": "đúng một cách"}, {"en": "That is true for two arrows. The third one adds freedom.", "vi": "Điều đó đúng với hai mũi tên. Mũi tên thứ ba cho thêm tự do."}),
    ({"en": "exactly three", "vi": "đúng ba cách"}, {"en": "You can leave one arrow out, but you can also mix all three, in endlessly many ways.", "vi": "Bạn có thể bỏ một mũi tên, nhưng cũng có thể trộn cả ba, theo vô số cách."}),
    ({"en": "none, for most $b$", "vi": "không cách nào, với hầu hết $b$"}, {"en": "Two of them already reach the whole plane.", "vi": "Chỉ hai trong số chúng đã tới được cả mặt phẳng."}),
]
WHY = {
    "en": "Pick any $c_3$ you like. The other two arrows still reach what is left, in one way. Every choice of $c_3$ gives a different recipe.",
    "vi": "Chọn $c_3$ tuỳ ý. Hai mũi tên kia vẫn tới được phần còn lại, theo đúng một cách. Mỗi $c_3$ cho một cách viết khác.",
}
HINTS = [
    {"en": "Two arrows that are not on one line already reach every point.", "vi": "Hai mũi tên không cùng nằm trên một đường thẳng đã tới được mọi điểm."},
    {"en": "So choose $c_3$ freely. Can the other two still make up the rest?", "vi": "Vậy cứ chọn $c_3$ tuỳ ý. Hai mũi tên kia có bù được phần còn lại không?"},
]
