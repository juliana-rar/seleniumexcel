from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# Ruta del perfil
chrome_profile_path = r"C:\Users\julia\AppData\Local\Google\Chrome\User Data"
profile_directory = "Profile 2"

# Configuración de opciones
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument(f"user-data-dir={chrome_profile_path}")
chrome_options.add_argument(f"profile-directory={profile_directory}")
chrome_options.add_argument("app=https://web.whatsapp.com")  # FORZAR apertura directa
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--disable-popup-blocking")
chrome_options.add_argument("--disable-infobars")
chrome_options.add_experimental_option("detach", True)

# Iniciar el navegador
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

print("🟢 WhatsApp Web abierto con perfil 2.")

# Esperar a que WhatsApp cargue (barra de búsqueda editable)
try:
    wait = WebDriverWait(driver, 60)
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[contenteditable='true']")))
    print("✅ WhatsApp Web cargado correctamente.")
except Exception as e:
    print(f"⚠️ WhatsApp no se cargó correctamente: {e}")

# Mantener ventana abierta
time.sleep(60)
driver.quit()
print("🧹 Navegador cerrado.")
input("Presiona ENTER para salir...")
