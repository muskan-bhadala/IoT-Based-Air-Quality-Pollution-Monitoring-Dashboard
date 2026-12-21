# IoT-Based Air Quality & Pollution Monitoring Dashboard

A beginner-friendly portfolio project that runs immediately in **simulation mode** (no ESP32 or sensors required). It includes a Streamlit live dashboard, simulated air sensor values, AQI classification, threshold alerts, CSV logging/download, and optional MQTT ingestion. ESP32 Arduino firmware and wiring notes are included for hardware extension.

> **Important:** MQ-135 is a broad gas-sensitive sensor; it does not independently provide accurate CO₂/CO concentration readings. Dashboard gas values are labeled as a raw gas index. AQI values are indicative and use a simplified PM2.5 breakpoint calculation, not a regulatory-grade measurement.

## 1. Project structure
```text
IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard/
├── app.py
├── sensor_simulator.py
├── aqi.py
├── requirements.txt
├── .env.example
├── data/                 # generated CSV log
├── firmware/
│   └── esp32_air_quality.ino
├── docs/
│   ├── wiring.md
│   └── architecture.md
└── README.md
```

## 2. Run on Windows (PowerShell)
1. Install Python 3.11+ from python.org and ensure Python is added to PATH.
2. Extract the ZIP into `D:\\IOT\\IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard`.
3. Open VS Code → **File > Open Folder** → select the extracted project folder.
4. In VS Code terminal (PowerShell), execute each command:
```powershell
cd D:\IOT\IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```
5. Browser dashboard opens, typically at `http://localhost:8501`.
6. Set **Data source = Simulation** to see live changing readings. Use sidebar controls to adjust interval/alert thresholds.
7. CSV records are saved to `data/air_quality_log.csv`; use dashboard's download button to export.

If `py -3.13` isn't available, use `py -3` instead. Do not type the `PS ...>` prompt itself.

## 3. Dashboard features
- Live PM2.5, PM10, temperature, humidity and raw gas-index metrics
- Simplified indicative AQI and color/status category
- Trend charts and recent readings table
- Adjustable pollution thresholds and alert banner
- Download CSV records
- Simulation mode runs without physical hardware or cloud account

## 4. Optional MQTT mode
Install/run a Mosquitto broker or use a broker you are authorized to access. Configure MQTT settings in the app sidebar. Expected topic: `airquality/node1/data`; JSON fields: `temp`, `hum`, `gas`, `pm25`, `pm10`. MQTT mode requires network connectivity and the broker to be reachable. Do not publish credentials or private data.

## 5. ESP32 hardware
Open `firmware/esp32_air_quality.ino` in Arduino IDE. Install libraries **PubSubClient** and **DHT sensor library** (Adafruit). Edit Wi-Fi credentials and MQTT broker. Refer to `docs/wiring.md`.

SDS011 UART data frame handling in firmware checks header and checksum. MQ-135 is reported as a raw ADC index. Ensure voltage compatibility: ESP32 GPIO pins are **3.3 V only**; level-shift SDS011 TX if needed, and never feed 5 V analog output directly into ESP32 ADC. This prototype is for learning, not health/safety decisions.

## 6. Tests
```powershell
python -m pytest -q
```

## 7. GitHub portfolio
Suggested repository: `IoT-Based-Air-Quality-Pollution-Monitoring-Dashboard`
Suggested topics: `iot`, `esp32`, `air-quality-monitoring`, `streamlit`, `mqtt`, `python`, `aqi`, `environmental-monitoring`, `smart-city`
