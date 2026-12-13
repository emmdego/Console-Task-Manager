try:
    a = int
    b = a(input("enter an integer number: "))
    c = a(input("enter an integer number: "))
except Exception as e:
    print(f"There was an error: {e}")