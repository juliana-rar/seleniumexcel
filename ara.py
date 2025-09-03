from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

try:
    # Configuración del perfil de Chrome
    chrome_driver_path = r"C:\Users\julia\Desktop\drivers\chromedriver.exe"
    chrome_profile_path = r"C:\Users\julia\AppData\Local\Google\Chrome\User Data"
    profile_directory = "Profile 2"

    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument(f"user-data-dir={chrome_profile_path}")
    chrome_options.add_argument(f"profile-directory={profile_directory}")
    chrome_options.add_argument("app=https://web.whatsapp.com")  # Abrir directamente como app
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_experimental_option("detach", True)  # Dejar la ventana abierta

    service = Service(chrome_driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    wait = WebDriverWait(driver, 60)

    print("🟢 WhatsApp Web abierto con perfil 2. Esperando carga...")

    # Esperar hasta que aparezca la barra de búsqueda de contactos con selector actualizado
    wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "div[contenteditable='true'][title='Buscar o empezar un chat nuevo']")))
    print("✅ WhatsApp Web cargado correctamente.")

    # Leer archivo Excel
    data = pd.read_excel("C:/Users/julia/Desktop/medicinalalternativa/OneDrive/script.xlsx")
    data.columns = data.columns.str.strip().str.lower()

    enviados = set()

    for _, row in data.iterrows():
        celular = str(row.get("celular", "")).strip()
        nombre = str(row.get("nombre", "")).strip()
        monto = str(row.get("monto", "")).strip()

        if not celular or not nombre or not monto:
            print(f"❌ Datos incompletos para {row.to_dict()}, omitiendo...")
            continue

        if not celular.startswith("+"):
            celular = f"+{celular}"

        if celular in enviados:
            print(f"⚠️ Mensaje ya enviado a {celular}, omitiendo...")
            continue

        mensaje = f"""Buenos días Sr(a) {nombre},

Le saluda X, asesor de créditos por encargo del Banco de la Nación. 
Usted tiene un crédito aprobado de *S/{monto}*. 

Si estuviera interesad@, lo único que necesita son:
• 3 Últimas boletas de pago
• DNI
• Tarjeta Multired

*Todo trámite se hace directamente en el Banco de la Nación de su localidad.*

Muchas gracias."""

        try:
            # Buscar contacto con selector actualizado
            search_box = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div[contenteditable='true'][title='Buscar o empezar un chat nuevo']")))
            search_box.clear()
            search_box.send_keys(celular)
            time.sleep(2)  # Esperar a que aparezcan resultados
            search_box.send_keys(Keys.ENTER)
            time.sleep(3)

            # Enviar mensaje con selector alternativo por si data-tab cambia
            try:
                input_box = wait.until(EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']")))
            except:
                input_box = wait.until(EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div[contenteditable='true'][spellcheck='true']")))

            input_box.send_keys(mensaje)
            input_box.send_keys(Keys.ENTER)

            print(f"✅ Mensaje enviado a {celular}")
            enviados.add(celular)
            time.sleep(5)

        except Exception as e:
            print(f"⚠️ Error al enviar mensaje a {celular}: {e}")

except Exception as e:
    print(f"🚫 Error general del script: {e}")

finally:
    try:
        driver.quit()
        print("🧹 Navegador cerrado.")
    except:
        print("❌ No se pudo cerrar el navegador (quizá nunca se abrió).")
    input("Presiona ENTER para salir...")
