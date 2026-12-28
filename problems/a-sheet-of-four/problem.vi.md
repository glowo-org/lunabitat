Một tiệm bán những tấm poster chỉ có một từ: SUMMER (mùa hè) để treo ở ban công, COFFEE (cà phê) để treo trong bếp. Ảnh trên poster do một **chương trình tạo ảnh (image generator)** làm ra: nó biến một câu thành một bức ảnh.

Một số chương trình tạo ảnh vẽ giỏi nhưng hay viết sai chính tả. Vì vậy tiệm xem từng ảnh trước khi in. Một ảnh là **ảnh đạt (good)** nếu từ trên đó được viết đúng chính tả. Nếu không, nó là **ảnh hỏng (bad)**, và chương trình phải tạo một ảnh khác.

![Hai khách muốn cùng một tấm poster. Với khách thứ nhất, ngay ảnh đầu tiên đã đạt. Với khách thứ hai, đến ảnh thứ năm mới đạt.](figure:two_customers)

Cả hai khách đặt cùng một từ, và ảnh của họ do cùng một chương trình tạo ra. Một người gặp may, người kia thì không. Nhưng ảnh nào cũng tốn tiền, và tiệm phải báo giá trước khi biết ai sẽ gặp may.

Mục tiêu của bài này là nói được phải tạo bao nhiêu ảnh thì mới có một ảnh đạt, và như vậy tốn bao nhiêu tiền.

Bạn gặp lại câu hỏi này ở mọi mô hình sinh (generative model). Chương trình tạo ảnh và mô hình ngôn ngữ đều rút câu trả lời một cách ngẫu nhiên, nên người ta thường tạo vài kết quả rồi giữ lại một kết quả tốt. Bao nhiêu thì đủ, và chúng có đáng số tiền bỏ ra không?

Bạn cần biết [tích dọc theo một đường đi](concept:conditional-probability) từ *One Token at a Time*, và cần biết **độc lập (independent)** nghĩa là gì, từ *When Both Cameras Miss*. Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận một chương trình tạo ảnh khác.

**Xác suất (probability)** là một số từ 0 đến 1. Bạn có thể gõ phép tính thay cho kết quả, như `3*0.5^2`, hoặc gõ phân số như `3/8`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
