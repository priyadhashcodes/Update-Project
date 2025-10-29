'''import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Define the scope
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]

# Authenticate using the credentials.json
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# Open your Google Sheet by name
sheet = client.open("FilteredData").sheet1  # "FilteredData" is the name of your Google Sheet

# Sample Data
data = [
    {"Name": "Priya", "Age": 28, "City": "Chennai"},
    {"Name": "Kowsi", "Age": 22, "City": "Trichy"},
    {"Name": "Rani", "Age": 31, "City": "Madurai"}
]

# Filter: Age > 25
filtered_data = [person for person in data if person["Age"] > 25]

# Write filtered data to Google Sheet
for person in filtered_data:
    row = [person["Name"], person["Age"], person["City"]]
    sheet.append_row(row)

print("Filtered data written to Google Sheet ✅")
'''

'''import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Authenticate with Google Sheets
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# Open your Google Sheet
sheet = client.open("FilteredData").sheet1

# Clear the sheet before writing (optional, keeps it clean)
sheet.clear()

# Step 1: Add header row
sheet.append_row(["Name", "Age", "City"])

# Step 2: Sample Data
data = [
    {"Name": "Priya", "Age": 28, "City": "Chennai"},
    {"Name": "Anu", "Age": 22, "City": "Trichy"},
    {"Name": "Ravi", "Age": 31, "City": "Madurai"}
]

# Step 3: Filter data (example: Age > 25)
filtered_data = [person for person in data if person["Age"] > 25]

# Step 4: Write each filtered row to the sheet
for person in filtered_data:
    row = [person["Name"], person["Age"], person["City"]]
    sheet.append_row(row)

print("✅ Header and filtered data written to Google Sheet successfully!")

'''

import gspread
from oauth2client.service_account import ServiceAccountCredentials
import csv

# Authenticate with Google Sheets
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# Open your Google Sheet
sheet = client.open("FilteredData").sheet1

# Clear the sheet before writing (optional, keeps it clean)
sheet.clear()

# Step 1: Add header row
sheet.append_row(["Name", "Age", "City"])

# Step 2: Read input data from CSV file
data = []
with open('input_data.csv', mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        row['Age'] = int(row['Age'])  # Convert Age to integer
        data.append(row)

# Step 3: Filter data (example: Age > 25)
filtered_data = [person for person in data if person["Age"] > 25]

# Step 4: Write each filtered row to the sheet
for person in filtered_data:
    row = [person["Name"], person["Age"], person["City"]]
    sheet.append_row(row)

print("✅ Header and filtered data written to Google Sheet successfully!")
