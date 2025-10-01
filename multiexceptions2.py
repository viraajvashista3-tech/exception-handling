try:
    number = int(input("Please input an integer: "))
    square = number * number
    print("The square of your number is:" ,square)
except ValueError:
    print("Use an integer")
except SyntaxError:
    print("No punctuation")
except:
    print("Wrong input")
else:
    print("Working fine")