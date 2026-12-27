"""Choose a threshold that keeps a neighbouring object and removes a duplicate."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    people = int(rng.integers(3, 7))
    duplicate = people + int(rng.integers(2, 4))
    current = int(rng.choice([people - 1, duplicate]))
    misses = [people - 3, people - 2, people - 1, duplicate, duplicate + 1]
    wrong = rng.choice([step for step in misses if step != current], 2, replace=False).tolist()
    steps = [people + 1, *wrong]
    right, = [step for step in steps if people <= step < duplicate]
    return {"people": people / 10, "duplicate": duplicate / 10, "current": current / 10, "lost": current < people,
            "right": right / 10, "wrong": [step / 10 for step in sorted(wrong)]}


def check(p):
    iou = {(0, 1): p["people"], (2, 3): p["duplicate"]}
    # Four boxes by descending score; the pairs are disjoint from each other.
    def survivors(t):
        left, kept = list(range(4)), []
        while left:
            best = left.pop(0)
            kept.append(best)
            left = [j for j in left if iou.get((best, j), 0) <= t]
        return kept

    # The goal is both people (0, 1) but only the stronger copy (2).
    assert survivors(p["right"]) == [0, 1, 2]
    assert survivors(p["current"]) == ([0, 2] if p["lost"] else [0, 1, 2, 3])
    for t in p["wrong"]:
        if t < p["people"]:
            # Below the people's IoU, the weaker person box goes.
            assert survivors(t) == [0, 2]
        else:
            # At or above the duplicate IoU, both duplicates stay.
            assert t >= p["duplicate"] and survivors(t) == [0, 1, 2, 3]


ASK = {
    "en": "At threshold {{ current }}, NMS {% if lost %}loses a person{% else %}leaves a duplicate{% endif %}. Two people’s boxes have IoU {{ people }}. A separate duplicate pair has IoU {{ duplicate }}. NMS removes a box only when its IoU is above the threshold. Which threshold keeps both people and drops the duplicate?",
    "vi": "Ở ngưỡng {{ current }}, NMS {% if lost %}bỏ mất một người{% else %}để sót một hộp trùng{% endif %}. Hai hộp của hai người có IoU {{ people }}. Một cặp hộp trùng nằm riêng có IoU {{ duplicate }}. NMS chỉ loại một hộp khi IoU lớn hơn ngưỡng. Ngưỡng nào giữ cả hai người và bỏ hộp trùng?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong[%d] }}" % i,
     {"en": "{% if wrong[" + str(i) + "] < people %}This threshold drops the person whose box has the lower score.{% else %}The duplicate stays because its IoU does not exceed this threshold.{% endif %}",
      "vi": "{% if wrong[" + str(i) + "] < people %}Ngưỡng này làm mất hộp người có điểm thấp hơn.{% else %}Hộp trùng vẫn được giữ vì IoU không vượt ngưỡng này.{% endif %}"})
    for i in range(2)
]
WHY = {
    "en": "The people’s IoU {{ people }} is below {{ right }}, so both stay. The duplicate IoU {{ duplicate }} exceeds {{ right }}, so the copy with the lower score goes.",
    "vi": "IoU của hai hộp người là {{ people }}, thấp hơn {{ right }}, nên giữ cả hai. IoU của cặp hộp trùng là {{ duplicate }}, vượt {{ right }}, nên bỏ hộp điểm thấp hơn.",
}
HINTS = [
    {"en": "Which of the two pairs should lose a box?", "vi": "Trong hai cặp, cặp nào phải mất một hộp?"},
    {"en": "{% if duplicate in wrong %}And a pair exactly at the threshold?{% else %}Two IoUs: where must the threshold fall?{% endif %}",
     "vi": "{% if duplicate in wrong %}Còn cặp có IoU đúng bằng ngưỡng thì sao?{% else %}Hai giá trị IoU: ngưỡng phải rơi vào đâu?{% endif %}"},
]
