#!/usr/bin/env python3
# 小秘書提供：011g 招牌特效（實心形狀：紅新月翼爪/黃月亮環/桃殼鎖鏈/海藍寶石晶）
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
# salamence: red crescent wing sweeping + teal claw shards
def sal_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 # crescent wing: outer arc minus inner arc (poly ring segment)
 cx,cy=.34+.22*e,.5; R=.34*e; r=.22*e
 outer=[(cx+R*math.cos(t),cy+R*math.sin(t)) for t in [(-2.2+4.4*j/16) for j in range(17)]]
 inner=[(cx+.1*e+r*math.cos(t),cy+r*math.sin(t)) for t in [(2.2-4.4*j/16) for j in range(17)]]
 f.poly(outer+inner,'#c22e3e',a)
 f.claw(.62,.5,.3*e,-.3,'#2a9db8',a,n=3,grow=e)
 for j in range(8):
  rd=random.Random(j+4); ang=-1.2+2.4*j/7
  f.shard(.66+.22*e*math.cos(ang),.5+.3*e*math.sin(ang),.05*e,ang,'#e8f4f8' if j%2 else '#c22e3e',a)
 f.star(.72,.5,.15*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=3)
 f.glow(.6,.5,.3,'#ffb0a0',max(0,1-k/.2))
# umbreon: yellow crescent moon + glowing rings + dark smoke
def umb_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 cx,cy=.5,.46; R=.3*e; r=.24*e
 outer=[(cx+R*math.cos(t),cy+R*math.sin(t)) for t in [(-2.4+4.8*j/18) for j in range(19)]]
 inner=[(cx+.13*e+r*math.cos(t),cy+r*math.sin(t)) for t in [(2.4-4.8*j/18) for j in range(19)]]
 f.poly(outer+inner,'#ffd94d',a)
 for j,(x,y,rr) in enumerate([(.24,.72,.09),(.76,.7,.075),(.5,.82,.06)]):
  f.ring(x,y,rr*e,.028*e,'#ffe98a',a)
 f.smoke(.5,.55,.34*e,'#241a3a',a*.55,seed=5)
 for j in range(10):
  rd=random.Random(j+7)
  f.star(.2+.6*rd.random(),.18+.6*rd.random(),.035*e,'#fff6c8',a,n=4,seed=j)
 f.glow(.5,.46,.3,'#ffe98a',max(0,1-k/.2))
# pecharunt: two pink shell halves + chain links + purple poison goo
def pec_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for sgn in (-1,1):
  cx=.5+sgn*.24*e; cy=.48; R=.2*e
  pts=[(cx+R*math.cos(t),cy+R*math.sin(t)*1.15) for t in [2*math.pi*j/18 for j in range(19)]]
  f.poly(pts,'#2a1430',a)
  pts=[(cx+R*.78*math.cos(t),cy+R*.78*math.sin(t)*1.15) for t in [2*math.pi*j/18 for j in range(19)]]
  f.poly(pts,'#ff9ecb',a)
 # chain links across middle
 for j in range(5):
  x=.3+.1*j*e+.05*(1-e); y=.5+.06*math.sin(j*1.4+k*3)
  f.ring(x,y,.055*e,.02*e,'#ff4fa3',a)
 for j in range(12):
  rd=random.Random(j+13)
  f.goo([(.18+.64*rd.random(),.2+.6*rd.random(),.03*e)],'#8a3ffc' if j%2 else '#ff4fa3',a*.9,shine=False)
 f.star(.5,.48,.14*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=9)
# vaporeon: aquamarine crystal cluster + water drops
def vap_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j,(x,h,ang) in enumerate([(.5,.42,0),(.34,.3,-.5),(.66,.32,.5),(.42,.24,-.25),(.6,.22,.28)]):
  f.shard(x,.78-h*e/2,h*e,ang-1.57,'#37c8d8' if j%2 else '#7fe8f0',a)
  f.shard(x,.78-h*e/2,h*e*.55,ang-1.57,'#e8feff',a*.85)
 for j in range(14):
  rd=random.Random(j+17)
  f.goo([(.16+.68*rd.random(),.16+.55*rd.random(),.032*e)],'#2196ff',a*.9)
 f.ring(.5,.78,.34*e,.03*e,'#bfefff',a,flat=.35)
 f.star(.5,.42,.15*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=11)
 f.glow(.5,.55,.3,'#aef0ff',max(0,1-k/.2))
if __name__=='__main__':
 save('salamence-rush',[('hit',sal_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'狂龍衝擊',['暴飛龍ex|狂龍衝擊'],['#c22e3e','#ffe0d0','#2a0a12'],'rush',16,460)
 save('umbreon-moon',[('hit',umb_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'月亮幻想',['月亮伊布ex|月亮幻想'],['#ffd94d','#fff6c8','#241a3a'],'shot',12,420)
 save('pecharunt-burst',[('hit',pec_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'煩煩爆炸',['桃歹郎ex|煩煩爆炸'],['#ff4fa3','#ffd0e8','#2a1430'],'shot',14,440)
 save('vaporeon-aquamarine',[('hit',vap_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'海藍寶石',['水伊布ex|海藍寶石'],['#37c8d8','#e8feff','#0b3d5c'],'shot',15,460)
 for key,move in [('share-claw-dark','月亮伊布ex|月光利爪'),('share-water','水伊布ex|重磅驟雨')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
