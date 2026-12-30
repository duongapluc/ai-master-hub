# Lavaheart · The Awakening Roblox 01

Mở [Lavaheart-CP2-The-Awakening.rbxlx](Lavaheart-CP2-The-Awakening.rbxlx) trong Roblox Studio. Chọn **Server & Clients → 2 Clients → F7**. Bắt đầu ở CP1, giải Cooling Sanctum như bản trước rồi đi qua cổng sau CP2. Art Blender xuất hiện trong Play. Có thể chọn `Workspace.TheAwakening` và nhấn **F** để xem bố cục trong Edit.

## Kiểm vật lý bằng tay

1. **Cửa CP2 và dốc nối.** Cho một người vào bệ CP2 trước, rồi người còn lại. Sau khi cửa mở, cả hai đi sang tầng nghỉ 1. Kiểm chân không mắc ở ngưỡng cửa, dốc hay mép bệ.
2. **Đường vòng.** Theo đường cyan qua các bệ nghỉ đến tầng nghỉ 2. Kiểm chỗ đổi dốc và lối phụ Gác Đá Cổ. Ghi vị trí nếu trượt, lọt sàn hoặc không quay về được.
3. **Đường thang.** Thử bấm khi chỉ có một người trên cabin, cabin phải chờ. Khi cả hai lên, Anchor giữ **E** để khởi hành. Kiểm lúc lên/xuống cabin và dùng nút gọi cabin trống ở mỗi bến. Thử chiều quay về nếu muốn kiểm thêm.
4. **Lava và cổng cuối.** Quan sát cảnh báo trước đợt dâng rồi thử một lần rơi để kiểm hồi sinh tại CP2. Tại sân cuối, đứng một người trên bệ, sau đó đủ hai vai trên hai bệ. Cổng cuối chỉ mở ở ca thứ hai.
5. Kết thúc bằng **End Session**. Khi gặp lỗi, ghi **lối đi, vai, vị trí và điều đã xảy ra**. Một ảnh Output hoặc đoạn quay ngắn là đủ.

Nhịp lava và tốc độ thang là thông số bản thử. Bản này dùng CP2 làm điểm hồi sinh khi rơi trong The Awakening. Hai sàn bến được rút mép quanh hành trình cabin để dành khoảng hở thử nghiệm.

## Dựng lại

Bản gốc lấy từ [Blender The Awakening](https://github.com/duongapluc/ai-master-hub/blob/52eda231222b9e486a60d28e6680e309babbabe1/projects/roblox/prototypes/lavaheart-awakening/blender-01-overview/Lavaheart-The-Awakening-Overview.blend) và [place Cooling Sanctum đã kiểm](https://github.com/duongapluc/ai-master-hub/blob/2746fb70be5e9f2c5fccd056be87353538567c26/projects/roblox/prototypes/lavaheart-cooling-sanctum/roblox-01/Cooling-Sanctum-P2-Studio.rbxlx).

```powershell
& 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b -Y $blend --python-exit-code 1 --python .\export_awakening.py -- .
python -B .\build_awakening.py $coolingPlace
```

[Báo cáo kiểm tra khởi động](REPORT.md)
