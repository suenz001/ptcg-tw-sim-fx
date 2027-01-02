#!/usr/bin/env python3
# 小秘書提供：016批第3輪特效。新招牌10，白星0個，全用材質打中；禁身體部位。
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

def dusknoir_shadow(f,k,i): # 影子束縛:暗紫影藤環繞收緊+暗煙
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(3):
        f.ring(.5,.5,.4-.13*e+j*.07,.035,'#3a2a5e' if j%2 else '#6a4a9a',a,flat=.82)
    for j in range(4):
        ang=j/4*6.283+k*2.5
        f.vine((.5+math.cos(ang)*.42,.5+math.sin(ang)*.36),(.5+math.cos(ang+1.2)*.2,.5+math.sin(ang+1.2)*.17),.12,.035,'#2a1a44',a,grow=e,leaves=0)
    for j in range(6): f.smoke(.3+j*.08,.72,.1,'#241638',.55*a,seed=410+j)
    debris(f,k,4100,['#6a4a9a','#3a2a5e'],10,.5,.5,.3,0)
def chiyu_melt(f,k,i): # 大地熔化:地面熔岩裂縫+火舌柱竄起+熔岩滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.ring(.5,.84,.4*e,.04,'#e85a1e',.85*a,flat=.22)
    f.ring(.5,.84,.26*e,.03,'#ffb84d',.9*a,flat=.22)
    for j in range(5):
        x=.22+j*.14
        f.flame(x,.84,.11,.34*e,'#e85a1e' if j%2 else '#f28a2a',core='#fff3b0',a=a,phase=j*1.9+k*7)
    debris(f,k,4200,['#ffb84d','#e85a1e','#7a2a0e'],18,.5,.7,.36,.18)
def applin_roll(f,k,i): # 滾動衝撞:滾動弧線塵土+葉片爆開+蘋果籽碎屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(3):
        f.ring(.3+j*.2,.78,.16*e,.028,'#c8a878',.7*a,flat=.3)
    for j in range(16):
        rd=random.Random(4300+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.2+.6*t,.65-rd.random()*.45*t,.065,rd.random()*6.28,'#5db85a' if j%2 else '#a8e08a',a*(1-t*.4))
    debris(f,k,4350,['#d83a4a','#8a5a2a','#5db85a'],14,.62,.55,.3,.2)
def passimian_throw(f,k,i): # 聯合投擲:多顆綠果實拋物線砸落爆開
    k=.04+k*.96;a=out(k)
    for j in range(5):
        rd=random.Random(4400+j);t=min(1,max(0,k*1.3-j*.12))
        if t>0:
            x=.12+.68*t;y=.75-.55*math.sin(t*3.14)+j*.03
            f.goo([(x,y,.055)],'#7ab84a' if j%2 else '#a8d45a',a)
            f.leaf(x,y-.06,.045,-.6,'#3a7a2a',a)
    debris(f,k,4450,['#a8d45a','#7ab84a','#e8f2b0'],16,.78,.62,.26,.15)
def flutter_calamity(f,k,i): # 飛來橫禍:暗青紫彎月斜落+暗煙+粉羽屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    cx,cy=.72-.22*e,.3+.25*e
    f.poly([(cx+.14,cy-.2),(cx-.05,cy),(cx+.14,cy+.2),(cx+.02,cy)],'#7a4a9a',a)
    f.poly([(cx+.1,cy-.14),(cx-.01,cy),(cx+.1,cy+.14),(cx+.02,cy)],'#c89aff',.85*a)
    for j in range(7):
        rd=random.Random(4500+j)
        f.smoke(.25+rd.random()*.5,.3+rd.random()*.45,.12,'#1e3a44',.55*a,seed=450+j)
    debris(f,k,4550,['#e88ac8','#7a4a9a','#2a6a7a'],14,.55,.5,.34,.12)
def buneary_bounce(f,k,i): # 跳接:彈跳弧塵環+奶油絨毛團散開
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(3):
        f.ring(.25+j*.25,.8,.15*e,.026,'#d8c0a0',.75*a,flat=.28)
    for j in range(10):
        rd=random.Random(4600+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=rd.random()*6.283;v=.3*ease(t)
            f.goo([(.58+math.cos(ang)*v,.5+math.sin(ang)*v*.75,.045+rd.random()*.03)],'#f2e2c8' if j%2 else '#d8b898',a*(1-t*.5))
    debris(f,k,4650,['#b88868','#f2e2c8'],10,.58,.6,.28,.2)
def patrat_bite(f,k,i): # 咬住:齒列咬合+棕毛屑
    k=.04+k*.96;a=out(k)
    f.jaws(k,.55,.5,.42,'#f4f1ea',a,n=5)
    debris(f,k,4700,['#a87848','#d8b898','#7a4a28'],14,.55,.5,.32,.18)
def celebi_blade(f,k,i): # 日光刀:黃綠光刃斜斬+葉片散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.slash(.5,.5,.4,-.7,e,'#a8e05a',a)
    f.slash(.5,.5,.31,-.7,e,'#fff8b0',.9*a)
    for j in range(14):
        rd=random.Random(4800+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.25+.55*t,.75-.5*t+(rd.random()-.5)*.25,.06,rd.random()*6.28,'#5db85a' if j%2 else '#c8f2a8',a*(1-t*.4))
    debris(f,k,4850,['#fff8b0','#a8e05a'],10,.6,.45,.28,.1)
def victini_vflame(f,k,i): # V型火焰:兩道火舌成V形炸開+餘燼
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for sgn in (-1,1):
        for j in range(4):
            t=j/3
            f.flame(.5+sgn*.3*t*e,.78-.48*t*e,.13-.05*t,.3*e,'#f28a2a' if j%2 else '#e85a1e',core='#fff3b0',a=a,phase=sgn*j*1.7+k*7)
    debris(f,k,4900,['#ffb84d','#e85a1e','#fff3b0'],18,.5,.5,.36,.12)
def staryu_gun(f,k,i): # 水槍:小水滴束噴右+水花散(不用粗水柱)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(30):
        rd=random.Random(5000+j);t=(k-rd.random()*.35)/.65
        if 0<t<1:
            x=.1+.72*t;y=.5+(rd.random()-.5)*.5*t+.18*t*t
            f.goo([(x,y,.022+rd.random()*.028)],'#6ab8e8' if j%2 else '#bfeaff',a*(1-t*.35))
    for j in range(10):
        rd=random.Random(5050+j);ang=rd.random()*6.283;v=.2*e
        f.goo([(.78+math.cos(ang)*v,.55+math.sin(ang)*v*.8,.03)],'#dff4ff',.9*a)
    debris(f,k,5080,['#bfeaff','#6ab8e8'],8,.75,.55,.22,.2)

save('dusknoir-shadow',dusknoir_shadow,["#6a4a9a","#c8a8ff","#14082a"],'still',name='影子束縛',moves=['黑夜魔靈|影子束縛'],scale=1.35)
save('chi-yu-melt',chiyu_melt,["#f28a2a","#fff3b0","#38140a"],'still',name='大地熔化',moves=['古玉魚|大地熔化'],on='ground',scale=1.4)
save('applin-roll',applin_roll,["#5db85a","#c8f2a8","#1a2a0a"],'rush',name='滾動衝撞',moves=['啃果蟲|滾動衝撞'],scale=1.3)
save('passimian-throw',passimian_throw,["#7ab84a","#e8f2b0","#1a2a0a"],'shot',name='聯合投擲',moves=['投擲猴|聯合投擲'],scale=1.35)
save('flutter-mane-calamity',flutter_calamity,["#7a4a9a","#e8ccff","#0a1a22"],'shot',name='飛來橫禍',moves=['振翼髮|飛來橫禍'],scale=1.35)
save('buneary-bounce',buneary_bounce,["#d8b898","#fff2dc","#2a1a0e"],'rush',name='跳接',moves=['捲捲耳|跳接'],scale=1.25)
save('patrat-bite',patrat_bite,["#a87848","#f2e2c8","#2a1808"],'rush',name='咬住',moves=['探探鼠|咬住'],scale=1.3)
save('celebi-blade',celebi_blade,["#a8e05a","#fff8b0","#1a2a0a"],'rush',name='日光刀',moves=['時拉比|日光刀'],scale=1.35)
save('victini-vflame',victini_vflame,["#f28a2a","#fff3b0","#38140a"],'shot',name='V型火焰',moves=['比克提尼|V型火焰'],scale=1.35)
save('staryu-gun',staryu_gun,["#6ab8e8","#dff4ff","#0a2438"],'shot',name='水槍',moves=['海星星|水槍'],scale=1.3)
