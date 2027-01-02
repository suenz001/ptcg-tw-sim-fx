#!/usr/bin/env python3
# 小秘書提供：011f 招牌特效（實心形狀：緋紅牙顎/寶貝球盾橫掃/魔法葉刃/引擎高速破壞）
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
# koraidon: scarlet jaws biting + red feather shards
def kor_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 f.jaws(min(1,k*2.2),.52,.5,.34*e,'#fff4e0',a,n=6)
 for j in range(10):
  rd=random.Random(j+3); ang=-2.4+4.8*j/9
  f.shard(.52+.34*e*math.cos(ang),.5+.34*e*math.sin(ang),.07*e,ang,'#e0342a' if j%2 else '#ff7a3d',a)
 f.star(.55,.5,.15*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=3)
 f.glow(.5,.5,.3,'#ffb08a',max(0,1-k/.2))
# amoonguss: pokeball shield disc sweeping right + spore dots
def amo_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.3+.35*e; y=.5-.12*math.sin(e*math.pi); r=.26*e
 top=[(x+r*math.cos(t),y+r*math.sin(t)) for t in [math.pi+math.pi*j/12 for j in range(13)]]
 bot=[(x+r*math.cos(t),y+r*math.sin(t)) for t in [math.pi*j/12 for j in range(13)]]
 f.poly(top+[(x-r,y),(x+r,y)],'#d83a34',a); f.poly(bot+[(x+r,y),(x-r,y)],'#f4f1ea',a)
 f.poly([(x-r,y-.035*e),(x+r,y-.035*e),(x+r,y+.035*e),(x-r,y+.035*e)],'#2a2a2e',a)
 circ=[(x+.075*e*math.cos(t),y+.075*e*math.sin(t)) for t in [2*math.pi*j/16 for j in range(16)]]
 f.poly(circ,'#ffffff',a)
 for j in range(14):
  rd=random.Random(j+9)
  f.goo([(.15+.7*rd.random(),.2+.6*rd.random(),.028*e)],'#7ac74f',a*.9,shine=False)
 f.star(x+r*.7,y,.13*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=5)
# sprigatito: magic leaf blades swirling in a ring
def spr_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(12):
  ang=j/12*2*math.pi+k*2.2; rr=.3*e
  f.leaf(.5+rr*math.cos(ang),.5+rr*math.sin(ang)*.85,.13*e,ang+1.2,'#2fae4e' if j%2 else '#7ed957',a)
 for j in range(6):
  rd=random.Random(j+21)
  f.leaf(.25+.5*rd.random(),.3+.4*rd.random(),.07*e,rd.random()*6.28,'#b8f0a0',a)
 f.star(.5,.5,.14*e,'#ffffff',a*max(0,1-k/.5),n=8,seed=7)
 f.glow(.5,.5,.28,'#c8ffd0',max(0,1-k/.2))
# revavroom: engine block with exhaust pipes + hazard band ramming right, metal shards
def rev_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 x=.18+.3*e
 body=[(x,.36),(x+.42*e,.36),(x+.52*e,.5),(x+.42*e,.64),(x,.64),(x-.06*e,.5)]
 f.poly(body,'#3a3f46',a)
 f.poly([(x+.1*e,.36),(x+.2*e,.36),(x+.14*e,.64),(x+.04*e,.64)],'#f2c41c',a)
 for j in range(5):
  px=x+.06*e+j*.085*e
  f.poly([(px,.36),(px+.05*e,.36),(px+.05*e,.24),(px,.24)],'#c8ccd4',a)
  f.poly([(px,.24),(px+.05*e,.24),(px+.05*e,.28),(px,.28)],'#6a4a8a',a)
 eye=[(x+.42*e+.05*e*math.cos(t),.46+.05*e*math.sin(t)) for t in [2*math.pi*j/14 for j in range(14)]]
 f.poly(eye,'#ffd21c',a)
 for j in range(10):
  rd=random.Random(j+31); ang=-1+2*j/9
  f.shard(.72+.2*e*math.cos(ang),.5+.3*e*math.sin(ang),.045*e,ang,'#c8ccd4' if j%2 else '#f2c41c',a)
 f.star(.78,.5,.16*e,'#ffffff',a*max(0,1-k/.5),n=9,seed=11)
 f.glow(.65,.5,.28,'#ffe9a8',max(0,1-k/.2))
if __name__=='__main__':
 save('koraidon-fang',[('hit',kor_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'緋紅之牙',['故勒頓ex|緋紅之牙'],['#e0342a','#ffd9b0','#4a0d08'],'rush',15,440)
 save('amoonguss-sweep',[('hit',amo_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'蘑菇橫掃',['敗露球菇ex|蘑菇橫掃'],['#d83a34','#ffffff','#2a2a2e'],'rush',13,420)
 save('sprigatito-leaf',[('hit',spr_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'魔法葉',['新葉喵ex|魔法葉'],['#2fae4e','#d8ffd0','#0d3d1a'],'shot',12,400)
 save('revavroom-destroy',[('hit',rev_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'高速破壞',['普隆隆姆ex|高速破壞'],['#f2c41c','#ffffff','#2a2d33'],'rush',16,460)
 for key,move in [('share-fighting','故勒頓ex|衝擊打擊'),('share-leaf','敗露球菇ex|孢子彈'),('share-claw-normal','新葉喵ex|抓')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
