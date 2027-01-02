#!/usr/bin/env python3
# 小秘書提供：011i 招牌特效（實心形狀：泥陷阱顎/潮旋漩渦/粗閃電/鬃毛頭擊）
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
# whiscash: solid brown mud trap - mud mound pool + closing mud jaws with spikes
def whi_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.goo([(.5,.78,.3*e),(.3,.82,.18*e),(.7,.82,.18*e),(.5,.68,.2*e)],'#7a4a22',a)
 f.jaws(min(1,k*2.2),.5,.52,.27*e,'#a9743a',a,n=5)
 for j in range(12):
  rd=random.Random(j+51); ang=math.pi*(.15+.7*rd.random())
  f.goo([(.5+.36*e*math.cos(ang),.78-.34*e*math.sin(ang)*rd.random(),.035*e)],'#8a5a2a',a*.9)
 f.star(.5,.48,.12*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=11)
# lugia: spiral whirlpool - rotating arc bands + foam, opponent visible in middle
def lug_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(3):
  for seg in range(14):
   t=seg/14; ang=k*7+j*2.1+t*3.6; r=(.13+.24*t)*e
   x,y=.5+r*math.cos(ang),.5+r*.82*math.sin(ang)
   f.leaf(x,y,.085*e*(0.6+t),ang+1.57,'#2fa8e0' if j%2 else '#1466b8',a)
 for j in range(16):
  rd=random.Random(j+61); ang=k*8+j*2.4; r=.36*e
  f.goo([(.5+r*math.cos(ang),.5+r*.8*math.sin(ang),.028*e)],'#e8feff',a)
 f.ring(.5,.88,.32*e,.028*e,'#bfefff',a,flat=.3)
 f.star(.5,.5,.1*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=12)
# rotom: thick solid yellow thunderbolt + blue sparks
def rot_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 cx,cy=.5,.48; s=e
 bolt=[(cx+.1*s,cy-.42*s),(cx-.16*s,cy+.02*s),(cx-.02*s,cy+.02*s),(cx-.12*s,cy+.42*s),(cx+.2*s,cy-.06*s),(cx+.05*s,cy-.06*s)]
 f.poly([(x+.03*s,y) for x,y in bolt],'#c78a00',a)
 f.poly(bolt,'#ffd94d',a)
 f.poly([(cx+.05*s,cy-.34*s),(cx-.07*s,cy-.02*s),(cx+.01*s,cy-.02*s),(cx-.04*s,cy+.3*s),(cx+.12*s,cy-.08*s),(cx+.02*s,cy-.08*s)],'#fff6b0',a)
 for j in range(4):
  f.bolt(cx,cy,cx+.38*e*math.cos(j*1.7+k*3),cy+.38*e*math.sin(j*1.7+k*3),i*4+j,.012,'#39c2ff',a*.8)
 for j in range(12):
  rd=random.Random(j+71); ang=2*math.pi*j/12
  f.shard(cx+.36*e*math.cos(ang),cy+.36*e*math.sin(ang),.04*e,ang,'#ffe95a',a)
# mabosstiff: dark head wedge with grey mane fringe + impact star + teeth
def mab_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 # mane: grey wavy fringe arc on left/top
 for j in range(7):
  ang=math.pi*(.65+.09*j)
  f.leaf(.4+.17*e*math.cos(ang),.46+.17*e*math.sin(ang),.1*e,ang+2.6,'#c9ccd4',a)
 # dark head wedge pointing right
 f.poly([(.36,.36),(.66,.44),(.72,.52),(.62,.62),(.4,.64),(.32,.5)],'#2e2e33',a)
 f.poly([(.4,.41),(.62,.47),(.65,.52),(.57,.58),(.43,.59),(.37,.5)],'#45454d',a)
 f.jaws(min(1,k*2.2),.64,.6,.09*e,'#f4f1ea',a,n=4)
 f.star(.74,.5,.13*e,'#ffd94d',a*max(0,1-k/.6),n=9,seed=13)
 for j in range(8):
  rd=random.Random(j+81)
  f.shard(.2+.6*rd.random(),.2+.6*rd.random(),.035*e,rd.random()*3,'#8a8f9a',a)
if __name__=='__main__':
 save('whiscash-trap',[('hit',whi_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],'濕漉漉陷阱',['泥巴魚ex|濕漉漉陷阱'],['#a9743a','#ffe0b0','#3a2410'],'shot',13,440)
 save('lugia-whirlpool',[('hit',lug_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'破壞潮旋',['洛奇亞ex|破壞潮旋'],['#2fa8e0','#e8feff','#0b2a5c'],'shot',14,460)
 save('rotom-thunderbolt',[('hit',rot_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'十萬伏特',['洛托姆ex|十萬伏特'],['#ffd94d','#fff6b0','#5a3a00'],'shot',14,440)
 save('mabosstiff-headbutt',[('hit',mab_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],'大佬頭擊',['派帕的獒教父ex|大佬頭擊'],['#45454d','#c9ccd4','#101014'],'rush',15,460)
 # share: 幹勁衝撞 -> share-impact (generic impact, append only, no rev change)
 mp=os.path.join(ROOT,'share-impact','meta.json'); m=json.load(open(mp))
 if '派帕的獒教父ex|幹勁衝撞' not in m['moves']: m['moves'].append('派帕的獒教父ex|幹勁衝撞')
 json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print('share-impact moves',m['moves'])
