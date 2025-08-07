import socket
import json

def sensor_receiver(socketio, sensor_data):
    HOST = '192.168.x.x'
    PORT = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        print(f"[Sensor] Listening on {HOST}:{PORT}")
        conn, addr = s.accept()
        print(f"[Sensor] Connected by {addr}")

        with conn:
            while True:
                try:
                    raw = conn.recv(1024)
                    if not raw:
                        break
                    data = json.loads(raw.decode())
                    sensor_data.update(data)
                    socketio.emit('sensor_update', sensor_data)
                except Exception as e:
                    print(f"[Sensor] Error: {e}")
                    break
