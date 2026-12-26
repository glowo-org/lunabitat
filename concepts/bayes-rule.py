"""bayes-rule: from how likely a sign is under each cause to how likely each cause is once the sign is seen."""
from draw import cases

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Bayes' rule", "vi": "Quy tắc Bayes (Bayes' rule)"}
ALSO = ["Bayes' theorem", "Bayes theorem", "Bayes law", "posterior", "posterior probability", "prior", "prior probability",
        "base rate", "law of total probability", "total probability"]

TEXT = {
    "en": r"""**Bayes' rule** says how likely a cause $C$ is once you have seen a sign $S$ of it. It needs how common each cause is, and how likely the sign is under each:

$$
P(C \mid S) = \frac{P(C) \cdot P(S \mid C)}{\sum_i P(C_i) \cdot P(S \mid C_i)}
$$

Above the line: the probability that both happen. Below it, the probability of the sign: the same product, added up over all causes $C_i$. Exactly one $C_i$ is true; "not $C$" can be one. The result is a [conditional probability](concept:conditional-probability): only the cases with the sign are left.

For example, 20% of parcels go by ship, and 90% of these come late. The other 80% go by road; 15% of these come late. A late parcel went by ship with probability

$$
\frac{0.2 \cdot 0.9}{0.2 \cdot 0.9 + 0.8 \cdot 0.15} = \frac{0.18}{0.18 + 0.12} = 0.6
$$

![All the parcels. Width: how common each way is. Orange: the share that is late. Ship has 0.18 of the 0.30 in orange.](figure:parcels)

$P(C) = 0.2$ is the **prior**, and $P(C \mid S) = 0.6$ the **posterior**.

**The trap.** 90% of ship parcels are late, but 60% of late parcels went by ship. The rarer the cause, the lower the posterior.""",
    "vi": r"""**Quy tắc Bayes (Bayes' rule)** cho biết một nguyên nhân $C$ có khả năng bao nhiêu khi đã thấy một dấu hiệu $S$ của nó. Bạn cần biết mỗi nguyên nhân phổ biến đến đâu, và dấu hiệu có khả năng bao nhiêu với từng nguyên nhân:

$$
P(C \mid S) = \frac{P(C) \cdot P(S \mid C)}{\sum_i P(C_i) \cdot P(S \mid C_i)}
$$

Tử số là xác suất để cả hai cùng xảy ra. Mẫu số là xác suất của dấu hiệu: cũng tích đó, cộng lại trên mọi nguyên nhân $C_i$. Luôn có đúng một $C_i$ xảy ra; "không phải $C$" cũng có thể là một trong số đó. Kết quả là một [xác suất có điều kiện](concept:conditional-probability): chỉ các trường hợp có dấu hiệu còn lại.

Ví dụ, 20% số bưu kiện đi bằng tàu biển, và 90% trong số đó đến trễ. 80% còn lại đi bằng xe tải, và 15% trong số đó đến trễ. Xác suất để một bưu kiện đến trễ đã đi bằng tàu là

$$
\frac{0.2 \cdot 0.9}{0.2 \cdot 0.9 + 0.8 \cdot 0.15} = \frac{0.18}{0.18 + 0.12} = 0.6
$$

![Tất cả các bưu kiện. Chiều rộng: mỗi cách vận chuyển phổ biến đến đâu. Cam: phần đến trễ. Tàu chiếm 0.18 trong 0.30 màu cam.](figure:parcels)

$P(C) = 0.2$ là **xác suất tiên nghiệm (prior)**, còn $P(C \mid S) = 0.6$ là **xác suất hậu nghiệm (posterior)**.

**Chỗ dễ sai.** 90% số bưu kiện đi tàu đến trễ, nhưng chỉ 60% số bưu kiện đến trễ là đi tàu. Nguyên nhân càng hiếm thì xác suất hậu nghiệm càng thấp.""",
}

WORDS = {
    "en": {"ship": "ship", "road": "road"},
    "vi": {"ship": "tàu", "road": "xe tải"},
}

#: Each cause as (its name, how common it is, how likely the sign is under it).
CAUSES = [("ship", 0.2, 0.9), ("road", 0.8, 0.15)]


def figures(p, lang):
    """All parcels as a box: a column for each cause, as wide as it is common, its late part orange."""
    w = WORDS[lang]
    return {"parcels": cases([(prior, f"{w[name]} {prior:g}", [(late, f"{prior * late:.2f}", "orange"), (1 - late, "", None)])
                              for name, prior, late in CAUSES], (300, 190))}
