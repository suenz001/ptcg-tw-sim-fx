#!/usr/bin/env python3
# 小秘書提供：016批第2輪特效。新招牌10，白星0個，全用材質打中；禁身體部位。
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame, ease, sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.3))
def save(key,fn,colors,mode,shake=14,stop=430,name=None,moves=None,on='target',scale=1.35):
    if len(sys.argv)>1 and key not in sys.argv[1:]: return
    d=os.path.join(ROOT,key);os.makedirs(d,exist_ok=True);mp=os.path.join(d,'meta.json')
    if os.path.exists(mp):
        m=json.load(open(mp));m['rev']+=1
    else: m={'name':name,'rev':1,'moves':moves}
    m.setdefault('style',{}).update({"colors":colors,"mode":mode,"stop":stop,"shake":shake,"builtin":False})
    sheet(fn,f'{d}/hit.webp',16,4,256)
    m['layers']=[{'file':'hit.webp','cell':[256,256],'frames':16,'cols':4,'fps':20,'blend':'normal','at':'hit','on':on,'scale':scale}]
    json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'rev',m['rev'])

def debris(f,k,seed,colors,n=18,cx=.5,cy=.5,spread=.36,grav=.25):
    a=out(k)
    for j in range(n):
        rd=random.Random(seed+j);t=(k-rd.random()*.2)/.8
        if 0<t<1:
            ang=rd.random()*6.283;v=spread*(.4+.6*rd.random())*ease(t)
            f.shard(cx+math.cos(ang)*v,cy+math.sin(ang)*v*.8+grav*t*t,.028+rd.random()*.03,ang,colors[j%len(colors)],a*(1-t*.5))

def chienpao_ring(f,k,i): # 冰柱閉環:一圈冰柱往中心閉合+霜屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    r=.42-.16*e
    for j in range(10):
        ang=j/10*6.283+.3
        x,y=.5+math.cos(ang)*r,.5+math.sin(ang)*r*.88
        f.shard(x,y,.11,ang+math.pi,'#bfeaff' if j%2 else '#6ab8e8',a)
        f.shard(x,y,.06,ang+math.pi,'#ffffff',.8*a)
    f.ring(.5,.5,r,.02,'#8ad4f2',.6*a)
    debris(f,k,3100,['#bfeaff','#ffffff','#6ab8e8'],16,.5,.5,.3,.1)
def duskull_murmur(f,k,i): # 囈語:紫色聲波環擴散+暗煙絲
    k=.04+k*.96;a=out(k)
    for j in range(4):
        t=min(1,max(0,k*1.2-j*.14));e=ease(t)
        if e>0: f.ring(.42,.5,.08+.3*e,.028,'#9a5ae8' if j%2 else '#c8a8ff',a*(1-e*.5))
    for j in range(8):
        rd=random.Random(3200+j);ang=j/8*6.283+k*2
        f.smoke(.5+math.cos(ang)*.3,.5+math.sin(ang)*.28,.09,'#4a2a6a',.55*a,seed=320+j)
    debris(f,k,3250,['#9a5ae8','#6a3a8a'],10,.55,.5,.3,0)
def solrock_beam(f,k,i): # 宇宙光束:橘黃光束柱+陽光芒碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.25))
    f.streak(.04,.5,0,.01,.78*e,.17,'#e86a2a',.75*a)
    f.streak(.04,.5,0,.01,.78*e,.09,'#ffb84d',.9*a)
    f.streak(.04,.5,0,.01,.78*e,.04,'#fff3b0',.95*a)
    for j in range(8):
        ang=j/8*6.283+k*.8
        f.shard(.72+math.cos(ang)*.17*e,.5+math.sin(ang)*.17*e,.07,ang,'#ffd94d',a)
    debris(f,k,3300,['#ffb84d','#e86a2a','#fff3b0'],16,.72,.5,.3,.12)
def dusclops_wisp(f,k,i): # 鬼火:藍紫鬼火團繞圈浮現
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(6):
        ang=j/6*6.283+k*3.2
        x,y=.5+math.cos(ang)*.3*e,.5+math.sin(ang)*.26*e
        f.flame(x,y+.05,.09,.17,'#6a5ae8' if j%2 else '#4db8e8',core='#d8f2ff',a=a,phase=j*1.7+k*6)
    f.smoke(.5,.62,.15,'#3a2a6a',.45*a,seed=34)
    debris(f,k,3400,['#6a5ae8','#4db8e8'],10,.5,.5,.32,-.05)
def lunatone_gem(f,k,i): # 力量寶石:紅粉寶石晶簇爆開
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(9):
        ang=j/9*6.283+.2
        f.shard(.5+math.cos(ang)*.2*e,.5+math.sin(ang)*.2*e,.13,ang,'#e84d6a' if j%2 else '#ff9ab0',a)
        f.shard(.5+math.cos(ang)*.2*e,.5+math.sin(ang)*.2*e,.07,ang,'#ffe0e8',.85*a)
    f.poly([(.5,.36),(.58,.5),(.5,.64),(.42,.5)],'#c81e3e',a)
    debris(f,k,3500,['#e84d6a','#ff9ab0','#fff0f4'],18,.5,.5,.36,.18)
def noctowl_wing(f,k,i): # 高速之翼:橫向風線+棕羽橫掃
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(7):
        y=.26+j*.08
        f.streak(.1+.15*e,y,-.18,.02,.62,.03,'#e8dcc8' if j%2 else '#b89878',.8*a)
    for j in range(16):
        rd=random.Random(3600+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.15+.7*t,.3+rd.random()*.4-.1*t,.06,-.4+rd.random(),' #8a6238'.strip() if j%2 else '#d8c0a0',a*(1-t*.4))
    debris(f,k,3650,['#c8a878','#8a6238'],10,.65,.5,.26,.1)
def toxel_kick(f,k,i): # 調皮踢:上踢弧+紫電弧火花
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.slash(.48,.56,.42,-.8,e,'#9a5ae8',a)
    f.slash(.48,.56,.33,-.8,e,'#e0ccff',.75*a)
    for j in range(6):
        ang=-.6+j*.35
        f.bolt(.58,.42,.58+math.cos(ang)*.3*e,.42+math.sin(ang)*.3*e,seed=i*7+j,w=.011,color='#c89aff',a=a)
    debris(f,k,3700,['#9a5ae8','#c89aff','#6a3a9a'],14,.6,.4,.28,.15)
def articuno_frost(f,k,i): # 暗黑冰霜:黑煙+深藍冰晶斜落
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(7):
        rd=random.Random(3800+j)
        f.smoke(.3+rd.random()*.45,.3+rd.random()*.4,.13,'#1a2438',.6*a,seed=380+j)
    for j in range(14):
        rd=random.Random(3850+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            x=.2+rd.random()*.55+.18*t;y=.15+rd.random()*.3+.45*t
            f.shard(x,y,.07,.7,'#8ad4f2' if j%2 else '#2a5a8a',a*(1-t*.3))
    f.ring(.55,.82,.34*e,.03,'#6ab8e8',.7*a,flat=.26)
def snorunt_chill(f,k,i): # 寒意:霜氣錐+雪花冰晶散落
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.poly([(.12,.5),(.78,.24),(.84,.5),(.78,.76)],'#bfeaff',.4*a*e)
    f.poly([(.12,.5),(.7,.34),(.74,.5),(.7,.66)],'#ffffff',.45*a*e)
    for j in range(26):
        rd=random.Random(3900+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.glow(.2+.6*t,.5+(rd.random()-.5)*.55*t+.12*t*t,.018+rd.random()*.02,'#ffffff',a*(1-t),core=.5)
    debris(f,k,3950,['#bfeaff','#ffffff','#8ad4f2'],12,.68,.5,.28,.12)
def toxtricity_sonic(f,k,i): # 音速伏特:藍音波環+電弧
    k=.04+k*.96;a=out(k)
    for j in range(4):
        t=min(1,max(0,k*1.25-j*.15));e=ease(t)
        if e>0: f.ring(.4,.5,.07+.32*e,.03,'#4db8e8' if j%2 else '#9ae0ff',a*(1-e*.45))
    for j in range(7):
        ang=j/7*6.283+.4
        f.bolt(.62,.5,.62+math.cos(ang)*.3,.5+math.sin(ang)*.3,seed=i*9+j,w=.011,color='#7ad4ff',a=a)
    debris(f,k,4000,['#4db8e8','#9ae0ff','#2a6a9a'],12,.62,.5,.3,.08)

save('chien-pao-ring',chienpao_ring,["#6ab8e8","#dff4ff","#0a2438"],'still',name='冰柱閉環',moves=['古劍豹|冰柱閉環'],scale=1.35)
save('duskull-murmur',duskull_murmur,["#9a5ae8","#e0ccff","#1a0b38"],'shot',name='囈語',moves=['夜巡靈|囈語'],scale=1.3)
save('solrock-beam',solrock_beam,["#ffb84d","#fff3b0","#381a00"],'shot',name='宇宙光束',moves=['太陽岩|宇宙光束'],scale=1.35)
save('dusclops-wisp',dusclops_wisp,["#6a5ae8","#d8f2ff","#14082a"],'shot',name='鬼火',moves=['彷徨夜靈|鬼火'],scale=1.3)
save('lunatone-gem',lunatone_gem,["#e84d6a","#ffe0e8","#380a14"],'shot',name='力量寶石',moves=['月石|力量寶石'],scale=1.3)
save('noctowl-wing',noctowl_wing,["#c8a878","#f2e2c8","#2a1c08"],'rush',name='高速之翼',moves=['貓頭夜鷹|高速之翼'],scale=1.35)
save('toxel-kick',toxel_kick,["#9a5ae8","#e0ccff","#1e0b38"],'rush',name='調皮踢',moves=['毒電嬰|調皮踢'],scale=1.25)
save('articuno-frost',articuno_frost,["#6ab8e8","#dff4ff","#0a1424"],'shot',name='暗黑冰霜',moves=['火箭隊的急凍鳥|暗黑冰霜'],scale=1.35)
save('snorunt-chill',snorunt_chill,["#8ad4f2","#ffffff","#0a2a3a"],'shot',name='寒意',moves=['雪童子|寒意'],scale=1.3)
save('toxtricity-sonic',toxtricity_sonic,["#4db8e8","#d8f2ff","#0a2438"],'shot',name='音速伏特',moves=['顫弦蠑螈|音速伏特'],scale=1.3)
