import os
import random
import time
import requests

# Use deployed URL if available, otherwise localhost
BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:5000")
MACHINES = [
	"CAT-EX123",
	"CAT-EX124",
]


def generate_payload(machine_id: str):
	# Generate plausible ranges with occasional anomalies
	temperature = random.gauss(85, 8)
	vibration = max(0.2, random.gauss(2.5, 0.8))
	battery = max(5, min(100, random.gauss(70, 15)))
	fuel = max(3, min(100, random.gauss(50, 20)))
	engine_hours = random.uniform(500, 2500)
	oil_pressure = max(10, random.gauss(40, 8))
	hydraulic_pressure = max(80, random.gauss(150, 30))
	load_stress = max(5, min(100, random.gauss(55, 20)))

	# Inject anomalies with small probability
	if random.random() < 0.08:
		temperature = random.uniform(101, 120)
	if random.random() < 0.06:
		vibration = random.uniform(4.2, 6.0)
	if random.random() < 0.06:
		battery = random.uniform(10, 25)
	if random.random() < 0.06:
		fuel = random.uniform(5, 15)
	if random.random() < 0.05:
		oil_pressure = random.uniform(15, 24)
	if random.random() < 0.05:
		hydraulic_pressure = random.uniform(205, 240)
	if random.random() < 0.05:
		load_stress = random.uniform(86, 98)

	return {
		"machineId": machine_id,
		"temperature": round(temperature, 2),
		"vibration": round(vibration, 2),
		"battery": round(battery, 1),
		"fuel": round(fuel, 1),
		"engineHours": round(engine_hours, 1),
		"oilPressure": round(oil_pressure, 1),
		"hydraulicPressure": round(hydraulic_pressure, 1),
		"loadStress": round(load_stress, 1),
	}


def main():
	print(f"Sending data to {BACKEND_URL} ... Press Ctrl+C to stop")
	while True:
		for mid in MACHINES:
			payload = generate_payload(mid)
			try:
				resp = requests.post(f"{BACKEND_URL}/machine-data", json=payload, timeout=5)
				print(mid, payload, resp.status_code)
			except Exception as e:
				print("Error:", e)
			time.sleep(1)
		time.sleep(2)


if __name__ == "__main__":
	main()
