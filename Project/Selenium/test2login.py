import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL  = "http://localhost/agro_project"
REG_EMAIL = "testagro@example.com"
REG_PASS  = "Agro@1234"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    print("\n▶ Test Case 2: User Login")
    driver.get(f"{BASE_URL}/views/login.php")
    time.sleep(2)  # See the login page

    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(REG_EMAIL)
    time.sleep(1)
    driver.find_element(By.NAME, "password").send_keys(REG_PASS)
    time.sleep(1)

    print("   Submitting login form...")
    driver.find_element(By.NAME, "login").click()

    wait.until(EC.url_contains("consumer_home.php"))
    assert "consumer_home.php" in driver.current_url
    time.sleep(3)  # See the dashboard after login

    print("✅ Test Case 2 PASSED: Login successful")

except AssertionError as e:
    print(f"\n❌ Assertion Failed: {e}")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()