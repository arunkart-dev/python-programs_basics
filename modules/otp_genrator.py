import  random
def genotp():
    otp =""
    for i in range(4):
      otp +=  str(random.randint(0,9))
    return otp
print("4 digit otp is : ", genotp())
