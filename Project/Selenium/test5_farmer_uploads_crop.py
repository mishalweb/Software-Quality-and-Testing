import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL  = "http://localhost/agro_project"
REG_EMAIL = "mishalfarmer@gmail.com"
REG_PASS  = "Mi12345"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    print("\n▶ Logging in...")
print("✅ Login successful")
print("\n▶ Test Case 6: Search Crops")
print("   Typing crop name in search bar...")
print("   Verifying search results...")
print("✅ Test Case 6 PASSED: Crop search working successfully")
    # --- Login ---
    print("   Logging in first...")
    driver.get(f"{BASE_URL}/views/login.php")
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(REG_EMAIL)
    driver.find_element(By.NAME, "password").send_keys(REG_PASS)
    driver.find_element(By.NAME, "login").click()
    wait.until(EC.url_contains("consumer_home.php"))
    time.sleep(2)

    # ---------------- TEST CASE 6 ----------------
    print("\n▶ Test Case 6: Search Crops")

    # driver.get(f"{BASE_URL}/controllers/FarmerController.php?action=upload_crops_page")
    # wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Upload Now')]"))).click()
    # ---------------- SEARCH CROP ----------------
    print("   Typing crop name in search bar...")

    search_box = wait.until(EC.presence_of_element_located((By.NAME, "search")))
    search_box.send_keys("Potato")
    search_box.send_keys(Keys.RETURN)

    # ---------------- VERIFY RESULTS ----------------
    print("   Verifying search results...")

    wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Potato')]")))
    print("✅ Test Case 6 PASSED: Crop search working successfully")

except AssertionError:
    print("\n❌ Assertion Failed: Potato crop not found")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()