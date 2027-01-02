#!/usr/bin/env python3
# 小秘書提供：011k 招牌特效（實心：紅玉髓晶/燃燒旋踢腿/四翼蝠/王者角冠）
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
def fla_hit(f,k,i): # carnelian gem cluster + flames
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j,(x,y,s,ang) in enumerate([(.5,.42,.30,-1.2),(.34,.58,.22,-2.2),(.66,.58,.22,-.4),(.5,.68,.18,1.57)]):
  f.shard(x,y,s*e,ang,'#e83a1e' if j%2 else '#ff7a2f',a)
 f.shard(.5,.5,.16*e,-1.57,'#ffb347',a)
 for j in range(3): f.flame(.34+.16*j,.88,.16*e,.34*e,'#ff5a2f','#fff3b0',a,phase=j*2+k*8)
 f.star(.5,.45,.12*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=31)
def bla_hit(f,k,i): # solid red leg + yellow flame foot kicking right, arc
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.poly([(.18,.78),(.42,.62),(.68,.42),(.78,.48),(.5,.72),(.3,.86)],'#d93a2b',a)  # leg wedge
 for j in range(4): f.flame(.66+.06*j,.52-.02*j,.15*e,.30*e,'#ffb400','#fff3b0',a,phase=j*1.7+k*9)
 f.poly([(.62,.34),(.86,.3),(.9,.44),(.7,.52)],'#ffd94d',a)  # flame foot block
 for j in range(10):
  rd=random.Random(j+131); ang=-.6+1.2*rd.random()
  f.shard(.55+.35*e*math.cos(ang),.5+.35*e*math.sin(ang),.035*e,ang,'#ff7a2f',a)
 f.star(.85,.4,.12*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=32)
def cro_hit(f,k,i): # solid purple 4-wing bat + fangs swirling
 k=.05+k*.95; a=out(k); e=ease(k/.16); rot=k*2.2
 for j,(dx,dy,s) in enumerate([(-.3,-.22,.3),(.3,-.22,.3),(-.26,.24,.22),(.26,.24,.22)]):
  x,y=.5+dx*e,.5+dy*e
  f.leaf(x,y,s*e,math.atan2(dy,dx)+rot*.3,'#5b3a8e' if j<2 else '#2e7f8f',a)
 f.goo([(.5,.5,.17*e)],'#6d4aa8',a,shine=False)
 f.jaws(min(1,k*2.2),.58,.5,.11*e,'#ffffff',a,n=4)
 f.goo([(.56,.42,.028*e)],'#ffd94d',a,shine=False)
 f.star(.72,.5,.1*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=33)
def nid_hit(f,k,i): # solid purple horn thrust + gold crown + back spines
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.poly([(.3,.34),(.42,.2),(.5,.36),(.58,.18),(.66,.36),(.62,.46),(.34,.46)],'#f2b705',a)  # crown
 f.goo([(.42,.4,.03*e),(.58,.4,.03*e)],'#c2185b',a,shine=False)
 f.poly([(.22,.62),(.55,.5),(.88,.56),(.55,.66),(.3,.74)],'#8e6bb8',a)  # horn wedge right
 f.poly([(.3,.62),(.55,.54),(.8,.57),(.55,.63)],'#c9aee0',a)
 for j in range(4): f.shard(.26+.1*j,.8,.07*e,-1.57,'#6d4aa8',a)  # spines row
 f.star(.86,.56,.12*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=34)
 for j in range(10):
  rd=random.Random(j+141); f.shard(.25+.6*rd.random(),.3+.5*rd.random(),.03*e,rd.random()*3,'#5b3a8e',a*.9)
if __name__=='__main__':
 save('flareon-carnelian',[('hit',fla_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})],'紅玉髓',['火伊布ex|紅玉髓'],['#ff7a2f','#fff3b0','#5a1400'],'rush',14,460)
 save('blaziken-kick',[('hit',bla_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'燃燒旋踢',['火焰雞ex|燃燒旋踢'],['#ffb400','#fff3b0','#5a1400'],'rush',15,460)
 save('crobat-spin',[('hit',cro_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'刺殺迴旋',['火箭隊的叉字蝠ex|刺殺迴旋'],['#6d4aa8','#ffd94d','#160826'],'rush',13,440)
 save('nidoking-impact',[('hit',nid_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'王者衝擊',['火箭隊的尼多王ex|王者衝擊'],['#8e6bb8','#f2b705','#241040'],'rush',16,480)
 for key,move in [('share-fire','火伊布ex|燃燒充能')]:
  mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
  if move not in m['moves']: m['moves'].append(move)
  json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves',m['moves'])
