---
title: "Biến cố: câu hỏi bị lộ và câu hỏi khó"
label_neither: "Một câu hỏi của đề, chọn ngẫu nhiên: xác suất để nó không bị lộ và không khó"
label_some: "Vẫn câu hỏi đó và câu hỏi nối tiếp của nó: xác suất để ít nhất một trong hai câu đã bị lộ"
---
Những người soạn đề thi (test) đã tìm từng câu hỏi trong các văn bản huấn luyện. Họ cũng đã đánh dấu những câu mà họ thấy khó. Đây là những gì họ biết:

{% if mode == "percent" -%}
- {{ leaked }}% số câu hỏi đã bị lộ (leaked).
- {{ hard }}% số câu hỏi là câu khó.
- {{ hard_leaked }}% số câu hỏi thuộc cả hai loại: đã bị lộ và khó.
{%- else -%}
- Đề có {{ n }} câu hỏi.
- {{ leaked }} câu đã bị lộ (leaked).
- {{ hard }} câu là câu khó.
- {{ hard_leaked }} câu thuộc cả hai loại: đã bị lộ và khó.
{%- endif %}

Mỗi câu hỏi còn có một **câu hỏi nối tiếp (follow-up)**, tức một câu hỏi thứ hai về cùng một điều. Câu này không được tính là câu hỏi của đề, nhưng nó cũng có thể bị lộ:

![Ví dụ về một câu hỏi và câu hỏi nối tiếp của nó, và những gì người soạn đề tìm được về các câu hỏi nối tiếp của đề này.](figure:question_and_follow_up)

Đọc con số đầu tiên như sau: chỉ xét những câu hỏi đã bị lộ. Với {{ after_leaked }}% trong số đó, câu hỏi nối tiếp cũng đã bị lộ.

## Cần nộp

Chọn ngẫu nhiên một câu hỏi của đề: câu nào cũng có khả năng được chọn như nhau.

- Xác suất để câu hỏi này không bị lộ và không khó.
- Xác suất để ít nhất một trong hai câu đã bị lộ: câu hỏi này, hoặc câu hỏi nối tiếp của nó, hoặc cả hai.

Cả hai đáp án đều là số từ 0 đến 1, không phải phần trăm.
