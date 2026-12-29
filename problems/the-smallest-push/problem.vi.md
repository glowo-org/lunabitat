Một mạng nơ-ron (neural network) nhìn một bức ảnh và tính ra một con số, gọi là **điểm số (score)** $z$. Trên 0, nó nói "biển báo dừng". Dưới 0, nó nói "không có biển báo dừng".

![Hai bức ảnh, và cùng một mạng nói gì về chúng.](figure:same_sign)

Với bạn, hai bức ảnh giống hệt nhau. Nhưng bức thứ hai được tạo ra từ bức thứ nhất: nhiều điểm ảnh (pixel) của nó sáng hơn hoặc tối hơn một chút. Không mức xám nào thay đổi quá 0.02, trong đó 0 là đen và 1 là trắng. Bạn không nhìn ra, vậy mà mạng lại nói khác đi.

Phần lớn những thay đổi nhỏ cỡ này không làm câu trả lời thay đổi. Thay đổi này thì đã được chọn. Người chọn nó phải biết điểm ảnh nào ảnh hưởng đến mạng, và ảnh hưởng nhiều đến đâu.

Mục tiêu của bài này là tìm thay đổi nhỏ nhất của một bức ảnh mà làm mạng nói khác đi, bằng cách hỏi từng điểm ảnh xem nó ảnh hưởng nhiều đến đâu.

Một bức ảnh bị thay đổi như vậy gọi là một **ví dụ đối kháng (adversarial example)**. Ví dụ nào đánh lừa được một mạng thì thường cũng đánh lừa được những mạng khác. Một chiếc xe biết đọc biển báo thì không được để bị lừa dễ như thế. Vì vậy, những người xây dựng mạng muốn biết một thay đổi như vậy có thể nhỏ đến đâu: nó càng nhỏ, bạn càng khó tin vào mạng.

Bạn cần hiểu [đạo hàm (derivative)](concept:derivative-as-slope) là một độ dốc, như trong *Contrast Is a Slope*, và cần biết [các quy tắc đạo hàm (differentiation rules)](concept:differentiation-rules), như trong *What One Pixel Costs*. Từ đại số tuyến tính, bạn cần độ dài của một mũi tên và [tích vô hướng (dot product)](concept:dot-product). Bạn làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận một bức ảnh khác.

Mọi bức ảnh ở đây đều là ảnh xám. Một mức xám là một con số từ 0 (đen) đến 1 (trắng), nên số lớn hơn là mức xám sáng hơn. Gõ phân số như `7/3`, hoặc một phép tính như `2/7 - 0.1`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân. Trang nào cần nhiều chữ số hơn thì sẽ nói rõ.
