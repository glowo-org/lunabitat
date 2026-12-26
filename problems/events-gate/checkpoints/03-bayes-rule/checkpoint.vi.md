---
title: "Quy tắc Bayes: từ câu trả lời đến chuyện lộ đề"
label_leaked_right: "Bạn thấy B trả lời đúng câu hỏi này: xác suất để câu hỏi đã bị lộ"
label_leaked_wrong: "Bạn thấy B trả lời sai câu hỏi này: xác suất để câu hỏi đã bị lộ"
---
Mô hình B đã làm cùng đề thi (test) đó. {% if mode == "percent" %}Như trước, {{ leaked }}% số câu hỏi đã bị lộ (leaked).{% else %}Như trước, {{ leaked }} trong {{ n }} câu hỏi đã bị lộ (leaked).{% endif %} Những người soạn đề đã tính ra hai điểm (score) của B:

![Hai điểm của mô hình B. Câu hỏi sạch là câu không bị lộ.](figure:scores_of_b)

Trước mặt bạn là đề thi và các câu trả lời của B. Nhưng không ai cho bạn biết những câu hỏi nào đã bị lộ. Bạn chọn ngẫu nhiên một câu hỏi, và xem B đã trả lời thế nào.

## Cần nộp

- B trả lời đúng câu hỏi này. Xác suất để câu hỏi đã bị lộ.
- B trả lời sai câu hỏi này. Xác suất để câu hỏi đã bị lộ.

Cả hai đáp án đều là số từ 0 đến 1, không phải phần trăm.
