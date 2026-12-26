Các chương trình tạo ảnh (image generator) làm ra những bức ảnh trông như ảnh chụp. Một trang web nơi mọi người chia sẻ ảnh chụp muốn biết trong những ảnh được đăng lên, ảnh nào là ảnh thật. Những người gom ảnh chụp để huấn luyện một mô hình mới cũng vậy. Để làm việc đó, có những chương trình xem một bức ảnh rồi đoán. Ở đây, một chương trình như thế gọi là **bộ lọc (filter)**: khi nghĩ rằng một bức ảnh do AI tạo, nó gắn một cái **cờ (flag)** lên ảnh đó. Đừng nhầm với bộ lọc của phép tích chập (convolution): bộ lọc ở đây chỉ là một chương trình đoán.

Bộ lọc nào cũng có lúc sai, nên những người làm ra nó phải thử nó. Giả sử họ đưa cho nó những ảnh do AI tạo, và cứ 100 ảnh thì 87 ảnh bị gắn cờ. Bây giờ trước mặt bạn là một bức ảnh có cờ. Khả năng bức ảnh này do AI tạo là bao nhiêu?

Phép thử bắt đầu từ một ảnh do AI tạo và hỏi về cờ. Còn bạn bắt đầu từ cờ và hỏi về bức ảnh.

Lần nào bạn thấy một **dấu hiệu (sign)** mà không thấy **nguyên nhân (cause)** của nó thì cũng như vậy. Báo động của một máy dò là một dấu hiệu. Nhãn (label) trong một tập dữ liệu cũng thế: dưới một bức ảnh ghi "cáo", nhưng người viết nhãn có thể đã nhầm. Các mạng học từ những nhãn như vậy, và con người hành động theo những báo động như vậy.

![Hai dấu hiệu, mỗi dấu hiệu đi với nguyên nhân của nó. Xám: điều người ta đã đếm được. Xanh lá: điều bạn muốn biết.](figure:two_directions)

Mục tiêu của bài này là nói được một dấu hiệu đáng tin đến đâu. Một phép thử cho biết dấu hiệu hay xuất hiện đến mức nào khi có nguyên nhân của nó. Bạn đi theo chiều ngược lại, và tìm xem nguyên nhân có khả năng bao nhiêu khi dấu hiệu xuất hiện.

Bạn cần biết [xác suất có điều kiện (conditional probability)](concept:conditional-probability) và tích dọc theo một đường đi, cả hai đều có trong *One Token at a Time*. Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những con số khác.

Một xác suất là một số từ 0 đến 1: 7% là số 0.07. Gõ phân số như `3/8`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân. Số lớn thì gõ liền, không có dấu cách hay dấu phẩy: `1250`.
