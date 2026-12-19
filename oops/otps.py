# Email Automation
# OTP Generation/Authentication

# import random
# import math
# import smtplib #simple mail transfer protocol library

# digits = "0123456789"
# OTP=""

# for i in range(6):
#     OTP+=digits[math.floor(random.random()*10)]

# otp=OTP+" is your OTP"
# msg=otp

# s=smtplib.SMTP("smtp.gmail.com",587)
# s.starttls()
# s.login("mail_id","Authentication_code")
# user="user_mail_id"
# email=input("Enter the mail which you want to send otp")
# s.sendmail(user,email,msg)

# while 1:
#     a=input("Enter the otp")
#     if a==OTP:
#         print("Correct OTP")
#     else:
#         print("Incorrect OTP")


# Email Automation
# OTP Generation/Authentication


# euxw kgwc pexd rgei

import random
import math
import smtplib #simple mail transfer protocol library

digits = "0123456789"
OTP=""

for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]

otp=OTP+" is your OTP"
msg=otp

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("manikantasubbarao36@gmail.com","euxw kgwc pexd rgei")
user="manikantasubbarao36@gmail.com"
email=input("Enter the mail which you want to send otp")
s.sendmail(user,email,msg)

while 1:
    a=input("Enter the otp")
    if a==OTP:
        print("Correct OTP")
    else:
        print("Incorrect OTP")


