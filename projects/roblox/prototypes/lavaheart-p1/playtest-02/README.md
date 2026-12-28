# Lavaheart P1 / 02 · Thử hai client

**PARTIALLY VERIFIED · 2026-12-28.** [Mở tệp cho Studio](Lavaheart-P1-02.rbxlx) hoặc [tải gói đầy đủ](Lavaheart-P1-02.zip) gồm place, mã, 15 tệp WAV, nguồn dựng cảnh, mô-đun chuyển động, kiểm tra và tài liệu. Tệp trong ZIP giống bản tải riêng. [Bản gốc](../) giữ nguyên.

1. Mở tệp cục bộ bằng Roblox Studio. Chọn Server & Clients, đúng 2 client, F7. Đọc [hướng dẫn](GUIDE.md) và [quy trình cho Codex Local](LOCAL_CODEX.md).
2. Kiểm tra hai vai khác nhau, dấu riêng, hai lượt báo tín hiệu và khóa cầu, rơi trong khi nâng, đến đền cùng lúc, hồi sinh và hai phiếu chơi lại. Kiểm tra Output server và hai client riêng biệt.
3. Dùng MẪU 02 và AVATAR ở cùng vị trí, góc nhìn và cài đặt. Ghi ba khoảng 5 giây cho mỗi chế độ và mỗi client, phân biệt cửa sổ đang hoạt động với cửa sổ nền. Ghi FPS, P95 theo ms, số khung trên 50 ms, elapsed và firstWait. Không lấy số từ thử nghiệm Lua làm số đo thực.
4. End Session và xác nhận trở về Edit. Không Publish.

## Thay đổi

- Dựng hai hình đại diện thử nghiệm từ hình học của bộ 02 với 435 khối tổng cộng, tách trang phục theo chỗ và phụ kiện theo vai. Gắn chuyển động theo các khớp, giữ nhân vật Roblox bên dưới để điều khiển, chạy và va chạm. Đây là lớp hiển thị đơn giản hóa. Chưa gắn xương cho mesh GLB nguyên bản.
- Nút XEM THỬ minh họa 11 đoạn ở client đang bấm khi bắt đầu lượt hoặc đã thắng. Không kích hoạt sát thương hay dịch chuyển thật. Nóng tại bệ giữa có một giọt mồ hôi, không khóa thao tác. Âm theo sự kiện đã nối trong mã, 15 ID mặc định bằng 0. Cần ID được cấp quyền trước khi nghe trong Studio.
- Mô-đun CheckRules khởi chạy với trạng thái riêng trong Studio. Bảng đo dùng khung hình client và Output cục bộ. Không gửi số liệu ra ngoài.

## Kiểm tra đã thực hiện

| Hạng mục | Kết quả |
|---|---|
| Dựng lại bằng Python, XML v4, tham chiếu, đồng bộ 14 script, ánh xạ Rojo, 6 làn, 3 sàn, 63 đèn và 15 WAV | PASS tĩnh, bản dựng lặp lại khớp SHA-256 |
| Luật vai, đường đi và chơi lại | PASS 144 trường hợp, 9.648 phép kiểm tra trên texlua |
| Mô phỏng dịch vụ server, HUD, CP1, người thứ 3 và 4, rơi, thông điệp cũ, kết nối lại | PASS Lua với dịch vụ giả lập |
| Mô phỏng hiển thị 2 hình, 11 đoạn mỗi mẫu, đổi vai, nút chuyển chế độ, sức khỏe và dọn tài nguyên | PASS dữ liệu khớp và luồng xử lý, chưa đánh giá hình ảnh runtime |
| Mô-đun thống kê khung hình | PASS hai cửa sổ tổng hợp |
| Studio, hiệu năng thật, phản hồi người chơi, kiểm thử Luau trên engine | NOT RUN. Đã kết nối tiện ích Roblox Studio, phiên đám mây chưa thấy phiên Studio để điều khiển |
| Âm thanh trong Studio | BLOCKED, chưa có ID |
| Bốn client thật | DEFERRED |

SHA-256 của place là `261b795e58b95752faaca39bc109fcaa305033406ff4fc3d6cc502118d2988ef`. SHA-256 của ZIP là `7914704c307c6396ffd4d2fae1239975bf091a4f0d65fb1e931c748af0879452`.
