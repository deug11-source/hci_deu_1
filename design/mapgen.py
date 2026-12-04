import re,math
p='design/prototype.html';s=open(p).read()
# official names/numbers (deu.ac.kr campus map). Positions: Naver Map labels; * = placed from the school guide map (estimate)
B=[('23','정보공학관',803,79),('21','건윤관',681,199),('20','산학협력관',644,383),('22','공학관',786,414),('17','음악관',412,362),
   ('19','지천관',587,415),('18','창의관',622,518),('16','생활과학관',382,538),('15','의료보건관',356,648),('12','중앙도서관',558,718),
   ('11','효민체육관',770,672),('13','성파글로벌관',363,769),('14','제2효민생활관',140,705),('25','학생군사교육단',963,800),
   ('8','수덕전',522,857),('10','제2인문관',725,850),('9','제1인문관',660,975),('26','행복기숙사',354,842),
   ('5','국제관',179,961),('7','상영관',516,972),('6','동의스포츠센터',535,1073),('','효민원',300,1055),
   ('3','상경관',185,1170),('1','대학본관',330,1168),('2','법정관',479,1188),('24','제1효민생활관',1054,520)]
FS=18
FPW,FPH=14,80  # 건물 블록 = 이름표 폭+14, 높이 80
def wd(n,nm): return (len(nm)+(len(n)*0.6+0.5 if n else 0))*FS*0.98+28
roads=['M490 -40 L490 240 L492 450','M492 450 L470 600 L458 760 L455 860 L440 990 L418 1120 L408 1215',
       'M430 420 L360 420 L262 560 L252 700 L255 820 L270 960 L290 1110 L180 1100','M180 1100 L540 1140 L545 1250 L500 1300 L360 1265 L180 1265',
       'M330 1205 L520 1235','M440 990 L490 1035 L572 985 L620 900 L658 816 L680 724',
       'M545 1250 L597 1129 L711 1037 L784 942 L826 801 L884 668 L905 632 L931 564 L890 320',
       'M492 450 L670 455 L720 370 L770 250 L800 90','M490 240 L510 330 L640 345 L655 250','M270 960 L455 880']
# 건물 모양 (가로 w, 세로 h, 두께 t, 기울기 각도). 네이버 지도 모양을 보고 임의로 정함
def _R(w,h,t=0): return [[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
def _L(w,h,t): return [[(-w/2,-h/2),(w/2,-h/2),(w/2,-h/2+t),(-w/2+t,-h/2+t),(-w/2+t,h/2),(-w/2,h/2)]]
def _J(w,h,t): return [[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(w/2-t,h/2),(w/2-t,-h/2+t),(-w/2,-h/2+t)]]
def _U(w,h,t): return [[(-w/2,-h/2),(-w/2+t,-h/2),(-w/2+t,h/2-t),(w/2-t,h/2-t),(w/2-t,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
def _T(w,h,t): return [[(-w/2,-h/2),(w/2,-h/2),(w/2,-h/2+t),(t/2,-h/2+t),(t/2,h/2),(-t/2,h/2),(-t/2,-h/2+t),(-w/2,-h/2+t)]]
def _O(w,h,t): return _R(w,h)+[[(-w/2+t,-h/2+t),(-w/2+t,h/2-t),(w/2-t,h/2-t),(w/2-t,-h/2+t)]]
def _E(w,h,t):
    q=(w-t)/2; return [[(-w/2,h/2),(-w/2,-h/2),(-w/2+t,-h/2),(-w/2+t,h/2-t),(-t/2,h/2-t),(-t/2,-h/2),(t/2,-h/2),(t/2,h/2-t),(w/2-t,h/2-t),(w/2-t,-h/2),(w/2,-h/2),(w/2,h/2)]]
def _S(w,h,t): return [[(-w/2,-h/2),(w/6,-h/2),(w/6,-h/2+t),(w/2,-h/2+t),(w/2,h/2),(-w/6,h/2),(-w/6,h/2-t),(-w/2,h/2-t)]]
SH={'정보공학관':(_L,170,96,44,0),'건윤관':(_R,130,58,0,-12),'산학협력관':(_T,97,48,29,0),'공학관':(_J,92,150,42,8),
    '음악관':(_U,130,88,38,0),'지천관':(_S,144,49,31,0),'창의관':(_R,210,50,0,-4),'생활과학관':(_E,129,58,27,0),
    '의료보건관':(_L,168,72,38,180),'중앙도서관':(_O,150,104,40,0),'효민체육관':(_R,166,75,0,-14),'성파글로벌관':(_R,161,46,0,3),
    '제2효민생활관':(_U,196,86,40,180),'학생군사교육단':(_L,210,80,38,16),'수덕전':(_J,87,143,49,6),'제2인문관':(_R,130,46,0,-70),
    '제1인문관':(_R,140,50,0,-62),'행복기숙사':(_O,141,77,34,0),'국제관':(_U,150,92,40,-8),'상영관':(_R,96,38,0,-28),
    '동의스포츠센터':(_R,165,52,0,-6),'상경관':(_L,148,88,40,0),'대학본관':(_U,125,53,30,180),'법정관':(_J,94,52,31,0),'제1효민생활관':(_T,230,82,40,0)}
GARDEN={'효민원'}
def shape_d(nm,x,y):
    f,w,h,t,ang=SH[nm]; c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    out=''
    for poly in f(w,h,t):
        pts=[(x+px*c-py*s_,y+px*s_+py*c) for px,py in poly]
        out+='M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in pts)+' Z'
    return out
STOPS=[(510,470),(460,512),(453,858),(432,926),(417,1093),(893,652)]
STOPL=[(392,468,'동의대학교자연대학'),(443,892,'동의대학교도서관'),(417,1124,'본관'),(893,622,'효민축구장 앞 · 9번 가끔')]
def campus(gid,rot=0,stops=True):
    g=[f'<g id="{gid}">','<rect x="-600" y="-600" width="2300" height="2700" fill="#e2f7e6"/>',
       '<path d="M190 70 L470 0 L500 250 L520 330 L640 120 L780 30 L860 80 L900 300 L1080 520 L1060 860 L760 1000 L640 1050 L560 1320 L300 1460 L170 1300 L160 900 L210 620 L380 300 Z" fill="#d6f0dc"/>']
    def lab(x,y,txt,fs,col):
        t=f' transform="rotate({rot} {x} {y})"' if rot else ''
        return f'<text x="{x}" y="{y+6}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{col}"{t}>{txt}</text>'
    g.append('<ellipse cx="1000" cy="680" rx="72" ry="58" fill="#bfe8c6" stroke="#fff" stroke-width="3"/>'+lab(1000,680,'효민축구장',16,'#3d6b4a'))
    g.append('<ellipse cx="350" cy="1350" rx="80" ry="58" fill="#bfe8c6" stroke="#fff" stroke-width="3"/>'+lab(350,1350,'효민야구장',16,'#3d6b4a'))
    g.append('<ellipse cx="352" cy="952" rx="44" ry="18" fill="#bfe3f7"/>'+lab(352,953,'혜안지',14,'#3d5b6b'))
    g.append('<rect x="560" y="1020" width="50" height="58" rx="12" fill="#bfe3f7" transform="rotate(25 585 1049)"/>'+lab(522,1058,'정심정',14,'#3d5b6b'))
    for d in roads: g.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>')
    g.append('<circle cx="485" cy="490" r="26" fill="#fff"/><circle cx="485" cy="490" r="12" fill="#bfe8c6"/><circle cx="408" cy="1215" r="16" fill="#fff"/>')
    # 건물 모양: 네이버 지도의 건물 모양(긴 막대, ㄱ자, ㄷ자, 가운데 마당 등)을 본떠 임의로 그림. 실제 위치에 고정되어 지도와 함께 돌아감
    import math
    ca,sa=math.cos(math.radians(-rot)),math.sin(math.radians(-rot)); sx,sy=5*ca-5*sa,5*sa+5*ca
    for n,nm,x,y in B:
        if nm in GARDEN:
            g.append(f'<rect x="{x-60}" y="{y-40}" width="120" height="80" rx="26" fill="#c6ebcf" stroke="#fff" stroke-width="3"/><path d="M{x-60} {y} L{x+60} {y} M{x} {y-40} L{x} {y+40}" stroke="#fff" stroke-width="5"/><circle cx="{x}" cy="{y}" r="12" fill="#a9dfb6" stroke="#fff" stroke-width="3"/>')
            continue
        d=shape_d(nm,x,y)
        g.append(f'<g class="fp"><path d="{d}" transform="translate({sx:.1f} {sy:.1f})" fill="#bfe0c8" fill-rule="evenodd"/><path d="{d}" fill="#fff6e6" stroke="#e8cfa3" stroke-width="2.5" stroke-linejoin="round" fill-rule="evenodd"/></g>')
    g.append(f'</g><g id="{gid}L">')   # 건물 이름은 따로: 길 선 위에 얹어서 이름이 가리지 않게
    for n,nm,x,y in B:
        t=f' transform="rotate({rot} {x} {y})"' if rot else ''
        col='#2f6b45' if nm in GARDEN else '#1d2b28'
        g.append(f'<g class="bld"{t}><text x="{x}" y="{y+7}" text-anchor="middle" font-size="{FS}" font-weight="800" fill="{col}" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke">'+(f'<tspan font-weight="900" fill="#0e7f6c">{n}</tspan> ' if n else '')+f'{nm}</text></g>')
    # 버스 정류장 (네이버 지도 위치 + 팀 확인). 이름은 팀이 알려 준 정류장 이름. 쌍으로 있는 곳은 이름표 하나
    if stops:
        for x,y in STOPS:
            t=f' rotate({rot})' if rot else ''
            g.append(f'<g class="stop" transform="translate({x} {y}){t}"><rect x="-13" y="-13" width="26" height="26" rx="7" fill="#fff" stroke="#2f6fe4" stroke-width="3"/><text y="6" text-anchor="middle" font-size="15">🚌</text></g>')
        for x,y,nm in STOPL:
            t=f' transform="rotate({rot} {x} {y})"' if rot else ''
            w=len(nm)*13+16
            g.append(f'<g class="stopn"{t}><rect x="{x-w/2:.0f}" y="{y-12}" width="{w}" height="24" rx="12" fill="#2f6fe4"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{nm}</text></g>')
    g.append(lab(430,34,'정문 방향 ↑' if not rot else '정문 방향',15,'#5b6b67'))
    g.append('</g>')
    return ''.join(g)
# overlap check
bx=[(x-wd(n,nm)*0.43,y-13,x+wd(n,nm)*0.43,y+13,nm) for n,nm,x,y in B]  # 이름 글자 상자
ov=[(a[4],b[4]) for i,a in enumerate(bx) for b in bx[i+1:] if a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]]
print('overlaps',ov)
H=180  # 모든 지도 북쪽이 위: 원래 그림(정문이 위)을 180도 돌려서 보여줌
a=s.index('<defs>');b=s.index('</defs>',a)
s=s[:a]+'<defs>'+campus('campusR',H)+campus('campusN',180,False)+s[b:]
# ---- overlays ----
DEST=lambda rot=0: (f'<g class="dst9"{f" transform=\"rotate({rot} 660 975)\"" if rot else ""}><rect x="574" y="947" width="172" height="56" rx="20" fill="#ff9f6e" stroke="#fff" stroke-width="5"/><text x="660" y="984" text-anchor="middle" font-size="26" font-weight="900" fill="#1d2b28">9 제1인문관</text>'
                     '<rect x="612" y="902" width="96" height="38" rx="19" fill="#1d2b28"/><text x="660" y="928" text-anchor="middle" font-size="19" font-weight="800" fill="#fff">목적지</text></g>')
MAIN='M498 478 L470 600 L458 760 L455 860 L440 990 L490 1035 L600 990'
SC_LIB=('M470 600 L470 690 L530 712','M530 712 L590 735','M590 735 L640 830 L655 945')   # outdoor, indoor(EV 5F), outdoor
SC_SUD=('M458 760 L470 848 L500 858','M500 858 L555 866','M555 866 L630 900 L650 945')
def tag(x,y,txt,rot=0):
    t=f' transform="rotate({rot} {x} {y})"' if rot else ''
    w=len(txt)*15+20
    return f'<g{t}><rect x="{x-w/2}" y="{y-16}" width="{w}" height="32" rx="16" fill="#fff" stroke="#ff9f6e" stroke-width="2.5"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="16" font-weight="800" fill="#9a4a1c">{txt}</text></g>'
def sc_paths(sc,w=9,hl=False):
    o,i,o2=sc; col='#14a38b' if hl else '#ff9f6e'
    return (f'<path d="{o}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {"" if hl else "stroke-dasharray=\"2 12\""}/>'
            f'<path d="{i}" fill="none" stroke="#ff9f6e" stroke-width="{w+2}" stroke-dasharray="3 11" stroke-linecap="round"/>'
            f'<path d="{o2}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {"" if hl else "stroke-dasharray=\"2 12\""}/>')
ME_UP='<path d="M0 0 L-26 -64 A68 68 0 0 1 26 -64 Z" fill="#2f6fe4" fill-opacity=".3"/><circle r="32" fill="#2f6fe4" fill-opacity=".16"/><circle r="13" fill="#2f6fe4" stroke="#fff" stroke-width="5"/>'
ME=lambda x,y,ang: f'<g transform="translate({x} {y}) rotate({ang})">{ME_UP}</g>'
# 2.1 amenity pins follow building list
# 네이버 지도 + 팀 확인(음식점)
AMB={'대학본관':['🏦'],'제2인문관':['🏪'],'상경관':['🏪'],'국제관':['🏪','🍴'],'행복기숙사':['🏪','☕','🍴'],'생활과학관':['🏪'],
     '지천관':['🏪','☕','🍴'],'공학관':['🏪'],'정보공학관':['🏪'],'수덕전':['☕','🍴']}
AMX=[(642,792,'☕')]  # 아마스빈: 중앙도서관과 제2인문관 사이
pins=''.join(f'<g transform="translate({x} {y})"><circle r="16" fill="#fff" stroke="#ff9f6e" stroke-width="3"/><text y="6" text-anchor="middle" font-size="17">{e}</text></g>' for x,y,e in AMX)
for n,nm,x,y in B:
    es=AMB.get(nm,[])
    for k,e in enumerate(es):
        pins+=f'<g transform="translate({x-(len(es)-1)*17+k*34} {y-FPH/2-8})"><circle r="16" fill="#fff" stroke="#ff9f6e" stroke-width="3"/><text y="6" text-anchor="middle" font-size="17">{e}</text></g>'
C21='rotate(180 520 610)'
def up(x,y,inner): return f'<g transform="translate({x} {y}) rotate(180)">{inner}</g>'
pin=lambda e:f'<circle r="21" fill="#fff" stroke="#ff9f6e" stroke-width="3.5"/><text y="8" text-anchor="middle" font-size="22">{e}</text>'
pins21=''.join(up(x,y,pin(e)) for x,y,e in AMX)
for n,nm,x,y in B:
    es=AMB.get(nm,[])
    for k,e in enumerate(es): pins21+=(up(x-72-k*44,y,pin(e)) if nm=='지천관' else up(x-(len(es)-1)*22+k*44,y+34,pin(e)))   # 화면에서 건물 이름 위 (지천관은 이름 오른쪽: 아래 산학협력관·위 내 위치와 겹치지 않게)
stops21=''.join(up(x,y,'<rect x="-15" y="-15" width="30" height="30" rx="8" fill="#fff" stroke="#2f6fe4" stroke-width="3"/><text y="6" text-anchor="middle" font-size="17">🚌</text>') for x,y in STOPS)
stops21+=''.join(up(x,y,f'<rect x="{-(len(nm)*13+16)/2}" y="-12" width="{len(nm)*13+16}" height="24" rx="12" fill="#2f6fe4"/><text y="5" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{nm}</text>') for x,y,nm in STOPL)
svg21=('<svg viewBox="200 330 640 560" preserveAspectRatio="xMidYMid slice" role="img" aria-label="동의대 가야캠퍼스 지도(북쪽이 위)와 내 위치">'
       f'<g transform="{C21}"><use href="#campusN"/><use href="#campusNL"/><g class="ampins">{pins21}</g><g class="stops21">{stops21}</g>'
       f'<g data-v-svg="me">{ME(498,478,180)}'+up(566,486,'<rect x="-44" y="-16" width="88" height="32" rx="16" fill="#fff"/><text y="6" text-anchor="middle" font-size="16" font-weight="800" fill="#1d2b28">내 위치</text>')+'</g></g></svg>')
svg11=('<svg viewBox="-810 -1130 560 680" preserveAspectRatio="xMidYMid meet" role="img" aria-label="목적지 제1인문관, 바깥길과 엘리베이터 지름길 두 개 (북쪽이 위)">'
       '<g transform="rotate(180)"><use href="#campusR"/><g data-v-svg="rt">'
       f'<path d="{MAIN}" fill="none" stroke="#0e7f6c" stroke-width="7" stroke-dasharray="2 14" stroke-linecap="round" stroke-linejoin="round"/>'
       +sc_paths(SC_LIB,7)+sc_paths(SC_SUD,7)+tag(595,645,'도서관 엘리베이터 5층',180)+tag(612,788,'수덕전 엘리베이터 5층',180)+'</g>'
       +'<g class="gen"></g><use href="#campusRL"/>'+DEST(180)+ME(498,478,180)+'</g></svg>')
# 2.0 heading-up: me fixed at bottom-centre, map rotated so travel direction points up
mx,my=470,600; VW,VH=560,470
rot=f'rotate({-H} {mx} {my})'
svg20=(f'<svg viewBox="{mx-VW/2} {my-VH*0.70:.0f} {VW} {VH}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="경로 안내 지도, 북쪽이 위">'
       f'<g class="rotg" transform="{rot}"><use href="#campusR"/>'
       '<path d="M498 478 L470 600" fill="none" stroke="#b9c9c4" stroke-width="12" stroke-linecap="round"/>'
       '<g data-v-svg="m1"><path d="M470 600 L458 760 L455 860 L440 990 L490 1035 L600 990" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><path d="M470 600 L458 760 L455 860 L440 990 L490 1035 L600 990" fill="none" stroke="#14a38b" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>'
       '<g data-v-svg="m2">'+sc_paths(SC_LIB,11,True)+tag(625,645,'엘리베이터 5층',H)+'</g>'
       '<g data-v-svg="m3"><path d="M470 600 L458 760" fill="none" stroke="#14a38b" stroke-width="11" stroke-linecap="round"/>'+sc_paths(SC_SUD,11,True)+tag(612,788,'엘리베이터 5층',H)+'</g>'
       '<g data-v-svg="m4"><path d="M492 450 L470 600 L458 760 L455 860 L440 990 L418 1095" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><path d="M492 450 L470 600 L458 760 L455 860 L440 990 L418 1095" fill="none" stroke="#2f6fe4" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
       '<path d="M418 1095 L490 1035 L600 990" fill="none" stroke="#14a38b" stroke-width="7" stroke-dasharray="2 14" stroke-linecap="round" stroke-linejoin="round"/>'+tag(720,455,'🚌 동의대학교자연대학에서 타기',H)+tag(330,1100,'🚌 본관에서 내리기',H)+'</g>'
       +'<g class="gen"></g><use href="#campusRL"/>'+DEST(H)+'</g>'
       f'<g transform="translate({mx} {my})"><g id="me20">{ME_UP}</g></g></svg>')
def rep(s,mark,new):
    i=s.index(mark);a=s.index('<svg',i);b=s.index('</svg>',a)+6;return s[:a]+new+s[b:]
import json
s=re.sub(r'const MAPDATA=.*?;/\*MAPDATA\*/','const MAPDATA='+json.dumps({'roads':roads,'bld':B,'H':H},ensure_ascii=False,separators=(',',':'))+';/*MAPDATA*/',s)
s=rep(s,'id="2.1"',svg21);s=rep(s,'id="1.1"',svg11);s=rep(s,'id="2.0"',svg20)
open(p,'w').write(s)

# ---- 길과 건물 겹침 검사 ----
from PIL import Image,ImageDraw
import numpy as np
def rmask():
    im=Image.new('L',(1400,1600));d=ImageDraw.Draw(im)
    for r in roads:
        pts=[tuple(map(float,q.split())) for q in re.findall(r'[ML]([-\d.]+ [-\d.]+)',r)]
        pts=[(x+200,y+100) for x,y in pts]; d.line(pts,fill=255,width=24,joint='curve')
        for x,y in pts: d.ellipse((x-12,y-12,x+12,y+12),fill=255)
    return np.array(im)>0
RM=rmask(); bad=[]
for n,nm,x,y in B:
    if nm in GARDEN: continue
    im=Image.new('L',(1400,1600));d=ImageDraw.Draw(im)
    for poly in SH[nm][0](*SH[nm][1:4]):
        f,w,h,t,ang=SH[nm];c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        d.polygon([(x+px*c-py*s_+200,y+px*s_+py*c+100) for px,py in poly],fill=255)
    k=int(((np.array(im)>0)&RM).sum())
    if k: bad.append((nm,k))
print('road-building overlaps',bad)
