
import paho.mqtt.client as mqtt

BROKER_ADDRESS = "localhost"
PORT = 1883
TEMP_TOPIC = "estufa/temperatura"
VENT_TOPIC = "estufa/ventilacao/comando"

IDEAL_TEMP_MIN = 18.0
IDEAL_TEMP_MAX = 25.0

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Cliente conectado ao broker MQTT!")
        client.subscribe(TEMP_TOPIC)
        print(f"Subscrito ao tópico: {TEMP_TOPIC}")
    else:
        print(f"Falha na conexão, código de retorno: {rc}")

def on_message(client, userdata, msg):
    temperature = float(msg.payload.decode())
    print(f"Temperatura recebida: {temperature}°C")

    if temperature < IDEAL_TEMP_MIN:
        print(f"Temperatura ({temperature}°C) abaixo do ideal. Ligando ventilação.")
        client.publish(VENT_TOPIC, "LIGAR")
    elif temperature > IDEAL_TEMP_MAX:
        print(f"Temperatura ({temperature}°C) acima do ideal. Ligando ventilação.")
        client.publish(VENT_TOPIC, "LIGAR")
    else:
        print(f"Temperatura ({temperature}°C) dentro do ideal. Desligando ventilação.")
        client.publish(VENT_TOPIC, "DESLIGAR")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER_ADDRESS, PORT, 60)
client.loop_forever()


