#!/usr/bin/env python3
"""Generate portable, coloured FC model build plates from print-oriented binary STLs.

Usage: python plates.py <project-root> [colors.json] [--name "Arc Dock"]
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

VERSION="0.1.0"
SIZE=220.0
QTY={k:1 for k in range(1,9)}
PART={1:('底座','Base'),2:('面板','Deck'),3:('立柱','Mast'),4:('连接座','Hub'),
      5:('头梁托','Saddle'),6:('托盘','Tray'),7:('光孔饰圈','Iris'),8:('饰套','Cuff')}
GROUP={1:0,2:1,3:0,4:0,5:1,6:0,7:2,8:2}
DEFAULT=['#20373C','#ECE3D1','#E89B47']
# Stable file stem, label in both languages, repetitions, rows from top down.
TRIAL=[
    ('trial-a','底座与托盘','Base + tray',1,[[1],[6]]),
    ('trial-b','面板与立柱','Deck + mast',1,[[2],[3]]),
    ('trial-c','托架与饰件','Cradle + trim',1,[[5,4],[8,7]])]
BATCH=[('trial-a','底座与托盘','Base + tray',2,[[1],[6]]),
       ('batch-masts','立柱与连接座','Masts + hubs',1,[[3],[4,4],[3]]),
       ('batch-deck','面板','Deck',2,[[2]]),
       ('batch-saddles','头梁托','Saddles',1,[[5],[5]]),
       ('batch-accents','金色饰件','Gold accents',1,[[8,8],[7,7]])]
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

def oriented(meshes):
    # Preserve the print face and only rotate in XY to fit a 220 mm square.
    result={}
    for key,m in meshes.items():
        if m.size[0] < m.size[1]:
            v=m.vertices.copy()
            v[:,0]=m.vertices[:,1]
            v[:,1]=m.size[0]-m.vertices[:,0]
            result[key]=Mesh(m.key,m.name,m.color,v,m.triangles,m.size[[1,0,2]])
        else:
            result[key]=m
    return result

def layout(mesh,rows):
    sizes=[(sum(mesh[k].size[0] for k in r),max(mesh[k].size[1] for k in r)) for r in rows]
    depth=sum(h for w,h in sizes)
    gy=min((SIZE-depth)/(len(rows)+1),16.0)
    if gy<5.0:raise ValueError(f'Not enough space between rows: {gy:.3f} mm')
    y=SIZE-(SIZE-depth-(len(rows)-1)*gy)/2
    arr=[]
    for row,(width,height) in zip(rows,sizes):
        y-=height
        gx=min((SIZE-width)/(len(row)+1),16.0)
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
    gap=min(math.hypot(max(i.x-j.x-j.w,j.x-i.x-i.w,0),max(i.y-j.y-j.d,j.y-i.y-i.d,0)) for i,j in itertools.combinations(arr,2)) if len(arr)>1 else math.inf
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

INK='#20373C'
PAPER='#F8F7F2'
MUTED='#526968'
ACCENT='#99551B'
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
    # Depth edges retain the outlines of recesses and raised details.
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
        col='#D4DBD9' if i%50==0 else '#DFE4E2'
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
    gap='—' if math.isinf(g) else f'{g:.2f}'
    return f'| {len(arr)} | {w:.2f} × {d:.2f} × {h:.2f} | {e:.2f} | {gap} |'

def preview(path,groups,mesh,title,batch,cache):
    nrows=(len(groups)+2)//3
    im=Image.new('RGB',(2200,212+nrows*846),PAPER)
    d=ImageDraw.Draw(im)
    label(d,(66,54),f'{title.upper()}   /   v{VERSION}   /   FCM',24,ACCENT,mono=True)
    label(d,(66,119),'两套分色试排   /   Two sets by color' if batch else '单套试打   /   Trial set',47,b=True)
    runs=sum(plan[3] for plan,arr in groups)
    qty=sum(plan[3]*len(arr) for plan,arr in groups)
    label(d,(2134,117),f'{runs} runs    ·    {qty} pcs    ·    220 × 220 mm',23,MUTED,mono=True,anchor='rm')
    for idx,(plan,arr) in enumerate(groups):
        stem,zh,en,count,rows=plan
        col=idx%3
        x=68+col*702
        y=203+(idx//3)*846
        no=str(idx+1).zfill(2) if batch else 'ABC'[idx]
        label(d,(x,y),no,26,ACCENT,b=True,mono=True)
        label(d,(x+55,y),zh+'   /   '+en,27,b=True)
        d.rounded_rectangle((x+559,y-20,x+655,y+21),radius=19,fill=INK)
        label(d,(x+607,y),'× '+str(count),23,'#FFFFFF',b=True,mono=True,anchor='mm')
        draw_plate(im,(x,y+50),655,arr,mesh,cache)
        w,dep,h,e,g=measure(arr)
        gap='—' if math.isinf(g) else f'{g:.2f} mm'
        label(d,(x,y+775),f'边距 Edge  {e:.2f} mm     /     间距 Gap  {gap}',21,MUTED)
    if batch:
        x,y=1472,1049
        label(d,(x,y),'打印顺序   /   Print sequence',28,b=True)
        label(d,(x,y+62),'按颜色换料，每次只打印一盘。',22,MUTED)
        label(d,(x,y+100),'Load one color and print each run separately.',21,MUTED)
        for j,(nm,runs) in enumerate([('墨青   Ink','01 × 2   +   02 × 1'),('米白   Shell','03 × 2   +   04 × 1'),('琥珀金   Gold','05 × 1')]):
            cy=y+191+j*95
            d.rounded_rectangle((x,cy-15,x+30,cy+15),radius=8,fill=mesh[[1,2,7][j]].color,outline='#97A39E',width=1)
            label(d,(x+54,cy),nm,24,b=True)
            label(d,(x+640,cy),runs,22,MUTED,mono=True,anchor='rm')
        d.line((x,y+458,x+645,y+458),fill=BORDER,width=2)
        label(d,(x,y+517),'5 种摆放，7 次打印，共 16 件。',27,b=True)
        label(d,(x,y+568),'5 layouts, 7 runs, 16 pieces in total.',24,MUTED)
        label(d,(x,y+669),'请先试装一套，再安排批量打印。',22,ACCENT,b=True)
        label(d,(x,y+707),'Check one complete assembly first.',22,ACCENT)
    im.save(path,optimize=True)

SETTINGS="""## 切片前 / Before slicing

- 摆盘按 220 × 220 mm 可用区设计。原点在左下角，XY 表示每件平面包围盒的左下角。间距按包围盒计算，单件盘记为“—”。表中数值四舍五入至 0.01 mm。图中小编号对应零件，右上角倍数对应整盘打印次数。
- 采用逐层打印。通用 3MF 记录几何、摆放和参考配色。导入后核对比例、贴床面和零件数量，按实际机型设置耗材与支撑。检查禁区、裙边、支撑和喷头活动范围，必要时拆盘。
- 可从 0.4 mm 喷嘴、PLA、0.20 mm 层高和 4 道壁开始试切。检查插槽、悬垂和桥接，按预览局部加支撑。机型和切片软件版本待定。尚未实际切片、打印或承重测试，耗时与用料待记录。

- The layout assumes a usable 220 × 220 mm area with the origin at bottom left. XY marks the lower-left corner of each footprint box. Gap is measured between boxes, with “—” on a one-piece plate. Values are rounded to 0.01 mm. Small numbers identify parts. The top-right multiplier gives the number of runs for the whole plate.
- Print by layer. Generic 3MF files carry geometry, placement and reference colors. Check scale, bed contact and quantities after import. Select the machine, material and supports. Check bed exclusions, brims, supports and toolhead clearance. Split the layout if needed.
- Try a 0.4 mm nozzle, PLA, 0.20 mm layers and four walls. Review sockets, overhangs and bridges in the slicer. Use local supports where needed. The printer and slicer version remain open. Slicing, print trials and load tests are pending. Record time and material after slicing.
"""
METRICS='| 每盘件数 / Pieces per run | 占用 / W × D × H (mm) | 最小边距 / Edge (mm) | 包围盒最小净距 / Gap (mm) |\n| ---: | --- | ---: | ---: |\n'

def run(project,palette,title):
    root=Path(project)/'print'
    layouts=root/'3mf'/'layouts'
    mesh=oriented(read_parts(root/'stl',palette))
    cache={}
    made={}
    for batch,plans in [(False,TRIAL),(True,BATCH)]:
        dest=root/'plates'/('production' if batch else 'validation')
        dest.mkdir(parents=True,exist_ok=True)
        groups=[(plan,layout(mesh,plan[4])) for plan in plans]
        qty=Counter(i.key for plan,arr in groups for _ in range(plan[3]) for i in arr)
        assert qty=={key:n*(2 if batch else 1) for key,n in QTY.items()}, qty
        if batch:
            header='两套分色试排 / Two sets by color'
            text="""先完成[单套验证](../validation/README.md)。以下五种摆放共打印七盘，每种零件各两件，共 16 件。第 01 盘复用单套的 A 盘，按本页次数计算一次即可。先印墨青色 01 两次、02 一次，再印米白色 03 两次、04 一次，最后印琥珀金色 05 一次。

Check a [single trial set](../validation/README.md) first. Five layouts require seven runs for two copies of every part, 16 pieces in total. Layout 01 reuses trial A. Follow the counts on this page only. Print ink layouts 01 twice and 02 once, then shell layouts 03 twice and 04 once. Finish with one run of gold layout 05."""
        else:
            header='单套试打 / Single-set trial'
            text="""先用同样的材料与层高，按 100% 比例打印[插接试片](../../3mf/layouts/fit-check.3mf)。检查插接松紧及接触面，确认配合后再打印 A、B、C 各一盘，共 8 件。试片另计。单色可直接试打。若要分色，B、C 盘需按零件指定耗材或拆盘。

Start with the [joint coupon](../../3mf/layouts/fit-check.3mf) at 100% scale using the intended material and layer height. Check socket fit and contact faces. Then print A, B and C once each for eight parts, excluding the coupon. A one-color trial is fine. For a multicolor finish, assign material by part or split B and C into separate runs."""
        doc=f'# {title} · {header}\n\nSource-Version: v{VERSION}\n\n[返回打印说明 / Print guide](../../README.md)\n\n{text}\n\n![摆盘俯视图 / Top views](preview.png)\n\n'
        for idx,(plan,arr) in enumerate(groups):
            stem,zh,en,count,rows=plan
            if stem in made:
                assert made[stem]==arr
            else:
                write_3mf(mesh,arr,title+' - '+en,layouts/(stem+'.3mf'))
                made[stem]=arr
            no=str(idx+1).zfill(2) if batch else 'ABC'[idx]
            doc+=f'## {no} · [{zh} / {en}](../../3mf/layouts/{stem}.3mf) × {count}\n\n'
            doc+=METRICS+stats(arr)+'\n\n'+table(mesh,arr)+'\n\n'
        preview(dest/'preview.png',groups,mesh,title,batch,cache)
        (dest/'README.md').write_text(doc+SETTINGS,encoding='utf-8')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('colors',type=Path,nargs='?')
    parser.add_argument('--name',default='Arc Dock')
    args=parser.parse_args()
    run(args.project, json.loads(args.colors.read_text(encoding='utf-8')) if args.colors else {}, args.name)
