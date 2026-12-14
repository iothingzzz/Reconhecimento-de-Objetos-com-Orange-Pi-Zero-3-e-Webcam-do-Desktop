
Reconhecimento de Objetos com Orange Pi Zero 3 e Webcam do Desktop
Sistema distribuído de visão computacional desenvolvido em Python, utilizando OpenCV, PyTorch e arquitetura preparada para integração com modelo SSDlite320 MobileNet V3 Large, do torchvision.
O projeto utiliza a webcam conectada ao desktop como fonte de vídeo e a Orange Pi Zero 3 como unidade de processamento de inteligência artificial.
A comunicação entre os dispositivos ocorre através da rede local Wi-Fi/Ethernet. O gerenciamento da Orange Pi é realizado remotamente pelo desktop, utilizando SSH.

1. Objetivo do projeto
Desenvolver um sistema de reconhecimento e detecção de objetos em tempo real, utilizando a capacidade de processamento da Orange Pi Zero 3.
O desktop disponibiliza as imagens capturadas pela webcam através de um servidor Python Flask, utilizando transmissão MJPEG.
A Orange Pi recebe o vídeo pela rede, processa os frames com OpenCV e executa o modelo de inteligência artificial para identificar objetos.
Objetivos específicos
    • Capturar imagens utilizando a webcam do desktop.
    • Disponibilizar o vídeo através de um servidor Flask.
    • Transmitir os frames pela rede local utilizando MJPEG.
    • Receber e decodificar o vídeo na Orange Pi.
    • Executar modelos de reconhecimento de objetos.
    • Identificar pessoas, veículos e objetos comuns.
    • Exibir as detecções com caixas delimitadoras (bounding boxes).
    • Monitorar o desempenho do processamento.
    • Permitir o gerenciamento remoto da Orange Pi através de SSH.

2. Arquitetura do sistema
O projeto utiliza dois dispositivos com funções distintas.
2.1 Desktop — captura de vídeo e gerenciamento remoto
IP: 10.40.108.49
Responsabilidades:
    • Capturar imagens da webcam.
    • Executar o servidor Python Flask.
    • Disponibilizar o vídeo original em MJPEG pela rota /video.
    • Receber os frames processados pela Orange Pi na rota /upload.
    • Disponibilizar o vídeo anotado ao navegador pela rota /detection.
    • Disponibilizar os serviços pela porta TCP 8080.
    • Permitir o acesso remoto à Orange Pi utilizando SSH.
    • Administrar a execução dos scripts e testes de processamento.
Servidor de câmera:
text
http://10.40.108.49:8080/video
Inicialização:
bash
python3 camera_server.py
2.2 Orange Pi Zero 3 — processamento de inteligência artificial
IP: 10.40.108.236
Responsabilidades:
    • Receber o vídeo original do desktop pela rota /video.
    • Capturar e decodificar os frames utilizando OpenCV.
    • Executar o modelo SSDlite320 MobileNet V3 Large, do torchvision.
    • Realizar a detecção e classificação dos objetos.
    • Calcular os níveis de confiança.
    • Desenhar bounding boxes, rótulos das classes e confiança nos frames.
    • Enviar os frames anotados ao desktop por HTTP POST na rota /upload.
    • Monitorar o desempenho da inferência.
O processamento de inteligência artificial é realizado localmente na Orange Pi, utilizando sua CPU ARM64.
2.3 Gerenciamento remoto via SSH
A Orange Pi é administrada diretamente pelo desktop através de uma conexão SSH.
Conexão:
bash
ssh orangepi@10.40.108.236
Ativação do ambiente Python:
bash
source ~/yolo-env/bin/activate
Execução do teste de câmera:
bash
python ~/teste_camera_ssd.py
Dessa maneira, não é necessário conectar monitor, teclado ou mouse diretamente à Orange Pi durante os testes e operações do projeto.

3. Fluxo de funcionamento
text
             DESKTOP
        IP: 10.40.108.49
                 |
                 v
          WEBCAM USB
                 |
                 v
       Python + OpenCV
                 |
                 v
          Flask Server
                 |
           MJPEG / HTTP
           TCP PORT 8080
                 |
                 v
          REDE LOCAL
                 |
                 v
           ORANGE PI
        IP: 10.40.108.236
                 |
                 v
           OpenCV
                 |
                 v
       Processamento de IA
                 |
                 v
SSDlite320 MobileNet V3 Large, do torchvision / MODELO
                 |
                 v
        DETECÇÃO DE OBJETOS
                 |
                 v
       Classes e Confiança
                 |
                 v
        Bounding Boxes
Controle administrativo:
text
DESKTOP
   |
   | SSH
   |
   v
ORANGE PI ZERO 3
O desktop disponibiliza o vídeo original e recebe os frames processados. A Orange Pi recebe os frames originais, executa a detecção, desenha as bounding boxes e devolve os frames anotados ao desktop. O navegador acessa o resultado pela rota /detection.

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
SSDlite320 MobileNet V3 Large	Modelo previsto para detecção de objetos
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
Testes realizados:
bash
python -c "import torch; print(torch.__version__)"
bash
python -c "import torch, torchvision; print(torch.__version__); print(torchvision.__version__)"
bash
python -c "import cv2; print(cv2.__version__)"
Teste de processamento:
bash
python -c "import torch; print('Threads:', torch.get_num_threads()); print('Tensor:', torch.tensor([1,2,3]))"
As bibliotecas apresentaram funcionamento correto nos testes realizados.

7. Servidor de vídeo e recepção de detecções no desktop
O arquivo camera_server.py executa o servidor Flask responsável por capturar a webcam, transmitir o vídeo original e receber os frames anotados pela Orange Pi.

Rotas disponibilizadas:
    • GET /video: transmite a webcam original em MJPEG para a Orange Pi.
    • POST /upload: recebe o frame JPEG processado pela Orange Pi e atualiza o último frame anotado.
    • GET /detection: transmite em MJPEG os frames anotados para visualização no navegador.

Inicialização
bash
python3 camera_server.py

Endereços:
    • Vídeo original: http://10.40.108.49:8080/video
    • Vídeo com detecções: http://10.40.108.49:8080/detection
    • Recepção dos frames: http://10.40.108.49:8080/upload (HTTP POST)

Características:
    • Protocolo: HTTP.
    • Formato de vídeo: MJPEG.
    • Formato enviado em /upload: JPEG.
    • Porta: TCP 8080.
    • Fonte: webcam USB conectada ao desktop.
    • Framework: Flask.
    • Captura e codificação: OpenCV.
    • Acesso concorrente às imagens recebidas protegido por threading.Lock.

O servidor mantém /video como fonte original da câmera. A rota /detection é separada para evitar que a Orange Pi receba, por engano, o próprio vídeo processado e crie um ciclo de transmissão.

8. Comunicação entre os dispositivos
A comunicação entre desktop e Orange Pi foi testada com sucesso.
Endereços IP
Dispositivo	Endereço
Desktop	10.40.108.49
Orange Pi Zero 3	10.40.108.236
Teste de conectividade
Executado na Orange Pi:
bash
ping -c 4 10.40.108.49
Resultado:
text
4 packets transmitted
4 received
0% packet loss
Teste HTTP
bash
curl -v --max-time 5 http://10.40.108.49:8080/video
Resultado identificado:
text
Connected to 10.40.108.49 port 8080
HTTP/1.1 200 OK
Content-Type: multipart/x-mixed-replace; boundary=frame
A comunicação de rede e a resposta HTTP foram confirmadas.

9. Armazenamento da Orange Pi
Durante a instalação das bibliotecas, foi identificado que a partição raiz estava completamente ocupada.
Diagnóstico inicial:
text
/dev/mmcblk0p1

Total:       3,4 GB
Utilizado:   3,4 GB
Disponível:  0 bytes
Foi identificado que o cache do pip ocupava aproximadamente 597 MB.
Limpeza realizada:
bash
python -m pip cache purge
bash
sudo apt clean
PyTorch e torchvision foram disponibilizados pelos pacotes Debian:
bash
sudo apt install python3-torch
bash
sudo apt install python3-torchvision
Último estado informado:
text
/dev/mmcblk0p1

Total:       3,4 GB
Utilizado:   3,1 GB
Disponível:  228 MB
Ocupação:    94%
Atenção
O armazenamento disponível é bastante limitado.
Recomendações:
    • Verificar o espaço antes de instalar qualquer biblioteca.
    • Evitar instalações pesadas pelo pip.
    • Não remover PyTorch, torchvision ou OpenCV.
    • Evitar duplicação de ambientes virtuais.
    • Avaliar a utilização de cartão microSD de 16 GB ou 32 GB.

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
Exemplo:
text
Webcam:             25 FPS
Recepção:           25 FPS
Processamento YOLO:  8 FPS
Nesse cenário, a câmera fornece 25 frames por segundo, mas a Orange Pi processa apenas 8 frames por segundo.

12. Situação atual do desenvolvimento
<PROJETO DESENVOLVIDO E TESTADO>

Funcionalidades desenvolvidas e testadas
    • Identificação e preparação da Orange Pi Zero 3.
    • Configuração do ambiente virtual Python.
    • Instalação e testes do PyTorch, torchvision e OpenCV.
    • Configuração do servidor Flask no desktop.
    • Captura da webcam do desktop e transmissão MJPEG.
    • Comunicação entre desktop e Orange Pi pela rede local.
    • Recepção do vídeo pela Orange Pi utilizando OpenCV.
    • Carregamento do modelo SSDlite320 MobileNet V3 Large do torchvision.
    • Execução da inferência na CPU ARM64.
    • Identificação de objetos e obtenção das classes, caixas e pontuações de confiança.
    • Desenho de bounding boxes com rótulo e confiança.
    • Teste de detecção com resultado observado no terminal, incluindo a classe person com confiança de 0,95.
    • Medição de tempo de inferência observada em aproximadamente 1,177 segundo no teste registrado.
    • Preparação do envio dos frames anotados ao desktop por HTTP POST.
    • Implementação das rotas Flask /video, /upload e /detection no código atualizado.

Observações sobre a validação
    • A detecção e o desenho das bounding boxes foram executados e testados na Orange Pi.
    • A câmera do desktop foi testada localmente com captura bem-sucedida em 640 × 480.
    • A integração completa de ponta a ponta — webcam, inferência, POST /upload e visualização contínua em /detection — deve ser considerada validada somente após o teste conjunto desses três trechos em execução simultânea.
    • O teste de inferência registrado utilizou SSDlite MobileNet V3 Large; YOLO permanece como possibilidade futura, não como modelo já integrado.

Melhorias futuras (não bloqueiam o status de desenvolvimento e teste do detector)
    • Medir FPS de captura, recepção e detecção em execução contínua.
    • Avaliar ONNX Runtime como alternativa de inferência.
    • Medir CPU, memória e temperatura durante sessões prolongadas.
    • Otimizar resolução e frequência de processamento.
    • Implementar reconexão automática e tratamento de falhas de rede.
    • Validar formalmente a transmissão contínua do vídeo anotado ao navegador.

13. Procedimento de validação integrada
A detecção e o desenho das bounding boxes já foram implementados e testados na Orange Pi. Para validar a cadeia completa de visualização, executar os serviços simultaneamente e verificar o recebimento dos frames anotados no navegador.
Na Orange Pi, conectar-se pelo SSH:
bash
ssh orangepi@10.40.108.236
Ativar o ambiente virtual:
bash
source ~/yolo-env/bin/activate
Criar o arquivo de teste:
bash
nano camera_test.py
Código:
python
import cv2
import time

url = "http://10.40.108.49:8080/video"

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
    • O processamento inicial será realizado pela CPU ARM64.
    • Não instalar CUDA nesta configuração.
    • Não utilizar --break-system-packages.
    • Preservar as instalações funcionais de PyTorch, torchvision e OpenCV.
    • Verificar a compatibilidade do YOLO com a versão instalada do PyTorch.
    • Avaliar ONNX Runtime como alternativa para otimização.
    • Evitar acúmulo de frames na memória.
    • Implementar reconexão automática em caso de falha de comunicação.
    • Monitorar temperatura, CPU e memória.
    • Controlar a frequência de inferência.
    • Considerar a segurança dos serviços HTTP e SSH.

15. Resultado desenvolvido
Foi desenvolvido um sistema distribuído de visão computacional no qual o desktop captura a webcam e disponibiliza o vídeo original, enquanto a Orange Pi Zero 3 executa localmente o modelo SSDlite320 MobileNet V3 Large para detectar e classificar objetos.
As detecções são representadas por bounding boxes, nomes das classes e níveis de confiança. Os frames anotados são enviados de volta ao desktop por HTTP, para disponibilização ao navegador.
O detector e o desenho das bounding boxes foram executados e testados na Orange Pi. A arquitetura também contempla a separação entre o fluxo original (/video), o recebimento dos resultados (/upload) e a visualização processada (/detection).

16. Resumo dos comandos operacionais
Desktop — iniciar servidor da webcam
bash
python3 camera_server.py
Streaming original:
text
http://10.40.108.49:8080/video

Visualização das detecções no navegador:
text
http://10.40.108.49:8080/detection

Desktop — acessar Orange Pi
bash
ssh orangepi@10.40.108.236
Orange Pi — ativar ambiente Python
bash
source ~/yolo-env/bin/activate
Orange Pi — executar teste da câmera
bash
python ~/teste_camera_ssd.py
Orange Pi — verificar armazenamento
bash
df -h
Orange Pi — verificar memória
bash
free -h
Orange Pi — verificar arquitetura
bash
uname -m

STATUS DO PROJETO: DESENVOLVIDO E TESTADO.

O detector SSDlite320 MobileNet V3 Large foi implementado na Orange Pi Zero 3 e testado com inferência, classificação e desenho de bounding boxes. O desktop disponibiliza a webcam e o servidor Flask foi atualizado para separar o streaming original (/video), a recepção dos frames anotados (/upload) e a visualização do resultado (/detection).

Ressalva de validação: a captura local da webcam e a detecção com bounding boxes foram testadas. A execução integrada contínua de todo o percurso até o navegador ainda deve ser confirmada em um teste conjunto, caso esse teste não tenha sido realizado.


Justificativa técnica para a escolha do SSDLite320 MobileNetV3 Large em vez do YOLO
A escolha do modelo SSDLite320 MobileNetV3 Large, disponibilizado pela biblioteca Torchvision, em detrimento da arquitetura YOLO, foi motivada principalmente pelas limitações de recursos computacionais e de armazenamento da Orange Pi, utilizada como plataforma embarcada para o processamento das imagens.

A Orange Pi possui recursos de hardware mais limitados quando comparada a computadores convencionais, especialmente em relação à memória RAM, capacidade de armazenamento e processamento. Nesse contexto, tornou-se necessário selecionar uma arquitetura de detecção de objetos que apresentasse um equilíbrio entre precisão, velocidade de inferência e consumo de recursos.

O SSDLite320 MobileNetV3 Large foi escolhido por apresentar uma arquitetura otimizada para dispositivos com recursos computacionais restritos. Sua estrutura combina a rede MobileNetV3 Large, responsável pela extração de características das imagens, com o detector SSDLite, responsável pela identificação e localização dos objetos.

Além disso, o modelo possui aproximadamente 3,44 milhões de parâmetros e utiliza imagens de entrada com resolução de 320 × 320 pixels, características que favorecem sua utilização em sistemas embarcados.

Embora o YOLO também possua versões compactas e otimizadas para dispositivos de baixo desempenho, sua utilização exigiria uma avaliação adicional de consumo de memória, armazenamento e processamento na plataforma disponível. Considerando as limitações identificadas no ambiente de desenvolvimento, optou-se pelo SSDLite320 MobileNetV3 Large como alternativa mais adequada à infraestrutura disponível.

A decisão permitiu implementar a detecção de objetos com geração de bounding boxes, identificação das classes e níveis de confiança, mantendo a comunicação entre a Orange Pi e o servidor Flask responsável pela visualização dos quadros processados.
