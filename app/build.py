# 실제 서비스형 모바일 웹 만들기: design/prototype.html 을 바탕으로 app/index.html 과 design/mockup.html(제출용 목업)을 만든다.
# 프로토타입(수업·UT용)은 그대로 두고, 여기서만 휴대폰 틀·가짜 상태 표시줄·화면 목록 같은 시연용 장치를 걷어낸다.
# 프로토타입을 고친 뒤에는 `python3 app/build.py` 를 다시 돌리면 된다.
import re, pathlib, base64
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / 'design/prototype.html').read_text()
h = src

def rep(a, b, count=1, must=True):
    global h
    if must and a not in h:
        raise SystemExit(f'못 찾음: {a[:60]}')
    h = h.replace(a, b, count)

# 1. 머리말: 제목, 모바일 메타, 아이콘
face = base64.b64encode((ROOT / 'design/assets/cat/face.webp').read_bytes()).decode()
rep('<title>여기맞캠? 프로토타입</title>',
    '<title>여기맞캠? · 캠퍼스 길찾기</title>\n'
    '<meta name="description" content="동의대 가야캠퍼스 건물·강의실 길찾기. 건물 이름이나 호수만 입력하면 입구와 엘리베이터까지 안내해요.">\n'
    '<meta name="theme-color" content="#ffffff">\n'
    '<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-status-bar-style" content="default"><meta name="apple-mobile-web-app-title" content="여기맞캠?">\n'
    '<meta name="format-detection" content="telephone=no">\n'
    f'<link rel="icon" href="data:image/webp;base64,{face}"><link rel="apple-touch-icon" href="data:image/webp;base64,{face}">')
h = re.sub(r'<meta name="viewport"[^>]*>', '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">', h, count=1)
if 'name="viewport"' not in h:
    rep('<title>', '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<title>')

# 2. 시연용 장치 걷어내기: 화면 목록 버튼, 가짜 상태 표시줄
rep('<button id="idx">화면 목록</button><div id="list"></div>', '<div id="list" hidden></div><button id="idx" hidden></button>')
h = re.sub(r'\s*<div class="status"><span>9:41</span><span>●●●</span></div>', '', h)
rep('if(id&&!S.some(s=>s.id===id))toast("아직 만들지 않은 화면이에요");', '')
# 검색창 안내 문구는 좁은 휴대폰에서도 다 보이게 짧게
h = re.sub(r'placeholder="건물·강의실 검색 \(예:[^"]*"', 'placeholder="건물·강의실 검색 (예: 412)"', h)
# 시연 문구 정리
h = h.replace('네이버지도 참고 · 경로는 예시', '지도: 네이버지도 참고')
h = h.replace(' (경로는 예시)', '')

# 2-1. 발표·제출용 목업(design/mockup.html): 휴대폰 틀과 상태 표시줄은 두고 작업용 표시만 뺀다
m = src
for a, b in [('<title>여기맞캠? 프로토타입</title>', '<title>여기맞캠?</title>'),
             ('<button id="idx">화면 목록</button><div id="list"></div>', '<div id="list" hidden></div><button id="idx" hidden></button>'),
             ('if(id&&!S.some(s=>s.id===id))toast("아직 만들지 않은 화면이에요");', ''),
             ('네이버지도 참고 · 경로는 예시', '지도: 네이버지도 참고'), (' (경로는 예시)', '')]:
    if a not in m and '예시' not in a: raise SystemExit(f'목업: 못 찾음 {a[:40]}')
    m = m.replace(a, b)
m = m.replace('</style></head>', '#idx,#list{display:none!important}</style></head>', 1)
(ROOT / 'design/mockup.html').write_text(m)
print('ok design/mockup.html', len(m))

# 3. 모바일 화면에 꽉 차게 (마지막에 덧붙여서 앞의 규칙을 덮어씀)
css = '''
/* ---- 실제 서비스(모바일 웹)용 ---- */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
body{background:var(--bg);margin:0;overscroll-behavior-y:none}
#idx,#list{display:none!important}
.device{width:100%;max-width:480px;min-height:100vh;min-height:100dvh;margin:0 auto;border:0;border-radius:0;box-shadow:none;overflow:visible}
.screen{min-height:100vh;min-height:100dvh;padding-top:env(safe-area-inset-top);padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right);box-sizing:border-box}
.screen>.topbar:first-child{padding-top:12px}
.sheet,.dialog,.screen>.pad:last-child{padding-bottom:calc(16px + env(safe-area-inset-bottom))}
.dim{position:fixed;top:0;bottom:0;left:50%;right:auto;width:100%;max-width:480px;transform:translateX(-50%)}
#toast{bottom:calc(24px + env(safe-area-inset-bottom));max-width:calc(100% - 32px);box-sizing:border-box}
button,a,.tap,input,textarea{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
input,textarea,select{font-size:16px!important}
@media (min-width:520px){body{background:#f4f5f6}.device{box-shadow:0 0 0 1px #e6e6e6,0 10px 40px rgba(0,0,0,.08);background:var(--bg)}}
'''
rep('</style></head>', css + '</style></head>')
# 첫 화면이 맨 위 칸 아래로 들어가도록: 상태 표시줄이 빠진 만큼 위 여백
out = ROOT / 'app/index.html'
out.write_text(h)
print('ok', out, len(h))
