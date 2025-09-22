
import paho.mqtt.client as mqtt
import time
import random

BROKER_ADDRESS = "localhost"
PORT = 1883
TOPIC = "estufa/temperatura"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Sensor conectado ao broker MQTT!")
    else:
        print(f"Falha na conexão, código de retorno: {rc}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect

client.connect(BROKER_ADDRESS, PORT, 60)
client.loop_start()

try:
    while True:
        temperature = round(random.uniform(15.0, 30.0), 2) # Simula temperatura entre 15 e 30 graus
        client.publish(TOPIC, str(temperature))
        print(f"Temperatura publicada: {temperature}°C")
        time.sleep(5) # Envia dados a cada 5 segundos
except KeyboardInterrupt:
    print("Sensor de temperatura encerrado.")
finally:
    client.loop_stop()
    client.disconnect()


