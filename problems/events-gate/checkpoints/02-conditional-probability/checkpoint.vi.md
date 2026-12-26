---
title: "Xác suất có điều kiện: một đề thi, hai điểm"
label_on_leaked: "Điểm của mô hình A trên các câu hỏi bị lộ: trong số các câu hỏi bị lộ, tỉ lệ câu mà A trả lời đúng"
label_clean: "Điểm của mô hình A trên các câu hỏi sạch: trong số các câu hỏi sạch, tỉ lệ câu mà A trả lời đúng"
---
Mô hình A đã làm đề thi (test). {% if mode == "percent" -%}
Nó trả lời đúng {{ right }}% tổng số câu hỏi. Như trước, {{ leaked }}% tổng số câu hỏi đã bị lộ (leaked). Và với {{ right_leaked }}% tổng số câu hỏi, cả hai điều đều đúng: câu đã bị lộ, và A trả lời đúng.
{%- else -%}
Nó trả lời đúng {{ right }} trong {{ n }} câu hỏi. Như trước, {{ leaked }} trong {{ n }} câu hỏi đã bị lộ (leaked). Và với {{ right_leaked }} trong {{ n }} câu hỏi, cả hai điều đều đúng: câu đã bị lộ, và A trả lời đúng.
{%- endif %}

![Ba con số của mô hình A, vẽ bên dưới thanh của cả đề thi.](figure:three_numbers)

Những người soạn đề không tin một điểm (score) duy nhất này. Họ muốn có hai điểm: A làm tốt đến đâu trên các câu hỏi bị lộ, và tốt đến đâu trên các câu hỏi **sạch (clean)**, tức những câu không bị lộ.

## Cần nộp

- Điểm của A trên các câu hỏi bị lộ: trong số các câu hỏi bị lộ, tỉ lệ câu mà A trả lời đúng.
- Điểm của A trên các câu hỏi sạch: trong số các câu hỏi sạch, tỉ lệ câu mà A trả lời đúng.

Cả hai đáp án đều là số từ 0 đến 1, không phải phần trăm.
