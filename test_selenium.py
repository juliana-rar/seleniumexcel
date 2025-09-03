from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

service = Service(r"C:\Users\julia\Downloads\chromedriver\chromedriver.exe")
options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.google.com")
print("Chrome obert, esperant que premis Enter...")
input("Presiona Enter para cerrar...")
driver.quit()
