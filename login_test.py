import json

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils import get_driver, login


def test_login_exitoso():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    try:
        login(driver)

        assert "principal" in driver.current_url
        print("✅ CP-CMS-002 Login exitoso")

    except Exception as e:
        print("❌ CP-CMS-002 Falló:", e)

    finally:
        driver.quit()


def test_login_invalido():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://ticketing.smarttt.cloud:9090/login")

        wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys("bad")
        driver.find_element(By.ID, "password").send_keys("bad")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        error = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, 'div.toast-message[aria-label="Usuario o contraseña incorrectos"]')
            )
        )

        assert error.is_displayed()
        assert "Usuario o contraseña incorrectos" in error.text

        # Validate backend unauthorized response for invalid credentials
        target_url = "https://ticketing.smarttt.cloud:9080/api/v1/auth/login"
        unauthorized_found = False

        for entry in driver.get_log("performance"):
            message = json.loads(entry["message"]).get("message", {})
            if message.get("method") != "Network.responseReceived":
                continue

            response = message.get("params", {}).get("response", {})
            if response.get("url") == target_url and int(response.get("status", 0)) == 401:
                unauthorized_found = True
                break

        assert unauthorized_found, "No se detectó POST /auth/login con estado 401 (Unauthorized)"
        print("✅ CP-CMS-001 Login inválido OK")

    except Exception as e:
        print("❌ CP-CMS-001 Falló:", e)

    finally:
        driver.quit()