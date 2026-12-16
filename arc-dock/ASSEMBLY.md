# 弦月耳机架装配 / Arc Dock assembly

**先试插接，再决定是否点胶。** 如果只做耳机架，跳过电路板和软垫的步骤。无论是否安装电路板，先盖面板，再装饰套和立柱。承重由底座中央的塔座承担。

**Test the joints before bonding.** Skip boards and foam for a passive stand. In both configurations, lower the deck first, then fit the cuff and mast. The central socket carries the load.

![插接与收纳 / Saddle joint and tray](docs/details.png)

## 1 · 插接试片 / Fit samples

用成品的材料、层高及打印方向打印[试片](print/3mf/layouts/fit-check.3mf)。立柱短样的倒角端插入 16 mm 高的通孔套，检查两侧是否均匀贴合。试片标称单边间隙 0.25 mm，实际插座深 32 mm，短试片无法反映整根立柱的翘曲。先清理毛刺与象脚，再决定是否调整切片补偿或源码中的 `FIT`。不要整体缩放，USB 和板座尺寸会随之改变。

Print the [samples](print/3mf/layouts/fit-check.3mf) with the final material, layer height and orientation. Slide the chamfered end of the short mast into the 16 mm through-sleeve. Nominal clearance is 0.25 mm per side. The actual socket is 32 mm deep. The short test cannot reveal full mast warping. Remove burrs and elephant foot before changing slicer compensation or `FIT` in the generator. Scaling the whole assembly also changes PCB and USB fit.

## 2 · 双板和走线 / Electronics and wiring

![走线图 / Cable route](docs/inside.png)

1. 断电，在壳外完成焊接。根据手中的板卡版本、丝印和固件核对引脚。使用低矮焊点及柔性绝缘线，避免高排针。图中金线表示线束空间，不代表电子接线顺序。
2. 下壳 01 左后方放 ESP32-C3 SuperMini，元件朝下，USB 对准后窗。倒置面板 02，放入 BH1750，感光面朝向圆孔，五孔焊排朝后。用薄绝缘胶带临时从板边固定，避免翻盖时掉落。
3. 在 01 两根短柱顶端贴约 1.8 × 3.6 mm 的软垫，在 02 四根长柱顶端贴约 2.8 × 3.2 mm 的圆角软垫。柱端至 PCB 留 0.70 mm，可先用含背胶总厚约 0.8 mm 的绝缘软泡棉。仅粘柱端，避开焊点和突出物。
4. 线束从前方感光板绕向左侧，经 X = −68 mm、Z = 15 mm 附近跨过横筋上方，再转向左后方 C3。数字检具验证了沿线 6 × 6 mm 的通道。图示折线路程约 168 mm，另给开盖留线。可先取约 260–300 mm 逐根试排，确认面板能竖直抬高约 80 mm 后再剪短。多余线长在左侧收拢，电线不要穿过塔座孔。
5. 先把面板从塔座正上方套下，采光孔朝前。检查软垫轻压、板面平直、USB 可插到底，确保接缝不夹线。套圈只定位，可用外侧可移胶带固定。确认不需要频繁检修后才在两侧内槽少量点胶。断电检查绝缘及短路，随后比较遮挡、照明、挂上和取下耳机时的 lux 读数。

1. Solder outside the enclosure with power disconnected. Check actual board revisions, markings and firmware. Use flexible insulated wire and low joints. Avoid tall headers. The gold line shows a mechanical route only.
2. Seat the ESP32-C3 SuperMini in the rear left of base 01 with components down and USB facing the rear port. Invert deck 02. Aim the BH1750 toward the aperture and its pad row toward the rear. Temporarily tape the board edge to keep it seated while turning the deck over.
3. Stick two 1.8 × 3.6 mm insulating pads on the base posts and four rounded 2.8 × 3.2 mm pads on the deck posts. The nominal closed allowance is 0.70 mm. Try 0.8 mm soft foam including adhesive. Apply adhesive to the posts only and avoid solder or protrusions.
4. Lead the wires from the front to the left side, over the transverse rib near X = −68 mm and Z = 15 mm, then toward the rear C3. A 6 × 6 mm virtual gauge cleared this path. The flat route is about 168 mm. Allow additional length for servicing. Start with about 260–300 mm per wire and trim only after allowing roughly 80 mm of vertical deck travel. Keep the service loop to the left and clear of the tower opening.
5. Slide the deck vertically over the tower with the light aperture forward. Check for light pad pressure, flat boards, full plug insertion and a clear seam. The skirt aligns the lid. Retain it with removable tape or spot-bond the two inside grooves after testing. Check insulation and shorts with power off. Compare readings in light and shade, with the headphones on and off.

## 3 · 立柱与头梁托 / Mast and saddle

1. 将 08 金色饰套放在塔座顶端，再把 03 立柱宽 44 mm 的一端穿过饰套插到底。宽 32 mm 的窄端朝上，立柱长孔朝前。底部的载荷由插槽底面承担。
2. 将 04 连接座从上方套上窄端，底面落在立柱台肩上。两个圆销朝上，分别对准 05 托架底部的盲孔。使托架底面坐实，头梁横跨左右方向。插接留有装配间隙，无锁扣。晃动或提耳机时容易带起的接头，需在试装后用适配耗材的胶固定。搬动时托底。
3. 06 托盘居中放在面板上，盘心在 X = 0、Y = −27 mm，两端缺口可引出线缆。07 饰圈小口向下，对准面板前部光孔。托盘可取下或用薄双面胶定位。固定饰圈时不要让胶进入采光孔。
4. 空架在水平桌面试放，检查底面翘曲。首次承重先用软物保护桌面和耳机，逐渐加载，观察立柱偏斜、接头松动和底座翘边。头梁居中，避免向侧面拉线。若底座不平、裂纹或接头松动，先处理后再使用。

1. Seat cuff 08 on the socket rim. Insert the 44 mm end of mast 03 fully through the cuff into the socket. Keep the narrow 32 mm end up and the opening facing forward. The socket floor supports the mast.
2. Slide hub 04 over the narrow end until it rests on the shoulders. Point both pins up and align them with the blind holes under saddle 05. Seat the saddle fully across the stand. The joints allow clearance and have no latch. Secure loose joints or parts that lift when removing headphones with filament-compatible adhesive after the trial. Carry by the base.
3. Center tray 06 at X = 0, Y = −27 mm. Both ends have cord exits. Set iris 07 small end down around the aperture. Leave the tray removable or position with thin double-sided tape. Keep adhesive out of the aperture.
4. Check the unloaded base on a flat surface for warping. Protect the headphones and desk during the first gradual load test. Watch for lean, loose joints or lifted edges. Center the band and avoid sideways cable pulls. Correct instability, cracks or loose joints before use.

[返回模型 / Back to model](README.md)
