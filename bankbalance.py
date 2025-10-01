try:
    balance = int(input("How much money do you have right now?: "))
    request = int(input("How much money would you like to withdraw?: "))
    if request > 0 and request < balance+1:
        print("Succesfully withdrawn" ,request,". You now have" ,balance-request,"remaining: ")
    elif request < 0:
        raise ValueError("You cant withdraw negative money")
    elif request > balance:
        print("You have withdrawn" ,request,". You now are in" ,(request - balance)*1,"worth of debt")
    else:
        print("Error")
except:
    print("Wrong input")
    