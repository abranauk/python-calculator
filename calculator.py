while True:
    print("\n=== Simple Calculator ===\n")
    a = float(input("Enter 1st number:\n"))
    b = input("Enter operator (+, -, *, /, %):\n")
    c = float(input("Enter 2nd number:\n"))

    if b == "+":
        print(f"Result: {a+c}")
    elif b == "-":
        print(f"Result: {a-c}")
    elif b == "*":
        print(f"Result: {a*c}")
    elif b == "/":
        if c != 0:
            print(f"Result: {a/c}")
        else:
            print("Error: Cannot divide by zero")
    elif b == "%":
        if c != 0:
            print(f"Result: {a%c}")
        else:
            print("Error: Cannot divide by zero")
    else:
        print("Invalid operator:")
    choice = input("\nDo you want to continue? (yes/no):")
    if choice.lower() == "no":
        print("Goodbye!")
        break   
