# Lavaheart P1 · Dòng dung nham Kīlauea

Cảnh Blender chỉnh sửa từ bản 03 của map đầu tiên PHASE SHIFT. Phạm vi đi từ cổng Obsidian qua hai nhịp cầu và bệ Relay đến CP1.

![Đường từ cổng qua hai nhịp cầu](Lavaheart-Bridge-Layout.png)

- [Tệp Blender](Lavaheart-P1-Kilauea.blend)
- [Cận mặt dung nham](Lavaheart-River-Detail.png)
- [Góc nhìn từ trên xuống](Lavaheart-Overview.png)
- [Mã dựng cảnh](build_lavaheart.py), [mã kiểm tra](verify_lavaheart.py) và [SHA-256](SHA256SUMS)

## Xem cảnh

Mở tệp bằng Blender 5.3.1. Cảnh mở ở khung 145. Nhấn Space để xem hoạt ảnh, Numpad 0 để xem camera, hoặc F12 để render. Ba camera bắt đầu bằng 05–07 nằm trong bộ sưu tập `06 | Art review cameras`. Cảnh dùng vật liệu thủ tục và tự chứa.

Mặt dung nham có lõi cam chuyển động xuyên qua các khe của vỏ basalt, hai lòng chảy dưới các nhịp cầu, sáu thác, bọt, tro nóng và hơi mỏng. Ánh hắt dưới cầu được điều chỉnh để giữ khả năng đọc ký hiệu trên cầu. Các hiệu ứng là lựa chọn tạo hình, không phải mô phỏng vật lý hay đo nhiệt độ.

## Đối chiếu

- Cảnh gốc `Lavaheart-P1/SourceArt/Lavaheart.blend` từ [bộ 03](https://github.com/duongapluc/ai-master-hub/blob/628908dfaa652b2b74ed1eeaddcbd7324e76df42/projects/roblox/prototypes/lavaheart-p1/playtest-03/README.md), SHA-256 `f1bcf6dfee3ae7c7a631798dea8fb039f09a747ac7bc6b10e5dcbf898ee5558d`.
- Đối chiếu 1018 đối tượng của 10 cụm gốc ở khung 1, 145, 289 và 575. Hình học, vị trí và chuyển động cầu khớp cảnh gốc. Đã kiểm chuyển động vật liệu và mảng vỏ giữa khung 140 và 154. Render ba ảnh 1.350 × 810 bằng Blender 5.3.1. [Bằng chứng](verification.json).
- Trạng thái duyệt trong Blender. Hiệu năng và cách chuyển hiệu ứng sang Roblox chưa được kiểm chứng.

## Tham chiếu tự nhiên

Ảnh Kīlauea dùng làm tài liệu quan sát. Cảnh không chứa ảnh hay texture tải xuống. [Dòng chảy Fissure 8 của USGS](https://www.usgs.gov/media/images/kilauea-volcano-lava-flows-fissure-8) · [Ảnh từ drone của USGS](https://www.usgs.gov/media/images/kilauea-volcano-drone-over-lava-channel) · [Quan sát vỏ nguội và khe phát sáng tại hồ lava của USGS](https://pubs.usgs.gov/sir/2018-5002/sir20185002.pdf#page=26).
