"""The centre of an image when pixel centres are whole numbers."""
KIND = "number"
SECONDS = 12
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 10


def make(rng):
    w = int(rng.choice([4, 5, 8, 9, 10, 15, 16, 20, 21, 32, 64, 100]))
    return {"w": w, "answer": (w - 1) / 2, "half": w / 2}


def check(p):
    assert sum(range(p["w"])) / p["w"] == p["answer"]


ASK = {
    "en": "An image is {{ w }} pixels wide, and column 0 has its centre at $x = 0$. At which $x$ is the middle of the image?",
    "vi": "Một ảnh rộng {{ w }} điểm ảnh, và cột 0 có tâm tại $x = 0$. Giữa ảnh nằm ở $x$ bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("half", {"en": "That is right when $x = 0$ is the left edge of the image. Here it is the centre of the first column.", "vi": "Điều đó đúng khi $x = 0$ là mép trái của ảnh. Ở đây nó là tâm của cột đầu tiên."})]
WHY = {
    "en": r"The columns run from 0 to {{ w - 1 }}, so the middle is $\tfrac{ {{ w - 1 }} }{2} = {{ answer | num }}$. Turn an image about {{ half | num }} instead and it also slides a little.",
    "vi": r"Các cột chạy từ 0 đến {{ w - 1 }}, nên giữa ảnh là $\tfrac{ {{ w - 1 }} }{2} = {{ answer | num }}$. Nếu quay ảnh quanh {{ half | num }} thì nó còn trượt đi một chút.",
}
HINTS = [
    {"en": "Column 0 has its centre at 0. Where does the last column have its centre?", "vi": "Cột 0 có tâm tại 0. Cột cuối cùng có tâm ở đâu?"},
    {"en": "The last centre is at ${{ w }} - 1$. The middle of the image is halfway between the first centre and the last.", "vi": "Tâm cuối cùng nằm ở ${{ w }} - 1$. Giữa ảnh nằm chính giữa tâm đầu và tâm cuối."},
]
