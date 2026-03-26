from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from utils import get_driver, login
import random


def ir_a_empresas(driver, wait):
    # Login should end at /principal before navigating to empresas
    wait.until(lambda d: "/principal" in d.current_url)

    driver.get("https://ticketing.smarttt.cloud:9090/principal/empresas")

    # Ensure empresas screen is fully loaded
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    wait.until(lambda d: "/principal/empresas" in d.current_url)
    wait.until(EC.presence_of_element_located((
        By.XPATH, "//button[.//span[normalize-space()='Guardar']]"
    )))


def test_campos_obligatorios():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    try:
        login(driver)
        ir_a_empresas(driver, wait)

        guardar = wait.until(EC.presence_of_element_located((
            By.XPATH, "//button[.//span[text()='Guardar']]"
        )))

        assert (
            guardar.get_attribute("disabled") is not None
            or guardar.get_attribute("aria-disabled") == "true"
            or "mat-mdc-button-disabled" in (guardar.get_attribute("class") or "")
        )
        print("✅ CP-CMS-008 Campos obligatorios OK")

    except Exception as e:
        print("❌ CP-CMS-008 Falló:", e)

    finally:
        driver.quit()


def test_crear_empresa():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    try:
        login(driver)
        ir_a_empresas(driver, wait)

        nombre = f"QA_{random.randint(1000,9999)}"

        wait.until(EC.visibility_of_element_located((
            By.XPATH, "//input[@formcontrolname='nombre']"
        ))).send_keys(nombre)

        driver.find_element(By.XPATH, "//input[@formcontrolname='tipoEmpresa']").send_keys("A")
        driver.find_element(By.XPATH, "//input[@formcontrolname='direccion']").send_keys("Calle QA")

        pais = driver.find_element(By.XPATH, "//input[@formcontrolname='pais']")
        pais.send_keys("col")
        pais.send_keys(Keys.ENTER)

        driver.find_element(By.XPATH, "//input[@formcontrolname='noIdTributaria']").send_keys("12345")

        guardar = wait.until(EC.element_to_be_clickable((
            By.XPATH, "//button[.//span[text()='Guardar']]"
        )))

        guardar.click()

        tabla = wait.until(EC.presence_of_element_located((
            By.XPATH, "//table//tbody"
        )))

        assert nombre in tabla.text
        print("✅ CP-CMS-005 Crear empresa OK")

    except Exception as e:
        print("❌ CP-CMS-005 Falló:", e)

    finally:
        driver.quit()