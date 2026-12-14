Reconhecimento de Objetos com Orange Pi Zero 3 e Webcam do Desktop

Sistema distribuído de visão computacional desenvolvido em Python, utilizando OpenCV, PyTorch e arquitetura preparada para integração com YOLO.

O projeto utiliza uma webcam conectada a um computador desktop como fonte de vídeo e uma Orange Pi Zero 3 como unidade de processamento de inteligência artificial.

A comunicação entre os dispositivos ocorre por meio de uma rede local Wi-Fi/Ethernet. O gerenciamento da Orange Pi é realizado remotamente pelo desktop, utilizando SSH.

1. Objetivo do projeto

Desenvolver um sistema de reconhecimento e detecção de objetos em tempo real, utilizando a capacidade de processamento da Orange Pi Zero 3.

O desktop disponibiliza as imagens capturadas pela webcam através de um servidor Python Flask, utilizando transmissão MJPEG.

A Orange Pi recebe o vídeo pela rede, processa os frames com OpenCV e executa o modelo de inteligência artificial para identificar objetos.

Objetivos específicos
Capturar imagens utilizando a webcam do desktop.
Disponibilizar o vídeo através de um servidor Flask.
Transmitir os frames pela rede local utilizando MJPEG.
Receber e decodificar o vídeo na Orange Pi.
Executar modelos de reconhecimento de objetos.
Identificar pessoas, veículos e objetos comuns.
Exibir as detecções com caixas delimitadoras (bounding boxes).
Monitorar o desempenho do processamento.
Permitir o gerenciamento remoto da Orange Pi através de SSH.
2. Arquitetura do sistema

O projeto utiliza dois dispositivos com funções distintas.

2.1 Desktop — captura de vídeo e gerenciamento remoto

Responsabilidades:

Capturar imagens da webcam.
Executar o servidor Python Flask.
Codificar e disponibilizar os frames em formato MJPEG.
Disponibilizar o streaming por meio de uma porta TCP configurável.
Permitir o gerenciamento remoto da Orange Pi utilizando SSH.
Administrar a execução dos scripts e testes de processamento.

Servidor de câmera:

text
http://<HOST_DESKTOP>:<PORTA>/video


Inicialização:

bash
python3 camera_server.py

2.2 Orange Pi Zero 3 — processamento de inteligência artificial

Responsabilidades:

Receber o vídeo disponibilizado pelo desktop.
Capturar e decodificar os frames utilizando OpenCV.
Executar modelos de inteligência artificial.
Realizar a detecção e classificação dos objetos.
Calcular os níveis de confiança.
Gerar caixas delimitadoras sobre os objetos identificados.
Monitorar o desempenho da inferência.

O processamento de inteligência artificial é realizado localmente na Orange Pi, utilizando sua CPU ARM64.

2.3 Gerenciamento remoto via SSH

A Orange Pi é administrada remotamente pelo desktop através de uma conexão SSH.

Exemplo de conexão:

bash
ssh <USUARIO>@<HOST_ORANGE_PI>


Ativação do ambiente Python:

bash
source ~/yolo-env/bin/activate


Execução dos testes:

bash
python camera_test.py


Dessa maneira, não é necessário conectar monitor, teclado ou mouse diretamente à Orange Pi durante os testes e operações do projeto.

3. Fluxo de funcionamento
text
              DESKTOP
                 |
                 v
             WEBCAM USB
                 |
                 v
          PYTHON + OPENCV
                 |
                 v
            FLASK SERVER
                 |
                 v
            MJPEG / HTTP
                 |
                 v
             REDE LOCAL
                 |
                 v
             ORANGE PI
                 |
                 v
               OPENCV
                 |
                 v
          PROCESSAMENTO IA
                 |
                 v
             YOLO / MODELO
                 |
                 v
          DETECÇÃO DE OBJETOS
                 |
                 v
          CLASSES E CONFIANÇA
                 |
                 v
           BOUNDING BOXES


Controle administrativo:

text
DESKTOP
   |
   | SSH
   |
   v
ORANGE PI ZERO 3


O desktop disponibiliza o vídeo e controla remotamente a Orange Pi. A Orange Pi recebe os frames e realiza o processamento de inteligência artificial.

4. Hardware e sistema operacional

Configuração identificada durante a preparação do ambiente:

Componente	Especificação
Placa	Orange Pi Zero 3
Arquitetura	ARM64 / aarch64
Sistema operacional	Debian GNU/Linux 12 Bookworm
Python	3.11.2
Memória RAM	4 GB
Swap	Aproximadamente 1,9 GB
Armazenamento	Aproximadamente 3,4 GB
Processamento	CPU ARM64
Acelerador de IA	Não utilizado nesta etapa

O processamento inicial será realizado exclusivamente pela CPU.

5. Tecnologias utilizadas
Tecnologia	Função
Python	Linguagem principal
OpenCV	Captura e processamento de imagens
Flask	Servidor HTTP de vídeo
MJPEG	Transmissão de imagens pela rede
PyTorch	Plataforma de processamento de inteligência artificial
torchvision	Transformações e operações com imagens
YOLO	Modelo previsto para detecção de objetos
SSH	Gerenciamento remoto da Orange Pi
Linux / Debian	Sistema operacional da unidade de processamento

Observação: PyTorch, torchvision e OpenCV já foram instalados e testados. A integração efetiva com YOLO ainda está pendente.

6. Ambiente Python da Orange Pi

Foi criado um ambiente virtual utilizando os pacotes disponíveis no sistema Debian.

Criação:

bash
python3 -m venv ~/yolo-env --system-site-packages


Ativação:

bash
source ~/yolo-env/bin/activate


O parâmetro --system-site-packages permite utilizar bibliotecas instaladas pelo gerenciador de pacotes APT dentro do ambiente virtual.

Bibliotecas instaladas e testadas
Biblioteca	Versão	Situação
Python	3.11.2	Testado
PyTorch	1.13.0a0	Testado
torchvision	0.14.1a0	Testado
OpenCV	4.6.0	Testado
Testes realizados

Verificação do PyTorch:

bash
python -c "import torch; print(torch.__version__)"


Verificação do torchvision:

bash
python -c "import torch, torchvision; print(torch.__version__); print(torchvision.__version__)"


Verificação do OpenCV:

bash
python -c "import cv2; print(cv2.__version__)"


Teste de processamento:

bash
python -c "import torch; print('Threads:', torch.get_num_threads()); print('Tensor:', torch.tensor([1,2,3]))"


As bibliotecas apresentaram funcionamento correto nos testes realizados.

7. Servidor de câmera no desktop

O arquivo camera_server.py executa o servidor Flask responsável por disponibilizar as imagens da webcam.

O vídeo é capturado utilizando OpenCV e transmitido através de HTTP no formato MJPEG.

Inicialização:

bash
python3 camera_server.py


Endereço genérico do streaming:

text
http://<HOST_DESKTOP>:<PORTA>/video

Características da transmissão
Protocolo: HTTP.
Formato: MJPEG.
Porta: TCP configurável.
Fonte: Webcam do desktop.
Framework: Flask.
Captura: OpenCV.

O servidor utiliza o cabeçalho:

text
Content-Type: multipart/x-mixed-replace; boundary=frame


Cada frame é codificado individualmente em JPEG e enviado continuamente ao cliente.

8. Comunicação entre os dispositivos

A comunicação entre desktop e Orange Pi foi testada com sucesso.

Teste de conectividade

Executado na Orange Pi:

bash
ping -c 4 <HOST_DESKTOP>


Resultado observado:

text
4 packets transmitted
4 received
0% packet loss

Teste HTTP
bash
curl -v --max-time 5 http://<HOST_DESKTOP>:<PORTA>/video


Resultado identificado:

text
HTTP/1.1 200 OK
Content-Type: multipart/x-mixed-replace; boundary=frame


A comunicação de rede e a resposta HTTP foram confirmadas.

9. Armazenamento da Orange Pi

Durante a instalação das bibliotecas, foi identificado que a partição raiz estava completamente ocupada.

Diagnóstico inicial:

text
Armazenamento total:       3,4 GB
Espaço utilizado:          3,4 GB
Espaço disponível:         0 bytes


Foi identificado que o cache do pip ocupava aproximadamente 597 MB.

Limpeza realizada
bash
python -m pip cache purge

bash
sudo apt clean


PyTorch e torchvision foram disponibilizados pelos pacotes Debian:

bash
sudo apt install python3-torch

bash
sudo apt install python3-torchvision

Estado após a limpeza
text
Armazenamento total:       3,4 GB
Espaço utilizado:          3,1 GB
Espaço disponível:         228 MB
Ocupação:                  94%

Recomendações
Verificar o espaço antes de instalar qualquer biblioteca.
Evitar instalações pesadas pelo pip.
Não remover PyTorch, torchvision ou OpenCV.
Evitar duplicação de ambientes virtuais.
Avaliar a utilização de cartão microSD de maior capacidade.
10. Estrutura sugerida do repositório GitHub
text
reconhecimento-objetos-orangepi/
│
├── README.md
│
├── desktop/
│   ├── camera_server.py
│   └── requirements.txt
│
├── orangepi/
│   ├── main.py
│   ├── camera_test.py
│   ├── detector.py
│   ├── config.py
│   └── requirements.txt
│
├── models/
│   └── README.md
│
├── docs/
│   ├── arquitetura.md
│   ├── instalacao.md
│   ├── comunicacao.md
│   ├── ambiente-python.md
│   └── testes.md
│
└── .gitignore


Essa estrutura representa a organização proposta para o repositório. Os arquivos ainda não implementados deverão ser criados conforme a evolução do projeto.

Descrição dos diretórios

desktop/

Contém os scripts responsáveis pela captura da webcam e disponibilização do streaming.

orangepi/

Contém os scripts responsáveis pela recepção dos frames, processamento de imagens e detecção de objetos.

models/

Diretório reservado aos modelos de inteligência artificial.

docs/

Contém a documentação técnica complementar.

11. Monitoramento de desempenho

Durante a implementação, serão monitorados os seguintes indicadores:

Indicador	Descrição
FPS_CAMERA	Frames fornecidos pela webcam
FPS_RECEIVED	Frames recebidos pela Orange Pi
FPS_DETECTION	Frames processados pelo modelo
INFERENCE_TIME	Tempo de inferência
CPU_USAGE	Utilização da CPU
MEMORY_USAGE	Consumo de memória
CPU_TEMPERATURE	Temperatura do processador
NETWORK_LATENCY	Latência da rede
STREAM_BITRATE	Taxa de transmissão

É importante diferenciar a taxa de captura da taxa de processamento da inteligência artificial.

Exemplo ilustrativo:

text
Webcam:              25 FPS
Recepção:            25 FPS
Processamento YOLO:   8 FPS


Nesse cenário, a câmera fornece 25 frames por segundo, mas a Orange Pi processa apenas 8 frames por segundo.

12. Situação atual do desenvolvimento
Funcionalidades concluídas
Identificação do hardware Orange Pi Zero 3.
Identificação do sistema operacional.
Configuração do ambiente virtual Python.
Instalação e teste do PyTorch.
Instalação e teste do torchvision.
Instalação e teste do OpenCV.
Testes básicos de operações com tensores.
Recuperação parcial do armazenamento.
Configuração do servidor Flask no desktop.
Captura da webcam do desktop.
Disponibilização do streaming MJPEG.
Testes de conectividade entre os dispositivos.
Teste de resposta HTTP 200 OK.
Configuração de acesso remoto via SSH.
Funcionalidades pendentes
Confirmar a recepção contínua dos frames na Orange Pi.
Medir o FPS recebido.
Verificar estabilidade da conexão de vídeo.
Selecionar modelo YOLO compatível com ARM64.
Avaliar ONNX Runtime como alternativa de inferência.
Implementar o detector de objetos.
Implementar as bounding boxes.
Exibir os resultados das detecções.
Medir o desempenho da CPU.
Otimizar resolução e frequência de processamento.
Avaliar transmissão do vídeo processado para o desktop.
13. Próxima etapa: testar a recepção do vídeo

O próximo passo consiste em confirmar que a Orange Pi consegue receber e decodificar continuamente os frames enviados pelo desktop.

Ativar o ambiente virtual:

bash
source ~/yolo-env/bin/activate


Criar o arquivo de teste:

bash
nano camera_test.py

Código de teste
python
import cv2
import time

url = "http://<HOST_DESKTOP>:<PORTA>/video"

cap = cv2.VideoCapture(url)

if not cap.isOpened():
    print("ERRO: Não foi possível conectar com a câmera.")
    exit(1)

print("Conectado ao servidor de câmera!")

count = 0
start = time.time()

while count < 100:
    ret, frame = cap.read()

    if not ret:
        print("Falha ao receber frame")
        continue

    count += 1

    if count % 10 == 0:
        print("Frames recebidos:", count)
        print("Resolução:", frame.shape)

elapsed = time.time() - start

print("Total:", count)
print("Tempo:", round(elapsed, 2), "segundos")
print("FPS:", round(count / elapsed, 2))

cap.release()


Executar:

bash
python camera_test.py


O teste não exige ambiente gráfico na Orange Pi e pode ser executado integralmente pelo SSH.

14. Considerações técnicas
O processamento inicial será realizado pela CPU ARM64.
Não instalar CUDA nesta configuração.
Não utilizar --break-system-packages.
Preservar as instalações funcionais de PyTorch, torchvision e OpenCV.
Verificar a compatibilidade do YOLO com a versão instalada do PyTorch.
Avaliar ONNX Runtime como alternativa para otimização.
Evitar acúmulo de frames na memória.
Implementar reconexão automática em caso de falha de comunicação.
Monitorar temperatura, CPU e memória.
Controlar a frequência de inferência.
Considerar a segurança dos serviços HTTP e SSH.
15. Objetivo final

Transformar a Orange Pi Zero 3 em uma unidade autônoma de processamento de visão computacional, capaz de identificar objetos em tempo real utilizando a webcam conectada ao desktop.

O desktop será responsável pela captura e disponibilização do vídeo, além do gerenciamento remoto da Orange Pi através de SSH.

A Orange Pi será responsável pela recepção das imagens, processamento com OpenCV e execução do modelo de inteligência artificial.

O objetivo é obter um sistema distribuído, de baixo custo, com processamento local de inteligência artificial e comunicação pela rede.

16. Resumo dos comandos operacionais
Desktop — iniciar servidor da webcam
bash
python3 camera_server.py


Streaming:

text
http://<HOST_DESKTOP>:<PORTA>/video

Desktop — acessar Orange Pi
bash
ssh <USUARIO>@<HOST_ORANGE_PI>

Orange Pi — ativar ambiente Python
bash
source ~/yolo-env/bin/activate

Orange Pi — executar teste da câmera
bash
python camera_test.py

Orange Pi — verificar armazenamento
bash
df -h

Orange Pi — verificar memória
bash
free -h

Orange Pi — verificar arquitetura
bash
uname -m

Status do projeto

Infraestrutura de captura de vídeo, comunicação de rede e ambiente de processamento preparados.

A integração do reconhecimento de objetos com YOLO constitui a próxima etapa do desenvolvimento.

O projeto demonstra a aplicação de computação distribuída e visão computacional embarcada, utilizando hardware de baixo custo para processamento local de inteligência artificial.
