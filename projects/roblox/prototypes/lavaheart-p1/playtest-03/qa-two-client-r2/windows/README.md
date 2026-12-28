# Lavaheart P1 / 03 QA R2 · Phiên Windows cho Codex

Thực hiện khi chủ dự án yêu cầu thử R2. Mục tiêu là một lượt Studio có đúng hai client, số đo riêng từng máy khách, phân tích lỗi, kết thúc an toàn và bàn giao bằng chứng lên Master Hub. Công cụ Python ở đây chỉ đọc log. Phần điều khiển Studio dùng khả năng thực tế của Codex trên máy Windows.

## 1. Nhận đúng bản

- Gọi `list_roblox_studios` để nhận diện Studio trước khi điều khiển. Nếu không có công cụ, kiểm tra MCP cục bộ ở chế độ chỉ đọc và khả năng điều khiển giao diện Windows. Dùng phiên đăng nhập sẵn có. Nếu cần đăng nhập, để người dùng thao tác trên giao diện chính thức.
- Đọc các quy tắc đang áp dụng trên máy và tại `main` của `duongapluc/ai-master-hub`, gồm hai AGENTS.md, trạng thái, việc tiếp theo và [bàn giao R2](../../../../../handoffs/2026-12-28-lavaheart-03-qa-r2.md). Đối chiếu [mô tả QA](../README.md) và hai script Diagnostics ở bản nguồn. Giữ nguyên cấu hình, mã game, plugin, ID tài sản và tệp làm việc của người dùng. Không Publish, không cài thêm phần mềm, không dùng Rojo để đồng bộ vào bản QA.
- Lấy bản `Lavaheart-P1-03-QA-R2.rbxlx` và [SHA256SUMS](../SHA256SUMS) từ cùng commit. Bản trước sửa vẫn truy cập được tại [91e6987](https://github.com/duongapluc/ai-master-hub/commit/91e698740a17ccbf4d0127c4fea1b485d22e7bf5). Nếu bản cục bộ thiếu hoặc sai băm, lấy blob nguyên byte qua Git đã xác thực. Không dùng chuyển hướng dạng văn bản của PowerShell cho blob. Chỉ mở file khi băm khớp.
- Tái sử dụng đúng cửa sổ nếu xác minh được tệp R2 trong Edit, không có sửa đổi. Không chạm vào phiên khác hoặc tài liệu chưa lưu. Chỉ mở bản sao khi chưa có R2 và chưa có lượt thử. Ví dụ PowerShell bên dưới cần `$source` là đường dẫn nguồn tuyệt đối và liên kết mở .rbxlx đã xác nhận là Roblox Studio.

```powershell
$expected = 'cf85dfb2cea0fbceecf669ba97c32d03cef0cdf9471207956fa0a62f5d40d84f'
if ((Get-FileHash -LiteralPath $source -Algorithm SHA256 -ErrorAction Stop).Hash -ne $expected) { throw 'QA R2 SHA-256 mismatch' }
$work = Join-Path $env:TEMP ('Lavaheart-R2-' + [guid]::NewGuid().ToString('N'))
New-Item -Path $work -ItemType Directory -ErrorAction Stop | Out-Null
$copy = Join-Path $work 'Lavaheart-P1-03-QA-R2.rbxlx'
Copy-Item -LiteralPath $source -Destination $copy -ErrorAction Stop
if ((Get-FileHash -LiteralPath $copy -Algorithm SHA256 -ErrorAction Stop).Hash -ne $expected) { throw 'Bad QA copy' }
Start-Process -FilePath $copy -ErrorAction Stop
```

Gọi lại danh sách Studio nếu có MCP. Đối chiếu tên tệp, Edit, `Workspace.Lavaheart`, hai `P1Diagnostics03` trong `ServerScriptService` và `StarterPlayer.StarterPlayerScripts`. R1 cũng có các tên này. Kiểm tra chuỗi `QA revision | model readiness and QA 05` phía server và `P1 / 03 R2 FIX` phía client trong XML đã xác minh, đồng thời kiểm tra trong Studio nếu đọc được. Nếu chưa phân biệt được cửa sổ đích, dừng trước khi phát lệnh.

## 2. Khởi chạy duy nhất một lượt

1. Tạo mã lượt theo giờ Việt Nam, ghi thời điểm, phiên bản Studio, trạng thái ban đầu, vị trí cuối log của từng nguồn đang dùng. Chuẩn bị đọc Output server, C1, C2 hoặc log Studio liên quan trước khi mở phiên. Chỉ thu phần mới của lượt này.
2. Chọn đúng một đường khởi chạy có thể kiểm chứng. Dùng công cụ multiplayer hỗ trợ chỉ định đúng hai client, hoặc dùng giao diện [Server & Clients](https://create.roblox.com/docs/studio/testing-modes) → **2 Clients** → **F7 đúng một lần**. Có thể thay bằng nút **P1 / 03 × 2** nếu [plugin](../LavaheartQA.plugin.lua) đã được cấp phép, cài sẵn và xác minh đúng mã. Đường plugin dùng [StudioTestService](https://create.roblox.com/docs/reference/engine/classes/StudioTestService) và tham số có chủ đích `Lavaheart-P1-03-QA`. Không tự cài hoặc chèn plugin. Không dùng Play Solo.
3. Nếu Codex không có công cụ phát lệnh tương ứng, nhờ chủ máy thực hiện duy nhất bước chọn Server & Clients, 2 Clients rồi F7 một lần. Khi tiếp tục, kiểm tra phiên đã mở và sử dụng mốc log ban đầu. Sau khi có bất kỳ yêu cầu khởi chạy nào, kể cả khi công cụ hết thời gian chờ, không đổi cách và không chạy lần nữa.
4. Xác minh server, hai client phân biệt và dòng `Lavaheart P1 / 03 QA R2  |  two Studio clients connected`. Kiểm tra HUD C1 và C2 khi quan sát được. Giữ hai cửa sổ có cùng kích thước nếu có thể, hiển thị ổn định. Ghi cửa sổ có tiêu điểm. Không bấm phím điều khiển game, không thu nhỏ, đổi tiêu điểm hoặc thay đổi độ phân giải khi đang lấy mẫu.
5. Theo dõi trực tiếp. Server đợi hai client sẵn sàng tối đa 85 giây, có bộ hẹn giờ 300 giây tính từ lúc Diagnostics chạy. Client có mốc 315 giây riêng. Không cộng ba thời hạn. Nếu không có tiến triển hoặc mất kết nối, giữ lỗi đầu và xử lý kết thúc. Đường plugin có thể tự kết thúc khoảng 2 giây sau báo cáo. Giữ cả báo cáo nhiều dòng từ plugin và dữ liệu từng client.
6. Luôn thu bằng chứng rồi kết thúc trong khối `finally`. Nếu phiên do tác vụ mở còn chạy, chọn **End Session**. Xác minh hai client và server thử nghiệm đã dừng, Studio chính trở lại **Edit**. Không đóng Studio chính, không ép tắt, không ghi đè, không can thiệp phiên khác. Nếu không thể tự dừng, báo ngay và yêu cầu đúng thao tác còn thiếu. Không tuyên bố Edit khi chưa quan sát được.

## 3. Phân tích lượt chạy

Theo dõi các mốc `[P1QA] BEGIN`, lỗi đầu tiên và stack trace liên quan. Chỉ dùng một bản báo cáo cuối. Dòng `COMPLETE | scripted checks only` chỉ xác nhận kịch bản hoàn tất. `STOP |`, `INCOMPLETE |`, thiếu kết quả hoặc hết giờ đều cần được giải thích. Không tìm chữ COMPLETE như một chuỗi con. Ghi PASS, FAIL, BLOCKED hoặc NOT RUN cho từng bước dựa trên bằng chứng.

| Bước | Đối chiếu |
| --- | --- |
| Khởi động, hiệu ứng | Hai vai Phase và Anchor khác nhau, trường gợi ý riêng, bong bóng chuyển động, chế độ giảm VFX |
| Đo | C1 và C2, mỗi bên MODEL rồi AVATAR, chờ 3 giây mỗi chế độ, đo 3 khoảng cho mỗi chế độ, mỗi khoảng ít nhất 5 giây |
| Nhảy thật và 11 đoạn xem thử | Cả C1 và C2. Tách lần nhảy thật và đoạn số 5. Mỗi lần cần Lift=1 Effort=1 Land=1. Theo dõi bốn hướng lăn và sáu hiệu ứng bất lợi |
| Phối hợp | Tín hiệu chờ và đi hai chiều. QA 05 tách `out-of-range` và `wrong-lane`, rồi kiểm tra hai client vẫn ở cùng bước chọn sau từng ca |
| Rơi lúc nâng cầu | Chỉ C1 rơi. Cả hai giữ vai sau reset. C1 cần Lift=0 Effort=0 Land=1. Phân biệt thiếu chạm đất sau tối đa 1,6 giây và lặp yêu cầu đáp trong 0,85 giây theo dõi tiếp |
| Qua cầu và chơi lại | Relay chờ cả hai rồi Anchor bắt đầu, khóa đúng, CP1 yêu cầu đủ hai người, hai phiếu chơi lại và lượt mới đồng bộ |

Ghi riêng bốn lỗi cũ gồm thiếu Land, lặp Land, thừa Lift khi rơi và thiếu Effort của C2 ở đoạn số 5. Không chèn lỗi vào lượt Studio. Bộ đếm đo yêu cầu phát trước khi kiểm tra ID. R2 có 16 ID bằng 0. Không suy ra đã nghe thấy tiếng dung nham, tiếp đất hoặc hiệu ứng. Ghi RigType của avatar gốc tách khỏi R15 tùy chỉnh. Bài kiểm tra phát hiện chuyển động không chứng minh chất lượng lăn hoặc tiếp xúc mặt đất.

## 4. Trích xuất FPS và P95

Tạo tệp UTF-8 `metrics-input.log` chỉ gồm một bản báo cáo server đầy đủ của lượt này và các dòng chi tiết `C1/C2 MODEL/AVATAR n=… dt=…` từ đúng từng client. Bỏ tiền tố thời gian và hậu tố do Studio thêm, giữ nguyên số liệu, thứ tự trong từng nhóm và các cờ. Có thể giữ `[P1QA]`. Mỗi bản tổng kết chỉ xuất hiện một lần. Không xóa những khoảng khác nhau có cùng số liệu. Lưu bằng chứng có thời gian riêng, không đưa log thô lên GitHub.

Nếu có Python 3.8 trở lên, đọc và kiểm tra [read_metrics.py](read_metrics.py), chạy tại thư mục công cụ với đường dẫn tệp thực tế trong biến PowerShell. Dùng `python` nếu phù hợp với máy.

```powershell
py -3 -B -m unittest -v test_read_metrics
py -3 -B read_metrics.py "$inputLog" "$csvPath"
```

Mã trả về 0 nghĩa là đọc đủ 12 khoảng, 1 là dữ liệu chưa đủ và 2 là lỗi đầu vào hoặc tệp đích đã tồn tại. Không suy ra trạng thái gameplay từ mã này. Khi thiếu Python hoặc log không đủ định dạng, trích số liệu có bằng chứng trực tiếp, ghi rõ giới hạn và giữ trống ô thiếu. Không dùng kết quả mô phỏng để điền báo cáo.

- Bộ ba lần lượt là FPS, P95 thời gian khung hình tính bằng ms và số khung trên 50 ms. `dt` là tổng số giây của khoảng. FrameWindow lấy thời gian PreRender hợp lệ, sắp tăng dần và dùng phần tử thứ ceil(0,95 × n), đánh số từ 1.
- Ghi ba bộ số và P95 lớn nhất cho mỗi nhóm. FPS có trọng số xấp xỉ bằng tổng n chia tổng dt khi đủ ba dòng chi tiết. Nếu chỉ đủ ba bộ số tóm tắt, ghi trung vị FPS của ba khoảng. Không lấy trung bình P95 hoặc suy ra P95 gộp khi thiếu thời lượng từng khung hình.
- So sánh MODEL với AVATAR riêng trên C1 và C2. Ghi độ phân giải, cửa sổ nền, `resized`, `focus changed` hoặc điều kiện chưa biết. Không tự đặt ngưỡng đạt hoặc kết luận nguyên nhân khi điều kiện khác nhau.

## 5. Ghi nhận và đồng bộ

- Tạo thư mục bằng chứng mới bên dưới `projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/evidence/YYYY-MM-DD-HHmmss-windows/`. Lưu `REPORT.md` và khi có dữ liệu thực, lưu `metrics.csv`, `evidence.log`. Nêu phiên bản, tình trạng MCP, cách chạy, số client, điều kiện đo, bảng số liệu, từng mốc QA, lỗi đầu, kỳ vọng và thực tế, giả thuyết kèm mức chắc chắn, cách tái hiện, bước sửa và kiểm tra lại. Xác nhận trạng thái cuối. Không sửa game.
- Chỉ lưu trích đoạn đã lọc liên quan trực tiếp đến lượt chạy. Bỏ tên tài khoản, user ID, token, đường dẫn cá nhân, dữ liệu riêng và gợi ý bí mật. Khi không chạy được, ghi nguyên nhân BLOCKED và bước còn thiếu. Không tạo số đo minh họa.
- Tạo bàn giao mới trong `projects/roblox/handoffs/`, cập nhật trạng thái, bước tiếp theo và lịch sử theo quy tắc Hub. Chỉ commit tài liệu và bằng chứng được phép trên `duongapluc/ai-master-hub`. Kiểm tra main mới nhất, giữ mọi thay đổi khác, cập nhật fast-forward, không force. Đọc lại commit và các tệp từ GitHub. Khi không thể ghi, giữ bản cục bộ và báo CHƯA ĐỒNG BỘ. Nếu chưa kiểm chứng được việc ghi, báo CHƯA XÁC MINH.
- Trả lời ngắn bằng tiếng Việt với bảng bốn nhóm, lỗi cần ưu tiên, các mục chưa kiểm chứng, trạng thái Edit, liên kết báo cáo và commit đã kiểm tra. Không tự chạy lượt thứ hai.
