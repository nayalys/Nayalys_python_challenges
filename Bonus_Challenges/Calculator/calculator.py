
def adiction(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiplication(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        return "Error: Number divide by zero"
    return num1 / num2

while True:
    print('***********************')
    print('*     Calculator      *')
    print('***********************')
    print('add')
    print('subtract')
    print('multiply')
    print('divide')
    print('exit')

    operation = input("Choose operation:  ")

    if operation == "exit":
        print("Good Job...")
        break

    if operation in ["add", "subtract", "multiply", "divide"]:
        num1 = float(input("Enter first number:  "))
        num2 = float(input("Enter second number: " ))

        if operation == "add":
            result = adiction(num1, num2)
        elif operation == "subtract":
            result = subtraction(num1, num2)
        elif operation == "multiply":
            result = multiplication(num1, num2)
        elif operation == "divide":
            result = division(num1, num2)

        print(f"Result: {result}")
    else:
        print("Invalid option, please try again.")
    print('*************************')


    


# def calculator(num1, num2, operation):
#     if operation == "add":
#         return num1 + num2
#     elif operation == "subtract":
#         return num1 - num2
#     elif operation == "multiply":
#         return num1 * num2
#     elif operation == "divide":
#         if num2 == 0:
#             return "Error: Number divide by zero"
#         return num1 / num2
#     else:
#         return "Error: Invalid operation"
    