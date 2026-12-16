# 弦月耳机架 / Arc Dock

Version: v0.1.0
Tag: none
Status: draft

这是一款给 [FluentControl](https://github.com/chuanjianghe1024-cmd/FluentControl) 设计的桌面耳机架。上方弧托悬挂耳机，立柱中间可穿线，前方浅盘放转接头和短线。即使暂时不装电路板，整套结构也能独立组装。装入 C3 和 BH1750 后，底座前缘的琥珀色圆环就是采光入口。后置 USB 连接传感器，耳机架没有充电功能。

A desktop stand for [FluentControl](https://github.com/chuanjianghe1024-cmd/FluentControl). It combines a curved headband rest, a cable opening and a small tray for adapters. It also assembles without electronics. Add a C3 and BH1750 to sense light through the amber ring at the front. The rear USB opening serves the sensor. The stand has no headphone charging circuit.

![耳机架与佩戴式耳机比例示意 / Stand with reference headphones](images/assembly.png)

## 开始试制 / First build

1. 下载[离线预览](docs/viewer.html)，在 WebGL 2 浏览器打开，可切换整机、分解、双板和局部剖视。耳机只作比例示意，打印文件共 8 件。
2. 按 100% 打印[立柱与插座试片](print/3mf/layouts/fit-check.3mf)。局部试片只检查横截面的松紧，整机插深为 32 mm。
3. 按[打印指南](print/README.md)和[单套摆盘](print/plates/validation/README.md)打印三盘。先阅读[装配说明](ASSEMBLY.md)，确认走线及承重后再考虑[两套分色摆盘](print/plates/production/README.md)。

1. Download the [offline viewer](docs/viewer.html) and open it in a WebGL 2 browser for assembly, exploded and PCB cutaway views. The headphones are a scale reference. Only the eight stand parts are printable.
2. Start with the [mast and socket samples](print/3mf/layouts/fit-check.3mf) at 100%. The short samples check the cross section. Full insertion depth is 32 mm.
3. Use the [print guide](print/README.md) and [three trial plates](print/plates/validation/README.md) for one set. Review [assembly](ASSEMBLY.md) and verify wiring and stability before using the [two-set color layouts](print/plates/production/README.md).

![正交三视图 / Orthographic views](images/three-view.png)

## 适配范围 / Fit guide

| 项目 / Item | 设计尺寸 / Nominal dimensions |
| --- | --- |
| 外形 宽 × 深 × 高 / Overall W × D × H | 184 × 150 × 282 mm |
| 头梁支撑 / Headband support | R100 mm，中心高度 / center height 279 mm |
| 头梁槽 / Headband channel | 挡边间 / between lips 46 mm，建议先试 / try up to 42 mm |
| 高度余量 / Vertical space | 托顶中心至面板 / crest to deck 250.2 mm，至托盘边 / to tray rim 243.2 mm |
| 立柱 / Mast | 44 × 20 × 202 mm，底部插深 / engagement 32 mm，单边间隙 / per-side clearance 0.25 mm |
| 收纳盘 / Tray | 外形 / outside 112 × 40 × 7 mm，内腔 / inside 106 × 34 mm，深 / depth 5 mm |
| 底座 / Base | 面板顶 / top 28.8 mm，塔座顶 / socket rim 87 mm，前方 / front −Y，后方 / rear +Y |
| 采光孔 / Aperture | Ø6.4 mm，光轴 / axis (0, −58) mm，后置 USB 开窗 / rear USB opening 16 × 8 mm |
| 布线 / Leads | 两板左右各留 / each side of each board 10 mm，六个软垫的压合高度 / six closed pad gaps 0.70 mm |

把耳机自然悬挂，从头梁内侧中点量到最低点。宽度先按 42 mm 内、垂高按 235 mm 内筛选，再检查耳罩与立柱、托盘及插线是否接触。渲染用参考耳机的垂高约 220 mm，耳罩底离面板约 30 mm。不同耳罩内倾角和头梁弧度会影响配合。

Measure from the middle of the headband underside to the lowest point while the headphones hang naturally. Start with a band up to 42 mm wide and a drop up to 235 mm, then check earcup, mast, tray and cable clearance. The reference headset has about 220 mm of drop and 30 mm above the deck. Headband curvature and earcup angle vary by model.

![零件分解 / Exploded parts](images/exploded.png)

## 未发布 / Unreleased

**v0.1.0 · 2026-12-16** 首版。底座塔座直接承重，弧托双销定位，面板可拆，板卡采用两层分体布置。底面中心为坐标原点，Z 向上。当前主装配 [model.step](model.step) 可导入 Fusion，原生 F3D 和 Fusion 回读待完成。

**v0.1.0 · 2026-12-16** First prototype with a load-bearing base socket, two locating pins, a removable deck and separate PCB levels. Origin at the desk center of the base, +Z up. [model.step](model.step) is the current assembly for Fusion import. Native F3D and Fusion reimport are pending.

- 已在 CadQuery / Open CASCADE 检查 8 个实体、28 对互穿、5 组插接路径、STEP 回读、STL 封闭性与 3MF 摆放。图纸由同版 CAD 生成。以均匀实心几何估算，空架重心投影约 (−0.06, 7.95) mm，居中悬挂时头梁载荷作用线通过 (0, 14) mm。两者均落在底面内。实际填充、脚垫、侧拉和偏载会改变稳定性。
- 使用 [FCM C3 SuperMini](https://github.com/chuanjianghe1024-cmd/fc-sensor-models/tree/2eb1d48b3cbca79bdd2e4338e3b9eeac736fec06/assets/esp32-c3-supermini) 与 [BH1750 / GY-302 V322](https://github.com/chuanjianghe1024-cmd/fc-sensor-models/tree/2eb1d48b3cbca79bdd2e4338e3b9eeac736fec06/assets/bh1750-gy302) 参考外形做数字试装。C3 板厚为参考值，感光板部分元件位置为估算。尚未做实物承重、打印、切片、配线、固件和光照测试，暂无额定承重。
- 参数修改见 [design.py](source/design.py) 和 [plates.py](source/plates.py)。安装 CadQuery 2.7.0、NumPy 和 Pillow，从本目录执行 `python source/design.py ../arc-dock-export` 可重建装配、打印件和摆盘。渲染图、装配说明和交互预览需单独更新。

- CadQuery / Open CASCADE checks covered eight solids, 28 component pairs, five insertion paths, STEP reimport, closed STL meshes and 3MF placement. Views come from the same CAD. With homogeneous solids the unloaded center projects to about (−0.06, 7.95) mm. A centered vertical load acts at (0, 14) mm. Both lie inside the footprint. Actual infill, feet, side pull and eccentric loads affect stability.
- Digital fit uses the linked FCM C3 SuperMini and BH1750 / GY-302 V322 references. C3 thickness is nominal and some sensor component positions are estimates. Slicing, physical printing, load, wiring, firmware and light tests are pending. No load rating is specified.
- To regenerate the assembly, printable parts and layouts with [design.py](source/design.py) and [plates.py](source/plates.py), install CadQuery 2.7.0, NumPy and Pillow, then run `python source/design.py ../arc-dock-export` from this directory. Renders, assembly instructions and viewer are maintained separately.

[FC](https://github.com/chuanjianghe1024-cmd/FluentControl) · [FCM](https://github.com/chuanjianghe1024-cmd/fc-sensor-models) · [FCSD](https://github.com/chuanjianghe1024-cmd/FCS-Drivers) · [来源及许可 / Notices](docs/NOTICE.md)
