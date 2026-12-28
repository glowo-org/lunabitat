## Cắt thẳng qua các đường mức

Hãy nhìn điểm {{ show.worst }}, và đường mức (level line) đi qua nó. Ngay sát điểm này, đường mức gần như là đường thẳng. Đường mức của một mất mát nhỏ hơn một chút nằm sát bên nó, dù không được vẽ ra. Bạn muốn tới chỗ có mất mát (loss) nhỏ hơn bằng đường ngắn nhất. Đường đó cắt thẳng qua các đường mức, theo một góc vuông. Mọi đường khác đều dài hơn cho cùng một thay đổi của mất mát, nên kém dốc hơn.

![Xanh dương: hướng xuống nhanh nhất, vuông góc với đường mức. Cam: đường thẳng tới điểm thấp nhất.](figure:steepest_ways)

Trong *The Smallest Push*, gradient cũng vuông góc với đường mức, và nó chỉ về hướng mà điểm số tăng nhanh nhất. Với mất mát cũng vậy. Do đó, hướng xuống nhanh nhất là hướng ngược hẳn với gradient.

## Không phải về phía điểm thấp nhất

Lỗi hay gặp là xoay các mũi tên về phía điểm thấp nhất. Tại điểm {{ show.worst }}, hướng xanh dương và hướng cam lệch nhau {{ show.apart }}°. Cả hai đều đi xuống, nhưng ở đoạn đầu, hướng xanh dương dốc hơn.

Mà việc huấn luyện cũng không thể chọn hướng cam. Nó biết các độ dốc (slope) tại điểm nó đang đứng, và chúng không cho biết điểm thấp nhất nằm ở đâu. Chỉ khi các đường mức là những đường tròn thì hai hướng này mới trùng nhau ở mọi điểm.

## Tiếp theo

Bạn đã biết hướng của bước tiếp theo. Bước đó dài bao nhiêu?
