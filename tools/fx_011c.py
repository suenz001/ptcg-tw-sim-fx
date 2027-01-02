#!/usr/bin/env python3
# 小秘書提供：011c 招牌特效＋舊光球 kangaskhan-gatling/zekrom-bolt（實心形狀）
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
# golisopod: four black talons converging
def gol_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j,an in enumerate((-2.4,-1.2,1.2,2.4)):
  v=.42-.26*ease(k/.18); x,y=.5+math.cos(an)*v,.5+math.sin(an)*v*.8
  f.shard(x,y,.16,an+3.14,'#1a1d24',a)
  f.shard(x+math.cos(an+3.14)*.1,y+math.sin(an+3.14)*.08,.06,an+3.14,'#2fa8ff',a)
 f.claw(.5,.5,.4*ease(k/.15),-.4,'#cfe6ff',a,grow=ease(k/.18))
 f.glow(.5,.5,.3,'#9adcff',max(0,1-k/.2))
# slowbro: spiral shell + water swirl
def slo_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 outer=[]; inner=[]
 for t in range(61):
  an=t/60*12.56+k*4; r=(.05+.34*(t/60))*ease(k/.25)
  outer.append((.5+math.cos(an)*(r+.045),.5+math.sin(an)*(r+.045)))
  inner.append((.5+math.cos(an)*max(0,r-.045),.5+math.sin(an)*max(0,r-.045)))
 f.poly(outer+inner[::-1],'#ff5f8f',a)
 for r in (.16,.28,.4): f.ring(.5,.5,r*ease(k/.25),.014,'#bfeaff',a*.75)
 f.glow(.5,.5,.3,'#ffd6e8',max(0,1-k/.2))
# charizard Y: giant flame tongues
def cha_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j in range(7):
  x=.22+j*.09; h=(.34+.22*math.sin(j*2.1)**2)*ease(k/.16)
  f.flame(x,.78,.11,h,'#ff5a2f',core='#ffd66b',a=a,phase=i+j)
 for j in range(12):
  rd=random.Random(j); f.shard(.2+.6*rd.random(),.75-.5*ease(k/.3)*rd.random(),.03,-1.57,'#ffb03a',a)
 f.glow(.5,.55,.36,'#ffd6a8',max(0,1-k/.2))
def cha_shot(f,k,i):
 for s in (-1,0,1): f.flame(.55,.5+s*.15,.34,.2,'#ff5a2f',core='#ffd66b',phase=i+s)
# mawile: two jaws biting
def maw_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 f.jaws(ease(k/.18),.42,.42,.3,'#ffffff',a,n=6)
 f.jaws(ease(k/.22),.62,.62,.26,'#ffffff',a,n=5)
 f.goo([(.42,.42,.07),(.62,.62,.06)],'#ff6f9a',a)
 f.star(.5,.5,.26*ease(k/.1),'#ffd6e8',max(0,1-k/.25),n=8,seed=3)
# old kangaskhan: consecutive fist stars
def kan_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j in range(6):
  rd=random.Random(j+5); x=.28+.45*rd.random(); y=.3+.4*rd.random()
  d=max(0,min(1,k*1.6-j*.12))
  if d>0:
   f.goo([(x,y,.075*ease(d/.2))],'#c98a5a',a)
   f.star(x,y,.16*ease(d/.15),'#ffd94d',a*max(0,1-d/.7),n=8,seed=j)
 f.glow(.5,.5,.32,'#fff0c8',max(0,1-k/.2))
# old zekrom: thick blue lightning
def zek_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j in range(5):
  rd=random.Random(j+i*7); x=.32+j*.09
  f.bolt(x,.08,x+.08*(rd.random()-.5),.92,j+i,.035,'#57c8ff',a)
  f.bolt(x,.08,x+.08*(rd.random()-.5),.92,j+i,.016,'#ffffff',a)
 for j in range(14):
  rd=random.Random(j+20); f.shard(.15+.7*rd.random(),.15+.7*rd.random(),.035,rd.random()*6.28,'#bfeaff',a)
 f.glow(.5,.5,.36,'#9adcff',max(0,1-k/.2))
def zek_shot(f,k,i):
 f.bolt(.15,.5,.85,.5,i,.04,'#57c8ff',1); f.bolt(.15,.5,.85,.5,i,.018,'#ffffff',1)
if __name__=='__main__':
 save('golisopod-claws',[('hit',gol_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'四爪控制',['超級具甲武者ex|四爪控制'],['#1a1d24','#cfe6ff','#0a0a12'],'rush',15,440)
 save('slowbro-shell',[('hit',slo_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'殼捲風旋轉',['超級呆殼獸ex|殼捲風旋轉'],['#ff7fa5','#ffe8f2','#5a0a2a'],'rush',13,420)
 save('charizardy-inferno',[('shot',cha_shot,8,4,224,{'at':'shot','on':'target','scale':1.1}),('hit',cha_hit,16,4,256,{'at':'hit','on':'target','scale':1.5})],'炎獄狂爆Y',['超級噴火龍Yex|炎獄狂爆Y'],['#ff5a2f','#ffd6a8','#5a1400'],'shot',16,460)
 save('mawile-bite',[('hit',maw_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'大啃咬',['超級大嘴娃ex|大啃咬'],['#2a2d34','#ffffff','#120a1a'],'rush',15,440)
 save('kangaskhan-gatling',[('hit',kan_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],colors=['#ffd94d','#ffffff','#5a3a00'],mode='rush',shake=16,stop=420)
 save('zekrom-bolt',[('shot',zek_shot,8,4,224,{'at':'shot','on':'target','scale':1.1}),('hit',zek_hit,16,4,256,{'at':'hit','on':'target','scale':1.3})],colors=['#57c8ff','#ffffff','#0a2a5a'],mode='shot',shake=18,stop=460)
 for key,move in [('share-scissor','超級具甲武者ex|致命刺擊'),('share-impact','超級大嘴娃ex|貪心')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
