#!/usr/bin/env python3
# 小秘書提供：011b 招牌特效＋舊光球3（實心形狀）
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
# garchomp-z red wing claw
def gar_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 f.claw(.48,.5,.42*ease(k/.12),-.5,'#e63a2e',a,grow=ease(k/.15))
 for j in range(7):
  rd=random.Random(j); an=-.9+j*.3; v=.34*ease(k/.3)
  f.shard(.5+math.cos(an)*v,.5+math.sin(an)*v,.045,.6+j,'#ffffff',a)
 f.glow(.5,.5,.34,'#ffb0a0',max(0,1-k/.22))
# zygarde hexagons
def zyg_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j in range(9):
  rd=random.Random(j+3); an=j/9*6.283; v=(.16+.2*rd.random())*ease(k/.25)
  x,y=.5+math.cos(an)*v,.5+math.sin(an)*v
  pts=[(x+.07*math.cos(t*1.047+k*3),y+.07*math.sin(t*1.047+k*3)) for t in range(6)]
  f.poly(pts,['#57e83a','#111111','#c86bff'][j%3],a)
 f.star(.5,.5,.3*ease(k/.1),'#b6ff9a',max(0,1-k/.25),n=8,seed=4)
 f.glow(.5,.5,.36,'#7dff6a',max(0,1-k/.2))
def zyg_shot(f,k,i):
 for j in range(4):
  x=.75-j*.17; y=.5+.06*math.sin(i+j)
  pts=[(x+.08*math.cos(t*1.047+i),y+.08*math.sin(t*1.047+i)) for t in range(6)]
  f.poly(pts,['#57e83a','#222222','#c86bff','#e63a2e'][j],1)
# audino kaleidoscope petals
def aud_hit(f,k,i):
 k=.05+k*.95; a=out(k); cols=['#ff8fc7','#ffd66b','#8fd0ff','#b6ff9a','#c8a2ff','#ffb08a']
 for j in range(18):
  an=j/18*6.283+k*2.2; v=.34*ease(k/.3)
  f.leaf(.5+math.cos(an)*v,.5+math.sin(an)*v,.095,an+1.2,cols[j%6],a)
 f.glow(.5,.5,.3,'#ffd6f4',max(0,1-k/.22))
# feraligatr crystal jaws
def fer_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 f.jaws(ease(k/.18),.5,.5,.34,'#eaf6ff',a,n=6)
 for j in range(10):
  rd=random.Random(j+9); an=j/10*6.283; v=.36*ease(k/.3)
  f.shard(.5+math.cos(an)*v,.5+math.sin(an)*v,.05,an,['#57c8ff','#e63a5a','#bfeaff'][j%3],a)
 f.glow(.5,.5,.32,'#9adcff',max(0,1-k/.2))
# old: starmie horizontal water jet goo
def star_shot(f,k,i):
 f.goo([(.78,.5,.09),(.62,.5+.015*math.sin(i*2),.075),(.46,.5,.06),(.32,.5+.02*math.sin(i*2+1),.045),(.2,.5,.032)],'#2fa8ff')
def star_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 f.goo([(.42,.5,.15*ease(k/.15))]+[(.3+ .45*ease(k/.3)*random.Random(j).random(),.5+(random.Random(j+20).random()-.5)*.55*ease(k/.3),.03+.035*random.Random(j+40).random()) for j in range(16)],'#2fa8ff',a)
 f.glow(.45,.5,.34,'#bfeaff',max(0,1-k/.22))
# talonflame flame wings
def tal_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for s in (-1,1):
  for j in range(4):
   f.flame(.5+s*(.08+j*.09*ease(k/.2)),.62-j*.07,.13,.3*ease(k/.18),'#ff6a2f',core='#ffd66b',a=a,phase=i+j+s)
 f.star(.5,.52,.28*ease(k/.1),'#ffd6a8',max(0,1-k/.25),n=8,seed=7)
def tal_shot(f,k,i):
 for s in (-1,1): f.flame(.55,.5+s*.16,.3,.22,'#ff6a2f',core='#ffd66b',phase=i+s)
# gardevoir petals + sound rings
def gar2_hit(f,k,i):
 k=.05+k*.95; a=out(k)
 for j in range(16):
  an=j/16*6.283+k*1.6; v=.33*ease(k/.3)
  f.leaf(.5+math.cos(an)*v,.5+math.sin(an)*v,.065,an+1.1,['#ff9ad8','#ffffff','#c8a2ff'][j%3],a)
 for r in (.14,.24,.34): f.ring(.5,.5,r*ease(k/.25),.018,'#ffd6f4',a*.85)
 f.glow(.5,.5,.3,'#ff9ad8',max(0,1-k/.22))
if __name__=='__main__':
 save('garchompz-revenge',[('hit',gar_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'烈龍復仇者',['超級烈咬陸鯊Zex|烈龍復仇者'],['#e63a2e','#ffd6a8','#2a0a3a'],'rush',14,420)
 save('zygarde-zero',[('shot',zyg_shot,8,4,224,{'at':'shot','on':'target','scale':1.1}),('hit',zyg_hit,16,4,256,{'at':'hit','on':'target','scale':1.45})],'虛無歸零',['超級基格爾德ex|虛無歸零'],['#57e83a','#d8ffb0','#0a2a0a'],'shot',16,460)
 save('audino-waltz',[('hit',aud_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],'萬花筒華爾滋',['超級差不多娃娃ex|萬花筒華爾滋'],['#ff8fc7','#fff0f8','#5a2a4a'],'still',8,320)
 save('feraligatr-crystal',[('hit',fer_hit,16,4,256,{'at':'hit','on':'target','scale':1.2})],'晶光嚼碎',['超級大力鱷ex|晶光嚼碎'],['#57c8ff','#eaf6ff','#0a2a5a'],'rush',15,440)
 save('starmie-jet',[('shot',star_shot,8,4,224,{'at':'shot','on':'target','scale':1.1}),('hit',star_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],colors=['#2196ff','#cfeeff','#0b3d91'],mode='shot',shake=14,stop=420)
 save('talonflame-wing',[('shot',tal_shot,8,4,224,{'at':'shot','on':'target','scale':1.1}),('hit',tal_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],colors=['#ff5a2f','#ffd6a8','#5a1400'],mode='rush',shake=14,stop=420)
 save('gardevoir-symphony',[('hit',gar2_hit,16,4,256,{'at':'hit','on':'target','scale':1.4})],colors=['#ff6fd8','#ffd6f4','#4a0e38'],mode='shot',shake=10,stop=360)
 # share additions (no rev)
 for key,move in [('share-claw-dragon','超級烈咬陸鯊Zex|音波刀鋒'),('share-fighting','超級基格爾德ex|蓋亞波')]:
  p=os.path.join(ROOT,key,'meta.json'); m=json.load(open(p))
  if move not in m['moves']: m['moves'].append(move); json.dump(m,open(p,'w'),ensure_ascii=False,indent=2); print(key,'+',move)
