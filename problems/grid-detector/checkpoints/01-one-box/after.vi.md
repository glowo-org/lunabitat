## Gọi tên thì dễ, vẽ hộp mới khó

Hãy quay lại trang trước và nhìn những ảnh tệ nhất của bạn. Lời giải mẫu gọi đúng tên ký hiệu trong cả 400 ảnh của test mẫu. Ảnh nào nó sai cũng là sai ở hộp: 73% số hộp đạt IoU 0.5, và chỉ 24% đạt 0.75. Mạng của bạn hẳn cũng gần như vậy.

Bạn đã gặp lý do trong *Locating Keypoints with a CNN*. Các lớp tích chập (convolution) tìm ra ký hiệu dù nó nằm ở đâu, nhưng các lớp tuyến tính (linear layer) lại có một trọng số riêng cho từng đặc trưng ở từng vị trí. Những gì chúng học được về một ký hiệu ở góc trên bên trái không cho biết gì về ký hiệu ở góc dưới bên phải, mà 1000 ảnh thì không đủ để mọi ký hiệu xuất hiện ở mọi nơi. Vì vậy hộp chỉ đúng một cách đại khái.

Ký hiệu nhỏ chịu thiệt nhất. Chia các ký hiệu kiểm tra thành hai nửa theo diện tích hộp: ở nửa lớn, 88% số hộp đạt IoU 0.5, ở nửa nhỏ chỉ 59%. Sai số tính bằng điểm ảnh ở hai nửa gần như nhau, nhưng IoU tính sai số đó theo tỉ lệ với hộp.

![Cùng một sai số, lệch sang phải 2 và xuống dưới 2 điểm ảnh, trên một hộp 12×12 và một hộp 40×40. Xanh lá: hộp thật. Cam: câu trả lời.](figure:same_error)

## Bốn con số

Mạng này còn một điểm không liên quan gì đến việc nó được huấn luyện tốt hay không. Lớp cuối của nó có bốn số cho hộp và năm điểm số cho lớp. Kích thước đó vừa đúng với những ảnh này, vì mỗi ảnh có đúng một ký hiệu.
