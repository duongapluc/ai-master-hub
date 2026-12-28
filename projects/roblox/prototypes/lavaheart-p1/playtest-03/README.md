# PHASE SHIFT · Lavaheart P1 / 03

**2026-12-28 · Bản thử độc lập, chờ duyệt.** Chỉ thay đổi chặng đầu từ cổng Obsidian đến sân đền CP1. [Motion 03 đã duyệt](../../../reviews/2026-12-28-motion-03/) được lưu riêng tại [1e70d25](https://github.com/duongapluc/ai-master-hub/commit/1e70d256698f6f56e32701a25d68237954a77cd0). [Bản thử trước](../playtest-02/) còn nguyên.

![Lavaheart P1 nhìn từ cổng vào](Preview.jpg)

## Mở bản thử

- [Lavaheart-P1-03.rbxlx](Lavaheart-P1-03.rbxlx) là tệp Studio độc lập. Dùng đúng hai client. Chưa chạy trên máy Windows. Cả 16 khóa âm là 0 nên chưa nghe được hiệu ứng tùy chỉnh trong Studio.
- Tải đầy đủ thư mục này gồm `archive`, `SHA256SUMS` và `restore.py`. Từ thư mục này chạy `python restore.py` để ghép MP4 và ZIP. Chương trình kiểm tra SHA-256 của bốn tệp và không ghi đè tệp đã có.
- `Lavaheart-P1-03.mp4` dài 43 giây. Xem cảnh từ đầu, bài nhảy và đáp ở 00:19, góc chậm ở 00:22, sáu phản ứng bất lợi lần lượt từ 00:25. Bản dựng 3D và phối âm ngoại tuyến dùng ánh sáng và chuyển sắc lava riêng.
- Giải nén `Lavaheart-P1-03-Kit.zip`. Mở `Lavaheart-P1/Nghe-thu.html` để bật nền và nghe từng hiệu ứng. Gói có place, mã Lua, cảnh Blender, motion Blender, GLB cho hai bài nhảy, công cụ tái tạo, 16 WAV, tài liệu và kiểm tra. Xem `CHECKS.md` và `LOCAL_CODEX.md` trong gói.

## Thay đổi

Thêm hai lò rèn, 36 bọt dung nham, đường viền và chi tiết cơ khí trên mỗi làn cùng trang trí sân đền. Giữ nguyên cấu trúc sàn, ba làn mỗi nhịp và luật vai. Mẫu nhẹ 02 trong Studio nhận góc khớp lăn 03 tại chỗ và nhảy mới. Không dịch chuyển hitbox. Bản GLB là rig tùy chỉnh, chưa chuyển hoàn chỉnh sang R15.

Đã tái tạo tệp địa điểm và WAV trùng từng byte. Đã kiểm tra cấu trúc XML, 144 tình huống, 9.648 phép kiểm tra luật, các phiên giả lập, âm nền với ID giả trong bộ thử và 11 đoạn trên mỗi mẫu. Chưa có kết quả FPS, phát âm thanh trong Studio hay hai client thật. [Bàn giao](../../../handoffs/2026-12-28-lavaheart-playtest-03.md).
