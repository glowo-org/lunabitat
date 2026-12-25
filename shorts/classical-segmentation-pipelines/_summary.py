"""classical-segmentation-pipelines, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "From an image to clean regions", "vi": "Từ ảnh đến các vùng sạch"}
ALSO = ["segmentation pipeline", "threshold and clean", "blob detection pipeline"]

TEXT = {
    "en": r"""A **segmentation pipeline** finds things in an image in small steps:

1. **One number per pixel** that sets the thing apart: its brightness, or $R - \max(G, B)$ for red. Smooth it if it is noisy.
2. **Threshold** it to get a mask. In uneven light, compare with the brightness nearby instead.
3. **Clean** the mask by [opening](concept:morphological-operations): erosion removes specks, dilation brings the size back.
4. **Measure**: count pixels, or label the regions and drop those of the wrong size.

**The trap.** Dilating first makes specks grow; erosion only shrinks them back.""",
    "vi": r"""**Quy trình phân vùng ảnh (segmentation pipeline)** tìm vật trong ảnh qua nhiều bước nhỏ:

1. **Mỗi điểm ảnh một con số** tách được vật khỏi nền: độ sáng, hoặc $R - \max(G, B)$ nếu tìm màu đỏ. Nhiễu nhiều thì làm mờ.
2. **So với ngưỡng** để được mask. Nếu ánh sáng không đều, hãy so với độ sáng xung quanh.
3. **Làm sạch** mask bằng [phép mở](concept:morphological-operations): phép co xoá các đốm nhiễu, phép giãn trả lại kích thước cho vật.
4. **Đo**: đếm điểm ảnh, hoặc gán nhãn các vùng rồi bỏ vùng có kích thước không hợp.

**Chỗ dễ sai.** Giãn trước thì các đốm nhiễu nở ra, và phép co chỉ đưa chúng về như cũ.""",
}
