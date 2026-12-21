# -*- coding: utf-8 -*-
"""인사·총무 사이트(hr/) 생성 — 경영 대시보드와 완전히 분리된 HR 전용 사이트.

    python3 tools/build_hr.py

hr/ 폴더 하나만으로 돌아가는 독립 사이트입니다. 서버에서는 이 폴더를 HR 전용 도메인의
루트로 씁니다(deploy/hr.nginx.conf). 재무 숫자·경영 대시보드 링크가 섞이면 실패합니다.

    hr/index.html        직접 작성 (랜딩페이지 = 홈)
    hr/overview.html     직접 작성 (인사·총무 현황)
    hr/*.html            dashboard/ 화면 복사
    hr/assets/           style·chart 복사, app.js(HR 메뉴), data.js(재무 제외)
    hr/chatbot/          hr-chatbot 저장소의 화면을 복사하고 메뉴만 HR용으로 교체

원본(dashboard/, data/source.json)을 고치면 sync.py·deploy.sh 가 자동으로 다시 만듭니다.
"""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import block, js, people_metrics, rows  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "dashboard")
DST = os.path.join(ROOT, "hr")
CHATBOT = os.environ.get("CHATBOT_DIR", os.path.join(os.path.dirname(ROOT), "hr-chatbot"))

# 재무 정보가 없는 화면만 복사한다 (index.html·finance.html 제외).
PAGES = ["people.html", "recruiting.html", "pipeline.html", "simulator.html"]
FAVICONS = ["favicon.ico", "favicon-32.png", "favicon.svg"]
HR_DECISION = re.compile("인력|채용|인건비|교육|복리|근태|안전|임금|인사")

HEADER = ("<!-- 자동 생성: tools/build_hr.py — 직접 고치지 말고 원본을 고친 뒤 다시 실행하세요. -->\n")

HR_NAV = """const site = { name: "HR Portal", sub: "People &amp; Operations", home: "./", homeLabel: "HR 홈" };
  const groups = [
    ["현황", [
      ["overview.html", "인사·총무 현황", I.chart],
      ["people.html", "인력·조직", I.people],
      ["recruiting.html", "채용", I.target]
    ]],
    ["도구", [
      ["simulator.html", "인건비 시뮬레이터", I.calc],
      ["pipeline.html", "채용 파이프라인", I.funnel],
      ["chatbot/", "HR 챗봇", I.chat]
    ]]
  ];
"""

# HR 사이트 어디에도 있으면 안 되는 것 — 경영 대시보드로 이어지는 흔적과 재무 데이터
FORBIDDEN = re.compile(r"finance|/dashboard|Biz Portal|wonho98|revenue|costStructure|cashForecast"
                       r"|laborRatioPct: |materialIndex|unitCost|영업이익|현금 잔고")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(name, text):
    path = os.path.join(DST, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)  # 600으로 올라가면 웹서버가 못 읽어 403이 난다


def build_data():
    src = json.loads(read(os.path.join(ROOT, "data", "source.json")))
    labor_cost, attrition = people_metrics(src)
    shift = dict(src["shift"], dispatchCost=src["manufacturing"]["dispatch"])
    rec = src["recruiting"]
    fields = [
        ("asOf", js(src["meta"].get("asOf", ""))),
        ("months", js(src["months"])),
        ("monthLabels", js(src["monthLabels"])),
        ("people", "{\n%s\n  }" % block([
            ("headcount", src["kpi"]["headcount"]), ("laborCost", labor_cost),
            ("joins", src["kpi"]["joins"]), ("leaves", src["kpi"]["leaves"]),
            ("notes", src["notes"]["people"]), ("attritionPct", attrition)])),
        ("shift", "{\n%s\n  }" % block(list(shift.items()))),
        ("safety", "{\n%s\n  }" % block(list(src["safety"].items()))),
        ("departments", rows([{k: d[k] for k in ("name", "count", "cost", "note")}
                              for d in src["departments"]])),
        ("decisions", rows([d for d in src["decisions"] if HR_DECISION.search(d["title"])])),
        ("recruiting", "{\n    stages: %s,\n    candidates: %s,\n    positions: %s,\n    channels: %s\n  }" % (
            js(rec["stages"]), rows(rec["candidates"], indent=6),
            rows(rec["positions"], indent=6), rows(rec["channels"], indent=6))),
    ]
    return ("/* 인사·총무 대시보드 데이터 — 자동 생성(tools/build_hr.py), 모든 수치는 가상 데모 데이터 */\n"
            "const DATA = {\n%s\n};\n" % ",\n".join("  %s: %s" % f for f in fields))


def build_app():
    text, n = re.subn(r"/\* NAV:START.*?/\* NAV:END \*/\n", lambda m: HR_NAV,
                      read(os.path.join(SRC, "assets", "app.js")), flags=re.S)
    if n != 1:
        sys.exit("[오류] app.js 에서 NAV 블록을 찾지 못했습니다.")
    return text


def build_chatbot():
    path = os.path.join(CHATBOT, "static", "index.html")
    if not os.path.exists(path):
        print("[알림] hr-chatbot 저장소가 없어 기존 hr/chatbot/ 을 그대로 씁니다.")
        return
    html = re.sub(r'[ \t]*<a href="/dashboard/finance\.html">.*?</a>\n', "", read(path), flags=re.S)
    for old, new in (
        ('class="brand" href="/"', 'class="brand" href="../"'),
        ('<a href="/">', '<a href="../">'),
        ('href="/dashboard/index.html"', 'href="../overview.html"'),
        ('href="/dashboard/', 'href="../'),
        ('href="/chatbot/"', 'href="./"'),
        ('href="/favicon', 'href="../favicon'),
        ("Biz Portal", "HR Portal"),
        ("Executive Dashboard", "People &amp; Operations"),
        ("<span>종합 현황</span>", "<span>인사·총무 현황</span>"),
        ("포털 홈", "HR 홈"),
    ):
        if old not in html:
            sys.exit("[오류] 챗봇 화면에서 '%s' 를 찾지 못했습니다 — build_hr.py 를 맞춰 주세요." % old)
        html = html.replace(old, new)
    write("chatbot/index.html", html.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + HEADER, 1))


def check():
    """HR 사이트에 경영 대시보드 흔적이 남았는지 전수 확인."""
    bad = []
    for base, _, names in os.walk(DST):
        for name in names:
            path = os.path.join(base, name)
            if name.endswith((".html", ".js", ".css")) and "chart.umd" not in name:
                for i, line in enumerate(read(path).splitlines(), 1):
                    m = FORBIDDEN.search(line)
                    if m:
                        bad.append("%s:%d '%s'" % (os.path.relpath(path, ROOT), i, m.group()))
    return bad


def build():
    for name in PAGES:
        html = read(os.path.join(SRC, name)).replace('href="/favicon', 'href="favicon')
        html = html.replace("Biz Portal", "HR Portal")
        write(name, html.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + HEADER, 1))
    write("assets/data.js", build_data())
    write("assets/app.js", build_app())
    write("assets/style.css", read(os.path.join(SRC, "assets", "style.css")))
    write("assets/chart.umd.min.js", read(os.path.join(SRC, "assets", "chart.umd.min.js")))
    for name in FAVICONS:
        shutil.copyfile(os.path.join(ROOT, name), os.path.join(DST, name))
        os.chmod(os.path.join(DST, name), 0o644)
    for name in ("index.html", "overview.html"):
        os.chmod(os.path.join(DST, name), 0o644)
    build_chatbot()

    bad = check()
    if bad:
        print("[오류] HR 사이트에 경영·재무 내용이 섞였습니다:\n  " + "\n  ".join(bad))
        return 1
    print("HR 사이트 생성 완료: hr/ (재무 데이터·경영 링크 없음)")
    return 0


if __name__ == "__main__":
    sys.exit(build())
