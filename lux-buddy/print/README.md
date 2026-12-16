# Lux Buddy · 打印与摆盘 / Print guide

Source-Version: v0.2.0

[两片试配 / Fit check](3mf/layouts/fit-check.3mf) · [单套验证 / One set](plates/validation/README.md) · [两套分色 / Two sets by color](plates/production/README.md) · [装配说明 / Assembly](../ASSEMBLY.md)

## 先试板座 / Check the board mounts first

1. 用 100% 比例打印两片 **28 × 58 mm** 的中部截片，压柱都朝上。带 USB 口的一片放 C3，带采光孔的一片放 BH1750。下试片已包含饰边高度，试配时直接合拢两片。整机仍需单独打印并安装 03 饰边。
2. 断电装入焊好的板，核对焊点、线束和 USB 插头。每个压柱端面与对应板面的设计间隙为 **0.7 mm**。先试 **0.8–1.0 mm** 厚的柔软绝缘泡棉，轻压合拢，检查板子是否稳固。若板子弯曲或接缝翘起，先检查夹线，再减薄泡棉。
3. 用胶带暂时固定两片，检查光孔对位及 USB 插拔。试片只覆盖壳体中段，完整的左右走线空间、饰边套合和外观仍需用整套试打确认。整机用胶带或少量合适的胶固定上盖，无需螺丝。

1. Print the two **28 × 58 mm** center sections at 100% scale with the posts facing up. Seat the C3 in the USB section and the BH1750 in the section with the light aperture. The lower coupon includes the trim height, so the two coupons fit directly together. Print and fit trim 03 separately on the full enclosure.
2. Disconnect power before fitting the soldered boards. Check the solder joints, wiring and USB plug. Each post tip has a nominal **0.7 mm** gap to its PCB. Try **0.8–1.0 mm** soft insulating foam and close gently. Check that the boards stay in place. If a board bows or the seam lifts, check for trapped wires and reduce the pad thickness as needed.
3. Tape the sections together to check aperture alignment and USB access. The coupons only represent the center section. Check the complete side wire paths, trim fit and finish on a full trial set. Secure the finished cover with tape or a small amount of suitable adhesive. No screws are needed.

## 一套 9 种、12 件 / Nine designs, twelve pieces per set

| 编号 / ID | 每套件数 / Per set | 建议配色 / Color | 打印方向与用途 / Orientation and purpose |
| --- | ---: | --- | --- |
| 01 Body | 1 | 奶白 / Oat | 底面贴床，开口与一体压柱朝上 / Base down, cavity and integral posts up |
| 02 Crown | 1 | 奶白 / Oat | 外观面贴床，内圈与一体压柱朝上 / Outer face down, skirt and integral posts up |
| 03 Trim | 1 | 薄荷绿 / Mint | 平放 / Flat |
| 04 Visor | 1 | 深蓝黑 / Ink | 面罩朝下，容纳表情片的凹位朝上 / Face down, insert pocket up |
| 05 Expression | 1 | 薄荷绿 / Mint | 平背朝下，五官朝上 / Flat back down, details up |
| 06 Earpad | 2 | 深蓝黑 / Ink | 嵌槽朝上 / Recess up |
| 07 Earcap | 2 | 薄荷绿 / Mint | 平面朝下，声波孔竖直贯穿 / Flat back down, slots through Z |
| 08 Foot | 2 | 深蓝黑 / Ink | 小倒角一面贴床 / Small chamfer at the bed |
| 09 Iris | 1 | 薄荷绿 / Mint | 大孔朝上 / Wide opening up |

[STL](stl/)、[STEP](step/) 和[单件 3MF](3mf/) 均按打印方向导出，三种格式任选其一。[整机 STEP](../model.step) 用于查看装配位置。切片时请选择单件文件或摆盘文件。单套可同色试打，两套分色盘按主壳、深色、点缀色各打印一次。

Choose [STL](stl/), [STEP](step/) or [individual 3MF](3mf/) for print-oriented parts. The [assembly STEP](../model.step) shows assembled positions. Use the individual files or plate layouts for slicing. A trial set can use a single color. For two sets, print the shell, dark and accent plates once each.

## 试切与检查 / Slicing and inspection

- 可从 0.4 mm 喷嘴、0.20 mm 层高、3 道壁、4–5 层顶底和 15% 填充开始。先用同一种 PLA 试配。两件壳体的一体压柱都朝上，切片预览中检查柱根是否连续、柱端是否平整、机身 USB 顶桥及外壳圆角能否成形。必要时局部加支撑。去掉饰边、面罩和耳盖的象脚，清理采光孔、板座和套圈。
- 通用 3MF 记录几何与摆放。摆盘按 220 × 220 mm 有效区域、逐层打印安排。导入后指定机型、耗材及颜色，检查禁区、裙边和支撑。尚未针对具体机型切片或实物试打，耗时和用料需以实际切片为准。

- Start with a 0.4 mm nozzle, 0.20 mm layers, three walls, four to five top and bottom layers and 15% infill. Use one PLA for the first fit check. Keep the integral posts upright on both shells. Inspect post roots and tips, the USB bridge and the rounded edges in the slicer. Add local supports as needed. Remove elephant foot from the trim, visor and earcaps, then clear the light aperture, board seats and skirt.
- The generic 3MF files carry geometry and placements. Plate layouts assume a usable 220 × 220 mm area and printing by layer. Select the machine, filament and colors after import. Check exclusions, brims and supports. Machine-specific slicing and physical printing remain pending. Use your slicer to estimate time and material.
