try:
    n1, n2 = eval(input("Enter 2 numbers seperated by a comma: "))
    result = n1/n2
    print("The result is:" ,result)
except ZeroDivisionError:
    print("You can't divide by zero.")
except SyntaxError:
    print("Please input the number in the given format")
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This will execute no matter what")