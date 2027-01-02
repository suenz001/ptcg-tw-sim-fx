#!/usr/bin/env python3
# 小秘書提供：012最後7隻招牌特效（禁身體部位，fxlib程式畫，實心形狀主角）
import json,math,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxlib import ease,sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.28))
def save(key,name,moves,colors,mode,fn,scale=1.35,on='target',stop=380,shake=13):
 d=os.path.join(ROOT,key); os.makedirs(d,exist_ok=True)
 sheet(fn,f'{d}/hit.webp',16,4,256)
 m={'name':name,'rev':1,'moves':moves,'style':{'colors':colors,'mode':mode,'stop':stop,'shake':shake,'builtin':False},
    'layers':[{'file':'hit.webp','cell':[256,256],'frames':16,'cols':4,'fps':20,'blend':'normal','at':'hit','on':on,'scale':scale}]}
 json.dump(m,open(f'{d}/meta.json','w'),ensure_ascii=False,indent=2); print(key,'rev1')
def zera(f,k,i): # 介秒迴轉: spinning cyan/yellow lightning ring + bolts
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(3): f.ring(.5,.5,(.16+j*.11)*e,.035,'#19c8e8' if j%2 else '#ffe23f',a*(1-j*.2))
 for j in range(6):
  ang=j*math.pi/3+k*5; f.bolt(.5+math.cos(ang)*.12*e,.5+math.sin(ang)*.12*e,.5+math.cos(ang)*.44*e,.5+math.sin(ang)*.44*e,seed=j+i,w=.035,color='#fff6a0',a=a)
 f.star(.5,.5,.14*e,'#ffffff',a,n=8,seed=3); f.particles(k,32,['#19c8e8','#ffe23f','#ffffff'],spread=.44,size=.035,seed=4)
def hawl(f,k,i): # 筋斗強襲: teal feather blades swirling + impact star
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 for j in range(9):
  ang=j*2*math.pi/9+k*4; f.leaf(.5+math.cos(ang)*.34*e,.5+math.sin(ang)*.34*e,.17*e,ang+1.2,'#159a7c' if j%2 else '#e8452c',a)
 f.star(.5,.5,.2*e,'#ffffff',a,n=9,seed=5); f.ring(.5,.5,.42*e,.025,'#ffd23f',a*.9)
 f.particles(k,28,['#159a7c','#ffd23f','#ffffff'],spread=.42,size=.03,seed=6)
def pyr(f,k,i): # 大爆炸之火: layered flame tongues erupting from ground
 k=.05+k*.95; a=out(k); e=ease(k/.15)
 for j,(x,w,h,c) in enumerate([(.24,.2,.62,'#c81e12'),(.42,.24,.85,'#f06414'),(.6,.24,.78,'#f59a14'),(.76,.18,.55,'#c81e12')]):
  f.flame(x,.96,w*e,h*e,c,core='#fff3b0',a=a,phase=j*1.7+k*6)
 f.star(.5,.55,.16*e,'#ffffff',a,n=8,seed=7); f.particles(k,36,['#f06414','#ffd23f','#ffffff'],y=.7,spread=.44,size=.035,up=.25,seed=8)
def emb(f,k,i): # 深紅炸彈: crimson flame bomb burst with tongues + shards
 k=.05+k*.95; a=out(k); e=ease(k/.14)
 for j in range(8):
  ang=j*math.pi/4; f.flame(.5+math.cos(ang)*.3*e,.5+math.sin(ang)*.3*e,.16*e,.34*e,'#b80f2e' if j%2 else '#f06414',core='#ffd23f',a=a,phase=j+k*5)
 f.star(.5,.5,.22*e,'#ffffff',a,n=10,seed=9); f.ring(.5,.5,.45*e,.03,'#ff5a3c',a*.9)
 f.particles(k,38,['#b80f2e','#f59a14','#ffffff'],spread=.45,size=.04,gravity=.1,seed=10)
def mal(f,k,i): # 不祥波動: purple/pink/green ominous smoke rings
 k=.05+k*.95; a=out(k); e=ease(k/.18)
 f.smoke(.5,.5,.34*e,'#3a145e',a*.95,seed=11); f.smoke(.42,.44,.22*e,'#6a2a9e',a*.9,seed=12)
 for j,c in enumerate(['#ff4fd8','#37e85a','#9a5aff']):
  f.ring(.5,.5,(.18+j*.12)*e,.028,c,a*(1-j*.18))
 f.star(.5,.5,.1*e,'#ffffff',a,n=7,seed=13); f.particles(k,30,['#ff4fd8','#37e85a','#9a5aff'],spread=.43,size=.032,seed=14)
def cle(f,k,i): # 射攻月亮: pink crescent moon + stars
 k=.05+k*.95; a=out(k); e=ease(k/.16)
 pts=[]
 for j in range(25):
  t=j/24; ang=math.pi*(.72-t*1.44); pts.append((.5+math.cos(ang)*.36*e,.5+math.sin(ang)*.4*e))
 for j in range(24,-1,-1):
  t=j/24; ang=math.pi*(.72-t*1.44); pts.append((.62+math.cos(ang)*.3*e,.5+math.sin(ang)*.34*e))
 f.poly(pts,'#ffb7d9',a); f.ring(.5,.5,.45*e,.02,'#ff8fc0',a*.8)
 for j,(x,y) in enumerate([(.24,.26),(.76,.3),(.7,.72),(.3,.76)]): f.star(x,y,.07*e,'#ffffff',a,n=5,seed=15+j)
 f.particles(k,28,['#ffb7d9','#ffffff','#ff8fc0'],spread=.43,size=.03,seed=16)
def ska(f,k,i): # 音波拆裂: navy/gold blade shards + sound rings
 k=.05+k*.95; a=out(k); e=ease(k/.15)
 for j in range(10):
  ang=j*2*math.pi/10+.3; f.shard(.5+math.cos(ang)*.36*e,.5+math.sin(ang)*.36*e,.2*e,ang,'#1c2a5e' if j%2 else '#e8b81c',a)
 for j in range(3): f.ring(.5,.5,(.14+j*.13)*e,.018,'#cfe8ff',a*(.95-j*.22))
 f.star(.5,.5,.15*e,'#ffffff',a,n=8,seed=17); f.particles(k,30,['#e8b81c','#cfe8ff','#ffffff'],spread=.44,size=.03,seed=18)
if __name__=='__main__':
 save('zeraora-spin','介秒迴轉',['超級捷拉奧拉ex|介秒迴轉'],['#19c8e8','#fff6a0','#062a3a'],'rush',zera)
 save('hawlucha-somersault','筋斗強襲',['超級摔角鷹人ex|筋斗強襲'],['#159a7c','#ffd23f','#5e1408'],'rush',hawl)
 save('pyroar-blast','大爆炸之火',['超級火炎獅ex|大爆炸之火'],['#f06414','#fff3b0','#5e0d06'],'still',pyr,scale=1.45,on='ground',stop=440,shake=16)
 save('emboar-bomb','深紅炸彈',['超級炎武王ex|深紅炸彈'],['#b80f2e','#ffd23f','#3a0612'],'still',emb,stop=460,shake=17)
 save('malamar-wave','不祥波動',['超級烏賊王ex|不祥波動'],['#6a2a9e','#ff4fd8','#16082a'],'still',mal)
 save('clefable-moon','射攻月亮',['超級皮可西ex|射攻月亮'],['#ffb7d9','#ffffff','#5e1a3a'],'shot',cle)
 save('skarmory-sonic','音波拆裂',['超級盔甲鳥ex|音波拆裂'],['#1c2a5e','#cfe8ff','#0a102a'],'rush',ska)
