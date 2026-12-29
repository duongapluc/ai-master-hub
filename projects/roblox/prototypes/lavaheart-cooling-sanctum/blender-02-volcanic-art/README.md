# Cooling Sanctum · Nâng cấp hình ảnh hang núi lửa

Lớp tạo hình cho đoạn từ bệ hội tụ đến CP2 của thử thách thứ hai trong Lavaheart Cavern. Cảnh nâng cấp phát triển từ bản Blender trước đã đồng bộ tại [`b5a6b50`](https://github.com/duongapluc/ai-master-hub/commit/b5a6b50541f49a916b49a25825365f3c41d459ab).

![Khoang magma của Cooling Sanctum](Cooling-Magma-Chamber.png)

- [Tệp Blender](Lavaheart-Cooling-Sanctum-Art.blend)
- [Góc cầu basalt đến CP2](Cooling-Causeway-CP2.png)
- [Mã dựng lớp hình ảnh](build_volcanic_art.py) · [Mã kiểm tra](verify_volcanic_art.py) · [Bằng chứng art](verification.json) · [Kiểm tra lối đi và CP2](baseline_route_verification.json) · [SHA-256](SHA256SUMS)

## Phạm vi tạo hình

Hai thác magma đổ vào mương phía dưới bệ hội tụ. Bờ đá có các lớp basalt nứt, nhũ đá và sườn hang chạy lên mái. Vật liệu thủ tục làm nổi các lớp đá, vết rỗ, đường vân đồng oxy hóa và vệt lava nóng di chuyển. Thác, hạt bắn, hơi và ánh hắt tạo chuyển động ở hai bên đường qua. Đèn xanh mát làm rõ đích CP2 giữa ánh magma.

Mở tệp bằng Blender 5.3.1. Khung mặc định 204 cho thấy cầu vừa ổn định. Khung 280 cho thấy tín hiệu CP2 sau khi cả hai đến. Hai camera mới nằm trong collection `05 Art lights and cameras`, dưới collection `LAVAHEART | Cooling Sanctum art pass`. Vật liệu lòng magma trong khu Cooling Sanctum có một phần thay thế riêng trên đối tượng `Active lava blocking the crossing`.

## Kiểm chứng

- Đối chiếu 4.335 đối tượng ở tám khung và thử 59 tia kiểm khoảng trống ở cầu, sân hai bờ và hướng lên. Kiểm lại lối CP1, hai cửa nhánh tinh thể, cầu và dấu mốc CP2 bằng mã kiểm tra của bản trước. Hai góc render từ Blender 5.3.1 có kích thước 1.536 × 960.
- Hình ảnh, dấu mốc và tuyến được đối chiếu trong Blender. Khả năng đọc ký hiệu trong điều kiện mobile, hiệu năng, va chạm Roblox và chơi trên hai client cần được kiểm khi có bản tích hợp được duyệt.
- Xem thứ tự công việc còn lại trong [bàn giao](../../../handoffs/2026-12-29-lavaheart-cooling-sanctum-volcanic-art.md).
