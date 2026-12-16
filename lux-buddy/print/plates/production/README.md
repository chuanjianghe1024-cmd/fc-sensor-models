# Lux Buddy · 两套分色试排 / Two-set batch layout

Source-Version: v0.2.0

[单套验证 / Trial](../validation/README.md) · [返回打印说明 / Print guide](../../README.md)

三盘各打印一次，共 24 件，可组成两套。每盘对应一类颜色，可分三次换料打印。先检查单套实物的压柱、泡棉厚度、左右走线和合盖配合。01 和 02 均保持一体压柱朝上，每套另装一圈 03。合盖用胶带或胶粘剂固定，无需螺丝。

Print each color plate once for 24 pieces and two complete sets. Check the integral posts, foam thickness, side wire routing and lid fit on one trial set first. Keep the posts on 01 and 02 upright during printing. Each enclosure needs one separate trim 03. Secure the lid with tape or adhesive. No screws are needed.

![分色俯视图 / Grouped plates](preview.png)

## 01 · [主壳 / Shell](../../3mf/layouts/batch-shell.3mf)

| 件数 / Qty | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 4 | 184.00 × 133.00 × 50.50 | 18.00 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 01 | [01_Body](../../stl/01_Body.stl) | 2 | 84.00 × 58.00 × 50.50 | (18.00, 118.50) · (18.00, 43.50) |
| 02 | [02_Crown](../../stl/02_Crown.stl) | 2 | 84.00 × 58.00 × 48.70 | (118.00, 118.50) · (118.00, 43.50) |

## 02 · [深色件 / Dark](../../3mf/layouts/batch-dark.3mf)

| 件数 / Qty | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 10 | 189.60 × 158.29 × 6.45 | 15.20 | 15.20 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 04 | [04_Visor](../../stl/04_Visor.stl) | 2 | 66.00 × 36.80 × 3.60 | (36.00, 152.34) · (118.00, 152.34) |
| 06 | [06_Earpad](../../stl/06_Earpad.stl) | 4 | 36.00 × 35.99 × 6.45 | (15.20, 99.36) · (66.40, 99.36) · (117.60, 99.36) · (168.80, 99.36) |
| 08 | [08_Foot](../../stl/08_Foot.stl) | 4 | 29.00 × 51.50 × 6.20 | (28.00, 30.86) · (73.00, 30.86) · (118.00, 30.86) · (163.00, 30.86) |

## 03 · [点缀件 / Accent](../../3mf/layouts/batch-accent.3mf)

| 件数 / Qty | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 10 | 187.20 × 143.99 × 3.60 | 16.40 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 03 | [03_Trim](../../stl/03_Trim.stl) | 2 | 84.00 × 58.00 × 1.60 | (18.00, 124.00) · (118.00, 124.00) |
| 05 | [05_Expression](../../stl/05_Expression.stl) | 2 | 51.00 × 24.00 × 3.60 | (51.00, 83.00) · (118.00, 83.00) |
| 07 | [07_Earcap](../../stl/07_Earcap.stl) | 4 | 28.00 × 27.99 × 3.55 | (30.00, 38.00) · (74.00, 38.00) · (118.00, 38.00) · (162.00, 38.00) |
| 09 | [09_Iris](../../stl/09_Iris.stl) | 2 | 18.60 × 18.59 × 1.25 | (16.40, 85.70) · (185.00, 85.70) |

## 打印前 / Before printing

- 按 220 × 220 mm 方形可用区排放，原点在左下角。表格用打印朝向下各件包围盒的左下角定位，尺寸和间距四舍五入至 0.01 mm。图中的编号仅用于识别零件。导入后检查尺寸、方向、件数和底面是否贴床，确认切片器没有自动居中或重新排列。
- 布局使用通用 3MF，按层同时打印。颜色是显示参考，切片器可能忽略它。请自行指定机型、耗材、颜色和支撑，核查热床禁区、裙边、辅助结构和喷头间隙。若边距不足，拆盘或重新排放。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 3 道壁开始试切。按实际切片逐层检查桥接和悬空，必要时局部加支撑。未指定打印机和切片器版本，未执行切片、打印或实装，耗时和用料待记录。

- The layout assumes a usable 220 × 220 mm square with the origin at bottom left. Coordinates locate the lower-left corner of each print-oriented bounding box. Values are rounded to 0.01 mm. IDs in the preview identify parts only. Check scale, orientation, quantities, bed contact and any automatic repositioning after import.
- This generic 3MF layout assumes printing all parts by layer. Display colors may be ignored. Choose your own machine, material, color mapping and supports. Check bed exclusions, brims, other generated structures and toolhead clearance. Repack or split the plate if needed.
- A 0.4 mm nozzle, PLA, 0.20 mm layers and three walls are starting points for slicing. Inspect bridges and overhangs layer by layer and add local supports as needed. No printer or slicer version has been selected. Slicing, printing, fit, duration and material use remain unverified.
