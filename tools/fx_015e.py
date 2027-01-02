#!/usr/bin/env python3
# 小秘書提供：015批第5輪特效。禁身體部位；同排法最多2；水招先share-water/小水滴不畫粗條。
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

def luxio_bite(f,k,i): # 咬緊:上下齒列咬合+黃電火花
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.45))
    f.jaws(e,.52,.5,.24,'#fff6e0',a,n=6)
    for j in range(18):
        rd=random.Random(9100+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.38*ease(t)
            f.star(.52+math.cos(ang)*v,.5+math.sin(ang)*v,.03,'#ffd94d',a*(1-t),n=5,seed=j)
    f.star(.52,.5,.13*e*(1-.4*k),'#ffffff',.8*a,n=7,seed=71)

def cobalion_blade(f,k,i): # 神聖刀鋒:單道直立聖光刃由上劈下+金屬碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.claw(.52,.48,.5*e,1.35,'#eaf6ff',a,n=1)
    f.claw(.52,.48,.44*e,1.35,'#7ac8e8',.85*a,n=1)
    f.claw(.52,.48,.5*e,1.35,'#ffffff',.55*a,n=1)
    f.ring(.52,.84,.3*e,.028,'#c8a86a',.6*a,flat=.28)
    for j in range(16):
        rd=random.Random(9200+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.shard(.25+rd.random()*.55,.25+rd.random()*.45+.25*t*t,.038,rd.random()*3,'#d8e8f2',a*(1-t*.4))

def sableye_gem(f,k,i): # 傷害集結:紅紫寶石碎片向中心集結再爆+暗霧
    k=.04+k*.96;a=out(k)
    for j in range(14):
        rd=random.Random(9300+j);ang=j/14*6.283
        r=.42*(1-ease(min(1,k/.5)))+.3*ease(max(0,(k-.55)/.45))
        f.shard(.5+math.cos(ang)*r,.5+math.sin(ang)*r,.055,ang,'#e83a5a' if j%3==0 else '#9a5ae8',a)
    for j in range(8):
        rd=random.Random(9350+j)
        f.smoke(.3+rd.random()*.4,.65+rd.random()*.2,.06,'#3a2a4a',.5*a,seed=935+j)
    e=ease(min(1,max(0,(k-.5)/.3)))
    f.star(.5,.5,.2*e*(1-.35*k),'#ffffff',.9*a,n=8,seed=72)

def qwilfish_poison(f,k,i): # 毒液衝擊:紫毒液滴弧線噴灑+尖刺
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(24):
        rd=random.Random(9400+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            ang=-1.1+rd.random()*2.2;vx=math.sin(ang)*.36;vy=math.cos(ang)*.48
            f.goo([(.5+vx*t,.8-vy*t+.55*t*t,.022+rd.random()*.02)],'#b45ae8' if j%2 else '#e0aaff',a)
    for j in range(8):
        ang=j/8*6.283+.3
        f.shard(.5+math.cos(ang)*.3*e,.46+math.sin(ang)*.3*e,.08,ang,'#2a6a5a',a)
    f.star(.5,.5,.15*e*(1-.4*k),'#ffffff',.85*a,n=7,seed=73)

def inteleon_snipe(f,k,i): # 擊斃:細水線直射+瞄準環收縮+小水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.25))
    f.streak(.04,.5,0,.012,.6*e,.02,'#bfeaff',.95*a)
    f.streak(.04,.5,0,.006,.6*e,.034,'#3a9ad2',.7*a)
    r=.34-.2*ease(min(1,k/.6))
    f.ring(.68,.5,r,.022,'#ffd94d',.9*a)
    f.ring(.68,.5,r*.55,.018,'#ffffff',.8*a)
    f.star(.68,.5,.17*e*(1-.35*k),'#ffffff',.95*a,n=8,seed=74)
    for j in range(14):
        rd=random.Random(9500+j);t=(k-rd.random()*.25)/.75
        if 0<t<1: f.goo([(.55+rd.random()*.35,.35+rd.random()*.3,.02)],'#c8ecff',a*(1-t*.5))

def pumpkaboo_stomp(f,k,i): # 踩:地面裂痕放射+橘南瓜籽彈跳
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(7):
        ang=math.pi*(0.08+j*.14)
        f.streak(.5,.86,math.cos(ang),-abs(math.sin(ang))*.25,.012,.34*e,'#5a4632',.9*a)
    f.ring(.5,.86,.34*e,.03,'#e88a3a',.65*a,flat=.26)
    for j in range(12):
        rd=random.Random(9600+j);t=(k-rd.random()*.2)/.8
        if 0<t<1:
            x=.5+(rd.random()-.5)*.6*t;y=.84-.34*t+.4*t*t
            f.leaf(x,y,.04,rd.random()*3,'#f2c14d' if j%2 else '#e8762e',a*(1-t*.3))
    f.star(.5,.72,.16*e*(1-.4*k),'#fff2cc',.85*a,n=7,seed=75)

def wartortle_bubbles(f,k,i): # 泡沫光線:大小泡泡斜向升起串列
    k=.04+k*.96;a=out(k)
    for j in range(20):
        rd=random.Random(9700+j);t=(k-rd.random()*.35)/.65
        if 0<t<1:
            x=.18+.62*ease(t)+(rd.random()-.5)*.14
            y=.78-.55*ease(t)+.05*math.sin(t*9+j)
            r=.028+rd.random()*.045
            f.ring(x,y,r,.014,'#bfeaff',.95*a*(1-t*.3))
            f.goo([(x-r*.3,y-r*.3,r*.28)],'#ffffff',.8*a)
    f.star(.78,.3,.13*ease(min(1,k/.4))*(1-.4*k),'#ffffff',.8*a,n=7,seed=76)

def cubone_bone(f,k,i): # 打擊:骨棒旋轉弧線飛過+撞擊星
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.7))
    # bone: elongated capsule with knobs, rotating along arc (held item, not body)
    cx=.18+.6*e;cy=.72-.5*math.sin(e*math.pi*.85)
    ang=k*12
    for s in (-1,1):
        f.goo([(cx+math.cos(ang)*.11*s,cy+math.sin(ang)*.11*s,.045)],'#fff6e0',a)
        f.goo([(cx+math.cos(ang)*.13*s-math.sin(ang)*.035,cy+math.sin(ang)*.13*s+math.cos(ang)*.035,.036)],'#fff6e0',a)
        f.goo([(cx+math.cos(ang)*.13*s+math.sin(ang)*.035,cy+math.sin(ang)*.13*s-math.cos(ang)*.035,.036)],'#fff6e0',a)
    f.streak(cx,cy,math.cos(ang),math.sin(ang),.012,.22,'#f2e2c0',.95*a)
    for j in range(5):
        t=max(0,e-j*.09)
        f.ring(.18+.6*t,.72-.5*math.sin(t*math.pi*.85),.05+j*.015,.012,'#d8c8a8',.4*a*(1-j*.15))
    f.star(.8,.42,.16*ease(min(1,max(0,(k-.55)/.3))),'#ffffff',.9*a,n=8,seed=77)

def snorlax_slam(f,k,i): # 重磅衝擊:同心地面震波環+塵土柱兩旁
    k=.04+k*.96;a=out(k)
    for j in range(4):
        t=(k-j*.14)/.72
        if 0<t<1: f.ring(.5,.84,.06+.38*ease(t),.034,'#c8a86a' if j%2 else '#8a6a42',a*(1-t*.6),flat=.3)
    for j in range(18):
        rd=random.Random(9800+j);t=(k-rd.random()*.25)/.75
        if 0<t<1:
            side=1 if j%2 else -1
            f.smoke(.5+side*(.12+.3*ease(t)),.82-.22*t,.055,'#d8c8a8',.55*a*(1-t*.4),seed=980+j)
            f.rock(.5+side*(.1+.34*ease(t)),.84-.18*t+.2*t*t,.032,.042,'#a87a52',a*(1-t),seed=985+j)
    f.star(.5,.66,.18*ease(min(1,k/.3))*(1-.4*k),'#ffffff',.85*a,n=8,seed=78)

def tapu_log(f,k,i): # 木槌:巨木段垂直砸下+綠葉散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    # log: thick vertical trunk segment dropping
    top=.08+.3*e
    for j in range(9):
        y=top+j*.055
        f.goo([(.5,y,.105)],'#8a5a32',a)
    f.ring(.5,top+.02,.1,.02,'#c89858',a,flat=.35)
    f.ring(.5,top+.02,.055,.016,'#e8c898',a,flat=.35)
    f.ring(.5,.86,.34*e,.032,'#7ad24d',.65*a,flat=.28)
    for j in range(16):
        rd=random.Random(9900+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.38*ease(t)
            f.leaf(.5+math.cos(ang)*v,.6+math.sin(ang)*v*.6+.12*t*t,.05,rd.random()*3,'#5db85a' if j%2 else '#a8e0a0',a*(1-t*.4))
    f.star(.5,.78,.16*e*(1-.4*k),'#ffffff',.85*a,n=8,seed=79)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('luxio-bite',luxio_bite,['#ffd94d','#ffffff','#2a2000'],'rush',name='咬緊',moves=['勒克貓|咬緊'])
    save2('cobalion-blade',cobalion_blade,['#7ac8e8','#ffffff','#0a1a2a'],'rush',name='神聖刀鋒',moves=['勾帕路翁|神聖刀鋒'],shake=16,stop=460)
    save2('sableye-gem',sableye_gem,['#9a5ae8','#e83a5a','#14082a'],'still',name='傷害集結',moves=['勾魂眼|傷害集結'])
    save2('qwilfish-poison',qwilfish_poison,['#b45ae8','#e0aaff','#1a082a'],'rush',name='毒液衝擊',moves=['千針魚|毒液衝擊'],on='ground',scale=1.3)
    save2('inteleon-snipe',inteleon_snipe,['#3a9ad2','#bfeaff','#0a2a3a'],'shot',name='擊斃',moves=['千面避役|擊斃'],shake=16,stop=460)
    save2('pumpkaboo-stomp',pumpkaboo_stomp,['#e88a3a','#f2c14d','#2a1400'],'rush',name='踩',moves=['南瓜精|踩'],on='ground',scale=1.3)
    save2('wartortle-bubbles',wartortle_bubbles,['#6ac0ee','#bfeaff','#0a2a3a'],'shot',name='泡沫光線',moves=['卡咪龜|泡沫光線'],scale=1.3)
    save2('cubone-bone',cubone_bone,['#d8c8a8','#fff6e0','#2a1c08'],'shot',name='打擊',moves=['卡拉卡拉|打擊'])
    # snorlax-slam 已存在(卡比獸ex翻身壓制)不重畫,重磅衝擊併入 moves 不加 rev
    save2('tapu-bulu-log',tapu_log,['#5db85a','#a8e0a0','#0a2008'],'rush',name='木槌',moves=['卡璞・哞哞|木槌'],on='ground',shake=17,stop=480,scale=1.4)
    for key,add in ([] if W else [('share-metal',['勾帕路翁|金屬武裝']),
                     ('share-claw-dark',['勾魂眼|利爪劈擊']),
                     ('share-water',['千面避役|水射擊']),
                     ('share-impact',['卡拉卡拉|突擊','卡比獸|扣殺抽出']),('snorlax-slam',['卡比獸|重磅衝擊'])]):
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'moves',len(m['moves']),'rev',m['rev'])
