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
    # --- Must be logged in first ---
    print("   Logging in first...")
    driver.get(f"{BASE_URL}/views/login.php")
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(REG_EMAIL)
    driver.find_element(By.NAME, "password").send_keys(REG_PASS)
    driver.find_element(By.NAME, "login").click()
    wait.until(EC.url_contains("consumer_home.php"))
    time.sleep(2)  # See the dashboard

    # --- Navigate to marketplace ---
    print("\n▶ Test Case 3: Add Item to Cart")
    driver.get(f"{BASE_URL}/views/browse_crops.php")
    time.sleep(2)  # See the marketplace page load

    # Wait for AJAX crops to load, then click first "View Details"
    print("   Waiting for crops to load via AJAX...")
    first_crop = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "#crop-grid .btn-buy")
    ))
    time.sleep(2)  # See the crop cards loaded
    print("   Clicking 'View Details' on first crop...")
    first_crop.click()

    time.sleep(2)  # See the crop detail page

    # Click "Add to Cart"
    print("   Clicking 'Add to Cart'...")
    add_btn = wait.until(EC.element_to_be_clickable((By.NAME, "add_to_cart")))
    add_btn.click()

    wait.until(EC.url_contains("cart.php"))
    assert "cart.php" in driver.current_url
    time.sleep(3)  # See the cart page with item added

    print("✅ Test Case 3 PASSED: Item added to cart")

except AssertionError as e:
    print(f"\n❌ Assertion Failed: {e}")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()
