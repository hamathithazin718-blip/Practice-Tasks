def eng_calculator():
    try:
        num1 = float(input("\nEnter the first number: "))
        num2 = float(input("\nEnter the second number: "))
    except ValueError:
        print("\nInvalid input Please enter numeric values\n")
        return

    print("\n--- Calculation Results ---\n")
    print(f"\nAddition ({num1}+{num2}): {num1+num2}")
    print(f"\nSubtraction ({num1}-{num2}): {num1-num2}")
    print(f"\nMultiplication ({num1}*{num2}): {num1*num2}")

    if num2 != 0:
        print(f"\nDivision ({num1}/{num2}): {num1/num2}")
        print(f"\nFloor Division ({num1}//{num2}): {num1//num2}")
        print(f"\nRemainder ({num1}%{num2}): {num1%num2}")
    else:
        print(f"\nDivision: Undefined (cannot divide by zero)")
        print(f"\nFloor Division: Undefined (cannot divide by zero)")
        print(f"\nRemainder: Undefined (cannot divide by zero)")

    print(f"\nPower ({num1}**{num2}): {num1**num2}")

if __name__ == "__main__":
    eng_calculator()
