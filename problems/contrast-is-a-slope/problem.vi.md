Nhiều trình chỉnh sửa ảnh có một bảng điều khiển tên là *Curves*. Với mỗi mức xám của ảnh gốc, đường cong trong đó cho biết bạn sẽ thấy mức xám nào trên màn hình. Nó gọi là **đường cong tông màu (tone curve)**. Uốn nó lên trên, và cả bức ảnh sáng lên.

![Một bức ảnh trước và sau khi qua một đường cong tông màu. Cam: các mức xám của những tấm ván (trái) và của bầu trời cùng mây (phải) trong ảnh gốc. Tím: những gì đường cong biến chúng thành trên màn hình. Hai dải cam rộng bằng nhau. Hai dải tím thì không.](figure:door_and_sky)

Hãy nhìn cánh cửa trong bóng râm, và nhìn những đám mây. Trong ảnh gốc, các tấm ván của cánh cửa chênh nhau một lượng nhỏ, đúng bằng lượng mà mây chênh với bầu trời. Trên màn hình, các tấm ván hiện rõ, còn mây gần như biến mất. Đường cong làm mọi mức xám sáng lên. Nhưng những mức xám vốn gần nhau thì không còn cách nhau như trước: đường cong kéo một số ra xa nhau, và ép một số khác lại gần nhau hơn.

Mục tiêu của bài này là nói được, với bất kỳ mức xám nào của ảnh, đường cong tông màu làm gì với một chênh lệch nhỏ ở đó: nó kéo hai mức xám gần nhau ra xa nhau bao nhiêu, hay ép chúng lại bao nhiêu. Một con số cho biết điều đó: **độ dốc (slope)** của đường cong tại mức xám ấy.

Thị giác máy tính làm việc với những chênh lệch nhỏ như vậy. Một cạnh (edge), một góc (corner) hay một vân bề mặt (texture) là nơi các điểm ảnh cạnh nhau có giá trị khác nhau. Các mạng thường được huấn luyện trên những bức ảnh đã bị cố ý đổi tông màu. Ở chỗ đường cong quá phẳng, một cạnh cũng gần như biến mất đối với chúng.

Câu hỏi đằng sau không chỉ là chuyện ảnh: khi đầu vào thay đổi một chút, đầu ra thay đổi bao nhiêu? Giải tích bắt đầu từ câu hỏi này, và việc huấn luyện mọi mạng cũng vậy.

Đây là bài đầu tiên về giải tích, và bạn chỉ cần đại số ở trường: phân số, và nhân phá ngoặc. Bạn làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận một đường cong khác.

Một mức xám là một con số, và số lớn hơn là mức xám sáng hơn. Mỗi trang cho biết số nào là đen và số nào là trắng. Gõ phân số như `7/3`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
