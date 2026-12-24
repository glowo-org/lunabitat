"""Count the integer values in bin 0, when the number of bins divides 256 and when it does not."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    bins = int(rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15]))
    width, remainder = divmod(256, bins)
    last = width if remainder else width - 1  # the largest value in bin 0
    return {"bins": bins, "width": width, "remainder": remainder, "last": last,
            "answer": last + 1, "wrong": width if remainder else width + 1}


def check(p):
    counts = [0] * p["bins"]
    for value in range(256):
        counts[value * p["bins"] // 256] += 1
    assert counts[0] == p["answer"] != p["wrong"]
    assert p["width"] * p["bins"] + p["remainder"] == 256


ASK = {
    "en": "An integer value `v` from 0 to 255 falls into bin `v * {{ bins }} // 256`. Dividing 256 by {{ bins }} gives {{ width }} remainder {{ remainder }}. How many distinct values fall into bin 0?",
    "vi": "Một giá trị nguyên `v` từ 0 đến 255 rơi vào khoảng (bin) số `v * {{ bins }} // 256`. Chia 256 cho {{ bins }} được {{ width }} dư {{ remainder }}. Khoảng 0 chứa bao nhiêu giá trị khác nhau?",
}
ANSWER = "answer"
SLIPS = [
    ("wrong", {
        "en": "{% if remainder %}The values run from 0 to {{ width }}, and both ends count.{% else %}`{{ width }} * {{ bins }}` is exactly 256, so {{ width }} is already in bin 1.{% endif %}",
        "vi": "{% if remainder %}Các giá trị chạy từ 0 đến {{ width }}, và cả hai đầu đều được tính.{% else %}`{{ width }} * {{ bins }}` bằng đúng 256, nên {{ width }} đã sang khoảng 1.{% endif %}"}),
]
WHY = {
    "en": "Bin 0 holds every `v` with `v * {{ bins }}` below 256. ${{ last }} \\cdot {{ bins }} = {{ last * bins }}$ is below 256, but ${{ last + 1 }} \\cdot {{ bins }} = {{ (last + 1) * bins }}$ is not. So bin 0 holds the integers from 0 to {{ last }}: {{ answer }} values.",
    "vi": "Muốn vào khoảng 0 thì `v * {{ bins }}` phải nhỏ hơn 256. ${{ last }} \\cdot {{ bins }} = {{ last * bins }}$ thì được, ${{ last + 1 }} \\cdot {{ bins }} = {{ (last + 1) * bins }}$ thì không. Vậy khoảng 0 gồm các số nguyên từ 0 đến {{ last }}, tất cả là {{ answer }} số.",
}
HINTS = [
    {"en": "Bin 0 needs `v * {{ bins }} // 256` to be 0. How large may `v * {{ bins }}` be for that?", "vi": "Muốn vào khoảng 0 thì `v * {{ bins }} // 256` phải bằng 0. Khi đó `v * {{ bins }}` được lớn tới đâu?"},
    {"en": "`v * {{ bins }}` must stay below 256. Is `v = {{ width }}` still small enough? When you count the values, do not forget 0.", "vi": "`v * {{ bins }}` phải nhỏ hơn 256. `v = {{ width }}` có còn đủ nhỏ không? Khi đếm các giá trị, đừng quên số 0."},
]
