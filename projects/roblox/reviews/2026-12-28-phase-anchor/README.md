# PHASE SHIFT · Bộ duyệt nhân vật 01

**2026-12-28 · ĐÃ DUYỆT TOÀN BỘ ĐỂ THỬ TRONG ROBLOX STUDIO.** Chủ dự án đã duyệt [phiên bản 62b56f53](https://github.com/duongapluc/ai-master-hub/tree/62b56f53ca9ede813d2b65b7ace63763a7199f02/projects/roblox/reviews/2026-12-28-phase-anchor) của Phase và Anchor, gồm hai mẫu 3D, ngoại hình, trang phục, chuyển động, hiệu ứng hình ảnh và âm thanh tương tác của 9 cảnh bên dưới. [Hai hình tham chiếu V1.0](../../PHASE_SHIFT_CHARACTER_DESIGN.md) vẫn là cơ sở thiết kế. Chưa chạy thử trong Studio hoặc phát hành. Xem [bàn giao](../../handoffs/2026-12-28-phase-anchor-approved.md).

![Phase và Anchor](Phase-Anchor.jpg)

## Xem nhanh

- [Video 48 giây bản nhẹ](Phase-Shift-Preview.mp4) · [Ảnh](Phase-Anchor.jpg) · [Âm thanh 36 giây MP3](Phase-Shift-SFX.mp3) · [WAV](Phase-Shift-SFX.wav). Có thể dùng Download raw file trên GitHub để mở trực tiếp bằng trình phát.
- [Astral Scout · Phase](3D/Astral-Scout_Phase.glb) và [Ember Nomad · Anchor](3D/Ember-Nomad_Anchor.glb) là mẫu tĩnh. [Tệp Blender](3D/PHASE-SHIFT.blend) chứa chuyển động của cặp nhân vật theo 9 mốc. Bối cảnh, ánh sáng, hiệu ứng, âm thanh và đoạn đổi thiết bị đầu phim được dựng riêng trong video.
- 00–09 giây xem trang phục và thiết bị. 09–12 giây đối chiếu thiết bị trên hai bộ đồ. Máy chủ vẫn bốc thăm một lần khi đủ cặp, mỗi người có 50% cơ hội nhận Phase và người kia nhận vai còn lại. Không có lựa chọn vai trước trận.

| Giây | Map | Giây | Map | Giây | Giao thoa |
|---|---|---|---|---|---|
| 12–16 | Lavaheart Cavern | 24–28 | Skyforge | 36–40 | Emberroot |
| 16–20 | Tide Vault | 28–32 | Verdant Paradox | 40–44 | Drowned Echo |
| 20–24 | Echo Ruins | 32–36 | Rift Engine | 44–48 | Fractured Horizon |

Mỗi cảnh minh họa một đoạn phối hợp. Ba cảnh giao thoa chỉ minh họa một cặp trong đội bốn người. Phản ứng trang trí khoảng 0,6 giây. Âm thanh gồm 5 WAV từ Lavaheart P1, 5 mẫu mới và 9 bản phối theo cảnh.

## Khôi phục gói gốc và phiếu nhận xét

Tải đủ ba phần [001](original/Phase-Shift-Review-Kit.zip.001), [002](original/Phase-Shift-Review-Kit.zip.002), [003](original/Phase-Shift-Review-Kit.zip.003) vào cùng một thư mục trống. Do giới hạn mỗi lần gửi, gói gốc được chia theo byte. Trong **Command Prompt** tại thư mục đó, chạy

```bat
copy /b Phase-Shift-Review-Kit.zip.001+Phase-Shift-Review-Kit.zip.002+Phase-Shift-Review-Kit.zip.003 Phase-Shift-Review-Kit.zip
certutil -hashfile Phase-Shift-Review-Kit.zip SHA256
```

- ZIP gốc 34.689.254 byte, SHA-256 `d299013063d8a0f154037145f4e1e87751b16522f6581b6820fdaea6618854ff`.
- Video gốc `Phase-Shift/Phase-Shift-Review.mp4` có SHA-256 `6dac9da18710b6ecbab1c511c076b3519cb3521b149cb5a16f300ce2c8699aa0`. [Mã SHA-256 của từng tệp tải riêng](SHA256SUMS).
- Giải nén toàn bộ, mở `Phase-Shift/DUYET.html`, xem từng đoạn, nghe riêng từng âm và tải phiếu TXT trước khi đóng. Phiếu lưu trên máy người duyệt. Chỉ ghi phản hồi vào Hub khi chủ dự án cung cấp.

## Kết quả kiểm tra ngày 2026-12-28

- Ghép lại ba phần khớp từng byte với ZIP gốc. Kiểm tra CRC và nội dung 28 tệp đạt. Video gốc 1280 × 720, H.264/AAC, 1.152 khung hình, 48 giây. Bản nhẹ giữ nguyên luồng âm thanh.
- Blender đọc được hai GLB với 10.832 và 12.048 tam giác tương ứng. Kiểm tra 270 phép biến đổi trong không gian 3D đạt. Chuyển động dùng khối cứng liên kết. Chưa có rig R15, chưa kiểm tra va chạm hay chuyển thành Roblox Animation.
- Kiểm tra mô phỏng giao diện ngoại tuyến đạt với 10 mục, tệp âm và xuất TXT. Chưa thử trên trình duyệt Windows thực tế.
- Chạy lại [P1 độc lập](../../prototypes/lavaheart-p1/) bằng `python3 tests/verify.py`, `texlua tests/rules.lua`, `texlua tests/session.lua`. Cấu trúc đạt, 144 kịch bản phân vai và đường đi với 9.648 phép kiểm tra đạt. Mô phỏng server và HUD đạt với thử lại, thao tác cũ, CP1, phân vai, chết, người thứ 3–4 và mất kết nối.
- Chưa tích hợp RobloxGame, chưa chạy 2 client thật, hoãn 4 client thật. Chưa đánh giá cảm giác chơi hoặc mức độ dễ nhận biết trong Studio. [Bàn giao trước khi duyệt](../../handoffs/2026-12-28-phase-anchor.md).
