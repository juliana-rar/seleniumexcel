try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    # Configuración de rutas
    chrome_driver_path = r"C:\Users\julia\Desktop\drivers\chromedriver.exe"  # Cambia según tu ubicación
    chrome_binary_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"  # Cambia según tu instalación de Chrome

    # Configura las opciones de Chrome
    chrome_options = Options()
    chrome_options.binary_location = chrome_binary_path

    # Configura el servicio para ChromeDriver
    service = Service(chrome_driver_path)

    # Inicia el navegador con las configuraciones dadas
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Abre Google
    driver.get("https://www.google.com")
    print("Página cargada con éxito.")

    # Espera explícitamente hasta que el campo de búsqueda esté presente
    search_box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    print("Campo de búsqueda encontrado.")

    # Asegúrate de que sea visible e interactuable antes de interactuar
    WebDriverWait(driver, 10).until(EC.visibility_of(search_box))
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.NAME, "q")))

    # Escribe en el campo de búsqueda
    search_box.click()
    search_box.send_keys("ChromeDriver con Selenium")
    search_box.send_keys(Keys.RETURN)
    print("Búsqueda realizada.")

    # Espera explícitamente hasta que los resultados aparezcan
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "search"))
    )
    print("Resultados cargados correctamente.")

    # Pausa para inspeccionar manualmente el navegador
    input("Presiona Enter para cerrar el navegador...")

except Exception as e:
    print(f"Ocurrió un error: {e}")
    try:
        print("HTML actual de la página:")
        print(driver.page_source)
    except Exception as e_inner:
        print(f"No se pudo obtener el HTML debido a: {e_inner}")

finally:
    # Cierra el navegador
    if 'driver' in locals():
        driver.quit()
        print("Navegador cerrado.")
