## Kích thước (shape) cho biết cái gì đi vào và cái gì đi ra

$$
P = {{ P | tex }}
$$

$P$ có **ba cột**, mỗi cột ứng với một toạ độ đi vào: đó là những nơi ba vectơ cơ sở của không gian được vẽ. Nó có **hai hàng**, mỗi hàng ứng với một toạ độ đi ra. Ma trận nào cũng vậy: một ma trận có $m$ hàng và $n$ cột nhận vectơ có $n$ phần tử và cho ra vectơ có $m$ phần tử.

Đỉnh của bạn là ${{ corner_on_basis }}$. Gọi các cột của $P$ là $p_1$, $p_2$ và $p_3$. Hình vẽ giữ nguyên đường đi và thay các mũi tên:

$$
{{ corner_on_basis | replace("e_", "p_") }} = {{ corner_on_columns }} = {{ drawn | tex }}
$$

![Trái: đường đi tới đỉnh xa trong không gian, dọc theo ba cạnh của hộp. Phải: cũng đường đi đó trên giấy, dọc theo ba cột của $P$, và cả chiếc hộp trong hình vẽ của bạn.](figure:box_drawn)

Nếu viết ba điểm rơi thành hàng, bạn được

$$
{{ P_rows | tex }}
$$

Ma trận này nhận hai số và cho ra ba số: nó là một ánh xạ từ tờ giấy vào không gian. Ở checkpoint 2, lỗi này rất khó thấy. Ở đây, kích thước của ma trận để lộ nó ra.

Một máy ảnh nhìn một vật nhỏ từ rất xa cũng vẽ vật đó gần như thế này. Thị giác máy tính mô tả một máy ảnh như vậy bằng một ma trận hai hàng ba cột, cộng thêm một phép dịch. Các cột cho biết một bước dọc theo mỗi trục của cảnh hiện ra ở đâu trong ảnh.

Vì vậy, với ma trận nào bạn cũng hãy hỏi: các vectơ cơ sở rơi tới đâu? Cũng câu hỏi đó cho bạn ma trận của một phép quay (rotation), một phép đối xứng gương (reflection) hay một phép trượt (shear) của mặt phẳng. Mỗi ma trận này có hai hàng và hai cột, và bạn không phải nhớ công thức nào: *Rotation, Scale, Shear, Mirror* tìm ra chúng theo đúng cách này.
