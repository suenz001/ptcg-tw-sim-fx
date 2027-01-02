#!/usr/bin/env python3
# 小秘書提供：017批第1輪特效。重做3（dragonair-whip藍白弧兩頭尖、slowpoke-tail地上水波水珠、snorunt-chill白霧冰晶邊緣淡出）+新招牌8，白星0個，全用材質打中；禁身體部位。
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
def drops(f,k,seed,colors,n=16,cx=.5,cy=.5):
    a=out(k)
    for j in range(n):
        rd=random.Random(seed+j);t=(k-rd.random()*.3)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.38*ease(t)
            f.goo([(cx+math.cos(ang)*v,cy+math.sin(ang)*v*.75+.18*t*t,.022+rd.random()*.028)],colors[j%len(colors)],a*(1-t*.4))

def dragonair_whip(f,k,i): # 尾鞭重做:快速掃過藍白弧兩頭尖中間粗+碎片,不畫尾巴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.slash(.5,.5,.4,-.55,e,'#6a9ad8',a)
    f.slash(.5,.5,.34,-.55,e,'#eaf4ff',.9*a)
    debris(f,k,9100,['#bfe0ff','#6a9ad8','#ffffff'],18,.58,.45,.36,.14)
def slowpoke_tail(f,k,i): # 垂尾巴重做:地上盪開水波+水珠,不畫尾巴
    k=.04+k*.96;a=out(k)
    for j in range(3):
        t=min(1,max(0,k*1.35-j*.16))
        if t>0: f.ring(.5,.82,.14+.3*ease(t),.034,['#7ac8e8','#3a9ad8','#bfeaff'][j],a,flat=.24)
    drops(f,k,9200,['#bfeaff','#7ac8e8','#ffffff'],20,.5,.72)
def snorunt_chill(f,k,i): # 寒意重做:往右散開白霧+小冰晶邊緣淡出,不畫三角形
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(7):
        rd=random.Random(9300+j)
        f.smoke(.3+.42*e*(.5+rd.random()*.7),.5+(rd.random()-.5)*.42,.1+rd.random()*.06,'#eaf6ff',a*.55,seed=9300+j)
    debris(f,k,9350,['#ffffff','#bfeaff','#8ad4f2'],22,.58,.5,.38,.1)
def charmander_ember(f,k,i): # 火種:小火苗種子散落燃起
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(5):
        rd=random.Random(9400+j);x=.28+j*.12
        f.flame(x,.78,.13,.3*e*(.7+rd.random()*.5),'#f27a2a',a=a,phase=i*.6+j)
    debris(f,k,9450,['#ffb84a','#f27a2a','#ffe8a8'],14,.5,.55,.34,-.08)
def snubbull_impact(f,k,i): # 撞擊:粉紅衝擊環+碎屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(3): f.ring(.52,.5,.1+.15*j*e,.04,['#f28ab8','#e85a9a','#ffd0e4'][j],a,flat=.92)
    debris(f,k,9500,['#ffd0e4','#f28ab8','#8ad4f2'],18,.52,.5,.36,.18)
def granbull_sting(f,k,i): # 致命刺擊:雙獠牙錐合攏刺入+粉紫碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3));g=.2-.12*e
    f.poly([(.38,.5-g-.08),(.68,.5),(.38,.5-g+.01)],'#f4f1ea',a)
    f.poly([(.38,.5+g+.08),(.68,.5),(.38,.5+g-.01)],'#e8e0d8',a)
    debris(f,k,9600,['#e8a8c8','#b85a9a','#ffffff'],18,.62,.5,.34,.16)
def heatran_blast(f,k,i): # 鋼鐵爆炸:鋼片爆散+熔岩火舌
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(4): f.flame(.32+j*.12,.8,.15,.36*e,'#e85a1e',a=a,phase=i*.6+j*1.3)
    debris(f,k,9700,['#c8ccd4','#8a8f9a','#ffb84a'],26,.5,.48,.4,.22)
def larvitar_crunch(f,k,i): # 咬碎:岩齒咬合+碎石
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.jaws(e,.5,.5,.25,'#e8e4d8',a,n=5)
    debris(f,k,9800,['#a8b87a','#7a8a4a','#d8d0b8'],20,.5,.55,.36,.24)
def shuppet_shot(f,k,i): # 陰森射擊:暗紫影團爆+紫晶片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    f.smoke(.5,.5,.2*e,'#4a3a7a',a*.7,seed=9900)
    f.smoke(.56,.46,.13*e,'#6a5aa8',a*.65,seed=9901)
    debris(f,k,9950,['#b8a8e8','#6a5aa8','#e8e0ff'],20,.52,.5,.38,.08)
def ralts_call(f,k,i): # 呼喚:粉綠聲波環往外擴+光點
    k=.04+k*.96;a=out(k)
    for j in range(3):
        t=min(1,max(0,k*1.3-j*.18))
        if t>0: f.ring(.5,.5,.1+.32*ease(t),.032,['#e87ab8','#8ad8a8','#ffb8e0'][j],a,flat=.94)
    debris(f,k,10050,['#ffb8e0','#a8e8c8','#ffffff'],14,.5,.5,.36,-.05)
def zeraora_volt(f,k,i): # 強力伏特:黃藍閃電劈落+電火花
    k=.04+k*.96;a=out(k)
    f.bolt(.62,.08,.48,.82,10100+i,.035,'#ffd82a',a)
    f.bolt(.38,.14,.55,.78,10200+i,.024,'#4ac8f2',.85*a)
    debris(f,k,10300,['#ffe87a','#ffd82a','#8ad8f2'],20,.52,.6,.36,.18)

save('dragonair-whip',dragonair_whip,['#6a9ad8','#eaf4ff','#2e4a8a'],'rush')
save('slowpoke-tail',slowpoke_tail,['#7ac8e8','#bfeaff','#2e6a9a'],'still',on='ground')
save('snorunt-chill',snorunt_chill,['#8ad4f2','#ffffff','#0a2a3a'],'shot')
save('charmander-ember',charmander_ember,['#f27a2a','#ffe8a8','#8a3a0a'],'shot',name='火種',moves=['小火龍|火種'])
save('snubbull-impact',snubbull_impact,['#f28ab8','#ffd0e4','#9a3a6a'],'rush',name='撞擊',moves=['布魯|撞擊'])
save('granbull-sting',granbull_sting,['#e8a8c8','#ffffff','#7a2a5a'],'rush',name='致命刺擊',moves=['布魯皇|致命刺擊'])
save('heatran-blast',heatran_blast,['#e85a1e','#ffb84a','#4a2a1a'],'shot',name='鋼鐵爆炸',moves=['席多藍恩|鋼鐵爆炸'])
save('larvitar-crunch',larvitar_crunch,['#a8b87a','#e8e4d8','#4a5a2a'],'rush',name='咬碎',moves=['幼基拉斯|咬碎'])
save('shuppet-shot',shuppet_shot,['#6a5aa8','#b8a8e8','#241a4a'],'shot',name='陰森射擊',moves=['怨影娃娃|陰森射擊'])
save('ralts-call',ralts_call,['#e87ab8','#ffb8e0','#7a2a5a'],'still',name='呼喚',moves=['拉魯拉絲|呼喚'])
save('zeraora-volt',zeraora_volt,['#ffd82a','#ffe87a','#8a6a0a'],'rush',name='強力伏特',moves=['捷拉奧拉|強力伏特'])

# 併share（不加rev，第一招不動）
SHARE={'share-fire':['小火龍|火花','席多藍恩|灼熱'],'share-claw-normal':['小火龍|火之爪','捷拉奧拉|抓'],
'share-bite':['布魯皇|咬住','火箭隊的幼基拉斯|嚼山'],'share-impact':['幼基拉斯|頭錘','拉魯拉絲|頭錘','席多藍恩|砸碎'],
'share-ghost':['怨影娃娃|垂吊'],'share-metal':['席多藍恩|鐵之光炮']}
if len(sys.argv)<=1:
    for key,moves in SHARE.items():
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp));added=[]
        for mv in moves:
            if mv not in m['moves']: m['moves'].append(mv);added.append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'+share',added)
