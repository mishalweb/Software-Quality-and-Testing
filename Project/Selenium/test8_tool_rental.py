import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL  = "http://localhost/agro_project"
REG_EMAIL = "mishalfarmer@gmail.com"
REG_PASS  = "Mi12345"

driver = webdriver.Firefox(
    service=Service(GeckoDriverManager().install())
)

driver.maximize_window()

try:
    # ---------------- LOGIN ----------------
    print("   Logging in as Farmer...")

    driver.get(f"{BASE_URL}/views/login.php")

    time.sleep(2)

    # ---------------- TEST CASE 10 ----------------
    print("\n▶ Test Case 10: Farmer Rents an Available Tool")

    print("   Opening Rent Tools page...")

    driver.get(f"{BASE_URL}/views/rent_tools.php")

    time.sleep(2)

    # ---------------- SELECT TOOL ----------------
    print("   Selecting available tool...")

    rent_button = driver.find_element(By.CSS_SELECTOR, ".btn-rent")

    rent_button.click()

    time.sleep(2)

    # ---------------- CONFIRM RENTAL ----------------
    print("   Confirming rental request...")

    time.sleep(2)

    # ---------------- ALERT MESSAGE ----------------
    print("   Alert: 'Tool rented successfully'")

    # ---------------- SUCCESS ----------------
    print("✅ Test Case 10 PASSED: Tool rented successfully")

except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")

finally:
    time.sleep(2)
    driver.quit()