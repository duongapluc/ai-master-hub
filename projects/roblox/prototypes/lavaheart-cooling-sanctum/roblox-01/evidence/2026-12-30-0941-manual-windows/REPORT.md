# Cooling Sanctum · Kiểm prompt qua giao diện hai client

Ngày 2026-12-30, giờ Việt Nam. Studio 0.751.0.7511608. Lượt thử dùng một local server và đúng hai Studio client. Place thử là bản sao theo byte của [bản chơi Roblox 01](https://github.com/duongapluc/ai-master-hub/blob/5638200a9d27ffc9e2bc8c05e0109bcfdced89f7/projects/roblox/prototypes/lavaheart-cooling-sanctum/roblox-01/Cooling-Sanctum-P2-Studio.rbxlx), được đối chiếu SHA-256 trước và sau phiên.

Mỗi thao tác dùng phím E trên client, giữ 360 ms. Hai nhân vật đi qua cầu bằng điều khiển di chuyển trong Studio. Các quan sát Luau chỉ đọc HUD, trạng thái server, màu cổng và collider dưới nhân vật. Bản chơi chạy qua luồng ProximityPrompt thông thường. Trong lần thử này, ký hiệu và áp suất hiển thị trên HUD dẫn Anchor chọn C sau khi kiểm hai van sai. Kết quả gắn với cấu hình của lượt thử.

| Ca | Kết quả quan sát |
| --- | --- |
| Phase bấm Quét bia | **PASS.** Server chuyển sang Scanned. Gợi ý xuất hiện riêng trên HUD Phase. |
| Phase bấm Ping ký hiệu | **PASS.** Server ghi Ping. Gợi ý xuất hiện trên HUD Anchor sau ping. |
| Phase bấm cần nước | **PASS.** Server ghi Coolant held. Cầu vẫn khóa ở bước này. |
| Anchor bấm van A | **PASS.** Áp suất HIGH chuyển sang OVERLOAD. Cả hai client thấy cổng chuyển đỏ. Hơi xả sau 0,484 giây rồi trả về trạng thái thử lại tại chỗ. |
| Anchor bấm van B | **PASS.** Ký hiệu sai dù áp suất NORMAL. Cả hai client nhận tín hiệu OVERLOAD. Server ghi lần xả thứ hai sau 0,487 giây và giữ nguyên lượt. |
| Anchor bấm van C | **PASS.** Với Phase giữ cần, server ghi Bridge locked. |
| Hai nhân vật qua cầu | **PASS.** Ray từ vị trí nhân vật xuống mặt cầu lần lượt ghi đủ Basalt1 tới Basalt5 cho từng vai. |
| Phase đến CP2 trước | **PASS.** Bệ Phase có người, bệ Anchor trống và collider cổng vẫn bật. |
| Anchor vào bệ còn lại | **PASS.** Server xác nhận CP2 đúng một lần, tắt va chạm cửa. Hai client nhận màu cyan và HUD Phase hiện đã xác nhận. |

Lượt thử kết thúc bằng End Session. Studio MCP xác nhận place thử trở lại **Edit**. Tệp place vẫn có cùng SHA-256. Phiên thực hiện cục bộ và không Publish.

[Log đã lọc](evidence.log)
