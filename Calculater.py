first_value = float(input("Enter number one: "))
second_value = float(input("Enter number two: "))

print("\nOperations Available")
print("[A] Add")
print("[S] Subtract")
print("[M] Multiply")
print("[D] Divide")

operation = input("Choose operation: ").upper()

result = None

if operation == "A":
    result = first_value + second_value
elif operation == "S":
    result = first_value - second_value
elif operation == "M":
    result = first_value * second_value
elif operation == "D":
    if second_value == 0:
        print("Division by zero not allowed!")
    else:
        result = first_value / second_value
else:
    print("Invalid operation selected!")

if result is not None:
    print("Final Output =", result)
