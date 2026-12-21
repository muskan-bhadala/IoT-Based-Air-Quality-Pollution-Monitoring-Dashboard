# Wiring reference (ESP32 DevKit)

| Module | Module pin | ESP32 pin | Notes |
|---|---|---|---|
| MQ-135 | AO | GPIO 34 | ADC input; ensure output is <=3.3 V |
| MQ-135 | VCC | 5V | Sensor module supply, as module specifies |
| MQ-135 | GND | GND | Common ground |
| DHT22 | DATA | GPIO 4 | 10 kΩ pull-up to 3.3 V recommended |
| DHT22 | VCC | 3.3 V | Verify module requirements |
| SDS011 | TX | GPIO 16 (RX2) | UART; level compatibility check |
| SDS011 | RX | GPIO 17 (TX2) | UART |
| SDS011 | VCC | 5 V | Use stable supply |
| SDS011 | GND | GND | Common ground |

**Safety:** ESP32 pins are not 5-V tolerant. Confirm SDS011 UART logic voltage and level-shift when required. MQ-135 requires warm-up and calibration; this project uses a raw index rather than claiming calibrated gas concentrations.
