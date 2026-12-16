# Lux Buddy · 桌面光感机器人

Version: v0.2.0
Tag: none
Status: draft

**未发布试制版** · 当前装配文件为 [model.step](model.step)。已完成参考板数字装配与网格检查。Fusion 原生主文件与回读、机型切片、实物试打和 FC 联调均待完成。

**Unreleased prototype** · [model.step](model.step) is the current assembly. Digital board fit and mesh checks passed. The native Fusion file and reimport, machine-specific slicing, trial print and FC integration test are pending.

奶白机身、薄荷绿采光环和耳罩组成一个桌面光感摆件。下壳固定 ESP32-C3 SuperMini，顶盖固定 BH1750。外壳内的六根一体柱通过薄软垫轻压两块板，左右两侧留给焊线。无需螺丝或单独压条。套圈只定位，合盖后用可移胶带固定，长期封合可在内侧藏胶槽点胶。

Lux Buddy is a desktop ambient-light sensor for FluentControl. Six integral posts use soft pads to retain the ESP32-C3 SuperMini in the base and the BH1750 in the crown. Wiring fits along both sides. The locating skirt aligns the lid. Secure it with removable tape or spot-bond inside the grooves for permanent closure.

![装配预览 / Assembly](images/assembly.png)

![免螺丝结构 / Screwless cutaway](docs/section.png)

## 先试两片 / Start with two samples

1. 按 100% 打印[原尺寸试片](print/3mf/layouts/fit-check.3mf)。两片占用 64 × 58 mm，一并验证 USB、焊点、柱高和板厚。柱端设计间隙 0.70 mm，建议从总厚 0.8 mm 的柔软绝缘泡棉试起。详见[装配说明](ASSEMBLY.md)。
2. 试合通过后再打印[单套 12 件](print/3mf/layouts/single.3mf)。整机必须装 03 饰边，试片已包含该高度。见[分色与打印方向](print/README.md)或[两套分色盘](print/plates/production/README.md)。
3. 下载到本地后用支持 WebGL 2 的浏览器打开[交互预览](docs/viewer.html)，切换至内部剖视，拖动展开滑块。用 Fusion 打开[装配 STEP](model.step)可编辑独立实体，不含原生 Fusion 时间线。

1. Print the [full-size coupons](print/3mf/layouts/fit-check.3mf) at 100%. The pair occupies 64 × 58 mm. Check plug, solder, posts and both boards. Start with 0.8 mm soft insulating foam for the 0.70 mm nominal gaps. See [assembly](ASSEMBLY.md).
2. Print the [12-piece set](print/3mf/layouts/single.3mf) after the fit check. The full enclosure requires trim 03. Its height is built into the samples. See [print orientation and colors](print/README.md) and [batch plates for two sets](print/plates/production/README.md).
3. Download and open the [interactive viewer](docs/viewer.html) in a WebGL 2 browser. Select the cutaway and drag the separation slider. The [assembly STEP](model.step) imports into Fusion as separate solids without a native timeline.

![试片 / Test sections](docs/fit-check.png)

## 板卡参考 / Board references

[ESP32-C3 SuperMini](../assets/esp32-c3-supermini/) 元件面向下，USB 朝后。[BH1750 · GY-302](../assets/bh1750-gy302/) 感光面朝上，焊排朝 USB 一侧。两板用软线连接，先在壳外焊接。接线和配套驱动版本需按实物及固件核对。

Mount the C3 components down with USB at the rear. Face the GY-302 sensor up and the pad row toward USB. Solder flexible wires outside the enclosure. Verify the wiring and driver version against the actual boards and firmware.

## 配合尺寸 / Mechanical fit

| 项目 / Item | 单位 mm / Dimensions in mm |
| --- | --- |
| 整机含脚座和耳罩 / Overall W × D × H | 101.40 × 64.75 × 64.45 |
| 主体 / Body | 84 × 58，圆角 / corner radius 12，侧壁 / wall 2.4 |
| 下板 / Lower PCB | ESP32-C3 SuperMini 22.5 × 17.8 × 1.0，USB 朝后 / USB to rear |
| 上板 / Upper PCB | BH1750 · GY-302 V322 14.2 × 18.5 × 1.1，含元件 / total 2.0 |
| PCB 间净距 / Clear PCB separation | 43.60，局部压柱除外 / excluding the posts |
| 左右空区 / Side clearances | 每侧净空 / verified per side 10 × 36 × 49 |
| USB 后窗 / Rear USB port | 16 × 8，圆角 / corner radius 1.4 |
| 采光 / Light path | 前移 5 / 5 forward，喉部 / throat Ø6.4，45° 扩口 / flare，感光芯片到盖内基准面 / IC to inner plane 0.42 |
| 上盖 / Lid | 连续内套圈 / continuous skirt 1.6，单边间隙 / side clearance 0.30，插入下壳 / engagement 2.5 |

![正交三视图 / Orthographic views](images/three-view.png)

![拆分图 / Exploded parts](images/exploded.png)

## 未发布 / Unreleased

**0.2.0 · 2026-12-16** 去掉两根压条、四颗螺丝及螺柱。下壳两根托柱与盖内四根压柱一体打印。感光板、采光孔和饰圈一起前移 5 mm。XY 原点在壳体中心，采光轴 (0, −5)，前方 −Y，后方 +Y，Z 向上，桌面 Z = −2.8 mm。两代壳体请勿混装。

**0.2.0 · 2026-12-16** Six integrated posts replace two keeper bars and four screws. The upper board, aperture and iris moved 5 mm forward. XY zero is at the shell center. The optical axis is (0, −5). Front is −Y, rear +Y, up +Z, and the desk is at Z = −2.8 mm. Use matched halves of the same version.

**0.1.0 · 2026-12-16** 早期本地样稿，未发布。首版分体桌面款，采用螺丝压条。两版均要求分开安装的板件和软线，L7 背焊板组需要先拆分。
**0.1.0 · 2026-12-16** Unreleased local design. Initial desktop prototype with screwed keepers. Both designs require separate boards and flexible leads. A back-to-back L7 assembly must first be separated.

- 已回读装配 STEP 和单件 STEP，检查 9 种 STL 和全部 3MF。12 件打印件两两未检出体积互穿。盖子从合拢到上移 5 mm 共检查 9 个位置。C3 网格和 GY-302 参考实体均通过装板模拟，六个柱端投影均位于实心板面。后窗通过 12 × 6、14 × 7 和 15 × 7 mm 居中矩形插头检具。
- 以上为数字检查。C3 板厚取参考值，GY-302 部分元件位置为估算。板背突出物、焊锡、排针、软垫压力、上盖保持力和光照视场需用实物确认。尚未在具体打印机上切片或试打。装配 STEP 只含打印件。板件与软垫仅在预览中示意。
- 可修改 [CadQuery 源文件](source/design.py)，同目录保留[摆盘脚本](source/plates.py)。安装 cadquery 2.7.0、numpy 和 Pillow 后，在项目根目录运行 `python source/design.py ../lux-buddy-export`。生成器重建实体与打印文件，说明、渲染图和交互预览单独维护。本试制版尚未创建 Git 标签。

- The full and individual STEP files were reimported. All nine STL meshes and all 3MF files were checked. The 12 prints have no detected pairwise volume overlap. Nine closure offsets from 0 to 5 mm were tested. Both board references passed insertion checks. All six post faces project onto solid board areas. Centered 12 × 6, 14 × 7 and 15 × 7 mm rectangular plug gauges passed the rear opening.
- These are digital checks. C3 thickness is a reference value. Some GY-302 component positions are estimates. Check actual board backs, solder, headers, pad compression, closure retention and optical field of view. Machine-specific slicing and printing are pending. The assembly STEP includes prints only. Board and pad representations are for illustration.
- To regenerate geometry and print files, keep the [CadQuery source](source/design.py) and [plate script](source/plates.py) together. Install cadquery 2.7.0, numpy and Pillow and run `python source/design.py ../lux-buddy-export` from the project root. Instructions, renders and viewer are maintained separately. No Git release tag was created.

[FC](https://github.com/chuanjianghe1024-cmd/FluentControl) · [FCM](https://github.com/chuanjianghe1024-cmd/fc-sensor-models) · [FCSD](https://github.com/chuanjianghe1024-cmd/FCS-Drivers) · [来源与许可 / Sources and license](docs/NOTICE.md)
