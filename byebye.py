try:
    number = int(input("Give me a number: "))
    x = 0
    if number%2 == 0:
        while x == 0:
            print("Bye")
    else:
        print("Your number was" ,number)
except ValueError:
    print("Please type an integer")
except:
    print("Wrong input")
