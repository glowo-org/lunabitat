"""Why label masks are resized by nearest neighbour."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6
CLASSES = [("road", "đường"), ("person", "người"), ("car", "xe hơi"), ("tree", "cây"), ("sky", "trời")]


def make(rng):
    low = int(rng.integers(0, 3))
    names = [CLASSES[int(i)] for i in rng.permutation(5)[:3]]
    return {"lo": low, "mid": low + 1, "hi": low + 2, "en": [n[0] for n in names], "vi": [n[1] for n in names]}


def check(p):
    assert (p["lo"] + p["hi"]) / 2 == p["mid"]


ASK = {
    "en": "In a label mask, {{ lo }} is {{ en[0] }}, {{ mid }} is {{ en[1] }} and {{ hi }} is {{ en[2] }}. You resize it by averaging and round the results. What can appear on the border between {{ en[0] }} and {{ en[2] }}?",
    "vi": "Trong một mask nhãn, {{ lo }} là {{ vi[0] }}, {{ mid }} là {{ vi[1] }} và {{ hi }} là {{ vi[2] }}. Bạn đổi cỡ nó bằng cách lấy trung bình rồi làm tròn. Trên ranh giới giữa {{ vi[0] }} và {{ vi[2] }} có thể xuất hiện gì?",
}
RIGHT = {"en": "{{ en[1] }}", "vi": "{{ vi[1] }}"}
WRONG = [
    ({"en": "only {{ en[0] }} or {{ en[2] }}", "vi": "chỉ {{ vi[0] }} hoặc {{ vi[2] }}"}, {"en": "That is what nearest neighbour gives. An average makes new numbers.", "vi": "Đó là kết quả của nearest. Trung bình tạo ra các số mới."}),
    ({"en": "a soft mix of {{ en[0] }} and {{ en[2] }}", "vi": "sự pha trộn mềm giữa {{ vi[0] }} và {{ vi[2] }}"}, {"en": "The numbers are names, not amounts. Half of each is the name of something else.", "vi": "Các số là tên, không phải lượng. Mỗi thứ một nửa lại là tên của thứ khác."}),
    ({"en": "pixels without a label", "vi": "các điểm ảnh không có nhãn"}, {"en": "The rounded average is a perfectly valid label, so nothing warns you.", "vi": "Trung bình làm tròn xong là một nhãn hoàn toàn hợp lệ, nên không có gì cảnh báo bạn."}),
]
WHY = {
    "en": "$({{ lo }} + {{ hi }}) / 2 = {{ mid }}$: {{ en[1] }} where there is none. Nearest neighbour only copies, so it never invents a class.",
    "vi": "$({{ lo }} + {{ hi }}) / 2 = {{ mid }}$: có {{ vi[1] }} ở nơi không hề có. Nearest chỉ chép, nên không bao giờ bịa ra một lớp.",
}
HINTS = [
    {"en": "The resize only sees numbers. Which number comes out where half of the pixels are {{ lo }} and the other half are {{ hi }}?", "vi": "Phép đổi cỡ chỉ nhìn thấy các con số. Chỗ nào một nửa điểm ảnh là {{ lo }} và nửa kia là {{ hi }} thì ra số mấy?"},
]
