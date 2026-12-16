#!/usr/bin/env python3
"""Generate portable, coloured FC model build plates from print-oriented binary STLs.

Usage: python plates.py <project-root> [colors.json] [--name "Lux Buddy"]
Requires Python 3.10+, NumPy and Pillow. No slicer profile, machine code or printer commands.
"""
from __future__ import annotations
import io
import argparse
import itertools
import math
import re
import json
from pathlib import Path
from functools import lru_cache
from collections import Counter
from dataclasses import dataclass
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape, quoteattr
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor, ImageChops

VERSION="0.2.0"
SIZE=220.0
QTY={1:1,2:1,3:1,4:1,5:1,6:2,7:2,8:2,9:1}
PART={1:('机身','Body'),2:('顶盖','Crown'),3:('饰边','Trim'),4:('面罩','Visor'),
      5:('表情','Expression'),6:('耳垫','Earpad'),7:('耳盖','Earcap'),
      8:('脚座','Foot'),9:('光孔饰圈','Iris')}
GROUP={1:0,2:0,3:2,4:1,5:2,6:1,7:2,8:1,9:2}
DEFAULT=['#EDE9DF','#223038','#57D5A9']
TITLES=[('01-shell','主壳','Shell'), ('02-dark','深色件','Dark'), ('03-accent','点缀件','Accent')]
TRIAL=[[1,2],[3,4,9],[8,6,6,8],[7,5,7]]
BATCH=[[[1,2],[1,2]],[[4,4],[6]*4,[8]*4],[[3,3],[9,5,5,9],[7]*4]]
STL=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('a','<u2')])
CORE='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
RELS='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
CONTENT=f'''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="{CT}">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>'''
REL=f'''<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="{RELS}">
  <Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>'''
@dataclass
class Mesh:
    key:int
    name:str
    color:str
    vertices:np.ndarray
    triangles:np.ndarray
    size:np.ndarray

@dataclass
class Item:
    key:int
    x:float
    y:float
    w:float
    d:float
    h:float

def read_parts(src:Path, palette):
    meshes={}
    for path in sorted(src.iterdir()):
        match=re.match(r'^(\d{1,2})(?:\D|$)',path.stem)
        if path.suffix.lower()!='.stl' or not match:continue
        k=int(match[1])
        if k not in QTY:raise ValueError(f'Unknown part prefix in {path.name}')
        if k in meshes:raise ValueError(f'Duplicate part number {k} in {src}')
        with path.open('rb') as f:
            f.seek(80); n=int.from_bytes(f.read(4),'little')
            if n==0 or 84+50*n!=path.stat().st_size: raise ValueError('Not a complete binary STL: '+str(path))
            points=np.fromfile(f,dtype=STL,count=n)['v'].astype(float).reshape(-1,3)
        assert np.isfinite(points).all()
        points-=points.min(axis=0)
        verts, inv=np.unique(points,axis=0,return_inverse=True)
        tris=inv.reshape(-1,3)
        assert np.all(np.diff(np.sort(tris,axis=1),axis=1)>0),f'degenerate triangles in {path.name}'
        sz=np.max(verts,axis=0)
        assert np.all(sz>0), 'Empty component'
        clr=palette.get(f'{k:02}',palette.get(str(k),DEFAULT[GROUP[k]])).upper()
        assert re.fullmatch(r'#[0-9A-F]{6}',clr),clr
        meshes[k]=Mesh(k,path.stem,clr,verts,tris,sz)
    if meshes.keys()!=QTY.keys():raise ValueError('Missing keys '+str(set(QTY)-set(meshes)))
    return meshes

def oriented(meshes,trial):
    # Keep the chosen up-axis, turning long parts on the bed for clearance.
    result={}
    for key,m in meshes.items():
        if key==4:
            # The visor prints outward-face down. Turn it 180 degrees on the
            # bed to keep its smile upright in both plate views.
            v=m.vertices.copy()
            v[:,:2]=m.size[None,:2]-v[:,:2]
            m=Mesh(m.key,m.name,m.color,v,m.triangles,m.size)
        longways_x=trial or key!=8
        if (m.size[0] < m.size[1] if longways_x else m.size[0] > m.size[1]):
            v=m.vertices.copy()
            v[:,0]=m.vertices[:,1]
            v[:,1]=m.size[0]-m.vertices[:,0]
            result[key]=Mesh(m.key,m.name,m.color,v,m.triangles,m.size[[1,0,2]])
        else:
            result[key]=m
    return result

def layout(mesh,rows,single=False):
    sizes=[(sum(mesh[k].size[0] for k in r),max(mesh[k].size[1] for k in r)) for r in rows]
    depth=sum(h for w,h in sizes)
    gy=min((SIZE-depth)/(len(rows)+1),9.0 if single else 17.0)
    if gy<5.0:raise ValueError(f'Not enough space between rows: {gy:.3f} mm')
    y=SIZE-(SIZE-depth-(len(rows)-1)*gy)/2
    arr=[]
    for row,(width,height) in zip(rows,sizes):
        y-=height
        gx=min((SIZE-width)/(len(row)+1),11.0 if single else 16.0)
        if gx<5.0:raise ValueError(f'Not enough space in {row}: {gx:.3f} mm')
        x=(SIZE-width-(len(row)-1)*gx)/2
        for k in row:
            w,d,h=mesh[k].size
            arr.append(Item(k,round(x,5),round(y+(height-d)/2,5),w,d,h))
            x+=w+gx
        y-=gy
    measure(arr)
    return arr

def measure(arr):
    margin=min(min(i.x,i.y,SIZE-i.x-i.w,SIZE-i.y-i.d) for i in arr)
    gap=min(math.hypot(max(i.x-j.x-j.w,j.x-i.x-i.w,0),max(i.y-j.y-j.d,j.y-i.y-i.d,0)) for i,j in itertools.combinations(arr,2))
    width=max(i.x+i.w for i in arr)-min(i.x for i in arr)
    depth=max(i.y+i.d for i in arr)-min(i.y for i in arr)
    height=max(i.h for i in arr)
    assert margin>=4.99 and gap>=4.99, (margin,gap)
    return [width,depth,height,margin,gap]

def number(n):
    # Preserve single-precision STL coordinates, including very small features.
    return ('%.9f'%n).rstrip('0').rstrip('.') if n else '0'

def write_3mf(mesh,arr,title,target):
    target.parent.mkdir(exist_ok=True,parents=True)
    keys=sorted({i.key for i in arr})
    palette=sorted({mesh[k].color for k in keys})
    b=io.StringIO()
    b.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    b.write(f'<model unit="millimeter" xml:lang="en-US" xmlns="{CORE}">\n')
    b.write('<metadata name="Title">'+escape(title+' v'+VERSION)+'</metadata>\n')
    b.write('<metadata name="Description">220 x 220 mm candidate arrangement. Review all slicer settings before printing.</metadata>\n')
    b.write('<resources><basematerials id="100">\n')
    for c in palette:b.write(f'<base name="Color {c}" displaycolor="{c}FF"/>\n')
    b.write('</basematerials>\n')
    for k in keys:
        m=mesh[k]
        b.write(f'<object id="{k}" type="model" name={quoteattr(m.name)} pid="100" pindex="{palette.index(m.color)}"><mesh><vertices>\n')
        b.writelines(f'<vertex x="{number(x)}" y="{number(y)}" z="{number(z)}"/>\n' for x,y,z in m.vertices)
        b.write('</vertices><triangles>\n')
        b.writelines(f'<triangle v1="{a}" v2="{u}" v3="{c}"/>\n' for a,u,c in m.triangles)
        b.write('</triangles></mesh></object>\n')
    b.write('</resources><build>\n')
    for i in arr:
        b.write(f'<item objectid="{i.key}" transform="1 0 0 0 1 0 0 0 1 {number(i.x)} {number(i.y)} 0"/>\n')
    b.write('</build></model>\n')
    with ZipFile(target,'w',compression=ZIP_DEFLATED,compresslevel=6) as z:
        z.writestr('[Content_Types].xml',CONTENT)
        z.writestr('_rels/.rels',REL)
        z.writestr('3D/3dmodel.model',b.getvalue())
    # Re-read actual xml and check counts, material references, placement and tessellation.
    with ZipFile(target) as z:
        assert z.testzip() is None
        root=ET.fromstring(z.read('3D/3dmodel.model'))
        assert root.attrib['unit']=='millimeter'
        assert ET.fromstring(z.read('_rels/.rels'))[0].attrib['Target'][1:] in z.namelist()
        assert ET.fromstring(z.read('[Content_Types].xml')).tag=='{'+CT+'}Types'
        r=root.find('{*}resources')
        mcolors=[f.attrib['displaycolor'] for f in r.find('{*}basematerials')]
        for obj in r.findall('{*}object'):
            k=int(obj.attrib['id'])
            assert mcolors[int(obj.attrib['pindex'])]==mesh[k].color+'FF'
            mm=obj[0]
            coords=np.asarray([[float(v.attrib[j]) for j in 'xyz'] for v in mm[0]])
            indices=np.asarray([[int(v.attrib[j]) for j in ('v1','v2','v3')] for v in mm[1]])
            assert np.array_equal(indices,mesh[k].triangles) and np.allclose(coords,mesh[k].vertices,atol=1e-8,rtol=0)
        builds=root.find('{*}build')
        assert len(builds)==len(arr)
        for entry,i in zip(builds,arr):
            t=[float(v) for v in entry.attrib['transform'].split()]
            assert int(entry.attrib['objectid'])==i.key
            assert t==[1,0,0,0,1,0,0,0,1,i.x,i.y,0]
    print(target.name,len(arr),'items. WDH, edge, gap:',np.round(measure(arr),2).tolist() if len(arr)>1 else np.round(mesh[arr[0].key].size,2).tolist(),flush=True)

def choosefont(bold=False,mono=False):
    if mono:
        names=['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf','C:/Windows/Fonts/consolab.ttf','/System/Library/Fonts/Menlo.ttc']
    elif bold:
        names=['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','C:/Windows/Fonts/msyhbd.ttc','/System/Library/Fonts/PingFang.ttc']
    else:
        names=['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','C:/Windows/Fonts/msyh.ttc','/System/Library/Fonts/PingFang.ttc']
    return next((p for p in names if Path(p).exists()),'DejaVuSans.ttf')

@lru_cache(None)
def font(size,b=False,mono=False):
    p=choosefont(b,mono)
    return ImageFont.truetype(p,size,index=2 if 'NotoSansCJK' in p else 0)

INK='#162F32'
PAPER='#F7F8F5'
MUTED='#526968'
TEAL='#006E5C'
GRID='#D9E2DE'
BORDER='#CDDAD5'
def label(draw,xy,txt,px,color=INK,b=False,mono=False,anchor='lm'):
    draw.text(xy,txt,font=font(px,b,mono),fill=color,anchor=anchor)

def project(mesh,ppmm):
    # Top view of the actual triangles. Face lighting and depth tint are illustrative.
    ss=2
    scale=ss*ppmm
    w,d,h=mesh.size
    shp=(max(1,round(w*scale)+4),max(1,round(d*scale)+4))
    out=Image.new('RGBA',shp,(0,0,0,0))
    draw=ImageDraw.Draw(out)
    tv=mesh.vertices[mesh.triangles]
    norm=np.cross(tv[:,1]-tv[:,0],tv[:,2]-tv[:,0])
    idx=norm[:,2]>1e-14
    tv=tv[idx];norm=norm[idx]
    norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-14)
    z=tv[:,:,2].mean(axis=1)
    q=tv[:,:,:2].copy()
    q[:,:,1]=d-q[:,:,1];q=q*scale+2
    order=np.argsort(z)
    diffuse=np.clip(norm@np.array([-.30,.41,.86]),-.3,1)
    tone=.63+.32*diffuse+.09*(z/h)
    albedo=np.array(ImageColor.getrgb(mesh.color),float)
    col=np.clip(albedo[None,:]*(tone[:,None]-.125*(1-z[:,None]/h))+8*(diffuse[:,None]-.45),0,255).astype(int)
    depth=Image.new('L',shp,0)
    ddraw=ImageDraw.Draw(depth)
    for a in order:
        poly=[tuple(p) for p in q[a]]
        draw.polygon(poly,fill=tuple(col[a]))
        ddraw.polygon(poly,fill=round(255*(z[a]/h)))
    # Depth discontinuities make small locating posts visible on a light cavity floor.
    occ=ImageChops.subtract(depth.filter(ImageFilter.MaxFilter(7)),depth)
    occ=ImageChops.multiply(occ,out.getchannel('A')).point(lambda t:min(85,t*2))
    out.paste((22,47,45,255),(0,0,*shp),occ)
    mask=out.getchannel('A')
    # Edge treatment highlights low-contrast white parts and all through-holes.
    border=ImageChops.subtract(mask,mask.filter(ImageFilter.MinFilter(5)))
    out.paste((32,64,63,255),(0,0,*shp),border.point(lambda t:int(t*.48)))
    return out.resize((max(1,round(w*ppmm)),max(1,round(d*ppmm))),Image.Resampling.LANCZOS)

def draw_plate(canvas,xy,L,arr,mesh,cache):
    draw=ImageDraw.Draw(canvas)
    x,y=xy
    p=L/SIZE
    draw.rounded_rectangle((x,y,x+L,y+L),radius=16,fill='#EAEEEB',outline=BORDER,width=2)
    for i in range(10,220,10):
        col='#D7DFDB' if i%50==0 else '#E1E7E3'
        j=round(i*p)
        draw.line((x+j,y+2,x+j,y+L-2),fill=col,width=1)
        draw.line((x+2,y+L-j,x+L-2,y+L-j),fill=col,width=1)
    for a in arr:
        loc=(a.key,L)
        if loc not in cache:cache[loc]=project(mesh[a.key],p)
        im=cache[loc]
        left,top=round(x+a.x*p),round(y+L-(a.y+a.d)*p)
        shadow=Image.new('RGBA',(im.width+16,im.height+16),(30,61,58,0))
        shadow.paste((30,61,58,58),(8,8,8+im.width,8+im.height),im.getchannel('A'))
        shadow=shadow.filter(ImageFilter.GaussianBlur(3))
        canvas.paste(shadow,(left-7,top-5),shadow)
        canvas.paste(im,(left,top),im)
        # Non-printing part ID labels sit in the negative space between rows.
        cy=top+im.height+round(2.9*p)
        label(draw,(left+im.width//2,cy),f'{a.key:02}',round(3.35*p),MUTED,mono=True,anchor='mm')
    label(draw,(x+1,y+L+21),'0',15,MUTED,mono=True)
    label(draw,(x+L,y+L+21),'220 mm',15,MUTED,mono=True,anchor='rm')

def draw_trial(path,arr,mesh,title):
    im=Image.new('RGB',(1640,1240),PAPER);d=ImageDraw.Draw(im)
    label(d,(64,61),title.upper()+'   /   v'+VERSION+'   /   01',24,TEAL,mono=True)
    label(d,(64,126),'单套试打   /   Trial set',45,b=True)
    label(d,(1575,119),'220 × 220 mm    ·    12 pcs',23,MUTED,mono=True,anchor='rm')
    draw_plate(im,(64,194),966,arr,mesh,{})
    label(d,(1090,217),'零件清单   /   Parts',28,b=True)
    d.line((1090,254,1575,254),fill=BORDER,width=2)
    for k in QTY:
        cy=299+(k-1)*76
        label(d,(1090,cy),f'{k:02}',21,TEAL,mono=True)
        d.rounded_rectangle((1146,cy-10,1166,cy+10),radius=5,fill=mesh[k].color,outline='#849891')
        label(d,(1188,cy),PART[k][0]+'   '+PART[k][1],22,b=True)
        label(d,(1574,cy),'×'+str(QTY[k]),20,MUTED,mono=True,anchor='rm')
    w,dd,h,edge,gap=measure(arr)
    d.line((1090,966,1575,966),fill=BORDER,width=2)
    for j,(nm,v) in enumerate([('最小边距  /  Edge',edge),('件间净距  /  Gap',gap),('最高件  /  Height',h)]):
        cy=1003+49*j;label(d,(1090,cy),nm,20,MUTED)
        label(d,(1575,cy),f'{v:.2f} mm',20,TEAL,mono=True,anchor='rm')
    label(d,(1090,1167),'待试切与试打  /  Slice and test first',20,TEAL,b=True)
    im.save(path,optimize=True)

def draw_batch(path,lists,mesh,title):
    im=Image.new('RGB',(2112,1000),PAPER);d=ImageDraw.Draw(im)
    label(d,(56,55),title.upper()+'   /   v'+VERSION+'   /   02',23,TEAL,mono=True)
    label(d,(56,111),'两套分色试排   /   Two-set batch layout',40,b=True)
    label(d,(2056,107),'3 × 220 mm square   ·   24 pcs',22,MUTED,mono=True,anchor='rm')
    cache={}
    for j,arr in enumerate(lists):
        x=56+680*j
        label(d,(x,193),f'{j+1:02}   '+TITLES[j][1]+'   /   '+TITLES[j][2],28,b=True)
        label(d,(x+640,195),f'{len(arr)} pcs',20,TEAL,mono=True,anchor='rm')
        draw_plate(im,(x,237),640,arr,mesh,cache)
        w,dd,h,edge,gap=measure(arr)
        label(d,(x,952),f'边距 Edge  {edge:.2f} mm    /    间距 Gap  {gap:.2f} mm',20,MUTED)
    im.save(path,optimize=True)

def table(mesh,arr):
    counts=Counter(i.key for i in arr)
    out=['| 编号 / ID | 零件 / Part | 数量 / Qty | 外形 / W × D × H (mm) | 左下角 / Lower-left XY (mm) |',
         '| --- | --- | ---: | --- | --- |']
    for k in sorted(counts):
        dims=' × '.join(f'{v:.2f}' for v in mesh[k].size)
        coords=' · '.join(f'({i.x:.2f}, {i.y:.2f})' for i in arr if i.key==k)
        out.append(f'| {k:02} | [{mesh[k].name}](../../stl/{mesh[k].name}.stl) | {counts[k]} | {dims} | {coords} |')
    return '\n'.join(out)

def stats(arr):
    w,d,h,e,g=measure(arr)
    return (f'| {len(arr)} | {w:.2f} × {d:.2f} × {h:.2f} | {e:.2f} | {g:.2f} |')

SETTINGS="""## 打印前 / Before printing

- 按 220 × 220 mm 方形可用区排放，原点在左下角。表格用打印朝向下各件包围盒的左下角定位，尺寸和间距四舍五入至 0.01 mm。图中的编号仅用于识别零件。导入后检查尺寸、方向、件数和底面是否贴床，确认切片器没有自动居中或重新排列。
- 布局使用通用 3MF，按层同时打印。颜色是显示参考，切片器可能忽略它。请自行指定机型、耗材、颜色和支撑，核查热床禁区、裙边、辅助结构和喷头间隙。若边距不足，拆盘或重新排放。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 3 道壁开始试切。按实际切片逐层检查桥接和悬空，必要时局部加支撑。未指定打印机和切片器版本，未执行切片、打印或实装，耗时和用料待记录。

- The layout assumes a usable 220 × 220 mm square with the origin at bottom left. Coordinates locate the lower-left corner of each print-oriented bounding box. Values are rounded to 0.01 mm. IDs in the preview identify parts only. Check scale, orientation, quantities, bed contact and any automatic repositioning after import.
- This generic 3MF layout assumes printing all parts by layer. Display colors may be ignored. Choose your own machine, material, color mapping and supports. Check bed exclusions, brims, other generated structures and toolhead clearance. Repack or split the plate if needed.
- A 0.4 mm nozzle, PLA, 0.20 mm layers and three walls are starting points for slicing. Inspect bridges and overhangs layer by layer and add local supports as needed. No printer or slicer version has been selected. Slicing, printing, fit, duration and material use remain unverified.
"""
METRICS='| 件数 / Qty | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |\n| ---: | --- | ---: | ---: |\n'
def run(project,palette,title):
    src=project/'print'/'stl'
    meshes=read_parts(src,palette)
    val=project/'print'/'plates'/'validation'
    prod=project/'print'/'plates'/'production'
    layouts=project/'print'/'3mf'/'layouts'
    for folder in (val,prod,layouts):
        folder.mkdir(parents=True,exist_ok=True)
    trial_mesh=oriented(meshes,True)
    meshes=oriented(meshes,False)
    single=layout(trial_mesh,TRIAL,True)
    groups=[layout(meshes,rows) for rows in BATCH]
    assert Counter(i.key for i in single)==QTY
    assert Counter(i.key for a in groups for i in a)=={k:2*n for k,n in QTY.items()}
    write_3mf(trial_mesh,single,title+' - single trial',layouts/'single.3mf')
    draw_trial(val/'preview.png',single,trial_mesh,title)
    trial=f"""# {title} · 单套验证 / Single-set trial

Source-Version: v{VERSION}

[局部试片 / Fit check](../../3mf/layouts/fit-check.3mf) · [单套 3MF / Trial 3MF](../../3mf/layouts/single.3mf) · [返回打印说明 / Print guide](../../README.md)

先按 100% 比例打印两条 28 × 58 mm 的局部试片，一体压柱朝上。下试片已包含饰边高度，两片合拢时无需再加 03。用实际焊好的两块板和 USB 线检查柱端 0.7 mm 的设计间隙。可先贴 0.8–1.0 mm 厚的柔软绝缘泡棉，试合后调整厚度。若板件弯曲或试片不能贴合，先排除夹线与泡棉过厚。

单套盘含 9 种零件，共 12 件。01 和 02 的一体压柱均朝上，整机另装 03 饰边。可先用同色材料试打，合盖后用胶带暂时固定，无需螺丝。检查两侧走线、USB 插拔、板件固定和光孔对位后，再决定是否粘合或批量打印。

Print the two 28 × 58 mm fit strips at 100% scale with the integral posts facing up. The lower strip includes the trim height, so the test does not need part 03. Check the nominal 0.7 mm gap at each post tip using the soldered boards and USB cable. Start with 0.8–1.0 mm soft insulating foam and adjust after test fitting. If either PCB bends or the strips fail to meet, check for trapped wires or excess foam thickness.

The full trial plate contains 12 pieces across nine designs. Both 01 and 02 print with their integral posts upright. Fit the separate trim 03 on the full enclosure. A single color is sufficient for a trial. Hold the cover closed with tape, without screws. Check side wire routing, USB access, board retention and aperture alignment before bonding or printing more sets.

![单套俯视图 / Trial plate](preview.png)

{METRICS}{stats(single)}

{table(trial_mesh,single)}

{SETTINGS}"""
    (val/'README.md').write_text(trial,encoding='utf-8')
    production=f"""# {title} · 两套分色试排 / Two-set batch layout

Source-Version: v{VERSION}

[单套验证 / Trial](../validation/README.md) · [返回打印说明 / Print guide](../../README.md)

三盘各打印一次，共 24 件，可组成两套。每盘对应一类颜色，可分三次换料打印。先检查单套实物的压柱、泡棉厚度、左右走线和合盖配合。01 和 02 均保持一体压柱朝上，每套另装一圈 03。合盖用胶带或胶粘剂固定，无需螺丝。

Print each color plate once for 24 pieces and two complete sets. Check the integral posts, foam thickness, side wire routing and lid fit on one trial set first. Keep the posts on 01 and 02 upright during printing. Each enclosure needs one separate trim 03. Secure the lid with tape or adhesive. No screws are needed.

![分色俯视图 / Grouped plates](preview.png)

"""
    for j,arr in enumerate(groups):
        slug,zh,en=TITLES[j]
        write_3mf(meshes,arr,title+' - '+en,layouts/f'batch-{slug[3:]}.3mf')
        production+=f'## {j+1:02} · [{zh} / {en}](../../3mf/layouts/batch-{slug[3:]}.3mf)\n\n'+METRICS+stats(arr)+'\n\n'+table(meshes,arr)+'\n\n'
    draw_batch(prod/'preview.png',groups,meshes,title)
    (prod/'README.md').write_text(production+SETTINGS,encoding='utf-8')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('colors',type=Path,nargs='?')
    parser.add_argument('--name',default='Lux Buddy')
    args=parser.parse_args()
    run(args.project, json.loads(args.colors.read_text(encoding='utf-8')) if args.colors else {}, args.name)
