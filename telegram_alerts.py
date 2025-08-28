import os
import requests
from typing import Dict, Any


DEBUG_TELEGRAM = os.getenv("DEBUG_TELEGRAM", "0") == "1"


def send_telegram_alert(alert: Dict[str, Any]) -> None:
	"""Send alert to Telegram if credentials are configured.

	Expects env vars:
	- TELEGRAM_BOT_TOKEN
	- TELEGRAM_CHAT_ID (dealer/group chat id)
	"""
	bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
	chat_id = os.getenv("TELEGRAM_CHAT_ID")
	if not bot_token or not chat_id:
		if DEBUG_TELEGRAM:
			print("[telegram] Skipped: missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID")
		return

	machine_id = alert.get("machineId", "Unknown")
	title = alert.get("title", "Alert")
	message = alert.get("message", "")
	recommended = alert.get("recommendedAction", "")

	text = (
		f"\ud83d\udea8 Alert: Machine {machine_id}\n"
		f"Issue: {title} - {message}\n"
		f"Action: {recommended}"
	)

	url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
	payload = {"chat_id": chat_id, "text": text}
	try:
		resp = requests.post(url, json=payload, timeout=8)
		if DEBUG_TELEGRAM:
			print("[telegram] POST", url)
			print("[telegram] payload", payload)
			print("[telegram] status", resp.status_code)
			print("[telegram] body", resp.text[:500])
	except Exception as e:
		if DEBUG_TELEGRAM:
			print("[telegram] exception", str(e))
		pass

