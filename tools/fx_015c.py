#!/usr/bin/env python3
# 小秘書提供：015批第3輪特效。禁身體部位；同排法最多2；水招先share-water/小水滴不畫粗條。
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame, ease, sheet
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','effects')
out=lambda k:min(1,max(0,(1-k)/.3))
def save(key,fn,colors,mode,shake=14,stop=430,name=None,moves=None,on='target',scale=1.35):
    d=os.path.join(ROOT,key);os.makedirs(d,exist_ok=True);mp=os.path.join(d,'meta.json')
    if os.path.exists(mp):
        m=json.load(open(mp));m['rev']+=1
    else: m={'name':name,'rev':1,'moves':moves}
    m.setdefault('style',{}).update({"colors":colors,"mode":mode,"stop":stop,"shake":shake,"builtin":False})
    sheet(fn,f'{d}/hit.webp',16,4,256)
    m['layers']=[{'file':'hit.webp','cell':[256,256],'frames':16,'cols':4,'fps':20,'blend':'normal','at':'hit','on':on,'scale':scale}]
    json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'rev',m['rev'])

def glalie_head(f,k,i): # 瘋狂頭:冰晶環爆+撞擊星+冰屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(10):
        ang=j/10*6.283;f.shard(.5+math.cos(ang)*.3*e,.5+math.sin(ang)*.3*e,.09,ang,'#bfeaff' if j%2 else '#6ac8ee',a)
    f.ring(.5,.5,.34*e,.035,'#ffffff',.85*a)
    f.star(.5,.5,.24*e*(1-.35*k),'#ffffff',.95*a,n=9,seed=31)
    for j in range(16):
        rd=random.Random(7100+j);t=(k-rd.random()*.2)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.42*ease(t)
            f.star(.5+math.cos(ang)*v,.5+math.sin(ang)*v+.08*t*t,.03,'#d8f4ff',a*(1-t),n=6,seed=j)

def panpour_call(f,k,i): # 呼喚:聲波同心弧向右+小水滴升起
    k=.04+k*.96;a=out(k)
    for j in range(4):
        t=(k-j*.14)/.65
        if 0<t<1: f.ring(.22+.25*ease(t),.5,.08+.3*ease(t),.028,'#7ac8ee' if j%2 else '#c8ecff',a*(1-t*.6),flat=.8)
    for j in range(12):
        rd=random.Random(7200+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.goo([(.3+rd.random()*.5,.85-.55*ease(t),.028)],'#7ac8ee',a*(1-t*.5))
    f.star(.72,.5,.13*ease(min(1,k/.4))*(1-.4*k),'#ffffff',.8*a,n=7,seed=32)

def simipour_slap(f,k,i): # 重摑:扇形水花潑向右+撞擊星(無手)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(22):
        rd=random.Random(7300+j);ang=-.85+j/21*1.7;v=(.18+rd.random()*.28)*e
        x=.3+math.cos(ang)*v;y=.5+math.sin(ang)*v+.12*k*k
        f.goo([(x,y,.032+rd.random()*.02)],'#6ac0ee' if j%2 else '#c8ecff',a)
    for j,ang in enumerate([-.6,0,.6]):
        f.slash(.48,.5,.34,ang,e,'#ffffff',.55*a)
    f.star(.62,.5,.2*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=33)

def beartic_headbutt(f,k,i): # 連續頭錘:三下冰撞擊星依序右移+冰屑
    k=.04+k*.96;a=out(k)
    for j in range(3):
        t=(k-j*.22)/.55
        if 0<t<1:
            x=.3+j*.2;y=.42+j*.08;e=ease(min(1,t/.3))
            f.star(x,y,.2*e*(1-.4*t),'#bfeaff' if j%2 else '#ffffff',a*(1-t*.5),n=9,seed=34+j)
            f.ring(x,y,.26*e,.025,'#6ac8ee',.7*a*(1-t))
    for j in range(18):
        rd=random.Random(7400+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.shard(.2+rd.random()*.65,.25+rd.random()*.55,.045,rd.random()*3,'#d8f4ff',a*(1-t))

def pinsir_horns(f,k,i): # 怪力角擊:兩道灰鋸齒鉗弧上下合攏+碎石
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4));gap=.34-.2*e
    f.claw(.55,.5-gap,.4*e,2.5,'#c8cdd2',a,n=1)
    f.claw(.55,.5+gap,.4*e,-2.5,'#9aa2a8',a,n=1)
    f.claw(.55,.5-gap,.34*e,2.5,'#ffffff',.5*a,n=1)
    f.star(.62,.5,.18*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=37)
    for j in range(14):
        rd=random.Random(7500+j);t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.38*ease(t)
            f.rock(.55+math.cos(ang)*v,.5+math.sin(ang)*v+.12*t*t,.04,.05,'#a87a52',a*(1-t),seed=750+j)

def abra_beam(f,k,i): # 光束:念力同心環列左到右+星
    k=.04+k*.96;a=out(k)
    for j in range(6):
        t=(k-j*.09)/.7
        if 0<t<1:
            x=.12+j*.14;y=.5+.04*math.sin(j*2+i*.4)
            f.ring(x,y,.05+.13*ease(t),.03,'#c89aff' if j%2 else '#ff9ad4',a*(1-t*.4),flat=.75)
    f.star(.82,.5,.16*ease(min(1,k/.5))*(1-.4*k),'#ffffff',.9*a,n=8,seed=38)
    for j in range(12):
        rd=random.Random(7600+j);u=(rd.random()+k*.8)%1
        f.star(.08+.84*u,.3+rd.random()*.4,.03,'#e8d4ff',a,n=6,seed=j)

def keldeo_blade(f,k,i): # 水之利刃:細長水刃弧斜斬+小水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.claw(.52,.5,.46*e,-0.7,'#6ac8ee',a,n=1)
    f.claw(.52,.5,.4*e,-0.7,'#ffffff',.85*a,n=1)
    f.claw(.52,.5,.46*e,0.25,'#3a9ad2',.6*a,n=1)
    f.star(.68,.42,.15*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=39)
    for j in range(18):
        rd=random.Random(7700+j);t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.4*ease(t)
            f.goo([(.55+math.cos(ang)*v,.48+math.sin(ang)*v+.14*t*t,.026)],'#8ad4f2',a*(1-t*.5))

def rotom_cut(f,k,i): # 割除利刃:綠刃弧交叉+草屑葉片飛散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.claw(.55,.5,.42*e,-0.55,'#7ad24d',a,n=1)
    f.claw(.55,.5,.42*e,0.55,'#3a9a2e',a,n=1)
    f.claw(.55,.5,.36*e,-0.55,'#eaffd8',.7*a,n=1)
    f.star(.66,.5,.15*e*(1-.4*k),'#ffffff',.85*a,n=8,seed=40)
    for j in range(20):
        rd=random.Random(7800+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=rd.random()*6.283;v=.42*ease(t)
            f.leaf(.52+math.cos(ang)*v,.5+math.sin(ang)*v+.1*t*t,.05,rd.random()*3,'#8ae05e' if j%2 else '#4db83a',a*(1-t*.4))

def falinks_attack(f,k,i): # 一併攻擊:六顆撞擊星列隊依序爆+地面塵
    k=.04+k*.96;a=out(k)
    for j in range(6):
        t=(k-j*.1)/.6
        if 0<t<1:
            x=.16+j*.14;y=.58-.05*math.sin(j);e=ease(min(1,t/.3))
            f.star(x,y,.15*e*(1-.35*t),'#ffd94d' if j%2 else '#ffffff',a*(1-t*.45),n=8,seed=41+j)
            f.ring(x,.82,.12*e,.02,'#c8a86a',.6*a*(1-t),flat=.3)
    for j in range(16):
        rd=random.Random(7900+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.smoke(.15+rd.random()*.75,.82,.05,'#d8c8a8',.5*a*(1-t),seed=790+j)

def riolu_thrust(f,k,i): # 加速突刺:橫向衝刺線束+撞擊星+碎石
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(7):
        y=.3+j*.07
        f.streak(.08,y,0,.02,.55*e,.03,'#ffb84d' if j%2 else '#e86a2e',.85*a)
    f.star(.72,.5,.24*e*(1-.35*k),'#ffffff',.95*a,n=9,seed=47)
    f.ring(.72,.5,.3*e,.03,'#ffb84d',.7*a)
    for j in range(14):
        rd=random.Random(8000+j);t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.36*ease(t)
            f.rock(.7+math.cos(ang)*v,.5+math.sin(ang)*v+.12*t*t,.035,.045,'#a87a52',a*(1-t),seed=800+j)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('glalie-head',glalie_head,['#6ac8ee','#ffffff','#0a2a3a'],'rush',name='瘋狂頭',moves=['冰鬼護|瘋狂頭'],shake=16,stop=460)
    save2('panpour-call',panpour_call,['#7ac8ee','#c8ecff','#0a2a3a'],'still',name='呼喚',moves=['冷水猴|呼喚'],scale=1.3)
    save2('simipour-slap',simipour_slap,['#6ac0ee','#ffffff','#0a2a3a'],'rush',name='重摑',moves=['冷水猿|重摑'],shake=15,stop=450)
    save2('beartic-headbutt',beartic_headbutt,['#6ac8ee','#ffffff','#0a2a3a'],'rush',name='連續頭錘',moves=['凍原熊|連續頭錘'],shake=17,stop=470)
    save2('pinsir-horns',pinsir_horns,['#9aa2a8','#ffffff','#2a1a08'],'rush',name='怪力角擊',moves=['凱羅斯|怪力角擊'],shake=17,stop=470)
    save2('abra-beam',abra_beam,['#c89aff','#ff9ad4','#2a0a3a'],'shot',name='光束',moves=['凱西|光束'],scale=1.3)
    save2('keldeo-blade',keldeo_blade,['#6ac8ee','#ffffff','#0a2a3a'],'rush',name='水之利刃',moves=['凱路迪歐|水之利刃'],shake=16,stop=460)
    save2('rotom-cut',rotom_cut,['#7ad24d','#eaffd8','#0a2a08'],'rush',name='割除利刃',moves=['切割洛托姆|割除利刃'],shake=15,stop=450)
    save2('falinks-attack',falinks_attack,['#ffd94d','#ffffff','#2a1a08'],'rush',name='一併攻擊',moves=['列陣兵|一併攻擊'],on='ground',shake=16,stop=460,scale=1.4)
    save2('riolu-thrust',riolu_thrust,['#e86a2e','#ffb84d','#2a0f00'],'rush',name='加速突刺',moves=['利歐路|加速突刺'],shake=15,stop=450,scale=1.2)
    for key,add in ([] if W else [('share-claw-normal',['冷水猴|抓','凱羅斯|劈開']),
                     ('share-impact',['凱路迪歐|快速抽出','利歐路|電光一閃']),
                     ('share-leaf',['切割洛托姆|割除衝刺']),
                     ('share-fighting',['利歐路|出拳'])]):
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'moves',len(m['moves']),'rev',m['rev'])
