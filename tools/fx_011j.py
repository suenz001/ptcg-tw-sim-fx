#!/usr/bin/env python3
# 小秘書提供：011j 招牌特效（實心形狀：鱷顎牙/冰岩重壓/攀瀑水柱/英雄心拳）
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
# krookodile: solid maroon croc jaws with black mask stripe + white teeth closing
def kro_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16); close=min(1,k*2.4)
 gap=.20*(1-close)+.03
 # upper jaw wedge pointing right, lower jaw wedge
 f.poly([(.18,.5-gap-.16*e),(.62,.5-gap-.05*e),(.82,.5-gap+.02*e),(.6,.5-gap+.07*e),(.24,.5-gap+.05*e)],'#8e2f3c',a)
 f.poly([(.2,.5+gap+.14*e),(.6,.5+gap+.04*e),(.8,.5+gap-.01*e),(.58,.5+gap-.06*e),(.26,.5+gap-.04*e)],'#a63a47',a)
 f.poly([(.18,.5-gap-.16*e),(.4,.5-gap-.12*e),(.42,.5-gap-.02*e),(.22,.5-gap+.03*e)],'#1c1c22',a)  # black mask band
 f.jaws(close,.62,.5,.17*e,'#ffffff',a,n=5)
 for j in range(10):
  rd=random.Random(j+91)
  f.shard(.25+.55*rd.random(),.25+.5*rd.random(),.03*e,rd.random()*3,'#5c1f28',a*.9)
 f.star(.8,.5,.11*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=21)
# cetitan: solid ice boulder slab pressing down + ice shards + snow
def cet_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 drop=ease(min(1,k*2.2))
 y=.30+.22*drop
 f.poly([(.2,y-.1*e),(.34,y-.22*e),(.66,y-.22*e),(.82,y-.08*e),(.76,y+.12*e),(.26,y+.12*e)],'#bfe6f5',a)
 f.poly([(.3,y-.12*e),(.42,y-.2*e),(.62,y-.2*e),(.72,y-.1*e),(.66,y+.02*e),(.36,y+.02*e)],'#e8f8ff',a)
 f.goo([(.36,y-.14*e,.07*e),(.52,y-.18*e,.08*e),(.66,y-.13*e,.06*e)],'#ffffff',a,shine=False)
 f.shard(.5,y-.26*e,.07*e,-1.57,'#dff4ff',a)
 for j in range(14):
  rd=random.Random(j+101); ang=math.pi*rd.random()
  f.shard(.5+.4*e*math.cos(ang),.78-.18*e*math.sin(ang),.045*e,ang,'#9fd4ee',a)
 f.ring(.5,.86,.34*e,.03*e,'#dff4ff',a,flat=.28)
 f.star(.5,.72,.12*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=22)
# floatzel: solid waterfall column rushing up/right with foam crest (not a ball)
def flo_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(5):
  x=.28+.11*j
  h=(.55+.18*math.sin(j*1.7+k*9))*e
  f.poly([(x-.045*e,.88),(x-.03*e,.88-h),(x+.05*e,.88-h-.04*e),(x+.045*e,.88)],'#1f8fd0' if j%2 else '#35b6e8',a)
  f.goo([(x,.86-h,.045*e)],'#e8feff',a,shine=False)
 for j in range(12):
  rd=random.Random(j+111)
  f.goo([(.22+.56*rd.random(),.3+.25*rd.random()*e,.028*e)],'#e8feff',a,shine=False)
 f.ring(.5,.9,.36*e,.03*e,'#bfefff',a,flat=.25)
 f.star(.5,.4,.1*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=23)
# palafin: solid light-blue hero fist + magenta heart emblem behind
def pal_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 # heart emblem (two lobes + point)
 f.goo([(.4,.4,.13*e),(.6,.4,.13*e)],'#c2185b',a)
 f.poly([(.3,.44),(.7,.44),(.5,.78)],'#c2185b',a)
 f.goo([(.42,.38,.07*e),(.58,.38,.07*e)],'#e5457f',a)
 # fist: knuckle blocks pointing right
 f.goo([(.6,.5,.16*e),(.68,.42,.09*e),(.7,.52,.09*e),(.68,.62,.08*e),(.56,.64,.07*e)],'#4aa8dd',a,shine=False)
 f.goo([(.68,.42,.05*e),(.7,.52,.05*e)],'#7fd0f2',a,shine=False)
 f.star(.82,.5,.13*e,'#ffd94d',a*max(0,1-k/.6),n=9,seed=24)
 for j in range(10):
  rd=random.Random(j+121); ang=2*math.pi*j/10
  f.goo([(.5+.4*e*math.cos(ang),.5+.38*e*math.sin(ang),.028*e)],'#bfefff',a)
if __name__=='__main__':
 #save('krookodile-bite',[('hit',kro_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})],'強力啃咬',['流氓鱷ex|強力啃咬'],['#8e2f3c','#ffffff','#2a0d12'],'rush',14,460)
 save('cetitan-crush',[('hit',cet_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'粉碎重壓',['浩大鯨ex|粉碎重壓'],['#9fd4ee','#ffffff','#1c4a66'],'rush',16,480)
 save('floatzel-waterfall',[('hit',flo_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'攀瀑',['浮潛鼬ex|攀瀑'],['#35b6e8','#e8feff','#0b3a5c'],'rush',13,440)
 save('palafin-punch',[('hit',pal_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})],'終極衝擊',['海豚俠ex|終極衝擊'],['#4aa8dd','#ffd94d','#123a66'],'rush',15,460)
 # share appends only, no rev change: 窮追不捨->share-claw-dark (Darkness), 衝勁螺旋->share-water (Water)
 for key,move in [('share-claw-dark','流氓鱷ex|窮追不捨'),('share-water','浮潛鼬ex|衝勁螺旋')]:
  mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
  if move not in m['moves']: m['moves'].append(move)
  json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves',m['moves'])
