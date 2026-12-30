# The Awakening · Kiểm thang và tuyến đi Docking R2

**PASS cho ca lọt khe ở bến trên và chuyến thang hai chiều.** Ngày 2026-12-30. Một phiên xác nhận bản phát hành trong Studio 0.751.0.7511608 với đúng hai client. Hai lượt chẩn đoán trước đó đã kết thúc trước khi chạy bản này.

Bản gốc [nghiêng khoảng 55° và làm Anchor lọt khe](../roblox-01/evidence/2026-12-30-lift-two-client/REPORT.md). Khi thử sàn nằm ngang, cabin dừng cách bến trên khoảng 1,08 stud và phép đo chồng lấn chỉ vào collider dốc. Bản Docking R2 căn hai điểm gắn ray cùng hướng, lùi góc hai dốc khỏi vùng cabin chạy, thêm vạch vàng ở mép bến. Script dựng kiểm cạnh của collider dốc so với mép bến.

| Ca thực tế | Kết quả |
|---|---|
| Cooling Sanctum và CP2 | PASS. Cầu mở qua quét, ping, cần nước và van đúng. CP2 chờ đủ hai bệ. |
| Khởi hành | PASS. Cabin đứng yên khi chỉ có Anchor. Cả hai lên cabin và cập bến trên, máu nguyên. |
| Lối vào cabin từ bến trên | PASS. Cả hai đi ra và đi bộ trở vào. Anchor qua hàng x≈19 từng bị lọt. |
| Đi xuống và ra bến dưới | PASS. Cả hai vẫn trên cabin khi cập bến và bước ra. Phép đo tại hai bến cho góc nghiêng gần 0°. |
| Đường vòng và Gác Đá Cổ | PASS. Cả hai đi hết bốn dốc, tới Tầng nghỉ 2 rồi lần lượt đi–về Gác Đá Cổ. |
| Cổng cuối | PASS. Một bệ giữ cổng đóng, hai bệ đúng vai mở cổng. Hai người qua ngưỡng, máu nguyên. |
| Gọi cabin trống, kiểm rơi lava có chủ đích, FPS | CHƯA CHẠY trên bản Docking R2. |

Lần bấm **E** đầu ở bến trên khi vừa vào mép cabin chưa làm cabin chạy xuống. Đưa Anchor vào sâu hơn khoảng 2 stud rồi bấm lại thì khởi hành. Chưa xác định prompt nào nhận lần bấm đầu.

Đã kết thúc phiên và xác nhận bản phát hành về Edit. Không Publish. [Dữ liệu quan sát đã lọc](observations.json).
