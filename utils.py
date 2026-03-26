from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://ticketing.smarttt.cloud:9090/login"

def get_driver():
    options = webdriver.ChromeOptions()
    # Required to capture Network.responseReceived entries via driver.get_log("performance")
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver

def login(driver):
    wait = WebDriverWait(driver, 10)

    driver.get(URL)

    wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys("1012")
    driver.find_element(By.ID, "password").send_keys("123456")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Esperar redirección
    wait.until(lambda d: "principal" in d.current_url)