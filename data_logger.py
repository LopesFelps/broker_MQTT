
import paho.mqtt.client as mqtt
import time
import csv
from datetime import datetime

BROKER_ADDRESS = "localhost"
PORT = 1883
TEMP_TOPIC = "estufa/temperatura"
VENT_TOPIC = "estufa/ventilacao/comando"

DATA_FILE = "simulation_data.csv"

def on_connect(client, userdata, flags, rc, properties):
    if rc == 0:
        print("Data Logger conectado ao broker MQTT!")
        client.subscribe(TEMP_TOPIC)
        client.subscribe(VENT_TOPIC)
        print(f"Subscrito aos tópicos: {TEMP_TOPIC} e {VENT_TOPIC}")
    else:
        print(f"Falha na conexão do Data Logger, código de retorno: {rc}")

def on_message(client, userdata, msg, properties):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    topic = msg.topic
    payload = msg.payload.decode()

    with open(DATA_FILE, 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        if csvfile.tell() == 0: # Write header only if file is empty
            writer.writerow(["Timestamp", "Topic", "Payload"])
        writer.writerow([timestamp, topic, payload])
    print(f"Dados registrados: {timestamp}, {topic}, {payload}")

# Initialize CSV file with header if it doesn't exist or is empty
try:
    with open(DATA_FILE, 'x', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Timestamp", "Topic", "Payload"])
except FileExistsError:
    pass # File already exists, do nothing

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER_ADDRESS, PORT, 60)
client.loop_forever()


