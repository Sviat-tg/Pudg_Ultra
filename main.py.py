import pyautogui
import threading
import ctypes
import sys
import time
import webbrowser
import os
from pynput import keyboard

# Налаштування блокування
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0
running = True

def actions_after_delay():
    # 1. Відкриваємо відео в браузері
    video_url = "https://youtu.be/jZrhzcvsyeQ?si=LQhAR7EbUkNpu1cG"
    webbrowser.open(video_url)
    
    # Даємо браузеру 3 секунди відкритися, потім тиснемо 'f' для повного екрана
    time.sleep(3)
    pyautogui.press('f')
    
    # 2. Чекаємо 15 секунд і вимикаємо ПК
    time.sleep(15)
    if running: # Якщо ти не встиг натиснути "1"
        os.system("shutdown /s /t 1")

def lock_mouse():
    while running:
        pyautogui.moveTo(0, 0)
        time.sleep(0.001)

def on_press(key):
    global running
    try:
        # Блокуємо пробіл (якщо натиснуто Space — нічого не робимо)
        if key == keyboard.Key.space:
            return False 
        
        # Твоя секретна кнопка розблокування — "1"
        if hasattr(key, 'char') and key.char == '1':
            running = False
            # Скасовуємо вимкнення ПК, якщо встигли
            os.system("shutdown /a") 
            return False
    except:
        pass

if __name__ == "__main__":
    # Запускаємо відео та таймер вимкнення в фоні
    threading.Thread(target=actions_after_delay, daemon=True).start()
    
    # Запускаємо блокування миші
    threading.Thread(target=lock_mouse, daemon=True).start()

    # Слухаємо клавіатуру (блокуємо пробіл і чекаємо "1")
    with keyboard.Listener(on_press=on_press, suppress=True) as listener:
        listener.join()
    
    sys.exit()
