Một **đề thi (test)** cho mô hình ngôn ngữ (language model) là một danh sách câu hỏi đã có sẵn đáp án. Tỉ lệ câu hỏi mà một mô hình trả lời đúng là **điểm (score)** của nó, và người ta so sánh các mô hình bằng điểm.

Mô hình ngôn ngữ được huấn luyện trên một lượng văn bản khổng lồ, và nhiều văn bản trong đó lấy từ web. Nhưng nhiều đề thi cũng có trên web, kèm cả đáp án. Vậy một số câu hỏi của đề có thể nằm ngay trong những văn bản mà mô hình đã học. Ta nói rằng một câu hỏi như thế **đã bị lộ (leaked)**: có thể mô hình đã thấy đáp án của nó từ trước. Nếu mô hình trả lời đúng, nó tự tìm ra đáp án, hay chỉ nhớ lại?

![Câu hỏi thứ hai của đề này đã bị lộ: nó cũng có trong văn bản huấn luyện ở bên trái.](figure:leak)

Đây là **bài kiểm tra cuối khối** (gate) của khối *Events and conditional probability*, khối đầu tiên của lộ trình xác suất. Mục tiêu của bài là cho biết bạn đã tự đánh giá được điểm trên một đề như vậy đáng tin đến đâu mà không cần trợ giúp hay chưa. Vì thế các checkpoint không kèm lời giải thích nào. Nếu đã biết xác suất có điều kiện (conditional probability) rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một đề thi và hai mô hình, A và B. Cả hai được huấn luyện trên cùng những văn bản, nên một câu hỏi đã bị lộ thì bị lộ với cả hai. Câu hỏi không bị lộ gọi là câu hỏi **sạch (clean)**. Mỗi lượt làm bài nhận những con số khác.

Khi câu trả lời của bạn không đạt, checkpoint đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một đề thi mới.

Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn. Mỗi đáp án là một số từ 0 đến 1, không phải phần trăm. Gõ phân số như `4/7`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
