Để quay hay kéo giãn một bức ảnh, thư viện không đẩy từng điểm ảnh tới chỗ mới của nó: làm vậy thì ảnh kết quả sẽ có những lỗ hổng. Thay vào đó, nó đi qua từng điểm ảnh của kết quả và hỏi: bạn **đến từ đâu**? Vì thế, để biến dạng ảnh (warp) bằng một ánh xạ, bạn cần thêm một ánh xạ thứ hai, ánh xạ dẫn ngược về.

Không phải ánh xạ nào cũng có đường quay về. Hãy nhìn ba ánh xạ này. Ánh xạ thứ nhất làm chữ to ra. Ánh xạ thứ hai lật chữ như trong gương. Ánh xạ thứ ba ép cả mặt phẳng thành một đường thẳng: nhiều điểm rơi vào cùng một chỗ, nên không ánh xạ nào đưa được từng điểm về chỗ cũ.

![Ba ánh xạ trên chữ F: nét đứt là trước, màu tím là sau. Hình bình hành được tô màu là thứ mà ánh xạ tạo ra từ ô vuông đơn vị, còn hai mũi tên là hai cột của ma trận.](figure:what_det_tells)

Chỉ cần một con số để phân biệt ba ánh xạ này: **định thức (determinant)**. Nó cho biết ánh xạ nhân diện tích lên bao nhiêu lần, và có lật hình hay không. Mục tiêu của bài này là nhìn vào con số đó mà biết ánh xạ làm gì với bức ảnh và có đường quay về hay không, rồi tự viết ra đường quay về ấy, tức **ma trận nghịch đảo (inverse)**.

Bạn cần biết [ma trận của các phép quay, kéo giãn và lật](concept:plane-transformations), như trong *Rotation, Scale, Shear, Mirror*, [tích của hai ma trận](concept:matrix-multiplication), như trong *Order of Composition*, cùng [tích có hướng (cross product)](concept:cross-product) và diện tích có dấu của *Normals, Areas and Lines Through Points*. Bạn tính bằng bút chì và giấy rồi gõ đáp số vào một biểu mẫu; mỗi lượt làm bài nhận những con số khác. Đáp số là số nguyên, phân số có mẫu nhỏ, và có một lần là bội của $\pi$.

Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó.
