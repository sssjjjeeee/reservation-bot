import requests
from bs4 import BeautifulSoup
import time

# 텔레그램 설정
TELEGRAM_TOKEN = "7897283338:AAGwHSeWXQZCj4nFcpcMnbk78JDvobz1Nz8"
CHAT_ID = "8285682149"
TELEGRAM_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

# 확인할 예약 사이트 목록
SITES = [
    {
        "name": "9월 성내천 주말",
        "url": "https://yeyak.seoul.go.kr/web/reservation/selectReservView.do?rsv_svc_id=S250813171227551849&currentPage=1"
    },
    {
        "name": "9월 성내천 평일",
        "url": "https://yeyak.seoul.go.kr/web/reservation/selectReservView.do?rsv_svc_id=S250813165653320408&currentPage=1"
    },
    {
        "name": "어린이대공원 토일 주간",
        "url": "https://yeyak.seoul.go.kr/web/reservation/selectReservView.do?rsv_svc_id=S250814234853515674&currentPage=1"
    },
    {
        "name": "어린이대공원 토일 야간",
        "url": "https://yeyak.seoul.go.kr/web/reservation/selectReservView.do?rsv_svc_id=S250814235532047678&currentPage=1"
    }
]

def check_reservation(site):
    resp = requests.get(site["url"])
    resp.encoding = "utf-8"  # 한글 깨짐 방지
    soup = BeautifulSoup(resp.text, "html.parser")

    available = []
    # 각 시간대 확인
    for row in soup.find_all("tr"):
        cells = row.find_all("td")
        if len(cells) >= 2:
            time_str = cells[0].get_text(strip=True)
            status_str = cells[1].get_text(strip=True)
            if "예약가능" in status_str or "취소" in status_str:
                available.append(f"{time_str} ({status_str})")
    return available

def send_message(msg):
    requests.post(TELEGRAM_URL, data={"chat_id": CHAT_ID, "text": msg})

while True:
    try:
        for site in SITES:
            available_times = check_reservation(site)
            if available_times:
                msg = f"✅ [{site['name']}] 예약 가능!\n시간대:\n" + "\n".join(available_times) + f"\n👉 {site['url']}"
                send_message(msg)
    except Exception as e:
        print("Error:", e)
    time.sleep(60)  # 1분마다 확인
