#!/usr/bin/env python3
# 小秘書提供：012續 特效重做4（禁身體部位，只畫招式物：紫旋風刃/粉紫爪痕毒液小火/藍雷爆/鋼碎片爆炸黑煙）
import json,math,os,random
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxlib import ease,sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.28))
def save(key,layers):
 d=os.path.join(ROOT,key); mp=os.path.join(d,'meta.json'); m=json.load(open(mp)); m['rev']+=1; m['layers']=[]
 for nm,fn,n,cols,px,o in layers:
  sheet(fn,f'{d}/{nm}.webp',n,cols,px)
  m['layers'].append({'file':f'{nm}.webp','cell':[px,px],'frames':n,'cols':cols,'fps':20,'blend':'normal',**o})
 json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'rev',m['rev'])
# crobat-spin: purple whirlwind of curved slash blades spiralling (no wings/fangs)
def cro_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(5):
  ang=j*1.256+k*4.5
  f.slash(.5,.5,.34*e,ang,1.5,'#7b3fd4' if j%2 else '#a86fe8',a)
  f.slash(.5,.5,.24*e,ang+.5,1.3,'#e6d6ff',a*.9)
 f.ring(.5,.5,.4*e,.035*e,'#5a2a9e',a)
 f.ring(.5,.5,.28*e,.025*e,'#c9a6ff',a*.9)
 f.star(.5,.5,.14*e,'#ffffff',a,n=8,seed=3)
 f.particles(k,30,['#a86fe8','#7b3fd4','#e6d6ff'],spread=.44,size=.04,spin=3,seed=7)
# salazzle-claw: pink-purple claw marks + poison goo drops + small flames (no hand/body)
def sal_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.14); g=min(1,k/.22)
 f.claw(.5,.46,.42*e,-.65,'#e83e8c',a,n=3,grow=g)
 f.claw(.5,.46,.34*e,-.65,'#b04fd8',a*.85,n=3,grow=g)
 for j,(x,y,s) in enumerate([(.24,.72,.07),(.4,.82,.09),(.58,.8,.08),(.74,.7,.06),(.5,.66,.05)]):
  f.goo([(x,y+k*.06,s*e)],'#9b30d8',a)
 for j,x in enumerate([.2,.34,.68,.82]):
  f.flame(x,.96,.13*e,.3*e,'#e84a1e',core='#ffb400',a=a*.9,phase=i*.7+j*1.7)
 f.particles(k,22,['#ff7ab0','#b04fd8','#ffb400'],spread=.42,size=.035,gravity=.1,seed=11)
 f.glow(.5,.46,.24,'#ff4f8f',max(0,1-k/.22)*.8)
# zekrom-burst: blue lightning explosion, jagged bolts radiating + white core (no turbine/body)
def zek_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.13)
 f.star(.5,.5,.4*e,'#1e6fd8',a,n=12,seed=5)
 f.star(.5,.5,.28*e,'#57c8ff',a,n=12,seed=5)
 f.star(.5,.5,.16*e,'#ffffff',a,n=10,seed=2)
 for j in range(8):
  ang=j*.785+.3; x1=.5+math.cos(ang)*.46*e; y1=.5+math.sin(ang)*.46*e
  f.bolt(.5,.5,x1,y1,seed=j*3+i,w=.035*e,color='#bfe9ff',a=a)
  f.bolt(.5,.5,x1,y1,seed=j*3+i,w=.016*e,color='#ffffff',a=a)
 f.ring(.5,.5,.42*e,.03*e,'#57c8ff',a*.9)
 f.particles(k,34,['#57c8ff','#ffffff','#1e6fd8'],spread=.46,size=.04,seed=13)
# revavroom-destroy: steel shards flying + explosion fireball core + black smoke (no engine/body)
def rev_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.14)
 for j in range(7):
  rd=random.Random(j+31); x=.2+.6*(j/6)+(rd.random()-.5)*.05
  f.smoke(x,.26-.08*e,.16*e,'#14161a',a*.95,seed=j+4)
 f.smoke(.5,.18,.2*e,'#23262c',a*.9,seed=9)
 f.star(.5,.55,.36*e,'#e86a1e',a,n=11,seed=6)
 f.star(.5,.55,.24*e,'#ffb400',a,n=11,seed=6)
 f.star(.5,.55,.13*e,'#ffffff',a,n=9,seed=2)
 for j in range(12):
  ang=j*.524+.2; d=(.3+.14*((j*37)%10)/10)*e
  f.shard(.5+math.cos(ang)*d,.55+math.sin(ang)*d*.85,.09*e,ang,'#9aa3ad' if j%2 else '#c7ced6',a)
 f.ring(.5,.9,.44*e,.035*e,'#f2c41c',a*.9,flat=.22)
 f.particles(k,32,['#ffb400','#9aa3ad','#3a3f47'],x=.5,y=.65,spread=.45,size=.04,gravity=.12,seed=17)
if __name__=='__main__':
 save('crobat-spin',[('hit',cro_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})])
 save('salazzle-claw',[('hit',sal_hit,16,4,256,{'at':'hit','on':'target','scale':1.35})])
 save('zekrom-burst',[('hit',zek_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})])
 save('revavroom-destroy',[('hit',rev_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})])
