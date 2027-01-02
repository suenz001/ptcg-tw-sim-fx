#!/usr/bin/env python3
# 小秘書提供：011h 招牌特效（實心形狀：血紅滿月盤/橄欖石晶+音波環/火焰旋風/水浪吼嘯）
import json,math,os,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame,ease,sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.28))
def save(key,layers,name=None,moves=None,colors=None,mode='shot',shake=12,stop=400):
 d=os.path.join(ROOT,key); os.makedirs(d,exist_ok=True)
 mp=os.path.join(d,'meta.json')
 m=json.load(open(mp)) if os.path.exists(mp) else {"name":name,"rev":0,"moves":moves,"style":{},"layers":[]}
 m['rev']+=1
 if name: m['name']=name
 if moves: m['moves']=moves
 m.setdefault('style',{}).update({"colors":colors,"mode":mode,"stop":stop,"shake":shake,"builtin":False})
 m['layers']=[]
 for nm,fn,n,cols,px,o in layers:
  sheet(fn,f'{d}/{nm}.webp',n,cols,px)
  m['layers'].append({'file':f'{nm}.webp','cell':[px,px],'frames':n,'cols':cols,'fps':20,'blend':'normal',**o})
 json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2)
 print(key,'rev',m['rev'])
# ursaluna: solid blood-red full moon disc with craters + grey claw
def urs_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 cx,cy,R=.46,.42,.3*e
 f.poly([(cx+R*math.cos(t),cy+R*math.sin(t)) for t in [2*math.pi*j/24 for j in range(25)]],'#8f1220',a)
 f.poly([(cx+R*.86*math.cos(t),cy+R*.86*math.sin(t)) for t in [2*math.pi*j/24 for j in range(25)]],'#e0334a',a)
 for dx,dy,r in [(-.1,-.06,.055),(.09,.03,.07),(-.02,.12,.045),(.13,-.11,.04)]:
  f.poly([(cx+dx*e+r*e*math.cos(t),cy+dy*e+r*e*math.sin(t)) for t in [2*math.pi*j/14 for j in range(15)]],'#a81c30',a)
 f.claw(.62,.68,.26*e,-.5,'#9aa0a8',a,n=3,grow=e)
 for j in range(10):
  rd=random.Random(j+3); ang=2*math.pi*j/10
  f.shard(cx+.38*e*math.cos(ang),cy+.38*e*math.sin(ang),.045*e,ang,'#ff8a9a',a)
 f.glow(cx,cy,.34,'#ff5a6a',max(0,1-k/.2))
# flygon: peridot green gem cluster + expanding sound rings
def fly_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j,(x,y,s,ang) in enumerate([(.5,.5,.2,0),(.34,.36,.13,-.7),(.66,.36,.13,.7),(.36,.66,.12,.5),(.64,.66,.12,-.5)]):
  f.shard(x,y,s*e,ang-1.57,'#7ac74f' if j%2 else '#b5e048',a)
  f.shard(x,y,s*.55*e,ang-1.57,'#eaffd0',a*.9)
 for j in range(3):
  f.ring(.5,.5,(.18+.13*j)*e,.028*e,'#d8f7a0',a*(1-j*.25))
 for j in range(12):
  rd=random.Random(j+21)
  f.shard(.16+.68*rd.random(),.16+.68*rd.random(),.035*e,rd.random()*3,'#7ac74f',a)
 f.star(.5,.5,.13*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=4)
# volcanion: spiral flame tornado tongues + steam drops
def vol_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(7):
  t=j/6; ang=k*7+t*5.2; x=.5+.3*e*(1-t*.55)*math.cos(ang); y=.82-.62*e*t
  f.flame(x,y,.2*e*(1-t*.4),.34*e*(1-t*.35),'#ff5a2f' if j%2 else '#ff8a2f',core='#ffd94d',a=a,phase=k*9+j)
 for j in range(12):
  rd=random.Random(j+31); ang=k*6+j
  f.goo([(.5+.34*e*math.cos(ang),.3+.5*rd.random(),.03*e)],'#cfe8f2',a*.85)
 f.ring(.5,.84,.32*e,.03*e,'#ffb03d',a,flat=.32)
 f.glow(.5,.55,.3,'#ff9a4d',max(0,1-k/.2))
# walking wake: solid curling water wave crest + roar rings + drops
def wak_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 # wave body: crest curling right, base wide
 pts=[(.14,.84),(.2,.5),(.34,.3),(.55,.2),(.76,.24),(.86,.4),(.78,.42),(.66,.34),(.55,.4),(.6,.55),(.74,.6),(.8,.84)]
 f.poly([(x,y) for x,y in pts],'#1466b8',a)
 pts2=[(.2,.84),(.26,.54),(.4,.36),(.56,.28),(.72,.3),(.8,.4),(.7,.4),(.58,.36),(.5,.46),(.56,.6),(.68,.66),(.72,.84)]
 f.poly(pts2,'#2fa8e0',a)
 for j in range(6):
  f.goo([(.3+.09*j*e,.24-.03*math.sin(j*1.7+k*5),.04*e)],'#e8feff',a)
 for j in range(3):
  f.ring(.62,.48,(.14+.11*j)*e,.026*e,'#bfefff',a*(1-j*.3))
 for j in range(14):
  rd=random.Random(j+41)
  f.goo([(.14+.72*rd.random(),.16+.6*rd.random(),.03*e)],'#2fa8e0',a*.9)
 f.star(.62,.48,.13*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=6)
if __name__=='__main__':
 save('ursaluna-bloodmoon',[('hit',urs_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'血月',['月月熊 赫月 ex|血月','月月熊 赫月ex|血月'],['#e0334a','#ffd0d8','#3a0a12'],'shot',15,460)
 save('flygon-peridot',[('hit',fly_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'橄欖石音波',['沙漠蜻蜓ex|橄欖石音波'],['#7ac74f','#eaffd0','#1e3d0e'],'shot',13,440)
 save('volcanion-cyclone',[('hit',vol_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'高溫旋風',['波爾凱尼恩ex|高溫旋風'],['#ff5a2f','#ffd94d','#5a1400'],'shot',15,460)
 save('walking-wake-roar',[('hit',wak_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'宣洩吼嘯',['波盪水ex|宣洩吼嘯'],['#2fa8e0','#e8feff','#0b2a5c'],'shot',15,460)
