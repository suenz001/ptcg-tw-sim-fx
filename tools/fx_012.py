#!/usr/bin/env python3
# 小秘書提供：012 特效重做（禁身體部位，只畫招式物：毒霧毒液/撞擊星水花/火焰弧/撞擊星衝擊環）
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
# pecharunt-burst: purple-black poison smoke bursting out + pink goo droplets (no shell/body)
def pec_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(7):
  rd=random.Random(j+31); ang=j/7*6.283+rd.random()*.5
  f.smoke(.5+math.cos(ang)*.2*e,.5+math.sin(ang)*.18*e,.2*e,'#2a1430' if j%2 else '#4a1a5e',a*.95,seed=j+3)
 f.smoke(.5,.5,.26*e,'#3a1450',a*.9,seed=9)
 blobs=[]
 for j in range(16):
  rd=random.Random(j+47); ang=rd.random()*6.283; d=(.12+.3*rd.random())*e
  blobs.append((.5+math.cos(ang)*d,.5+math.sin(ang)*d*.9,.028+.02*rd.random()))
 f.goo(blobs,'#ff4fa3',a)
 f.goo([(x,y,r*.55) for x,y,r in blobs[::2]],'#ffd0e8',a*.9)
 f.star(.5,.5,.16*e,'#ff9ecb',a*max(0,1-k/.5),n=9,seed=9)
 f.particles(k,22,['#ff4fa3','#8a3ffc','#ffd0e8'],spread=.42,size=.04,seed=5)
# palafin-punch: big blue-white impact star + water splash (no fist/body)
def pal_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.14)
 f.star(.5,.5,.42*e,'#1a7fd4',a,n=11,seed=4)
 f.star(.5,.5,.3*e,'#7fd0ff',a,n=11,seed=4)
 f.star(.5,.5,.18*e,'#ffffff',a,n=9,seed=7)
 blobs=[]
 for j in range(18):
  rd=random.Random(j+61); ang=rd.random()*6.283; d=(.18+.26*rd.random())*e
  blobs.append((.5+math.cos(ang)*d,.5+math.sin(ang)*d+.06*k,.03+.022*rd.random()))
 f.goo(blobs,'#2a9de0',a)
 f.goo([(x,y,r*.5) for x,y,r in blobs[::3]],'#cfeeff',a*.95)
 f.ring(.5,.5,.44*e,.035*e,'#aee4ff',a)
 f.particles(k,26,['#7fd0ff','#ffffff','#2a9de0'],spread=.44,size=.04,gravity=.12,seed=8)
# blaziken-kick: diagonal upward flame arc + sparks (no leg/body)
def bla_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(9):
  t=j/8; x=.16+.68*t*e; y=.82-.58*t*e-.12*math.sin(math.pi*t)*e
  h=(.22+.3*math.sin(math.pi*min(1,t+.15)))*e
  f.flame(x,y,.17*e,h,'#ff6a00' if j%2 else '#ffb400',core='#fff3b0',a=a,phase=i*.7+j)
 f.star(.78,.3,.17*e,'#ffb400',a*max(0,1-k/.55),n=9,seed=6)
 f.particles(k,30,['#ffb400','#ff6a00','#fff3b0'],x=.55,y=.5,spread=.42,size=.04,up=.14,seed=11)
 f.glow(.6,.45,.34,'#ff8a00',max(0,1-k/.25))
# medicham-yoga: magenta-pink impact star + expanding shock rings (no leg/body)
def med_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.14)
 f.star(.5,.5,.4*e,'#d81b74',a,n=11,seed=12)
 f.star(.5,.5,.27*e,'#ff6ab0',a,n=11,seed=12)
 f.star(.5,.5,.15*e,'#ffffff',a,n=9,seed=3)
 for j,rr in enumerate((.3,.42,.52)):
  f.ring(.5,.5,rr*e,.03*e,'#ffd6ea' if j%2 else '#ff4fa3',a*(1-j*.22))
 f.particles(k,24,['#ff4fa3','#ffd6ea','#ffffff'],spread=.44,size=.038,seed=14)
 f.glow(.5,.5,.3,'#ff6ab0',max(0,1-k/.22))
if __name__=='__main__':
 save('pecharunt-burst',[('hit',pec_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],'煩煩爆炸',['桃歹郎ex|煩煩爆炸'],['#ff4fa3','#ffd0e8','#2a1430'],'shot',14,440)
 save('palafin-punch',[('hit',pal_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})],'終極衝擊',['海豚俠ex|終極衝擊'],['#2a9de0','#cfeeff','#123a66'],'rush',15,460)
 save('blaziken-kick',[('hit',bla_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'燃燒旋踢',['火焰雞ex|燃燒旋踢'],['#ffb400','#fff3b0','#5a1400'],'rush',15,460)
 save('medicham-yoga',[('hit',med_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'瑜伽踢',['恰雷姆ex|瑜伽踢'],['#d81b74','#ffd6ea','#4a0a2a'],'rush',14,420)
