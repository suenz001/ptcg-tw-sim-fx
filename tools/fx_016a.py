#!/usr/bin/env python3
# 小秘書提供：016批第1輪特效。重做6照回饋＋新招牌9。白星0個，全用材質打中；禁身體部位。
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

# ── 重做6 ──
def cubone_bone(f,k,i): # 揮弧+撞擊碎屑，不畫骨頭
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.slash(.5,.5,.42,2.2, e,'#d8c8a8',a)
    f.slash(.5,.5,.34,2.2, e,'#fff6e0',.7*a)
    debris(f,k,1100,['#c8b088','#8a6a42','#e8dcc0'],20,.58,.45)
    f.smoke(.55,.68,.14,'#a89070',.45*a,seed=11)
    f.ring(.55,.5,.3*e,.025,'#d8c8a8',.6*a)
def tapu_log(f,k,i): # 上砸衝擊+樹皮碎片+葉，不畫木頭
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(7): # 下砸的直線衝擊
        x=.28+j*.075
        f.streak(x,.3,math.pi/2,.02,.42*e,.06,'#8a6238' if j%3==0 else '#7ac86a',.85*a)
    f.ring(.5,.82,.4*e,.04,'#5db85a',.85*a,flat=.26)
    f.ring(.5,.82,.26*e,.03,'#a8e0a0',.7*a,flat=.26)
    debris(f,k,1200,['#6a4a2a','#8a6238','#4a7a3a'],22,.5,.72,.4,.15)
    for j in range(12):
        rd=random.Random(1250+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.leaf(.5+(rd.random()-.5)*.7*ease(t),.78-.35*t+.3*t*t,.05,rd.random()*3,'#5db85a',a*(1-t*.4))
def amaura_wind(f,k,i): # 斜風邊緣淡出+雪
    k=.04+k*.96;a=out(k)
    for j in range(9):
        y=.18+j*.08; x=.12+ .25*ease(min(1,k/.5)) + (j%3)*.04
        f.streak(x,y,-.32,.02,.5,.028,'#bfeaff' if j%2 else '#ffffff',.75*a*(1-j*.05))
    for j in range(26):
        rd=random.Random(1300+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.glow(.15+.65*t,.2+rd.random()*.6-.18*t,.02+rd.random()*.018,'#ffffff',a*(1-t),core=.5)
    debris(f,k,1350,['#a8dcf2','#ffffff'],10,.6,.5,.3,.1)
def aurorus_aurora(f,k,i): # 斜極光垂幕邊緣淡出+雪
    k=.04+k*.96;a=out(k)
    cols=['#8affc8','#5ae8b0','#ff9ad4','#8ad4f2']
    for j in range(8):
        x=.16+j*.09
        f.streak(x,.1,.42,.02,.62,.05,cols[j%4],.55*a)
        f.streak(x+.03,.1,.42,.02,.5,.02,'#ffffff',.35*a)
    for j in range(22):
        rd=random.Random(1400+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.glow(.2+rd.random()*.6,.15+.65*t,.018+rd.random()*.016,'#ffffff',a*(1-t),core=.5)
def heliolisk_charge(f,k,i): # 電流纏身再外放
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(6): # 纏繞的電弧環
        ang=j*1.05+k*2
        x1,y1=.5+math.cos(ang)*.26,.5+math.sin(ang)*.3
        x2,y2=.5+math.cos(ang+1.6)*.26,.5+math.sin(ang+1.6)*.3
        f.bolt(x1,y1,x2,y2,seed=i*10+j,w=.012,color='#ffd94d',a=a)
    for j in range(8): # 外放
        ang=j/8*6.283+.4
        f.bolt(.5+math.cos(ang)*.2*e,.5+math.sin(ang)*.22*e,.5+math.cos(ang)*.44*e,.5+math.sin(ang)*.44*e,seed=i*20+j+3,w=.01,color='#fff3b0',a=.9*a)
    f.glow(.5,.5,.2*e,'#ffd94d',.7*a)
    f.ring(.5,.86,.32*e,.028,'#ffd94d',.6*a,flat=.26)
def delcatty_kick(f,k,i): # 上踢弧+撞擊碎屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.slash(.48,.55,.44,-.7,e,'#9a6ac8',a)
    f.slash(.48,.55,.35,-.7,e,'#f2e2ff',.7*a)
    debris(f,k,1500,['#9a6ac8','#c8a8e8','#6a4a9a'],18,.58,.38)
    f.ring(.58,.4,.24*e,.025,'#c8a8e8',.65*a)
    f.smoke(.45,.75,.12,'#8a7aa8',.4*a,seed=15)

# ── 新招牌9 ──
def dunsparce_dig(f,k,i): # 挖洞:土塊噴起+地面裂環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.ring(.5,.84,.38*e,.04,'#a87848',.85*a,flat=.26)
    for j in range(24):
        rd=random.Random(2100+j);t=(k-rd.random()*.12)/.55
        if 0<t<1:
            ang=-math.pi/2+(rd.random()-.5)*1.6;v=.42*ease(t)
            f.shard(.5+math.cos(ang)*v,.82+math.sin(ang)*v+.45*t*t,.03+rd.random()*.035,ang,['#8a6238','#c8a068','#6a4a2a'][j%3],a*(1-t*.4))
    f.smoke(.5,.8,.16,'#a89070',.5*a,seed=21)
def drakloak_head(f,k,i): # 龍之頭擊:深藍三角頭冠形衝擊+粉紅紋碎片(形狀非身體)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    cx=.28+.3*e
    f.poly([(cx-.24,.28),(cx+.3,.5),(cx-.24,.72),(cx-.12,.5)],'#2a3a4a',a)
    f.poly([(cx-.18,.36),(cx+.16,.5),(cx-.18,.64),(cx-.08,.5)],'#3d7a8a',.9*a)
    for j in range(3):
        f.poly([(cx-.2+j*.09,.34),(cx-.14+j*.09,.42),(cx-.08+j*.09,.34)],'#e85a7a',a)
    debris(f,k,2200,['#e85a7a','#7ac8d8','#2a3a4a'],14,.68,.5,.28,.1)
    f.ring(.68,.5,.26*e,.025,'#7ac8d8',.6*a)
def dreepy_grudge(f,k,i): # 咒怨一下:紫黑煙團+暗碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(9):
        rd=random.Random(2300+j);ang=j/9*6.283+k*1.5
        f.smoke(.5+math.cos(ang)*.26*e,.5+math.sin(ang)*.26*e,.11,'#4a2a6a' if j%2 else '#6a3a8a',.75*a,seed=230+j)
    f.glow(.5,.5,.16*e,'#9a5ae8',.8*a)
    debris(f,k,2350,['#6a3a8a','#2a1a3a'],12,.5,.5,.34,0)
def psyduck_headache(f,k,i): # 衝撞:頭痛念力環+水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(3):
        f.ring(.52,.46,(.14+j*.11)*e,.03,'#ffd94d' if j%2 else '#fff3b0',.8*a)
    debris(f,k,2400,['#ffd94d','#e8b83a'],12,.58,.46,.3,.15)
    for j in range(16):
        rd=random.Random(2450+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.goo([(.35+rd.random()*.4,.3+rd.random()*.45+.2*t*t,.02)],'#8ad4f2',a*(1-t*.4))
def rotomfan_land(f,k,i): # 突擊著地:斜下風柱+塵葉地面環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(8):
        f.streak(.18+j*.05,.12,.95,.02,.55*e,.03,'#ffd9a8' if j%2 else '#ffffff',.7*a)
    f.ring(.55,.84,.4*e,.04,'#e88a3a',.85*a,flat=.26)
    debris(f,k,2500,['#c8a068','#8a6238'],16,.55,.76,.38,.12)
    for j in range(10):
        rd=random.Random(2550+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.leaf(.55+(rd.random()-.5)*.65*ease(t),.8-.3*t+.28*t*t,.045,rd.random()*3,'#a8c86a',a*(1-t*.4))
def hoothoot_triple(f,k,i): # 三次撞:三道撞擊弧依序+羽毛
    k=.04+k*.96;a=out(k)
    for j in range(3):
        t=min(1,max(0,(k-j*.13)/.25));e=ease(t)
        if e>0: f.slash(.34+j*.16,.5,.3,1.9,e,'#c8a878' if j%2 else '#f2e2c8',a)
    for j in range(14):
        rd=random.Random(2600+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.3+rd.random()*.45,.3+rd.random()*.4+.15*t,.05,rd.random()*3,'#e8dcc8' if j%2 else '#a88868',a*(1-t*.4))
    debris(f,k,2650,['#c8a878','#8a6a42'],10,.62,.5,.26,.15)
def meganium_solar(f,k,i): # 日光束:黃綠光束柱+葉
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.25))
    f.streak(.05,.5,0,.01,.75*e,.16,'#a8e85a',.75*a)
    f.streak(.05,.5,0,.01,.75*e,.08,'#fff3b0',.9*a)
    f.streak(.05,.5,0,.01,.75*e,.035,'#ffffff',.95*a)
    f.glow(.72,.5,.24*e,'#d8f28a',.9*a)
    for j in range(14):
        rd=random.Random(2700+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.leaf(.45+rd.random()*.45,.3+rd.random()*.4,.05,rd.random()*3,'#5db85a',a*(1-t*.4))
def bayleef_dance(f,k,i): # 綠葉舞步:葉片旋渦
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(18):
        rd=random.Random(2800+j);ang=j/18*6.283+k*4.5;r=.34*e*(.6+.4*rd.random())
        f.leaf(.5+math.cos(ang)*r,.5+math.sin(ang)*r*.85,.06,ang+1.2,'#5db85a' if j%3 else '#a8e0a0',a)
    f.ring(.5,.84,.3*e,.028,'#5db85a',.6*a,flat=.26)
    f.glow(.5,.5,.14*e,'#c8f2a8',.7*a)
def chikorita_seed(f,k,i): # 種子炸彈:種子形爆開+綠碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(16):
        rd=random.Random(2900+j);ang=j/16*6.283;v=.36*ease(min(1,k/.55))
        f.leaf(.5+math.cos(ang)*v,.5+math.sin(ang)*v,.055,ang,'#8a6238' if j%3==0 else '#7ac86a',a)
    f.goo([(.5,.5,.09*(1-.5*k))],'#a87848',a)
    debris(f,k,2950,['#5db85a','#c8a068'],14,.5,.5,.36,.2)
    f.ring(.5,.5,.3*e,.028,'#a8e0a0',.65*a)

save('cubone-bone',cubone_bone,["#d8c8a8","#fff6e0","#2a1c08"],'shot')
save('tapu-bulu-log',tapu_log,["#5db85a","#a8e0a0","#0a2008"],'rush',on='ground',scale=1.4)
save('amaura-wind',amaura_wind,["#8ad4f2","#ffffff","#0a2a3a"],'shot')
save('aurorus-aurora',aurorus_aurora,["#8affc8","#ff9ad4","#0a2a24"],'still',scale=1.25)
save('heliolisk-charge',heliolisk_charge,["#ffd94d","#fff3b0","#4a3600"],'still',on='target',scale=1.3)
save('delcatty-kick',delcatty_kick,["#9a6ac8","#f2e2ff","#2a1440"],'rush',scale=1.3)
save('dunsparce-dig',dunsparce_dig,["#a87848","#e8d0a8","#2a1c08"],'rush',name='挖洞',moves=['土龍弟弟|挖洞'],on='ground',scale=1.35)
save('drakloak-head',drakloak_head,["#3d7a8a","#bfeaff","#0a1c2a"],'rush',name='龍之頭擊',moves=['多龍奇|龍之頭擊'],scale=1.3)
save('dreepy-grudge',dreepy_grudge,["#6a3a8a","#c8a8ff","#14082a"],'shot',name='咒怨一下',moves=['多龍梅西亞|咒怨一下'],scale=1.25)
save('psyduck-headache',psyduck_headache,["#ffd94d","#fff3b0","#4a3600"],'rush',name='衝撞',moves=['可達鴨|衝撞'],scale=1.3)
save('rotom-fan-land',rotomfan_land,["#e88a3a","#ffd9a8","#3a1c08"],'rush',name='突擊著地',moves=['旋轉洛托姆|突擊著地'],on='ground',scale=1.35)
save('hoothoot-triple',hoothoot_triple,["#c8a878","#f2e2c8","#2a1c08"],'rush',name='三次撞',moves=['咕咕|三次撞'],scale=1.3)
save('meganium-solar',meganium_solar,["#a8e85a","#fff3b0","#1a2a08"],'shot',name='日光束',moves=['大竺葵|日光束'],scale=1.4)
save('bayleef-dance',bayleef_dance,["#5db85a","#c8f2a8","#0a2008"],'still',name='綠葉舞步',moves=['月桂葉|綠葉舞步'],scale=1.3)
save('chikorita-seed',chikorita_seed,["#7ac86a","#e8f2c8","#1a2a08"],'shot',name='種子炸彈',moves=['菊草葉|種子炸彈'],scale=1.3)
