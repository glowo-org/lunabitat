"""The steps of greedy NMS in order."""
KIND = "order"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {"en": "Put the steps of greedy NMS in order.", "vi": "Xếp các bước của NMS tham lam theo đúng thứ tự."}
STEPS = [
    {"en": "sort the boxes by score, highest first", "vi": "xếp các hộp theo điểm, cao nhất trước"},
    {"en": "keep the first box that is left", "vi": "giữ hộp đầu tiên trong số còn lại"},
    {"en": "compute its IoU with every other box left", "vi": "tính IoU của nó với mọi hộp khác còn lại"},
    {"en": "remove the boxes above the threshold, then go back to keeping", "vi": "bỏ các hộp vượt ngưỡng, rồi quay lại bước giữ"},
]
WHY = {
    "en": "The sort happens once. After it, the first box left is always the best one nobody has removed.",
    "vi": "Chỉ xếp một lần. Sau đó, hộp đầu tiên còn lại luôn là hộp tốt nhất chưa bị ai loại.",
}
HINTS = [
    {"en": "One step happens only once, before everything else.", "vi": "Có một bước chỉ làm một lần, trước mọi bước khác."},
    {"en": "You can only compare with a box after you have kept it.", "vi": "Chỉ so được với một hộp sau khi đã giữ nó."},
]
