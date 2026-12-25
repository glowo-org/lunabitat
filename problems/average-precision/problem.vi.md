Một mô hình phát hiện vật trả về các hộp kèm điểm tin cậy (confidence score). Chỉ giữ những hộp có điểm cao thì ít báo nhầm nhưng bỏ sót nhiều vật; giữ tất cả thì tìm được nhiều vật hơn, nhưng cũng báo nhầm nhiều hơn. **Average Precision (AP)** chấm mô hình ở mọi ngưỡng cắt (cut-off) cùng một lúc: nó là diện tích dưới đường cong [precision theo recall](concept:precision-and-recall). Chỉ số mAP trong các paper về phát hiện vật là trung bình của số này trên các lớp, và với COCO còn trên cả các ngưỡng IoU.

Bạn chấm các phát hiện (detection) của **một lớp** trên một tập ảnh. Với một ngưỡng [IoU](concept:intersection-over-union) $t$:

1. **Xếp hạng.** Xếp chung các phát hiện của mọi ảnh theo điểm tin cậy, cao nhất trước. Các phát hiện bằng điểm giữ nguyên thứ tự chỉ số (chỉ số nhỏ hơn đứng trước).
2. **Ghép.** Đi từ đầu bảng xếp hạng xuống. Mỗi phát hiện chỉ xét những hộp thật (ground truth) **trong ảnh của chính nó** mà chưa phát hiện nào đứng trước lấy mất, rồi chọn hộp có IoU cao nhất (nếu bằng nhau, chọn chỉ số nhỏ nhất). Nếu IoU đó $\ge t$, phát hiện này là một **dương tính thật (true positive)** và lấy hộp đó. Nếu không, hoặc nếu chẳng còn hộp nào để xét, nó là một **dương tính giả (false positive)** và không lấy gì. Vì vậy, phát hiện thứ hai của cùng một vật là dương tính giả, trừ khi nó cũng khớp với một vật khác còn trống.
3. **Đường cong.** Gọi $G$ là tổng số hộp thật và $\mathrm{TP}_k$ là số dương tính thật trong $k$ phát hiện đầu bảng:

   $$
   \text{precision}_k = \frac{\mathrm{TP}_k}{k} \qquad \text{recall}_k = \frac{\mathrm{TP}_k}{G}
   $$
4. **Diện tích.** Khi $k$ tăng, precision lên xuống theo hình răng cưa, nên trước hết ta thay đường cong bằng đường bao (envelope) của nó, tức là precision tốt nhất đạt được ở mức recall từ $r$ trở lên:

   $$
   p(r) = \max \{\, \text{precision}_k : \text{recall}_k \ge r \,\} \qquad (0 \text{ khi không có } k \text{ nào đạt tới recall } r)
   $$

   $$
   \mathrm{AP} = \int_0^1 p(r)\, dr
   $$

![Ví dụ bên dưới, với $t = 0.5$. Chấm số $k$ cho biết precision và recall sau $k$ phát hiện. Đường màu xanh lá là đường bao; diện tích dưới nó là $\mathrm{AP} = 0.25 + 0.375 = 0.625$.](figure:area_under_the_envelope)

Khi không có hộp thật nào ($G = 0$), bài này quy ước AP bằng **0**. Khi không có phát hiện nào, AP cũng bằng 0.

Mỗi hộp là $[x_1, y_1, x_2, y_2]$, có diện tích $(x_2 - x_1)(y_2 - y_1)$: không cộng thêm 1 vào mỗi cạnh, khác với bộ công cụ VOC cũ.

## Nhiệm vụ

```python
def solve(gt_boxes: np.ndarray, gt_image: np.ndarray, det_boxes: np.ndarray, det_image: np.ndarray, det_scores: np.ndarray, iou_thresholds: np.ndarray) -> np.ndarray
```

- `gt_boxes` có kích thước `(G, 4)` và `gt_image` có kích thước `(G,)`: hộp của các vật, và ảnh chứa mỗi vật, $0 \le G \le 15\,000$.
- `det_boxes` có kích thước `(D, 4)`, `det_image` và `det_scores` có kích thước `(D,)`: các phát hiện, ảnh của chúng và điểm tin cậy của chúng trong $[0, 1]$, $0 \le D \le 40\,000$.
- Chỉ số ảnh là số nguyên trong $[0, 4000)$. Các hộp không theo thứ tự nào. Một ảnh có thể có vật mà không có phát hiện nào, hoặc có phát hiện mà không có vật nào; mỗi ảnh có nhiều nhất 50 vật và nhiều nhất 100 phát hiện.
- Toạ độ là các số nguyên trong $[0, 1000]$ lưu dưới dạng float64, với $x_1 < x_2$ và $y_1 < y_2$. Vì vậy phần giao và phần hợp là những số nguyên chính xác: nếu tính IoU bằng một phép chia duy nhất thì so sánh với $t$ không bị sai số làm tròn ảnh hưởng.
- `iou_thresholds` có kích thước `(T,)`, $1 \le T \le 10$, mỗi ngưỡng $0 < t < 1$.
- Trả về một mảng số thực kích thước `(T,)`: AP ở mỗi ngưỡng.

## Cách chấm

Mỗi giá trị được lệch không quá `1e-9` so với đáp án.

## Ví dụ

Hai ảnh, bốn vật, năm phát hiện:

```python
gt_boxes   = np.array([[0, 0, 10, 10], [20, 0, 30, 10], [0, 0, 10, 10], [20, 20, 40, 40]], float)
gt_image   = np.array([0, 0, 1, 1])
det_boxes  = np.array([[20, 0, 30, 6], [0, 1, 10, 10], [0, 0, 10, 10], [0, 0, 10, 10], [20, 0, 30, 10]], float)
det_image  = np.array([0, 0, 0, 1, 1])
det_scores = np.array([0.7, 0.8, 0.9, 0.6, 0.5])
solve(gt_boxes, gt_image, det_boxes, det_image, det_scores, np.array([0.5, 0.75]))   # [0.625, 0.375]
```

Với $t = 0.5$, đi từ đầu bảng xếp hạng xuống:

```
rank  det  score  image  best free object   IoU        precision  recall
  1    2    0.9     0    gt 0               1.0   TP      1/1       1/4
  2    1    0.8     0    gt 1 (0 is taken)  0.0   FP      1/2       1/4
  3    0    0.7     0    gt 1               0.6   TP      2/3       2/4
  4    3    0.6     1    gt 2               1.0   TP      3/4       3/4
  5    4    0.5     1    gt 3               0.0   FP      3/5       3/4
```

Chỗ tụt xuống 2/3 không bị tính: đường bao lấy mức 3/4 đạt được sau đó để thay vào. Quá recall 3/4 thì đường bao bằng 0, vì gt 3 không bao giờ được tìm thấy. $\mathrm{AP} = 1/4 \cdot 1 + 2/4 \cdot 3/4 = 0.625$.

Với $t = 0.75$, phát hiện 0 (IoU 0.6) trở thành dương tính giả, nên chỉ còn precision 1 ở recall 1/4 và 2/4 ở recall 2/4: $\mathrm{AP} = 1/4 \cdot 1 + 1/4 \cdot 2/4 = 0.375$. Phát hiện 4 trùng khít với gt 1, lúc này còn trống, nhưng gt 1 lại nằm ở ảnh kia.

## Ghi chú

- Có nhiều phát hiện bằng điểm nhau. `np.argsort` chỉ giữ nguyên thứ tự chỉ số của chúng khi có `kind="stable"`; còn nếu xếp tăng dần rồi đảo ngược thì thứ tự của những phát hiện bằng điểm cũng bị đảo theo.
- $p(r)$ chỉ đổi bậc ở những chỗ recall thay đổi, và giá trị lớn nhất tích luỹ (running maximum) tính từ cuối bảng xếp hạng cho biết độ cao của các bậc.
- IoU đúng bằng $t$ vẫn tính là khớp; cộng thêm một epsilon vào mẫu số sẽ làm mất cặp khớp đó. Không có hộp nào rỗng, nên bạn không cần epsilon.
- Hãy nhóm các hộp theo ảnh. So mỗi phát hiện với mọi vật của cả tập ảnh thì quá chậm, còn ma trận IoU đầy đủ $D \times G$ thì không vừa bộ nhớ.
- Đây là AP kiểu *all-point* (lấy mọi điểm của đường cong), được Pascal VOC dùng từ năm 2010. VOC 2007 lấy trung bình $p(r)$ tại 11 mức recall, còn COCO tại 101 mức, nên cho ra những con số khác.
