#!/usr/bin/env python3
# 小秘書提供：012續 特效改剩2（禁身體部位：浪多層弧線＋浪頭白泡沫＋大量goo水花亂數噴開）
import json,math,os,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxlib import ease,sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.28))
def save(key,layers):
 d=os.path.join(ROOT,key); mp=os.path.join(d,'meta.json'); m=json.load(open(mp)); m['rev']+=1; m['layers']=[]
 for nm,fn,n,cols,px,o in layers:
  sheet(fn,f'{d}/{nm}.webp',n,cols,px)
  m['layers'].append({'file':f'{nm}.webp','cell':[px,px],'frames':n,'cols':cols,'fps':20,'blend':'normal',**o})
 json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'rev',m['rev'])
def wave_arc(f,cx,base,r,h,color,a,dirn=1,thick=.055):
 # layered curling wave crest: arc band from base up and curling inward, irregular edge
 pts_out=[];pts_in=[]
 for j in range(15):
  t=j/14; ang=math.pi*(1-t*.85)  # from left horizontal up over to right-down curl
  wob=1+.06*math.sin(t*17+cx*9)
  x=cx+dirn*math.cos(ang)*r*wob; y=base-math.sin(ang)*h*wob
  pts_out.append((x,y))
  x2=cx+dirn*math.cos(ang)*(r-thick)*wob; y2=base-math.sin(ang)*(h-thick)*wob
  pts_in.append((x2,y2))
 f.poly(pts_out+pts_in[::-1],color,a)
 return pts_out
def foam(f,pts,a,seed,n=16,spread=.035):
 rd=random.Random(seed); blobs=[]
 for j in range(n):
  x,y=pts[rd.randrange(3,len(pts))]
  blobs.append((x+(rd.random()-.5)*spread*2,y+(rd.random()-.5)*spread, .012+rd.random()*.02))
 f.goo(blobs,'#ffffff',a)
def splash(f,k,a,seed,n=26,cx=.5,base=.92,power=1):
 rd=random.Random(seed); blobs=[]
 for j in range(n):
  ang=rd.uniform(-2.6,-.5); sp=rd.uniform(.15,.48)*power
  x=cx+math.cos(ang)*sp*ease(k); y=base+math.sin(ang)*sp*ease(k)+.35*k*k
  blobs.append((x,y,.012+rd.random()*.032))
 f.goo(blobs,'#bfe9ff',a)
 blobs2=[(x,y+.02,s*.7) for x,y,s in blobs[::2]]
 f.goo(blobs2,'#ffffff',a)
# wailord-slam: two huge layered waves crashing from both sides + foam + splash (ground)
def wai_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.18)
 for layer,(r,h,c) in enumerate([(.46,.62,'#0b4f9e'),(.40,.54,'#2f8fe8'),(.33,.45,'#6fc4ff')]):
  p1=wave_arc(f,.5,.96,r*e,h*e,c,a,dirn=1,thick=.05)
  p2=wave_arc(f,.5,.96,r*e,h*e,c,a,dirn=-1,thick=.05)
  if layer==2:
   foam(f,p1,a,seed=3+i,n=10); foam(f,p2,a,seed=9+i,n=10)
 splash(f,k,a,seed=21,n=48,power=1.05)
 f.ring(.5,.93,.44*e,.03*e,'#d6f0ff',a*.9,flat=.2)
 f.star(.5,.62,.13*e,'#ffffff',a,n=8,seed=4)
 f.particles(k,30,['#6fc4ff','#ffffff','#2f8fe8'],y=.7,spread=.46,size=.035,gravity=.12,seed=5)
# walking-wake-roar: one big curling wave rolling right + foam crest + splash + roar rings
def wak_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for layer,(r,h,c) in enumerate([(.44,.66,'#0b3f8e'),(.38,.57,'#2fa8e0'),(.31,.47,'#7fd4ff')]):
  p=wave_arc(f,.42,.96,r*e,h*e,c,a,dirn=1,thick=.055)
  if layer==2: foam(f,p,a,seed=7+i,n=12)
 # second smaller wave behind
 p2=wave_arc(f,.30,.96,.30*e,.40*e,'#1e7fc8',a*.85,dirn=1,thick=.045)
 foam(f,p2,a*.9,seed=13+i,n=12)
 splash(f,k,a,seed=31,n=50,cx=.55,power=1.1)
 for j in range(3):
  f.ring(.68,.34,.07*e+j*.055*e,.014,'#e8feff',a*(.8-j*.22))
 f.particles(k,32,['#7fd4ff','#ffffff','#2fa8e0'],y=.65,spread=.46,size=.035,gravity=.12,seed=8)
if __name__=='__main__':
 save('wailord-slam',[('hit',wai_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})])
 save('walking-wake-roar',[('hit',wak_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})])
