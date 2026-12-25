## Mỗi vị trí một câu trả lời đúng

Cũng từ 1000 ảnh đó, mạng ở checkpoint 1 được 0.002 điểm, còn mạng của bạn ít nhất 0.85. Ảnh có bốn ký hiệu thì có bốn câu trả lời đúng, và một mạng chỉ có một hộp phải đưa ra cả bốn cùng lúc. Còn mỗi ô chỉ bị hỏi về 8×8 điểm ảnh của chính nó, và với một ô thì chỉ có một câu trả lời đúng: ký hiệu này, hoặc không có gì.

![Bốn ký hiệu. Trái: trung bình của bốn hộp (cam) là một hộp chẳng chứa gì. Phải: bốn ô, mỗi ô trả lời cho một ký hiệu, còn các ô khác nói "ở đây không có gì".](figure:between_or_each)

## Một ô học, mọi ô cùng biết

Lưới vẫn tốt hơn ngay cả khi một hộp là đủ. Hãy huấn luyện lời giải mẫu của checkpoint này trên các ảnh của checkpoint 1, mỗi ảnh một ký hiệu, và ở mỗi ảnh kiểm tra chỉ giữ lại phát hiện tốt nhất:

- đúng, với IoU ít nhất 0.5: 97% số ảnh, so với 73% của mạng chỉ có một hộp;
- IoU ít nhất 0.75: 87%, so với 24%.

Các lớp tuyến tính (linear layer) ở checkpoint 1 có hơn một triệu trọng số, mỗi trọng số gắn với một vị trí của bản đồ. Ở đây, lớp cuối là một phép tích chập (convolution) 1×1 với 1290 trọng số, dùng chung cho mọi ô, nên một ký hiệu xuất hiện ở một ô là bài học cho tất cả các ô.

Điều đó chỉ được vì mỗi ô trả lời so với chính nó. Nếu bắt các ô trả lời tâm theo toạ độ của cả ảnh, tính theo tỉ lệ so với 96 điểm ảnh, thì vẫn mạng đó chỉ được 0.018 điểm. Cùng những trọng số ở mọi ô thì không thể cho ra một con số phụ thuộc vào việc đó là ô nào.

## Lần này, NMS gần như không cần

Bỏ NMS khỏi lời giải mẫu, điểm trên test mẫu giảm từ 0.947 xuống 0.941, ít hơn cả chênh lệch giữa hai lần chạy của cùng một đoạn mã. Ở checkpoint 2, cũng bước đó đáng giá 0.2. Điều khác đi là cách huấn luyện: với mỗi ký hiệu, bạn dạy đúng một ô nói có, còn các ô bên cạnh nói không. Ô bên cạnh nào vẫn báo thì báo với điểm tin cậy thấp, đứng gần cuối bảng xếp hạng, nơi một dương tính giả hầu như không gây hại. Mô hình nào huấn luyện nhiều ô cho mỗi vật thì phải dựa vào NMS.

Mạng của bạn gần nhất với **YOLOv2** (2017): ô chứa tâm của một vật chịu trách nhiệm cho vật đó, tâm là một độ lệch trong ô tính qua sigmoid, và kích thước là $e^{t}$ nhân với một anchor. YOLOv2 có nhiều anchor ở mỗi ô, để một ô có thể trả lời cho những vật có hình dạng khác nhau.
