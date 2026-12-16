# Lux Buddy · 单套验证 / Single-set trial

Source-Version: v0.2.0

[局部试片 / Fit check](../../3mf/layouts/fit-check.3mf) · [单套 3MF / Trial 3MF](../../3mf/layouts/single.3mf) · [返回打印说明 / Print guide](../../README.md)

先按 100% 比例打印两条 28 × 58 mm 的局部试片，一体压柱朝上。下试片已包含饰边高度，两片合拢时无需再加 03。用实际焊好的两块板和 USB 线检查柱端 0.7 mm 的设计间隙。可先贴 0.8–1.0 mm 厚的柔软绝缘泡棉，试合后调整厚度。若板件弯曲或试片不能贴合，先排除夹线与泡棉过厚。

单套盘含 9 种零件，共 12 件。01 和 02 的一体压柱均朝上，整机另装 03 饰边。可先用同色材料试打，合盖后用胶带暂时固定，无需螺丝。检查两侧走线、USB 插拔、板件固定和光孔对位后，再决定是否粘合或批量打印。

Print the two 28 × 58 mm fit strips at 100% scale with the integral posts facing up. The lower strip includes the trim height, so the test does not need part 03. Check the nominal 0.7 mm gap at each post tip using the soldered boards and USB cable. Start with 0.8–1.0 mm soft insulating foam and adjust after test fitting. If either PCB bends or the strips fail to meet, check for trapped wires or excess foam thickness.

The full trial plate contains 12 pieces across nine designs. Both 01 and 02 print with their integral posts upright. Fit the separate trim 03 on the full enclosure. A single color is sufficient for a trial. Hold the cover closed with tape, without screws. Check side wire routing, USB access, board retention and aperture alignment before bonding or printing more sets.

![单套俯视图 / Trial plate](preview.png)

| 件数 / Qty | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 12 | 202.00 × 203.99 × 50.50 | 8.00 | 8.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 01 | [01_Body](../../stl/01_Body.stl) | 1 | 84.00 × 58.00 × 50.50 | (20.50, 154.00) |
| 02 | [02_Crown](../../stl/02_Crown.stl) | 1 | 84.00 × 58.00 × 48.70 | (115.50, 154.00) |
| 03 | [03_Trim](../../stl/03_Trim.stl) | 1 | 84.00 × 58.00 × 1.60 | (14.70, 87.99) |
| 04 | [04_Visor](../../stl/04_Visor.stl) | 1 | 66.00 × 36.80 × 3.60 | (109.70, 98.59) |
| 05 | [05_Expression](../../stl/05_Expression.stl) | 1 | 51.00 × 24.00 × 3.60 | (84.50, 10.00) |
| 06 | [06_Earpad](../../stl/06_Earpad.stl) | 2 | 36.00 × 35.99 × 6.45 | (69.50, 44.00) · (114.50, 44.00) |
| 07 | [07_Earcap](../../stl/07_Earcap.stl) | 2 | 28.00 × 27.99 × 3.55 | (45.50, 8.00) · (146.50, 8.00) |
| 08 | [08_Foot](../../stl/08_Foot.stl) | 2 | 51.50 × 29.00 × 6.20 | (9.00, 47.49) · (159.50, 47.49) |
| 09 | [09_Iris](../../stl/09_Iris.stl) | 1 | 18.60 × 18.59 × 1.25 | (186.70, 107.69) |

## 打印前 / Before printing

- 按 220 × 220 mm 方形可用区排放，原点在左下角。表格用打印朝向下各件包围盒的左下角定位，尺寸和间距四舍五入至 0.01 mm。图中的编号仅用于识别零件。导入后检查尺寸、方向、件数和底面是否贴床，确认切片器没有自动居中或重新排列。
- 布局使用通用 3MF，按层同时打印。颜色是显示参考，切片器可能忽略它。请自行指定机型、耗材、颜色和支撑，核查热床禁区、裙边、辅助结构和喷头间隙。若边距不足，拆盘或重新排放。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 3 道壁开始试切。按实际切片逐层检查桥接和悬空，必要时局部加支撑。未指定打印机和切片器版本，未执行切片、打印或实装，耗时和用料待记录。

- The layout assumes a usable 220 × 220 mm square with the origin at bottom left. Coordinates locate the lower-left corner of each print-oriented bounding box. Values are rounded to 0.01 mm. IDs in the preview identify parts only. Check scale, orientation, quantities, bed contact and any automatic repositioning after import.
- This generic 3MF layout assumes printing all parts by layer. Display colors may be ignored. Choose your own machine, material, color mapping and supports. Check bed exclusions, brims, other generated structures and toolhead clearance. Repack or split the plate if needed.
- A 0.4 mm nozzle, PLA, 0.20 mm layers and three walls are starting points for slicing. Inspect bridges and overhangs layer by layer and add local supports as needed. No printer or slicer version has been selected. Slicing, printing, fit, duration and material use remain unverified.
