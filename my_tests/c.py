try:
    option = int(input("Enter a number between 1 and 7: "))
except ValueError:
    print("Enter an integer number")
else:
    if option not in range(1, 8):
        print("not in")
    else:
        print("in")