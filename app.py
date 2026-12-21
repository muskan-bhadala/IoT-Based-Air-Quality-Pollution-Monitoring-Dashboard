import json, os, time
from datetime import datetime
import pandas as pd
import streamlit as st
from aqi import pm25_aqi, category
from sensor_simulator import read_simulated_sensors

st.set_page_config(page_title="Air Quality Monitor", page_icon="🌫️", layout="wide")
st.title("🌫️ IoT-Based Air Quality & Pollution Monitoring")
st.caption("ESP32-style environmental monitoring dashboard • simulation mode available • prototype only")

with st.sidebar:
    st.header("Settings")
    source = st.selectbox("Data source", ["Simulation", "MQTT"])
    refresh_seconds = st.slider("Refresh interval (seconds)", 3, 15, 5)
    pm25_limit = st.number_input("PM2.5 alert threshold (µg/m³)", min_value=1, max_value=500, value=100)
    gas_limit = st.number_input("Raw gas-index alert threshold", min_value=1, max_value=4095, value=250)
    st.markdown("---")
    mqtt_host = st.text_input("MQTT broker host", "broker.hivemq.com")
    mqtt_port = st.number_input("MQTT port", 1, 65535, 1883)
    mqtt_topic = st.text_input("MQTT topic", "airquality/node1/data")
    st.caption("MQTT source waits for a message. Use a broker you are authorized to access.")

def get_mqtt_message():
    try:
        import paho.mqtt.client as mqtt
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        received = {}
        def on_message(client, userdata, msg):
            try: received.update(json.loads(msg.payload.decode("utf-8")))
            except Exception: pass
        client.on_message = on_message
        client.connect(mqtt_host, int(mqtt_port), 10)
        client.subscribe(mqtt_topic)
        client.loop_start()
        time.sleep(2)
        client.loop_stop()
        client.disconnect()
        if received:
            received["timestamp"] = datetime.now().isoformat(timespec="seconds")
            return received
    except Exception as e:
        st.warning(f"MQTT connection/message unavailable: {e}")
    return None

if "records" not in st.session_state:
    st.session_state.records = []

if source == "Simulation":
    reading = read_simulated_sensors()
else:
    reading = get_mqtt_message()
    if not reading:
        st.info("Waiting for MQTT data. Showing a simulated sample so the dashboard remains visible.")
        reading = read_simulated_sensors()

reading.setdefault("pm25", 0)
reading.setdefault("pm10", 0)
reading.setdefault("temp", 0)
reading.setdefault("hum", 0)
reading.setdefault("gas", 0)
aqi = pm25_aqi(float(reading["pm25"]))
status = category(aqi)
alert = float(reading["pm25"]) > pm25_limit or float(reading["gas"]) > gas_limit

if alert:
    st.error(f"⚠️ POLLUTION ALERT — PM2.5: {reading['pm25']} µg/m³ | Raw gas index: {reading['gas']}")
else:
    st.success(f"Status: {status} • AQI (indicative): {aqi}")

c1,c2,c3,c4,c5,c6 = st.columns(6)
c1.metric("PM2.5", f"{reading['pm25']} µg/m³")
c2.metric("PM10", f"{reading['pm10']} µg/m³")
c3.metric("AQI (indicative)", aqi, status)
c4.metric("Temperature", f"{reading['temp']} °C")
c5.metric("Humidity", f"{reading['hum']} %")
c6.metric("Raw gas index", reading["gas"])

record = {**reading, "aqi": aqi, "category": status, "alert": alert}
st.session_state.records.append(record)
st.session_state.records = st.session_state.records[-300:]
df = pd.DataFrame(st.session_state.records)

st.subheader("📈 Sensor trends")
if len(df) > 1:
    chart_df = df.set_index("timestamp")[["pm25", "pm10", "temp", "hum", "gas"]]
    st.line_chart(chart_df)
else:
    st.info("Trend chart will appear after multiple readings.")

st.subheader("🧾 Recent readings")
st.dataframe(df.tail(20).iloc[::-1], use_container_width=True, hide_index=True)
csv = df.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download readings CSV", csv, "air_quality_readings.csv", "text/csv")

os.makedirs("data", exist_ok=True)
log_path = "data/air_quality_log.csv"
if not os.path.exists(log_path):
    df.to_csv(log_path, index=False)
else:
    # Append only the latest sample for the current rerun.
    pd.DataFrame([record]).to_csv(log_path, mode="a", header=False, index=False)

st.caption("Educational prototype. Simulated readings are not actual ambient measurements. MQ-135 gas index is not calibrated ppm; do not use for safety decisions.")
time.sleep(refresh_seconds)
st.rerun()
