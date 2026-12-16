"""Arc Dock • CAD in millimetres. Run with Python 3.12 and CadQuery 2.7.
python source/design.py <output_dir> [--work <temporary_dir>]
Coordinates: desk z=0, front -Y, rear USB +Y. Each component is a solid.
"""
from pathlib import Path
import math, argparse, json, tempfile
import cadquery as cq
from cadquery import Vector
import plates
from plates import read_parts,write_3mf,Item
ap=argparse.ArgumentParser()
ap.add_argument('directory',type=Path)
ap.add_argument('--work',type=Path)
args=ap.parse_args()
dest=args.directory
tmp=args.work
for d in ('print/stl','print/step','print/3mf'):
 (dest/d).mkdir(exist_ok=True,parents=True)
if tmp: (tmp/'mesh').mkdir(exist_ok=True,parents=True)
W,D,R=184.,150.,34.
WALL,SLIP=2.8,.30
FIT=.25                     # per side, mast and upper tenon
UW,UD,UR=W-2*WALL,D-2*WALL,R-WALL
CX,CY=-45.,46.              # lower electronics module datum
LX,LY=0.,-58.               # aperture axis
Y=14.                       # mast axis
PAD_GAP=.70
C3_TOP,BH_BACK=9.1,22.2
PALETTE={'shell':'#ECE3D1','ink':'#20373C','gold':'#E89B47'}
origin=(0,0,0)
def box(x,y,z,w,d,h,r=0):
 a=cq.Workplane('XY',origin=(x,y,z)).box(w,d,h,centered=(True,True,False))
 return a.edges('|Z').fillet(r) if r else a
def disk(x,y,z,r,h):
 return cq.Workplane('XY',origin=(x,y,z)).circle(r).extrude(h)
def ring(z,h,w,d,r,t):
 return box(0,0,z,w,d,h,r).cut(box(0,0,z-.1,w-2*t,d-2*t,h+.2,r-t))
def rx(a,n): return a.rotate(origin,(1,0,0),n)
def ry(a,n): return a.rotate(origin,(0,1,0),n)
def tr(a,x,y,z):return a.translate((x,y,z))
def post(x,y,start,end,w,d,taper):
 L=abs(end-start)
 shaft=box(0,0,0,w,d,L,1.10).edges('>Z').chamfer(taper)
 root=box(0,0,0,w+1.6,d+1.6,2.3,1.6).edges('>Z').chamfer(1.15)
 p=shaft.union(root)
 if end<start:p=rx(p,180)
 return tr(p,x,y,start)
def socket(z,h):
 return box(0,Y,z,44+2*FIT,20+2*FIT,h,4+FIT)
def base():
 # Load transfers through the floor and socket, bypassing the lid.
 a=box(0,0,0,W,D,21.6,R).edges('<Z').chamfer(1.5)
 void=box(0,0,3.6,UW,UD,21,UR).edges('<Z').fillet(1.6)
 a=a.cut(void)
 tower=box(0,Y,3.5,56,32,83.5,10)
 tower=tower.cut(socket(55,34))
 flange=box(0,Y,3.5,76,52,11,18).edges('>Z').chamfer(9.6)
 a=a.union(tower).union(flange)
 for s in (-1,1):
  a=a.union(box(s*52,Y,3.5,47,4,7,1.4).edges('>Z').chamfer(1.0))
  a=a.union(box(0,Y+s*33,3.5,4,36,7,1.4).edges('>Z').chamfer(1.0))
  a=a.cut(box(s*89.32,-6,19.3,.70,23,.95))
  for y in (2.8,22.7):
   a=a.union(box(CX+s*5.85,CY+y,3.5,1.55,2.05,4.6,.28))
  for y in (2.2,23.25):
   a=a.union(box(CX+s*9.85,CY+y,3.5,1.3,1.4,5.8,.32))
  a=a.union(box(CX+s*5.95,CY+.45,3.5,2.2,1.5,5.8,.25))
  a=a.union(box(CX+s*8.32,CY+25.025,3.5,1.38,1.45,5.8,.25))
  a=a.union(post(LX-.177+s*5.75,LY+.95,3.5,BH_BACK-PAD_GAP,4.,5.8,.8))
 a=a.cut(rx(box(CX,6.55,-78,16,8,7.25,1.4),90))
 # Five vertical vents behind the tower.
 for j,h in enumerate((5.,8.,11.,8.,5.)):
  a=a.cut(rx(box((j-2)*4.6,11.6,-77,2.3,h,7,1.14),90))
 return a
def deck():
 # Printed face down. The through opening clears the tower until seated.
 a=box(0,0,21.6,W,D,7.2,R).edges('>Z').fillet(3.6)
 a=a.cut(box(0,0,21.5,UW,UD,3.,UR).edges('>Z').fillet(1.2))
 a=a.union(ring(21.6,1.6,UW+2.,UD+2.,UR+1.,3.5))
 a=a.union(ring(18.0,5.15,UW-2*SLIP,UD-2*SLIP,UR-SLIP,1.8))
 a=a.cut(box(0,Y,20,56.8,32.8,12,10.4))
 a=a.cut(disk(LX,LY,23.5,3.2,3.2))
 a=a.cut(cq.Solid.makeCone(3.2,6.5,3.3,Vector(LX,LY,25.6),Vector(0,0,1)))
 a=a.cut(box(LX,LY+10.6,24.3,16.4,4.1,2.4,1.0))
 for s in (-1,1):
  for y in (11.3,21.0):
   a=a.union(post(CX+s*4.75,CY+y,24.6,C3_TOP+PAD_GAP,4.,4.4,.4))
  a=a.union(box(LX-.177+s*6.45,LY+.95,23.3,1.15,4.6,1.35,.27))
  for yy in (-4.85,6.5):
   a=a.union(box(LX-.177+s*8.1,LY+yy,21.2,1.4,2.45,3.45,.32))
  a=a.union(box(LX-.177+s*3.8,LY-7.955,21.2,2.55,1.4,3.45,.3))
  a=a.union(box(LX-.177+s*6.52,LY+12.545,21.2,1.22,1.4,5.65,.3))
 return a
def mast():
 # Sideways printing keeps the fibres along the length of the beam.
 a=box(0,Y,55,44,20,177,4).edges('<Z').chamfer(.7)
 a=a.union(box(0,Y,231.9,32,20,25.1,4).edges('>Z').chamfer(.7))
 # Open cable pass-through. Relieved edges help protect cords.
 q=rx(box(0,161,-27,20,114,27,9.95),90)
 a=a.cut(q)
 for y in (Y-10,Y+10):
  sel=cq.selectors.BoxSelector((-11,y-.05,103),(11,y+.05,219))
  a=a.edges(sel).chamfer(1.35)
 return a
def hub():
 a=box(0,Y,232,64,42,25,14).edges('<Z').chamfer(4).edges('>Z').fillet(2.2)
 a=a.cut(box(0,Y,231,32+2*FIT,20+2*FIT,28,4+FIT))
 for s in (-1,1):
  a=a.union(disk(s*24,Y,256.9,4,4.6).edges('>Z').chamfer(.6))
 return a
def saddle():
 # A 100 mm radius barrel supports the band. The narrow end rims are 3 mm taller.
 def arc(radius):
  return cq.Workplane('XY').newObject([cq.Solid.makeCylinder(radius,76,Vector(0,Y-38,179),Vector(0,1,0))])
 a=box(0,Y,257,100,60,30,12).intersect(arc(103))
 trough=box(0,Y,256,110,46,35,2).cut(arc(100))
 a=a.cut(trough)
 a=a.edges('<Z').chamfer(2)
 # Round the two long lips prior to cutting the dowel recesses.
 edges=[e for e in a.edges().vals() if e.BoundingBox().zmin>264 and e.BoundingBox().zmax>276 and e.Length()>65]
 if edges:a=a.newObject(edges).fillet(1.1)
 for s in (-1,1):
  a=a.cut(disk(s*24,Y,256,4.28,6.))
 return a
def tray():
 # A cable can pass out of either short end while the plug rests in the dish.
 a=box(0,-27,28.8,112,40,7,17).edges('>Z').fillet(1.2).edges('<Z').chamfer(.55)
 a=a.cut(box(0,-27,30.8,106,34,8,14).edges('<Z').fillet(2.))
 a=a.cut(ry(disk(-35.5,-27,-60,3.35,120),90))
 return a
def iris():
 a=disk(LX,LY,28.8,9.3,1.25).edges('>Z').fillet(.50)
 return a.cut(cq.Solid.makeCone(6.35,7.8,1.45,Vector(LX,LY,28.75),Vector(0,0,1)))
def cuff():
 a=box(0,Y,87,58,34,4,11).edges('>Z').fillet(1.1).edges('<Z').chamfer(.6)
 return a.cut(socket(86,7))
def seated(a):
 b=a.val().BoundingBox()
 return tr(a,-(b.xmax+b.xmin)/2,-(b.ymax+b.ymin)/2,-b.zmin)
assembly=cq.Assembly(name='Arc_Dock')
parts=[];registry={};colors={}
def component(num,name,colour,part,angle=0):
 key=f'{num:02}_{name}'
 colors[key[:2]]=PALETTE[colour]
 p=seated(rx(part,angle)) if angle else seated(part)
 assert len(p.solids().vals())==1 and p.val().isValid(),key
 p.val().exportStl(str(dest/'print/stl'/(key+'.stl')),tolerance=.018,angularTolerance=.11,relative=False)
 cq.exporters.export(p,str(dest/'print/step'/(key+'.step')))
 print(key,round(p.val().Volume(),1),flush=True)
 h=PALETTE[colour][1:]
 rgb=[int(h[j:j+2],16)/255 for j in (0,2,4)]
 assembly.add(part.val(),name=key,color=cq.Color(*rgb))
 registry[key]=colour
 parts.append((key,part.val()))
 if tmp:
  part.val().exportStl(str(tmp/'mesh'/(key+'.stl')),tolerance=.018,angularTolerance=.09,relative=False)
  part.val().exportBrep(str(tmp/(key+'.brep')))
B=base()
component(1,'Base','ink',B)
C=deck()
component(2,'Deck','shell',C,180)
M=mast()
component(3,'Mast','ink',M,90)
H=hub()
component(4,'Hub','ink',H)
S=saddle()
component(5,'Saddle','shell',S)
component(6,'Tray','ink',tray())
component(7,'Iris','gold',iris())
component(8,'Cuff','gold',cuff())
assembly.export(str(dest/'model.step'))
if tmp:
 (tmp/'registry.json').write_text(json.dumps(registry,indent=2))
 (tmp/'colors.json').write_text(json.dumps(colors,indent=2))
plates.run(dest,colors,'Arc Dock')
meshes=read_parts(dest/'print/stl',colors)
for k,m in meshes.items():
 write_3mf(meshes,[Item(k,0.,0.,*m.size)],m.name,dest/'print/3mf'/(m.name+'.3mf'))
# A pair of short samples with true contact outlines and production orientation.
with tempfile.TemporaryDirectory() as d:
 path=Path(d)
 for num,s in [('01_Socket',B.intersect(box(0,Y,71,65,42,16))),('02_Mast',rx(M.intersect(box(0,Y,54,50,28,31)),90))]:
  p=seated(s)
  assert len(p.solids().vals())==1 and p.val().isValid()
  p.val().exportStl(str(path/(num+'.stl')),tolerance=.018,angularTolerance=.11,relative=False)
 old=plates.QTY
 plates.QTY={1:1,2:1}
 try:
  samples=read_parts(path,{'01':PALETTE['ink'],'02':PALETTE['ink']})
  arr=[Item(k,x,94,*samples[k].size) for k,x in [(1,55),(2,121)]]
  write_3mf(samples,arr,'Arc Dock - mast fit',dest/'print/3mf/layouts/fit-check.3mf')
 finally:
  plates.QTY=old
print('Done',flush=True)
