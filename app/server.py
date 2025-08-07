from flask import Flask, render_template
from flask_socketio import SocketIO
from threading import Thread
from app.controller_reader import controller_reader
from app.sensor_receiver import sensor_receiver

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins='*')

controller_state = {}
sensor_data = {}

@app.route('/')
def index():
    return render_template('dashboard.html')

def background_controller():
    controller_reader(socketio, controller_state)

def background_sensor():
    sensor_receiver(socketio, sensor_data)

if __name__ == '__main__':
    Thread(target=background_controller).start()
    Thread(target=background_sensor).start()
    socketio.run(app, host='192.168.x.x', port=5000)
