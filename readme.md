# 한라산 예약 현황 디스코드 알림 봇 (Playwright)

한라산 탐방 예약 현황 페이지에서 지정한 날짜들의 잔여(표시) 수치를 주기적으로 확인하고,
변동이 생기면 Discord Webhook으로 알림을 보내는 봇입니다.

- 대상 페이지: https://visithalla.jeju.go.kr/reservation/status.do
- 방식: Playwright로 실제 렌더링된 DOM을 읽어서 숫자 추출
- 알림: Discord Webhook

---

## 1) 준비물

- Python 3.10+ (권장: 3.12)
- Linux/Ubuntu 계열이면 브라우저 의존성 설치 필요 (아래 참고)
- Discord Webhook URL

---

## 2) 설치 (가상환경 + 패키지)

프로젝트 폴더에서:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```