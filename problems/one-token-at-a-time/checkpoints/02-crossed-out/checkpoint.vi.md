---
title: Bị gạch bỏ
label_ban: "Khi `{{ banned }}` bị cấm, và không từ nào khác bị gạch bỏ: xác suất để từ tiếp theo là `{{ asked }}`"
label_top: "Với lấy mẫu top-p ở mức 80%, và không từ nào bị cấm: xác suất để từ tiếp theo là {{ a_kind2 }}"
---
Giữa bảng và câu văn có một chương trình nhỏ, **bộ lấy mẫu (sampler)**. Nó rút từ tiếp theo. Trước khi rút, nó có thể gạch bỏ một số dòng.

Một từ đã bị gạch bỏ thì không thể được rút. Các từ còn lại giữ nguyên tỉ lệ với nhau: nếu trước đó một từ có khả năng gấp đôi từ khác, thì bây giờ vẫn thế.

Câu vẫn là "The robot picked up the", với cùng bảng đó:

![Bảng của bạn, xếp theo khả năng giảm dần.](figure:your_table)

## Một từ bị cấm

Có người đã dặn bộ lấy mẫu không bao giờ được viết `{{ banned }}`. Nó gạch bỏ đúng một dòng này, và rút từ các dòng khác.

## Những từ có khả năng thấp

Một bảng thật có một dòng cho mỗi từ mà mô hình biết, thường là hơn 100 000 dòng. Phần lớn các từ đó hoàn toàn không hợp. Từng từ một thì khả năng rất thấp, nhưng gộp lại thì thỉnh thoảng chúng làm hỏng một câu. Vì vậy bộ lấy mẫu bắt đầu ở từ có khả năng cao nhất và đi dần xuống. Nó giữ lại từng từ, và dừng ngay khi các từ đã giữ có tổng từ 80% trở lên. Tất cả các từ khác bị gạch bỏ. Cách này gọi là **lấy mẫu top-p (top-p sampling)**, ở đây với $p = 80\%$.

Ví dụ, trong một bảng có 50%, 25%, 15% và 10%, nó giữ ba từ: hai từ đầu mới chỉ có tổng 75%. Trong bảng của bạn, không có hai từ nào có cùng khả năng, nên thứ tự là rõ ràng.

## Cần nộp

- Khi `{{ banned }}` bị cấm, và không gì khác bị gạch bỏ: xác suất để từ tiếp theo là `{{ asked }}`.
- Với lấy mẫu top-p ở mức 80%, và `{{ banned }}` lại được phép: xác suất để từ tiếp theo là {{ a_kind2 }}.

Mỗi đáp án là một số từ 0 đến 1, không phải phần trăm.

<!-- hints -->
Hình dung bảng là 100 lá thăm để rút.

<!-- hint -->
Còn bao nhiêu lá thăm có thể được rút?
<!-- /hints -->
