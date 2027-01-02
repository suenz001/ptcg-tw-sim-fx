#!/usr/bin/env python3
# 小秘書提供：017批第3輪特效。新招牌10，白星0個，全用材質打中；禁身體部位；水招優先share。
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

def murkrow_tantrum(f,k,i): # 無理取鬧:黑羽散落+暗煙弧
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.smoke(.48,.52,.18*e,'#241a38',a*.65,seed=13100)
    leaves(f,k,13150,['#2a2a4a','#4a4a7a','#17172e'],16,.55,.45)
    f.slash(.55,.5,.36,-.5,e,'#6a5a9a',a)
def charcadet_jet(f,k,i): # 噴射火焰:橫向火舌錐列+餘燼
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(4): f.flame(.22+j*.17,.78,.15,.4*e,'#e85a1e',a=a,phase=i*.6+j*1.4)
    f.poly([(.12,.42),(.88,.5),(.12,.58)],'#ffb84a',a*.85)
    debris(f,k,13250,['#ffb84a','#f27a2a','#ffe8a8'],18,.6,.5,.36,.05)
def eternatus_end(f,k,i): # 世界之末:洋紅核心環收縮爆+紫晶片螺旋
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(3): f.ring(.5,.5,(.38-.14*e+j*.08),.028,['#e81e6a','#8a1e8a','#ff6aa8'][j],a,flat=.95)
    for j in range(14):
        ang=j*6.283/14+k*4;v=.34*e
        f.shard(.5+math.cos(ang)*v,.5+math.sin(ang)*v*.85,.04,ang,'#c81e5a' if j%2 else '#5a1e6a',a)
    f.smoke(.5,.5,.14*e,'#2a0a2e',a*.6,seed=13300)
def heatmor_slide(f,k,i): # 滑燒火焰:地面滑行火痕+火舌列
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.ring(.5,.82,.12+.3*e,.04,'#e85a1e',a,flat=.22)
    for j in range(5): f.flame(.16+j*.17,.84,.13,.34*e,'#f27a2a',a=a,phase=i*.7+j)
    debris(f,k,13450,['#ffb84a','#8a5a2a'],14,.5,.72,.38,.18)
def brute_poison(f,k,i): # 噴毒:紫毒液滴噴散+毒泡
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(10):
        rd=random.Random(13500+j);ang=-.9+j*.18;v=.38*e
        f.goo([(.28+math.cos(ang)*v+.1,.55+math.sin(ang)*v,.032+rd.random()*.028)],'#8a3ac8' if j%2 else '#c86ae8',a)
    f.smoke(.58,.42,.15*e,'#6a2a9a',a*.5,seed=13560)
    debris(f,k,13580,['#c86ae8','#5aa83a'],12,.6,.55,.32,.2)
def impidimp_steal(f,k,i): # 偷盜:暗煙旋+金幣菱光散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.smoke(.46,.52,.17*e,'#3a1a4a',a*.65,seed=13600)
    for j in range(12):
        rd=random.Random(13650+j);ang=rd.random()*6.283;v=.34*e*(.5+.5*rd.random())
        x,y=.55+math.cos(ang)*v,.48+math.sin(ang)*v*.8;s=.03+rd.random()*.025
        f.poly([(x,y-s),(x+s*.7,y),(x,y+s),(x-s*.7,y)],'#f2c84a' if j%2 else '#ffe89a',a)
def morgrem_shove(f,k,i): # 推擊:紫震波環往右推+碎屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(3): f.ring(.34+j*.14*e,.5,.1+.16*e,.03,['#e84a8a','#8a2a6a','#ffb8d8'][j],a,flat=.95)
    debris(f,k,13750,['#e84a8a','#5a8a4a','#2a1a3a'],16,.62,.5,.34,.15)
def dewgong_slam(f,k,i): # 摔打:水花冠+水滴漣漪
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(9):
        ang=3.4+j*.32;v=.36*e
        f.goo([(.5+math.cos(ang)*v,.66+math.sin(ang)*v*.7,.034)],'#bfe6ff' if j%2 else '#5ab8e8',a)
    f.ring(.5,.78,.14+.28*e,.035,'#8ad0f2',a,flat=.25)
    debris(f,k,13850,['#eaf6ff','#5ab8e8'],14,.5,.55,.36,.25)
def dwebble_fury(f,k,i): # 抓狂:橘爪弧三道+岩碎
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    for j in range(3): f.slash(.42+j*.09,.5,.36,-.65,e,'#e87a2a' if j%2 else '#ffb84a',a)
    debris(f,k,13950,['#8a7a6a','#c8b8a8','#e87a2a'],20,.58,.55,.36,.25)
def dhelmise_anchor(f,k,i): # 鋼鐵船錨:鋼片+鏈環圈+海藻藤
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(6):
        x=.2+j*.12*e;y=.3+j*.07*e
        f.ring(x,y,.055,.018,'#9ab8c8',a,flat=.9)
    debris(f,k,14050,['#c8d8e0','#5a7a8a','#2a6a6a'],20,.6,.55,.36,.2)
    leaves(f,k,14100,['#2a7a6a','#4aa88a'],10,.55,.5)

save('murkrow-tantrum',murkrow_tantrum,['#4a4a7a','#8a7ab8','#17172e'],'rush',name='無理取鬧',moves=['火箭隊的黑暗鴉|無理取鬧','黑暗鴉|伏擊'])
save('charcadet-jet',charcadet_jet,['#e85a1e','#ffb84a','#5a2a0a'],'shot',name='噴射火焰',moves=['炭小侍|噴射火焰'])
save('eternatus-end',eternatus_end,['#e81e6a','#ff6aa8','#2a0a2e'],'shot',shake=18,stop=480,name='世界之末',moves=['無極汰那|世界之末','無極汰那|汰那爆破'])
save('heatmor-slide',heatmor_slide,['#f27a2a','#ffb84a','#5a2a0a'],'rush',name='滑燒火焰',moves=['熔蟻獸|滑燒火焰'])
save('brute-bonnet-poison',brute_poison,['#8a3ac8','#c86ae8','#2a0a3a'],'shot',name='噴毒',moves=['猛惡菇|噴毒'])
save('impidimp-steal',impidimp_steal,['#8a4ab8','#f2c84a','#2a0a3a'],'rush',name='偷盜',moves=['瑪俐的搗蛋小妖|偷盜'])
save('morgrem-shove',morgrem_shove,['#e84a8a','#ffb8d8','#3a0a2a'],'rush',name='推擊',moves=['瑪俐的詐唬魔|推擊','瑪俐的搗蛋小妖|推擊'])
save('dewgong-slam',dewgong_slam,['#5ab8e8','#bfe6ff','#1a4a6a'],'rush',name='摔打',moves=['白海獅|摔打'])
save('dwebble-fury',dwebble_fury,['#e87a2a','#ffb84a','#5a3a1a'],'rush',name='抓狂',moves=['石居蟹|抓狂'])
save('dhelmise-anchor',dhelmise_anchor,['#5a8a9a','#c8d8e0','#123a3a'],'rush',shake=16,stop=460,name='鋼鐵船錨',moves=['破破舵輪|鋼鐵船錨','破破舵輪|悔念錨','破破舵輪|救援船錨','破破舵輪|破壞船錨'])

SHARE={'share-impact':['搗蛋小妖|重摑','詐唬魔|重摑','詐唬魔|打擊','詐唬魔|踢飛','炭小侍|打擊','無極汰那|敲壞','猛惡菇|爆毆','破破舵輪|迴轉攻擊'],
'share-fire':['炭小侍|火焰','熔蟻獸|火種','熔蟻獸|火之爪','熔蟻獸|破壞火'],
'share-fighting':['搗蛋小妖|掌擊','炭小侍|全力拳','炭小侍|劈打','無極汰那|力量猛攻'],
'share-ghost':['炭小侍|鬼火'],
'share-water':['白海獅|飛濺'],
'share-metal':['石居蟹|豎爪','破破舵輪|船錨粉碎'],
'share-leaf':['破破舵輪|束縛'],
'share-claw-normal':['黑暗鴉|抓一下'],'share-claw-dark':['搗蛋小妖|利爪劈擊'],'share-bite':['詐唬魔|暗之牙']}
if len(sys.argv)<=1:
    for key,moves in SHARE.items():
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp));added=[]
        for mv in moves:
            if mv not in m['moves']: m['moves'].append(mv);added.append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'+share',added)
