from typing import Dict, List, Any


def evaluate_rules(sensors: Dict[str, float]) -> List[Dict[str, Any]]:
	issues: List[Dict[str, Any]] = []

	# Temperature > 100 → Overheating risk
	if sensors.get("temperature", 0) > 100:
		issues.append({
			"title": "Overheating risk",
			"message": f"Temperature high ({sensors.get('temperature'):.1f} °C)",
			"recommendedAction": "Inspect cooling system; check coolant levels and airflow.",
			"severity": "High",
		})

	# Vibration > 4.0 → Abnormal vibration
	if sensors.get("vibration", 0) > 4.0:
		issues.append({
			"title": "Abnormal vibration",
			"message": f"Vibration elevated ({sensors.get('vibration'):.2f} mm/s)",
			"recommendedAction": "Check bearings, misalignment, and loose components.",
			"severity": "Medium",
		})

	# Battery < 30 → Low battery
	if sensors.get("battery", 100) < 30:
		issues.append({
			"title": "Low battery",
			"message": f"Battery level low ({sensors.get('battery'):.0f}%)",
			"recommendedAction": "Schedule charging or replace battery soon.",
			"severity": "Medium",
		})

	# Fuel < 20 → Low fuel alert
	if sensors.get("fuel", 100) < 20:
		issues.append({
			"title": "Low fuel",
			"message": f"Fuel critically low ({sensors.get('fuel'):.0f}%)",
			"recommendedAction": "Refuel immediately to prevent downtime.",
			"severity": "High",
		})

	# Oil pressure < 25 → Oil system issue
	if sensors.get("oilPressure", 100) < 25:
		issues.append({
			"title": "Oil system issue",
			"message": f"Oil pressure low ({sensors.get('oilPressure'):.1f} psi)",
			"recommendedAction": "Stop machine and check oil pump and levels.",
			"severity": "High",
		})

	# Hydraulic pressure > 200 → Hydraulic overload
	if sensors.get("hydraulicPressure", 0) > 200:
		issues.append({
			"title": "Hydraulic overload",
			"message": f"Hydraulic pressure high ({sensors.get('hydraulicPressure'):.1f} bar)",
			"recommendedAction": "Reduce load; inspect relief valves and lines.",
			"severity": "High",
		})

	# Load stress > 85% → Overuse warning
	if sensors.get("loadStress", 0) > 85:
		issues.append({
			"title": "Overuse warning",
			"message": f"Load stress high ({sensors.get('loadStress'):.0f}%)",
			"recommendedAction": "Reduce duty cycle; review operator behavior.",
			"severity": "Medium",
		})

	return issues




