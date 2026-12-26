Một mạng đã huấn luyện xong thì biết rất nhiều điều, và người ta thường muốn dạy nó thêm một điều nữa. Huấn luyện lại toàn bộ thì chậm và tốn kém, vì một mạng lớn có hàng triệu hay hàng tỉ con số phải thay đổi, gọi là các **trọng số (weight)** của nó. Vì vậy người ta **đóng băng (freeze)** phần lớn trọng số: chúng giữ nguyên, và chỉ một số ít còn được thay đổi.

Bài này đẩy việc đó đến tận cùng: mọi trọng số của một mạng đều bị đóng băng, chỉ trừ một. Nó tên là $w$, và bạn vặn nó lên xuống được như một cái núm.

![Một mạng nhỏ. Mỗi đường là một trọng số. Đường đậm là $w$, mọi đường khác đều bị đóng băng.](figure:one_weight)

Giờ chỉ một con số quyết định mạng làm tốt đến đâu, và **mất mát (loss)** của nó lớn bao nhiêu. Mất mát cho biết các câu trả lời tệ đến đâu: nhỏ là tốt, lớn là tệ. Điều gì xảy ra khi bạn vặn $w$ một chút?

Đây là **bài kiểm tra cuối khối** (gate) của khối *Derivatives of one variable*, khối đầu tiên của lộ trình giải tích. Mục tiêu của bài là cho biết bạn đã tự nói được việc vặn riêng trọng số này gây ra điều gì mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết đạo hàm (derivative) rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một trọng số $w$. Mỗi trang nói những gì đã biết về mạng lần này, và mỗi lượt làm bài nhận những con số khác. Một **lần vặn (turn)** là một thay đổi của $w$, kèm dấu: sau lần vặn $-0.7$, trọng số giảm đi $0.7$.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một trọng số mới.

Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn. Logarit ở đây là logarit tự nhiên (natural logarithm), $\ln$. Gõ phân số như `7/3`; gõ `sqrt(2/3)` và `ln(3)/2` cũng được. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
