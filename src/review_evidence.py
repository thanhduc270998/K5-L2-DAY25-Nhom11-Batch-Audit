"""Local-only visual evidence; renders VF imagery, never publish its outputs."""
import argparse, csv, io, json, math, sys, zipfile
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from batch_checks import read_lot, LotContext, base
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'local/visual'; OUT.mkdir(exist_ok=True)
EDGES=[(i,j) for i in range(8) for j in range(i+1,8) if (i^j) in (1,2,4)]
def corners(b):
 p=np.array([[a*b['l']/2,c*b['w']/2,d*b['h']/2] for a in (-1,1) for c in (-1,1) for d in (-1,1)])
 co,si=np.cos(b['yaw']),np.sin(b['yaw']); p[:,:2]=p[:,:2]@np.array([[co,si],[-si,co]])
 return p+np.array([b['x'],b['y'],b['z']])
def project(p,cal):
 t=np.linalg.inv(np.array(cal['cam_to_velo'])); p=np.c_[p,np.ones(len(p))]@t.T
 z=p[:,2]; x=p[:,0]/z; y=p[:,1]/z
 k1,k2,p1,p2,k3=cal['distortion']; r=x*x+y*y; radial=1+k1*r+k2*r*r+k3*r*r*r
 xx=x*radial+2*p1*x*y+p2*(r+2*x*x); yy=y*radial+p1*(r+2*y*y)+2*p2*x*y
 uv=np.c_[xx,yy,np.ones(len(x))]@np.array(cal['cam_intrinsic']).T
 return uv[:,:2],z

def render(lot, ids, stage='before', fixed=None):
 p=ROOT/'data'/lot; path=Path(fixed) if fixed else p/'prelabel.json'; boxes=read_lot(path); ctx=LotContext(p,boxes)
 cal=json.loads((p/'calib.json').read_text()); byid={(b['frame'],b['box_id']):b for b in boxes}
 fig,axes=plt.subplots(len(ids),4,figsize=(20,4.4*len(ids)),squeeze=False)
 with zipfile.ZipFile(p/'cvat.zip') as z:
  for row,(frame,bid) in enumerate(ids):
   b=byid[frame,bid]; pts=ctx.points(frame); dx=pts[:,0]-b['x'];dy=pts[:,1]-b['y'];c=math.cos(b['yaw']);s=math.sin(b['yaw']);u=c*dx+s*dy;v=-s*dx+c*dy
   mask=(abs(u)<b['l']/2+1.5)&(abs(v)<b['w']/2+1.2)&(abs(pts[:,2]-b['z'])<b['h']/2+1.5)
   uu,vv,zz=u[mask],v[mask],pts[mask,2]; ground=ctx.ground_z(b)
   ax=axes[row,0]; ax.scatter(uu,vv,c=zz,s=4,vmin=-2.2,vmax=.4,cmap='viridis');ax.add_patch(Rectangle((-b['l']/2,-b['w']/2),b['l'],b['w'],fill=False,color='red',lw=2));ax.arrow(0,0,b['l']/2,0,color='red',width=.025);ax.set_aspect('equal');ax.set_xlim(-b['l']/2-1.5,b['l']/2+1.5);ax.set_ylim(-b['w']/2-1.2,b['w']/2+1.2);ax.set_title(f'{lot} {frame} {bid} {b["label"]}\nBEV local u (forward), v; n_inside={len(ctx.points_in(b))}')
   ax=axes[row,1];ax.scatter(uu,zz,s=4,c='black');ax.add_patch(Rectangle((-b['l']/2,base(b)),b['l'],b['h'],fill=False,color='red',lw=2));ax.set_xlim(-b['l']/2-1.5,b['l']/2+1.5);ax.set_ylim(b['z']-b['h']/2-1.3,b['z']+b['h']/2+1);ax.set_title(f'Side u,z; dims={b["l"]:.2f},{b["w"]:.2f},{b["h"]:.2f}\nbase={base(b):.3f}; ground={ground if ground is None else round(ground,3)}')
   if ground is not None: ax.axhline(ground,color='green',ls='--')
   views=[]
   for camera,cc in cal[frame[:3]]['calib'].items():
    cp=np.linalg.inv(np.array(cc['cam_to_velo']))@np.array([b['x'],b['y'],b['z'],1.])
    if cp[2]<=0 or abs(cp[0]/cp[2])>1.3 or abs(cp[1]/cp[2])>.8:continue
    uv,depth=project(corners(b),cc); center,cd=project(np.array([[b['x'],b['y'],b['z']]]),cc)
    if min(depth)>.5 and 0<center[0,0]<1920 and 0<center[0,1]<1020:
     area=np.ptp(uv[:,0])*np.ptp(uv[:,1]);views.append((area,camera,cc,uv))
   for j in range(2):
    ax=axes[row,j+2]
    if j>=len(views):ax.text(.1,.5,'No second visible camera');ax.axis('off');continue
    area,camera,cc,uv=sorted(views,key=lambda t:-t[0])[j]
    im=Image.open(io.BytesIO(z.read(f'related_images/{frame}_pcd/{camera}.jpg')))
    ax.imshow(im)
    for a,bb in EDGES: ax.plot(uv[[a,bb],0],uv[[a,bb],1],color='red',lw=1)
    arrow,_=project(np.array([[b['x'],b['y'],b['z']],[b['x']+math.cos(b['yaw'])*b['l']/2,b['y']+math.sin(b['yaw'])*b['l']/2,b['z']]]),cc)
    ax.annotate('',xy=arrow[1],xytext=arrow[0],arrowprops=dict(arrowstyle='->',color='cyan',lw=2))
    xmin,ymin=uv.min(axis=0); xmax,ymax=uv.max(axis=0);pad=max(xmax-xmin,ymax-ymin)*.65+40
    ax.set_xlim(max(0,xmin-pad),min(1920,xmax+pad));ax.set_ylim(min(1020,ymax+pad),max(0,ymin-pad));ax.set_title(f'{camera}; red cuboid, cyan heading');ax.axis('off')
 fig.suptitle(f'AI-assisted review / {stage} / not Coach ground truth',fontsize=16);fig.tight_layout(rect=(0,0,1,.97));dest=OUT/f'{lot}_{stage}.jpg';fig.savefig(dest,dpi=100);plt.close(fig);return str(dest)

def select():
 result={};classes=['Cyclist','Car','Cyclist','Car','Pedestrian','Car']
 for n,cls in enumerate(classes,1):
  lot=f'lo{n}';p=ROOT/'data'/lot; boxes=read_lot(p/'prelabel.json');ctx=LotContext(p,boxes);candidates=[]
  for b in boxes:
   if b['label']!=cls or math.hypot(b['x'],b['y'])>35:continue
   if n==3:
    cars=[o for o in ctx.neighbors(b,8) if o['label']=='Car']
    if not cars:continue
    car=min(cars,key=lambda o:math.hypot(o['x']-b['x'],o['y']-b['y']))
    if abs((car['yaw']-b['yaw']+math.pi)%math.tau-math.pi)<math.radians(135):continue
   candidates.append((len(ctx.points_in(b)),b))
  ranked=sorted(candidates,key=lambda pair:-pair[0]);chosen=[];frames=set()
  for _,b in ranked:
   if b['frame'] in frames:continue
   chosen.append([b['frame'],b['box_id']]);frames.add(b['frame'])
   if len(chosen)==3:break
  if len(chosen)<3:
   for _,b in ranked:
    if [b['frame'],b['box_id']] not in chosen: chosen.append([b['frame'],b['box_id']])
    if len(chosen)==3:break
  result[lot]=chosen
 (OUT/'selection.json').write_text(json.dumps(result,indent=2))
 return result
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--lot');parser.add_argument('--stage',default='before');parser.add_argument('--fixed');args=parser.parse_args()
 selected=json.loads((OUT/'selection.json').read_text()) if (OUT/'selection.json').exists() else select()
 for lot,ids in selected.items():
  if args.lot and args.lot!=lot:continue
  print(render(lot,ids,args.stage,args.fixed),flush=True)
