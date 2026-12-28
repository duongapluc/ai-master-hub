# Giao việc cho Codex Local · Lavaheart P1

Chủ dự án đã duyệt bộ 01 và 02 và yêu cầu kiểm thử thực tế map 1. Đọc AGENTS.md tại RobloxGame nếu có, đối chiếu Master Hub và README.md trong gói. Dùng bản độc lập ở đây. Giữ nguyên mã nguồn dự án Windows và công việc chưa lưu. Không bật Rojo, không mở Blender, không kiểm tra RAM, không tải asset lên mạng và không Publish.

1. Kiểm tra kết nối Studio tại máy chạy Codex. Đối chiếu đúng place bằng Workspace.Lavaheart, ReplicatedStorage.Showcase và ServerScriptService.CheckRules. Nếu có nhiều cửa sổ, chỉ dùng đúng bản thử. Không dùng kết quả Edit thay cho Play.
2. Chạy một phiên Server & Clients với đúng hai client. Nếu MCP chỉ chạy solo, ghi rõ và dùng giao diện Studio cho hai client khi có quyền điều khiển. Khi không thể chạy, không suy diễn PASS. Xem [P1][rules] ở Output server và kiểm tra lỗi khởi động trước.
3. Chơi không mic. Kiểm tra thông tin riêng, ping, lựa chọn sai, rơi khi cầu đang nâng, giữ vai, đổi người báo tin ở bệ giữa và CP1 đòi cả hai cùng có mặt. Ghi Output từng client và server. Kiểm tra chơi lại cần hai phiếu. Không đánh giá 50/50 chỉ từ một vài lượt.
4. Dùng MẪU 02 và AVATAR để so sánh cùng góc camera, cùng vị trí. Xem động tác khi ở đầu lượt hoặc sau CP1. Quan sát cả hai màn hình khi nhảy, tới bệ giữa, hồi sinh và đổi vai. Đo ít nhất ba cửa sổ 5 giây liên tiếp cho từng chế độ trên cả hai client, loại cửa sổ chưa tải xong. Ghi riêng FPS, P95, số khung trên 50 ms, firstWait, lỗi và điều kiện đo. Ghi âm thanh chưa kiểm chứng khi thiếu ID.
5. End Session, xác nhận trở về Edit. Cập nhật Master Hub sau mỗi thay đổi, không gửi log chứa dữ liệu riêng hoặc thông tin đăng nhập. Giữ riêng kết quả luật mô phỏng, hai client thực và phản hồi người chơi. Bốn client thực DEFERRED.
