#!/usr/bin/env python3
# 小秘書提供：011l 招牌特效（實心：火焰翼/惡棍拳/貓爪紅寶石/鉤爪尾羽）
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
def mol_hit(f,k,i): # solid flame wings + long beak + dark smoke wisps
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for s in (-1,1):
  for j in range(3): f.leaf(.36-.03*j,.5+s*(.08+.09*j),.26*e,3.14+s*.5,'#ff5a2f' if j%2 else '#ffb400',a)
  for j in range(2): f.flame(.3,.5+s*.22,.12*e,.22*e,'#ff7a2f','#fff3b0',a,phase=j*2+s+k*8)
 f.poly([(.38,.46),(.88,.5),(.38,.56)],'#e8a33d',a)  # long beak wedge right
 f.goo([(.4,.5,.11*e)],'#f7c948',a,shine=False)
 for j in range(6):
  rd=random.Random(j+151); f.smoke(.25+.5*rd.random(),.25+.5*rd.random(),.09*e,'#3a2438',a*.75,seed=j+7)
 f.star(.85,.5,.12*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=41)
def kan_hit(f,k,i): # solid brown fist with white claws + cream pouch arc
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.goo([(.45,.52,.27*e)],'#8a6a52',a,shine=False)  # fist
 for j in range(4): f.goo([(.62,.34+.12*j,.09*e)],'#9a7a5e',a,shine=False)  # knuckles
 for j in range(3): f.shard(.8,.4+.12*j,.1*e,0,'#ffffff',a)  # claws right
 for j in range(8):
  rd=random.Random(j+161); ang=-.7+1.4*rd.random()
  f.shard(.6+.32*e*math.cos(ang),.52+.32*e*math.sin(ang),.04*e,ang,'#c9a877',a)
 f.star(.85,.52,.13*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=42)
def per_hit(f,k,i): # solid cream paw + red gem + claw marks
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.goo([(.38,.5,.2*e)],'#f0e2c0',a,shine=False)  # paw
 for j in range(4): f.goo([(.52,.32+.12*j,.07*e)],'#f7ecd2',a,shine=False)  # toes
 f.claw(.72,.5,.34*e,0,'#d9c9a0',a,n=3)
 f.goo([(.38,.3,.07*e)],'#d92323',a)  # forehead gem
 for j in range(6):
  rd=random.Random(j+171); f.shard(.3+.55*rd.random(),.2+.6*rd.random(),.035*e,rd.random()*3,'#e8d9a8',a)
 f.star(.8,.5,.11*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=43)
def tal_hit(f,k,i): # solid yellow talons + black/yellow chevron tail feathers
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(3): f.leaf(.3,.32+.18*j,.34*e,-.25+.25*j,'#2b2b33',a)  # tail feathers left
 for j in range(3): f.poly([(.2,.28+.18*j),(.32,.32+.18*j),(.2,.36+.18*j)],'#ffd21f',a)  # chevrons
 for s in (-1,1):
  f.poly([(.48,.5+s*.08),(.72,.5+s*.16),(.66,.5+s*.26),(.5,.5+s*.18)],'#f2b705',a)  # talon legs
  for j in range(3): f.shard(.8,.5+s*.18+(j-1)*.07,.09*e,(j-1)*.5,'#3a3a42',a)  # talon claws
 f.goo([(.48,.5,.13*e)],'#e84a1e',a,shine=False)  # red chest
 f.star(.86,.5,.12*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=44)
if __name__=='__main__':
 save('moltres-evilburn',[('hit',mol_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'邪惡灼燒',['火箭隊的火焰鳥ex|邪惡灼燒'],['#ff5a2f','#fff3b0','#2a0f1e'],'rush',14,460)
 save('kangaskhan-thug',[('hit',kan_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'惡棍衝擊',['火箭隊的袋獸ex|惡棍衝擊'],['#c9a877','#fff3d6','#2e1f14'],'rush',16,480)
 save('persian-cruelcut',[('hit',per_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})],'殘酷斬',['火箭隊的貓老大ex|殘酷斬'],['#e8d9a8','#ffffff','#3a2c14'],'rush',13,440)
 save('talonflame-hookclaw',[('hit',tal_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'鉤爪搜尋',['烈箭鷹ex|鉤爪搜尋'],['#e84a1e','#ffd21f','#2e0f04'],'rush',13,440)
 for key,move in [('share-fire','火箭隊的火焰鳥ex|火焰屏障'),('share-impact','火箭隊的袋獸ex|連續拳')]:
  mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
  if move not in m['moves']: m['moves'].append(move)
  json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves+',move)
