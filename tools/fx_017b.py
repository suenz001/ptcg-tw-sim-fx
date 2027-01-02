#!/usr/bin/env python3
# 小秘書提供：017批第2輪特效。新招牌10，白星0個，全用材質打中；禁身體部位；水招優先share（本輪波加曼啄為招牌、無新水柱招）。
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

def grookey_branch(f,k,i): # 木枝突刺:斜刺弧+木屑葉片,不畫木枝本體
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.28))
    f.slash(.52,.5,.4,-.7,e,'#8a5a2a',a)
    f.slash(.52,.5,.33,-.7,e,'#c89858',.9*a)
    leaves(f,k,11100,['#5ab84a','#8ad86a','#3a8a3a'],12,.58,.45)
    debris(f,k,11150,['#c89858','#8a5a2a'],12,.6,.5,.32,.2)
def poltchageist_tea(f,k,i): # 上茶:綠抹茶液澆淋+蒸氣白霧+茶滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(6):
        rd=random.Random(11200+j)
        f.goo([(.3+j*.08,.3+.35*e*(.6+rd.random()*.6),.035+rd.random()*.025)],'#5aa83a',a)
    f.smoke(.5,.34,.14*e,'#f4eaff',a*.5,seed=11250)
    f.ring(.5,.74,.12+.24*e,.03,'#7ac85a',a,flat=.28)
    debris(f,k,11280,['#b8e8a8','#5aa83a'],12,.5,.6,.3,.15)
def pupitar_sand(f,k,i): # 沙沫:沙粒噴散+泡沫泡+地面沙環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    debris(f,k,11300,['#d8b878','#b89858','#f0dcb0'],26,.5,.5,.4,.3)
    for j in range(8):
        rd=random.Random(11350+j);t=ease(min(1,k*1.2))
        f.goo([(.5+(rd.random()-.5)*.55*t,.42+(rd.random()-.5)*.4*t,.03+rd.random()*.03)],'#eaf6ff',a*.9)
    f.ring(.5,.8,.14+.28*e,.035,'#d8b878',a,flat=.24)
def piplup_peck(f,k,i): # 啄:黃三角啄擊+藍羽屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.poly([(.34,.36),(.72,.5),(.34,.64)],'#f2b82a',a)
    f.poly([(.4,.42),(.64,.5),(.4,.58)],'#ffd86a',.9*a)
    leaves(f,k,11400,['#3a7ac8','#8ac8f2','#eaf6ff'],10,.58,.5)
def charmeleon_blast(f,k,i): # 高溫爆破:大火舌爆開+餘燼+黑煙
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(5): f.flame(.26+j*.12,.82,.17,.42*e,'#e85a1e',a=a,phase=i*.6+j*1.2)
    f.smoke(.5,.3,.15*e,'#4a3a3a',a*.55,seed=11500)
    debris(f,k,11550,['#ffb84a','#f27a2a','#ffe8a8'],22,.5,.5,.4,.1)
def tarountula_thread(f,k,i): # 猛撞:白絲線圈纏繞收緊+綠黃碎屑
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(3): f.ring(.5,.5,.34-.12*e+j*.07,.026,['#ffffff','#e8f0e0','#c8d8b8'][j],a,flat=.9)
    debris(f,k,11600,['#a8d86a','#f2d84a','#ffffff'],16,.5,.5,.36,.18)
def porygon_hack(f,k,i): # 駭客攻擊:粉藍數位方塊錯位爆散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    for j in range(14):
        rd=random.Random(11700+j);ang=rd.random()*6.283;v=.38*e*(.4+.6*rd.random())
        x,y=.5+math.cos(ang)*v,.5+math.sin(ang)*v*.8;s=.035+rd.random()*.04
        f.poly([(x-s,y-s),(x+s,y-s),(x+s,y+s),(x-s,y+s)],['#f28ab8','#6ac8e8','#e85a9a','#a8e0f8'][j%4],a)
def porygon2_command(f,k,i): # R指令:同心方框收縮+方塊環繞
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(3):
        s=.36-.16*e+j*.09;c=['#e85a7a','#6ab8e8','#f2a8c0'][j]
        for (x0,y0,x1,y1) in [(.5-s,.5-s,.5+s,.5-s),(.5+s,.5-s,.5+s,.5+s),(.5+s,.5+s,.5-s,.5+s),(.5-s,.5+s,.5-s,.5-s)]:
            f.streak(x0,y0,math.atan2(y1-y0,x1-x0),0,math.hypot(x1-x0,y1-y0),.02,c,a)
    debris(f,k,11800,['#f2a8c0','#6ab8e8'],12,.5,.5,.34,.05)
def spidops_web(f,k,i): # 火箭猛攻:白蛛網網面張開+綠碎片
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(8):
        ang=j*6.283/8+.4
        f.streak(.5,.5,ang,0,.4*e,.016,'#ffffff',a)
    for j in range(3): f.ring(.5,.5,(.13+j*.12)*e,.016,'#eef4e8',a,flat=.95)
    debris(f,k,11900,['#7ab84a','#4a7a3a','#d8e8c8'],16,.5,.5,.38,.18)
def sneasel_ambush(f,k,i): # 暗算:黑煙+粉紫彎月斬弧
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.smoke(.46,.5,.2*e,'#2a2438',a*.7,seed=12000)
    f.slash(.54,.5,.4,-.6,e,'#e87ab8',a)
    f.slash(.54,.5,.32,-.6,e,'#7a4a9a',.9*a)
    debris(f,k,12050,['#b8a8d8','#4a3a6a','#f2c8e0'],16,.56,.5,.36,.12)

save('grookey-branch',grookey_branch,['#5ab84a','#c89858','#2a5a2a'],'rush',name='木枝突刺',moves=['敲音猴|木枝突刺'])
save('poltchageist-tea',poltchageist_tea,['#5aa83a','#b8e8a8','#2a5a1a'],'shot',name='上茶',moves=['斯魔茶|上茶'])
save('pupitar-sand',pupitar_sand,['#d8b878','#eaf6ff','#8a6a3a'],'rush',name='沙沫',moves=['沙基拉斯|沙沫'])
save('piplup-peck',piplup_peck,['#f2b82a','#8ac8f2','#2a4a7a'],'rush',name='啄',moves=['波加曼|啄'])
save('charmeleon-blast',charmeleon_blast,['#e85a1e','#ffb84a','#5a2a0a'],'shot',shake=16,stop=460,name='高溫爆破',moves=['火恐龍|高溫爆破'])
save('tarountula-thread',tarountula_thread,['#ffffff','#a8d86a','#5a7a3a'],'rush',name='猛撞',moves=['火箭隊的團珠蛛|猛撞'])
save('porygon-hack',porygon_hack,['#f28ab8','#6ac8e8','#7a2a5a'],'shot',name='駭客攻擊',moves=['火箭隊的多邊獸|駭客攻擊'])
save('porygon2-command',porygon2_command,['#e85a7a','#6ab8e8','#5a2a4a'],'shot',name='R指令',moves=['火箭隊的多邊獸Ⅱ|R指令'])
save('spidops-web',spidops_web,['#7ab84a','#ffffff','#2a4a2a'],'rush',name='火箭猛攻',moves=['火箭隊的操陷蛛|火箭猛攻'])
save('sneasel-ambush',sneasel_ambush,['#7a4a9a','#e87ab8','#1a1428'],'rush',name='暗算',moves=['火箭隊的狃拉|暗算'])

SHARE={'share-impact':['敲音猴|踢飛','沙基拉斯|猛撞','沙基拉斯|頭突','波加曼|撞擊'],
'share-fire':['火恐龍|吐火'],'share-claw-dark':['火箭隊的狃拉|抓','狃拉|抓'],
'share-tea':['斯魔茶|偷襲']}
if len(sys.argv)<=1:
    for key,moves in SHARE.items():
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp));added=[]
        for mv in moves:
            if mv not in m['moves']: m['moves'].append(mv);added.append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'+share',added)
