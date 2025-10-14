# Script para verificar disponibilidad por clubes en PriceSmart Costa Rica (SKU 480837)

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Configurar navegador en modo headless
options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# URL del producto
url = "https://www.pricesmart.com/es-cr/producto/huggies-toallitas-humedas-ultraconfort-para-bebe-8-paquetes-80-unidades-480837/480837"
driver.get(url)
time.sleep(5)  # Esperar a que cargue la página

# Extraer disponibilidad por clubes
club_elements = driver.find_elements(By.CLASS_NAME, "club-item")
club_data = []

for club in club_elements:
    name = club.find_element(By.CLASS_NAME, "club-name").text.strip()
    try:
        club.find_element(By.CLASS_NAME, "icon-checkmark")
        status = "Disponible"
    except:
        status = "Agotado"
    club_data.append({"Club": name, "Disponibilidad": status})

driver.quit()

# Mostrar resultados en tabla
df = pd.DataFrame(club_data)
print(df)
