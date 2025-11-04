import pyautogui
import time
import keyboard
import mouse
import math



def action_moveForward_1sec():
    # vi ser om vi kan få den til at gå frem i 1 sek og så stoppe ved at trykke på Q
        keyboard.press('w')
        time.sleep(1)
        keyboard.release('w')
        print("runs action move forwards for 1 sec")
    


def mainloop(action_moveForward_1sec):
    while True:
        if keyboard.is_pressed('q'):
            action_moveForward_1sec()

mainloop(action_moveForward_1sec)
