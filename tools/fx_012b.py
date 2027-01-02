#!/usr/bin/env python3
# 小秘書提供：012續 特效重做4（禁身體部位，只畫招式物：地面岩+星/爪痕羽毛/暗火黑煙/紫星地面岩）
import json,math,os,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame,ease,sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.28))
def save(key,layers,name=None,moves=None,colors=None,mode='rush',shake=14,stop=440):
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
# rampardos-hammer: ground rocks bursting up + yellow-white impact star (no head/body)
def ram_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.15)
 for j,(x,w,h,c) in enumerate([(.18,.2,.34,'#7a6a58'),(.34,.24,.52,'#8d7c66'),(.5,.28,.62,'#6e5f4e'),(.67,.24,.5,'#8d7c66'),(.83,.2,.32,'#7a6a58')]):
  f.rock(x,.97,w*e,h*e,c,a,seed=j+7,lean=(x-.5)*.35)
 f.star(.5,.4,.34*e,'#ffb400',a,n=11,seed=5)
 f.star(.5,.4,.22*e,'#fff3b0',a,n=11,seed=5)
 f.star(.5,.4,.12*e,'#ffffff',a,n=9,seed=2)
 f.ring(.5,.92,.46*e,.035*e,'#ffd21f',a*.9,flat=.22)
 f.particles(k,28,['#c9b896','#ffb400','#fff3b0'],x=.5,y=.7,spread=.44,size=.04,gravity=.14,seed=6)
# talonflame-hookclaw: three orange claw marks + orange/black feathers (no claw foot/body)
def tal_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.14); g=min(1,k/.22)
 f.claw(.5,.48,.4*e,-.65,'#e84a1e',a,n=3,grow=g)
 for j in range(7):
  rd=random.Random(j+71); ang=rd.random()*6.283; d=(.2+.26*rd.random())*e
  x=.5+math.cos(ang)*d; y=.48+math.sin(ang)*d*.85+.08*k
  f.leaf(x,y,.085*e,ang+.7,'#2b1a12' if j%2 else '#ff7a1e',a)
 f.particles(k,20,['#ff7a1e','#ffd21f','#2b1a12'],spread=.42,size=.035,gravity=.08,seed=9)
 f.glow(.5,.48,.26,'#ff6a00',max(0,1-k/.22)*.8)
# moltres-evilburn: dark red/black big flames + black smoke (no wing/beak/body)
def mol_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(6):
  rd=random.Random(j+91); x=.22+.56*(j/5)+ (rd.random()-.5)*.06
  f.smoke(x,.3-.1*e,.17*e,'#120708',a*.95,seed=j+4)
 f.smoke(.5,.22,.22*e,'#1c0a0a',a*.9,seed=13)
 for j in range(9):
  t=j/8; x=.14+.72*t; h=(.42+.42*math.sin(math.pi*min(1,t+.12)))*e
  f.flame(x,.96,.2*e,h,'#7a0f06' if j%2 else '#a81c08',core='#e84a12',a=a,phase=i*.7+j*1.3)
 f.particles(k,30,['#e84a12','#7a0f06','#ffb400'],x=.5,y=.65,spread=.42,size=.04,up=.16,seed=12)
# nidoking-impact: purple impact star + ground rocks (no crown/horn/body)
def nid_hit(f,k,i):
 k=.05+k*.95; a=out(k); e=ease(k/.15)
 for j,(x,w,h,c) in enumerate([(.2,.18,.26,'#6a5a7a'),(.37,.22,.4,'#7d6a8f'),(.63,.22,.4,'#7d6a8f'),(.8,.18,.26,'#6a5a7a')]):
  f.rock(x,.97,w*e,h*e,c,a,seed=j+21,lean=(x-.5)*.3)
 f.star(.5,.44,.42*e,'#6a2fb8',a,n=11,seed=8)
 f.star(.5,.44,.29*e,'#a86fe8',a,n=11,seed=8)
 f.star(.5,.44,.16*e,'#ffffff',a,n=9,seed=3)
 f.ring(.5,.9,.44*e,.035*e,'#c9a6ff',a*.9,flat=.22)
 f.particles(k,26,['#a86fe8','#6a2fb8','#e6d6ff'],x=.5,y=.68,spread=.44,size=.04,gravity=.12,seed=15)
if __name__=='__main__':
 save('rampardos-hammer',[('hit',ram_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})],'亂暴錘',['戰槌龍ex|亂暴錘'],['#ffb400','#fff3b0','#3a2c18'],'rush',16,440)
 save('talonflame-hookclaw',[('hit',tal_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'鉤爪搜尋',['烈箭鷹ex|鉤爪搜尋'],['#e84a1e','#ffd21f','#2e0f04'],'rush',13,440)
 save('moltres-evilburn',[('hit',mol_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})],'邪惡灼燒',['火箭隊的火焰鳥ex|邪惡灼燒'],['#a81c08','#e84a12','#120708'],'rush',14,460)
 save('nidoking-impact',[('hit',nid_hit,16,4,256,{'at':'hit','on':'ground','scale':1.45})],'王者衝擊',['火箭隊的尼多王ex|王者衝擊'],['#8e4fd8','#e6d6ff','#241040'],'rush',16,480)
