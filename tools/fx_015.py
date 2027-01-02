#!/usr/bin/env python3
# 小秘書提供：015批第1輪特效：重做 reuniclus-arm（凹痕震波綠凝膠碎片，無手臂）、
# leavanny-cross（兩道細長綠斬痕X全程保持+小葉片）；新招牌7；併share不加rev。
# 禁身體部位；同排法最多2。
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame, ease, sheet
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'effects')
out = lambda k: min(1, max(0, (1 - k) / .3))

def save(key, fn, colors, mode, shake=14, stop=430, name=None, moves=None, on='target', scale=1.35):
    d = os.path.join(ROOT, key); os.makedirs(d, exist_ok=True); mp = os.path.join(d, 'meta.json')
    if os.path.exists(mp):
        m = json.load(open(mp)); m['rev'] += 1
    else:
        m = {'name': name, 'rev': 1, 'moves': moves}
    m.setdefault('style', {}).update({"colors": colors, "mode": mode, "stop": stop, "shake": shake, "builtin": False})
    sheet(fn, f'{d}/hit.webp', 16, 4, 256)
    m['layers'] = [{'file': 'hit.webp', 'cell': [256, 256], 'frames': 16, 'cols': 4, 'fps': 20,
                    'blend': 'normal', 'at': 'hit', 'on': on, 'scale': scale}]
    json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'rev', m['rev'])

def reuniclus_arm(f,k,i): # 重砸凹痕+往外震波+綠凝膠碎片（無手臂）
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.35))
    # 地面凹痕：深色扁橢圓坑+亮邊
    pts=[(.5+math.cos(t)*.30*e,.72+math.sin(t)*.085*e) for t in [j/24*6.283 for j in range(25)]]
    f.poly(pts,'#1d3a24',a)
    pts2=[(.5+math.cos(t)*.21*e,.72+math.sin(t)*.058*e) for t in [j/24*6.283 for j in range(25)]]
    f.poly(pts2,'#0d2013',a)
    # 往外震波扁環
    for j in range(3):
        t=(k-j*.16)/.7
        if 0<t<1: f.ring(.5,.72,.12+.36*ease(t),.035,'#9fe8a8' if j%2 else '#58c96a',.85*a*(1-t),flat=.26)
    # 放射裂痕
    for j in range(8):
        ang=j/8*6.283+.3; r0=.1*e; r1=(.2+.18*ease(k/.5))
        f.streak(.5,.72,ang,r0,r1,.018,'#c8f2c8',.7*a)
    # 綠凝膠碎片飛散落下
    for j in range(14):
        rd=random.Random(4100+j); t=(k-rd.random()*.2)/.7
        if 0<t<1:
            ang=rd.random()*6.283; v=.36*(.4+.6*rd.random())*ease(t)
            x=.5+math.cos(ang)*v; y=.68+math.sin(ang)*v*.35-.22*t+.34*t*t
            f.goo([(x,y,.042*(1-t*.4))],'#58c96a' if j%2 else '#8fe39a',a*(1-t*.6))
    f.star(.5,.6,.16*e*(1-.4*k),'#eaffea',.85*a,n=8,seed=3)

def leavanny_cross(f,k,i): # 兩道細長綠斬痕交叉X全程保持+小葉片
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.3))
    # X 兩道細長斬痕（claw n=1 細長尖刃），全程角度不變
    for ang,col in [(-0.72,'#67c94a'),(0.72,'#3f9e2e')]:
        f.claw(.5,.5,.40*e,ang,col,a,n=1)
        f.claw(.5,.5,.40*e,ang,'#eaffc8',.55*a,n=1)
    f.star(.5,.5,.13*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=8)
    for j in range(12): # 小葉片散出
        rd=random.Random(4200+j); t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283; v=.38*(.4+.6*rd.random())*ease(t)
            f.leaf(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85+.12*t*t,.045,ang+i*.4,'#67c94a' if j%2 else '#a8e88a',a*(1-t*.5))

def nickit_fang(f,k,i): # 暗之牙：暗紫齒列咬合+黑霧
    k=.04+k*.96; a=out(k)
    for j in range(5):
        ang=j/5*6.283+.5; f.smoke(.5+math.cos(ang)*.3,.5+math.sin(ang)*.26,.13,'#241028',.7*a,seed=430+j)
    f.jaws(k,.5,.5,.32,'#e8e0f2',a,n=5)
    f.star(.5,.5,.15*ease(min(1,k/.4))*(1-.4*k),'#c89aff',.8*a,n=8,seed=5)

def helioptile_kick(f,k,i): # 電氣踢：斜向閃電劈落+撞擊星
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.45))
    x1=.18+.58*e; y1=.12+.62*e
    f.bolt(.14,.08,x1,y1,4400+i,.04,'#ffd94d',a)
    f.bolt(.14,.08,x1,y1,4500+i,.018,'#ffffff',a)
    f.bolt(.3,.06,x1-.08,y1-.05,4600+i,.025,'#ffb84d',.8*a)
    if k>.4:
        t=(k-.4)/.6; f.star(.78,.76,.24*ease(t/.3)*(1-.45*t),'#ffe98a',a,n=9,seed=6)
        f.ring(.78,.84,.08+.28*ease(t),.035,'#ffd94d',.7*a*(1-t),flat=.25)

def drowzee_gaze(f,k,i): # 不祥視線：紫同心催眠環+彎月+睡星
    k=.04+k*.96; a=out(k)
    for j in range(4):
        t=(k-j*.14)/.75
        if 0<t<1: f.ring(.5,.48,.06+.34*ease(t),.03,'#b04dff' if j%2 else '#ff8ad4',.9*a*(1-t))
    # 彎月 poly
    pts=[]
    for j in range(17):
        t=-1.2+j/16*2.4; pts.append((.5+math.cos(t)*.13,.48+math.sin(t)*.16))
    for j in range(16,-1,-1):
        t=-1.2+j/16*2.4; pts.append((.56+math.cos(t)*.11,.48+math.sin(t)*.14))
    f.poly(pts,'#ffe98a',a)
    for j in range(8):
        rd=random.Random(4700+j); t=(k-rd.random()*.3)/.65
        if 0<t<1: f.star(.18+rd.random()*.64,.16+rd.random()*.6,.04,'#e8c8ff',a*(1-t),n=5,seed=j)

def taillow_wing(f,k,i): # 翅膀攻擊：羽毛弧線橫掃左到右
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.55))
    for j in range(14):
        rd=random.Random(4800+j); u=j/13
        x=.08+.82*u*e; y=.72-.5*math.sin(u*2.6)+ (rd.random()-.5)*.14
        f.leaf(x,y,.075,-.5+u*.8,['#2a3a6a','#ffffff','#d23a2e'][j%3],a)
    f.slash(.42,.55,.4,-0.5,e,'#bcd2ff',.8*a)
    if k>.55:
        t=(k-.55)/.45; f.star(.88,.42,.2*ease(t/.3)*(1-.45*t),'#ffffff',a,n=8,seed=7)

def delcatty_kick(f,k,i): # 喵踢：紫球彈跳弧線+撞擊星
    k=.04+k*.96; a=out(k)
    for j in range(5):
        t=(k-j*.1)/.65
        if 0<t<1:
            x=.12+.72*ease(t); y=.78-.55*math.sin(t*3.14)
            f.goo([(x,y,.05)],'#9a6ac8' if j%2 else '#c8a8e8',a)
            f.ring(x,y,.055,.016,'#e8d8ff',.7*a)
    if k>.5:
        t=(k-.5)/.5; f.star(.86,.72,.22*ease(t/.3)*(1-.45*t),'#f2e2ff',a,n=9,seed=9)
        f.ring(.86,.82,.08+.26*ease(t),.035,'#c8a8e8',.7*a*(1-t),flat=.25)

def tadbulb_orb(f,k,i): # 電球：黃電球飛右+電弧環繞
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.6))
    x=.16+.62*e; y=.5-.12*math.sin(e*3.14)
    f.goo([(x,y,.13)],'#ffd94d',a); f.goo([(x-.04,y-.04,.07)],'#fff3b0',a)
    f.ring(x,y,.17,.025,'#ffb84d',.85*a)
    for j in range(5):
        ang=j/5*6.283+i*.7
        f.bolt(x+math.cos(ang)*.14,y+math.sin(ang)*.14,x+math.cos(ang)*.26,y+math.sin(ang)*.26,4900+j*13+i,.022,'#ffd94d',a)
    f.streak(x-.16,y,0,.01,.2,.04,'#ffe98a',.6*a)
    if k>.65:
        t=(k-.65)/.35; f.star(.82,.5,.2*ease(t/.4)*(1-.4*t),'#ffffff',a,n=8,seed=11)

def heliolisk_charge(f,k,i): # 拋物面充電：拋物線電弧+地面充電環
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.55))
    pts=[]
    for j in range(13):
        u=j/12*e; pts.append((.1+.8*u,.82-.68*4*u*(1-u)))
    for j in range(len(pts)-1):
        f.bolt(pts[j][0],pts[j][1],pts[j+1][0],pts[j+1][1],5000+j*7+i,.032,'#ffd94d',a)
    for j in range(6): # 沿拋物線的電球
        u=j/5*e; x=.1+.8*u; y=.82-.68*4*u*(1-u)
        f.goo([(x,y,.035)],'#ffe98a',a)
    for j in range(3):
        t=(k-j*.15)/.7
        if 0<t<1: f.ring(.5,.86,.1+.34*ease(t),.032,'#ffb84d',.8*a*(1-t),flat=.22)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('reuniclus-arm',reuniclus_arm,['#58c96a','#c8f2c8','#14401e'],'rush',shake=16,stop=460,on='ground',scale=1.3)
    save2('leavanny-cross',leavanny_cross,['#4fae35','#eaffc8','#12300c'],'rush',scale=1.25)
    save2('nickit-fang',nickit_fang,['#8a4dff','#e8d8ff','#160826'],'rush',name='暗之牙',moves=['偷兒狐|暗之牙'],scale=1.25)
    save2('helioptile-kick',helioptile_kick,['#ffd94d','#ffffff','#4a3600'],'rush',name='電氣踢',moves=['傘電蜥|電氣踢'],scale=1.3)
    save2('drowzee-gaze',drowzee_gaze,['#b04dff','#ffe98a','#24083a'],'still',name='不祥視線',moves=['催眠貘|不祥視線'],scale=1.3)
    save2('taillow-wing',taillow_wing,['#5a7ad2','#ffffff','#101a38'],'rush',name='翅膀攻擊',moves=['傲骨燕|翅膀攻擊'],scale=1.3)
    save2('delcatty-kick',delcatty_kick,['#9a6ac8','#f2e2ff','#2a1440'],'rush',name='喵踢',moves=['優雅貓|喵踢'],scale=1.3)
    save2('tadbulb-orb',tadbulb_orb,['#ffd94d','#ffffff','#4a3600'],'shot',name='電球',moves=['光蚪仔|電球'],scale=1.3)
    save2('heliolisk-charge',heliolisk_charge,['#ffd94d','#fff3b0','#4a3600'],'still',name='拋物面充電',moves=['光電傘蜥|拋物面充電'],on='ground',scale=1.35)
    for key,add in ([] if W else [('share-bite',['偶叫獒|咬住']),
                     ('share-leaf',['偽螳草|切']),
                     ('share-water',['傑尼龜|泡沫','傑尼龜|噴水攻擊']),
                     ('share-impact',['偷兒狐|後踢','傘電蜥|突擊','偽螳草|突擊'])]):
        mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves',len(m['moves']),'rev',m['rev'])
