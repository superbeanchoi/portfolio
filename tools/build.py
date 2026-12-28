#!/usr/bin/env python3
"""피그마 PORTFOLIO_2027 기준. inhouse/, si/ 두 버전 생성: python3 tools/build.py"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 프로젝트 표지 (피그마 05 페이지)
P = {
 "edison": dict(en="EDISON MALL", title="에디슨몰", sub="자사몰 리뉴얼 및 단계적 기능 고도화", pc="edison-pc", mo="edison-mobile",
   info=[("기간","2024.12—2025.05 (6개월)"),("소속","비쥬얼스토리"),("발주처","아이엔피"),("직책","PM"),("수행 업무","요구사항 분석 · IA/화면 설계 · 서비스 정책 설계 · 개발 협업 · QA 및 오픈 관리 · 유지보수")]),
 "nt": dict(en="SHOPPINGNT CMS", title="쇼핑엔티<br>통합 CMS", sub="방송 콘텐츠 통합 관리 시스템 구축",
   info=[("기간","2025.05—2025.11 (7개월)"),("소속","비쥬얼스토리"),("발주처","티알엔"),("직책","PA"),("수행 업무","업무 프로세스 분석 · 요구사항 정의 · IA/화면 설계 · 서비스 정책 설계 · 개발 협업 · QA")]),
 "sky": dict(en="SKYLIFE TV APP", title="스카이라이프<br>쇼핑+ TV앱", sub="TV 쇼핑 서비스 및 운영 시스템 구축",
   info=[("기간","2025.08—2026.02 (7개월)"),("소속","비쥬얼스토리"),("발주처","KT스카이라이프"),("직책","PA"),("수행 업무","요구사항 분석 · IA/화면 설계 · 서비스 정책 설계 · 관리자 기능 설계 · 개발 협업 · QA")]),
 "bpm": dict(en="BPM", title="BPM 홈페이지", sub="아티스트 중심 공식 웹사이트 리뉴얼", mobile=True,
   info=[("기간","2025.03—2025.07 (5개월)"),("소속","비쥬얼스토리"),("발주처","빅플래닛메이드"),("직책","PM"),("수행 업무","요구사항 분석 · IA/화면 설계 · 관리자 기능 설계 · 개발 협업 · QA 및 오픈 관리")]),
 "woori": dict(en="WOORILINK", title="우리링크<br>공구마켓", sub="서비스 구조 및 운영 정책 재정비", mobile=True,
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
:root{color-scheme:light;--dark:#111;--ink:#171717;--body:#4d4d4d;--mute:#737373;--line:#e8e8e8;--bg:#fafafa;--blue:#0070f3}
*{box-sizing:border-box}html{scroll-behavior:smooth}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.6 Inter,"Pretendard","Apple SD Gothic Neo","Malgun Gothic",sans-serif;word-break:keep-all}
h1,h2,h3,p,dl,dd{margin:0}a{color:inherit;text-decoration:none}a:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
.in{max-width:1180px;margin:auto;padding:0 32px}.mono{font:500 12px/1.4 "Geist Mono",ui-monospace,monospace;letter-spacing:.02em}
.dark{background:var(--dark);color:#fff}
.cover .in{display:grid;grid-template-columns:1fr 280px;gap:48px;align-items:center;padding-top:96px;padding-bottom:64px}
.bar{display:block;width:64px;height:4px;background:var(--blue);margin:28px 0}
h1{font-size:clamp(32px,5vw,56px);line-height:1.25;letter-spacing:-.035em}
.cover p.sub{margin-top:28px;color:#cfcfcf}
.cover img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:4px}
.sign{grid-column:1/-1;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-top:32px;font-weight:600;font-size:14px}
.page{padding-top:96px}.page>.mono{color:var(--mute)}h2{font-size:32px;letter-spacing:-.03em;margin:6px 0 28px}
.intro{font-size:19px;color:var(--body);margin-bottom:48px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.label{color:var(--blue);padding-bottom:12px;border-bottom:1px solid var(--line);margin-top:36px}.cols>div>.label:first-child{margin-top:0}
.li{display:grid;grid-template-columns:150px 1fr;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15px}.li span{color:var(--mute);font-size:14px}.li small{display:block;color:var(--body);font-size:13px}
.table{border-top:1px solid var(--line)}
.row{display:grid;grid-template-columns:220px 260px 1fr;gap:8px 32px;padding:24px 0;border-bottom:1px solid var(--line)}
.row h3{font-size:22px;letter-spacing:-.02em}.row .dim{color:var(--mute);font-size:14px}.row .tag{color:var(--blue);margin-top:10px}.row p{color:var(--body);font-size:15px}
.toc .row{grid-template-columns:64px 1fr 1fr}.toc a.row:hover h3{color:var(--blue)}.toc .no{color:var(--blue)}
.project{margin-top:2px;padding:72px 0 80px;scroll-margin-top:0}
.project .in{display:grid;grid-template-columns:380px 1fr;gap:56px;align-items:start}
.project .bar{width:100%;max-width:180px;height:3px;margin:10px 0 40px}
.project h3{font-size:clamp(34px,4vw,48px);line-height:1.2;letter-spacing:-.03em}
.project .sub{font-weight:600;margin-top:16px}
.info{display:grid;grid-template-columns:72px 1fr;gap:10px 16px;border-top:1px solid #3a3a3a;margin-top:56px;padding-top:28px;font-size:14px}.info dt{color:#a3a3a3}
.shots{position:relative;padding-top:40px}
.pc{display:block;width:100%;aspect-ratio:1080/690;border-radius:6px;background:#1c1c1c;border:1px solid #333;object-fit:cover}
.mo{position:absolute;right:6%;bottom:-48px;width:24%;aspect-ratio:280/516;border-radius:14px;background:#222;border:1px solid #444;object-fit:cover}
.has-mo{padding-bottom:48px}
footer{padding:48px 0;font-size:14px;color:var(--body)}
@media(max-width:860px){.in{padding:0 20px}.cover .in,.cols,.project .in{grid-template-columns:1fr}.cover .in{gap:24px;padding-top:40px}.cover img{width:160px;order:-1}
.row,.li{grid-template-columns:1fr;gap:4px}.toc .row{grid-template-columns:40px 1fr}.toc .row>:last-child{grid-column:2}.page{padding-top:64px}}
"""

def li(k, v, s=""):
    return f'<div class="li"><span>{k}</span><div>{v}{f"<small>{s}</small>" if s else ""}</div></div>'

def profile():
    left = ('<p class="label mono">EDUCATION</p>' + li("2017.03 - 2022.02","단국대학교 · 경영학부 경영학전공","커뮤니케이션학부 광고홍보전공 복수전공")
      + '<p class="label mono">TRAINING</p>' + li("2023.10 - 2024.04","한국직업전문학교","게임 빅데이터 분석 전문가 과정 (Java Full Stack)")
      + li("2020.11 - 2021.01","이젠아카데미DX교육센터","웹&amp;앱 UI/UX디자인 과정 (Adobe XD, Photoshop, Illustrator)")
      + li("2020.04 - 2020.08","이젠아카데미DX교육센터","UI/UX 반응형/인터렉티브 웹디자인 과정 (HTML, CSS, JavaScript)")
      + '<p class="label mono">ACTIVITY</p>' + li("2021.04 - 2021.12","EN;CRE","달고나(@dalgona) SNS 콘텐츠 기획·운영"))
    right = ('<p class="label mono">CERTIFICATIONS</p>' + "".join(li(*x) for x in [("2024.04","SQL개발자(SQLD)"),("2021.02","컴퓨터활용능력 2급"),("2020.09","웹디자인개발기능사"),("2018.04","그래픽기술자격(GTQ) 1급"),("2018.03","GTQ일러스트 1급")])
      + '<p class="label mono">AWARD</p>' + li("2026.01","2025 GDWEB DESIGN AWARDS FINALIST GOLD PRIZE","WEB 취미/엔터테인먼트 부문"))
    return f'<section class="page"><p class="mono">PROFILE / SUMMARY</p><h2>최수빈 · 서비스 기획자</h2><p class="intro">모호한 요구사항과 복잡한 운영 문제를 구체적인 해결안으로 정리합니다.</p><div class="cols"><div>{left}</div><div>{right}</div></div></section>'

def career():
    rows = [("2026.07 - 현재","","유디아이디","서비스 기획 / 고도화","SERVICE PLANNING","AI·커머스 등 자사 웹서비스 신규 기능 및 개선 기획<br>서비스 운영 정책·관리자 기능 개선 및 개발 협업·QA"),
      ("2024.12 - 2026.03","1년 4개월","비쥬얼스토리","웹 기획 / PM","WEB PLANNING","기업 홈페이지·쇼핑몰·웹서비스 구축 프로젝트 기획 및 PM 수행<br>고객사 요구사항·일정·범위 관리 및 솔루션 연동·QA"),
      ("2022.02 - 2023.08","1년 7개월","블록오디세이","콘텐츠 마케팅 · 서비스 운영","CONTENT / OPERATIONS","기업 SNS·블로그·PR 콘텐츠 기획 및 마케팅 대행사 협업<br>자사 서비스 운영 정책·커뮤니티·이벤트 기획 및 UX 라이팅")]
    body = "".join(f'<div class="row"><div>{a}<div class="dim">{b}</div></div><div><h3>{c}</h3><p>{d}</p><p class="tag mono">{t}</p></div><p>{r}</p></div>' for a,b,c,d,t,r in rows)
    return f'<section class="page"><p class="mono">CAREER / HISTORY</p><h2>경력 및 주요 업무</h2><p class="intro">콘텐츠와 서비스 운영 경험을 바탕으로, 웹 서비스 기획의 전문성을 넓혀왔습니다.</p><div class="table">{body}</div></section>'

def project(no, key):
    p = P[key]
    info = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k,v in p["info"])
    has_mo = p.get("mo") or p.get("mobile")
    pc = f'<img class="pc" src="../assets/{p["pc"]}.jpg" alt="에디슨몰 PC 메인 화면">' if p.get("pc") else '<div class="pc"></div>'
    mo = f'<img class="mo" src="../assets/{p["mo"]}.jpg" alt="에디슨몰 모바일 화면">' if p.get("mo") else ('<div class="mo"></div>' if has_mo else "")
    return f'<article class="project dark" id="{key}"><div class="in"><div><p class="mono">PROJECT {no:02d} / {p["en"]}</p><span class="bar"></span><h3>{p["title"]}</h3><p class="sub">{p["sub"]}</p><dl class="info">{info}</dl></div><div class="shots{" has-mo" if has_mo else ""}">{pc}{mo}</div></div></article>'

def build(name):
    label, desc, items = V[name]
    toc = "".join(f'<a class="row" href="#{k}"><span class="no mono">{i:02d}</span><h3>{t}</h3><div><p>{f}</p><p class="dim">{c}</p></div></a>' for i,(k,t,f,c) in enumerate(items,1))
    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>최수빈 서비스 기획 포트폴리오</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Geist+Mono:wght@500&display=swap">
<style>{CSS}</style></head><body>
<header class="cover dark"><div class="in"><div><p class="mono">PORTFOLIO / 2027</p><span class="bar"></span><h1>복잡한 서비스를<br>명확한 구조로 설계합니다.</h1><p class="sub">사용자와 운영자를 함께 고려하는 서비스 기획자</p></div>
<img src="../assets/profile.jpg" alt="최수빈 프로필 사진"><div class="sign"><span>최수빈 / SERVICE PLANNER</span><a class="mono" href="mailto:csb629@naver.com">csb629@naver.com</a></div></div></header>
<main><div class="in">{profile()}{career()}<section class="page toc" style="padding-bottom:96px"><p class="mono">{label}</p><h2>프로젝트 목차</h2><p class="intro">{desc}</p><div class="table">{toc}</div></section></div>
{"".join(project(i,it[0]) for i,it in enumerate(items,1))}</main>
<footer><div class="in">CHOI SUBIN · PORTFOLIO_2027</div></footer></body></html>
"""
    (ROOT/name).mkdir(exist_ok=True)
    (ROOT/name/"index.html").write_text(html, encoding="utf-8")

for name in V:
    build(name)
