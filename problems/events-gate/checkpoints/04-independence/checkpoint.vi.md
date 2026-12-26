---
title: "Độc lập: hai mô hình, một đề thi"
label_both: "Một câu hỏi của đề, chọn ngẫu nhiên: xác suất để cả hai mô hình đều trả lời đúng"
label_second: "Bạn thấy A trả lời đúng câu hỏi này: xác suất để B cũng trả lời đúng"
---
Bây giờ hãy đặt câu trả lời của hai mô hình cạnh nhau. {% if mode == "percent" %}Như trước, {{ leaked }}% số câu hỏi đã bị lộ (leaked).{% else %}Như trước, {{ leaked }} trong {{ n }} câu hỏi đã bị lộ (leaked).{% endif %} Đây là các điểm (score), trong đó hai điểm của A lấy từ checkpoint 2:

![Các điểm của cả hai mô hình.](figure:scores_of_both)

Với đề thi (test) này, bạn được coi điều sau là đã cho. Trong số các câu hỏi bị lộ, câu trả lời của A và của B **độc lập (independent)** với nhau. Trong số các câu hỏi sạch (clean), chúng cũng độc lập.

## Cần nộp

Chọn ngẫu nhiên một câu hỏi của đề.

- Xác suất để cả hai mô hình đều trả lời đúng.
- Bạn thấy A trả lời đúng câu này. Xác suất để B cũng trả lời đúng.

Cả hai đáp án đều là số từ 0 đến 1, không phải phần trăm.
