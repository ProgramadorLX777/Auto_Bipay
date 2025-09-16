# click_by_coords.py
import time
import pyautogui

# Seguridad: mueve el ratón a la esquina superior izquierda para abortar
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3  # pausa breve entre acciones

def click_at(x, y, clicks=1, button='left', interval=0.0, duration=0.2):
    """
    Mueve el mouse a (x,y) y hace clic.
      - x,y: coordenadas absolutas en pantalla
      - clicks: 1, 2, ...
      - button: 'left', 'right', 'middle'
      - interval: tiempo entre clicks si clicks>1
      - duration: tiempo que tarda el movimiento (suaviza el movimiento)
    """
    print(f"Moviendo a ({x}, {y}) y haciendo {clicks}x {button}")
    pyautogui.moveTo(x, y, duration=duration)
    pyautogui.click(x, y, clicks=clicks, interval=interval, button=button)

def get_mouse_position_prompt(seconds=5):
    """
    Te da segundos para posicionar el cursor donde quieres y devuelve las coordenadas.
    Útil para capturar coordenadas manualmente.
    """
    print(f"Tienes {seconds} segundos para poner el cursor sobre el botón...")
    for i in range(seconds, 0, -1):
        print(i, end=' ', flush=True)
        time.sleep(1)
    print("\nCapturando posición actual del cursor...")
    pos = pyautogui.position()
    print("Posición capturada:", pos)
    return pos

if __name__ == "__main__":
    # Ejemplo 1: Capturar coordenadas manualmente y click simple
    x, y = get_mouse_position_prompt(4)  # pon el cursor sobre el botón durante la cuenta atrás
    click_at(x, y)

    time.sleep(1)

    # Ejemplo 2: click doble con movimiento más lento
    # click_at(600, 450, clicks=2, interval=0.15, duration=0.5)

    # Ejemplo 3: click derecho
    # click_at(600, 450, clicks=1, button='right')

    # Ejemplo 4: si prefieres NO mover (click inmediato en coordenadas)
    # pyautogui.click(300, 200)
    
width, height = pyautogui.size()
print("Resolución:", width, "x", height)
   