# The Awakening Roblox 01 — kiểm tra khởi động

Ngày 2026-12-30. Studio 0.751.0.7511608, chế độ Server & Clients, đúng 2 client. Bản Roblox nối Cooling Sanctum với The Awakening qua cổng sau CP2. Bản Blender gốc lấy từ Master Hub tại `52eda231`, bản Cooling từ `2746fb70`.

| Hạng mục | Kết quả | Quan sát |
|---|---|---|
| Khởi động server và phân vai | PASS | Hai người kết nối, một Phase và một Anchor. Script Awakening sẵn sàng. |
| Trạng thái ban đầu | PASS | Cổng CP2 đóng. Cabin ở bến dưới. |
| Art và HUD trên mỗi client | PASS | Mỗi client có art Awakening, HUD và đủ 8 nhóm mesh với tổng 17.408 tam giác cho cả bản nối. |
| Cấu trúc place | PASS tĩnh | 31 mặt đi và bệ P3. Controller CP2 và đối tượng cửa gốc được giữ nguyên. |
| Va chạm, qua CP2, thang, lava, hồi sinh và cổng cuối | CHƯA CHẠY | Chủ dự án kiểm bằng tay theo [checklist](README.md#kiểm-vật-lý-bằng-tay). |
| Kết thúc | PASS | Đã dừng phiên và xác nhận place về Edit. Place ở dạng file cục bộ. |

Nhịp lava, tốc độ thang và dùng lại CP2 để hồi sinh là lựa chọn của bản thử. [Log khởi động](evidence.log) và [kiểm tra tĩnh](static-checks.log) đi kèm.

`ps_technical_architect` rà soát ranh giới CP2 và đồng bộ hai vai. Cấu hình vai trò yêu cầu Astra/high. Model và mức suy luận thực tế chưa xác minh độc lập. Điều phối chính vận hành Studio.
