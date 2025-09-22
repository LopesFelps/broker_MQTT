# Relatório de Funcionamento e Decisões de Design do Sistema IoT de Estufa

## 1. Introdução

Este relatório descreve o desenvolvimento de um sistema IoT para monitoramento e controle de temperatura em uma estufa agrícola, utilizando o protocolo MQTT. O objetivo principal é manter a temperatura da estufa dentro de um intervalo ideal (18°C a 25°C) através do acionamento de um sistema de ventilação, além de permitir a visualização do status da ventilação.

## 2. Arquitetura do Sistema

O sistema é composto por três componentes principais que se comunicam através de um broker MQTT:

1.  **Sensor de Temperatura (Simulado)**: Publica dados de temperatura periodicamente.
2.  **Cliente MQTT (Lógica de Controle)**: Subscreve aos dados de temperatura, analisa-os e publica comandos para o sistema de ventilação.
3.  **Sistema de Ventilação (Simulado)**: Subscreve aos comandos e simula o ligar/desligar da ventilação.

O **Broker MQTT** (Mosquitto) atua como o hub central, facilitando a comunicação assíncrona entre todos os componentes.

## 3. Componentes Desenvolvidos

### 3.1. Sensor de Temperatura (`sensor_temperatura.py`)

-   **Funcionalidade**: Simula a leitura de temperatura de um sensor real. Gera valores aleatórios de temperatura entre 15°C e 30°C.
-   **Decisões de Design**:
    -   **Geração Aleatória**: Para simular um ambiente dinâmico, optou-se por gerar temperaturas aleatórias. Em um cenário real, este script seria substituído por um dispositivo físico com um sensor de temperatura.
    -   **Publicação Periódica**: Os dados são publicados a cada 5 segundos no tópico `estufa/temperatura`. Este intervalo pode ser ajustado conforme a necessidade de monitoramento.
    -   **Conexão e Reconexão**: Utiliza a biblioteca `paho-mqtt` para gerenciar a conexão com o broker, incluindo a lógica de reconexão automática em caso de falha.

### 3.2. Cliente MQTT (`cliente_mqtt.py`)

-   **Funcionalidade**: É o cérebro do sistema. Ele monitora a temperatura e toma decisões sobre o acionamento da ventilação.
-   **Decisões de Design**:
    -   **Subscrição**: Subscreve ao tópico `estufa/temperatura` para receber os dados do sensor.
    -   **Lógica de Controle**: Compara a temperatura recebida com um intervalo ideal (18°C a 25°C). Se a temperatura estiver fora deste intervalo, publica o comando `LIGAR` no tópico `estufa/ventilacao/comando`. Caso contrário, publica `DESLIGAR`.
    -   **Flexibilidade**: Os limites de temperatura ideal (`IDEAL_TEMP_MIN`, `IDEAL_TEMP_MAX`) são definidos como variáveis, permitindo fácil ajuste sem modificar a lógica principal.

### 3.3. Simulação do Sistema de Ventilação (`ventilacao_simulacao.py`)

-   **Funcionalidade**: Simula o comportamento de um sistema de ventilação físico.
-   **Decisões de Design**:
    -   **Subscrição**: Subscreve ao tópico `estufa/ventilacao/comando` para receber as instruções do cliente MQTT.
    -   **Ação Simulada**: Ao receber `LIGAR` ou `DESLIGAR`, imprime o status correspondente no console. Em uma implementação real, este script controlaria um relé ou outro atuador para ligar/desligar a ventilação.
    -   **Feedback Visual**: A saída no console fornece feedback imediato sobre o estado da ventilação, atendendo ao requisito de visualização do status.

## 4. Protocolo MQTT

O MQTT (Message Queuing Telemetry Transport) foi escolhido devido às suas características ideais para sistemas IoT:

-   **Leveza**: Protocolo de baixo consumo de banda e recursos, adequado para dispositivos com restrições de hardware.
-   **Publicação/Subscrição**: Permite uma arquitetura desacoplada, onde os componentes não precisam conhecer uns aos outros diretamente, apenas o broker.
-   **Assíncrono**: A comunicação não bloqueia os componentes, permitindo que cada um opere de forma independente.
-   **Confiabilidade**: Suporta diferentes níveis de Qualidade de Serviço (QoS) para garantir a entrega das mensagens.

## 5. Conclusão

O sistema desenvolvido demonstra uma solução funcional para o monitoramento e controle de temperatura em uma estufa agrícola utilizando MQTT. A modularidade dos componentes permite fácil expansão e adaptação para diferentes cenários. As decisões de design foram tomadas visando a simplicidade, eficiência e clareza, facilitando a compreensão e manutenção do código.

