#  Ask the user to enter the first number
first = int(input("Enter first number: "))

#  Ask the user to choose an operator (+ , - , * , / , % , //)
operator = input("Enter operator (+ , - , * , / , % , //): ")

#  Ask the user to enter the second number
second = int(input("Enter second number: "))

print("\n")  # just to add a blank line for clean output

#  Now check which operator the user entered and perform the calculation
if operator == "+":
    print(f"Result: {first} + {second}", "=", first + second)

elif operator == "-":
    print(f"Result: {first} - {second}", "=", first - second)

elif operator == "*":
    print(f"Result: {first} * {second}", "=", first * second)

elif operator == "/":
    print(f"Result: {first} / {second}", "=", first / second)

elif operator == "%":
    print(f"Result: {first} % {second}", "=", first % second)

elif operator == "//":
    print(f"Result: {first} // {second}", "=", first // second)

else:
    #  If user typed a wrong operator, show an error message
    print("Error: Invalid operator! Please try again.")
