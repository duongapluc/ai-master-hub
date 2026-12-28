# Lavaheart P1 / 03 · Kết quả kiểm tra 2026-12-28

**Phiên hai client trong Studio bị chặn trước khi khởi chạy.** Người dùng xác nhận đã đăng nhập và bật Quick Connect trên Windows. Môi trường thực thi là Linux. Danh sách công cụ không có `list_roblox_studios` nên không thể gọi. `codex mcp list` trong môi trường này không có máy chủ nào. Chưa xác định trạng thái MCP trên máy Windows.

Nguồn là [commit 20869b5](https://github.com/duongapluc/ai-master-hub/commit/20869b544283ed9b6721513f16137a46b36a13ed) và [bản QA](../../Lavaheart-P1-03-QA.rbxlx). Không chỉnh sửa place, không khởi chạy client Studio, không Publish. Không có phiên do tác nhân tạo để kết thúc. Chưa xác minh Edit trên Windows.

## Bằng chứng và giới hạn

| Hạng mục | Kết quả | Bằng chứng |
| --- | --- | --- |
| Tệp kiểm thử | Khớp | SHA-256 `55645e4b3f078a679c222dd97587e320d7575cd0a14b05b88c75c4f015338fa8`. Tám tệp QA làm việc khớp mã blob ở commit yêu cầu. Kiểm tra phục hồi SHA-256 đạt cho bốn tệp của gói 03. Cả 59 tệp làm việc trùng nội dung ZIP. |
| XML và mã Lua | Đạt ngoại tuyến | Cú pháp 16 script và plugin qua texlua. Các kiểm tra luật, giao diện, âm giả lập, mẫu hiển thị và cửa sổ khung hình được chạy lại với 14 script trò chơi lấy trực tiếp từ XML QA trong thư mục tạm. |
| Multiplayer | Chưa chạy trong Studio | 144 tình huống, 9.648 phép kiểm tra luật và 5 ca điều phối giả lập đạt. Ca thiếu và thừa chỉ sử dụng dữ liệu giả lập. Không chứng minh đồng bộ trên mạng hay giao diện thực. |
| FPS, P95, khung trên 50 ms | Chưa đo | Chỉ xác minh phép tính trên hai dãy đầu vào tổng hợp. Không có mẫu thời gian kết xuất từ client, không ghi FPS giả lập vào kết quả thực. |
| Hoạt ảnh | Kiểm tra cấu trúc | Hai mẫu, mỗi mẫu 11 đoạn, tổng 435 phần hình khối. Chưa quan sát độ trượt chân, va xuyên, phân biệt làn và nhịp đáp trong Studio. |
| R15 | Chưa hoàn chỉnh | GLB nhảy của Phase có 15 xương, Anchor có 16 gồm Scarf, mỗi tệp có một animation với 180 mẫu. XML không có MeshPart, Motor6D, Bone hay Humanoid dựng sẵn. Bản thử dùng lớp khối nhẹ trên avatar. RigType của avatar mặc định không xác nhận rig tùy chỉnh. |
| Âm thanh | Tệp đạt, phát trong Studio bị chặn | 16 WAV PCM16 stereo 48 kHz có tín hiệu cả hai kênh. Đỉnh lớn nhất −1,619 dBFS. Lava dài 12 giây. 16 ID đều bằng 0. Đếm tín hiệu không xác nhận đã nghe được. |

## Phân tích các trường hợp bị bỏ sót

[Chương trình tái hiện](audit.py) thay đổi đầu vào giả trong thư mục tạm, giữ nguyên mã của cả hai script chẩn đoán và máy chủ. [Kết quả thô](observed.txt) gồm một ca chuẩn và tám biến thể. Các dòng COMPLETE bên trong tệp này chỉ là phản hồi của bộ điều phối trong mô phỏng.

1. **Rơi lúc nâng cầu.** [Client](<https://github.com/duongapluc/ai-master-hub/blob/20869b544283ed9b6721513f16137a46b36a13ed/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client/Diagnostics.client.lua#L185-L201>) ghi chênh lệch hai bộ đếm. [Máy chủ](<https://github.com/duongapluc/ai-master-hub/blob/20869b544283ed9b6721513f16137a46b36a13ed/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client/Diagnostics.server.lua#L98-L102>) chỉ nối số vào báo cáo. Khi giả lập không phát Land, phát Land hai lần hoặc phát cả Lift khi rơi, cả ba trường hợp đều trả COMPLETE. Cần đối chiếu trạng thái Freefall, Landed, thời điểm đổi lượt và vị trí hồi sinh. Phân biệt cú rơi chạm sàn với dịch chuyển về bờ. Đặc biệt kiểm tra Land lặp sau reset.
2. **Nhảy xem thử.** [Đoạn kiểm tra](<https://github.com/duongapluc/ai-master-hub/blob/20869b544283ed9b6721513f16137a46b36a13ed/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client/Diagnostics.client.lua#L157-L162>) bỏ qua Effort. Thiếu Effort ở C2 vẫn trả COMPLETE. Thiếu Land khiến kịch bản dừng với nhãn `cue count Lift`, dù tín hiệu bị thiếu là Land. Nên báo riêng số lần từng tín hiệu Lift, Effort và Land. Phần kiểm tra nhảy vật lý có kiểm tra cả ba ở [dòng 143–149](<https://github.com/duongapluc/ai-master-hub/blob/20869b544283ed9b6721513f16137a46b36a13ed/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client/Diagnostics.client.lua#L143-L149>).
3. **Những lỗi bộ kiểm tra đã phát hiện.** Khi giả lập C2 lệch serial, tiết lộ đường quá sớm hoặc đầu nhân vật đứng yên, luồng đều dừng đúng bước. Kiểm tra thay đổi CFrame ở một thời điểm chưa đủ để kết luận hoạt ảnh tự nhiên.

Các phát hiện trên liên quan đến độ bao phủ và nhãn báo lỗi của bài kiểm tra. Chưa kết luận trò chơi thật phát tiếng sai. Giữ nguyên bản 03 để chạy đối chứng.

## Tái hiện ngoại tuyến

Từ thư mục `qa-two-client` lấy tại commit nguồn, dùng Python 3, texlua và thư mục `Lavaheart-P1` đã giải nén từ ZIP gốc. Đặt `PATH_TO_P1` thành đường dẫn đến thư mục có `src` và `tests`.

```text
python verify_qa.py ../Lavaheart-P1-03.rbxlx
python test_flow.py PATH_TO_P1
python evidence/2026-12-28-20869b5/audit.py . PATH_TO_P1
```

Tệp audit.py và observed.txt nằm trong commit báo cáo. Khi dùng nguyên thư mục ở commit này, các script QA vẫn trùng bản nguồn.

## Cần chạy tại máy Windows

Theo [hướng dẫn chạy](../../README.md), chỉ một phiên Server & Clients với đúng 2 client. Lưu các dòng P1QA và lỗi đầu tiên kèm bước dừng. Ghi cửa sổ có tiêu điểm, kích thước và ba mẫu 5 giây của mỗi chế độ MODEL và AVATAR trên từng client. Tách FPS, P95 tính bằng ms và số khung vượt 50 ms. Đối chiếu vai, trạng thái, qua cầu, chờ cả hai tại CP1, bỏ phiếu, nhảy và rơi. Không tự tải tài sản. Chọn End Session, xác nhận Edit. Không Publish.
