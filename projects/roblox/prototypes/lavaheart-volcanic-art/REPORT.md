# Lavaheart Cavern · Kiểm tra hình ảnh Volcanic Art V3

Ngày 2026-12-30. Nguồn hình học và vật liệu từ Blender 5.3.1. Hai lượt kiểm bản V3 trên Studio 0.751.0.7511608, chạy tuần tự với một server và đúng 2 client mỗi lượt.

| Thử thách | Kết quả quan sát |
|---|---|
| The Molten Crossing | Cả hai client tải 3/3 nhóm mới, 11.528 tam giác gồm sông lava, sáu thác và vỏ basalt. Đối chiếu góc nhìn ngang cầu sau khi làm mượt màu và giảm bloom. |
| Cooling Sanctum | Cả hai client tải đủ 8/8 nhóm art từ bản Cooling–Awakening gốc và nhóm mới cho nước rỉ. Góc nhìn từ cần nước cho thấy mặt nước và sự phân tách giữa ánh sáng hồ với nền đá. |
| The Awakening | Hai client nhận đủ hai nhóm mới của place, tổng 3.384 tam giác. Dời mặt lava lên 3 stud trong phiên kiểm hình ảnh. Hai client đều đo lớp vỏ nứt cao hơn tâm mặt lava 0,2125 stud ở cao độ đã đổi. |

Lượt đầu chỉ tải được 6/8 nhóm art cũ khi hai client phải tự cấp phát EditableMesh. Bản V3 tạo nội dung mesh tạm trong phiên server, giải phóng mesh làm việc và giữ đủ 8 nhóm gốc cùng hai nhóm mới. Các mesh bổ sung đều tắt va chạm, chạm và truy vấn.

Kiểm tra XML xác nhận cây Workspace và toàn bộ script gameplay phía server trùng bản gốc trước và sau khi dựng. Studio đã End Session và trở về Edit. Báo cáo xác nhận hiển thị, chưa chạy lại toàn bộ tuyến vật lý, hồi sinh hoặc benchmark FPS ở cả ba thử thách. [Dữ liệu quan sát](observations.json).

Bản này gồm hai place thử riêng. CP1 đánh dấu điểm kết thúc Molten Crossing và điểm vào place Cooling Sanctum. Roblox tái tạo hình học và bảng màu theo Blender bằng mesh và ánh sáng trong game. Vật liệu thủ tục và hoạt ảnh vật liệu của Blender chưa được bê nguyên sang Studio. Phiên cục bộ, không Publish.
