---
title: Đánh lừa bản báo cáo
label_T: "Bảng của bạn: A có tỉ lệ đúng lớn hơn cả trên trang in lẫn trên trang viết tay, vậy mà bản báo cáo vẫn chọn B. Mỗi số ở cột *đã thử* nằm trong khoảng từ 20 đến 200."
label_T_rows: ["A, trang in", "A, trang viết tay", "B, trang in", "B, trang viết tay"]
label_T_columns: ["đúng", "đã thử"]
label_T_accepted: "mọi bảng theo đúng các quy tắc của đề; cả bảng được chấm cùng nhau"
---
Hãy tự nghĩ ra kết quả của cả hai phép thử, sao cho bản báo cáo chọn chương trình kém hơn. Kết quả gồm tám số đếm:

![Bảng của bạn, còn trống. Với mỗi chương trình, bản báo cáo gộp cả hai loại trang lại.](figure:empty_table)

Mỗi nhóm đã tự chọn các trang của mình.

**Đã thử (seen)** là số trang thuộc loại này mà chương trình được thử, và **đúng (right)** là số trang mà nó đọc đúng trong đó. Ví dụ, `45` và `60` trên cùng một hàng nghĩa là: chương trình được thử trên 60 trang loại này, và đọc đúng 45 trang. Tỉ lệ đúng là $45/60 = 0.75$.

Hãy coi một tỉ lệ như vậy là chính xác: chương trình đọc đúng 75% số trang loại này, trong mọi phép thử và ở mọi văn phòng.

Bản báo cáo không xét riêng hai loại trang. Với mỗi chương trình, nó cộng trước rồi mới chia:

$$
\text{tỉ lệ đúng chung} = \frac{\text{trang in đúng} + \text{trang viết tay đúng}}{\text{trang in đã thử} + \text{trang viết tay đã thử}}
$$

Trong bảng của bạn, **A phải là chương trình tốt hơn**: với bất kỳ trang nào mà văn phòng quét, thuộc loại nào cũng vậy, A có nhiều khả năng đọc đúng hơn. Vậy mà **bản báo cáo vẫn phải chọn B**.

## Cần nộp

Tám số đếm, theo các hàng và các cột của bảng ở trên. Bảng của bạn đạt khi cả ba câu sau đều đúng:

- Trên trang in, tỉ lệ đúng của A lớn hơn tỉ lệ đúng của B.
- Trên trang viết tay, tỉ lệ đúng của A lớn hơn tỉ lệ đúng của B.
- Tỉ lệ đúng chung của B lớn hơn tỉ lệ đúng chung của A.

Bằng nhau thì không phải là lớn hơn. Có nhiều bảng đạt, và bạn chỉ cần một bảng. Nếu ba câu này không đúng hết, kết quả chấm sẽ nêu câu đầu tiên không đúng.

Một phép thử cần đủ số trang, và các số đếm phải hợp lý. Vì vậy bảng bị từ chối, và kết quả chấm nói rõ lý do,

- khi một trong bốn số ở cột *đã thử* nhỏ hơn 20 hoặc lớn hơn 200;
- khi một chương trình có số trang đúng nhiều hơn số trang đã thử;
- khi một số đếm là số âm, hoặc không phải số nguyên.

<!-- hints -->
Phép thử của một nhóm có thể khó hơn của nhóm kia không?

<!-- hint -->
Tỉ lệ đúng của B trên trang dễ có thể cao hơn của A trên trang khó đến mức nào?
<!-- /hints -->
