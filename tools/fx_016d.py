#!/usr/bin/env python3
# 小秘書提供：016批第4輪特效。新招牌10，白星0個，全用材質打中；禁身體部位。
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

def torchic_peck(f,k,i): # 啄:金黃三角啄擊碎片+橘羽屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(3):
        cx,cy=.34+j*.17,.5+(j-1)*.13
        f.poly([(cx+.17*e,cy),(cx-.08*e,cy-.09*e),(cx-.03*e,cy),(cx-.08*e,cy+.09*e)],'#f2b83a' if j%2 else '#e87a2a',a)
    for j in range(14):
        rd=random.Random(6100+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.3+.5*t,.35+rd.random()*.4,.055,rd.random()*6.28,'#f7c948' if j%2 else '#f28a2a',a*(1-t*.4))
    debris(f,k,6150,['#fff3b0','#f2b83a'],10,.68,.5,.26,.15)
def enamorus_love(f,k,i): # 愛之同感:粉紅愛心群爆開+緞帶弧
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    def heart(cx,cy,s,col,al):
        pts=[]
        for t in range(20):
            th=t/20*6.283
            x=16*math.sin(th)**3; y=13*math.cos(th)-5*math.cos(2*th)-2*math.cos(3*th)-math.cos(4*th)
            pts.append((cx+x*s/16,cy-y*s/16))
        f.poly(pts,col,al)
    heart(.55,.48,.3*e,'#e84a8a',a); heart(.55,.48,.19*e,'#ffb8d4',.95*a)
    for j in range(7):
        rd=random.Random(6200+j);ang=j/7*6.283;v=.34*e
        heart(.55+math.cos(ang)*v,.48+math.sin(ang)*v*.8,.09,'#f27ab0' if j%2 else '#e84a8a',a*.9)
    debris(f,k,6250,['#ffb8d4','#e84a8a'],12,.55,.5,.36,.05)
def drilbur_mud(f,k,i): # 擲泥:棕泥團拋物線砸落+泥點飛濺
    k=.04+k*.96;a=out(k)
    for j in range(6):
        rd=random.Random(6300+j);t=min(1,max(0,k*1.35-j*.11))
        if t>0:
            x=.1+.7*t;y=.78-.52*math.sin(t*3.14)+j*.025
            f.goo([(x,y,.05+rd.random()*.025)],'#8a5a34' if j%2 else '#6a4023',a)
    f.ring(.78,.8,.24*ease(min(1,k/.4)),.03,'#a87848',.8*a,flat=.25)
    debris(f,k,6350,['#8a5a34','#c8a878','#5a3418'],18,.78,.66,.3,.25)
def dipplin_syrup(f,k,i): # 蜜糖捕捉器:琥珀蜜糖滴環收緊+糖漿滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(10):
        ang=j/10*6.283+k*1.5;r=.42-.16*e
        x,y=.5+math.cos(ang)*r,.46+math.sin(ang)*r*.82
        f.goo([(x,y,.055)],'#d83a4a' if j%3==0 else '#f2a83a',a)
        f.goo([(x,y+.09*e,.028)],'#f7c948',.85*a)
    f.ring(.5,.82,.3*e,.035,'#c83a2e',.8*a,flat=.24)
    debris(f,k,6450,['#f2a83a','#d83a4a','#ffe8a8'],12,.5,.55,.3,.2)
def frillish_shadow(f,k,i): # 海之影:深藍影觸手環繞+水泡
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(5):
        ang=j/5*6.283+k*2
        f.vine((.5+math.cos(ang)*.44,.5+math.sin(ang)*.38),(.5+math.cos(ang+1.1)*.18,.5+math.sin(ang+1.1)*.15),.1,.04,'#1e3a6e' if j%2 else '#2e5a9a',a,grow=e,leaves=0)
    for j in range(16):
        rd=random.Random(6500+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.goo([(.25+rd.random()*.55,.85-.6*t,.02+rd.random()*.025)],'#bfeaff',a*(1-t*.4))
    debris(f,k,6550,['#6ab8e8','#1e3a6e'],10,.5,.5,.32,.05)
def metang_claw(f,k,i): # 金屬爪:三道銀爪弧+鋼火花
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(3):
        f.slash(.5,.38+j*.13,.42,-.55,e,'#c8d8e8' if j%2 else '#8aa8c0',a)
    debris(f,k,6650,['#ffffff','#ffd88a','#8aa8c0'],22,.62,.5,.34,.2)
def bronzor_mirror(f,k,i): # 鏡面攻擊:鏡面碎片放射+青環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(9):
        ang=j/9*6.283;v=.3*e;cx,cy=.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85
        f.poly([(cx,cy-.11*e),(cx+.07*e,cy),(cx,cy+.11*e),(cx-.07*e,cy)],'#7ac8d8' if j%2 else '#2e7a8a',a)
    f.ring(.5,.5,.2+.2*e,.028,'#bfeaff',.85*a,flat=.88)
    debris(f,k,6750,['#dffaff','#7ac8d8','#f2c84a'],14,.5,.5,.36,.08)
def beldum_crash(f,k,i): # 鐵之衝撞:鋼片衝擊環+地面塵碎石
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.ring(.55,.52,.16+.26*e,.045,'#8aa8c0',a,flat=.9)
    f.ring(.55,.84,.38*e,.035,'#a89880',.85*a,flat=.22)
    for j in range(10):
        rd=random.Random(6800+j);ang=rd.random()*6.283;v=.32*e
        f.shard(.55+math.cos(ang)*v,.52+math.sin(ang)*v*.8,.05,ang,'#c8d8e8' if j%2 else '#5a7a96',a)
    debris(f,k,6850,['#c8d8e8','#8a7a62'],16,.55,.65,.36,.28)
def haunter_poison(f,k,i): # 毒之氣息:紫毒霧團+毒泡上升
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(8):
        rd=random.Random(6900+j)
        f.smoke(.28+rd.random()*.48,.32+rd.random()*.42,.15*e+.05,'#5a3a8a' if j%2 else '#3a2456',.65*a,seed=690+j)
    for j in range(18):
        rd=random.Random(6950+j);t=(k-rd.random()*.35)/.65
        if 0<t<1: f.goo([(.25+rd.random()*.55,.88-.65*t,.022+rd.random()*.03)],'#b88ae8' if j%2 else '#7a4ab0',a*(1-t*.35))
    debris(f,k,6980,['#b88ae8','#5a3a8a'],10,.5,.5,.3,.05)
def wailmer_splash(f,k,i): # 飛濺:水花冠小水滴噴起落下+漣漪環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(34):
        rd=random.Random(7000+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=-.4-rd.random()*2.3;v=(.25+rd.random()*.3)*ease(t)
            x=.5+math.cos(ang)*v;y=.78+math.sin(ang)*v+.35*t*t
            f.goo([(x,y,.02+rd.random()*.03)],'#4a9ad8' if j%2 else '#bfeaff',a*(1-t*.35))
    f.ring(.5,.84,.36*e,.032,'#6ab8e8',.9*a,flat=.22)
    f.ring(.5,.84,.22*e,.026,'#dff4ff',.9*a,flat=.22)
    debris(f,k,7050,['#bfeaff','#4a9ad8'],8,.5,.7,.3,.25)

save('torchic-peck',torchic_peck,["#f2b83a","#fff3b0","#381c08"],'rush',name='啄',moves=['火稚雞|啄'],scale=1.25)
save('enamorus-love',enamorus_love,["#e84a8a","#ffb8d4","#380a1e"],'still',name='愛之同感',moves=['眷戀雲|愛之同感'],scale=1.35)
save('drilbur-mud',drilbur_mud,["#8a5a34","#e8c898","#241206"],'shot',name='擲泥',moves=['螺釘地鼠|擲泥'],scale=1.3)
save('dipplin-syrup',dipplin_syrup,["#f2a83a","#ffe8a8","#380a06"],'still',name='蜜糖捕捉器',moves=['裹蜜蟲|蜜糖捕捉器'],scale=1.35)
save('frillish-shadow',frillish_shadow,["#2e5a9a","#bfeaff","#060e24"],'still',name='海之影',moves=['輕飄飄|海之影'],scale=1.35)
save('metang-claw',metang_claw,["#8aa8c0","#ffffff","#101c28"],'rush',name='金屬爪',moves=['金屬怪|金屬爪','大吾的金屬怪|金屬斬'],scale=1.35)
save('bronzor-mirror',bronzor_mirror,["#2e7a8a","#dffaff","#06222a"],'still',name='鏡面攻擊',moves=['銅鏡怪|鏡面攻擊'],scale=1.35)
save('beldum-crash',beldum_crash,["#8aa8c0","#ffffff","#101c28"],'rush',name='鐵之衝撞',moves=['鐵啞鈴|鐵之衝撞'],scale=1.35)
save('haunter-poison',haunter_poison,["#7a4ab0","#e0ccff","#14082a"],'still',name='毒之氣息',moves=['鬼斯通|毒之氣息'],scale=1.35)
save('wailmer-splash',wailmer_splash,["#4a9ad8","#dff4ff","#0a2438"],'rush',name='飛濺',moves=['吼吼鯨|飛濺'],on='ground',scale=1.4)
