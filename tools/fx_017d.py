#!/usr/bin/env python3
# 小秘書提供：017批第4輪特效。新招牌10，白星0個，全用材質打中；禁身體部位；水招優先share。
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
def leaves(f,k,seed,colors,n=12,cx=.5,cy=.5):
    a=out(k)
    for j in range(n):
        rd=random.Random(seed+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=rd.random()*6.283;v=.36*ease(t)
            f.leaf(cx+math.cos(ang)*v,cy+math.sin(ang)*v*.75+.15*t*t,.05+rd.random()*.03,ang+t*3,colors[j%len(colors)],a*(1-t*.4))

def gible_rock(f,k,i): # 岩石投擲:岩塊砸落+碎石塵
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j,(x,y,w,h) in enumerate([(.38,.86,.3,.42),(.58,.88,.36,.52),(.76,.86,.26,.36)]):
        f.rock(x,y,w,h*e,'#8a6a4a',a,seed=14200+j,lean=.12)
    f.smoke(.55,.8,.16*e,'#a88a6a',a*.55,seed=14250)
    debris(f,k,14280,['#8a6a4a','#c8a87a','#5a4630'],20,.58,.55,.36,.28)
def gabite_cut(f,k,i): # 龍切:青紫雙斬弧交叉+鱗片碎
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.slash(.48,.48,.38,-.65,e,'#3aa8c8',a); f.slash(.55,.55,.34,.75,e,'#7a4ac8',a)
    debris(f,k,14350,['#3aa8c8','#bfe8ff','#4a3a8a'],16,.58,.5,.34,.12)
def roselia_sting(f,k,i): # 針刺:綠尖刺斜刺列+紅藍花瓣
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(5):
        x=.24+j*.13*e;y=.72-j*.11*e
        f.shard(x,y,.11,-.7,'#2a9a4a' if j%2 else '#7ad88a',a)
    leaves(f,k,14450,['#e84a6a','#3a8ae8','#5ac86a'],12,.58,.45)
def roserade_dance(f,k,i): # 綠葉舞步:葉旋渦環+紅藍瓣舞
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(14):
        ang=j*6.283/14+k*5;v=.34*e
        f.leaf(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.82,.065,ang+1.57,['#2a9a4a','#e84a6a','#3a8ae8'][j%3],a)
    f.ring(.5,.5,.16+.2*e,.025,'#a8e8a8',a,flat=.9)
def spiritomb_curse(f,k,i): # 激怒咒詛:紫咒煙旋+綠光珠環收縮
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    f.smoke(.5,.52,.2*e,'#3a1a4a',a*.7,seed=14550)
    for j in range(10):
        ang=j*6.283/10+k*3;v=.36-.13*e
        f.goo([(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85,.032)],'#8ae84a' if j%2 else '#c8ff8a',a)
    f.ring(.5,.5,.3-.08*e,.022,'#b86ae8',a,flat=.92)
def yanma_wing(f,k,i): # 銳利羽:白綠刃羽斜掃+風線
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    for j in range(4):
        f.leaf(.3+j*.13*e,.68-j*.12*e,.13,-.65,'#eaf6ff' if j%2 else '#8ad88a',a)
    for j in range(3): f.slash(.45+j*.08,.55,.32,-.5,e,'#c8e8d8',a*.8)
    debris(f,k,14650,['#eaf6ff','#e87a2a'],10,.6,.45,.3,.05)
def goldeen_pierce(f,k,i): # 突刺:水尖錐束+水滴水花(不畫角)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(4):
        f.shard(.3+j*.15*e,.5+(j-1.5)*.07,.1,0,'#5ab8e8' if j%2 else '#bfe6ff',a)
    for j in range(9):
        ang=3.4+j*.32;v=.34*e
        f.goo([(.62+math.cos(ang)*v,.55+math.sin(ang)*v*.7,.03)],'#bfe6ff' if j%2 else '#5ab8e8',a)
    f.ring(.62,.72,.12+.24*e,.03,'#8ad0f2',a,flat=.28)
def smoliv_bump(f,k,i): # 衝撞:橄欖油滴爆+葉片震環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(9):
        ang=j*6.283/9;v=.3*e
        f.goo([(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.8,.034)],'#d8e84a' if j%2 else '#8ac83a',a)
    f.ring(.5,.5,.14+.24*e,.032,'#a8d85a',a,flat=.9)
    leaves(f,k,14750,['#5ac86a','#c8e88a'],10,.55,.5)
def dratini_head(f,k,i): # 頭錘:藍龍氣弧+鱗片碎+水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.slash(.52,.5,.38,-.35,e,'#5a9ae8',a); f.slash(.45,.58,.3,.55,e,'#bfe0ff',a)
    debris(f,k,14850,['#5a9ae8','#d8ecff','#7a5ac8'],16,.58,.5,.34,.18)
def smoochum_kiss(f,k,i): # 樂呵呵之吻:粉愛心群+音符光點
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.38))
    for j in range(8):
        rd=random.Random(14900+j);ang=j*6.283/8;v=.32*e;x=.5+math.cos(ang)*v;y=.5+math.sin(ang)*v*.8;s=.045
        f.poly([(x,y+s),(x-s,y-s*.2),(x-s*.45,y-s),(x,y-s*.35),(x+s*.45,y-s),(x+s,y-s*.2)],'#e84a8a' if j%2 else '#ffb8d8',a)
    debris(f,k,14980,['#ffe89a','#ffb8d8'],12,.55,.45,.32,-.1)

save('gible-rock',gible_rock,['#b87a3a','#ffe0b8','#3a2410'],'shot',name='岩石投擲',moves=['竹蘭的圓陸鯊|岩石投擲'])
save('gabite-cut',gabite_cut,['#3aa8c8','#bfe8ff','#1a2a4a'],'rush',name='龍切',moves=['竹蘭的尖牙陸鯊|龍切'])
save('roselia-sting',roselia_sting,['#2a9a4a','#c8ffd8','#0a2a12'],'rush',name='針刺',moves=['竹蘭的毒薔薇|針刺'])
save('roserade-dance',roserade_dance,['#2a9a4a','#ffd8e8','#0a2a12'],'still',name='綠葉舞步',moves=['竹蘭的羅絲雷朵|綠葉舞步'])
save('spiritomb-curse',spiritomb_curse,['#8a3ac8','#c8ff8a','#1a0a2a'],'still',name='激怒咒詛',moves=['竹蘭的花岩怪|激怒咒詛'])
save('yanma-wing',yanma_wing,['#5ac86a','#eaf6ff','#123a1a'],'rush',name='銳利羽',moves=['蜻蜻蜓|銳利羽','蜻蜻蜓|靜默之翼'])
save('goldeen-pierce',goldeen_pierce,['#5ab8e8','#eaf6ff','#123a5a'],'rush',name='突刺',moves=['角金魚|突刺'])
save('smoliv-bump',smoliv_bump,['#8ac83a','#f2ffb8','#2a3a0a'],'rush',name='衝撞',moves=['迷你芙|衝撞'])
save('dratini-head',dratini_head,['#5a9ae8','#d8ecff','#1a2a5a'],'rush',name='頭錘',moves=['迷你龍|頭錘'])
save('smoochum-kiss',smoochum_kiss,['#e84a8a','#ffe8f2','#5a1230'],'still',name='樂呵呵之吻',moves=['迷唇娃|樂呵呵之吻'])

SHARE={'share-dragon':['圓陸鯊|龍之波動','尖牙陸鯊|龍之波動'],
'bayleef-dance':['毒薔薇|綠葉舞步'],
'share-leaf':['羅絲雷朵|束縛'],
'share-impact':['花岩怪|崩山','蜻蜻蜓|衝撞'],
'share-ghost':['花岩怪|魂之末'],
'braviary-wind':['蜻蜻蜓|吹飛','蜻蜻蜓|起風'],
'share-water':['角金魚|潮旋'],
'ralts-call':['謎擬Q|呼朋引伴'],
'share-claw-dark':['謎擬Q|抓']}
if len(sys.argv)<=1:
    for key,moves in SHARE.items():
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp));added=[]
        for mv in moves:
            if mv not in m['moves']: m['moves'].append(mv);added.append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'+share',added)
