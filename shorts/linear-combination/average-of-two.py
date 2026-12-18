"""Combinations whose weights are positive and add to 1 stay on the segment."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "$P$ and $Q$ are two different points. Which combinations always lie on the segment between them? Tick all.",
    "vi": "$P$ và $Q$ là hai điểm khác nhau. Những tổ hợp nào luôn nằm trên đoạn thẳng nối chúng? Chọn tất cả.",
}
RIGHT = [r"$\tfrac{1}{2} P + \tfrac{1}{2} Q$", "$0.9\\,P + 0.1\\,Q$"]
WRONG = [
    ("$P + Q$", {"en": "$P + Q$: the weights add up to 2, so it lands somewhere else in general.", "vi": "$P + Q$: các hệ số cộng lại bằng 2, nên nói chung nó rơi ra chỗ khác."}),
    ("$2P - Q$", {"en": "$2P - Q$: the weights add up to 1, so it is on the line, but past $P$.", "vi": "$2P - Q$: các hệ số cộng lại bằng 1, nên nó ở trên đường thẳng, nhưng vượt qua $P$."}),
    ("$Q - P$", {"en": "$Q - P$ is the arrow from $P$ to $Q$, not a point between them.", "vi": "$Q - P$ là mũi tên từ $P$ tới $Q$, không phải một điểm nằm giữa."}),
]
WHY = {
    "en": "On the segment, the weights add up to 1 and none is negative. This is also how linear interpolation mixes two pixels.",
    "vi": "Trên đoạn thẳng, các hệ số cộng lại bằng 1 và không hệ số nào âm. Nội suy tuyến tính cũng trộn hai điểm ảnh theo cách này.",
}
HINTS = [
    {"en": "Start at $P$ and walk a part of the way to $Q$. Which weights do $P$ and $Q$ have where you stop?", "vi": "Bắt đầu ở $P$ và đi một phần đường tới $Q$. Ở chỗ bạn dừng, $P$ và $Q$ có hệ số bao nhiêu?"},
    {"en": "After a part $t$ of the way you are at $(1 - t)\\,P + t\\,Q$, with $t$ from 0 to 1. Which options can be written like this?", "vi": "Đi được phần $t$ của quãng đường thì bạn ở $(1 - t)\\,P + t\\,Q$, với $t$ từ 0 đến 1. Những tổ hợp nào viết được như vậy?"},
]
