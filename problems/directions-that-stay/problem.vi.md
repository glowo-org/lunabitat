Hai khung hình của một video cho thấy cùng một bức tường, cách nhau một chút thời gian. Máy ảnh đã di chuyển, nên hình ảnh thay đổi một chút. Với một mảnh ảnh (patch) nhỏ, bộ theo dõi (tracker) ghi thay đổi đó thành một **phép biến dạng (warp)**, tức một ma trận 2x2 $A$: mũi tên $x$ vẽ trên mảnh ảnh ở khung hình thứ nhất trở thành mũi tên $Ax$ ở khung hình thứ hai.

![Một ánh xạ và năm mũi tên, trước khi áp dụng ánh xạ (nét đứt hoặc mờ) và sau đó.](figure:stay_or_turn)

Hãy nhìn xem một ánh xạ (map) như vậy làm gì với năm mũi tên. Ở bên trái, ba mũi tên bị quay đi: sau đó mỗi mũi tên chỉ theo một hướng khác. Ở bên phải, hai mũi tên vẫn nằm trên đường thẳng của mình. Một mũi tên dài ra gấp hai lần rưỡi, mũi tên kia giữ nguyên độ dài.

Dọc theo những hướng được giữ nguyên, một ánh xạ rất dễ đọc. *Same Map, Other Axes* kẻ một lưới dọc theo hai hướng như vậy, và trên lưới đó ánh xạ chỉ là một phép kéo giãn dọc theo mỗi hướng. Lần đó, hai hướng được cho sẵn. Còn nhìn vào ma trận thì không thấy chúng: bốn con số của nó trông như bốn con số bất kỳ.

Mục tiêu của bài này là tìm ra những hướng mà ánh xạ giữ nguyên, chỉ từ ma trận. Khi đã có chúng, bạn chỉ cần vài từ là nói được ánh xạ làm gì: với một phép biến dạng thì đó là hai phép kéo giãn, với một máy ảnh đang quay thì đó là một trục.

Bạn cần biết [định thức (determinant)](concept:matrix-inverse) của ma trận 2x2, như trong *Undoing a Warp*, [không gian null (null space)](concept:null-space) của một ma trận, như trong *None, One or a Line of Them*, và ma trận của một [phép quay của mặt phẳng](concept:plane-transformations), như trong *Rotation, Scale, Shear, Mirror*. Bạn gõ các số và vectơ vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Các phép biến dạng ở đây mạnh hơn trong thực tế nhiều, để bạn tính tay được với các số nguyên nhỏ.

Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó. Một **hướng (direction)** ở đây là cả một đường thẳng đi qua gốc toạ độ: một mũi tên và mọi bội của nó, kể cả các bội âm. Gõ phân số như `3/4`.
