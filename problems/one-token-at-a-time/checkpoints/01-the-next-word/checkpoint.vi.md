---
title: Từ tiếp theo
label_either: "“The robot picked up the …”: xác suất để từ tiếp theo là {{ a_kind }}, hoặc bắt đầu bằng `{{ letter }}`, hoặc cả hai"
label_neither: "Vẫn bảng đó: xác suất để từ tiếp theo không phải là {{ a_kind }} và không bắt đầu bằng `{{ letter }}`"
label_both: "“{{ lost.text }} …”, bảng bị mất: xác suất để từ tiếp theo là {{ a_kind }} và bắt đầu bằng `{{ letter }}`"
---
Mô hình đã viết "The robot picked up the" (con robot nhặt lên …), và cần viết thêm một từ nữa. Đây là bảng của nó:

![Bảng của bạn. Mỗi dòng là một từ có thể được viết tiếp theo, với từ loại và khả năng của nó. Mọi từ khác có khả năng 0.](figure:your_table)

Hãy cho mô hình viết từ tiếp theo này 100 lần: `{{ table[0].word }}` xuất hiện khoảng {{ table[0].pct }} lần. Mỗi lần chỉ có đúng một từ tiếp theo, nên khả năng của tất cả các dòng cộng lại là 100%.

Phần lớn các câu hỏi nói về nhiều từ cùng lúc. Đây là hai điều có thể xảy ra:

- từ tiếp theo là {{ a_kind }};
- từ tiếp theo bắt đầu bằng `{{ letter }}`.

Một điều như vậy, hoặc xảy ra hoặc không, gọi là một **biến cố (event)**. Xác suất của một biến cố là khả năng nó xảy ra. Hai biến cố có thể cùng xảy ra: một từ có thể là {{ a_kind }} và cũng bắt đầu bằng `{{ letter }}`.

## Một bảng bị mất

Mô hình cũng đã viết "{{ lost.text }}" ({{ one.lost_gloss }} …). Bảng cho từ đứng sau đó đã bị mất, và chỉ có ba xác suất được ghi lại:

- từ tiếp theo là {{ a_kind }}: {{ lost.A }}%;
- từ tiếp theo bắt đầu bằng `{{ letter }}`: {{ lost.B }}%;
- ít nhất một trong hai điều đó xảy ra: {{ lost.either }}%.

## Cần nộp

- Với bảng của bạn: xác suất để từ tiếp theo là {{ a_kind }}, hoặc bắt đầu bằng `{{ letter }}`, hoặc cả hai.
- Với bảng của bạn: xác suất để từ tiếp theo không phải là {{ a_kind }} và không bắt đầu bằng `{{ letter }}`.
- Với bảng bị mất: xác suất để cả hai điều cùng xảy ra, tức là từ tiếp theo là một {{ a_kind }} bắt đầu bằng `{{ letter }}`.

Mỗi đáp án là một số từ 0 đến 1, không phải phần trăm.

<!-- hints -->
Với bảng bị mất, hình dung hai hình tròn chồng lên nhau một phần.

<!-- hint -->
"Ít nhất một trong hai điều đó xảy ra": là phần nào của hình?
<!-- /hints -->
