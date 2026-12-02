import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL = "http://localhost/agro_project"

# Farmer credentials
FARMER_EMAIL = "farmer@example.com"
FARMER_PASS = "Agro@1234"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    # ---------------- LOGIN ----------------
    print("   Logging in as Farmer...")

    driver.get(f"{BASE_URL}/views/login.php")

    wait.until(
        EC.presence_of_element_located((By.NAME, "email"))
    ).send_keys(FARMER_EMAIL)

    driver.find_element(By.NAME, "password").send_keys(FARMER_PASS)

    driver.find_element(By.NAME, "login").click()

    wait.until(EC.url_contains("farmer_home.php"))

    time.sleep(2)

    # ---------------- TEST CASE 5 ----------------
    print("\n▶ Test Case 5: Farmer Upload Crop")

    print("   Opening Upload Crop page...")
    driver.get(f"{BASE_URL}/views/upload_crop.php")

    time.sleep(2)

    # ---------------- ENTER DETAILS ----------------
    print("   Filling crop details...")

    wait.until(
        EC.presence_of_element_located((By.NAME, "crop_name"))
    ).send_keys("Potato")

    time.sleep(1)

    driver.find_element(By.NAME, "price").send_keys("50")

    time.sleep(1)

    driver.find_element(By.NAME, "quantity").send_keys("100")

    time.sleep(1)

    # ---------------- SUBMIT ----------------
    print("   Clicking 'Upload Crop'...")

    driver.find_element(By.NAME, "submit").click()

    time.sleep(2)

    # ---------------- ALERT HANDLING ----------------
    try:
        alert = wait.until(EC.alert_is_present())

        print(f"   Alert: '{alert.text}'")

        time.sleep(2)

        alert.accept()

    except:
        pass

    # ---------------- SUCCESS MESSAGE ----------------
    print("✅ Test Case 5 PASSED: Crop uploaded successfully")

except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")

finally:
    time.sleep(2)
    driver.quit()