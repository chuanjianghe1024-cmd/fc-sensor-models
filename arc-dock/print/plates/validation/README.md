# Arc Dock · 单套试打 / Single-set trial

Source-Version: v0.1.0

[返回打印说明 / Print guide](../../README.md)

先用同样的材料与层高，按 100% 比例打印[插接试片](../../3mf/layouts/fit-check.3mf)。检查插接松紧及接触面，确认配合后再打印 A、B、C 各一盘，共 8 件。试片另计。单色可直接试打。若要分色，B、C 盘需按零件指定耗材或拆盘。

Start with the [joint coupon](../../3mf/layouts/fit-check.3mf) at 100% scale using the intended material and layer height. Check socket fit and contact faces. Then print A, B and C once each for eight parts, excluding the coupon. A one-color trial is fine. For a multicolor finish, assign material by part or split B and C into separate runs.

![摆盘俯视图 / Top views](preview.png)

## A · [底座与托盘 / Base + tray](../../3mf/layouts/trial-a.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 2 | 184.00 × 200.00 × 87.00 | 10.00 | 10.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 01 | [01_Base](../../stl/01_Base.stl) | 1 | 184.00 × 150.00 × 87.00 | (18.00, 60.00) |
| 06 | [06_Tray](../../stl/06_Tray.stl) | 1 | 112.00 × 40.00 × 7.00 | (54.00, 10.00) |

## B · [面板与立柱 / Deck + mast](../../3mf/layouts/trial-b.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 2 | 202.00 × 202.67 × 20.00 | 8.67 | 8.67 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 02 | [02_Deck](../../stl/02_Deck.stl) | 1 | 184.00 × 150.00 × 19.00 | (18.00, 61.33) |
| 03 | [03_Mast](../../stl/03_Mast.stl) | 1 | 202.00 × 44.00 × 20.00 | (9.00, 8.67) |

## C · [托架与饰件 / Cradle + trim](../../3mf/layouts/trial-c.3mf) × 1

| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |
| ---: | --- | ---: | ---: |
| 4 | 180.00 × 110.00 × 29.50 | 20.00 | 16.00 |

| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |
| --- | --- | ---: | --- | --- |
| 04 | [04_Hub](../../stl/04_Hub.stl) | 1 | 64.00 × 42.00 × 29.50 | (136.00, 114.00) |
| 05 | [05_Saddle](../../stl/05_Saddle.stl) | 1 | 100.00 × 60.00 × 25.00 | (20.00, 105.00) |
| 07 | [07_Iris](../../stl/07_Iris.stl) | 1 | 18.60 × 18.60 × 1.25 | (137.70, 62.70) |
| 08 | [08_Cuff](../../stl/08_Cuff.stl) | 1 | 58.00 × 34.00 × 4.00 | (63.70, 55.00) |

## 切片前 / Before slicing

- 摆盘按 220 × 220 mm 可用区设计。原点在左下角，XY 表示每件平面包围盒的左下角。间距按包围盒计算，单件盘记为“—”。表中数值四舍五入至 0.01 mm。图中小编号对应零件，右上角倍数对应整盘打印次数。
- 采用逐层打印。通用 3MF 记录几何、摆放和参考配色。导入后核对比例、贴床面和零件数量，按实际机型设置耗材与支撑。检查禁区、裙边、支撑和喷头活动范围，必要时拆盘。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 4 道壁开始试切。检查插槽、悬垂和桥接，按预览局部加支撑。机型和切片软件版本待定。尚未实际切片、打印或承重测试，耗时与用料待记录。

- The layout assumes a usable 220 × 220 mm area with the origin at bottom left. XY marks the lower-left corner of each footprint box. Gap is measured between boxes, with “—” on a one-piece plate. Values are rounded to 0.01 mm. Small numbers identify parts. The top-right multiplier gives the number of runs for the whole plate.
- Print by layer. Generic 3MF files carry geometry, placement and reference colors. Check scale, bed contact and quantities after import. Select the machine, material and supports. Check bed exclusions, brims, supports and toolhead clearance. Split the layout if needed.
- Try a 0.4 mm nozzle, PLA, 0.20 mm layers and four walls. Review sockets, overhangs and bridges in the slicer. Use local supports where needed. The printer and slicer version remain open. Slicing, print trials and load tests are pending. Record time and material after slicing.
