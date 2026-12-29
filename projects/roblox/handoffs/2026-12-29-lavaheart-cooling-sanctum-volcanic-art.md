# Bàn giao · Cooling Sanctum · Nâng cấp hình ảnh hang núi lửa

**2026-12-29 · Tài liệu tiếp tục cho tài khoản hoặc phiên Codex khác.** Phạm vi được chủ dự án cho phép là nâng chất lượng hình ảnh và ưu tiên phần phù hợp với giới hạn phiên. [Bản dựng và bằng chứng](../prototypes/lavaheart-cooling-sanctum/blender-02-volcanic-art/README.md).

## Bắt đầu từ đâu

1. Đọc AGENTS.md của dự án và trạng thái mới nhất trên nhánh `main`.
2. Mở `Lavaheart-Cooling-Sanctum-Art.blend` và đối chiếu hai ảnh render trước khi chỉnh. Bản `blender-01` là mốc so sánh. Tệp Blender mới đã có cảnh đầy đủ và lớp art riêng.
3. Công cụ dựng nhận tệp gốc của bản `blender-01` làm đầu vào. Mã không dựa vào ảnh tải xuống, texture ngoài hoặc dịch vụ render. Dùng `SHA256SUMS` để xác nhận bản tải về.

## Đã làm và đã kiểm

- Nâng khoang lava và hướng qua CP2. Bổ sung vách basalt phân lớp, đá rơi ở chân vách, nhũ đá, hai thác magma, hơi nóng, hạt bắn và chi tiết đồng quanh lối thoát.
- Đối chiếu 4.335 đối tượng ở tám khung và thử 59 tia kiểm khoảng trống ở cầu, sân hai bờ và hướng lên. Kiểm lại lối CP1, hai cửa nhánh tinh thể, cầu và dấu mốc CP2 bằng mã kiểm tra của bản trước. Hai góc render từ Blender 5.3.1 có kích thước 1.536 × 960.

## Phần tiếp theo theo thứ tự

1. **Phòng van Anchor và hành lang Phase.** Đưa vân đá và dấu nhiệt của đợt này vào hai phòng. Tạo giá đỡ nặng cho ống đồng, vết ám quanh cửa xả, rãnh thoát và góc cơ cấu nhìn rõ cả A/B/C. Dùng khung 84 và 103 để kiểm đèn báo, đồng hồ và làn hơi. Chừa khoảng trống trước van, bia ký và cần làm nguội.
2. **Crystal Grotto.** Thay lớp vách thẳng bằng các hốc basalt và cụm tinh thể mọc theo mạch đá. Kiểm lại hai lối cùng quay về phía Anchor ở trước mương. Ưu tiên chi tiết nhìn được từ đường đi, rồi mới làm góc sau.
3. **Hành lang nối CP1.** Làm chuyển sắc từ đèn ấm tới ánh lạnh của phòng làm nguội, thêm dấu khoáng và lintel ở đầu tuyến. Đối chiếu cùng góc camera 11 của bản gốc.
4. **Rà soát.** Render một góc chính cho mỗi phần vừa làm. So sánh khả năng nhận ra ký hiệu, đồng hồ, mép cầu và hai đĩa CP2. Chạy lại mã kiểm tra hình học của `blender-01` và mã kiểm tra lớp art. Sau đó lưu kết quả quan sát và cập nhật Hub.

Đánh giá artwork trong Blender ở giai đoạn này. Quy tắc điều khiển, ping thật, checkpoint, hiệu năng và 2 client cần bằng chứng từ lượt Roblox độc lập khi được duyệt. Trạng thái reconnect đúng UserId vẫn BLOCKED theo bàn giao trước. Superpowers chưa tìm thấy trong danh mục phiên này, nên đã đối chiếu cảnh, render và giữ bằng chứng có thể chạy lại.
