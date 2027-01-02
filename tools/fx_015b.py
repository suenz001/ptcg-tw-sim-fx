#!/usr/bin/env python3
# 小秘書提供：015批第2輪特效。禁身體部位；同排法最多2；水招併share-water。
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

def crescent(f,cx,cy,r,col,a):
    pts=[]
    for j in range(25):
        t=-2.2+j/24*4.4;pts.append((cx+math.cos(t)*r,cy+math.sin(t)*r))
    for j in range(24,-1,-1):
        t=-2.2+j/24*4.4;pts.append((cx+r*.38+math.cos(t)*r*.82,cy+math.sin(t)*r*.92))
    f.poly(pts,col,a)

def cresselia_moon(f,k,i): # 月光爆破:大彎月+粉緞帶弧+星爆
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    crescent(f,.46,.46,.34*e,'#ffe98a',a);crescent(f,.44,.44,.30*e,'#fff6c8',.8*a)
    for j,ang in enumerate([-.7,.15,.95]):
        f.slash(.5,.52,.42,ang,e,'#ff9ad4' if j%2 else '#c89aff',.75*a)
    f.star(.62,.46,.20*e*(1-.35*k),'#ffffff',.9*a,n=8,seed=21)
    for j in range(12):
        rd=random.Random(6100+j);t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.4*ease(t)
            f.star(.5+math.cos(ang)*v,.48+math.sin(ang)*v,.04,'#ffd7f2',a*(1-t),n=5,seed=j)

def grapploct_rage(f,k,i): # 觸手激怒:怒紋十字+吸盤圓環列+撞擊星(無觸手)
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    # anger vein: 4 rounded bars crossing
    for ang in [.78,2.36,3.93,5.5]:
        f.streak(.5,.28,ang,.04,.18*e,.075,'#e83a2e',a)
        f.streak(.5,.28,ang,.04,.18*e,.04,'#ffb84d',a)
    for j in range(7): # suction rings scattered low
        rd=random.Random(6200+j);x=.18+rd.random()*.64;y=.62+rd.random()*.24
        f.ring(x,y,.045+.03*e,.02,'#3a5ad2' if j%2 else '#ffd94d',.9*a)
        f.ring(x,y,.02,.012,'#ffffff',.8*a)
    f.star(.5,.72,.18*e*(1-.4*k),'#ffffff',.85*a,n=9,seed=22)

def vulpix_ember(f,k,i): # 火種:小火苗種子散落燃起
    k=.04+k*.96;a=out(k)
    for j in range(9):
        rd=random.Random(6300+j);t=(k-j*.06)/.8
        if 0<t<1:
            x=.16+j*.085+(rd.random()-.5)*.05;y=.78-.30*math.sin(t*3.14)-.08*t
            f.flame(x,y,.055,.16*(1-t*.4),'#ff7a2e',core='#ffe98a',a=a*(1-t*.4),phase=j)
            f.goo([(x,y+.09,.025)],'#8a4a1e',a)
    f.star(.5,.55,.14*ease(min(1,k/.4))*(1-.4*k),'#fff3b0',.7*a,n=8,seed=23)

def golisopod_slash(f,k,i): # 要害斬:兩道灰刃弧交叉偏右+水滴
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.35))
    f.claw(.56,.5,.42*e,-0.55,'#dfe8ee',a,n=1)
    f.claw(.56,.5,.42*e,0.55,'#8ab8d2',a,n=1)
    f.claw(.56,.5,.36*e,-0.55,'#ffffff',.6*a,n=1)
    f.star(.68,.5,.16*e*(1-.4*k),'#ffffff',.9*a,n=8,seed=24)
    for j in range(14):
        rd=random.Random(6400+j);t=(k-rd.random()*.25)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.38*ease(t)
            f.goo([(.55+math.cos(ang)*v,.5+math.sin(ang)*v+.15*t*t,.03)],'#7ac8ee',a*(1-t*.5))

def glaceon_icicle(f,k,i): # 冰柱飛彈:冰錐斜落齊射
    k=.04+k*.96;a=out(k)
    for j in range(7):
        t=(k-j*.07)/.75
        if 0<t<1:
            x=.12+j*.11+.18*ease(t);y=.08+.68*ease(t)
            f.shard(x,y,.11,2.25,'#bfeaff' if j%2 else '#6ac8ee',a)
            f.shard(x,y,.07,2.25,'#ffffff',.8*a)
            if t>.75: f.star(x,y+.05,.09,'#ffffff',a*(1-t)*3,n=7,seed=j)
    f.ring(.55,.84,.3*ease(min(1,k/.5)),.03,'#bfeaff',.6*a,flat=.25)

def bergmite_breath(f,k,i): # 冰息:左向右雪花冰晶錐散
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.5))
    for j in range(26):
        rd=random.Random(6500+j);u=rd.random()*e
        x=.08+.8*u;y=.5+(rd.random()-.5)*(.12+.55*u)
        if j%3==0: f.shard(x,y,.05,rd.random()*3,'#bfeaff',a)
        else: f.star(x,y,.035,'#ffffff',a,n=6,seed=j)
    for j in range(3):
        f.streak(.1,.5,-.32+j*.32,.02,.55*e,.035,'#d8f4ff',.55*a)

def avalugg_collapse(f,k,i): # 冰山崩裂:大冰塊墜落+地面裂痕
    k=.04+k*.96;a=out(k)
    for j in range(5):
        rd=random.Random(6600+j);t=(k-j*.08)/.7
        if 0<t<1:
            x=.2+j*.15;y=.12+.58*ease(t)
            f.rock(x,y,.13,.16,'#cfeaff' if j%2 else '#8ac8e8',a,seed=660+j,lean=(rd.random()-.5)*.6)
            f.rock(x-.02,y-.03,.07,.08,'#ffffff',.7*a,seed=670+j)
    e=ease(min(1,k/.45))
    pts=[(.5+math.cos(t)*.36*e,.82+math.sin(t)*.07*e) for t in [j/24*6.283 for j in range(25)]]
    f.poly(pts,'#2a4a5e',.45*a)
    for j in range(7):
        f.streak(.5,.82,j/7*6.283,.05,.34*e,.016,'#ffffff',.7*a)

def eiscue_headbutt(f,k,i): # 嚴寒頭錘:霜凍撞擊星+冰裂環+雪
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.3))
    f.star(.5,.48,.34*e,'#bfeaff',a,n=9,seed=25,inner=.55)
    f.star(.5,.48,.22*e,'#ffffff',a,n=9,seed=26,inner=.5)
    for j in range(3):
        t=(k-j*.15)/.7
        if 0<t<1: f.ring(.5,.48,.1+.36*ease(t),.03,'#6ac8ee',.8*a*(1-t))
    for j in range(16):
        rd=random.Random(6700+j);t=(k-rd.random()*.2)/.7
        if 0<t<1:
            ang=rd.random()*6.283;v=.4*ease(t)
            f.star(.5+math.cos(ang)*v,.48+math.sin(ang)*v+.1*t*t,.035,'#ffffff',a*(1-t),n=6,seed=j)

def aurorus_aurora(f,k,i): # 冰冷寒氣/極光:垂幕波浪帶+雪
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.45))
    cols=['#8affc8','#ffe98a','#ff9ad4','#9ad4ff']
    for b in range(4):
        pts=[]
        for j in range(17):
            u=j/16;x=.12+.76*u;y=.14+b*.09+.07*math.sin(u*9+b*1.7+i*.35)
            pts.append((x,y))
        for j in range(16,-1,-1):
            u=j/16;x=.12+.76*u;y=.30+b*.09+.07*math.sin(u*9+b*1.7+i*.35)+.22*e
            pts.append((x,y))
        f.poly(pts,cols[b],.32*a)
    for j in range(18):
        rd=random.Random(6800+j);x=.1+rd.random()*.8;y=.25+rd.random()*.6
        f.star(x,y,.03,'#ffffff',a,n=6,seed=j)

def amaura_wind(f,k,i): # 冰凍之風:橫向風線卷+雪花
    k=.04+k*.96;a=out(k);e=ease(min(1,k/.5))
    for j in range(5):
        y=.22+j*.14
        pts=[]
        for s in range(17):
            u=s/16*e;pts.append((.06+.88*u,y+.05*math.sin(u*10+j*2+i*.5)))
        for s in range(16,-1,-1):
            u=s/16*e;pts.append((.06+.88*u,y+.035+.05*math.sin(u*10+j*2+i*.5)))
        f.poly(pts,'#d8f4ff' if j%2 else '#8ad4f2',.75*a)
    for j in range(20):
        rd=random.Random(6900+j);u=(rd.random()+k*.7)%1
        f.star(.08+.84*u,.15+rd.random()*.7,.035,'#ffffff',a,n=6,seed=j)

if __name__=='__main__':
    W=sys.argv[1:]
    def save2(key,*a,**kw):
        if not W or key in W: save(key,*a,**kw)
    save2('cresselia-moon',cresselia_moon,['#ff9ad4','#ffe98a','#3a1440'],'still',name='月光爆破',moves=['克雷色利亞|月光爆破'],scale=1.35)
    save2('grapploct-rage',grapploct_rage,['#e83a2e','#ffd94d','#2a0a08'],'rush',name='觸手激怒',moves=['八爪武師|觸手激怒'],shake=16,stop=460)
    save2('vulpix-ember',vulpix_ember,['#ff7a2e','#ffe98a','#4a1e00'],'still',name='火種',moves=['六尾|火種'],on='ground',scale=1.3)
    save2('golisopod-slash',golisopod_slash,['#8ab8d2','#ffffff','#10283a'],'rush',name='要害斬',moves=['具甲武者|要害斬'],shake=16,stop=460)
    save2('glaceon-icicle',glaceon_icicle,['#6ac8ee','#ffffff','#0a2a3a'],'still',name='冰柱飛彈',moves=['冰伊布|冰柱飛彈'],scale=1.35)
    save2('bergmite-breath',bergmite_breath,['#8ad4f2','#ffffff','#0a2a3a'],'shot',name='冰息',moves=['冰寶|冰息'],scale=1.3)
    save2('avalugg-collapse',avalugg_collapse,['#8ac8e8','#ffffff','#0a2a3a'],'rush',name='冰山崩裂',moves=['冰岩怪|冰山崩裂'],on='ground',shake=18,stop=480,scale=1.4)
    save2('eiscue-headbutt',eiscue_headbutt,['#6ac8ee','#ffffff','#0a2a3a'],'rush',name='嚴寒頭錘',moves=['冰砌鵝|嚴寒頭錘'],shake=16,stop=460)
    save2('aurorus-aurora',aurorus_aurora,['#8affc8','#ff9ad4','#0a2a24'],'still',name='冰冷寒氣',moves=['冰雪巨龍|冰冷寒氣'],scale=1.25)
    save2('amaura-wind',amaura_wind,['#8ad4f2','#ffffff','#0a2a3a'],'shot',name='冰凍之風',moves=['冰雪龍|冰凍之風'],scale=1.35)
    for key,add in ([] if W else [('share-fighting',['八爪武師|劈打']),
                     ('share-fire',['六尾|烈焰']),
                     ('share-impact',['六尾|猛撞','冰砌鵝|撞擊']),
                     ('share-water',['具甲武者|潛力'])]):
        mp=os.path.join(ROOT,key,'meta.json');m=json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m,open(mp,'w'),ensure_ascii=False,indent=2);print(key,'moves',len(m['moves']),'rev',m['rev'])
