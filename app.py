import os
import time
from collections import deque
from typing import Dict, Any

from flask import Flask, request, jsonify, send_from_directory
from flask_socketio import SocketIO
from dotenv import load_dotenv

from rules import evaluate_rules
from telegram_alerts import send_telegram_alert

# Load environment variables from .env if present
load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="/static")
# CORS is not strictly necessary since dashboard is served by the same Flask app
socketio = SocketIO(app, cors_allowed_origins="*")

# In-memory storage for prototype
# Structure: {
#   machine_id: {
#       "latest": { ...sensor fields..., "status": str, "issues": [ ... ] },
#       "history": deque(maxlen=500),  # each item: {"ts": epoch_ms, ...sensor fields...}
#   }
# }
MACHINES: Dict[str, Dict[str, Any]] = {}
RECENT_ALERTS: deque = deque(maxlen=100)


@app.route("/")
def index():
	return send_from_directory(app.static_folder, "index.html")


@app.get("/api/summary")
def get_summary():
	total = len(MACHINES)
	healthy = 0
	at_risk = 0
	for m in MACHINES.values():
		status = m.get("latest", {}).get("status", "Unknown")
		if status == "Healthy":
			healthy += 1
		elif status in ("Warning", "Alert"):
			at_risk += 1
	return jsonify({
		"totalMachines": total,
		"healthyMachines": healthy,
		"atRiskMachines": at_risk,
	})


@app.get("/api/alerts")
def get_alerts():
	return jsonify(list(RECENT_ALERTS))


@app.post("/api/test-telegram")
def test_telegram():
	machine_id = request.json.get("machineId", "CAT-EX123") if request.is_json else "CAT-EX123"
	alert = {
		"ts": int(time.time() * 1000),
		"machineId": machine_id,
		"title": "Test Alert",
		"message": "This is a test message from the Predictive Maintenance backend.",
		"recommendedAction": "If you received this, Telegram is configured correctly.",
		"severity": "Medium",
	}
	send_telegram_alert(alert)
	return jsonify({"ok": True})


@app.post("/machine-data")
def receive_machine_data():
	payload = request.get_json(silent=True) or {}
	machine_id = payload.get("machineId")
	if not machine_id:
		return jsonify({"error": "machineId is required"}), 400

	# Extract sensor fields (provide defaults for robustness)
	timestamp_ms = int(time.time() * 1000)
	sensor_fields = {
		"temperature": float(payload.get("temperature", 0.0)),
		"vibration": float(payload.get("vibration", 0.0)),
		"battery": float(payload.get("battery", 0.0)),
		"fuel": float(payload.get("fuel", 0.0)),
		"engineHours": float(payload.get("engineHours", 0.0)),
		"oilPressure": float(payload.get("oilPressure", 0.0)),
		"hydraulicPressure": float(payload.get("hydraulicPressure", 0.0)),
		"loadStress": float(payload.get("loadStress", 0.0)),
	}

	issues = evaluate_rules(sensor_fields)
	status = "Healthy" if not issues else ("Alert" if any(i.get("severity") == "High" for i in issues) else "Warning")

	machine_entry = MACHINES.setdefault(machine_id, {"latest": {}, "history": deque(maxlen=500)})
	machine_entry["latest"] = {
		**sensor_fields,
		"status": status,
		"issues": issues,
		"ts": timestamp_ms,
	}
	machine_entry["history"].append({"ts": timestamp_ms, **sensor_fields})

	# Broadcast real-time update
	socketio.emit("machine_update", {"machineId": machine_id, **machine_entry["latest"]})

	# Create alerts and send to Telegram if configured
	for issue in issues:
		alert_payload = {
			"ts": timestamp_ms,
			"machineId": machine_id,
			"title": issue.get("title"),
			"message": issue.get("message"),
			"recommendedAction": issue.get("recommendedAction"),
			"severity": issue.get("severity"),
		}
		RECENT_ALERTS.appendleft(alert_payload)
		socketio.emit("alert", alert_payload)
		send_telegram_alert(alert_payload)

	return jsonify({"ok": True, "status": status, "issues": issues})


# Placeholder for future ML/anomaly detection integration
# def evaluate_ml_model(sensor_fields: Dict[str, float]):
# 	return []


if __name__ == "__main__":
	port = int(os.getenv("PORT", "5000"))
	# gevent is installed; SocketIO will use best async mode available
	socketio.run(app, host="0.0.0.0", port=port)

