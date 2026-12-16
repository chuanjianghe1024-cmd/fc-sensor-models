# Arc Dock · 两套分色试排 / Two sets by color

Source-Version: v0.1.0

[返回打印说明 / Print guide](../../README.md)

先完成[单套验证](../validation/README.md)。以下五种摆放共打印七盘，每种零件各两件，共 16 件。第 01 盘复用单套的 A 盘，按本页次数计算一次即可。先印墨青色 01 两次、02 一次，再印米白色 03 两次、04 一次，最后印琥珀金色 05 一次。

Check a [single trial set](../validation/README.md) first. Five layouts require seven runs for two copies of every part, 16 pieces in total. Layout 01 reuses trial A. Follow the counts on this page only. Print ink layouts 01 twice and 02 once, then shell layouts 03 twice and 04 once. Finish with one run of gold layout 05.

![摆盘俯视图 / Top views](preview.png)

## 01 · [底座与托盘 / Base + tray](../../3mf/layouts/trial-a.3mf) × 2

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 2 | 184.00 × 200.00 × 87.00 | 10.00 | 10.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 01 | [01_Base](../../stl/01_Base.stl) | 1 | 184.00 × 150.00 × 87.00 | (18.00, 60.00) |
| 06 | [06_Tray](../../stl/06_Tray.stl) | 1 | 112.00 × 40.00 × 7.00 | (54.00, 10.00) |

## 02 · [立柱与连接座 / Masts + hubs](../../3mf/layouts/batch-masts.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 4 | 202.00 × 162.00 × 29.50 | 9.00 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 03 | [03_Mast](../../stl/03_Mast.stl) | 2 | 202.00 × 44.00 × 20.00 | (9.00, 147.00) · (9.00, 29.00) |
| 04 | [04_Hub](../../stl/04_Hub.stl) | 2 | 64.00 × 42.00 × 29.50 | (38.00, 89.00) · (118.00, 89.00) |

## 03 · [面板 / Deck](../../3mf/layouts/batch-deck.3mf) × 2

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 1 | 184.00 × 150.00 × 19.00 | 18.00 | — |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 02 | [02_Deck](../../stl/02_Deck.stl) | 1 | 184.00 × 150.00 × 19.00 | (18.00, 35.00) |

## 04 · [头梁托 / Saddles](../../3mf/layouts/batch-saddles.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 2 | 100.00 × 136.00 × 25.00 | 42.00 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 05 | [05_Saddle](../../stl/05_Saddle.stl) | 2 | 100.00 × 60.00 × 25.00 | (60.00, 118.00) · (60.00, 42.00) |

## 05 · [金色饰件 / Gold accents](../../3mf/layouts/batch-accents.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 4 | 132.00 × 68.60 × 4.00 | 44.00 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 07 | [07_Iris](../../stl/07_Iris.stl) | 2 | 18.60 × 18.60 × 1.25 | (83.40, 75.70) · (118.00, 75.70) |
| 08 | [08_Cuff](../../stl/08_Cuff.stl) | 2 | 58.00 × 34.00 × 4.00 | (44.00, 110.30) · (118.00, 110.30) |

## 切片前 / Before slicing

- 摆盘按 220 × 220 mm 可用区设计。原点在左下角，XY 表示每件平面包围盒的左下角。间距按包围盒计算，单件盘记为“—”。表中数值四舍五入至 0.01 mm。图中小编号对应零件，右上角倍数对应整盘打印次数。
- 采用逐层打印。通用 3MF 记录几何、摆放和参考配色。导入后核对比例、贴床面和零件数量，按实际机型设置耗材与支撑。检查禁区、裙边、支撑和喷头活动范围，必要时拆盘。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 4 道壁开始试切。检查插槽、悬垂和桥接，按预览局部加支撑。机型和切片软件版本待定。尚未实际切片、打印或承重测试，耗时与用料待记录。

- The layout assumes a usable 220 × 220 mm area with the origin at bottom left. XY marks the lower-left corner of each footprint box. Gap is measured between boxes, with “—” on a one-piece plate. Values are rounded to 0.01 mm. Small numbers identify parts. The top-right multiplier gives the number of runs for the whole plate.
- Print by layer. Generic 3MF files carry geometry, placement and reference colors. Check scale, bed contact and quantities after import. Select the machine, material and supports. Check bed exclusions, brims, supports and toolhead clearance. Split the layout if needed.
- Try a 0.4 mm nozzle, PLA, 0.20 mm layers and four walls. Review sockets, overhangs and bridges in the slicer. Use local supports where needed. The printer and slicer version remain open. Slicing, print trials and load tests are pending. Record time and material after slicing.
