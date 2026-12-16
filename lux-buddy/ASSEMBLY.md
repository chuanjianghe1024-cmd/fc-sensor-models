# 免螺丝装配 / Screwless assembly

![剖视图 / Cutaway](docs/section.png)

下壳定位 C3，顶盖定位 BH1750。每块板的一面坐在短托台上，另一面由对侧壳体的一体长柱轻压。板边的挡块限制前后及左右移动。两个方向的柱子相互错开，合盖时分别压在 PCB 背面。拆开后压紧力消失，开盖时要扶住板和线束。

The base locates the C3 and the lid locates the BH1750. Each board sits on fixed lands. Posts from the opposite half press against its back through soft pads. The edge stops limit lateral motion. Support the boards and leads when opening the case, as lifting the lid releases both boards.

## 备料 / Parts

- 9 种、12 件打印件，ESP32-C3 SuperMini 与 BH1750/GY-302 V322 各一，柔性绝缘导线，薄绝缘胶带，单面背胶的柔软绝缘泡棉，固定盖子用的可移胶带。装饰件可用适合打印材料的胶。
- Prepare the 12 prints, one ESP32-C3 SuperMini, one BH1750/GY-302 V322, flexible insulated leads, thin insulating tape, soft electrically insulating foam with adhesive on one side and removable tape for the lid. Use a filament-compatible adhesive for the decorations.

| 粘贴位置 / Apply to post tips | 数量 / Qty | 建议裁切宽 × 深 / Suggested pad W × D | 设计压合厚度 / Closed gap |
| --- | ---: | --- | --- |
| 下壳两根柱，托感光板 / Base posts under BH1750 | 2 | 1.8 × 3.6 mm | 0.70 mm |
| 顶盖四根柱，压主控板 / Lid posts above C3 | 4 | 2.8 × 3.2 mm，圆角 / round the corners | 0.70 mm |

从含背胶总厚约 **0.8 mm** 的柔软泡棉开始。理想尺寸下压缩约 0.1 mm。泡棉只贴柱端，朝板面的一侧保持无胶。先确认实物对应位置平整，焊点、引脚、元件或突起不得承受压力。若接触不足再试略厚的软垫，最多可先试到约 1.0 mm，依照实测调整。不要使用导电泡棉或硬垫片。

Start with soft foam about **0.8 mm** thick including adhesive, giving approximately 0.1 mm nominal compression. Stick the pads to the posts with bare foam facing each PCB. Check the actual backs for solder, components and protrusions at all six positions. If loose, try slightly thicker soft foam up to about 1.0 mm and recheck. Avoid conductive foam and rigid shims.

## 先试合 / Test the fit

![试片 / Test sections](docs/fit-check.png)

1. [试片](print/3mf/layouts/fit-check.3mf)按 100% 比例打印，柱子朝上。下试片已合入 1.6 mm 饰边。下壳放 C3，上盖放 BH1750。将顶盖翻转，五孔焊排朝向 USB 口，两片的侧切面左右对齐，轻合并用胶带固定。试片没有完整侧壁，避免横向错位。
2. 检查外壳接缝能否贴平、板子是否晃动或弯曲、软垫是否压到焊点，确认实际 USB 插头可以完全插入。先排除夹线和限位干涉。板弯就减薄软垫，仍松才增加相应软垫厚度。不要强合或整体缩放模型。
3. 通过后再打印整套。整机需装独立的 **03 饰边**，漏装会把设计闭合高度改变 1.6 mm，可能压坏板子。请配套使用 0.2.0 的 01 和 02。

1. Print the [fit sections](print/3mf/layouts/fit-check.3mf) at 100% with the posts upright. The base sample incorporates the 1.6 mm trim. Fit both boards, flip the lid over with the pad row toward USB, align the cut sides, close gently and tape the halves together. Hold the cut edges in alignment as the complete sidewalls are absent.
2. Check the seam, board movement, flex, solder clearance and full insertion of your USB plug. Look for trapped wires and interference before adjusting foam thickness. Reduce thickness if a board bows. Increase it locally if loose. Avoid force and global rescaling.
3. After testing, print a full set. The complete case requires **trim 03**. Omitting it changes the closing height by 1.6 mm and may overload the boards. Use matching 0.2.0 halves.

## 焊接与装配 / Wiring and installation

![内部 / Inside](docs/inside.png)

1. **壳外焊接。** 断电后按实际板型和固件核对引脚。每根软线可先留约 90–110 mm，试排后再修剪。感光板焊排在后，飞线从裸板面引出，元件面保持低焊点。顶盖有 2.2 mm 深的局部凹槽。避免高排针。
2. **下壳。** C3 的 USB 对准后壁 FC 字样下方的窗口，元件面向下。将 PCB 平放在四个托脚上，检查板边进入限位。确认两根向上托柱的端面都已贴垫。
3. **上盖。** 外观面朝下放置，BH1750 感光芯片朝采光孔，焊排对准长槽。确认 PCB 落在两条窄台上。翻盖前可用少量薄绝缘胶带跨接板边和限位块防掉落，避开受压区、光路及焊盘。四根向下压柱的端面贴垫。将 03 饰边沿盖子套圈套到底。
4. **收线、试合。** 线束沿两侧绕行，避开压柱、套圈与板边，给提盖留出余量。光孔朝前，焊排槽朝后，垂直放下盖子。确认接缝和板面正常，再用可移胶带从外侧跨过接缝固定。套圈只定位，不锁紧。断电检查绝缘与短路后再通电，比较开盖、合盖、遮光和照明下的读数。
5. **外观件。** 表情片从面罩背后装入并少量点胶，面罩居中，下缘距壳底 6.25 mm。耳垫中心距壳底 24.6 mm，前后居中，耳盖竖槽朝外。脚座长边朝前后，左右中心距 38 mm，向前伸出 6.75 mm。顶部饰圈小口朝下，与前移后的采光孔同心。
6. **固定顶盖。** 需检修时保留可移胶带。若确定长期封合，仅在壳体左右两处内侧藏胶槽少量点胶，保持轻压至胶固化。胶不要接触 PCB 或进入光孔。搬动时托底，开盖前先断电。

![后部 / Rear](docs/rear.png)

1. **Solder outside the shell.** Disconnect power and check actual board markings and firmware assignments. Allow about 90–110 mm of flexible wire per connection before trimming. Route leads from the bare side of the sensor board. Keep joints low on the component side. The rear relief is 2.2 mm deep. Avoid tall headers.
2. **Base.** Place the C3 component side down, with USB toward the rear window below the FC mark. Check all four support lands and edge stops. Fit pads on both tall base posts.
3. **Crown.** Place the lid outer face down. Aim the light sensor at the aperture and the pad row at the relief. Check both narrow lands. To keep the board seated during inversion, bridge a board edge to a stop with thin insulating tape, away from pressure zones, optical path and contacts. Add pads to all four tall lid posts. Slide trim 03 over the locating skirt until flush.
4. **Route and test.** Use the side spaces and keep wires clear of posts, skirt and board edges. Allow slack for opening. With the aperture toward the front and the relief toward USB, lower the lid vertically. Check the seam and boards, then bridge the seam externally with removable tape. The skirt aligns the halves without locking them. With power off, check insulation and shorts. Power up and compare lux readings with the cover off and on, shaded and illuminated.
5. **Details.** Fit the expression from behind the visor and bond sparingly. Center the visor 6.25 mm above the body base. Center the ear pads front to back and 24.6 mm above the body base. Orient cap slots vertically. Space the feet 38 mm apart on center, projecting 6.75 mm beyond the front. Align the iris with the offset aperture, small opening down.
6. **Closure.** Keep removable tape for service access. For permanent closure, spot-bond only at the two internal side grooves and hold lightly until cured. Keep adhesive away from electronics and optics. Lift by the base and disconnect power before opening.

[返回项目 / Back](README.md)
