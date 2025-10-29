import smtplib
import os
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import schedule
import time

# Outlook SMTP settings
smtp_server = "smtp.office365.com"
port = 587

# Your credentials
sender_email = "Priyadharshini.V@ripplr.in"
password = "JP3687842oc"  # Use your real password or App Password

# Recipients
receiver_emails = ["Jeevan.N@ripplr.in", "Priyadharshini.V@ripplr.in"]

# Folder for attachments
attachment_folder = r"C:\Users\Priya\OneDrive - Intelligent Retail Pvt Ltd\Documents\Report"

def send_daily_report():
    today_date = datetime.now().strftime("%Y-%m-%d")

    # Create the email
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = ", ".join(receiver_emails)
    msg['Subject'] = f"Moosapet | Gold Drop | Daily Report | {today_date}"

    # Email Body
    body = f"""
Hi Team,

Please find attached the detailed daily performance report for [Moosapet] and [Gold Drop], covering the activities and metrics recorded on [{today_date}].
The report is structured to provide a clear overview of the performance metrics and any significant observations for the specified date. Please review the attached file, and feel free to reach out if there are any questions or further clarifications needed.

Best regards,
Full Name: Priya
HUB: - Moosapet
Ph.no: - **********
Email: - Priyadharshini.V@ripplr.in
"""
    msg.attach(MIMEText(body, 'plain'))

    # Attach all Excel files in the folder
    for file_name in os.listdir(attachment_folder):
        if file_name.endswith(".xlsx"):
            file_path = os.path.join(attachment_folder, file_name)
            with open(file_path, "rb") as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename={file_name}')
                msg.attach(part)

    # Send Email
    try:
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_emails, msg.as_string())
        server.quit()
        print("✅ Email sent successfully!")
    except Exception as e:
        print(f"❌ Error sending email: {e}")

# Schedule the email daily at 12:55 AM
schedule.every().day.at("12:55").do(send_daily_report)

print("✅ Scheduler started... Email will be sent daily at 12:55 AM.")
while True:
    schedule.run_pending()
    time.sleep(60)
