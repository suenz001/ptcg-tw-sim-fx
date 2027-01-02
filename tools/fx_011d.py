#!/usr/bin/env python3
# 小秘書提供：011d 招牌特效（實心形狀：瑜伽踢腳/圓頂頭錘/棘球/翼刃）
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
# medicham: giant spotted pant leg + foot kicking right
def med_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.18+.34*e
 # baggy pant leg (magenta blob) + yellow spots
 f.goo([(x,.5,.17*e)],'#d81b74',a)
 for dx,dy,r in ((-.06,-.06,.045),(.05,.02,.055),(-.02,.08,.04)):
  f.goo([(x+dx*e,.5+dy*e,r*e)],'#ffd94d',a,shine=False)
 # thin leg + foot to the right
 f.poly([(x+.1*e,.46),(x+.34*e,.44),(x+.42*e,.5),(x+.34*e,.56),(x+.1*e,.55)],'#e83e8c',a)
 f.star(.78,.5,.2*e,'#fff3b0',a*max(0,1-k/.55),n=9,seed=3)
 for j in range(10):
  rd=random.Random(j); f.shard(.55+.35*rd.random(),.25+.5*rd.random(),.03,rd.random()*6.28,'#ffb3d1',a)
 f.glow(.6,.5,.3,'#ffd6ea',max(0,1-k/.2))
# rampardos: blue dome skull with white spikes + rock shards
def ram_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.3+.22*e
 dome=[(x+math.cos(t)*.24*e,.52+math.sin(t)*.24*e) for t in [math.pi*j/14 for j in range(15)]]
 f.poly(dome+[(x+.24*e,.62),(x-.24*e,.62)],'#3a6fd8',a)
 f.poly([(x+.05*e,.34),(x+.24*e,.52),(x+.05*e,.6)],'#7fb2ff',a*.8)
 for j in range(7):
  t=math.pi*(j+1)/8
  f.shard(x+math.cos(t)*.27*e,.52-math.sin(t)*.27*e,.055*e,t-1.57,'#ffffff',a)
 for j in range(12):
  rd=random.Random(j+4); f.rock(.2+.6*rd.random(),.68+.2*rd.random(),.09,.12,'#8a7a68',a,seed=j)
 f.star(.72,.48,.17*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=5)
 f.glow(.55,.5,.3,'#cfe2ff',max(0,1-k/.2))
# togedemaru: grey spiky ball + yellow sparks
def tog_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.32+.2*e; rot=k*9
 f.goo([(x,.5,.19*e)],'#9aa0a8',a)
 for j in range(14):
  t=rot+j*6.283/14
  f.shard(x+math.cos(t)*.24*e,.5+math.sin(t)*.24*e,.09*e,t,'#c9ced6',a)
 f.goo([(x+.1*e,.44,.07*e)],'#ffffff',a,shine=False)
 f.goo([(x+.14*e,.52,.045*e)],'#ffd94d',a,shine=False)
 for j in range(8):
  rd=random.Random(j+9); f.bolt(.55+.3*rd.random(),.25+.5*rd.random(),.62+.3*rd.random(),.3+.5*rd.random(),j,.014,'#ffd94d',a)
 f.glow(.55,.5,.28,'#fff0b0',max(0,1-k/.2))
# latias: red wing blade crescent
def lat_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 pts=[]
 for j in range(21):
  t=-1.25+2.5*j/20
  pts.append((.42+math.cos(t)*.36*e,.5+math.sin(t)*.38*e))
 for j in range(20,-1,-1):
  t=-1.25+2.5*j/20
  pts.append((.3+math.cos(t)*.3*e,.5+math.sin(t)*.34*e))
 f.poly(pts,'#e02030',a)
 pts2=[(x-.035,y) for x,y in pts[:21]]+[(x-.06,y) for x,y in pts[21:]]
 f.poly(pts2,'#ffffff',a*.85)
 for j in range(12):
  rd=random.Random(j+2); f.leaf(.3+.5*rd.random(),.2+.6*rd.random(),.05,rd.random()*6.28,'#ffb3ba',a)
 f.star(.72,.5,.15*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=7)
 f.glow(.55,.5,.3,'#ffd6da',max(0,1-k/.2))
if __name__=='__main__':
 save('medicham-yoga',[('hit',med_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'瑜伽踢',['恰雷姆ex|瑜伽踢'],['#d81b74','#ffd6ea','#4a0a2a'],'rush',14,420)
 save('rampardos-hammer',[('hit',ram_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'亂暴錘',['戰槌龍ex|亂暴錘'],['#3a6fd8','#cfe2ff','#12264a'],'rush',16,440)
 save('togedemaru-spike',[('hit',tog_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'尖尖回轉',['托戈德瑪爾ex|尖尖回轉'],['#9aa0a8','#ffd94d','#2a2d34'],'rush',13,400)
 save('latias-blade',[('hit',lat_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'無限之刃',['拉帝亞斯ex|無限之刃'],['#e02030','#ffd6da','#4a0a12'],'rush',15,440)
 for key,move in [('share-fighting','恰雷姆ex|氣功指壓'),('share-metal','托戈德瑪爾ex|麻痺針'),('share-metal','托戈德瑪爾ex|全力尖刺')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
