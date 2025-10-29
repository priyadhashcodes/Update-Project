from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

# ✅ Automatically installs the correct ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# ✅ Open WhatsApp Web
driver.get("https://web.whatsapp.com/")

# ✅ Wait for the user to scan the QR code
input("📷 Scan the QR code on WhatsApp Web, then press Enter...")

# ✅ Define the WhatsApp Group Name
group_name = "Ripplr Invoice Team"  # ✅ Ensure this matches exactly

# ✅ Try to open the WhatsApp Group
time.sleep(5)
try:
    group_xpath = f"//span[@title='{group_name}']"
    driver.find_element(By.XPATH, group_xpath).click()
except:
    print("⚠️ Group not found. Check the group name and try again.")
    driver.quit()
    exit()

time.sleep(3)

# ✅ Click on Group Info (three-dot menu)
driver.find_element(By.XPATH, "//span[@data-icon='menu']").click()
time.sleep(1)
driver.find_element(By.XPATH, "//div[text()='Group info']").click()
time.sleep(3)

# ✅ Extract Member Details
members = driver.find_elements(By.XPATH, "//div[contains(@class, '_21nHd')]")
member_list = [member.text for member in members]

# ✅ Save to Excel at a specific location
save_path = r"C:\Users\Priya\Documents\whatsapp_ripplr_invoice_team.xlsx"  # Change path as needed
df = pd.DataFrame({"Group Members": member_list})
df.to_excel(save_path, index=False)

print(f"✅ Group member details saved at: {save_path}")
driver.quit()
