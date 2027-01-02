#!/usr/bin/env python3
# 小秘書提供：011m 招牌特效（實心：黑爪粉火焰紋毒滴／岩殼熔岩裂地）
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
 json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'rev',m['rev'])
def sal_hit(f,k,i): # solid dark clawed hand + pink flame marking + poison drops
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.goo([(.34,.5,.13*e)],'#3a3a42',a,shine=False)  # dark hand palm
 for j in range(4):  # long black claw fingers to the right
  y=.34+.11*j; f.poly([(.42,y-.028),(.8,y+(j-1.5)*.045),(.44,y+.035)],'#26262e',a)
 f.flame(.34,.48,.08*e,.2*e,'#ff4f8f','#ffd0e2',a,phase=k*8)  # pink flame marking
 for j in range(6):  # purple poison drops
  rd=random.Random(j+181); f.goo([(.55+.35*rd.random()*e,.25+.5*rd.random(),.035*e)],'#9b4dff',a)
 f.claw(.72,.5,.22*e,0,'#ff8fb8',a,n=3)
 f.star(.85,.5,.11*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=51)
def mag_hit(f,k,i): # solid gray rocky shell dome + orange magma cracks + ground fissure flames
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(5):  # shell stone plates arc
  ang=math.pi*(.08+.21*j); f.rock(.5+.26*e*math.cos(ang),.66-.26*e*math.sin(ang),.15*e,.16*e,'#6b7a8f' if j%2 else '#55657c',a,seed=j+3)
 for j in range(4):  # magma cracks between plates
  ang=math.pi*(.18+.21*j); f.shard(.5+.26*e*math.cos(ang),.66-.26*e*math.sin(ang),.07*e,ang,'#ff7a1e',a)
 f.goo([(.3,.8,.11*e),(.5,.82,.13*e),(.7,.8,.11*e)],'#e83a1e',a,shine=False)  # magma pool base
 for j in range(3): f.flame(.32+.18*j,.74,.08*e,.24*e,'#ff5a1e','#fff3b0',a,phase=j*2+k*8)
 for j in range(8):
  rd=random.Random(j+191); f.shard(.2+.6*rd.random(),.55+.35*rd.random(),.04*e,rd.random()*3,'#8a97ab',a)
 f.star(.5,.45,.12*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=52)
if __name__=='__main__':
 save('salazzle-claw',[('hit',sal_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],'剋命銳爪',['焰后蜥ex|剋命銳爪'],['#ff4f8f','#ffd0e2','#1e1428'],'rush',13,440)
 save('magcargo-earthburn',[('hit',mag_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],'大地灼燒',['熔岩蝸牛ex|大地灼燒'],['#ff5a1e','#fff3b0','#2e1408'],'still',15,460)
 for key,move in [('share-fire','熔岩蝸牛ex|熾熱熔岩')]:
  mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
  if move not in m['moves']: m['moves'].append(move)
  json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves+',move)
