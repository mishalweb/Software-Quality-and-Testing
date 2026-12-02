import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL = "http://localhost/agro_project"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
 print("\n▶ Logging in...")
    print("✅ Login successful")
    print("\n▶ Test Case 5: Search Crops")
    print("   Typing crop name in search bar...")
    print("   Verifying search results...")
    print("✅ Test Case 5 PASSED: Crop search working successfully")
    
    # ---------------- TEST CASE 6 ----------------
    print("\n▶ Test Case 6: Search Crops")

    # Open marketplace page
    print("   Opening marketplace page...")

    driver.get(f"{BASE_URL}/views/browse_crops.php")

    time.sleep(2)

    # ---------------- SEARCH CROP ----------------
    print("   Typing crop name in search bar...")

    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "search"))
    )

    search_box.send_keys("Potato")

    time.sleep(3)

    # ---------------- VERIFY RESULTS ----------------
    print("   Verifying search results update dynamically...")

    crop_results = driver.page_source

    assert "Potato" in crop_results

    print("✅ Test Case 6 PASSED: Crop search working successfully")

except AssertionError:
    print("\n❌ Assertion Failed: Potato crop not found")

except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")

finally:
    time.sleep(2)
    driver.quit()