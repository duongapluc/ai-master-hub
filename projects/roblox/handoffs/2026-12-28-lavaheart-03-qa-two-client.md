# 2026-12-28 · PHASE SHIFT · Codex · Kiểm thử Lavaheart P1 / 03

Chủ dự án yêu cầu tự mở Studio, chạy hai client và kiểm tra các hạng mục còn chờ sau [bca2b52](https://github.com/duongapluc/ai-master-hub/commit/bca2b52410c811c88d45cba4b7be30859970fff0). Phiên Linux không có máy chủ MCP Studio hay quyền điều khiển máy Windows. Không có phiên Studio được khởi chạy, không có kết quả thời gian thực. Chưa chỉnh sửa bản gốc, dự án Windows, cài plugin hoặc phát hành.

## Bằng chứng ngoại tuyến

- SHA-256 place gốc khớp. Bộ 03 khôi phục đúng SHA-256 của cả bốn tệp. Kiểm tra cấu trúc 14 script và hình học, 144 kịch bản luật cùng 9.648 phép kiểm tra logic, 11 đoạn mỗi mẫu, mô phỏng HUD và phiên chơi đạt.
- 16 tệp WAV stereo có tín hiệu cả hai kênh, biên độ đỉnh dưới 0,83 toàn thang, vòng sôi 12 giây. 16 ID ở AudioIds vẫn bằng 0. Phát tiếng trong Studio chưa chạy.
- Phase có 15 xương trong GLB nhảy, Anchor có thêm Scarf. Place lưu lớp khối nhẹ và không có rig nhân vật tùy chỉnh R15 hoàn chỉnh. Không lấy RigType của avatar nền để kết luận về lớp này.
- [Bộ QA](../prototypes/lavaheart-p1/playtest-03/qa-two-client/) có hai script bổ sung, chỉ thêm lối gọi vào Playtest và HUD. Kiểm tra XML, cú pháp Lua, đối chiếu máy chủ gốc, mẫu hiển thị và giao diện trong bản sao đạt. Năm trường hợp điều phối giả lập đạt gồm thiếu client, thừa client, tín hiệu đáp lặp, đủ cặp và đảo vai. Các nhánh thất bại phải báo dừng, không được coi là hoàn tất.

## Việc còn lại

Dùng hướng dẫn bộ QA chạy duy nhất một phiên hai client, lưu báo cáo và thông tin cửa sổ đang có tiêu điểm. Đối chiếu FPS, P95, khung trên 50 ms, vai, rơi, hai lần nâng cầu, CP1 và chơi lại. Cần xác thực thủ công mức dễ đọc của ba làn, độ tự nhiên và va xuyên của mẫu, phản hồi của người chơi và phát tiếng khi có ID. Không tự gán tài sản. Trở về Edit. Bốn client thật vẫn hoãn. Chưa có quyết định duyệt map mới.
