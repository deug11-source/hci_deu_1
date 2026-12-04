# 제1인문관 층별 평면도 (2026-12-04: 학교 층별 안내도처럼 흰 바탕·회색 선·"○○호" 표기로 바꿈)
# (건물 층별 안내도 사진 기준). 방 순서와 종류만 따르고, 크기는 비율로 맞춘 그림이에요.
import re
C0={'L':'#ddc9f0','P':'#f8cdd3','R':'#f7d98b','A':'#f2ea9c','G':'#cdeedd','WC':'#ffffff','ST':'#eef3f1','O':'#ffffff'}
F={
 6:(['WC1','612 L2','611 L2.5','610 L2.5','609 R1','WC1','608 R1','607 R1'],['ST1','601 P2.5','602 L2','603 L2','ST1','604 R1','605 R1','606 R1']),
 5:(['WC1','515 P1','514 P2','513 P1','512 A2','511 R1','510 R1','WC1','509 R1','508 R1'],['ST1','501 L2','502 L1','503 P2','504 L2','ST1','505 R1','506 R1','507 R1']),
 4:(['WC1','415 L3','414 L2.5','413 R1','412 R1','411 R1.2','WC1','410 R1','409 R1.2'],['ST1','401 P3','402 G1','403 R1','404 R1','405 R1','ST1.2','406 R1','407 R1','408 R1']),
 3:(['WC1','316 P1','315 P1','314 L2','313 A1','312 P1','310 P2','WC1','309 R1','308 R1'],['ST1','301 P0.8','301-1 P1.3','- P0.5','302 L2.5','303 P2.3','ST1','305 R1','306 R1','307 R1']),
 2:(['WC1','211-1 G1','211 G1','210-1 G1','210 G1','209 G1','208 L3','WC1','207 R1','206 R1'],['ST1','201 P2.5','202 L2.5','OPEN O2','ST1','203 P2','204 P1']),
 1:(['- O1'],['ST1','101 G4','입구 O1.6','ST1','103 G2','104 G0.8']),
}
X0,X1=850,1330; TOP=(14,154); COR=(154,200); BOT=(200,340)
def parse(t):
    m=re.match(r'(\S+)\s+(\S+?)([\d.]+)$',t)
    if m: return m.group(1),m.group(2),float(m.group(3))
    k=re.match(r'([A-Z]+)([\d.]+)$',t); return k.group(1),k.group(1),float(k.group(2))
# 제2인문관 (팀이 찍어 온 층별 안내도 사진 기준, 2026-12-03). 오른쪽 끝(엘리베이터 옆)이 연결 통로로 제1인문관과 이어짐
F2={
 6:(['- O6','ST1','603 L1.4','604 L1.4','WC0.8','EV1.2'],['- O6','602 A3','ST1','601 A2']),
 5:(['517 R1','516 R1','515 R1','514 R1','513 R1','ST1','512 P2','511-1 P2','511 P1','510 P1','WC0.8','EV1.2'],['518 R1','519 R1','501 R1','502 R1','503 R1','504 R1','505 P1','506 P2','507 L2','508 L2','ST1','509 L2']),
 4:(['418 R1','417 R1','416 R1','415 R1','414 R1','WC0.8','ST1','413 A2','412 L2.5','411 L2.5','WC0.8','EV1.2'],['419 R1','420 R1','401 R1','402 R1','403 R1','404 R1','405 R1','406 R1','407 R1','408 L2','409 L2.5','ST1','410 L2']),
 3:(['323 R1','322 R1','321 R1','320 R1','319 R1','WC0.8','ST1','318 R1','317 R1','316 R1','315 R1','314 R1','313 R1','312 A2.5','WC0.8','EV1.2'],['324 L1','325 R1','301 R1','302 R1','303 R1','304 R1','305 A2','306 R1','307 R1','308-1 R1','308 R1','309 R1','310 A2','ST1','311 L2']),
 2:(['218 R1','217 R1','216 R1','215 R1','214 R1','WC0.8','ST1','213 L1.5','210 L4','WC0.8','EV1.2'],['219 G1','220 R1','201 R1','202 R1','203 P1','OPEN O2','204 G1','205 G1','206 L1.5','207 L1.5','208 L1.5','ST1','209 L1.5']),
 1:(['120 G1','119 G1','118 G1','117 G1','116 G1','WC0.8','ST0.8','115 G1','114 G1','113 G1','112 G1','111 G0.6','110 G2.4','WC0.8','EV1.2'],['121 G1','122 G1','101 G1','102 G2','출입구 O1','103-109 G5','ST0.8','창고 O0.6','출입구 O1.2']),
}
A0,A1=10,760      # 제2인문관
LINK=(A1,X0)      # 연결 통로
W=X1+10
LN='#c4c4c4'; TX='#444'; HID=['h']   # 층별 안내도 사진처럼: 흰 바탕, 회색 선, 방 이름은 "○○○호"
def exit_sign(cx,cy):
    return (f'<g transform="translate({cx:.0f} {cy:.0f})"><rect x="-13" y="-13" width="26" height="26" rx="3" fill="#2fb24a"/>'
            '<circle cx="3" cy="-7" r="3" fill="#fff"/><path d="M2 -3 L-1 4 L-6 10 M-1 4 L4 10 M1 -1 L6 2 M1 -1 L-6 0" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>')
def person(cx,cy,col,k=1):
    return (f'<circle cx="{cx:.1f}" cy="{cy-9*k:.1f}" r="{3.6*k:.1f}" fill="{col}"/>'
            f'<rect x="{cx-4*k:.1f}" y="{cy-4*k:.1f}" width="{8*k:.1f}" height="{14*k:.1f}" rx="{2*k:.1f}" fill="{col}"/>')
def tw(t,fs): return sum(fs*(1.0 if ord(c)>0x3000 else .6) for c in t)
def label(x,ww,y0,y1,t):
    cx,cy=x+ww/2,(y0+y1)/2
    for fs in (22,20,18,16,15,14):   # 가로로 들어가면 글자를 조금 줄여서라도 가로로
        if tw(t,fs)+8<=ww: return f'<text x="{cx:.0f}" y="{cy+fs*.36:.0f}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{TX}">{t}</text>'
    if not re.search(r'\d',t):        # 한글 이름은 사진처럼 세로로 한 글자씩
        fs=18;y=cy-(len(t)-1)*fs*.55
        return ''.join(f'<text x="{cx:.0f}" y="{y+i*fs*1.1+6:.0f}" text-anchor="middle" font-size="{fs}" font-weight="600" fill="{TX}">{c}</text>' for i,c in enumerate(t))
    return f'<text x="{cx:.0f}" y="{cy+6:.0f}" text-anchor="middle" font-size="18" font-weight="600" fill="{TX}" transform="rotate(-90 {cx:.0f} {cy:.0f})">{t}</text>'
def row(items,y0,y1,dest,x0=None,x1=None,bid='1'):
    x0=X0 if x0 is None else x0; x1=X1 if x1 is None else x1
    ps=[parse(t) for t in items]; tot=sum(w for _,_,w in ps); x=x0; out=[]; pos={}
    top=y1<=COR[0]
    for name,typ,w in ps:
        ww=(x1-x0)*w/tot; cx,cy=x+ww/2,(y0+y1)/2
        box=lambda f='#fff',extra='': f'<rect x="{x:.0f}" y="{y0}" width="{ww:.0f}" height="{y1-y0}" fill="{f}" stroke="{LN}" stroke-width="2"{extra}/>'
        if typ=='ST':
            out.append(box()+''.join(f'<line x1="{x+5:.0f}" x2="{x+ww-5:.0f}" y1="{y}" y2="{y}" stroke="#d6d6d6" stroke-width="2"/>' for y in range(y0+48,y1-6,10)))
            out.append(exit_sign(cx,y0+24))
        elif typ=='WC':
            k=min(1,(ww-6)/24)
            out.append(box()+person(cx-6*k,cy,'#56b4dc',k)+person(cx+6*k,cy,'#ef6461',k))
        elif typ=='EV':
            out.append(box(extra=' data-ev="1"')+f'<rect x="{cx-14:.0f}" y="{y0+10}" width="28" height="28" rx="5" fill="#f08a24"/>'
                       +person(cx-5,y0+28,'#fff',.62)+person(cx+5,y0+28,'#fff',.62)
                       +label(x,ww,y0+40,y1,'엘리베이터'))
        elif name=='-':
            out.append(box('#f4f4f4'))
        elif typ=='O' and name=='OPEN':
            HID[0]+='x'
            out.append(f'<pattern id="{HID[0]}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#dcdcdc" stroke-width="2"/></pattern>'
                       +box(f'url(#{HID[0]})')+label(x,ww,y0,y1,'트인 곳'))
        else:
            fill='#ff9f6e' if name==dest else '#fff'
            rid=f' data-room="{bid}-{name}" data-fill="#fff"' if typ!='O' else (f' data-door="{bid}"' if name in ('입구','출입구') else '')
            out.append(box(fill,rid))
            if ww>44:  # 문: 복도 쪽 벽에 틈
                dy=y1 if top else y0
                out.append(f'<line x1="{x+ww-30:.0f}" x2="{x+ww-10:.0f}" y1="{dy}" y2="{dy}" stroke="#fff" stroke-width="4"/>')
            t=name+'호' if re.match(r'^\d[\d-]*$',name) else name
            out.append(label(x,ww,y0,y1,t))
        pos[name]=(x,ww); x+=ww
    return ''.join(out),pos
def plan(n,dest=None,me=None,route=False):
    top,bot=F[n]; top2,bot2=F2[n]
    if bot and bot[0].startswith('ST'): bot=bot[1:]
    t,tp=row(top,*TOP,dest); b,bp=row(bot,*BOT,dest)
    t2,tp2=row(top2,*TOP,None,A0,A1,'2'); b2,_=row(bot2,*BOT,None,A0,A1,'2')
    frame=lambda x0,x1: f'<rect x="{x0}" y="{TOP[0]}" width="{x1-x0}" height="{BOT[1]-TOP[0]}" rx="6" fill="#fff" stroke="#b5b5b5" stroke-width="3"/>'
    s=[f'<svg viewBox="0 0 {W} 380" role="img" aria-label="제2인문관과 제1인문관 {n}층 평면도 (연결 통로로 이어짐)"><rect width="{W}" height="380" fill="#fff"/>',
       frame(A0,A1),t2,b2,
       f'<rect x="{A0+2}" y="{COR[0]+1}" width="{A1-A0-4}" height="{COR[1]-COR[0]-2}" fill="#fff"/><text x="{A0+12}" y="{COR[0]+29}" font-size="17" font-weight="700" fill="#8a8a8a">제2인문관 복도</text>',
       frame(X0,X1),t,b,
       f'<rect x="{X0+2}" y="{COR[0]+1}" width="{X1-X0-4}" height="{COR[1]-COR[0]-2}" fill="#fff"/><text x="{X1-12}" y="{COR[0]+29}" text-anchor="end" font-size="17" font-weight="700" fill="#8a8a8a">제1인문관 복도</text>',
       # 연결: 제2인문관 오른쪽 끝 계단 = 제1인문관 왼쪽 끝 계단 (같은 공용 계단). 모든 층이 이 계단참으로 이어짐
       f'<rect x="{A1}" y="{TOP[0]}" width="{X0-A1}" height="{BOT[1]-TOP[0]}" fill="#fff" stroke="#b5b5b5" stroke-width="3"/>'
       +''.join(f'<line x1="{A1+8}" x2="{X0-8}" y1="{y}" y2="{y}" stroke="#d6d6d6" stroke-width="2"/>' for y in list(range(TOP[0]+52,COR[0]-6,10))+list(range(COR[1]+10,BOT[1]-6,10)))+
       exit_sign((A1+X0)/2,TOP[0]+24)+
       f'<rect x="{A1-3}" y="{COR[0]}" width="{X0-A1+6}" height="{COR[1]-COR[0]}" fill="#fff"/>'
       f'<text x="{(A1+X0)/2:.0f}" y="{COR[0]-34}" text-anchor="middle" font-size="16" font-weight="700" fill="#666" paint-order="stroke" stroke="#fff" stroke-width="5">공용</text><text x="{(A1+X0)/2:.0f}" y="{COR[0]-14}" text-anchor="middle" font-size="16" font-weight="700" fill="#666" paint-order="stroke" stroke="#fff" stroke-width="5">계단</text>'
       f'<text x="{(A1+X0)/2:.0f}" y="{COR[1]+28}" text-anchor="middle" font-size="15" font-weight="800" fill="#2f6fe4" paint-order="stroke" stroke="#fff" stroke-width="5">연결</text>']
    s.append('</svg>')
    return ''.join(s)
W4='<div class="warnc" data-v="w4">🛗 엘리베이터는 붙어 있는 <b>제2인문관</b>에만 있어요. 제2인문관 엘리베이터로 <b>4층</b>에 내려 <b>연결 통로</b>로 건너오면 바로 앞이 <b>계단 옆 401호</b>예요. 계단으로 가면 제1인문관 <b>통로 쪽 끝 계단</b>으로 4층까지 올라가세요.</div>'
if __name__=='__main__':
    p='design/prototype.html';h=open(p).read()
    a=h.index('<section class="screen" id="2.2"');b=h.index('</section>',a)
    sec=h[a:b]
    floors='\n'.join(f'      <button class="tap{" on" if n==4 else ""}" onclick="floorPick(this,\'{n}\',\'{n}F\')">{n}F'+('<span class="now" data-v="now1">지금</span>' if n==1 else '<span class="now" data-v="now4">지금</span>' if n==4 else '')+'</button>' for n in range(1,7))
    sec=re.sub(r'(<div class="floors" role="tablist" aria-label="층 고르기">\n).*?(\n    </div>)',lambda m:m.group(1)+floors+m.group(2),sec,flags=re.S)
    plans=''.join(f'\n    <div data-plan="{n}" class="pscroll" style="{"" if n==4 else "display:none"}">{plan(n,"401" if n==4 else None,None,route=(n==4))}</div>' for n in range(1,7))
    sec=re.sub(r'(<span class="fl">4F 평면도</span>).*?(\n    <span class="maplabel")',lambda m:m.group(1)+plans+m.group(2),sec,flags=re.S)
    sec=sec.replace('평면도 자리 (예시)','제1인문관 층별 안내도 참고')
    sec=sec.replace('<div class="warnc" data-v="w4">⚠️ 4층에는 연결다리가 없어요. <b>3층에서 연결다리로 건너간 뒤</b> 계단으로 올라가세요.</div>',
                    W4)
    sec=sec.replace('지금 있는 <b>제2인문관 3층 연결다리</b>로 건너가세요.','지금 있는 <b>제2인문관에서 이어진 통로</b>로 건너오세요.')
    sec=sec.replace('<b>401호 · 4층 · 오른쪽 동 끝</b><small>정보 확인일 2026. 11 · 운영진 검수</small>','<b>401호 · 4층 · 복도 끝 계단 옆</b><small>광고홍보학과 멀티미디어 BTL 광고실습실 · 층별 안내도 기준</small>')
    sec=sec.replace("floorPick(this.closest('.screen').querySelectorAll('.floors button')[3],'3','3F')","floorPick(this.closest('.screen').querySelectorAll('.floors button')[0],'1','1F')")
    h=h[:a]+sec+h[b:]
    rooms=[]
    for bid,FF in (('1',F),('2',F2)):
        for n,(tp,bt) in FF.items():
            for it in tp+bt:
                nm,typ,_=parse(it)
                if typ in ('ST','WC','EV','O') or nm=='-': continue
                rooms.append([bid,nm,n])
    import json
    h=re.sub(r'const ROOMS=.*?;/\*ROOMS\*/','const ROOMS='+json.dumps(rooms,ensure_ascii=False,separators=(',',':'))+';/*ROOMS*/',h)
    h=h.replace('"2.2":{normal:["w4","now1"],neighbor:["nb","now3"],arrive:["w4","now4","arr"]}','"2.2":{normal:["w4","now1"],neighbor:["nb","now1"],arrive:["w4","now4","arr"]}')
    h=h.replace('d.style.display=d.dataset.plan===k?(k==="x"?"flex":"block"):"none"','d.style.display=d.dataset.plan===k?"block":"none"')
    h=h.replace('<span>4층 · 오른쪽 동 끝, 여기가 찾던 강의실이에요</span>','<span>4층 복도 끝 계단 옆 · 광고홍보학과 BTL 광고실습실이에요</span>')
    h=h.replace('를 찾았어요. 지하 강의실(B401)을 찾으셨다면 ‘아니에요’를 눌러 주세요.','를 찾았어요. 제1인문관에는 지하층이 없어요. 다른 건물의 B401을 찾으셨다면 ‘아니에요’를 눌러 주세요.')
    h=h.replace('<span class="src">학교 도면</span><b>제1인문관 4층 평면도</b><span>마지막 확인 2026. 11. 05</span>','<span class="src">건물 층별 안내도</span><b>제1인문관 4층 평면도</b><span>마지막 확인 2026. 11. 27</span>')
    open(p,'w').write(h)
    print('ok', h.count('data-plan='), h.count('B401을 찾으셨다면'))
