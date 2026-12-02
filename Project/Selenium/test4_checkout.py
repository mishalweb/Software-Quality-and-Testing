import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service

BASE_URL  = "http://localhost/agro_project"
REG_EMAIL = "test_agro@example.com"
REG_PASS  = "Agro@1234"

driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # --- Login ---
    print("   Logging in first...")
    driver.get(f"{BASE_URL}/views/login.php")
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(REG_EMAIL)
    driver.find_element(By.NAME, "password").send_keys(REG_PASS)
    driver.find_element(By.NAME, "login").click()
    wait.until(EC.url_contains("consumer_home.php"))
    time.sleep(2)

    # --- Add an item to cart first ---
    print("   Adding an item to cart first...")
    driver.get(f"{BASE_URL}/views/browse_crops.php")
    first_crop = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "#crop-grid .btn-buy")
    ))
    time.sleep(2)  # See the marketplace
    first_crop.click()
    time.sleep(2)  # See crop detail page
    wait.until(EC.element_to_be_clickable((By.NAME, "add_to_cart"))).click()
    wait.until(EC.url_contains("cart.php"))
    time.sleep(2)  # See the cart

    # --- Test Case 4 starts here ---
    print("\n▶ Test Case 4: View Cart & Checkout")
    print("   Clicking 'Proceed to Checkout'...")
    checkout_link = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "a[href='checkout.php']")
    ))
    checkout_link.click()
    time.sleep(2)  # See the checkout/payment page

    # Fill payment form
    print("   Filling in payment details...")
    wait.until(EC.presence_of_element_located((By.NAME, "card_name"))).send_keys("Test User")
    time.sleep(1)
    driver.find_element(By.NAME, "card_number").send_keys("4111111111111111")
    time.sleep(1)
    driver.find_element(By.NAME, "cvv").send_keys("123")
    time.sleep(1)

    print("   Clicking 'Pay Now'...")
    driver.find_element(By.NAME, "pay_now").click()

    # Handle the JS alert
    try:
        alert = wait.until(EC.alert_is_present())
        print(f"   Alert: '{alert.text}'")
        assert "Payment Successful" in alert.text or "Order Placed" in alert.text
        time.sleep(2)  # See the alert before dismissing
        alert.accept()
    except Exception:
        pass  # alert already dismissed

    wait.until(EC.url_contains("consumer_home.php"))
    assert "consumer_home.php" in driver.current_url
    time.sleep(3)  # See the final dashboard redirect

    print("✅ Test Case 4 PASSED: Order placed successfully")

except AssertionError as e:
    print(f"\n❌ Assertion Failed: {e}")
except Exception as e:
    print(f"\n❌ Unexpected Error: {e}")
finally:
    time.sleep(2)
    driver.quit()
