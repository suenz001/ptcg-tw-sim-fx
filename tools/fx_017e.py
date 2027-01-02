#!/usr/bin/env python3
# 小秘書提供：017批第5輪特效。新招牌10，白星0個，全用材質打中；禁身體部位；水招優先share。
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
def drops(f,k,seed,colors,n=14,cx=.55,cy=.5):
    a=out(k);e=ease(min(1,k/.3))
    for j in range(n):
        rd=random.Random(seed+j);ang=j*6.283/n;v=.34*e*(.6+.4*rd.random())
        f.goo([(cx+math.cos(ang)*v,cy+math.sin(ang)*v*.75+.12*e*e,.03)],colors[j%len(colors)],a)

def seaking_drill(f,k,i): # 角鑽:螺旋水錐+水滴水花(不畫角)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(5):
        x=.28+j*.11*e;w=.16-j*.022
        f.ring(x,.5,w,.035,'#5ab8e8' if j%2 else '#bfe6ff',a,flat=.95)
    f.shard(.78*e+.1,.5,.09,0,'#eaf6ff',a)
    drops(f,k,15100,['#bfe6ff','#5ab8e8'],14,.6,.5)
def duraludon_beam(f,k,i): # 鋁鋼光束:鋼片光束柱+金屬火花
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    for j in range(4):
        f.shard(.3+j*.14*e,.5+(j%2-.5)*.1,.1,0,'#c8d4e0' if j%2 else '#7a8aa0',a)
    f.ring(.72,.5,.1+.18*e,.03,'#e8f2ff',a,flat=.9)
    debris(f,k,15200,['#c8d4e0','#ffe89a','#5a6a7a'],20,.65,.5,.34,.15)
def absol_blade(f,k,i): # 暗黑利刃:深藍鐮月斬弧+暗煙
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.slash(.52,.48,.4,-.7,e,'#2a3a6a',a);f.slash(.58,.55,.32,.6,e,'#8aa8e8',a*.85)
    f.smoke(.55,.55,.16*e,'#1a1a3a',a*.6,seed=15300)
    debris(f,k,15350,['#8aa8e8','#2a3a6a'],12,.6,.45,.3,.1)
def quilava_blaze(f,k,i): # 烈焰:大火舌柱上竄+餘燼
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(5):
        x=.32+j*.09;h=(.34-.05*abs(j-2))*e
        f.flame(x,.82,.13,h,'#e85a1a' if j%2 else '#f2a81a',a=a,phase=i*.6+j)
    debris(f,k,15400,['#f2a81a','#e85a1a','#5a2a0a'],16,.5,.45,.32,-.15)
def cyndaquil_ember(f,k,i): # 火花:小火苗火星散列
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(9):
        rd=random.Random(15500+j);ang=j*6.283/9;v=.3*e
        f.flame(.5+math.cos(ang)*v,.68+math.sin(ang)*v*.7,.07,.14,'#f28a1a' if j%2 else '#ffd84a',a=a,phase=i*.6+j)
    debris(f,k,15550,['#ffd84a','#e85a1a'],12,.5,.5,.3,-.1)
def regigigas_gem(f,k,i): # 寶石破壞:紅藍灰寶石晶簇爆裂
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    cols=['#e83a3a','#3a6ae8','#9aa8b8','#f2c81a']
    for j in range(10):
        ang=j*6.283/10;v=.3*e
        f.shard(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85,.09,ang,cols[j%4],a)
    f.ring(.5,.5,.12+.22*e,.03,'#ffe8b8',a,flat=.9)
    debris(f,k,15600,cols,16,.5,.5,.36,.2)
def emolga_spin(f,k,i): # 天空迴旋:黃電弧旋渦環+風羽
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(12):
        ang=j*6.283/12+k*5;v=.32*e
        f.bolt(.5+math.cos(ang)*v*.55,.5+math.sin(ang)*v*.45,.5+math.cos(ang)*v,.5+math.sin(ang)*v*.82,16000+j*17+i,.022,'#ffd84a' if j%2 else '#fff2b8',a)
    f.ring(.5,.5,.14+.18*e,.025,'#ffe89a',a,flat=.85)
def spectrier_shard(f,k,i): # 幻影碎:紫晶片碎裂+幽霧
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.smoke(.5,.52,.2*e,'#3a1a5a',a*.65,seed=15700)
    for j in range(9):
        ang=j*6.283/9;v=.32*e
        f.shard(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85,.085,ang,'#8a4ae8' if j%2 else '#c8a8ff',a)
    debris(f,k,15750,['#c8a8ff','#5a2a8a'],12,.55,.5,.32,.05)
def bronzong_slam(f,k,i): # 重磅衝擊:鋼震波環+地面裂碎石(不畫鐘)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.ring(.5,.62,.14+.26*e,.04,'#5aa89a',a,flat=.32)
    f.ring(.5,.62,.08+.16*e,.03,'#c8e8e0',a,flat=.32)
    for j in range(6):
        x=.24+j*.1;f.rock(x,.84,.09,.16*e,'#6a7a72',a,seed=15800+j,lean=.1)
    debris(f,k,15850,['#5aa89a','#c8d4cc','#3a4a42'],16,.5,.6,.34,.25)
def seviper_fang(f,k,i): # 漆黑之牙:暗紫雙彎月斬+毒滴(不畫牙)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.slash(.48,.42,.36,-.9,e,'#3a1a4a',a);f.slash(.52,.6,.36,.9,e,'#7a2a6a',a)
    drops(f,k,15900,['#b84ae8','#5a1a6a'],10,.62,.55)
    f.smoke(.55,.5,.14*e,'#1a0a2a',a*.55,seed=15950)

save('seaking-drill',seaking_drill,['#5ab8e8','#eaf6ff','#123a5a'],'rush',name='角鑽',moves=['金魚王|角鑽'])
save('duraludon-beam',duraludon_beam,['#9ab0c8','#eaf2ff','#2a3a4a'],'shot',name='鋁鋼光束',moves=['鋁鋼龍|鋁鋼光束'])
save('absol-blade',absol_blade,['#2a3a6a','#c8d8ff','#0a0a2a'],'rush',name='暗黑利刃',moves=['阿勃梭魯|暗黑利刃'])
save('quilava-blaze',quilava_blaze,['#e85a1a','#ffe8b8','#3a1400'],'rush',name='烈焰',moves=['阿響的火岩鼠|烈焰'])
save('cyndaquil-ember',cyndaquil_ember,['#f28a1a','#fff2b8','#3a1a00'],'shot',name='火花',moves=['阿響的火球鼠|火花'])
save('regigigas-gem',regigigas_gem,['#c8a84a','#fff2d8','#3a2a0a'],'rush',name='寶石破壞',moves=['雷吉奇卡斯|寶石破壞'])
save('emolga-spin',emolga_spin,['#ffd84a','#fff8d8','#4a3a00'],'rush',name='天空迴旋',moves=['電飛鼠|天空迴旋'])
save('spectrier-shard',spectrier_shard,['#8a4ae8','#ecd8ff','#1a0a3a'],'rush',name='幻影碎',moves=['靈幽馬|幻影碎'])
save('bronzong-slam',bronzong_slam,['#5aa89a','#e0f2ec','#123a32'],'rush',name='重磅衝擊',moves=['青銅鐘|重磅衝擊'])
save('seviper-fang',seviper_fang,['#5a1a6a','#e8c8ff','#12041a'],'rush',name='漆黑之牙',moves=['飯匙蛇|漆黑之牙'])

SHARE={'share-water':['金魚王|水炮射'],
'share-impact':['金魚王|快速抽出','鋁鋼龍|頭突','雷吉奇卡斯|破壞捶擊','青銅鐘|迴轉攻擊','青銅鐘|重摑','火球鼠|撞擊'],
'share-claw-dark':['阿勃梭魯|惡棍墜落'],
'ralts-call':['電飛鼠|呼朋引伴'],
'share-ghost':['靈幽馬|陰森射擊'],
'share-psychic':['青銅鐘|超念力'],
'share-metal':['青銅鐘|金屬障礙']}
if len(sys.argv)<=1:
    for key,moves in SHARE.items():
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp));added=[]
        for mv in moves:
            if mv not in m['moves']: m['moves'].append(mv);added.append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'+share',added)
