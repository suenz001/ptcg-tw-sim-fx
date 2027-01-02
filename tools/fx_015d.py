#!/usr/bin/env python3
# 小秘書提供：015批第4輪特效。禁身體部位；同排法最多2；水招先share-water/小水滴不畫粗條。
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

def carvanha_splash(f,k,i): # 飛濺:小水滴噴泉弧線升起落下+地面漣漪環
    k=.04+k*.96;a=out(k)
    for j in range(26):
        rd=random.Random(8100+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=-1.2+rd.random()*2.4;vx=math.sin(ang)*.34;vy=math.cos(ang)*.5
            x=.5+vx*t;y=.82-vy*t+.55*t*t
            f.goo([(x,y,.024+rd.random()*.02)],'#6ac0ee' if j%2 else '#c8ecff',a)
    for j in range(3):
        t=(k-j*.18)/.7
        if 0<t<1: f.ring(.5,.84,.08+.3*ease(t),.022,'#8ad4f2',a*(1-t),flat=.28)
    f.star(.5,.55,.14*ease(min(1,k/.35))*(1-.4*k),'#ffffff',.8*a,n=7,seed=51)

def wurmple_bite(f,k,i): # 蟲咬:上下齒列咬合+綠葉屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.45))
    f.jaws(e,.52,.5,.22,'#fff6e0',a,n=5)
    for j in range(16):
        rd=random.Random(8200+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.36*ease(t)
            f.leaf(.52+math.cos(ang)*v,.5+math.sin(ang)*v+.1*t*t,.045,rd.random()*3,'#7ad24d' if j%2 else '#c8f0a0',a*(1-t*.4))
    f.star(.52,.5,.13*e*(1-.4*k),'#ffffff',.8*a,n=7,seed=52)

def arrokuda_rush(f,k,i): # 突擊:橫向衝刺水線束+撞擊星+小水滴尾
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(8):
        y=.26+j*.07
        f.streak(.06,y,0,.02,.58*e,.026,'#8ad4f2' if j%2 else '#3a9ad2',.85*a)
    f.star(.74,.5,.23*e*(1-.35*k),'#ffffff',.95*a,n=9,seed=53)
    f.ring(.74,.5,.29*e,.028,'#6ac0ee',.7*a)
    for j in range(16):
        rd=random.Random(8300+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.goo([(.15+rd.random()*.55,.3+rd.random()*.4,.024)],'#c8ecff',a*(1-t*.5))

def cacnea_punch(f,k,i): # 擊飛:撞擊星+綠尖刺放射+地面塵
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(12):
        ang=j/12*6.283+.2
        f.shard(.5+math.cos(ang)*.3*e,.48+math.sin(ang)*.3*e,.1,ang,'#5db85a' if j%2 else '#a8e0a0',a)
    f.star(.5,.48,.26*e*(1-.35*k),'#ffffff',.95*a,n=9,seed=54)
    f.ring(.5,.84,.3*e,.03,'#c8a86a',.6*a,flat=.3)
    for j in range(12):
        rd=random.Random(8400+j)
        f.smoke(.2+rd.random()*.6,.84,.05,'#d8c8a8',.45*a,seed=840+j)

def bisharp_iai(f,k,i): # 居合斬:單道斜斬痕+銀色金屬碎片墜落
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.claw(.52,.5,.48*e,-0.75,'#e8ecf2',a,n=1)
    f.claw(.52,.5,.42*e,-0.75,'#8a94a2',.8*a,n=1)
    f.claw(.52,.5,.48*e,-0.75,'#ffffff',.6*a,n=1)
    f.star(.66,.4,.15*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=55)
    for j in range(18):
        rd=random.Random(8500+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.shard(.2+rd.random()*.65,.2+rd.random()*.4+.3*t*t,.04,rd.random()*3,'#c8ccd4',a*(1-t*.4))

def combusken_kick(f,k,i): # 二連踢:兩顆撞擊星斜列依序爆+火星(無腳)
    k=.04+k*.96;a=out(k)
    for j,(x,y) in enumerate([(.36,.62),(.66,.36)]):
        t=(k-j*.28)/.6
        if 0<t<1:
            e=ease(min(1,t/.3))
            f.star(x,y,.22*e*(1-.35*t),'#ffb84d' if j else '#ffffff',a*(1-t*.4),n=9,seed=56+j)
            f.ring(x,y,.28*e,.028,'#e86a2e',.7*a*(1-t))
    for j in range(20):
        rd=random.Random(8600+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.4*ease(t)
            f.star(.5+math.cos(ang)*v,.5+math.sin(ang)*v-.06*t,.028,'#ffd94d',a*(1-t),n=5,seed=j)

def mienfoo_slap(f,k,i): # 拍落:兩道下壓斬弧+地面塵爆+碎石(無手)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.claw(.42,.52,.22*e,0.9,'#ffb84d',a,n=1)
    f.claw(.62,.52,.22*e,0.9,'#e86a2e',a,n=1)
    f.star(.52,.66,.2*e*(1-.35*k),'#ffffff',.9*a,n=8,seed=58)
    f.ring(.52,.86,.34*e,.032,'#c8a86a',.65*a,flat=.28)
    for j in range(16):
        rd=random.Random(8700+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=-.4-rd.random()*2.3;v=.34*ease(t)
            f.rock(.52+math.cos(ang)*v,.84+math.sin(ang)*v+.18*t*t,.035,.045,'#a87a52',a*(1-t),seed=870+j)

def rotom_scorch(f,k,i): # 灼熱:火舌柱上竄+餘燼
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j,(x,w,h) in enumerate([(.5,.3,.62),(.34,.2,.44),(.66,.2,.48)]):
        f.flame(x,.86,w*e,h*e*(1-.25*k),'#ff5a2f',core='#ffd94d',a=a,phase=j*1.7+i*.4)
    f.star(.5,.5,.16*e*(1-.4*k),'#ffffff',.85*a,n=8,seed=59)
    for j in range(22):
        rd=random.Random(8800+j);t=(k-rd.random()*.35)/.65
        if 0<t<1: f.star(.28+rd.random()*.44,.85-.6*ease(t),.026,'#ffb84d',a*(1-t),n=5,seed=j)

def kadabra_psychic(f,k,i): # 超念力:同心念力環擴散+環繞星點
    k=.04+k*.96;a=out(k)
    for j in range(4):
        t=(k-j*.16)/.7
        if 0<t<1: f.ring(.5,.5,.06+.36*ease(t),.03,'#ff9ad4' if j%2 else '#c89aff',a*(1-t*.55))
    for j in range(10):
        ang=j/10*6.283+k*4.5;r=.3*ease(min(1,k/.4))
        f.star(.5+math.cos(ang)*r,.5+math.sin(ang)*r,.04,'#ffd6f4',a,n=6,seed=60+j)
    f.star(.5,.5,.15*ease(min(1,k/.35))*(1-.35*k),'#ffffff',.9*a,n=8,seed=61)

def braviary_wind(f,k,i): # 高速之翼:橫風弧線+白羽飛散(無翅膀)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(5):
        y=.3+j*.1
        f.streak(.08,y,-0.06,.02,.62*e,.03,'#dfe8f2' if j%2 else '#8aa4c8',.8*a)
    for j in range(14):
        rd=random.Random(8900+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            x=.15+.7*ease(t);y=.25+rd.random()*.5+.06*math.sin(t*9+j)
            f.leaf(x,y,.055,-.4+rd.random()*.8,'#ffffff' if j%2 else '#c84a4a',a*(1-t*.4))
    f.star(.76,.5,.18*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=62)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('carvanha-splash',carvanha_splash,['#6ac0ee','#c8ecff','#0a2a3a'],'still',name='飛濺',moves=['利牙魚|飛濺'],on='ground',scale=1.3)
    save2('wurmple-bite',wurmple_bite,['#7ad24d','#fff6e0','#0a2a08'],'rush',name='蟲咬',moves=['刺尾蟲|蟲咬'])
    save2('arrokuda-rush',arrokuda_rush,['#3a9ad2','#c8ecff','#0a2a3a'],'rush',name='突擊',moves=['刺梭魚|突擊'],scale=1.3)
    save2('cacnea-punch',cacnea_punch,['#5db85a','#ffffff','#0a2a08'],'rush',name='擊飛',moves=['刺球仙人掌|擊飛'],shake=15,stop=450)
    save2('bisharp-iai',bisharp_iai,['#c8ccd4','#ffffff','#1a1a22'],'rush',name='居合斬',moves=['劈斬司令|居合斬'],shake=16,stop=460)
    save2('combusken-kick',combusken_kick,['#e86a2e','#ffd94d','#2a0f00'],'rush',name='二連踢',moves=['力壯雞|二連踢'],shake=15,stop=450)
    save2('mienfoo-slap',mienfoo_slap,['#e86a2e','#ffb84d','#2a0f00'],'rush',name='拍落',moves=['功夫鼬|拍落'],on='ground',shake=15,stop=450,scale=1.4)
    save2('rotom-scorch',rotom_scorch,['#ff5a2f','#ffd94d','#2a0a00'],'shot',name='灼熱',moves=['加熱洛托姆|灼熱'],on='ground',scale=1.35)
    save2('kadabra-psychic',kadabra_psychic,['#c89aff','#ffd6f4','#2a0a3a'],'shot',name='超念力',moves=['勇基拉|超念力'],scale=1.35)
    save2('braviary-wind',braviary_wind,['#8aa4c8','#ffffff','#141c2e'],'rush',name='高速之翼',moves=['勇士雄鷹|高速之翼'],scale=1.35)
    for key,add in ([] if W else [('share-bite',['利牙魚|突擊']),
                     ('share-claw-normal',['劈斬司令|切','力壯雞|劈開']),
                     ('share-impact',['劈斬司令|快速抽出','勇士雄鷹|燕返']),
                     ('share-fire',['力壯雞|烈焰']),
                     ('share-fighting',['功夫鼬|踢']),
                     ('share-psychic',['勇基拉|精神強念'])]):
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'moves',len(m['moves']),'rev',m['rev'])
