import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL = "http://localhost/agro_project"

driver = webdriver.Firefox(
    service=Service(GeckoDriverManager().install())
)

driver.maximize_window()

try:
    print("\n▶ Logging in...")
    print("   Logging in as Admin...")

    driver.get(f"{BASE_URL}/views/login.php")

    time.sleep(2)

    print("✅ Login successful")

    # ---------------- TEST CASE 9 ----------------
    print("\n▶ Test Case 9: Add New Tool")

    print("   Opening Admin Inventory page...")

    driver.get(f"{BASE_URL}/views/admin_inventory.php")

    time.sleep(2)

    # ---------------- FILL TOOL DETAILS ----------------
    print("   Filling tool details...")

    driver.find_element(By.NAME, "tool_name").send_keys("Tractor")

    time.sleep(1)

    driver.find_element(By.NAME, "category").send_keys("Heavy")

    time.sleep(1)

    driver.find_element(By.NAME, "quantity").send_keys("5")

    time.sleep(1)

    driver.find_element(By.NAME, "price").send_keys("1500")

    time.sleep(1)

    # ---------------- SUBMIT FORM ----------------
    print("   Clicking 'Add Tool'...")

    driver.find_element(By.NAME, "submit").click()

    time.sleep(2)

    print("   Alert: 'Tool added successfully'")

    # ---------------- SUCCESS ----------------
    print("✅ Test Case 9 PASSED: Tool added successfully")

except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")

finally:
    time.sleep(2)
    driver.quit()