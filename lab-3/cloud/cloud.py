import paho.mqtt.client as mqtt
import json
import os

BROKER = os.getenv('MQTT_BROKER', 'mosquitto-broker')
PORT = int(os.getenv('MQTT_PORT', '1883'))
TOPIC = os.getenv('MQTT_TOPIC', 'cloud/alerts')


def on_connect(client, userdata, flags, rc):
    print(f'[CLOUD] Подключено к {BROKER}:{PORT}')
    client.subscribe(TOPIC)
    print(f'[CLOUD] Подписан на топик: {TOPIC}')
    print('[CLOUD] Ожидаю алерты...')


def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    temp = data['temperature']
    sensor = data['sensor_id']
    ts = data['timestamp']
    print(f'[{ts}] ALERT!!! - сенсор: {sensor}, температура: {temp}°C')


client = mqtt.Client('cloud-monitor')
client.on_connect = on_connect
client.on_message = on_message
print(f'[CLOUD] Подключаюсь к {BROKER}:{PORT}...')
client.connect(BROKER, PORT, 60)
client.loop_forever()