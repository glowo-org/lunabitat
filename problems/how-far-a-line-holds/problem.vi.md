Một chương trình tạo ảnh bắt đầu từ một ảnh chỉ toàn nhiễu, rồi khử nhiễu dần qua từng bước. Phần chương trình thực hiện các bước đó gọi là **bộ lấy mẫu (sampler)**. Hãy đi theo một điểm ảnh trên chặng đường này. Khi nhiễu giảm, giá trị xám của nó đi theo một đường cong.

Bộ lấy mẫu không thấy đường cong này. Nó đứng tại một điểm của đường cong, và ở đó nó chỉ biết giá trị xám và độ dốc (slope). Vì vậy nó cứ đi thẳng, theo một đường thẳng, tới mức nhiễu (noise level) tiếp theo.

![Một điểm ảnh. Xanh dương: đường cong mà nó phải đi theo. Cam: một bộ lấy mẫu khử hết nhiễu trong hai bước dài.](figure:straight_steps)

Với nhiều bước ngắn, bộ lấy mẫu đi sát đường cong. Nhưng cứ mỗi bước lại phải chạy một mạng lớn một lần, nên người ta muốn ít bước, và bước dài. Bước càng dài thì đường cong đã uốn ra càng xa đường thẳng. Một parabol theo được đường cong lâu hơn một chút, vì nó cũng uốn cong. Nhưng đi thêm một đoạn nữa thì nó cũng sai.

Mục tiêu của bài này là thay một đường cong, ở gần một điểm, bằng một đường thẳng hoặc một parabol, và biết được ra xa điểm đó đến đâu thì bạn vẫn còn tin được nó.

Các chương trình làm việc này thường xuyên, ở bất cứ đâu mà đường cong chưa biết hoặc quá tốn kém để đi theo. Và đôi khi, chính khoảng hở nhỏ giữa một đường cong và đường thẳng của nó lại là con số mà người ta cần. Trong học tăng cường (reinforcement learning) cho mô hình lớn, một khoảng hở như vậy cho biết việc huấn luyện đã đưa mô hình đi xa bao nhiêu.

Bạn cần biết [tiếp tuyến (tangent)](concept:derivative-as-slope), như trong *Contrast Is a Slope*, và [các quy tắc đạo hàm (differentiation rules)](concept:differentiation-rules), như trong *What One Pixel Costs*. Bạn cũng cần [$e^x$](concept:exponentials-and-sigmoid), như trong *Sure and Wrong*. Phần lớn bài này làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi bạn gõ các con số vào một biểu mẫu. Ngoài ra còn có một hàm ngắn cần viết bằng numpy. Mỗi lượt làm bài nhận một điểm ảnh khác.

Giá trị xám đi từ 0 (đen) đến 255 (trắng). Ở đây nó không nhất thiết là số nguyên: 200.4 nằm giữa 200 và 201, và bạn cứ gõ đúng như vậy. Gõ phân số như `7/3` và căn bậc hai như `sqrt(2/3)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
