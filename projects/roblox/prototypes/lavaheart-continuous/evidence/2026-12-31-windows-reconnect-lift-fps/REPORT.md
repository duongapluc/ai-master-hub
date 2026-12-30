# Lavaheart Cavern liền mạch · QA ngày 31/12/2026

Roblox Studio trên Windows, một phiên **Server & Clients** cục bộ. Phiên mở với đúng hai client, còn một client lúc ngắt kết nối và trở lại hai khi dùng **Add**. Server ghi nhận tối đa hai người cùng lúc. Place thử được sao từ bản liền mạch tại `fdec09876af19d375f2288146bbcde6ec2b07b9f`. SHA-256 của cả hai tệp trước và sau thử là `679b22356d645b68f20c357a2280034dbd7b2256c01994e9a9ee7ffb5d084210`.

| Ca | Kết quả | Quan sát |
|---|---|---|
| Cùng UserId quay lại trong 60 giây tại CP1 | **BLOCKED** | Cả hai đã xác nhận CP1, chưa sang Cooling Sanctum. Lần đầu đóng Anchor `-2`, client mới `-3` vào sau 81,02 giây. Lần hai đóng Anchor `-1`, client mới `-4` vào cùng server sau 21,73 giây. Studio cấp UserId mới ở cả hai lần. |
| Giữ CP1 trong lúc chờ và xử lý người vào khác UserId | **PASS** | HUD của Phase hiển thị giữ CP1 tối đa 60 giây. Trong lần hai, Phase vẫn ở sàn CP1 đang mở, người mới ở bờ. Khi hết hạn, cả đội về bờ, cầu thu lại và CP1 đóng. |
| Gọi cabin trống tại bến trên | **PASS** | Phase đến bến trên qua đường cyan. Nhấn E ở prompt gọi cabin trống. Server ghi `Lower → ToUpper → Upper` trong 4,43 giây. Cả hai client thấy cabin ở bến trên, Y = 20,47. |
| Gọi cabin trống tại bến dưới | **PASS** | Anchor nhấn E ở prompt bến dưới. Server ghi `Upper → ToLower → Lower` trong 4,46 giây. Cả hai client thấy cabin ở bến dưới, Y = 8,07. Các mẫu server ghi hai avatar đứng nguyên ngoài cabin trong cả hai lượt. |
| Thu FPS và P95 ở cả ba thử thách | **ĐÃ ĐO** | Sáu mẫu từ hai client. |

Thử quay lại dùng nút **Add** của cùng server. Trong phiên F7, `CanLeaveTest()` trả về `false` trên client và `AddPlayers(1)` báo lỗi trên server. Lượt này xác minh cửa sổ giữ CP1 và cách xử lý UserId mới. Nhánh khôi phục khi đúng UserId vẫn chưa có bằng chứng trực tiếp trên Studio. Vị trí kiểm nằm trước hành lang chuyển sang Cooling Sanctum.

## Hiệu năng

| Thử thách | Phase FPS | Phase P95 (ms) | Anchor FPS | Anchor P95 (ms) |
|---|---:|---:|---:|---:|
| Molten Crossing | 36,56 | 63,56 | 39,35 | 57,34 |
| Cooling Sanctum | 39,98 | 55,07 | 37,16 | 61,76 |
| The Awakening | 51,25 | 43,05 | 51,09 | 44,50 |

Mỗi vai dùng camera cố định cùng tọa độ trong từng thử thách, chờ 1,8 giây và thu khoảng 10 giây từ `RunService.PreRender`. Viewport khoảng 962 × 646. FPS = số khung / tổng thời gian khung tính bằng giây. P95 là thời gian của khung ở vị trí `ceil(N × 0,95)` sau khi sắp tăng dần, đổi sang ms. Molten đo trước khi qua cầu. Cooling đo khi cầu đã khóa và CP2 còn đóng. The Awakening đo ở bệ nghỉ đầu tiên sau khi CP2 mở, trong lúc chu kỳ lava chạy. Hai client dùng chung máy và vị trí cửa sổ tiền cảnh có thể ảnh hưởng kết quả. Đây là mẫu tại ba góc camera, chưa đặt ngưỡng đạt hiệu năng.

- [Sáu mẫu tổng hợp](metrics.csv)
- [Dữ liệu từng khung hình](frame-times.csv)
- [Quan sát server và client](observations.json)
- [Output Studio phía server](server-output.log)

Đã End Session và xác nhận bản thử về Edit trước khi đóng tab. Bản Lavaheart liền mạch ban đầu vẫn mở ở Edit. Quy trình dùng place cục bộ, không Publish.
