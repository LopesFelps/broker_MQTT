
import paho.mqtt.client as mqtt

BROKER_ADDRESS = "localhost"
PORT = 1883
VENT_TOPIC = "estufa/ventilacao/comando"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Simulador de Ventilação conectado ao broker MQTT!")
        client.subscribe(VENT_TOPIC)
        print(f"Subscrito ao tópico: {VENT_TOPIC}")
    else:
        print(f"Falha na conexão, código de retorno: {rc}")

def on_message(client, userdata, msg):
    command = msg.payload.decode()
    if command == "LIGAR":
        print("Sistema de Ventilação: LIGADO")
    elif command == "DESLIGAR":
        print("Sistema de Ventilação: DESLIGADO")
    else:
        print(f"Comando desconhecido para ventilação: {command}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER_ADDRESS, PORT, 60)
client.loop_forever()


