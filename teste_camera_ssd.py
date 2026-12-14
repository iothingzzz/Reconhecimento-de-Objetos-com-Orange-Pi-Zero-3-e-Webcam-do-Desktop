import requests
import cv2
import torch
import time

from torchvision.models.detection import (
    ssdlite320_mobilenet_v3_large,
    SSDLite320_MobileNet_V3_Large_Weights
)

torch.set_num_threads(4)

# Video original da camera
URL = "http://10.40.108.49:8080/video"

# Envio dos frames anotados ao Flask
DESKTOP = "http://10.40.108.49:8080/upload"

print("Carregando modelo...")

weights = SSDLite320_MobileNet_V3_Large_Weights.DEFAULT
model = ssdlite320_mobilenet_v3_large(weights=weights)
model.eval()

categories = weights.meta["categories"]
preprocess = weights.transforms()

print("Modelo carregado!")
print("Conectando a camera pela rede...")

camera = cv2.VideoCapture(URL)

if not camera.isOpened():
    raise RuntimeError("Nao foi possivel conectar ao video remoto")

print("Camera remota conectada!")

frame_count = 0

while True:

    ret, frame = camera.read()

    if not ret:
        print("Falha ao receber imagem")
        time.sleep(0.5)
        continue

    frame_count += 1

    # Processar um quadro a cada 5 recebidos
    if frame_count % 5 != 0:
        continue

    frame = cv2.resize(frame, (320, 240))
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    image = torch.from_numpy(rgb).permute(2, 0, 1)

    start = time.time()

    with torch.no_grad():
        result = model([preprocess(image)])[0]

    scores = result["scores"].cpu().numpy()
    labels = result["labels"].cpu().numpy()
    boxes = result["boxes"].cpu().numpy()

    detections = []

    # Desenhar bounding boxes
    for box, label, score in zip(boxes, labels, scores):

        if score >= 0.50:

            x1, y1, x2, y2 = map(int, box)

            name = categories[label]

            detections.append(
                f"{name}: {score:.2f}"
            )

            color = (0, 255, 0)

            # Retangulo
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            text = f"{name} {score:.2f}"

            (tw, th), baseline = cv2.getTextSize(
                text,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                1
            )

            # Fundo do texto
            cv2.rectangle(
                frame,
                (x1, max(0, y1 - th - 8)),
                (x1 + tw + 4, y1),
                color,
                -1
            )

            # Nome e confianca
            cv2.putText(
                frame,
                text,
                (x1 + 2, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 0),
                1,
                cv2.LINE_AA
            )

    elapsed = time.time() - start

    print("\nObjetos reconhecidos:", detections)
    print("Tempo de inferencia:", round(elapsed, 3), "segundos")

    # Codificar imagem anotada em JPEG
    ret, buffer = cv2.imencode(
        ".jpg",
        frame,
        [cv2.IMWRITE_JPEG_QUALITY, 75]
    )

    # Enviar imagem ao Flask no desktop
    if ret:
        try:
            response = requests.post(
                DESKTOP,
                data=buffer.tobytes(),
                headers={"Content-Type": "image/jpeg"},
                timeout=5
            )

            if response.status_code != 200:
                print("Erro Flask:", response.status_code)

        except requests.RequestException as e:
            print("Erro de comunicacao:", e)

camera.release()
