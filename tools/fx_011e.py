#!/usr/bin/env python3
# 小秘書提供：011e 招牌特效（實心形狀：海紋石晶雨/岩石封鎖岩籠/渦輪電爆發/鋯石晶道）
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
# lapras: aquamarine crystal shards raining diagonally + water droplets
def lap_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(16):
  rd=random.Random(j+20)
  x=.12+.72*rd.random()+.1*k; y=.08+.62*((rd.random()+k*1.4)%1)
  f.shard(x,y,.085*e,2.25,'#37d8c8' if j%3 else '#b8fff4',a)
 for j in range(12):
  rd=random.Random(j+40)
  f.goo([(.15+.7*rd.random(),.72+.18*rd.random(),.035*e)],'#3aa0ff',a,shine=False)
 f.star(.55,.45,.16*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=4)
 f.glow(.5,.45,.3,'#b8fff4',max(0,1-k/.2))
# orthworm: rock pillars cage closing from both sides + boulders on top
def ort_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j,x in enumerate((.16,.3,.7,.84)):
  h=.62*e*(1-.08*j%3)
  f.rock(x,.95-h/2,.13,h,'#8a7a68' if j%2 else '#6e5f4f',a,seed=j+3)
 for j in range(6):
  rd=random.Random(j+7)
  f.rock(.25+.5*rd.random(),.2+.18*rd.random()+(1-e)*.1,.11,.13,'#9a8874',a,seed=j+11)
 f.star(.5,.55,.15*e,'#fff3d0',a*max(0,1-k/.5),n=8,seed=6)
 for j in range(10):
  rd=random.Random(j+15); f.shard(.2+.6*rd.random(),.3+.5*rd.random(),.03,rd.random()*6.28,'#c9b896',a)
# zekrom: black turbine cone with stripes + blue lightning bursting right
def zek_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.34+.1*e
 cone=[(x-.26*e,.5),(x+.02*e,.28),(x+.16*e,.36),(x+.16*e,.64),(x+.02*e,.72)]
 f.poly(cone,'#1c2126',a)
 for t in (.35,.55,.75):
  f.poly([(x-.26*e+.42*e*t,.5-.22*e*(1-t)),(x-.2*e+.42*e*t,.5-.2*e*(1-t)),(x-.2*e+.42*e*t,.5+.2*e*(1-t)),(x-.26*e+.42*e*t,.5+.22*e*(1-t))],'#3d4a52',a)
 for j in range(9):
  rd=random.Random(j+30); ang=-1.1+2.2*j/8
  f.bolt(x+.16*e,.5,x+.16*e+.34*e*math.cos(ang),.5+.34*e*math.sin(ang),j,.016,'#57c8ff',a)
 f.star(.72,.5,.18*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=8)
 f.glow(.6,.5,.3,'#bfe9ff',max(0,1-k/.2))
# cyclizar: zircon crystal road - row of pale crystals rising along the ground to the right
def cyc_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(7):
  x=.1+.13*j; h=(.22+.3*math.sin(j/6*math.pi))*e
  f.shard(x,.88-h/2,h*.55,-1.57,'#e8e4d8' if j%2 else '#cfe8d8',a)
  f.shard(x+.05,.9-h*.3,h*.32,-1.2,'#ffffff',a*.9)
 for j in range(10):
  rd=random.Random(j+50); f.leaf(.15+.7*rd.random(),.25+.4*rd.random(),.04,rd.random()*6.28,'#a8d8a8',a)
 f.star(.68,.42,.15*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=9)
 f.glow(.55,.55,.28,'#eaffea',max(0,1-k/.2))
if __name__=='__main__':
 save('lapras-aquamarine',[('hit',lap_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'海紋石之雨',['拉普拉斯ex|海紋石之雨'],['#37d8c8','#b8fff4','#0a4a4a'],'still',12,420)
 save('orthworm-rocklock',[('hit',ort_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'岩石封鎖',['拖拖蚓ex|岩石封鎖'],['#8a7a68','#fff3d0','#3a2f22'],'rush',15,440)
 save('zekrom-burst',[('hit',zek_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'電爆發',['捷克羅姆ex|電爆發'],['#57c8ff','#ffffff','#0a1a33'],'rush',16,440)
 save('cyclizar-zircon',[('hit',cyc_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})],'鋯石之路',['摩托蜥ex|鋯石之路'],['#cfe8d8','#ffffff','#2a4a33'],'rush',13,420)
 for key,move in [('share-water','拉普拉斯ex|力量飛濺'),('share-water','拉普拉斯ex|衝浪'),('share-impact','摩托蜥ex|突圍')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
