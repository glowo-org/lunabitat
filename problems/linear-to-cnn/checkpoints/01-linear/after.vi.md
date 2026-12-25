## Mỗi lớp một mẫu

Hãy quay lại trang trước và nhìn hình vẽ các trọng số của bạn: cột $k$ của $W$, vẽ thành một ảnh 20×20. Đó là tất cả những gì bộ phân loại biết về lớp $k$: một **mẫu (template)**. Điểm số là tổng các tích của từng điểm ảnh với trọng số cùng vị trí trong mẫu, cộng với bias. Nét vẽ rơi vào chỗ sáng của mẫu thì điểm số tăng, rơi vào chỗ tối thì điểm số giảm.

![Một ví dụ nhỏ, với các trọng số đặt bằng tay cho lớp "dấu nhân". Các nhánh của dấu cộng rơi vào những trọng số âm.](figure:template)

Các mẫu này không phải là ký hiệu trung bình. Hãy tìm mẫu của dấu nhân trong các hình của bạn: nó tối ở bốn chỗ mà các nhánh của dấu cộng sẽ đi qua. Hạ gradient (gradient descent) không học xem mỗi ký hiệu trông thế nào, nó học điều phân biệt ký hiệu đó với chín ký hiệu còn lại. Nếu thay vào đó bạn chọn lớp có ảnh trung bình gần nhất, cũng là mỗi lớp một mẫu, thì chỉ đúng hơn 80% một chút.

## Mỗi trọng số gắn với một điểm ảnh

Mỗi trọng số trong 4000 trọng số nói một điều kiểu như "có nét vẽ *ở đây* thì nhiều khả năng là dấu cộng". Điều đó chỉ có giá trị vì trong cả 3000 ảnh huấn luyện, *ở đây* luôn là cùng một phần của ký hiệu. Khi ký hiệu dời đi chỗ khác, nó còn giá trị gì?
