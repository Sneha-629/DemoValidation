import os
import sys
from datetime import datetime, time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

print("✅ Local demo script started")

# =========================
# EMAIL CONFIGURATION
# =========================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "snehanagaraj796@gmail.com"
SENDER_PASSWORD = "iwpfmhdyrsdqrqox"
RECEIVER_EMAIL = "sneha.shet@softtek.com"

def send_email(subject, body):
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)

# =========================
# TIME WINDOW (IST)
# =========================
START_TIME = time(17, 10)   # 5:10 PM IST
END_TIME = time(17, 30)     # 5:30 PM IST

current_time = datetime.now().time()
print(f"Current system time: {current_time}")

# =========================
# TIME VALIDATION
# =========================
if not (START_TIME <= current_time <= END_TIME):
    print("⏰ NOT IN TIME ZONE")

    send_email(
        subject="⏰ Process Not Run – Outside Time Window",
        body=(
            "The process was triggered outside the allowed time window.\n\n"
            "Allowed Time: 5:10 PM – 5:30 PM IST\n"
            f"Actual Time: {current_time}\n\n"
            "Please check the time and rerun the process."
        )
    )

    sys.exit(0)

# =========================
# FILE CHECKING LOGIC
# =========================
folder_path = os.getcwd()
print(f"Checking folder: {folder_path}")

non_empty_files = []

for file in os.listdir(folder_path):
    if file.endswith(".txt"):
        file_path = os.path.join(folder_path, file)
        size = os.path.getsize(file_path)
        print(f"File: {file}, Size: {size}")

        if size > 0:
            non_empty_files.append(file)

# =========================
# RESULT & EMAIL
# =========================
if not non_empty_files:
    print("✅ GOOD & SUCCESSFUL – Files are empty (expected behavior)")

    send_email(
        subject="✅ File Validation SUCCESS",
        body=(
            "The process ran within the allowed time window.\n\n"
            "All .txt files are empty.\n"
            "Status: SUCCESS"
        )
    )
else:
    print("❌ NOT GOOD – Files contain data")
    print(non_empty_files)

    send_email(
        subject="❌ File Validation FAILURE",
        body=(
            "The process ran within the allowed time window.\n\n"
            "The following files are NOT empty:\n"
            f"{', '.join(non_empty_files)}"
        )
    )