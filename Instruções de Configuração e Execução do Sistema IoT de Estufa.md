# Instruções de Configuração e Execução do Sistema IoT de Estufa

Este documento detalha os passos necessários para configurar e executar o sistema de monitoramento e controle de temperatura de estufa agrícola utilizando o protocolo MQTT.

## 1. Pré-requisitos

Certifique-se de que os seguintes softwares estejam instalados em seu ambiente:

- **Python 3.x**: O sistema foi desenvolvido em Python. Verifique a instalação com `python3 --version`.
- **pip**: Gerenciador de pacotes do Python. Verifique a instalação com `pip --version`.
- **Mosquitto MQTT Broker**: Um broker MQTT é essencial para a comunicação entre os componentes. As instruções abaixo cobrem a instalação do Mosquitto.

## 2. Instalação do Mosquitto MQTT Broker

Para instalar o Mosquitto em sistemas baseados em Debian/Ubuntu, execute os seguintes comandos no terminal:

```bash
sudo apt-get update
sudo apt-get install -y mosquitto mosquitto-clients
```

Após a instalação, o serviço Mosquitto deve iniciar automaticamente. Você pode verificar o status com:

```bash
sudo systemctl status mosquitto
```

Se o serviço não estiver ativo, inicie-o com:

```bash
sudo systemctl start mosquitto
```

## 3. Instalação das Dependências Python

Os scripts Python utilizam a biblioteca `paho-mqtt`. Instale-a usando pip:

```bash
pip install paho-mqtt
```

## 4. Estrutura de Arquivos

Certifique-se de que os seguintes arquivos estejam no mesmo diretório:

- `sensor_temperatura.py`: Simula um sensor de temperatura que publica dados no broker MQTT.
- `cliente_mqtt.py`: Cliente MQTT que subscreve aos dados de temperatura, analisa-os e publica comandos para o sistema de ventilação.
- `ventilacao_simulacao.py`: Simula o sistema de ventilação, respondendo aos comandos de ligar/desligar via MQTT.

## 5. Execução do Sistema

Para executar o sistema completo, você precisará abrir três terminais separados e executar um script em cada um:

### Terminal 1: Iniciar o Sensor de Temperatura

```bash
python3 sensor_temperatura.py
```

Este script começará a publicar temperaturas simuladas no tópico `estufa/temperatura` a cada 5 segundos.

### Terminal 2: Iniciar o Cliente MQTT (Lógica de Controle)

```bash
python3 cliente_mqtt.py
```

Este script irá se conectar ao broker, subscrever ao tópico de temperatura, e com base nos valores recebidos (intervalo ideal entre 18°C e 25°C), publicará comandos (`LIGAR` ou `DESLIGAR`) no tópico `estufa/ventilacao/comando`.

### Terminal 3: Iniciar a Simulação do Sistema de Ventilação

```bash
python3 ventilacao_simulacao.py
```

Este script irá se conectar ao broker, subscrever ao tópico de comando da ventilação e imprimirá no console se o sistema de ventilação foi ligado ou desligado, simulando a ação física.

## 6. Observações

- O `BROKER_ADDRESS` nos scripts está configurado como `localhost`. Se o broker estiver em uma máquina diferente, você precisará ajustar essa variável.
- O intervalo de temperatura ideal pode ser ajustado nas variáveis `IDEAL_TEMP_MIN` e `IDEAL_TEMP_MAX` dentro do arquivo `cliente_mqtt.py`.
- As mensagens de `DeprecationWarning` sobre a API do `paho-mqtt` são normais e indicam que a versão da API de callback está desatualizada, mas o código ainda funciona. Para remover o aviso, a linha `client = mqtt.Client()` pode ser alterada para `client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)` e as funções de callback (`on_connect`, `on_message`) precisam ser atualizadas para aceitar um novo parâmetro `properties`.

