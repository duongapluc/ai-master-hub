# Lavaheart P1 / 03 QA R2 · Kiểm lại bản sửa

**PASS cho C2 model transition, QA 05 và phép đo trong phiên Studio Windows ngày 2026-12-29.** Đúng một server và hai client. Server báo `COMPLETE | scripted checks only`. Đã End Session và xác nhận Edit. [CSV](metrics.csv) · [Log đã lọc](evidence.log).

## Hai lỗi QA

- **C2 model transition.** C1 Anchor chờ model 0,46 giây và C2 Phase chờ 11,15 giây. Cả hai xác nhận 2/2 avatar và 2/2 model có phần đầu. Ngưỡng 4 giây cũ sẽ hết trước khi C2 sẵn sàng trong lượt này. Bộ QA mới chờ đủ avatar và camera trước khi xác minh model. Nếu hết hạn, log chỉ rõ model nào thiếu. Chưa xác định vì sao C2 cần 11,15 giây.
- **QA 05.** C1 Anchor gửi lệnh khi đứng ngoài vùng và nhận `out-of-range`. Về lại vùng chọn, C1 gửi cùng lệnh và nhận `wrong-lane`. Cả hai client đều giữ `epoch=1, serial=2, step=choose, leg=1` sau từng phép thử. Chỉ người chọn nhận thông báo. Bộ QA đối chiếu lý do hiện có của server với đúng người, lượt và bước đang thử.
- **Hồi quy.** R2 trước sửa dừng khi C2 trễ 6 giây và báo đạt nhầm khi người chọn đứng sai vị trí. Bộ sửa đạt 40/40 ca mô phỏng Luau, gồm model trễ, model thiếu, thông báo sai vị trí, thông báo khác, không có thông báo và cả hai cách phân vai.

## FPS và P95

Studio `0.751.0.7511605`. Chạy F7 đúng một lần lúc 00:07:47 UTC+7. Mỗi client bình ổn 3 giây sau khi cả cặp xác nhận chế độ đã sẵn sàng, sau đó ghi ba khoảng ít nhất 5 giây. Camera cố định ở cảnh bờ. Cả bốn nhóm có viewport 962 × 646. Log không ghi cờ resize hoặc mất tiêu điểm trong lúc đo. Tiêu điểm lúc bắt đầu từng khoảng và mức đồ họa chưa được xác minh.

| Nhóm | Ba bộ FPS / P95 (ms) / khung trên 50 ms | FPS có trọng số | P95 cao nhất (ms) | Tổng khung trên 50 ms |
| --- | --- | ---: | ---: | ---: |
| C1 MODEL | 54.2/38.7/2 · 45.4/43.7/7 · 45.6/46.8/8 | 48.39 | 46.8 | 17 |
| C1 AVATAR | 42.9/45.8/8 · 35.9/63.1/22 · 42.4/52.5/12 | 40.40 | 63.1 | 42 |
| C2 MODEL | 47.3/38.5/5 · 43.2/41.5/5 · 46.2/36.3/3 | 45.56 | 41.5 | 13 |
| C2 AVATAR | 43.0/42.0/3 · 37.4/60.5/23 · 38.9/55.2/12 | 39.77 | 60.5 | 38 |

Trình đọc R2 đối chiếu và xuất đủ **12/12** khoảng. FPS có trọng số tính bằng tổng số khung chia cho tổng thời lượng. Mỗi số P95 cao nhất là mức cao nhất trong ba khoảng. MODEL có số đo tốt hơn AVATAR trên cả hai client trong lượt này. Lượt thử không đảo thứ tự hai chế độ để đối chứng nguyên nhân.

## Các kiểm tra còn lại

| Ca | Kết quả trong phiên |
| --- | --- |
| Vai, trường gợi ý riêng, bọt dung nham và giảm VFX | PASS |
| Rơi khi nâng cầu | PASS. Đội reset, giữ vai. C1 ghi Lift=0, Effort=0, Land=1. |
| Nhảy thật và 11 preview mỗi client | PASS theo script. Nhảy thật và preview số 5 đều ghi Lift=1, Effort=1, Land=1 trên từng client. |
| Ping Chờ và Đi ngay | PASS hai chiều |
| Relay, hai chặng cầu và CP1 | PASS. Relay và CP1 đều chờ đủ cặp. |
| Chơi lại | PASS. Một phiếu giữ CP1. Hai phiếu trở về lượt 3 và đồng bộ. |

Avatar gốc của hai client được xác nhận R15. Chưa xác minh rig tùy chỉnh, chất lượng tạo dáng hoặc âm thực tế với 0/16 ID. Reconnect đúng UserId sau CP1 vẫn BLOCKED.

## Phạm vi và kết thúc

Bản thử có SHA-256 `cf85dfb2cea0fbceecf669ba97c32d03cef0cdf9471207956fa0a62f5d40d84f`, 4.954.589 byte. Build chuẩn tái tạo đúng byte đã chạy. So sánh với [R2 trước sửa](https://github.com/duongapluc/ai-master-hub/blob/42728e827fe6908b0ed03c1ac78d7ae1f5be3fc7/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Lavaheart-P1-03-QA-R2.rbxlx) xác nhận chỉ hai nguồn `P1Diagnostics03` đổi trong place. Studio tự chuyển Compatibility sang Voxel trong bộ nhớ lúc mở. Hash của hai bản đều được kiểm tra sau lượt chạy. Không sửa gameplay, đổi Rojo, Save hay Publish.

MCP xác minh cửa sổ Edit trước và sau phiên. Các tiến trình test có lúc báo không phản hồi trên MCP nên số liệu lấy từ Output server và log riêng của từng client. End Session đã đóng server và hai cửa sổ thử. Bản sửa và bản đối chiếu còn ở Edit.
