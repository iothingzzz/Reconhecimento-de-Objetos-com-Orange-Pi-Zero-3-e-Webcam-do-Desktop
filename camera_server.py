from flask import Flask, Response, request
import cv2
import threading
import time

app = Flask(__name__)

camera = cv2.VideoCapture(0)

latest_frame = None
frame_lock = threading.Lock()


# Transmite a câmera original para a Orange Pi
def generate_camera():
    while True:
        ret, frame = camera.read()

        if not ret:
            time.sleep(0.05)
            continue

        ret, buffer = cv2.imencode('.jpg', frame)

        if ret:
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' +
                buffer.tobytes() + b'\r\n'
            )


@app.route('/video')
def video():
    return Response(
        generate_camera(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


# Recebe os frames com bounding boxes da Orange Pi
@app.route('/upload', methods=['POST'])
def upload():
    global latest_frame

    data = request.get_data()

    if data:
        with frame_lock:
            latest_frame = data

    return "OK", 200


# Transmite o vídeo processado para o navegador
def generate_detection():
    while True:
        with frame_lock:
            frame = latest_frame

        if frame is not None:
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' +
                frame + b'\r\n'
            )

        time.sleep(0.03)


@app.route('/detection')
def detection():
    return Response(
        generate_detection(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=8080,
        threaded=True
    )

