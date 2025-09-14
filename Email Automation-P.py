#Email Automatation
import random
import math
import smtplib#simple mail transfer protocol

digits="0123456789"
OTP=""
for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"is your otp"
msg=otp
s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("pravallika96damerla@gmail.com","fkom polk lcff vltu")
mailid=input("enter the mail which you want to send otp")
user="pravallika96damerla@gmail.com"
#give your app password
s.sendmail(user,mailid,msg)
while True:
    a=input("enter the  otp")
    if a==OTP:
        print("otp is correct")
    else:
        print("failure wrong otp")
                
