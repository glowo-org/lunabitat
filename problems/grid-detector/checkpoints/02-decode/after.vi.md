## Mỗi ô trả lời so với chính nó

Không ô nào cho bạn biết nó nằm ở đâu. Nó chỉ nói "cách cạnh trên của tôi 0.25 chiều cao ô", rồi hàm giải mã (decoder) của bạn cộng thêm hàng $i$ và cột $j$. Phép tích chập (convolution) dùng cùng những trọng số ở mọi ô, nên nó mô tả được những gì nằm quanh một ô, nhưng không thể biết đó là ô *nào*. Bỏ $i$ và $j$ đi thì mọi hộp đều rơi vào ô trên cùng bên trái: điểm của hàm giải mã mẫu trên test mẫu giảm từ 0.929 xuống 0.000.

Kích thước cũng là tương đối, so với anchor. Sai 0.1 ở $t_w$ nghĩa là hộp rộng hơn 10%, dù ký hiệu rộng 12 hay 40 điểm ảnh, và IoU cũng tính sai số theo tỉ lệ như vậy.

Vì mỗi ô chỉ trả lời cho chính nó, số ký hiệu không còn quan trọng nữa. Không có ký hiệu nào: mọi ô đều nói không. Sáu ký hiệu: sáu ô nói có, và nếu là hai mươi thì cũng vậy. Nếu ở mỗi ảnh chỉ giữ lại ô tốt nhất, tức là tất cả những gì một mạng chỉ có một hộp làm được, thì điểm là 0.280.

## Nhiều ô, một ký hiệu

Test mẫu có 661 ký hiệu và 2996 ô có objectness trên một nửa: mỗi ký hiệu hơn bốn ô. Chỉ một phát hiện lấy được ký hiệu. Mọi phát hiện còn lại đều là dương tính giả, mà điểm tin cậy lại cao.

![Một ví dụ nhỏ. Ba ô cùng báo một ký hiệu, mỗi ô có tâm nằm trong chính nó và một điểm tin cậy. NMS giữ hộp có điểm cao nhất và bỏ hai hộp chồng lên nó.](figure:three_answers)

- Không có NMS, điểm là 0.728.
- Có NMS với ngưỡng IoU 0.5, điểm là 0.929.

NMS không phải thứ học được. Nó là một quy tắc áp lên đầu ra của mạng.

## Tiếp theo

Lần này mọi con số đều được đưa sẵn cho bạn. Trong một mô hình phát hiện thật, cả 1440 số của mỗi ảnh đều do mạng tính ra, và phải có gì đó dạy cho 144 ô biết khi nào thì nói có.
