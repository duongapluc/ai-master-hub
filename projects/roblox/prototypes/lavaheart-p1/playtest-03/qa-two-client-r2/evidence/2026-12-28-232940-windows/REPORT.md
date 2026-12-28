# Lavaheart P1 / 03 QA R2 · Kiểm tra trước khi chạy trên Windows

**BLOCKED trước khi mở Studio · 2026-12-28, 23:29:40 UTC+7.** Lần kiểm tra này không tạo phiên chơi. Không có kết quả đo Windows để công bố. Xem [nhật ký môi trường](preflight.log) và [kiểm tra ngoại tuyến](offline-checks.txt).

## Kết quả tìm trên Master Hub

Tại [003cd44](https://github.com/duongapluc/ai-master-hub/commit/003cd44ccfcba7cda226470097d41c825c1e71b7), kho chỉ có nhánh main. Đã kiểm tra cây tệp đầy đủ, lịch sử thư mục bằng chứng R2, các PR đang mở và lượt chạy Actions. Chưa thấy báo cáo hai client, log Studio hay CSV của R2. Commit này lưu quy trình và công cụ. Không thể suy ra tình trạng chạy cục bộ từ việc thiếu tệp trên GitHub.

Đã tải bản game từ [91e6987](https://github.com/duongapluc/ai-master-hub/commit/91e698740a17ccbf4d0127c4fea1b485d22e7bf5) và kiểm tra 4.950.743 byte, mã Git blob và [SHA-256](../../SHA256SUMS). Nội dung hai script chẩn đoán trong XML khớp với bản lưu. Không thay đổi game hoặc Publish.

Phiên làm việc này ở Linux. Plugin Roblox Studio đã bật nhưng công cụ `list_roblox_studios` không có trong phiên. Không gửi được lệnh liệt kê, mở Studio hoặc điều khiển màn hình Windows. Không có thông tin để kết luận Quick Connect trên máy người dùng bị tắt. Số lệnh khởi chạy đã gửi bằng 0. Không có phiên do tác vụ này mở để dừng. Trạng thái Edit và số client trên máy người dùng chưa được quan sát.

## Hiệu năng

| Nhóm | Khoảng đo nhận được | FPS | P95 khung hình (ms) | Khung trên 50 ms |
| --- | ---: | --- | --- | --- |
| C1 MODEL | 0/3 | Chưa đo | Chưa đo | Chưa đo |
| C1 AVATAR | 0/3 | Chưa đo | Chưa đo | Chưa đo |
| C2 MODEL | 0/3 | Chưa đo | Chưa đo | Chưa đo |
| C2 AVATAR | 0/3 | Chưa đo | Chưa đo | Chưa đo |

Chưa nhận được khoảng đo nào, kích thước cửa sổ và trạng thái tiêu điểm cũng chưa được ghi nhận. [read_metrics.py](../../windows/read_metrics.py) từ chối nhật ký kiểm tra thiếu báo cáo R2 với mã 2 đúng như dự kiến. Không tạo metrics.csv trống hoặc đưa dữ liệu mô phỏng vào kết quả thực tế.

### Hai điểm cần chú ý khi có dữ liệu

- [Máy chủ](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.server.lua#L133-L142) đo ở đầu lượt với camera cố định, trước khi nhảy, lộn và qua cầu. Dù có đủ 12 khoảng, chúng chỉ so sánh cảnh này. P95 của từng khoảng không mô tả độ khựng khi tiếp đất. Để kiểm tra đoạn nhảy, cần ghi thêm số liệu theo thời điểm hành động ở lượt được phê duyệt sau.
- Trong XML, Showcase tạo 173 + 166 phần thân và 69 + 27 phần trang bị của hai vai. Khi cả hai mẫu hiện, mỗi client cập nhật tư thế cho 435 Part bằng BulkMoveTo. Đây là điểm nên kiểm tra nếu MODEL có P95 cao hơn AVATAR trong điều kiện cửa sổ tương đương. Chưa có bằng chứng đây là nguyên nhân gây chậm. [Cờ tiêu điểm](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.client.lua#L143-L160) chỉ theo dõi sự kiện mất tiêu điểm trong lúc đo. Cửa sổ đã nằm nền từ trước có thể không phát cờ.

## Phát hiện mới về phép kiểm tra chọn sai làn

**Đã tái hiện ngoại tuyến.** R2 có thể báo đã từ chối làn sai khi máy chủ chỉ báo đứng quá xa. [Client](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.client.lua#L19-L22) tăng cùng bộ đếm với mọi thông báo loại `message`. [Bước badLane](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.client.lua#L199-L211) chỉ chờ bộ đếm tăng. [Máy chủ QA](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.server.lua#L95-L99) xác minh hai client vẫn ở bước chọn, rồi ghi đã từ chối làn sai trên cả hai. Chỉ người đang có lượt thực hiện lệnh chọn. Trong script LavaheartServer của place, nhánh kiểm tra vị trí chạy trước nhánh kiểm tra làn, cả hai đều gửi `message`.

| Đầu vào trong bộ kiểm thử ngoại tuyến | Kết quả | Nhận xét |
| --- | --- | --- |
| Chọn sai làn từ vị trí hợp lệ | COMPLETE, nhận thông báo chưa khớp | Đúng kỳ vọng |
| Không gửi lệnh chọn sai, không có thông báo | STOP, no rejection | Đúng kỳ vọng |
| Cùng thao tác nhưng đứng ngoài vùng chọn | COMPLETE, nhận yêu cầu đến gần mép cầu | Báo đạt sai nguyên nhân |

Cách tái hiện dùng [harness.lua](../../harness.lua) và phần chuẩn bị từ tests/session.lua của gói 03 như [test_flow.py](../../test_flow.py). Dùng nguyên các script lấy từ XML R2. Chỉ thay đầu vào của hàm q.command trong bản sao bộ kiểm thử. Ở lượt chọn đầu tiên của chặng 1, khi giá trị chọn bằng s.public, lần lượt giữ nguyên lệnh, bỏ qua lệnh, hoặc tạm đặt vị trí mô phỏng của người chọn thành (0, 3, 20) rồi khôi phục ngay sau khi xử lý lệnh. Đối chiếu thông báo máy chủ với kết quả QA. Ba đầu ra được giữ trong [bằng chứng ngoại tuyến](offline-checks.txt).

**Đề xuất sửa sau khi được duyệt.** Phân biệt mã từ chối sai làn với sai vị trí, gắn với đúng hành động của người chọn và lượt hiện tại. Kiểm tra riêng việc cả hai client vẫn ở bước chọn. Trường hợp đứng sai vị trí phải dừng hoặc đánh dấu chưa kiểm tra được làn. Chưa sửa mã trong lượt này.

## Phạm vi còn lại

| Mục | Bằng chứng hiện có | Trạng thái trong Studio |
| --- | --- | --- |
| Bốn lỗi QA cũ | Bộ kiểm tra bắt đủ 4/4 đầu vào lỗi được cố tình tạo, gồm thiếu Land, lặp Land, thừa Lift khi C1 rơi và thiếu Effort của C2 khi xem thử nhảy | NOT RUN |
| Multiplayer, gợi ý riêng, ping, VFX, reset, Relay, CP1, chơi lại | Chưa có log server hoặc hai client | NOT RUN |
| Chuyển động | Mỗi mẫu có 11 đoạn. [Kiểm tra preview](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.client.lua#L171-L191) so sánh vị trí và hướng đầu sau 0,94 giây, chưa chứng minh đúng tiếp xúc lưng và chân | NOT RUN |
| R15 tùy chỉnh | [RigType](https://github.com/duongapluc/ai-master-hub/blob/91e698740a17ccbf4d0127c4fea1b485d22e7bf5/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Diagnostics.client.lua#L104-L115) lấy từ Humanoid gốc. Mẫu hiển thị dùng Part neo cố định và tư thế tính bằng mã | Chưa xác minh |
| Âm thanh | AudioIds có 16/16 giá trị 0. Hàm phát âm của game trả về trước khi tạo Sound. Bộ đếm chỉ ghi yêu cầu phát | Chưa thể nghe hiệu ứng riêng của R2 qua đường phát này |

## Tiếp tục trên Windows

Kiểm tra phiên đang chạy và log còn trên máy trước khi mở lượt mới. Nếu đã có lượt R2, thu và đồng bộ chứng cứ của đúng lượt đó. Nếu chưa có, dùng [quy trình Windows](../../windows/) cho duy nhất một phiên hai client. Ghi nguyên nhân từ chối làn trên màn hình của người đang có lượt. Thu log rồi End Session và xác nhận Edit. Lưu kết quả thật trong thư mục thời gian mới, không ghi đè báo cáo này.
