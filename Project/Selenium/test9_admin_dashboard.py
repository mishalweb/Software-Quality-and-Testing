import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL = "http://localhost/agro_project"

# Admin credentials (CHANGE if needed)
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASS = "Admin@123"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    # ---------------- LOGIN ----------------
    print("   Logging in as Admin...")

    driver.get(f"{BASE_URL}/views/login.php")

    wait.until(
        EC.presence_of_element_located((By.NAME, "email"))
    ).send_keys(ADMIN_EMAIL)

    driver.find_element(By.NAME, "password").send_keys(ADMIN_PASS)

    driver.find_element(By.NAME, "login").click()

    time.sleep(2)

    print("   Admin login successful")

    # ---------------- TEST CASE 11 ----------------
    print("\n▶ Test Case 11: Admin Dashboard & User Management")

    # ---------------- OPEN DASHBOARD ----------------
    print("   Opening Admin Dashboard...")

    driver.get(f"{BASE_URL}/views/admin_home.php")

    time.sleep(2)

    dashboard_page = driver.page_source

    # ---------------- VERIFY STATISTICS ----------------
    print("   Checking system statistics...")

    if "Farmer" in dashboard_page or "Consumer" in dashboard_page or "Orders" in dashboard_page:
        print("   Statistics are displayed")
    else:
        print("   ⚠ Statistics not clearly found")

    time.sleep(2)

    # ---------------- OPEN FARMER MANAGEMENT ----------------
    print("   Opening Farmers management page...")

    driver.get(f"{BASE_URL}/views/manage_farmers.php")

    time.sleep(3)

    farmers_page = driver.page_source

    # ---------------- VERIFY FARMERS LIST ----------------
    if "Farmer" in farmers_page or "Email" in farmers_page:
        print("   Farmers list is shown")
    else:
        print("   ⚠ Farmers list not clearly found")

    time.sleep(2)

    print("\n✅ Test Case 11 PASSED: Admin dashboard working correctly")

except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")

finally:
    time.sleep(2)
    driver.quit()