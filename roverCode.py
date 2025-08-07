# Rover Side Sender (run on Arduino PC)
import socket
import json
import time

HOST = '192.168.x.x'
PORT = 65432

def get_data():
    return 

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    while True:
        data = {
            'data': get_data(),
        }
        s.sendall(json.dumps(data).encode())
        time.sleep(0.5)

