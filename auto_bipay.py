import pyautogui, time

pyautogui.PAUSE = 0.8  # pausa entre acciones
time.sleep(2)  # tiempo para que abras la página

# 1. Click en campo de mail (imagen del input recortada)
campo_id = pyautogui.locateCenterOnScreen("images/id_primer_campo.jpg", confidence=0.8)
if campo_id:
    pyautogui.click(campo_id)
    pyautogui.write("242469691")

campo_id = pyautogui.locateCenterOnScreen("images/id_segundo_campo.jpg", confidence=0.8)
if campo_id:
    pyautogui.click(campo_id)
    pyautogui.write("242469691")

# 3. Click en botón "Consultar"
consultar = pyautogui.locateCenterOnScreen("images/nombre_ciudad_tercer_campo.jpg", confidence=0.8)
if consultar:
    pyautogui.click(consultar)
    
# 4. Presionar TAB para ir al siguiente campo
    pyautogui.press("tab")
    
campo_correo = pyautogui.locateCenterOnScreen("images/correo_cuarto_campo.jpg", confidence=0.8)
if campo_correo:
    pyautogui.click(campo_correo)
    pyautogui.write("micorreo")
    pyautogui.keyDown('ctrl')
    pyautogui.keyDown('alt')
    pyautogui.press('q')
    pyautogui.keyUp('alt')
    pyautogui.keyUp('ctrl')
    pyautogui.write("gmail.com")
    
campo_monto = pyautogui.locateCenterOnScreen("images/monto_quinto_campo.jpg", confidence=0.8)
if campo_monto:
    pyautogui.click(campo_monto)
    pyautogui.write("1000")
    
# 5. Click en botón "Consultar"
debito = pyautogui.locateCenterOnScreen("images/debito_sexto_campo.jpg", confidence=0.8)
if debito:
    pyautogui.click(debito)
    pyautogui.press("tab")
    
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
    time.sleep(1)
    pyautogui.press("tab")
    pyautogui.press("tab")
    pyautogui.press("tab")
    
click_at(620, 845)

boton_recargar = pyautogui.locateCenterOnScreen("images/boton_recargar_octavo_campo.jpg", confidence=0.8)
if boton_recargar:
    pyautogui.click(boton_recargar)
    pyautogui.PAUSE = 13
    time.sleep(13)
    
boton_recargar_confirmacion = pyautogui.locateCenterOnScreen("images/boton_recargar_confirmacion.jpg", confidence=0.8)
if boton_recargar_confirmacion:
    pyautogui.click(boton_recargar_confirmacion)
    
print("Automatización completada")
