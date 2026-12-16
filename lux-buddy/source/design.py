"""Lux Buddy • dimensions in mm • run with Python and CadQuery 2.7
python design.py <output_dir> [--work <temporary_dir>]
The named solids are positioned for assembly. Print exports are re-oriented.
"""
import cadquery as cq, math, sys, json, argparse
from pathlib import Path
from cadquery import Vector
ap=argparse.ArgumentParser()
ap.add_argument('directory',type=Path)
ap.add_argument('--work',type=Path)
args=ap.parse_args()
dest=args.directory
tmp=args.work
for d in ('print/stl','print/step','print/3mf'):
 (dest/d).mkdir(exist_ok=True,parents=True)
if tmp: (tmp/'mesh').mkdir(exist_ok=True,parents=True)
W,D,R=84.,58.,12.
WALL,SLIP=2.4,.30
UW,UD,UR=W-2*WALL,D-2*WALL,R-WALL
T=1.6
LIGHT_Y=-5.0    # BH1750 optical axis; board + aperture + iris move together
PAD_GAP=.70     # allowance per post for a compressible non-conductive pad
C3_TOP=11.0
BH_BACK=54.6
PALETTE={'shell':'#F1EADF','ink':'#20313A','mint':'#57D8AC'}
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
def post(x,y,start,end,w,d,taper):
 # Both halves print base down, posts vertical. Round the four long edges.
 # The chamfers are reductions in cross section toward the free end.
 L=abs(end-start)
 shaft=box(0,0,0,w,d,L,1.10).edges('>Z').chamfer(taper)
 root=box(0,0,0,w+1.6,d+1.6,2.3,1.6).edges('>Z').chamfer(1.15)
 p=shaft.union(root)
 if end<start: p=rx(p,180)
 return p.translate((x,y,start))
def body():
 outer=box(0,0,3.4,W,D,44,R).edges('<Z').fillet(4.4)
 inner=box(0,0,5.5,UW,UD,45,UR).edges('<Z').fillet(1.8)
 a=outer.cut(inner)
 # The flat top of the rear port bridges 13.2 mm. Pocket reaches the plug face.
 port=rx(box(0,8.45,-32,16,8.0,7.25,1.4),90)
 a=a.cut(port)
 for s in [-1,1]:
  # Narrow feet under unsoldered areas of the board, plus distributed stops.
  for y in [2.8,22.7]:
   a=a.union(box(s*5.85,y,5.4,1.55,2.05,4.6,.28))
  for y in [2.2,23.25]:
   a=a.union(box(s*9.85,y,5.4,1.3,1.4,5.8,.32))
  # Split the end stops to keep the antenna and rear connector clear.
  a=a.union(box(s*5.95,.45,5.4,2.2,1.5,5.8,.25))
  a=a.union(box(s*8.32,25.025,5.4,1.38,1.45,5.8,.25))
  # Opposing sensor lands leave the light path and solder row free.
  a=a.union(post(-.177+s*5.75,LIGHT_Y+.95,5.4,BH_BACK-PAD_GAP,4.,5.8,.8))
  # Rear thermal slots. Short rounded roofs keep bridges small.
  for j,h in enumerate([9.0,14.0,19.0,14.0,9.0]):
   a=a.cut(rx(box(s*(13.2+j*3.75),29,-30,2.05,h,5.5,1.02),90))
  # Captive glue pockets on inner flat walls, under the lip.
  a=a.cut(box(s*39.72,0,45.45,.68,20,.85))
 # Recessed rear monogram, upright as viewed from the USB side.
 for x,z,w,h in [(6.,29.,1.55,9.),(3.65,32.75,5.9,1.5),(4.,29.3,5.1,1.5),(-2.15,29.,1.55,9.),(-4.5,32.75,5.9,1.5),(-4.5,25.25,5.9,1.5)]:
  a=a.cut(box(x,28.96,z-h/2,w,1.12,h))
 return a
def crown():
 z=49.
 a=box(0,0,z,W,D,11.4,R).edges('>Z').fillet(5.2)
 inner=box(0,0,z-.1,UW,UD,8.,UR).edges('>Z').fillet(2.1)
 a=a.cut(inner)
 # The registration lip grows inward from the sidewall via a ledge.
 a=a.union(ring(49.,1.65,81.,55.,10.5,3.1))
 a=a.union(ring(44.9,5.5,UW-2*SLIP,UD-2*SLIP,UR-SLIP,1.6))
 a=a.cut(disk(0,LIGHT_Y,56.,3.2,2))
 a=a.cut(cq.Solid.makeCone(3.2,6.4,3.2,Vector(0,LIGHT_Y,57.3),Vector(0,0,1)))
 # A recessed trough for through-hole solder on the +Y edge.
 a=a.cut(box(0,LIGHT_Y+10.6,56.7,16.4,4.1,2.4,1.0))
 for s in [-1,1]:
  # Four light-pressure points on the bare C3 back, clear of both pad strips.
  for y in (11.3,21.0):
   a=a.union(post(s*4.75,y,57.0,C3_TOP+PAD_GAP,4.,4.4,.4))
  # Contact lands avoid components and the pad row.
  xc=-.177+s*6.45
  a=a.union(box(xc,LIGHT_Y+.95,55.7,1.15,4.6,1.35,.27))
  for yy in [-4.85,6.5]:
   a=a.union(box(-.177+s*8.1,LIGHT_Y+yy,53.6,1.4,2.45,3.45,.32))
  a=a.union(box(-.177+s*3.8,LIGHT_Y-7.955,53.6,2.55,1.4,3.45,.3))
  a=a.union(box(-.177+s*6.52,LIGHT_Y+12.545,53.6,1.22,1.4,5.65,.3))
 return a
def mouth(gap=0):
 # Constant-width circular stroke ending in round caps.
 r=6.1; hw=1.14+gap; th=math.radians(47); y0=-1.45
 def q(rad,a): return rad*math.sin(a),y0-rad*math.cos(a)
 v=(cq.Workplane('XY').moveTo(*q(r+hw,-th))
  .threePointArc(q(r+hw,0),q(r+hw,th)).lineTo(*q(r-hw,th))
  .threePointArc(q(r-hw,0),q(r-hw,-th)).close().extrude(2.65))
 for t in [-th,th]:
  v=v.union(disk(*q(r,t),0,hw,2.65))
 return v
def face():
 visor=box(0,0,0,66,36.8,3.6,14.6).edges('<Z').fillet(.62).edges('>Z').fillet(1.45)
 visor=visor.cut(box(0,0,-.1,51.6,24.6,1.6,9.3))
 web=box(0,0,.30,51.,24.,1.2,9)
 for g in (0,.24):
  features=[mouth(g)]
  for s in [-1,1]:
   features.append(box(s*12.2,2.0,0,5.9+2*g,14.6+2*g,2.65,2.94+g))
   for u in [17.8,20.9]:
    features.append(box(0,0,0,1.48+2*g,3.5+2*g,2.65,.73+g).rotate(origin,(0,0,1),-22).translate((s*u,-4.2,0)))
  for f in features:
   if g: visor=visor.cut(f.translate((0,0,1.36)))
   else: web=web.union(f.translate((0,0,1.25)))
 return visor,web
def earpad():
 a=disk(0,0,0,18,6.45).edges('<Z').fillet(1.15).edges('>Z').fillet(2.35)
 return a.cut(disk(0,0,5.15,14.3,2.0))
def earcap():
 a=disk(0,0,0,14,3.55).edges('>Z').fillet(1.6)
 for i,h in enumerate([6.4,12.6,18.,12.6,6.4]):
  a=a.cut(box((i-2)*4.15,0,-.5,2.3,h,5,1.14))
 return a
def iris():
 a=disk(0,0,0,9.3,1.25).edges('>Z').fillet(.5)
 return a.cut(cq.Solid.makeCone(6.35,7.8,1.45,Vector(0,0,-.05),Vector(0,0,1)))
def foot():
 return box(0,0,-2.8,29,51.5,6.2,12.5).edges('<Z').chamfer(.5).edges('>Z').fillet(2.3)
def tr(a,x,y,z):return a.translate((x,y,z))
def flip(a):return rx(a,180)
def seated(a):
 b=a.val().BoundingBox()
 return tr(a,-(b.xmax+b.xmin)/2,-(b.ymax+b.ymin)/2,-b.zmin)
assembly=cq.Assembly(name='Lux_Buddy')
parts=[]; registry={}; colors={}
def component(num,name,colour,printform,poses):
 key=f'{num:02}_{name}'
 colors[key[:2]]=PALETTE[colour]
 p=seated(printform)
 assert len(p.solids().vals())==1 and p.val().isValid(),key
 p.val().exportStl(str(dest/'print/stl'/(key+'.stl')),tolerance=.014,angularTolerance=.10,relative=False)
 cq.exporters.export(p,str(dest/'print/step'/(key+'.step')))

 print(key,len(poses),round(p.val().Volume(),1),flush=True)
 for i,a in enumerate(poses):
  idx=key+('_'+str(i+1) if len(poses)>1 else '')
  h=PALETTE[colour][1:]
  rgb=[int(h[j:j+2],16)/255 for j in (0,2,4)]
  assembly.add(a.val(),name=idx,color=cq.Color(*rgb))
  registry[idx]=colour
  parts.append((idx,a.val()))
  if tmp:
   a.val().exportStl(str(tmp/'mesh'/(idx+'.stl')),tolerance=.013,angularTolerance=.085,relative=False)
B=body()
component(1,'Body','shell',B,[B])
C=crown()
component(2,'Crown','shell',flip(C),[C])
G=ring(47.4,1.6,W,D,R,2.4)
component(3,'Trim','mint',G,[G])
V,E=face()
component(4,'Visor','ink',flip(V),[tr(rx(V,90),0,-29,28.05)])
component(5,'Expression','mint',E,[tr(rx(E,90),0,-29,28.05)])
P=earpad(); A=earcap()
component(6,'Earpad','ink',P,[tr(ry(P,90*s),42*s,0,28.0) for s in [-1,1]])
component(7,'Earcap','mint',A,[tr(ry(A,90*s),47.15*s,0,28.0) for s in [-1,1]])
F=foot()
component(8,'Foot','ink',F,[tr(F,s*19,-10.0,0) for s in [-1,1]])
I=iris()
component(9,'Iris','mint',I,[tr(I,0,LIGHT_Y,60.4)])
assembly.export(str(dest/'model.step'))
if tmp:
 (tmp/'registry.json').write_text(json.dumps(registry,indent=2))
 (tmp/'colors.json').write_text(json.dumps(colors,indent=2))
 for name,s in parts: s.exportBrep(str(tmp/(name+'.brep')))
# Full-height coupons. Join the exact trim section to the lower half only.
from plates import run, write_3mf, read_parts, Item
import plates
import tempfile

run(dest,colors,'Lux Buddy')
meshes=read_parts(dest/'print/stl',colors)
for k,m in meshes.items():
 write_3mf(meshes,[Item(k,0.,0.,*m.size)],m.name,dest/'print/3mf'/(m.name+'.3mf'))
with tempfile.TemporaryDirectory() as d:
 path=Path(d)
 section=box(0,0,2.,28.,62.,61.)
 c3=seated(B.union(G).intersect(section))
 bh=seated(flip(C.intersect(section)))
 for name,comp in [('01_Body_C3_and_trim',c3),('02_Crown_BH1750',bh)]:
  assert comp.val().isValid() and len(comp.solids().vals())==1
  comp.val().exportStl(str(path/(name+'.stl')),tolerance=.014,angularTolerance=.10,relative=False)
  if tmp: comp.val().exportStl(str(tmp/(name+'.stl')),tolerance=.014,angularTolerance=.10,relative=False)
 saved=plates.QTY
 plates.QTY={1:1,2:1}
 m=read_parts(path,{'01':'#F1EADF','02':'#F1EADF'})
 arr=[Item(k,x,y,*m[k].size) for k,x,y in [(1,78.,81.),(2,114.,81.)]]
 write_3mf(m,arr,'Lux Buddy - screwless fit check',dest/'print/3mf/layouts/fit-check.3mf')
 plates.QTY=saved
print('Done',flush=True)
