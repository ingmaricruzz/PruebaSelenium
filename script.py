from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print("🚀 Iniciando navegador...")

driver = webdriver.Chrome()
driver.get("https://ticketing.smarttt.cloud:9090/login")

wait = WebDriverWait(driver, 10)

try:
    print("⏳ Esperando campos de login...")

    user_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
    pass_input = wait.until(EC.presence_of_element_located((By.ID, "password")))

    print("✍️ Escribiendo credenciales...")
    user_input.send_keys("1012")
    pass_input.send_keys("123456")

    # Forzar evento (importante en Angular)
    pass_input.send_keys(Keys.TAB)

    print("⏳ Esperando botón habilitado...")
    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    )

    print("🖱️ Haciendo click en login...")
    login_button.click()

    print("⏳ Esperando respuesta del sistema...")
    time.sleep(3)

    print("🔍 Verificando login...")
    current_url = driver.current_url
    print(f"🌐 URL actual: {current_url}")

    if "login" not in current_url:
        print("✅ Login exitoso")
    else:
        print("❌ Login fallido o no cambió la página")

    print("📸 Tomando screenshot...")
    driver.save_screenshot("resultado.png")
    print("💾 Screenshot guardado como resultado.png")

except Exception as e:
    print("💥 Error durante la ejecución:")
    print(e)

    print("📸 Tomando screenshot del error...")
    driver.save_screenshot("resultado_error.png")
    print("💾 Screenshot guardado como resultado_error.png")

finally:
    print("⏱️ Esperando 5 segundos antes de cerrar...")
    time.sleep(5)
    driver.quit()
    print("👋 Navegador cerrado")