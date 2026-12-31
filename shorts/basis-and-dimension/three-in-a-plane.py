"""How many ways three arrows of the plane make the same vector."""
KIND = "choice"
SECONDS = 20
SEED = "linear-combination/three-in-a-plane"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Three nonzero vectors $a_1, a_2, a_3$ in a plane start at the origin. No two are parallel. In how many ways can you write a given vector $b$ in that plane as $c_1 a_1 + c_2 a_2 + c_3 a_3$ with real coefficients?",
    "vi": "Ba vectơ $a_1, a_2, a_3$ khác 0 trong một mặt phẳng có chung gốc. Không có hai vectơ nào cùng phương. Có bao nhiêu cách viết một vectơ $b$ cho trước trong mặt phẳng đó thành $c_1 a_1 + c_2 a_2 + c_3 a_3$ với các hệ số thực?",
}
RIGHT = {"en": "infinitely many", "vi": "vô số cách"}
WRONG = [
    ({"en": "exactly one", "vi": "đúng một cách"}, {"en": "Two independent vectors give one recipe. With the third, one coefficient is free.", "vi": "Hai vectơ độc lập tạo thành một cơ sở. Khi thêm vectơ thứ ba, có thể chọn tuỳ ý một hệ số."}),
    ({"en": "exactly three", "vi": "đúng ba cách"}, {"en": "You can leave one arrow out, but you can also mix all three, in endlessly many ways.", "vi": "Bạn có thể bỏ một mũi tên, nhưng cũng có thể trộn cả ba, theo vô số cách."}),
    ({"en": "none, for most $b$", "vi": "không cách nào, với hầu hết $b$"}, {"en": "Two of them already reach the whole plane.", "vi": "Chỉ hai trong số chúng đã tới được cả mặt phẳng."}),
]
WHY = {
    "en": "Pick any $c_3$ you like. The other two vectors form a basis, so they give one way to write what is left. Every choice of $c_3$ gives a different recipe.",
    "vi": "Chọn $c_3$ tuỳ ý. Hai vectơ kia tạo thành một cơ sở, nên phần còn lại có đúng một cách viết. Mỗi $c_3$ cho một cách viết khác.",
}

HINTS = [
    {"en": "How many arrows make a basis here?", "vi": "Cần mấy vectơ để lập một cơ sở?"},
    {"en": "What if one coefficient is fixed?", "vi": "Nếu giữ cố định một hệ số thì sao?"},
]
