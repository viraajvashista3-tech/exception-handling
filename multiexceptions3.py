try:
    name = input("Enter your name: ")
    marks = int(input("Enter your mark as a percentage: "))
    print("Welcome" ,name)
    print("Your mark: " ,marks)
    if marks > 0 and marks < 101:
        print("Nice")
    else:
        raise ValueError("Marks must be greater than 0 and less than 100")
except:
    print("Wrong input")
