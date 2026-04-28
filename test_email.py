import smtplib

EMAIL = "vigneshvijairaj82@gmail.com"
APP_PASSWORD = "cxdtrxqdbmutduwx"
TO_EMAIL = "bentown723@gmail.com"

# Connect to Gmail SMTP server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

# Login
server.login(EMAIL, APP_PASSWORD)

# Email content
subject = "Test Email"
body = "Hello! Your email setup is working perfectly 🚀"

# Encode as UTF-8
message = f"Subject: {subject}\n\n{body}"
server.sendmail(EMAIL, TO_EMAIL, message.encode('utf-8'))

print("Email sent successfully!")
server.quit()