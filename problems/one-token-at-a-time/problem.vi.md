Hãy nhờ một **mô hình ngôn ngữ (language model)** viết một câu: nó viết từng mẩu nhỏ một. Mỗi mẩu như thế gọi là một **token**: một từ, hoặc một phần của từ. Trong bài này mỗi token là trọn một từ, nên từ đây ta chỉ nói "từ".

Trước mỗi từ, mô hình đọc phần đã viết và lập một bảng. Với mỗi từ mà nó biết, bảng cho khả năng từ đó là từ tiếp theo. Một từ được rút ngẫu nhiên theo các khả năng này và nối vào câu. Rồi mô hình lập một bảng mới, cho vị trí tiếp theo.

![Một mô hình viết ba từ sau "The robot" (con robot), và được "The robot picked up the" (con robot nhặt lên …). Mỗi bảng chỉ vẽ ba dòng có khả năng cao nhất; từ được rút có màu xanh lá. Từ đó không nhất thiết là từ có khả năng cao nhất.](figure:one_at_a_time)

Vậy mọi thứ mà mô hình có thể viết đều nằm trong các bảng của nó. Nhưng một dòng của bảng chỉ trả lời một câu hỏi nhỏ: riêng từ này có khả năng bao nhiêu? Người ta hỏi những câu lớn hơn. Khả năng mô hình nhắc tới một màu, hay nói điều gì đó thô lỗ, là bao nhiêu? Và chương trình rút từ thường gạch bỏ một số dòng trước, vì một từ bị cấm, hoặc vì khả năng của nó quá thấp. Khi đó các dòng còn lại cho bạn biết điều gì?

Mục tiêu của bài này là trả lời được mọi câu hỏi như thế: với bất cứ điều gì mà mô hình có thể viết, khả năng của nó là bao nhiêu, kể cả sau khi một số dòng đã bị gạch bỏ? Phần lớn công việc với mô hình ngôn ngữ dựa trên điều này: các từ được rút thế nào, các câu trả lời được chấm điểm thế nào, và việc huấn luyện làm cho một câu trả lời tốt dễ xuất hiện hơn thế nào.

Đây là bài đầu tiên về xác suất, và bạn chỉ cần biết phân số và phần trăm. Bạn tính bằng tay rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những bảng khác.

Một **xác suất (probability)** là một số từ 0 đến 1. Các bảng ghi phần trăm: 35% là số 0.35. Gõ phân số như `7/20`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
