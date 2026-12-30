# The Awakening · Kiểm thang nâng hai client

**FAIL ở bước trở vào cabin từ bến trên.** Kiểm ngày 2026-12-30 trên Studio 0.751.0.7511608, một server cục bộ và đúng 2 client, một Phase và một Anchor. Bản thử từ [Master Hub c0c4edb](../../Lavaheart-CP2-The-Awakening.rbxlx), SHA-256 trước và sau đều là `023eeef628fb5db60e8fc0f7020627c47c5b3c9fb0bf10ed4fec3963cfd36105`.

Hai nhân vật đi bằng `Humanoid:MoveTo` và bấm **E** ở prompt. Dùng quan sát server, raycast dưới chân và trạng thái trên hai client. [Dữ liệu quan sát](observations.json).

| Ca | Kết quả | Quan sát |
|---|---|---|
| CP2 và lối vào Awakening | PASS | Cầu mở sau quét, ping, cần nước và van đúng. Phase đứng bệ trước, cửa vẫn đóng. Anchor đứng đúng bệ thì CP2 xác nhận. |
| Một Anchor trên cabin | PASS | Bấm E, cabin giữ trạng thái Lower. Phase còn trên lối dẫn. |
| Đủ hai vai, Anchor khởi hành | PASS | Cabin lên bến trên. Cả hai ở trên sàn cabin trong các mẫu và lúc cập bến. Cả hai đi bộ ra bến. |
| Đi bộ từ bến trên trở vào cabin | FAIL | Anchor thử theo hàng x≈19, lọt khe gần z≈207, rơi và hồi sinh tại CP2. Phase vào được khi đi gần x≈17. |
| Nút gọi hai bến | PASS | Gọi từ bến dưới khi Phase còn đứng trên cabin không làm cabin chạy. Cabin trống về được cả hai bến. |
| Chuyến xuống có người, đường vòng, Gác Đá Cổ và cổng cuối | CHƯA CHẠY | Lượt này tập trung vào thang và luồng CP2 cần để kích hoạt thang. |

Sàn cabin nghiêng khoảng **55°** so với mặt phẳng ngang ở hai bến. Đề xuất kiểm hướng sàn cabin và chỗ nối collider ở bến trên trước khi chạy lại hai chiều.

Đã End Session, xác nhận cửa sổ server và hai client đóng. Place về Edit. Không Publish.
