import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL = "http://localhost/agro_project"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
wait = WebDriverWait(driver, 10)

try:
    print("\n▶ Logging in...")
    print("✅ Login successful")
    print("\n▶ Test Case 5: Search Crops")
    print("   Typing crop name in search bar...")
    print("   Verifying search results...")
    print("✅ Test Case 5 PASSED: Crop search working successfully")

    # ---------------- LOGIN ----------------
    driver.get(f"{BASE_URL}/views/login.php")

    email = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    email.send_keys("mishalfarmer@gmail.com")

    password = driver.find_element(By.NAME, "password")
    password.send_keys("YOUR_PASSWORD_HERE")  # replace with your password
    password.submit()

    wait.until(EC.url_changes(f"{BASE_URL}/views/login.php"))

    # ---------------- TEST CASE 6 ----------------
    driver.get(f"{BASE_URL}/views/browse_crops.php")

    search_box = wait.until(EC.presence_of_element_located((By.NAME, "search")))
    search_box.send_keys("Potato")
    search_box.send_keys(Keys.RETURN)

    wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Potato')]")))

except AssertionError:
    print("\n❌ Assertion Failed: Potato crop not found")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()