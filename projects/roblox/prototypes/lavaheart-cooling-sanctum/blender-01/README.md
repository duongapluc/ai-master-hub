# Lavaheart Cavern · Thử thách 2 — Cooling Sanctum

Bản dựng Blender nối khu đền CP1 của The Molten Crossing với hai phòng điều khiển, khoang làm nguội và CP2. Hành lang, hệ thống van và hoạt ảnh minh họa nằm trong cùng tệp. [Thiết kế Lavaheart, mục 4](https://github.com/duongapluc/ai-master-hub/blob/f58b34bf26ed59710a348b8de8ca0eee773e36e2/projects/roblox/PHASE_SHIFT_LAVAHEART_DESIGN_V1.md#4-thử-thách-2--cooling-sanctum-bí-mật-hệ-thống-làm-nguội).

![Cooling Sanctum](Cooling-Sanctum.png)

- [Cảnh Blender](Lavaheart-Cooling-Sanctum.blend)
- [Cửa nối từ CP1](Cooling-CP1-Entry.png) · [Cụm van](Cooling-Valves.png) · [Đường đến CP2](Cooling-CP2.png) · [Phòng tinh thể](Cooling-Crystal-Grotto.png)
- [Kết quả kiểm tra](verification.json) · [SHA-256](SHA256SUMS)
- [Mã dựng](build_cooling_sanctum.py) · [Dữ liệu và quy tắc đề xuất](layout_contract.py) · [Mã đối chiếu cảnh](verify_cooling_sanctum.py)

## Tuyến chơi

1. Hai người rời CP1 qua hành lang có đèn chỉ đường. Phase đi vào phòng bia ký. Anchor đi dọc hệ van đồng và đọc đồng hồ áp suất. Hai hành lang gặp lại nhau ở trước mương lava.
2. Phase khám phá các bia, xác định ký hiệu của đường cấp đang hoạt động và ping ký hiệu. Anchor đối chiếu ký hiệu với van và vùng áp suất cho phép. Cảnh minh họa ba van, với cấu hình hiện tại là C–tam giác. Ba cấu hình giấy dùng để xem xét khả năng chơi lại. Thứ tự và cân bằng còn có thể thay đổi.
3. Phase vận hành cần cấp nước làm nguội từ bệ an toàn. Anchor xác nhận van tương ứng. Nếu chọn nhầm, đèn tam giác và đồng hồ báo trước, sau đó hơi xả vào góc có lan can. Cả hai chỉnh lại van tại chỗ. Làn hơi nằm sau lan can. Hai vai tiếp tục di chuyển và điều chỉnh van từ bệ an toàn.
4. Khi hai thao tác hợp lệ, lava hạ và năm tấm đá basalt lộ lên. Đường đi ổn định trong phần còn lại của lượt để cả hai qua, kể cả người đến sau. CP2 chỉ xác nhận với hai thành viên còn sống của cùng lượt, có mặt trên hai điểm đón, sau khi cầu đã mở.
5. Crystal Grotto là nhánh tùy chọn với dấu tích Rift và hai lối quay lại hành lang của Anchor ở cùng phía mương. Cổng sau CP2 dành cho The Awakening.

Thiết kế đề xuất dùng ping biểu tượng, ký hiệu khắc, nhãn đồng hồ và ánh sáng, để chơi không mic và không cần phân biệt màu. Cả hai vai cần di chuyển và thao tác. Thời lượng 3–4 phút là mục tiêu từ Master Hub, chưa đo. Cả nhóm quay về CP1 nếu rơi trước khi CP2 được xác nhận. Sau CP2, phương án hồi sinh tại CP2 và trạng thái reconnect phải được kiểm trong bản Roblox về sau.

## Xem hoạt ảnh

Mở tệp bằng Blender 5.3.1, nhấn Shift+Mũi tên trái về khung 1, rồi Space để xem. Chọn camera 08–12 trong bộ sưu tập `09 Cameras and light` để đổi góc.

| Khung | Dấu hiệu |
| --- | --- |
| 56 | Phase đọc bia, Anchor kiểm tra áp suất. |
| 84 và 103 | Cảnh báo xuất hiện trước hơi xả khi thử van B. |
| 126 | Hơi tan, cả hai còn ở phòng và có thể thử lại. |
| 157 và 204 | Phối hợp làm nguội, mặt cầu hoàn thành. |
| 239 | Phase tới trước, CP2 chưa xác nhận. |
| 280 | Anchor đến cùng, ký hiệu xác nhận CP2 sáng. |

Các marker Phase và Anchor là hình đại diện cho hoạt ảnh. Quy tắc trong `layout_contract.py` được kiểm bằng các đầu vào mẫu, chưa chạy với người chơi thật. Điều khiển, ping, checkpoint và các tình huống multiplayer mới được minh họa trong Blender. Cần duyệt visual và bố cục trước khi chuyển các tài sản mới vào bản Roblox độc lập.

## Cơ sở và kiểm chứng

- Dựng từ [cảnh Kīlauea đã đồng bộ tại `f58b34b`](https://github.com/duongapluc/ai-master-hub/commit/f58b34bf26ed59710a348b8de8ca0eee773e36e2). Cửa đục phía đông CP1 dùng các modifier cắt có thể tắt trong cảnh mới để đi qua vách có sẵn.
- Đối chiếu 1.018 đối tượng P1 ở ba khung. Kiểm 261 vị trí trên lối vào CP1, 12 tia kiểm độ thoáng và 2 lối nhánh tinh thể. Kiểm 57 mẫu trước và 63 mẫu sau khi cầu mở. Hoạt ảnh phân biệt Phase đến một mình và hai vai cùng xác nhận CP2. Render năm góc bằng Blender 5.3.1.
- Dùng công cụ kiểm tra cảnh Blender, các ca quy tắc mẫu và đối chiếu ảnh render. Phiên này có Caveman cho giao tiếp và dùng quy trình kiểm chứng tương đương khi không tìm thấy skill Superpowers.
