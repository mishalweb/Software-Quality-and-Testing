import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL  = "http://localhost/agro_project"
REG_EMAIL = "testagro@example.com"   # ⚠️ Change this if already registered
REG_PASS  = "Agro@1234"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    print("\n▶ Test Case 1: User Registration")
    driver.get(f"{BASE_URL}/views/register.php")
    time.sleep(2)  # See the page load

    wait.until(EC.presence_of_element_located((By.NAME, "name"))).send_keys("Test User")
    time.sleep(1)
    driver.find_element(By.NAME, "email").send_keys(REG_EMAIL)
    time.sleep(1)
    driver.find_element(By.NAME, "password").send_keys(REG_PASS)
    time.sleep(1)
    driver.find_element(By.NAME, "confirm_password").send_keys(REG_PASS)
    time.sleep(1)

    Select(driver.find_element(By.NAME, "role")).select_by_value("Consumer")
    time.sleep(1)  # See the role selected

    print("   Submitting registration form...")
    driver.find_element(By.NAME, "submit").click()

    wait.until(EC.url_contains("success=registered"))
    assert "success=registered" in driver.current_url
    time.sleep(3)  # See the success page

    print("✅ Test Case 1 PASSED: Registration successful")

except AssertionError as e:
    print(f"\n❌ Assertion Failed: {e}")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()