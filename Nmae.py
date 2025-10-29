from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set up Chrome WebDriver
driver = webdriver.Chrome()

# Open WhatsApp Web
driver.get("https://web.whatsapp.com")

# Wait for the user to scan the QR code
input("📷 Scan the QR code on WhatsApp Web, then press Enter...")

try:
    # Use a better XPath and wait for Group Info element
    wait = WebDriverWait(driver, 30)  # Increase wait time
    group_info = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='button' and contains(text(), 'Group info')]")))

    # Click on the Group Info button
    group_info.click()
    print("✅ Group Info opened successfully.")

except Exception as e:
    print(f"⚠️ Error: {e}")

# Keep the browser open (optional)
input("Press Enter to close the browser...")
driver.quit()
