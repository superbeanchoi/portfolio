#!/usr/bin/env python3
"""내용: 피그마 PORTFOLIO_2027 / 디자인: DESIGN-vercel.md. inhouse/, si/ 두 버전 생성: python3 tools/build.py"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 프로젝트 표지 (피그마 05 페이지)
P = {
 "edison": dict(en="EDISON MALL", title="에디슨몰", sub="자사몰 리뉴얼 및 단계적 기능 고도화", pc="edison-pc", mo="edison-mobile",
   info=[("기간","2024.12—2025.05 (6개월)"),("소속","비쥬얼스토리"),("발주처","아이엔피"),("직책","PM"),("수행 업무","요구사항 분석 · IA/화면 설계 · 서비스 정책 설계 · 개발 협업 · QA 및 오픈 관리 · 유지보수")]),
 "nt": dict(shot="PC 대표 화면 삽입", en="SHOPPINGNT CMS", title="쇼핑엔티<br>통합 CMS", sub="방송 콘텐츠 통합 관리 시스템 구축",
   info=[("기간","2025.05—2025.11 (7개월)"),("소속","비쥬얼스토리"),("발주처","티알엔"),("직책","PA"),("수행 업무","업무 프로세스 분석 · 요구사항 정의 · IA/화면 설계 · 서비스 정책 설계 · 개발 협업 · QA")]),
 "sky": dict(shot="TV앱 대표 화면 삽입", en="SKYLIFE TV APP", title="스카이라이프<br>쇼핑+ TV앱", sub="TV 쇼핑 서비스 및 운영 시스템 구축",
   info=[("기간","2025.08—2026.02 (7개월)"),("소속","비쥬얼스토리"),("발주처","KT스카이라이프"),("직책","PA"),("수행 업무","요구사항 분석 · IA/화면 설계 · 서비스 정책 설계 · 관리자 기능 설계 · 개발 협업 · QA")]),
 "bpm": dict(shot="PC 대표 화면 삽입", en="BPM", title="BPM 홈페이지", sub="아티스트 중심 공식 웹사이트 리뉴얼", mobile=True,
   info=[("기간","2025.03—2025.07 (5개월)"),("소속","비쥬얼스토리"),("발주처","빅플래닛메이드"),("직책","PM"),("수행 업무","요구사항 분석 · IA/화면 설계 · 관리자 기능 설계 · 개발 협업 · QA 및 오픈 관리")]),
 "woori": dict(shot="PC 대표 화면 삽입", en="WOORILINK", title="우리링크<br>공구마켓", sub="서비스 구조 및 운영 정책 재정비", mobile=True,
   info=[("기간","2026.09—진행 중"),("소속","유디아이디"),("직책","PA"),("수행 업무","현행 서비스 분석 · IA/화면 설계 · 서비스 정책 설계 · 개발 협업 · 통합 QA")]),
}

VS = "비쥬얼스토리 · "
WOORI = ("woori","우리링크 공구마켓 (가명)","IA·화면·정책 재정리와 개발 협업","유디아이디 · 통합 테스트 진행 중")
# 목차 (피그마 04-A, 04-B)
V = {
 "si": ("CONTENTS / SI · SOLUTION","운영 구조와 시스템 설계 중심의 프로젝트",[
   ("nt","쇼핑엔티 통합 CMS","방송 제작·편성·배포의 통합 운영 구조",VS+"2025.05 - 2025.11 (7개월)"),
   ("edison","에디슨몰 자사몰 리뉴얼","고도몰 이관 · 정품인증 · 후속 기능 업데이트",VS+"2024.12 - 2025.05 (6개월)"),
   ("sky","스카이라이프 쇼핑+ TV앱","TV 앱 사용자 경험·관리자 연동",VS+"2025.08 - 2026.02 (7개월)"),
   WOORI]),
 "inhouse": ("CONTENTS / IN-HOUSE","사용자 서비스와 운영 개선 중심의 프로젝트",[
   ("edison","에디슨몰 자사몰 리뉴얼","브랜드몰 · 정품인증 · 후속 기능 업데이트",VS+"2024.12 - 2025.05 (6개월)"),
   ("bpm","BPM 리뉴얼","브랜드 서비스·콘텐츠 운영 개선",VS+"2025.03 - 2025.07 (5개월)"),
   ("nt","쇼핑엔티 통합 CMS","백오피스 업무 흐름·운영 효율",VS+"2025.05 - 2025.11 (7개월)"),
   WOORI]),
}

CSS = """
:root{color-scheme:light;--ink:#171717;--body:#4d4d4d;--mute:#8f8f8f;--line:#ebebeb;--soft:#f2f2f2;--canvas:#fafafa;--card:#fff;--link:#0070f3;--whisper:0 1px 1px rgba(0,0,0,.04);
--sans:Geist,Pretendard,"Apple SD Gothic Neo","Malgun Gothic",Arial,sans-serif;--mono:"Geist Mono",Pretendard,ui-monospace,Menlo,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--canvas);color:var(--ink);font:400 16px/1.5 var(--sans);word-break:keep-all}
h1,h2,h3,p,dl,dd{margin:0}a{color:inherit;text-decoration:none}a:focus-visible{outline:2px solid var(--link);outline-offset:3px}
.in{max-width:1200px;margin:auto;padding:0 24px}.mono{font:500 12px/16px var(--mono);text-transform:uppercase;color:var(--mute)}
nav{position:sticky;top:0;z-index:2;background:var(--canvas);border-bottom:1px solid var(--line);font-size:14px;color:var(--body)}
nav .in{display:flex;align-items:center;gap:8px;height:56px}nav b{color:var(--ink);font-weight:600;margin-right:auto}
nav a{padding:6px 12px;border-radius:9999px}nav a:hover{background:var(--soft)}nav a.btn{background:var(--ink);color:#fff;border-radius:6px;font-weight:500}
.hero{position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:-25% -10% 0;filter:blur(56px);opacity:.42;background:radial-gradient(34% 44% at 18% 62%,#00dfd8,transparent 70%),radial-gradient(36% 48% at 36% 34%,#007cf0,transparent 70%),radial-gradient(32% 44% at 56% 60%,#7928ca,transparent 70%),radial-gradient(32% 44% at 72% 34%,#ff0080,transparent 70%),radial-gradient(34% 46% at 88% 60%,#f9cb28,transparent 70%);-webkit-mask-image:linear-gradient(#000 60%,transparent);mask-image:linear-gradient(#000 60%,transparent)}
.hero .in{position:relative;display:grid;grid-template-columns:1fr 260px;gap:64px;align-items:center;padding-top:128px;padding-bottom:96px}
.hero .mono{color:var(--body)}h1{font-size:clamp(32px,4.6vw,56px);font-weight:600;line-height:1.18;letter-spacing:-.05em;margin:16px 0 24px}
.hero .sub{color:var(--body);font-size:18px}.hero img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:12px;border:1px solid var(--line);box-shadow:0 2px 2px rgba(0,0,0,.04),0 8px 16px -4px rgba(0,0,0,.08)}
.sign{margin-top:40px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;font-weight:500;font-size:14px}
.pill{display:inline-block;padding:10px 18px;border-radius:100px;background:var(--card);border:1px solid var(--line)}.pill.dark{background:var(--ink);border-color:var(--ink);color:#fff}
.page{padding-top:96px;scroll-margin-top:56px}
h2{font-size:32px;line-height:40px;font-weight:600;letter-spacing:-1.28px;margin:8px 0 12px}
.intro{color:var(--body);margin-bottom:32px}.h-sm{font-size:20px;font-weight:600;letter-spacing:-.4px;margin:32px 0 4px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:var(--whisper)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px}.stack{display:grid;gap:16px;align-content:start}.stack .card{padding:24px}
.li{display:grid;grid-template-columns:140px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line);font-size:14px}.li:first-of-type{border-top:0;padding-top:16px}.li>span{color:var(--mute)}.li small{display:block;color:var(--body);font-size:12px;line-height:18px}
.plain{padding-top:16px;font-size:14px}.plain strong{display:block;font-size:20px;font-weight:600;letter-spacing:-.4px;line-height:28px}.plain p{color:var(--body);margin-top:4px}
.row{display:grid;grid-template-columns:200px 280px 1fr;gap:8px 32px;padding:24px;border-top:1px solid var(--line)}
.row.head{padding-top:14px;padding-bottom:14px;border-top:0}
.row h3{font-size:20px;font-weight:600;letter-spacing:-.4px}.row .dim{color:var(--mute);font-size:14px}.row p{color:var(--body);font-size:14px;line-height:22px}.row .mono{margin-top:12px}
.toc .row{grid-template-columns:64px 1fr 1fr}a.row:hover{background:var(--canvas)}
.works{display:grid;gap:24px;padding-top:24px;padding-bottom:128px}
.project{display:grid;grid-template-columns:360px 1fr;overflow:hidden;scroll-margin-top:72px}
.meta{padding:32px}.project h3{font-size:32px;line-height:40px;font-weight:600;letter-spacing:-1.28px;margin-top:16px}.project .sub{color:var(--body);margin-top:8px}
.info{display:grid;grid-template-columns:64px 1fr;gap:10px 16px;border-top:1px solid var(--line);margin-top:32px;padding-top:24px;font-size:14px;line-height:20px}.info dt{color:var(--mute)}
.shots{position:relative;padding:32px;background-color:var(--soft);border-left:1px solid var(--line);display:flex;align-items:center}
.pc,.mo{display:flex;align-items:center;justify-content:center;background:var(--card);border:1px solid var(--line);color:var(--mute);font-size:12px;object-fit:cover;box-shadow:0 2px 2px rgba(0,0,0,.04),0 8px 16px -4px rgba(0,0,0,.08)}
.pc{width:100%;aspect-ratio:1080/690;border-radius:12px}.mo{position:absolute;right:20px;bottom:20px;width:23%;aspect-ratio:280/516;border-radius:16px}
.has-mo .pc{width:88%}
footer{border-top:1px solid var(--line);padding:64px 0;font-size:14px;color:var(--body)}
@media(max-width:900px){.hero .in,.cols,.project{grid-template-columns:1fr}.hero .in{gap:32px;padding-top:48px;padding-bottom:48px}.hero img{width:140px;order:-1}
nav a:not(.btn){display:none}.row,.li{grid-template-columns:1fr;gap:4px}.row.head{display:none}.row.head+.row{border-top:0}.toc .row{grid-template-columns:32px 1fr}.toc .row>:last-child{grid-column:2}
.shots{border-left:0;border-top:1px solid var(--line);padding:20px}.page{padding-top:64px}.meta{padding:24px}}
"""

def li(k, v, s=""):
    return f'<div class="li"><span>{k}</span><div>{v}{f"<small>{s}</small>" if s else ""}</div></div>'

def box(label, body):
    return f'<div class="card"><p class="mono">{label}</p>{body}</div>'

def plain(title, text):
    return f'<div class="plain"><strong>{title}</strong><p>{text}</p></div>'

def profile():
    left = (box("Education", plain("단국대학교 · 경영학부 경영학전공","커뮤니케이션학부 광고홍보전공 복수전공 / 2017.03 - 2022.02"))
      + box("Training", li("2023.10 - 2024.04","한국직업전문학교","게임 빅데이터 분석 전문가 과정 (Java Full Stack)")
        + li("2020.11 - 2021.01","이젠아카데미DX교육센터","웹&amp;앱 UI/UX디자인 과정 (Adobe XD, Photoshop, Illustrator)")
        + li("2020.04 - 2020.08","이젠아카데미DX교육센터","UI/UX 반응형/인터렉티브 웹디자인 과정 (HTML, CSS, JavaScript)"))
      + box("Activity", '<p class="plain">EN;CRE · 달고나(@dalgona) SNS 콘텐츠 기획·운영 / 2021.04 - 2021.12</p>'))
    certs = [("2024.04","SQL개발자(SQLD)"),("2021.02","컴퓨터활용능력 2급"),("2020.09","웹디자인개발기능사"),("2018.04","그래픽기술자격(GTQ) 1급"),("2018.03","GTQ일러스트 1급")]
    right = (box("Certifications", "".join(li(*x) for x in certs))
      + box("Award", plain("2025 GDWEB DESIGN AWARDS FINALIST GOLD PRIZE","2026.01 수상 · WEB 취미/엔터테인먼트 부문")))
    return f'<section class="page" id="profile"><p class="mono">Profile / Summary</p><h2>최수빈 · 서비스 기획자</h2><p class="intro">모호한 요구사항과 복잡한 운영 문제를 구체적인 해결안으로 정리합니다.</p><div class="cols"><div class="stack">{left}</div><div class="stack">{right}</div></div></section>'

def career():
    rows = [("2026.07 - 현재","(5개월 차)","유디아이디","서비스 기획 / 고도화","Service Planning","AI·커머스 등 자사 웹서비스 신규 기능 및 개선 기획<br>서비스 운영 정책·관리자 기능 개선 및 개발 협업·QA"),
      ("2024.12 - 2026.03","(1년 4개월)","비쥬얼스토리","웹 기획 / PM","Web Planning","기업 홈페이지·쇼핑몰·웹서비스 구축 프로젝트 기획 및 PM 수행<br>고객사 요구사항·일정·범위 관리 및 솔루션 연동·QA"),
      ("2022.02 - 2023.08","(1년 7개월)","블록오디세이","콘텐츠 마케팅 · 서비스 운영","Content / Operations","기업 SNS·블로그·PR 콘텐츠 기획 및 마케팅 대행사 협업<br>자사 서비스 운영 정책·커뮤니티·이벤트 기획 및 UX 라이팅")]
    body = "".join(f'<div class="row"><div>{a}<div class="dim">{b}</div></div><div><h3>{c}</h3><p>{d}</p><div class="mono">{t}</div></div><p>{r}</p></div>' for a,b,c,d,t,r in rows)
    head = '<div class="row head mono"><span>Period</span><span>Company / Role</span><span>Selected responsibilities</span></div>'
    return f'<section class="page" id="career"><p class="mono">Career / History</p><h2>경력 및 주요 업무</h2><h3 class="h-sm">경력의 흐름</h3><p class="intro">콘텐츠와 서비스 운영 경험을 바탕으로, 웹 서비스 기획의 전문성을 넓혀왔습니다.</p><div class="card">{head}{body}</div></section>'

def project(no, key):
    p = P[key]
    info = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k,v in p["info"])
    has_mo = p.get("mo") or p.get("mobile")
    pc = f'<img class="pc" src="../assets/{p["pc"]}.jpg" alt="에디슨몰 PC 메인 화면">' if p.get("pc") else f'<div class="pc">{p["shot"]}</div>'
    mo = f'<img class="mo" src="../assets/{p["mo"]}.jpg" alt="에디슨몰 모바일 화면">' if p.get("mo") else ('<div class="mo">모바일 화면</div>' if has_mo else "")
    return f'<article class="project card" id="{key}"><div class="meta"><p class="mono">Project {no:02d} / {p["en"]}</p><h3>{p["title"]}</h3><p class="sub">{p["sub"]}</p><dl class="info">{info}</dl></div><div class="shots{" has-mo" if has_mo else ""}">{pc}{mo}</div></article>'

def build(name):
    label, desc, items = V[name]
    head = '<div class="row head mono"><span>No.</span><span>Project</span><span>Focus / Company</span></div>'
    toc = "".join(f'<a class="row" href="#{k}"><span class="mono">{i:02d}</span><h3>{t}</h3><div><p>{f}</p><p class="dim">{c}</p></div></a>' for i,(k,t,f,c) in enumerate(items,1))
    mail = "mailto:csb629@naver.com"
    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>최수빈 서비스 기획 포트폴리오</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@500&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style></head><body>
<nav><div class="in"><b>CHOI SUBIN · PORTFOLIO_2027</b><a href="#profile">Profile</a><a href="#career">Career</a><a href="#contents">Contents</a><a class="btn" href="{mail}">Email</a></div></nav>
<header class="hero"><div class="in"><div><p class="mono">Portfolio / 2027</p><h1>복잡한 서비스를<br>명확한 구조로 설계합니다.</h1><p class="sub">사용자와 운영자를 함께 고려하는 서비스 기획자</p>
<div class="sign"><span class="pill dark">최수빈 / SERVICE PLANNER</span><a class="pill" href="{mail}">csb629@naver.com</a></div></div>
<img src="../assets/profile.jpg" alt="최수빈 프로필 사진"></div></header>
<main><div class="in">{profile()}{career()}<section class="page toc" id="contents"><p class="mono">{label}</p><h2>프로젝트 목차</h2><p class="intro">{desc}</p><div class="card">{head}{toc}</div></section>
<div class="works">{"".join(project(i,it[0]) for i,it in enumerate(items,1))}</div></div></main>
<footer><div class="in">CHOI SUBIN · PORTFOLIO_2027</div></footer></body></html>
"""
    (ROOT/name).mkdir(exist_ok=True)
    (ROOT/name/"index.html").write_text(html, encoding="utf-8")

for name in V:
    build(name)
