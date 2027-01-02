#!/usr/bin/env python3
# 小秘書提供：014批第4輪新招牌8（墜擊射斜落岩／寶物猛攻金幣雨／龐克粉碎暗X／飛撲啃咬鋼陷阱顎／
# 尖刺加農炮鋼刺齊射／胡思亂撞電弧亂竄／攀瀑水柱上衝／十字剪葉刃交叉）
# 禁身體部位；同排法最多2，方向各異。併share不加rev（見檔尾）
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
    for old in ('shot.webp', 'shot-看.png'):
        p = os.path.join(d, old)
        if os.path.exists(p): os.remove(p)
    m['layers'] = [{'file': 'hit.webp', 'cell': [256, 256], 'frames': 16, 'cols': 4, 'fps': 20,
                    'blend': 'normal', 'at': 'hit', 'on': on, 'scale': scale}]
    json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'rev', m['rev'])

def drops(f, k, n, seed, x0=.5, y0=.5, spread=.38, col='#bfe9ff', grav=.25):
    for j in range(n):
        rd = random.Random(seed + j); t = (k - rd.random() * .15) / .75
        if 0 < t < 1:
            ang = rd.random() * 6.283; v = spread * (.4 + .6 * rd.random()) * ease(t)
            f.goo([(x0 + math.cos(ang) * v, y0 + math.sin(ang) * v * .8 + grav * t * t, .02 * (1 - t * .5))], col, .9 * (1 - t))


def bombirdier_drop(f,k,i): # 墜擊射：岩石由左上斜落右下撞地散碎
    k=.04+k*.96; a=out(k)
    for j in range(5):
        t=(k-j*.09)/.6
        if t<=0: continue
        e=ease(min(1,t/.7)); x=.16+j*.15+.18*e; y=.08+.72*e*e
        f.rock(x,y,.13,.16,'#6a625a' if j%2 else '#8a8074',a,seed=40+j,lean=.3)
        f.streak(x-.06,y-.1,0.9,.02,.16,.03,'#cfc4b2',.6*a)
    if k>.55:
        t=(k-.55)/.45; f.ring(.72,.88,.08+.3*ease(t),.04,'#e8dcc2',.7*a*(1-t),flat=.22)
        drops(f,k,18,3100,.72,.82,.36,'#a89a82',.3)

def meowth_treasure(f,k,i): # 寶物猛攻：金幣與寶石由上往下雨落彈跳
    k=.04+k*.96; a=out(k)
    for j in range(16):
        rd=random.Random(3200+j); t=(k-rd.random()*.3)/.65
        if not (0<t<1): continue
        x=.12+rd.random()*.76; y=.05+.8*t*t
        if j%3==0: f.shard(x,y,.045,rd.random()*3,'#ff5a8a' if j%2 else '#5ab8ff',a)
        else:
            f.ring(x,y,.04,.022,'#ffd94d',a,flat=.55+.4*math.sin(i+j))
            f.glow(x,y,.035,'#fff0a8',.7*a)
    f.ring(.5,.9,.1+.34*ease(k/.5),.035,'#ffd94d',.5*a,flat=.2)

def obstagoon_punk(f,k,i): # 龐克粉碎：兩道暗紫X斬＋黑煙四散（由中心向外）
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.4))
    f.slash(.5,.5,.42,-2.35,1.9*e,'#2a1030',.95*a); f.slash(.5,.5,.36,-2.35,1.9*e,'#b04dff',.95*a)
    f.slash(.5,.5,.42,-0.75,1.9*e,'#2a1030',.95*a); f.slash(.5,.5,.36,-0.75,1.9*e,'#ff4d8a',.95*a)
    for j in range(6):
        ang=j/6*6.283+.4; r=.18+.26*ease(k/.6)
        f.smoke(.5+math.cos(ang)*r,.5+math.sin(ang)*r*.85,.11,'#241028',.75*a,seed=330+j)
    f.star(.5,.5,.18*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=4)

def stunfisk_trap(f,k,i): # 飛撲啃咬：鋼陷阱上下顎齒列由左右合攏（jaws齒形，非身體）
    k=.04+k*.96; a=out(k)
    f.jaws(k,.5,.5,.42,'#e8e4da',a,n=6)
    for j in range(8): # 鋼刺火花上下
        rd=random.Random(3400+j); x=.18+rd.random()*.64
        f.shard(x,.16+rd.random()*.12,.03,rd.random()*3,'#cfd8e2',.8*a)
        f.shard(x,.74+rd.random()*.12,.03,rd.random()*3,'#8a97a5',.8*a)
    drops(f,k,12,3450,.5,.5,.34,'#b8c4d0',.15)

def forretress_cannon(f,k,i): # 尖刺加農炮：三列鋼刺由左往右齊射
    k=.04+k*.96; a=out(k)
    for row,y in enumerate([.3,.5,.7]):
        for j in range(4):
            t=(k-j*.1-row*.05)/.55
            if t<=0: continue
            x=.08+.8*ease(min(1,t)); f.shard(x,y,.07,0,'#d23a2e' if j==3 else '#b8c4d0',a)
            f.streak(x-.05,y,0,.01,.14,.025,'#e8eef4',.55*a)
    if k>.5:
        t=(k-.5)/.5; f.star(.88,.5,.22*ease(t/.3)*(1-.45*t),'#ffd0c8',a,n=9,seed=6)

def yamper_wild(f,k,i): # 胡思亂撞：黃電弧折線亂竄＋星星四散
    k=.04+k*.96; a=out(k)
    pts=[(.1,.7),(.32,.3),(.5,.62),(.68,.26),(.88,.55)]
    n=max(2,int(1+4*ease(k/.5)))
    for j in range(n-1):
        f.bolt(pts[j][0],pts[j][1],pts[j+1][0],pts[j+1][1],3500+j*7+i,.035,'#ffd94d',a)
        f.bolt(pts[j][0],pts[j][1],pts[j+1][0],pts[j+1][1],3600+j*7+i,.016,'#ffffff',a)
    for j in range(10):
        rd=random.Random(3700+j); t=(k-rd.random()*.35)/.55
        if 0<t<1: f.star(.15+rd.random()*.7,.2+rd.random()*.6,.05*(1-t*.4),'#ffe98a',a*(1-t*.5),n=5,seed=j)

def alomomola_fall(f,k,i): # 攀瀑：水柱由下往上衝起頂端散花（goo串）
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.45))
    blobs=[]
    for j in range(14):
        u=j/13*e; x=.5+math.sin(u*9+i*.8)*.07*(1-u*.4); y=.92-.78*u
        blobs.append((x,y,.05+.06*math.sin(u*3.14)))
    f.goo(blobs,'#3aa8e8',a); f.goo([(x-.02,y,r*.55) for x,y,r in blobs],'#c8ecff',.85*a)
    drops(f,k,24,3800,.5,.25,.4,'#8ad4ff',.35)
    f.ring(.5,.92,.1+.32*ease(k/.5),.04,'#c8ecff',.6*a,flat=.2)

def leavanny_cross(f,k,i): # 十字剪：兩片大葉刃由上下交叉剪合
    k=.04+k*.96; a=out(k); e=ease(min(1,k/.45))
    ang1=-.9+1.1*e; ang2=.9-1.1*e
    for ang,col in [(ang1,'#3f9e2e'),(ang2,'#67c94a')]:
        for j in range(5):
            u=j/4; x=.18+.64*u; y=.5+math.tan(ang)*(x-.5)*.55
            f.leaf(x,y,.16-.05*u,ang,col,a)
    f.star(.62,.5,.16*e*(1-.4*k),'#eaffc8',.9*a,n=8,seed=8)
    drops(f,k,14,3900,.6,.5,.34,'#a8e88a',.12)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('bombirdier-drop',bombirdier_drop,['#8a8074','#f2e6cc','#2e2a24'],'shot',shake=15,name='墜擊射',moves=['下石鳥|墜擊射'])
    save2('galarian-meowth-treasure',meowth_treasure,['#ffd94d','#ffffff','#4a3600'],'shot',name='寶物猛攻',moves=['伽勒爾 喵喵|寶物猛攻'])
    save2('obstagoon-punk',obstagoon_punk,['#b04dff','#ffd6f2','#16081f'],'rush',shake=17,stop=460,name='龐克粉碎',moves=['伽勒爾 堵攔熊|龐克粉碎'])
    save2('galarian-stunfisk-trap',stunfisk_trap,['#b8c4d0','#ffffff','#232a30'],'rush',shake=15,name='飛撲啃咬',moves=['伽勒爾 泥巴魚|飛撲啃咬'],scale=1.1)
    save2('forretress-cannon',forretress_cannon,['#d23a2e','#ffe0d8','#33100c'],'shot',shake=15,name='尖刺加農炮',moves=['佛烈托斯|尖刺加農炮'])
    save2('yamper-wild',yamper_wild,['#ffd94d','#ffffff','#4a3600'],'rush',name='胡思亂撞',moves=['來電汪|胡思亂撞'])
    save2('alomomola-fall',alomomola_fall,['#3aa8e8','#e2f4ff','#0c2e4a'],'rush',name='攀瀑',moves=['保母曼波|攀瀑'],on='ground',scale=1.25)
    save2('leavanny-cross',leavanny_cross,['#4fae35','#eaffc8','#12300c'],'rush',name='十字剪',moves=['保母蟲|十字剪'])
    for key,add in ([] if W else [('share-impact',['下石鳥|突擊','來電汪|嬉鬧']),
                     ('share-metal',['伽勒爾 喵喵|聚寶功','佛烈托斯|鋼鐵衝撞']),
                     ('share-claw-dark',['伽勒爾 直衝熊|利爪劈擊']),
                     ('share-bite',['伽勒爾 直衝熊|咬','伽勒爾 蛇紋熊|咬']),
                     ('share-leaf',['保母蟲|治癒襁褓'])]):
        mp=os.path.join(ROOT,key,'meta.json'); m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2); print(key,'moves',len(m['moves']),'rev',m['rev'])
