#!/usr/bin/env python3
# 小秘書提供：016批第5輪特效。新招牌10，白星0個，全用材質打中；禁身體部位。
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

def slowpoke_tail(f,k,i): # 垂尾巴:粉紅垂釣弧線+水泡垂落
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.vine((.18,.12),(.62,.62),.32,.05,'#f2a8c0',a,grow=e,leaves=0)
    f.vine((.18,.12),(.62,.62),.32,.022,'#ffd8e8',a,grow=e,leaves=0)
    f.ring(.64,.78,.26*e,.03,'#7ac8e8',.85*a,flat=.25)
    drops(f,k,7100,['#bfeaff','#f2a8c0'],16,.64,.62)
def froakie_bounce(f,k,i): # 活蹦亂跳:三道彈跳塵環+白泡
    k=.04+k*.96;a=out(k)
    for j in range(3):
        t=min(1,max(0,k*1.3-j*.18));cx=.28+j*.24
        if t>0: f.ring(cx,.8,.2*ease(t),.032,'#8ad8f2' if j%2 else '#3a9ad8',a,flat=.24)
    for j in range(14):
        rd=random.Random(7200+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.goo([(.2+rd.random()*.62,.78-.42*math.sin(t*3.14),.03+rd.random()*.03)],'#ffffff' if j%2 else '#bfeaff',a*(1-t*.3))
    debris(f,k,7250,['#bfeaff','#3a9ad8'],10,.52,.6,.32,.2)
def frogadier_blade(f,k,i): # 水之刀鋒:深藍水刃斜斬+水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.slash(.5,.5,.44,-.7,e,'#1e5a9a',a)
    f.slash(.5,.5,.36,-.7,e,'#7ad8f2',.9*a)
    drops(f,k,7300,['#bfeaff','#2e8ac8','#ffffff'],20,.55,.5)
def dragonair_whip(f,k,i): # 尾鞭:藍白鞭弧+寶珠光點
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    f.vine((.12,.78),(.78,.3),-.38,.055,'#6a9ad8',a,grow=e,leaves=0)
    f.vine((.12,.78),(.78,.3),-.38,.024,'#eaf4ff',a,grow=e,leaves=0)
    for j in range(3):
        f.goo([(.68+j*.09,.36-j*.05,.045-j*.008)],'#2e6ac8',a)
    debris(f,k,7400,['#bfe0ff','#6a9ad8','#ffffff'],16,.62,.42,.34,.12)
def kirlia_shot(f,k,i): # 精神射擊:紫同心環+晶片放射
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    for j in range(3):
        f.ring(.52,.5,.12+.15*j*e,.028,['#e87ab8','#a85ad8','#5a3a9a'][j],a,flat=.92)
    debris(f,k,7500,['#ffb8e0','#a85ad8','#ffffff'],22,.52,.5,.38,.06)
def dolliv_nutrient(f,k,i): # 營養素:金綠油滴垂落+葉+回復環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(12):
        rd=random.Random(7600+j);t=min(1,max(0,k*1.25-rd.random()*.35))
        if t>0: f.goo([(.24+rd.random()*.54,.14+.58*t,.032+rd.random()*.02)],'#d8c83a' if j%2 else '#8ac83a',a)
    for j in range(8):
        rd=random.Random(7650+j)
        f.leaf(.25+rd.random()*.52,.3+rd.random()*.42,.07,rd.random()*6.28,'#4a9a3a' if j%2 else '#8ad85a',a)
    f.ring(.5,.82,.32*e,.032,'#a8e87a',.85*a,flat=.24)
def bulbasaur_seed(f,k,i): # 寄生種子:種子爆開+藤蔓環收緊
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.38))
    f.goo([(.5,.46,.09*e)],'#3a7a3a',a); f.goo([(.5,.42,.05*e)],'#a8d85a',a)
    for j in range(5):
        ang=j/5*6.283+k*1.2
        f.vine((.5+math.cos(ang)*.42,.5+math.sin(ang)*.36),(.5,.5),.16,.038,'#2e6a2e' if j%2 else '#5aa83a',a,grow=e,leaves=2)
    debris(f,k,7700,['#a8d85a','#3a7a3a'],14,.5,.5,.34,.18)
def ivysaur_razor(f,k,i): # 飛葉快刀:大葉片旋飛+粉花瓣
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.32))
    for j in range(9):
        ang=j/9*6.283+k*2.2;r=.38*e
        f.leaf(.5+math.cos(ang)*r,.5+math.sin(ang)*r*.82,.13,ang+1.2,'#2e8a4a' if j%2 else '#6ac86a',a)
    for j in range(7):
        rd=random.Random(7800+j);t=(k-rd.random()*.3)/.7
        if 0<t<1: f.leaf(.25+rd.random()*.55,.25+rd.random()*.5,.07,rd.random()*6.28,'#f27a9a',a*(1-t*.3))
    debris(f,k,7850,['#a8e8a8','#2e8a4a'],10,.5,.5,.34,.15)
def milcery_kiss(f,k,i): # 吸取之吻:奶油愛心+奶油滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    def heart(cx,cy,s,col,al):
        pts=[]
        for t in range(20):
            th=t/20*6.283
            x=16*math.sin(th)**3; y=13*math.cos(th)-5*math.cos(2*th)-2*math.cos(3*th)-math.cos(4*th)
            pts.append((cx+x*s/16,cy-y*s/16))
        f.poly(pts,col,al)
    heart(.52,.48,.3*e,'#f2b8d0',a); heart(.52,.48,.19*e,'#fff3d8',.95*a)
    drops(f,k,7900,['#fff3d8','#f2d8a8'],14,.52,.52)
def seel_bubble(f,k,i): # 泡沫吸取:泡泡往中心吸入+水花環
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.4))
    for j in range(18):
        rd=random.Random(8000+j);ang=rd.random()*6.283;r=.44-.3*e*(0.6+0.4*rd.random())
        f.ring(.5+math.cos(ang)*r,.5+math.sin(ang)*r*.82,.045+rd.random()*.035,.014,'#bfeaff' if j%2 else '#5ab8e8',a,flat=.95)
    f.ring(.5,.8,.3*e,.03,'#7ac8e8',.85*a,flat=.24)
    drops(f,k,8050,['#bfeaff','#ffffff'],10,.5,.55)

save('slowpoke-tail',slowpoke_tail,['#f2a8c0','#ffd8e8','#c86a8a'],'still',name='垂尾巴',moves=['呆呆獸|垂尾巴'])
save('froakie-bounce',froakie_bounce,['#3a9ad8','#bfeaff','#1e5a8a'],'rush',name='活蹦亂跳',moves=['呱呱泡蛙|活蹦亂跳'])
save('frogadier-blade',frogadier_blade,['#2e8ac8','#bfeaff','#143a6e'],'rush',name='水之刀鋒',moves=['呱頭蛙|水之刀鋒'])
save('dragonair-whip',dragonair_whip,['#6a9ad8','#eaf4ff','#2e4a8a'],'rush',name='尾鞭',moves=['哈克龍|尾鞭'])
save('kirlia-shot',kirlia_shot,['#a85ad8','#ffb8e0','#4a2a7a'],'shot',name='精神射擊',moves=['奇魯莉安|精神射擊'])
save('dolliv-nutrient',dolliv_nutrient,['#8ac83a','#f2e88a','#3a6a2a'],'still',name='營養素',moves=['奧利紐|營養素'])
save('bulbasaur-seed',bulbasaur_seed,['#5aa83a','#d8f2a8','#245a24'],'shot',name='寄生種子',moves=['妙蛙種子|寄生種子'])
save('ivysaur-razor',ivysaur_razor,['#3a9a4a','#c8f2b8','#1e5a2e'],'shot',name='飛葉快刀',moves=['妙蛙草|飛葉快刀'])
save('milcery-kiss',milcery_kiss,['#f2b8d0','#fff3d8','#c86a9a'],'still',name='吸取之吻',moves=['小仙奶|吸取之吻'])
save('seel-bubble',seel_bubble,['#5ab8e8','#dffaff','#2e6a9a'],'shot',name='泡沫吸取',moves=['小海獅|泡沫吸取'])

# 併share（不加rev，第一招不動）
SHARE={'share-impact':['呆呆獸|撞擊','呆呆獸|頭錘','呱呱泡蛙|拍擊','奧利紐|撞擊','小仙奶|撞擊'],
'share-water':['呆呆獸|水槍','呱呱泡蛙|水槍','呱呱泡蛙|潑水','呱頭蛙|麻麻水','呱頭蛙|飛濺','小海獅|潑水','小海獅|飛濺'],
'share-psychic':['呆呆獸|超念力','小仙奶|囈語'],
'share-leaf':['妙蛙種子|束縛']}
for key,adds in SHARE.items():
    mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp))
    for mv in adds:
        if mv not in m['moves']: m['moves'].append(mv);print('share+',key,mv)
    json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2)
