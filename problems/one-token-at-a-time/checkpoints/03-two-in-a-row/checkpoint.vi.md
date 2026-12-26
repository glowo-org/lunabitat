---
title: Hai từ liên tiếp
label_pair: "Xác suất để cả hai từ đều là tính từ"
label_some: "Xác suất để ít nhất một trong hai từ là tính từ"
---
Bây giờ mô hình viết hai từ sau "The robot picked up the". Nó rút từ đầu tiên. Rồi nó đọc lại câu, lúc này đã có thêm từ mới, và lập bảng cho từ thứ hai. Vì vậy bảng thứ hai phụ thuộc vào từ đầu tiên là từ nào.

Lần này có người đã đưa cho bộ lấy mẫu (sampler) một danh sách ngắn các từ được phép. Chỉ `{{ two.x }}` và `{{ two.y }}` được làm từ đầu tiên, và sau mỗi từ đó chỉ có bốn từ được phép. Bộ lấy mẫu gạch bỏ tất cả các từ khác:

![Trái: từ đầu tiên. Phải: bảng cho từ thứ hai, sau mỗi từ trong hai từ đó.](figure:two_tables)

Đây là các khả năng sau khi đã gạch bỏ, nên các dòng của mỗi bảng cộng lại vẫn là 100%. Sau `{{ two.y }}`, từ `full` (đầy) ở đây là một tính từ, như trong "the {{ two.y }} full of sand" ({{ path.y_gloss }} đầy cát).

## Cần nộp

- Xác suất để cả hai từ đều là tính từ.
- Xác suất để ít nhất một trong hai từ là tính từ: từ đầu tiên, hoặc từ thứ hai, hoặc cả hai.

Mỗi đáp án là một số từ 0 đến 1, không phải phần trăm.

<!-- hints -->
Một hình vuông chia thành các dải, mỗi dải lại được chia tiếp?

<!-- hint -->
Phần nào của hình vuông không có tính từ nào?
<!-- /hints -->
