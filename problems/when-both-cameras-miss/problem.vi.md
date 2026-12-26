Hai camera cùng theo dõi một lối sang đường. Khi một trong hai camera thấy người đi bộ, một chiếc đèn báo cho các xe. Camera nào cũng bỏ sót một số người, và vì thế mới cần hai camera: khi một camera bỏ sót ai đó, camera kia vẫn có thể thấy người ấy. Đèn chỉ không báo khi **cả hai** cùng bỏ sót một người.

Chuyện đó xảy ra thường xuyên đến mức nào? Giả sử cứ 100 người đi bộ thì mỗi camera bỏ sót 10 người. Có thể bạn sẽ nhân: 10% của 10% là 1%, vậy cả hai chỉ cùng bỏ sót 1 trong 100 người. Có thêm camera thứ ba thì chỉ còn 1 trong 1 000 người. Như thế, vài camera rẻ tiền là đủ để lối sang đường nào cũng an toàn.

![100 người đi bộ ở mỗi lối sang đường. Cam: chỉ camera A bỏ sót. Xanh dương: chỉ camera B bỏ sót. Tím: cả hai bỏ sót.](figure:two_crossings)

Ở cả hai lối sang đường này, mỗi camera bỏ sót 10 trong 100 người đi bộ. Ở lối bên trái, cả hai cùng bỏ sót 1 người, đúng như phép nhân cho biết. Ở lối bên phải, cả hai cùng bỏ sót 8 người. Vậy chỉ hai tỉ lệ bỏ sót thì chưa cho bạn biết đèn không báo thường xuyên đến mức nào. Bạn còn phải biết thêm điều gì? Và vì sao hai camera lại bỏ sót cùng những người đó?

Mục tiêu của bài này là tìm ra khi nào bạn được nhân xác suất của hai lần thất bại với nhau, và khi không được nhân thì điều gì làm hai thiết bị cùng thất bại một lúc.

Bạn gặp câu hỏi này ở mọi nơi mà một thiết bị phải bắt được những gì thiết bị khác bỏ sót. Xe tự lái có nhiều loại cảm biến cũng vì lý do đó. Và đôi khi nhiều mạng cùng xem một bức ảnh rồi bỏ phiếu, để mạng này có thể sửa lỗi cho mạng kia.

Bạn cần biết [xác suất có điều kiện (conditional probability)](concept:conditional-probability) từ *One Token at a Time* và [quy tắc Bayes (Bayes' rule)](concept:bayes-rule) từ *What a Flag Is Worth*. Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những con số khác.

Một xác suất là một số từ 0 đến 1. Gõ phân số như `3/20`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
