"""Count one entry per pair from two box lists."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    n, m = rng.choice([2, 3, 4, 5, 6, 7], 2, replace=False).tolist()
    return {"n": n, "m": m, "answer": n * m, "listed": n + m, "matched": min(n, m)}


def check(p):
    from itertools import product

    pairs = list(product(range(p["n"]), range(p["m"])))
    assert len(pairs) == p["answer"]
    assert len({p["answer"], p["listed"], p["matched"]}) == 3


ASK = {
    "en": "Compare each of {{ n }} predicted boxes with each of {{ m }} labelled boxes. Store one number per pair. How many numbers do you store?",
    "vi": "So sánh từng hộp trong {{ n }} hộp dự đoán với từng hộp trong {{ m }} hộp đã gán nhãn. Lưu một số cho mỗi cặp. Bạn lưu bao nhiêu số?",
}
ANSWER = "answer"
SLIPS = [
    ("listed", {"en": "That counts the boxes themselves. Each predicted box pairs with all {{ m }} labelled boxes.", "vi": "Đó là số hộp. Mỗi hộp dự đoán được ghép với cả {{ m }} hộp đã gán nhãn."}),
    ("matched", {"en": "That stops after pairing the boxes at matching indices. The other pairs also have entries.", "vi": "Cách này chỉ đếm các cặp có cùng chỉ số. Những cặp còn lại cũng có giá trị riêng."}),
]
WHY = {
    "en": "Each of the {{ n }} predicted boxes gives {{ m }} entries. That is {{ n }} × {{ m }} = {{ answer }} entries.",
    "vi": "Mỗi hộp trong {{ n }} hộp dự đoán cho {{ m }} giá trị. Có tất cả {{ n }} × {{ m }} = {{ answer }} giá trị.",
}
HINTS = [
    {"en": "Picture the results as a table.", "vi": "Hình dung các kết quả thành một cái bảng."},
]
