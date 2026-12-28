# Bàn giao P1 / 03 · QA R2 · 2026-12-28

Yêu cầu của chủ dự án là sửa bốn trường hợp bị bỏ sót, kiểm tra lại, lưu Master Hub và gửi tệp Studio cho hai người. Nguồn là [bản QA 20869b5](https://github.com/duongapluc/ai-master-hub/commit/20869b544283ed9b6721513f16137a46b36a13ed) cùng [báo cáo 5400fd0](https://github.com/duongapluc/ai-master-hub/commit/5400fd09969f13c17efd741e599bd20ac1f54dd4).

## Kết quả

Đã lưu [bản QA R2](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/) riêng. Bản cũ vẫn còn. Chỉ hai script chẩn đoán trong place thay đổi. Bản mới dừng nếu C1 rơi mà thiếu Land, lặp Land, có Lift hoặc Effort. Khi nhảy thật hoặc xem thử, mỗi client phải yêu cầu Lift, Effort, Land đúng một lần. Máy chủ xác minh nội dung phản hồi. Khi lỗi, ghi bước, client, tên tín hiệu, số kỳ vọng và số quan sát.

Trong [kết quả mô phỏng](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/results.txt), cùng bốn đầu vào lỗi cho kết quả 0/4 trước sửa và 4/4 sau sửa. Tổng 35/35 kỳ vọng đạt. Đã đối chiếu XML, kiểm tra Playtest với sự kiện giả lập và chạy lại 144 kịch bản luật. Không thay đổi asset ID hay mã trò chơi. Không Publish.

## Còn chờ

Phiên Linux không có Studio MCP. Chưa chạy thực tế, chưa đo FPS hoặc P95, chưa xác nhận âm thanh hay rig R15 tùy chỉnh. Mở tệp R2, khởi động duy nhất một phiên **Server & Clients** với đúng 2 client bằng F7. Thu báo cáo P1QA, ghi rõ cửa sổ đang có tiêu điểm, theo dõi thời điểm nhân vật quay về bờ, chọn End Session rồi xác nhận Edit. Việc sửa QA chưa phải quyết định phê duyệt bản đồ.
