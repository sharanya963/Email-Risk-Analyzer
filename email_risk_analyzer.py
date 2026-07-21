email = input("Enter the email message:\n")

keywords = ["urgent", "verify", "password", "click here", "login", "bank", "otp", "account"]

email = email.lower()

found = False

for word in keywords:
    if word in email:
        found = True
        break

if found:
    print("\nSuspicious Email Detected!")
else:
    print("\nSafe Email")
