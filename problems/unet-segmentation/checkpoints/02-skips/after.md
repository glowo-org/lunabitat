## Three lines, and thin things come out whole

If you handed the decoder the encoder's maps, what you added has a name: **skip connections**. Draw the network with one row for each size of map, and it has the shape of a U. Its name in the papers is **U-Net**.

![The reference of this checkpoint. Without the three skips (purple) it is the reference of checkpoint 1.](figure:u_net)

Nothing else differs. Trained on the same scenes for the same 60 epochs, without skips and with them, the reference scores:

- a mean IoU of 0.846, then 0.984;
- on discs 0.959, then 0.993, and on wires 0.687, then 0.978;
- along the outlines, one wrong pixel in eight, then one in 170.

Discs gained three hundredths, and wires twenty-nine. Go back one page and see it in your own masks: the wires are whole, and the stars have their points.

Skips are not the only way over this bar. On scenes this small, a wider network without skips that pools only twice passes when it is trained long enough, and so does one that never pools and sees far through dilated convolutions. If you took such a way, you did nothing wrong. The next checkpoint is about the reference's way, and its brief repeats what you need to know about it.

You have seen that the skips work. Next, you explain why.
