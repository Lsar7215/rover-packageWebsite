import pygame
import time
import csv

def controller_reader(socketio, controller_state):
    pygame.init()
    pygame.joystick.init()
    joystick = pygame.joystick.Joystick(0)
    joystick.init()

    with open('controller_log.csv', 'a', newline='') as log_file:
        writer = csv.writer(log_file)
        writer.writerow(['Button', 'Timestamp'])

        while True:
            pygame.event.pump()
            for i in range(joystick.get_numbuttons()):
                if joystick.get_button(i):
                    controller_state[f'button_{i}'] = True
                    socketio.emit('controller_update', controller_state)
                    writer.writerow([i, time.time()])
                    log_file.flush()
            time.sleep(0.1)
