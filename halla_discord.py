import time
import requests
from datetime import datetime
from playwright.sync_api import sync_playwright

# =========================
# 설정
# =========================
DISCORD_WEBHOOK = "디스코드 웹북링크"

WATCH_DATES = [
    "2026-01-25"
]

URL = "https://visithalla.jeju.go.kr/reservation/status.do"
CHECK_EVERY_SEC = 60


# =========================
def discord(msg):
    requests.post(DISCORD_WEBHOOK, json={"content": msg})


def weekday_kor(date_str):
    days = ["월","화","수","목","금","토","일"]
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return days[d.weekday()]


def get_remain(page, date):
    key = date.replace("-", "")
    cell = page.locator(f"#TD_{key}")

    if cell.count() == 0:
        return 0

    if "rev_full" in (cell.get_attribute("class") or ""):
        return 0

    # num_title 안의 첫 번째 title01이 실제 예약가능 영역
    span = cell.locator(".num_title .title01").nth(0).locator("span")
    if span.count() == 0:
        return 0

    try:
        return int(span.inner_text().strip())
    except:
        return 0


# =========================
# 메인
# =========================
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL, wait_until="networkidle")

    time.sleep(6)  # JS 렌더링 대기

    # ----- 시작 요약 -----
    last = {}
    summary = "📊 **한라산 예약 현황**\n"

    for d in WATCH_DATES:
        c = get_remain(page, d)
        w = weekday_kor(d)
        summary += f"{d} ({w}) → {c}명\n"
        last[d] = c

    discord(summary)

    # ----- 실시간 감시 -----
    while True:
        page.reload(wait_until="networkidle")
        time.sleep(6)

        for d in WATCH_DATES:
            c = get_remain(page, d)

            if last[d] != c:
                w = weekday_kor(d)
                discord(
                    f"🔔 **한라산 예약 변동!**\n"
                    f"📅 {d} ({w})\n"
                    f"👥 {last[d]} → {c}\n"
                    f"{URL}"
                )

            last[d] = c

        time.sleep(CHECK_EVERY_SEC)
