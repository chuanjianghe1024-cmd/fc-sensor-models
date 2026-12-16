# Arc Dock · 弦月耳机架打印指南 / Print guide

Source-Version: v0.1.0

[插接试片 / Fit check](3mf/layouts/fit-check.3mf) · [单套摆盘 / One set](plates/validation/README.md) · [两套分色摆盘 / Two sets by color](plates/production/README.md) · [返回项目 / Project](../README.md)

## 打印顺序 / Print sequence

1. **试接立柱。** 使用计划打印成品的材料、喷嘴与层高，按 100% 比例打印插接试片。清理象脚和毛刺，检查插入深度、晃动与贴合情况。若过紧，先排查首层外扩和尺寸补偿。试片只用于检查局部配合。
2. **试打一套。** 单色可按 A、B、C 顺序各打印一次，共八件。若用单喷头实现三色效果，A 盘可整盘打印，B 和 C 盘按下表拆分换料。底座正放，面板翻面，立柱宽面贴床，其余零件保持装配时的直立方向。组装前确认面板合缝、插接方向和采光孔。两边各留 10 mm 走线区，避免导线跨过压柱。每个 PCB 压柱端面预留 0.7 mm 间隙，可先试 0.8 mm 柔软绝缘垫。若板件受压弯曲，检查焊点和线束，再调整软垫厚度。
3. **确认承重。** 先空载观察底座是否摇晃，再在可保护耳机的低处逐渐加到实际使用重量，观察立柱偏斜、插接松动及底座翘边。试片配合通过后仍需验证整机稳定性。确认单套实物表现后再采用两套分色摆盘。

1. **Check the mast joint.** Print the joint coupon at 100% scale with the intended filament, nozzle and layer height. Remove elephant foot and burrs. Check insertion depth, play and seating. If tight, check first-layer expansion and dimensional compensation. The coupon tests local fit only.
2. **Make one set.** For a single color, print A, B and C once each for eight parts. For three colors on a single nozzle, print A together and split B and C by the table below. Print the base upright, the deck upside down and the mast with its broad face on the bed. Keep the other parts upright in their assembled orientation. Check the deck seam, joint orientation and light aperture. Use the 10 mm wiring space on each side and keep wires clear of the posts. For the nominal 0.7 mm gap at each PCB post, try a 0.8 mm soft insulating pad. If a board bends, check solder and wire routing before adjusting pad thickness.
3. **Check stability.** Start unloaded on a level surface. With the headphones protected from a fall, gradually apply the intended load. Check for mast lean, loose joints and any lift at the base. Verify stability on a complete stand before using the two-set batch layouts.

## 一套八件 / Eight parts per set

| 试打盘 / Trial | 零件 / Part | 每套 / Qty | 建议配色 / Color |
| --- | --- | ---: | --- |
| [A](3mf/layouts/trial-a.3mf) | 01 底座 / Base | 1 | 墨青 / Ink |
| A | 06 托盘 / Tray | 1 | 墨青 / Ink |
| [B](3mf/layouts/trial-b.3mf) | 02 面板 / Deck | 1 | 米白 / Shell |
| B | 03 立柱 / Mast | 1 | 墨青 / Ink |
| [C](3mf/layouts/trial-c.3mf) | 04 连接座 / Hub | 1 | 墨青 / Ink |
| C | 05 头梁托 / Saddle | 1 | 米白 / Shell |
| C | 07 光孔饰圈 / Iris | 1 | 琥珀金 / Gold |
| C | 08 饰套 / Cuff | 1 | 琥珀金 / Gold |

选用 [STL](stl/)、[STEP](step/) 或[单件 3MF](3mf/) 中的一种格式即可。单件文件已经按打印方向导出。摆盘会将长件在热床平面内旋转，保持原贴床面。查看各件装配位置请打开[整机 STEP](../model.step)。[摆盘目录](3mf/layouts/)同时含试片、单套和两套方案，按所选方案打印，避免重复。

Choose [STL](stl/), [STEP](step/) or [single-part 3MF](3mf/) for individual parts. Files are oriented for printing. Layouts may rotate long parts on the bed while retaining the print face. Use the [assembly STEP](../model.step) to inspect assembled positions. The [layouts folder](3mf/layouts/) combines fit, single-set and two-set options. Print only the files and quantities in the chosen plan.

## 切片起点与验证状态 / Slicing and validation

按 220 × 220 mm 有效打印区、逐层打印设计。可先试 PLA、0.4 mm 喷嘴、0.20 mm 层高、4 道壁。立柱保持平放，检查长边翘曲、接口悬空、插槽桥接和头梁托的圆弧面。按层预览后决定是否局部加支撑。若需裙边、支撑或擦料塔，重新核算有效间距，必要时拆盘。

Layouts assume a usable 220 × 220 mm print area and printing by layer. Try PLA, a 0.4 mm nozzle, 0.20 mm layers and four walls. Keep the mast flat. Review long-edge warping, joint overhangs, socket bridges and the curved saddle. Inspect the layer preview for local support needs. Recheck space for brims, supports or a purge tower and split the layout if necessary.

**试制状态。** 通用 3MF 包含网格、位置与参考配色。需自行指定机型、切片器、耗材和颜色映射。尚未完成实机切片、试打、承重及长期变形验证，未给出额定承重、打印时长或用料估算。

**Prototype status.** Generic 3MF files contain meshes, placement and display colors. Select your own printer, slicer, filament and material mapping. Printer-specific slicing, trial printing, load and creep tests are pending. No load rating, print duration or material estimate has been established.
