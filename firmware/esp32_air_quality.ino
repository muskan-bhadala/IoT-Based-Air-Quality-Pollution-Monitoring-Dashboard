#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT22
#define MQ135_PIN 34
#define RX2 16
#define TX2 17

const char* ssid = "Your_SSID";
const char* password = "Your_Password";
const char* mqtt_server = "broker.hivemq.com";
const char* topic = "airquality/node1/data";

WiFiClient wifiClient;
PubSubClient mqtt(wifiClient);
DHT dht(DHTPIN, DHTTYPE);

bool readSDS011(float &pm25, float &pm10) {
  // SDS011 frame: AA C0, PM2.5 low/high, PM10 low/high, ID1, ID2, checksum, AB
  while (Serial2.available() >= 10) {
    uint8_t frame[10];
    if (Serial2.read() != 0xAA) continue;
    if (Serial2.read() != 0xC0) continue;
    frame[0] = 0xAA; frame[1] = 0xC0;
    if (Serial2.readBytes(frame + 2, 8) != 8) return false;
    uint8_t sum = 0;
    for (int i = 2; i <= 7; i++) sum += frame[i];
    if (frame[8] != sum || frame[9] != 0xAB) continue;
    pm25 = ((uint16_t)frame[2] | ((uint16_t)frame[3] << 8)) / 10.0;
    pm10 = ((uint16_t)frame[4] | ((uint16_t)frame[5] << 8)) / 10.0;
    return true;
  }
  return false;
}

void connectMQTT() {
  while (!mqtt.connected()) {
    String clientId = "AirNode-" + String((uint32_t)ESP.getEfuseMac(), HEX);
    if (mqtt.connect(clientId.c_str())) break;
    delay(2000);
  }
}

void setup() {
  Serial.begin(115200);
  Serial2.begin(9600, SERIAL_8N1, RX2, TX2);
  dht.begin();
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) delay(500);
  mqtt.setServer(mqtt_server, 1883);
}

void loop() {
  if (!mqtt.connected()) connectMQTT();
  mqtt.loop();

  float pm25, pm10;
  if (readSDS011(pm25, pm10)) {
    float temp = dht.readTemperature();
    float hum = dht.readHumidity();
    int gas = analogRead(MQ135_PIN); // raw ADC index; not ppm
    char payload[200];
    snprintf(payload, sizeof(payload),
      "{\"temp\":%.1f,\"hum\":%.1f,\"gas\":%d,\"pm25\":%.1f,\"pm10\":%.1f}",
      temp, hum, gas, pm25, pm10);
    mqtt.publish(topic, payload);
    Serial.println(payload);
  }
  delay(5000);
}
