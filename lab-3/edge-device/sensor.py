import paho.mqtt.client as mqtt
import random
import time
import json
import os
from datetime import datetime

MQTT_BROKER = os.getenv("MQTT_BROKER", "mosquitto-broker")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "factory/temperature")
SENSOR_ID = os.getenv("SENSOR_ID", "sensor-001")

MIN_TEMP = 60
MAX_TEMP = 100
NORMAL_TEMP_RANGE = (65, 75)
ANOMALY_CHANCE = 0.15

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[SENSOR] Поключено к MQTT брокеру {MQTT_BROKER}:{MQTT_PORT}")
    else:
        print(f"[SENSOR] Не удалось подключться: {rc}")


def generate_temperature():
    if random.random() < ANOMALY_CHANCE:
        return round(random.uniform(80, MAX_TEMP), 2)
    else:
        return round(random.uniform(NORMAL_TEMP_RANGE[0], NORMAL_TEMP_RANGE[1]), 2)


def main():
    client = mqtt.Client(client_id=SENSOR_ID)
    client.on_connect = on_connect

    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_start()

    while True:
        temperature = generate_temperature()
        timestamp = datetime.now().isoformat()

        payload = {
            "sensor_id": SENSOR_ID,
            "temperature": temperature,
            "timestamp": timestamp,
            "unit": "celsius"
        }

        message = json.dumps(payload)
        client.publish(MQTT_TOPIC, message, qos=1)

        status = " ALERT" if temperature > 80 else " OK"
        print(f"[{timestamp}] {status} - температура: {temperature}°C")

        time.sleep(1)


if __name__ == "__main__":
    main()