# Lavaheart P1 / 03 QA R2 · Studio Windows

**PARTIALLY VERIFIED · 2026-12-28, 23:49:52 UTC+7.** Studio chạy một server và đúng hai client. Kịch bản tự động kết thúc `INCOMPLETE` ở bước `start`. [Trích log](evidence.log) · [Số đo CSV](metrics.csv).

## Phiên và kết quả

- Roblox Studio `0.751.0.7511605`. Bản độc lập `Lavaheart-P1-03-QA-R2.rbxlx` từ [91e6987](https://github.com/duongapluc/ai-master-hub/commit/91e698740a17ccbf4d0127c4fea1b485d22e7bf5), 4.950.743 byte. SHA-256 trước và sau giống nhau, `0c3dd3d24b502366365195ab8262c65c7ce65816e660a4cf8cac421a7ddf3a2b`.
- Tại [07a8e8d](https://github.com/duongapluc/ai-master-hub/commit/07a8e8df6b0e51c94e9fe2ba65fda962c03ac701), bàn giao chỉ có bằng chứng ngoại tuyến. Không tìm thấy dấu R2 trong nhật ký Studio có trước lượt này. Đã xác nhận `Workspace.Lavaheart`, hai script `P1Diagnostics03` có dấu R2 và trạng thái Edit qua MCP.
- Khởi chạy **Server & Clients → 2 → F7** một lần. Server ghi đủ hai client lúc 23:51:06 UTC+7. Log client xác nhận C1 Phase và C2 Anchor, cùng lượt 1, serial 1, chặng 1, bước `signal`. Studio tự chuyển Compatibility sang Voxel Lighting trong bộ nhớ khi mở bản sao. Tệp đã xác minh bằng băm sau phiên.
- Lỗi đầu lúc 23:51:12 UTC+7 là `start C2 | P1Diagnostics03:53: model transition`. Kỳ vọng khi bật MODEL là thấy đồng thời `P1_Phase` và `P1_Anchor` trong Workspace trong 4 giây. Kịch bản không thấy đủ hai model trong cửa sổ đó. Cả hai HUD sau đó vẫn ghi nhãn Mẫu 03. Nhãn HUD không xác nhận đủ hai model. Chưa có bằng chứng xác định model nào thiếu hoặc dựng trễ. Hai client cũng ghi cảnh báo ChatScript tại `CoreGuiChatConnections`. Chưa xác định liên hệ với lỗi chính.
- MCP điều khiển được cửa sổ Edit. Ba tiến trình test hiện `responsive:false` trong những lần kiểm tra, nên bằng chứng runtime lấy từ Output của server và log Studio cục bộ từng client. Đã chọn **End Session** ở server, xác nhận cửa sổ server và hai client biến mất, bản R2 chỉ còn DataModel Edit. Không có lượt thứ hai, Save, Publish, sửa game hay thay đổi Rojo.

| Mục | Kết quả | Bằng chứng |
| --- | --- | --- |
| Một server, hai client, vai bổ sung và trạng thái ban đầu | PASS | Log server và hai client |
| Mẫu 03 sẵn sàng trong bước start | FAIL | C2 hết thời gian tại `mode(true)` |
| Gợi ý riêng, bọt dung nham và giảm VFX | NOT RUN | Kịch bản chưa đến bước kiểm |
| Đo theo kịch bản MODEL/AVATAR | NOT RUN | Không có dòng `BEGIN measure` |
| Nhảy thật, 11 preview mỗi client, số yêu cầu Lift/Effort/Land | NOT RUN | Chưa tới bước |
| Hai tín hiệu Chờ/Đi, từ chối làn, rơi lúc nâng cầu | NOT RUN | Chưa tới bước |
| Relay, CP1 và hai phiếu chơi lại | NOT RUN | Chưa tới bước |
| Kết nối lại đúng UserId sau CP1 | BLOCKED | Giữ trạng thái đã thống nhất |
| Âm trong game | BLOCKED | Hai HUD ghi 0/16 ID. Kịch bản đếm yêu cầu phát, còn nghe thực chưa kiểm chứng |
| Rig R15 gốc, rig tùy chỉnh và chất lượng tạo dáng | NOT RUN | Báo cáo dừng trước dòng RigType. Chưa kiểm chứng tiếp xúc chân hoặc lưng |

Bốn lỗi cũ (thiếu Land, lặp Land, thừa Lift khi rơi, thiếu Effort của C2 lúc preview số 5) chưa được kiểm lại trong Studio. Kết quả `144 / 9648` là mô phỏng luật do script riêng ghi lúc khởi động.

## FPS và P95 thực tế từ HUD

Ba cửa sổ liên tiếp đầu tiên ở mỗi client có thời điểm bắt đầu ít nhất 10 giây sau lỗi chính. Mốc kết thúc mỗi cặp lệch dưới 0,5 giây. Giữ số FPS nguyên và `dt` hai chữ số như log. FPS tổng hợp xấp xỉ bằng tổng n chia tổng dt. P95 cao nhất là giá trị cao nhất trong ba cửa sổ, tính bằng ms. Chưa xác minh kích thước viewport, góc camera, chất lượng đồ họa, cửa sổ có tiêu điểm hoặc cờ resize/mất tiêu điểm. Dùng các số dưới đây để mô tả riêng cảnh đứng bờ sau khi kịch bản dừng. Chưa đủ cơ sở so sánh MODEL với AVATAR hoặc quy nguyên nhân khựng cho trang phục.

| Client | Chế độ | Ba bộ FPS/P95/khung trên 50 ms | FPS có trọng số | P95 cao nhất | Tổng khung trên 50 ms |
| --- | --- | --- | ---: | ---: | ---: |
| C1 Phase | MODEL | 51/46.8/7 · 35/62.0/20 · 33/67.0/36 | 39.56 | 67.0 | 63 |
| C1 Phase | AVATAR | Chưa đo | | | |
| C2 Anchor | MODEL | 50/36.3/4 · 45/53.7/13 · 36/64.0/22 | 43.73 | 64.0 | 39 |
| C2 Anchor | AVATAR | Chưa đo | | | |

Trình đọc R2 chạy với đúng một báo cáo server và 0 dòng đo chính thức. Kết quả trích xuất là `INCOMPLETE`, 0/12 khoảng chính thức. CSV này ghi riêng 6 khoảng HUD thực, đánh dấu `hud_fallback`. Các ô AVATAR để trống.

## QA 05 · báo đạt sai lý do từ chối

**Đã tái hiện bằng Luau cô lập trong Edit. NOT RUN trong lượt hai client.** Dùng đúng hàm kiểm tra vùng tương tác và xử lý lệnh từ XML R2, cùng module Rules nguyên bản. Thay người chơi, vị trí và hàm gửi thông báo bằng dữ liệu kiểm thử. Lấy đúng điều kiện tăng bộ đếm từ Diagnostics.client.lua. Không sửa DataModel.

| Cùng lệnh chọn làn bị báo nứt | Thông báo nhận bởi Anchor | Hai góc nhìn vẫn ở choose | Điều kiện badLane hiện tại |
| --- | --- | --- | --- |
| Đứng trong vùng chọn, z = 4 | Chưa khớp. Đọc lại vết nứt và vòng neo. | Có | Đạt |
| Đứng ngoài vùng chọn, z = 20 | Đến gần mép cầu, bên trong hai cột sáng. | Có | Đạt sai lý do |
| Không gửi lệnh | Không có | Có | Không đạt |

Mỗi trường hợp có thông báo chỉ tăng **1** ở người chọn, **0** ở người kia. Máy chủ xử lý vị trí trước khi tới Rules. R2 đếm mọi `message`, rồi dùng việc cả hai góc nhìn còn ở `choose` làm điều kiện thứ hai. Bằng chứng này xác nhận phép kiểm tra có thể báo đạt nhầm. Lượt Studio dừng trước bước đó, nên chưa có nguyên nhân từ chối thực tế trên hai client.

## Bước kiểm tra đề xuất sau duyệt

1. Theo dõi thời điểm C1/C2 nhận đủ nhân vật và khi hai model xuất hiện, kèm tên model thiếu cũng như trạng thái camera. Tái hiện cửa sổ 4 giây trước khi quyết định sửa. Xác nhận kịch bản vượt `start`.
2. Với QA 05, dùng lý do từ chối phân biệt sai làn với ngoài vùng chọn, gắn đúng người đang có lượt và epoch/serial. Kiểm riêng hai client vẫn ở `choose`. Ca ngoài vùng chọn phải bị đánh dấu chưa kiểm được làn.
3. Trong lượt được phê duyệt riêng, đo đủ 12 khoảng chính thức, ghi tiêu điểm/viewport, hoàn tất các ca còn thiếu và xác minh Edit sau End Session.
