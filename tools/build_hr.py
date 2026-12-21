# -*- coding: utf-8 -*-
"""인사·총무 사이트(/hr/) 생성 — 재무를 뺀 HR 전용 주소를 만듭니다.

    python3 tools/build_hr.py

/hr/index.html(인사·총무 현황)은 직접 작성한 파일이고, 나머지 HR 화면은
dashboard/ 의 원본을 복사해 자산 경로만 ../dashboard/assets/ 로 바꿉니다.
사이드바는 app.js 가 /hr/ 경로를 보고 재무 메뉴를 뺀 HR 메뉴로 그립니다.

원본 화면을 고쳤으면 이 스크립트를 다시 실행하세요(sync.py·deploy.sh가 자동 실행).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "dashboard")
DST = os.path.join(ROOT, "hr")

# 재무 정보가 없는 화면만 복사한다 (index.html·finance.html 제외).
PAGES = ["people.html", "recruiting.html", "pipeline.html", "simulator.html"]

HEADER = ("<!-- 자동 생성: tools/build_hr.py 가 dashboard/%s 를 복사했습니다. "
          "직접 고치지 말고 원본을 고친 뒤 다시 실행하세요. -->\n")


def build():
    os.makedirs(DST, exist_ok=True)
    for name in PAGES:
        with open(os.path.join(SRC, name), encoding="utf-8") as f:
            html = f.read()
        out = (html.replace('href="assets/', 'href="../dashboard/assets/')
                   .replace('src="assets/', 'src="../dashboard/assets/'))
        if 'finance.html' in out:
            print("[오류] %s 에 재무 화면 링크가 있습니다 — HR 사이트에서 빼야 합니다." % name)
            return 1
        out = out.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + HEADER % name, 1)
        with open(os.path.join(DST, name), "w", encoding="utf-8") as f:
            f.write(out)
        print("hr/%s 생성" % name)
    return 0


if __name__ == "__main__":
    sys.exit(build())
