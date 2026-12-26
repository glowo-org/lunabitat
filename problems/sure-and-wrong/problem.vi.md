Hãy nhìn một mạng chỉ trả lời một câu hỏi về mỗi bức ảnh: trong ảnh có chim không? Mạng tính ra một con số, gọi là **điểm số (score)** $z$. Điểm số cao nghĩa là "có chim", điểm số thấp nghĩa là "không có chim", còn với điểm số 0 thì mạng không biết. Sau đó, một đường cong tên là **sigmoid** biến điểm số thành một xác suất $p$: mạng tin chắc đến đâu rằng trong ảnh có chim.

![Mạng nói gì về ba bức ảnh: điểm số (cam) và xác suất có chim (xanh dương). Với ảnh thứ ba, nó chắc chắn, và nó sai.](figure:three_photos)

Hãy nhìn ảnh thứ ba. Con chim treo ngược dưới cành cây, và mạng gần như chắc chắn là không có chim. Đây là bức ảnh có nhiều điều để học nhất. Khi huấn luyện, mỗi câu trả lời phải chịu một cái giá, gọi là **mất mát (loss)**: nhỏ khi câu trả lời tốt, lớn khi câu trả lời tệ. Độ dốc (slope) của mất mát cho biết bức ảnh kéo điểm số của nó về chỗ tốt hơn mạnh đến đâu.

Việc này có thể hỏng theo hai cách. Với một hàm mất mát trông có vẻ hợp lý, ảnh thứ ba gần như không kéo gì cả. Với một hàm khác, một chương trình viết không cẩn thận in ra `inf` khi điểm số lệch quá xa, và sau đó cả mạng có thể hỏng.

Mục tiêu của bài này là tìm ra, bằng những con số chính xác, một điểm số sai nặng phải trả giá bao nhiêu, và cái giá đó kéo điểm số trở lại mạnh đến đâu, kể cả ở chỗ mà một chương trình viết không cẩn thận in ra `inf`.

Nhiều mạng kết thúc bằng một điểm số như vậy. Nhiều bộ phát hiện (detector) cho mỗi hộp (box) một điểm số, để nói trong hộp có vật nào không. Trong học tăng cường (reinforcement learning) cho mô hình lớn, một mô hình phần thưởng (reward model) học xem trong hai câu trả lời, người ta thích câu nào hơn, và ở đó hàm sigmoid nhận hiệu của hai điểm số.

Bạn cần biết [các quy tắc đạo hàm (differentiation rules)](concept:differentiation-rules), như trong *What One Pixel Costs*: nhất là quy tắc cho luỹ thừa, và cho một hàm nằm trong một hàm khác. Những gì bạn cần về $e^x$ và logarit đều có trên các trang. Bạn làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những bức ảnh khác.

Logarit ở đây luôn là logarit tự nhiên (natural logarithm), $\ln$, mà trong code gọi là `log`. Gõ phân số như `7/20`; gõ `ln(7/20)` và `exp(-2)` cũng được. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
