Để xoay hay kéo giãn một bức ảnh, thư viện không đẩy từng pixel của ảnh tới chỗ mới của nó: làm vậy sẽ để lại lỗ hổng trong kết quả. Thay vào đó, nó đi qua từng pixel của kết quả và hỏi từng pixel: bạn **đến từ đâu**? *Affine Warp* làm đúng như vậy. Nên để biến dạng một ảnh (warp) bằng một ánh xạ, bạn cần một ánh xạ thứ hai, ánh xạ dẫn ngược về.

Không phải ánh xạ nào cũng có đường quay về. Hãy nhìn ba ánh xạ dưới đây. Ánh xạ thứ nhất làm chữ to ra. Ánh xạ thứ hai lật nó như trong gương. Ánh xạ thứ ba ép cả mặt phẳng thành một đường thẳng: nhiều điểm rơi vào cùng một chỗ, nên không ánh xạ nào đưa được từng điểm trở về.

![Ba ánh xạ trên chữ F: nét đứt là trước, màu tím là sau. Mũi tên xanh dương và cam là các cột của mỗi ma trận. Hình bình hành được tô màu là thứ mà ánh xạ tạo ra từ ô vuông đơn vị: xanh dương khi chữ vẫn đọc được bình thường, đỏ khi nó bị lật. Ánh xạ thứ ba không để lại hình bình hành nào, chỉ còn một đường thẳng.](figure:what_det_tells)

Một con số phân biệt được ba ánh xạ này. Nó cho biết ánh xạ nhân diện tích lên bao nhiêu lần, và có lật hình hay không. Đó là **định thức (determinant)**. Bài này nói về con số đó và về đường quay về, tức **ma trận nghịch đảo (inverse)**.

Bạn cần các ma trận của *Rotation, Scale, Shear, Mirror*, phép nhân của *Order of Composition*, và tích có hướng (cross product) cùng diện tích có dấu của *Normals, Areas and Lines Through Points*. *Three Matches, One Affine Map* còn để lại một con số chưa giải thích; ở đây bạn sẽ biết nó có nghĩa gì. Bạn làm mọi thứ bằng tay: bạn gõ số, vectơ và ma trận vào một biểu mẫu, và mỗi lần làm bài bạn nhận được những con số khác.

Vectơ được viết thành cột, và ma trận tác động lên vectơ đứng bên phải nó. Khi một đáp án phụ thuộc vào chiều của các trục, hay vào thứ tự của một số điểm, trang sẽ nói rõ. Bút chì và giấy là đủ: đáp án là số nguyên, phân số có mẫu nhỏ, và có một lần là bội của $\pi$.
