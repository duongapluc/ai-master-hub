# Lavaheart Cavern · Kiểm thử liền mạch

**PASS tuyến chính từ Obsidian Gate tới sau cổng cuối với đúng 2 client Roblox Studio.** Lượt chạy ngày 2026-12-30, Studio 0.751.0.7511608, một local server và một phiên liên tục. Dùng nút trên HUD, phím **E** và lệnh di chuyển Humanoid trên collider. Quan sát vai, trạng thái server và mặt sàn dưới chân. [Dữ liệu quan sát](observations.json).

| Ca | Kết quả quan sát |
|---|---|
| Molten Crossing | Hai vai dùng dấu NỨT và KẸT để mở đúng làn trong từng nhịp. Cả hai đi qua hai cầu. CP1 xác nhận sau khi cả hai đến vòng đền. |
| Nối CP1 | Cửa sau mở khi CP1 xác nhận. Chỉ Phase sang trước thì trạng thái vẫn Molten. Khi Anchor vào hành lang thì server ghi nhận đủ cặp, chuyển sang Cooling và giữ vai, nhân vật, vị trí. |
| Cooling Sanctum | Phase quét, ping và giữ cần nước. Anchor chọn van hợp lệ. Từng người đi qua đủ năm tấm basalt. Một bệ giữ CP2 đóng, đủ hai bệ đúng vai thì CP2 mở. |
| Rơi sau CP2 | Phase đi lệch khỏi bệ vào khu The Awakening và hồi sinh tại CP2. Anchor còn ở Tầng nghỉ 1, CP2 vẫn xác nhận. |
| Thang nâng | Cabin chờ khi chỉ có Anchor. Cả hai đi lên, bước ra, trở lại cabin tại bến trên rồi đi xuống. Sàn cabin phẳng theo phép đo ở cả hai bến. |
| Đường vòng và Gác Đá Cổ | Cả hai đi hết tuyến cyan, ghé Gác Đá Cổ và quay về Tầng nghỉ 2. |
| Cổng cuối | Đóng khi chỉ có Phase. Mở khi Anchor đứng đúng bệ thứ hai. Hai nhân vật đi bộ qua ngưỡng và tới bệ ngoài, còn đủ máu. |
| Art | Server đếm đủ 8 nhóm cũ của Cooling–Awakening và 5 nhóm bổ sung của hai bản V3. |

Cấu trúc dùng hai bản V3 tại Master Hub `0b81c73`. Phần Cooling–Awakening được xoay để nối cùng hướng đi với Molten Crossing. Quyền quản lý chuyển một lần bằng cơ chế nội bộ trên server. Lượt kiểm này chưa bao phủ reconnect, gọi cabin trống, sóng lava đủ chu kỳ hoặc FPS có đối chứng.

Đã End Session, đóng server, hai client và sáu cửa sổ thử cũ. Chỉ bản liền mạch ở Edit. Không Publish. [SHA-256](SHA256SUMS).
