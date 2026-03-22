# activar el servidor de Appium en un terminal pon esto: appium
# y para ejecutar pon en otro terminal esto: python listar_apps.py

from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
import time

# Configuración de capacidades
options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android Emulator"
options.automation_name = "UiAutomator2"

# Evita que Appium reinicie apps
options.no_reset = True

# Conectar con Appium (sin abrir app específica para ver el launcher)
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

# Esperar a que cargue
time.sleep(3)

print("Dispositivo conectado correctamente")

try:
    # Presionar tecla Home para ir a la pantalla principal
    driver.press_keycode(3)  # KEYCODE_HOME
    
    print("Se presionó la tecla Home")
    time.sleep(2)
    
    # Buscar el botón de apps (normalmente está en la parte inferior)
    # Intentar clickear en la zona de apps
    driver.tap([(540, 1000)])  # Zona inferior donde suelen estar los iconos
    
    print("Se intentó clickear en el área de aplicaciones")
    time.sleep(2)
    
    # Obtener todos los elementos de texto (nombres de apps)
    elementos = driver.find_elements(By.CLASS_NAME, "android.widget.TextView")
    
    print("\n" + "="*50)
    print("APLICACIONES ENCONTRADAS:")
    print("="*50 + "\n")
    
    apps_encontradas = []
    for i, e in enumerate(elementos):
        if e.text and e.text.strip() != "":
            apps_encontradas.append(e.text)
    
    # Eliminar duplicados y ordenar
    apps_encontradas = sorted(list(set(apps_encontradas)))
    
    for app in apps_encontradas:
        print(f"✓ {app}")
    
    print("\n" + "="*50)
    print(f"Total de aplicaciones encontradas: {len(apps_encontradas)}")
    print("="*50)
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

# Mantener abierto por 5 segundos más
time.sleep(5)

# Cerrar sesión
driver.quit()