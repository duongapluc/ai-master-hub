# Bàn giao Lavaheart P1 / 03

**2026-12-28 · PHASE SHIFT · Codex**

Người dùng đã duyệt [Motion 03](../reviews/2026-12-28-motion-03/) và yêu cầu lưu trọn bộ lên Master Hub. Đã xác minh [commit 1e70d25](https://github.com/duongapluc/ai-master-hub/commit/1e70d256698f6f56e32701a25d68237954a77cd0). Người dùng yêu cầu tập trung map đầu tiên, làm rực rỡ và chi tiết hơn, thêm tiếng sôi, chỉnh âm bất lợi và minh họa nhảy có tiếng đáp.

## Bản mới chờ duyệt

Nguồn là [P1 / 02](../prototypes/lavaheart-p1/playtest-02/) và Motion 03. Lưu [P1 / 03](../prototypes/lavaheart-p1/playtest-03/) riêng, gồm place, ảnh, phim và ZIP phục hồi theo README. Hai lò rèn mới cùng cầu và đền chi tiết hơn, giữ nguyên hình học cũ. Mẫu Studio chuyển góc khớp lăn tại chỗ và nhảy sang hình khối nhẹ. Bản dựng chi tiết dùng rig Blender. Cải tiến âm Stun, Weak, Poison, Heat, Frost, Static, Lift, Land và thêm Lava 12 giây. Chưa thay đổi RobloxGame trên máy, chưa tải asset và chưa phát hành.

## Bằng chứng

- XML khớp mô hình và 14 script. 3.201 chi tiết, 68 đèn. So sánh với 02 xác nhận 620 chi tiết bổ sung không va chạm. Tạo lại place và âm khớp từng byte.
- Logic Lua có 144 tình huống và 9.648 phép kiểm tra. Mô phỏng dịch vụ kiểm tra HUD, đường qua CP1, quyền người ngoài cặp, rơi, chết, tiếp đất không lặp, giảm VFX, hai vòng âm với ID giả. Các số khung hình trong mô phỏng là dữ liệu tổng hợp.
- Nhập lại GLB trong Blender 4.3.2, mỗi nhân vật có 180 mẫu. Đã kiểm tra logic nút nghe bằng mô phỏng JavaScript. Chưa nghe thử qua trình duyệt thật. MP4 dựng ngoại tuyến, 1.032 khung hình, H.264 và AAC stereo 48 kHz.
- Môi trường tạo gói chưa có quyền vận hành Roblox Studio trên Windows. Chưa có số đo FPS, độ trễ mạng hoặc phản hồi của người chơi. 16 khóa âm đều bằng 0. Chưa hoàn thiện R15.

## Phiên tiếp theo

Xem phản hồi về video trước khi coi P1 / 03 là bản được duyệt. Mở đúng place độc lập ở Edit. Dùng Server & Clients với đúng hai client, thử vai và lối qua cầu đến CP1, so sánh MẪU 03 với AVATAR, ghi ba khoảng 5 giây cho mỗi chế độ. Kiểm tra riêng cú nhảy thật và nhảy xem thử. Chỉ kiểm tra phát tiếng trong Studio khi có ID hợp lệ được cấp quyền. Theo dõi phát trùng âm Roblox mặc định và độ rõ tín hiệu trên nền lava. Kết thúc phiên và trả về Edit. Giữ nguyên bộ 02 và phạm vi map đầu tiên.
