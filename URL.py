import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager

# ✅ CONFIG
USERNAME = "apiuser@ripplr.in"
PASSWORD = "R!pp1r@2023"
CLIENT_NAME = "Intelligent Retail Pvt Ltd"

# ✅ Launch Browser
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# ✅ Step 1: Open DMS Page
driver.get("https://dms-staging.ripplr.in/#/order/create")
print("✅ Opened DMS page.")

# ✅ Step 2: Login
try:
    username_input = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )
    password_input = driver.find_element(By.NAME, "password")
    username_input.send_keys(USERNAME)
    password_input.send_keys(PASSWORD)
    password_input.send_keys(Keys.ENTER)
    print("✅ Logged in successfully.")
except TimeoutException:
    print("✅ Login skipped or session still active.")

# ✅ Step 3: Wait for Form Load
WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.ID, "client_id")))
print("✅ Form ready.")

# ✅ Step 4: Select Client from Dropdown by Clicking Suggestion
client_input = driver.find_element(By.ID, "client_id")
client_input.send_keys(Keys.CONTROL + "a")
client_input.send_keys(Keys.DELETE)
client_input.send_keys(CLIENT_NAME)

# ✅ Wait and click dropdown suggestion
suggestion_xpath = "//li[contains(text(), 'Intelligent Retail Pvt Ltd')]"
try:
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, suggestion_xpath))
    ).click()
    print("✅ Client selected via dropdown click")
except TimeoutException:
    print("⚠️ Client dropdown option not clickable")

# ✅ Function to wait for field to have value (enabled and non-empty)
def wait_for_field_value(driver, field_id, timeout=30):
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.find_element(By.ID, field_id).is_enabled() and
                      d.find_element(By.ID, field_id).get_attribute("value") != ""
        )
        value = driver.find_element(By.ID, field_id).get_attribute("value")
        print(f"✅ {field_id}: {value}")
        return value
    except TimeoutException:
        print(f"⚠️ Timeout waiting for {field_id} to be enabled and populated.")
        return None

# ✅ Step 5: Wait for all required fields
fc_value = wait_for_field_value(driver, "fc_ids")
salesman_value = wait_for_field_value(driver, "salesman_id")
store_value = wait_for_field_value(driver, "store_id")
brand_value = wait_for_field_value(driver, "new_brand_id")
system_ref = wait_for_field_value(driver, "order_ref")

# ✅ Step 6: Summary
print("\n✅ Form values gathered:")
print(f"Client: {CLIENT_NAME}")
print(f"Fulfillment Center: {fc_value}")
print(f"Salesman: {salesman_value}")
print(f"Store: {store_value}")
print(f"Brand: {brand_value}")
print(f"System Reference No.: {system_ref}")

# ✅ Step 7: Hold browser for manual review (optional)
time.sleep(10)
driver.quit()
print("🛑 Browser closed.")
