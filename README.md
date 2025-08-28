# Predictive Maintenance Alert System (Prototype)

A hackathon-friendly prototype for Caterpillar rental machines. Includes:
- Flask backend with Socket.IO real-time updates
- Rule-based health checks and Telegram alerts
- React dashboard (served statically by Flask)
- Python IoT simulator generating fake machine data

## Requirements
- Python 3.10+
- Node not required (React via CDN)

## Setup
1. Create and activate a virtualenv (recommended).
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Configure environment:
```bash
copy .env.example .env   # Windows
# then edit .env to set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID (optional)
```

## Run Backend
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Run IoT Simulator
In another terminal:
```bash
python simulate_iot.py
```
This will POST telemetry for machines like `CAT-EX123`.

## Telegram Alerts (Optional)
- Create a Bot via @BotFather, get `TELEGRAM_BOT_TOKEN`.
- Add the bot to a chat and obtain `TELEGRAM_CHAT_ID` (user or group).
- Set both in `.env`. Alerts will be sent for High/Medium severity issues.

## Rule-Based Checks
- Temperature > 100 → Overheating risk (High)
- Vibration > 4.0 → Abnormal vibration (Medium)
- Battery < 30 → Low battery (Medium)
- Fuel < 20 → Low fuel (High)
- Oil pressure < 25 → Oil system issue (High)
- Hydraulic pressure > 200 → Hydraulic overload (High)
- Load stress > 85% → Overuse warning (Medium)
- Else → Machine Healthy

## Future Work
- Replace rules with ML anomaly detection/prediction hooks.
- Persist data in a DB, add auth/multi-tenant views, and historical analytics.




