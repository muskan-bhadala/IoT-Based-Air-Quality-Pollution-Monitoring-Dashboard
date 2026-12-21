# Architecture

```text
PM sensor (SDS011/PMS5003) ─┐
MQ-135 gas sensor (raw ADC) ├─> ESP32 ── Wi-Fi/MQTT ──> Streamlit Dashboard
DHT22 temperature/humidity ─┘                              ├─ Live metrics
                                                           ├─ Trend graph
                                                           ├─ Threshold alerts
                                                           └─ CSV log/export
```

This project defaults to software simulation for quick demonstration. MQTT is an optional data source. A production system would require secure transport/authentication, sensor calibration, robust persistence, and regulatory-grade instrumentation.
